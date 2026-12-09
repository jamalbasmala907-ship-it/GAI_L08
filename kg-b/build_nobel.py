"""Build nobel.xlsx from Wikipedia Nobel Prize tables.

Usage:
    uv run --with pandas --with lxml --with openpyxl --with requests build_nobel.py
"""

from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
import re
import unicodedata

from lxml import html
import openpyxl
from openpyxl.styles import Font
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo
import pandas as pd
import requests

USER_AGENT = "NobelKGBuilder/1.0 (Bar-Ilan University GAI L08 coursework; Python requests)"
HEADERS = {"User-Agent": USER_AGENT}

URL_BY_COUNTRY = "https://en.wikipedia.org/wiki/List_of_Nobel_laureates_by_country"
URL_LAUREATES = "https://en.wikipedia.org/wiki/List_of_Nobel_laureates"

SCRIPT_DIR = Path(__file__).resolve().parent
DEFAULT_COUNTRIES_XLSX = SCRIPT_DIR.parent / "kg-a" / "countries.xlsx"
DEFAULT_OUTPUT_XLSX = SCRIPT_DIR / "nobel.xlsx"

# Explicit name mappings from Wikipedia labels to ..\kg-a\countries.xlsx Info sheet names
SUMMARY_COUNTRY_MAP = {
    "Russia/ USSR": "Russia",
    "Czechia": "Czech Republic",
    "East Timor": "Timor-Leste",
}

H3_COUNTRY_MAP = {
    "China, People's Republic of": "China",
    "China, Republic of": "Taiwan",
    "Congo, Democratic Republic": "Democratic Republic of the Congo",
    "Czechia": "Czech Republic",
    "East Timor": "Timor-Leste",
    "Myanmar (Burma)": "Myanmar",
    "Russia and Soviet Union": "Russia",
}


def load_info_countries(path: Path) -> set[str]:
    wb = openpyxl.load_workbook(path, data_only=True)
    ws = wb["Info"]
    countries: set[str] = set()
    for r in range(2, ws.max_row + 1):
        val = ws.cell(r, 1).value
        if val is not None and str(val).strip():
            countries.add(str(val).strip())
    return countries


def fetch_page(url: str) -> tuple[str, str]:
    resp = requests.get(url, headers=HEADERS, timeout=30)
    resp.raise_for_status()
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    return resp.text, ts


def norm_text(s: str) -> str:
    s = unicodedata.normalize("NFKD", s)
    s = "".join(ch for ch in s if not unicodedata.combining(ch))
    s = re.sub(r"[^a-z0-9\s]", " ", s.lower())
    return " ".join(s.split())


def parse_category_from_text(txt: str) -> str | None:
    t = txt.lower()
    if "physiology" in t or "medicine" in t:
        return "Physiology or Medicine"
    if "economic" in t:
        return "Economic Sciences"
    if "physics" in t:
        return "Physics"
    if "chemistry" in t:
        return "Chemistry"
    if "literature" in t:
        return "Literature"
    if "peace" in t:
        return "Peace"
    return None


def parse_by_country_summary(
    doc_bc, info_countries: set[str], h3_counts: dict[str, int]
) -> pd.DataFrame:
    tbl = doc_bc.xpath("//table[contains(@class, 'wikitable')]")[0]
    records = []
    seen = set()
    for tr in tbl.xpath(".//tr")[1:]:
        cells = tr.xpath("./th|./td")
        if len(cells) < 2:
            continue
        raw_country = re.sub(r"\[.*?\]", "", "".join(cells[0].itertext())).strip()
        raw_num = re.sub(r"\[.*?\]", "", "".join(cells[1].itertext())).strip()
        if not raw_country or not raw_num:
            continue

        country = SUMMARY_COUNTRY_MAP.get(raw_country, raw_country)
        if country not in info_countries:
            # Skip historical / non-Info entities (e.g., Tibet, Yugoslavia)
            continue

        # Handle ranges like "1–6" (Taiwan: sorted among 6s; section has 6 entries)
        m_range = re.match(r"^(\d+)\s*[–-]\s*(\d+)", raw_num)
        if m_range:
            low, high = int(m_range.group(1)), int(m_range.group(2))
            laureates_count = high if h3_counts.get(country) == high else low
        else:
            # Leading integer is "Number of Nobel laureates" (parenthetical is total prizes)
            m_num = re.match(r"^(\d+)", raw_num)
            if not m_num:
                continue
            laureates_count = int(m_num.group(1))

        if country in seen:
            continue
        seen.add(country)
        records.append({"Country": country, "Laureates": laureates_count})

    df = pd.DataFrame(records, columns=["Country", "Laureates"])
    return df.sort_values(by=["Laureates", "Country"], ascending=[False, True]).reset_index(
        drop=True
    )


def parse_by_country_sections(
    doc_bc, info_countries: set[str]
) -> tuple[list[dict], dict[str, int]]:
    entries = []
    h3_counts: dict[str, int] = {}
    for h in doc_bc.xpath("//div[contains(@class,'mw-heading')]"):
        h3s = h.xpath("./h3")
        if not h3s:
            continue
        raw_c = re.sub(r"\[.*?\]", "", "".join(h3s[0].itertext())).strip()
        country = H3_COUNTRY_MAP.get(raw_c, raw_c)
        if country not in info_countries:
            continue
        count = 0
        nxt = h.getnext()
        while nxt is not None and not (
            nxt.tag == "div" and "mw-heading" in (nxt.get("class") or "")
        ):
            for ol in ([nxt] if nxt.tag == "ol" else nxt.xpath(".//ol")):
                for li in ol.xpath("./li"):
                    count += 1
                    txt = " ".join("".join(li.itertext()).split())
                    links = [
                        a
                        for a in li.xpath(".//a[not(ancestor::sup)]")
                        if (a.get("href") or "").startswith("https://en.wikipedia.org/wiki/")
                    ]
                    href = links[0].get("href") if links else None
                    lname = (
                        " ".join("".join(links[0].itertext()).split())
                        if links
                        else txt.split(",")[0].strip()
                    )
                    lname = lname.rstrip("*").strip()
                    has_star = "*" in txt.split(",")[0]
                    born_match = re.search(r"born in ([^,;]+)", txt, flags=re.IGNORECASE)
                    born_elsewhere = False
                    if born_match and country.lower() not in born_match.group(1).lower():
                        born_elsewhere = True
                    has_citizenship_note = "citizenship" in txt.lower()
                    yrs = [int(y) for y in re.findall(r"\b(19\d\d|20\d\d)\b", txt)]
                    yr = yrs[-1] if yrs else None
                    cat = parse_category_from_text(txt)
                    entries.append(
                        {
                            "country": country,
                            "star": has_star,
                            "born_elsewhere": born_elsewhere,
                            "citizenship_note": has_citizenship_note,
                            "name": lname,
                            "norm_name": norm_text(lname),
                            "href": href,
                            "year": yr,
                            "cat": cat,
                            "raw": txt,
                        }
                    )
            nxt = nxt.getnext()
        h3_counts[country] = count
    return entries, h3_counts


def resolve_country(
    name: str, href: str, yr: int, cat: str, bc_entries: list[dict]
) -> str | None:
    n_name = norm_text(name)
    tokens = set(n_name.split())
    surname = n_name.split()[-1]

    hits = []
    for e in bc_entries:
        matched = False
        if e["href"] == href and (e["year"] == yr or e["year"] is None):
            matched = True
        elif e["year"] == yr and e["cat"] == cat:
            e_tokens = set(e["norm_name"].split())
            if surname in e_tokens or (
                (tokens & e_tokens)
                and (surname in e["norm_name"] or e["norm_name"].split()[-1] in tokens)
            ):
                matched = True
        if matched:
            hits.append(e)

    if not hits:
        hits = [e for e in bc_entries if e["href"] == href]
    if not hits:
        return None

    by_c: dict[str, tuple[bool, bool, bool]] = {}
    for e in hits:
        c = e["country"]
        rank = (e["star"], e["born_elsewhere"], e["citizenship_note"])
        if c not in by_c or rank < by_c[c]:
            by_c[c] = rank

    return min(by_c.keys(), key=lambda c: (by_c[c][0], by_c[c][1], by_c[c][2], c))


def parse_laureates_and_categories(
    doc_l, bc_entries: list[dict]
) -> tuple[pd.DataFrame, pd.DataFrame]:
    tbl = doc_l.xpath("//table[contains(@class, 'wikitable')]")[0]
    rows = tbl.xpath(".//tr")
    raw_headers = [
        re.sub(r"\[.*?\]", "", "".join(c.itertext())).strip()
        for c in rows[0].xpath("./th|./td")
    ]
    cat_headers = [
        " ".join(h.split()).replace("Physiologyor Medicine", "Physiology or Medicine")
        for h in raw_headers[1:]
    ]

    laureates_2000 = []
    cat_counts: Counter[str] = Counter()

    for tr in rows[1:]:
        cells = tr.xpath("./th|./td")
        if len(cells) < 2:
            continue
        yr_txt = "".join(cells[0].itertext()).strip()
        m = re.match(r"^(\d{4})$", yr_txt)
        if not m:
            continue
        yr = int(m.group(1))

        for ci, cell in enumerate(cells[1:]):
            cat = cat_headers[ci]
            cell_txt = re.sub(
                r"\[.*?\]", "", " ".join("".join(cell.itertext()).split())
            ).strip()
            if (
                cell_txt in ("—", "-", "–", "None")
                or "Not awarded" in cell_txt
                or "Cancelled" in cell_txt
            ):
                continue

            links = [
                (" ".join("".join(a.itertext()).split()), a.get("href"))
                for a in cell.xpath(".//a[not(ancestor::sup)]")
                if (a.get("href") or "").startswith("https://en.wikipedia.org/wiki/")
                and "".join(a.itertext()).strip()
            ]
            for name, href in links:
                cat_counts[cat] += 1
                if yr >= 2000:
                    country = resolve_country(name, href, yr, cat, bc_entries)
                    laureates_2000.append(
                        {
                            "Name": name,
                            "Year": yr,
                            "Category": cat,
                            "Country": country,
                        }
                    )

    df_laureates = pd.DataFrame(
        laureates_2000, columns=["Name", "Year", "Category", "Country"]
    )
    df_by_cat = pd.DataFrame(
        [{"Category": cat, "Count": cat_counts[cat]} for cat in cat_headers],
        columns=["Category", "Count"],
    )
    df_by_cat = df_by_cat.sort_values(
        by=["Count", "Category"], ascending=[False, True]
    ).reset_index(drop=True)
    return df_laureates, df_by_cat


def write_sheet_table(
    wb: openpyxl.Workbook,
    sheet_name: str,
    table_name: str,
    df: pd.DataFrame,
    int_formats: dict[str, str],
) -> None:
    ws = wb.create_sheet(title=sheet_name)
    header_font = Font(name="Calibri", size=11, bold=True)
    body_font = Font(name="Calibri", size=11, bold=False)

    for ci, col_name in enumerate(df.columns, 1):
        cell = ws.cell(row=1, column=ci, value=col_name)
        cell.font = header_font

    for ri, row in enumerate(df.itertuples(index=False, name=None), 2):
        for ci, val in enumerate(row, 1):
            col_name = df.columns[ci - 1]
            if pd.isna(val):
                val = None
            cell = ws.cell(row=ri, column=ci, value=val)
            cell.font = body_font
            if val is not None and col_name in int_formats:
                cell.number_format = int_formats[col_name]

    max_row = len(df) + 1
    max_col = len(df.columns)
    ref = f"A1:{get_column_letter(max_col)}{max_row}"
    tab = Table(displayName=table_name, ref=ref)
    tab.tableStyleInfo = TableStyleInfo(
        name="TableStyleMedium9",
        showFirstColumn=False,
        showLastColumn=False,
        showRowStripes=True,
        showColumnStripes=False,
    )
    ws.add_table(tab)
    ws.freeze_panes = "A2"

    for ci, col_name in enumerate(df.columns, 1):
        col_letter = get_column_letter(ci)
        max_len = len(str(col_name))
        for ri in range(2, max_row + 1):
            v = ws.cell(ri, ci).value
            if v is not None:
                max_len = max(max_len, len(str(v)))
        ws.column_dimensions[col_letter].width = min(max(max_len + 4, 12), 75)


def main() -> None:
    parser = argparse.ArgumentParser(description="Build nobel.xlsx from Wikipedia.")
    parser.add_argument(
        "--countries",
        type=Path,
        default=DEFAULT_COUNTRIES_XLSX,
        help="Path to kg-a/countries.xlsx",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT_XLSX,
        help="Output Excel path",
    )
    args = parser.parse_args()

    info_countries = load_info_countries(args.countries)

    html_bc, ts_bc = fetch_page(URL_BY_COUNTRY)
    html_l, ts_l = fetch_page(URL_LAUREATES)

    doc_bc = html.fromstring(html_bc)
    doc_l = html.fromstring(html_l)

    bc_entries, h3_counts = parse_by_country_sections(doc_bc, info_countries)
    df_by_country = parse_by_country_summary(doc_bc, info_countries, h3_counts)
    df_laureates, df_by_category = parse_laureates_and_categories(doc_l, bc_entries)

    df_sources = pd.DataFrame(
        [
            {"Sheet": "ByCountry", "URL": URL_BY_COUNTRY, "Retrieved": ts_bc},
            {"Sheet": "Laureates", "URL": URL_LAUREATES, "Retrieved": ts_l},
            {"Sheet": "Laureates", "URL": URL_BY_COUNTRY, "Retrieved": ts_bc},
            {"Sheet": "ByCategory", "URL": URL_LAUREATES, "Retrieved": ts_l},
        ],
        columns=["Sheet", "URL", "Retrieved"],
    )

    wb = openpyxl.Workbook()
    wb.remove(wb.active)

    write_sheet_table(wb, "ByCountry", "tblByCountry", df_by_country, {"Laureates": "#,##0"})
    write_sheet_table(wb, "Laureates", "tblLaureates", df_laureates, {"Year": "0"})
    write_sheet_table(wb, "ByCategory", "tblByCategory", df_by_category, {"Count": "#,##0"})
    write_sheet_table(wb, "Sources", "tblSources", df_sources, {})

    wb.save(args.output)

    for sname, df in [
        ("ByCountry", df_by_country),
        ("Laureates", df_laureates),
        ("ByCategory", df_by_category),
        ("Sources", df_sources),
    ]:
        print(f"{sname}: {len(df)} rows")


if __name__ == "__main__":
    main()
