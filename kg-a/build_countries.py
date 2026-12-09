"""Build countries.xlsx from Wikipedia country tables.

Usage:
    uv run --with pandas --with lxml --with openpyxl --with requests build_countries.py
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
from pathlib import Path
import re

from lxml import html
import openpyxl
from openpyxl.styles import Font
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo
import pandas as pd
import requests

USER_AGENT = "CountriesKGBuilder/1.0 (Bar-Ilan University GAI L08 coursework; Python requests)"
HEADERS = {"User-Agent": USER_AGENT}

URL_POPULATION = "https://en.wikipedia.org/wiki/List_of_countries_and_dependencies_by_population"
URL_AREA = "https://en.wikipedia.org/wiki/List_of_countries_and_dependencies_by_area"
URL_CONTINENT = (
    "https://en.wikipedia.org/wiki/List_of_sovereign_states_and_dependent_territories_by_continent"
)
URL_CAPITALS = "https://en.wikipedia.org/wiki/List_of_national_capitals"

SCRIPT_DIR = Path(__file__).resolve().parent
DEFAULT_OUTPUT_XLSX = SCRIPT_DIR / "countries.xlsx"

COUNTRY_NAME_ALIASES = {
    "Czechia": "Czech Republic",
    "Côte d'Ivoire": "Ivory Coast",
    "Ivory Coast (Côte d'Ivoire)": "Ivory Coast",
    "Cabo Verde": "Cape Verde",
    "Cabo Verde (Cape Verde)": "Cape Verde",
    "Congo": "Republic of the Congo",
    "Congo, Republic of the": "Republic of the Congo",
    "Congo, Democratic Republic of the": "Democratic Republic of the Congo",
    "DR Congo": "Democratic Republic of the Congo",
    "East Timor": "Timor-Leste",
    "Timor-Leste (East Timor)": "Timor-Leste",
    "Federated States of Micronesia": "Micronesia",
    "Micronesia, Federated States of": "Micronesia",
    "Gambia, The": "Gambia",
    "The Gambia": "Gambia",
    "Bahamas, The": "Bahamas",
    "The Bahamas": "Bahamas",
    "Korea, North": "North Korea",
    "Korea, South": "South Korea",
    "State of Palestine": "Palestine",
    "Palestinian territories": "Palestine",
    "People's Republic of China": "China",
    "Republic of China (Taiwan)": "Taiwan",
    "Republic of Ireland": "Ireland",
    "Russian Federation": "Russia",
    "Syrian Arab Republic": "Syria",
    "United States of America": "United States",
    "Vatican City (Holy See)": "Vatican City",
    "Holy See": "Vatican City",
    "São Tomé and Príncipe (Sao Tome and Principe)": "São Tomé and Príncipe",
    "Eswatini (Swaziland)": "Eswatini",
    "Myanmar (Burma)": "Myanmar",
    "Macao": "Macau",
    "Åland Islands": "Åland",
    "Saint-Barthélemy": "Saint Barthélemy",
    "Collectivity of Saint Martin": "Saint Martin",
    "Saint Martin (France)": "Saint Martin",
    "Sint Maarten (Netherlands)": "Sint Maarten",
    "Curaçao (Netherlands)": "Curaçao",
    "Aruba (Netherlands)": "Aruba",
    "Bonaire (Netherlands)": "Bonaire",
    "Saba (Netherlands)": "Saba",
    "Sint Eustatius (Netherlands)": "Sint Eustatius",
    "Hong Kong (China)": "Hong Kong",
    "Macau (China)": "Macau",
    "Macao (China)": "Macau",
    "Puerto Rico (US)": "Puerto Rico",
    "Guam (US)": "Guam",
    "American Samoa (US)": "American Samoa",
    "Northern Mariana Islands (US)": "Northern Mariana Islands",
    "U.S. Virgin Islands (US)": "U.S. Virgin Islands",
    "United States Virgin Islands": "U.S. Virgin Islands",
    "Greenland (Denmark)": "Greenland",
    "Faroe Islands (Denmark)": "Faroe Islands",
    "French Polynesia (France)": "French Polynesia",
    "New Caledonia (France)": "New Caledonia",
    "Wallis and Futuna (France)": "Wallis and Futuna",
    "Saint Pierre and Miquelon (France)": "Saint Pierre and Miquelon",
    "Bermuda (UK)": "Bermuda",
    "Cayman Islands (UK)": "Cayman Islands",
    "Gibraltar (UK)": "Gibraltar",
    "Falkland Islands (UK)": "Falkland Islands",
    "British Virgin Islands (UK)": "British Virgin Islands",
    "Turks and Caicos Islands (UK)": "Turks and Caicos Islands",
    "Anguilla (UK)": "Anguilla",
    "Montserrat (UK)": "Montserrat",
    "Pitcairn Islands (UK)": "Pitcairn Islands",
    "Isle of Man (UK)": "Isle of Man",
    "Jersey (UK)": "Jersey",
    "Guernsey (UK)": "Guernsey",
    "Cook Islands (NZ)": "Cook Islands",
    "Niue (NZ)": "Niue",
    "Tokelau (NZ)": "Tokelau",
    "Christmas Island (Australia)": "Christmas Island",
    "Cocos (Keeling) Islands (Australia)": "Cocos (Keeling) Islands",
    "Norfolk Island (Australia)": "Norfolk Island",
    "Western Sahara (disputed)": "Western Sahara",
    "Sahrawi Arab Democratic Republic": "Western Sahara",
    "Republic of Abkhazia": "Abkhazia",
    "Republic of Artsakh": "Artsakh",
    "Turkish Republic of Northern Cyprus": "Northern Cyprus",
    "Pridnestrovian Moldavian Republic": "Transnistria",
    "Republic of South Ossetia": "South Ossetia",
    "Republic of Somaliland": "Somaliland",
    "Republic of Kosovo": "Kosovo",
}

SKIP_NAMES = {"world", "earth", "total"}


def fetch_page(url: str) -> tuple[str, str]:
    resp = requests.get(url, headers=HEADERS, timeout=30)
    resp.raise_for_status()
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    return resp.text, ts


def clean_text(raw: str) -> str:
    txt = re.sub(r"\[.*?\]", "", raw)
    txt = txt.replace("\xa0", " ")
    return " ".join(txt.split()).strip()


def normalize_country(raw: str) -> str:
    txt = clean_text(raw)
    # Remove trailing parenthetical sovereignty qualifiers like "(UK)", "(France)", "(US)", etc.
    txt = re.sub(
        r"\s*\((?:UK|US|USA|France|Denmark|Netherlands|Norway|Australia|NZ|New Zealand|China|Finland|Portugal|Spain|disputed|unrecognized|partially recognized|de facto)[^)]*\)\s*$",
        "",
        txt,
        flags=re.IGNORECASE,
    ).strip()
    return COUNTRY_NAME_ALIASES.get(txt, txt)


def parse_population(doc) -> pd.DataFrame:
    tbl = doc.xpath("//table[contains(@class, 'wikitable')]")[0]
    rows = []
    seen = set()
    for tr in tbl.xpath(".//tr")[1:]:
        cells = tr.xpath("./th|./td")
        if len(cells) < 4:
            continue
        country = normalize_country("".join(cells[0].itertext()))
        if not country or country.lower() in SKIP_NAMES:
            continue
        pop_txt = clean_text("".join(cells[1].itertext())).replace(",", "")
        m = re.match(r"^(\d+)", pop_txt)
        if not m:
            continue
        pop_val = int(m.group(1))
        date_txt = clean_text("".join(cells[3].itertext()))
        if country in seen:
            continue
        seen.add(country)
        rows.append({"Country": country, "Population": pop_val, "Date": date_txt})
    df = pd.DataFrame(rows, columns=["Country", "Population", "Date"])
    return df.sort_values(by=["Population", "Country"], ascending=[False, True]).reset_index(
        drop=True
    )


def parse_area(doc) -> pd.DataFrame:
    tbl = doc.xpath("//table[contains(@class, 'wikitable')]")[0]
    rows = []
    seen = set()
    for tr in tbl.xpath(".//tr")[1:]:
        cells = tr.xpath("./th|./td")
        if len(cells) < 3:
            continue
        country = normalize_country("".join(cells[1].itertext()))
        if not country or country.lower() in SKIP_NAMES:
            continue
        area_txt = clean_text("".join(cells[2].itertext())).replace(",", "")
        m = re.match(r"^(\d+(?:\.\d+)?)", area_txt)
        if not m:
            continue
        area_val = round(float(m.group(1)))
        if country in seen:
            continue
        seen.add(country)
        rows.append({"Country": country, "Area_km2": int(area_val)})
    df = pd.DataFrame(rows, columns=["Country", "Area_km2"])
    return df.sort_values(by=["Area_km2", "Country"], ascending=[False, True]).reset_index(
        drop=True
    )


def parse_continents(doc) -> dict[str, set[str]]:
    continent_names = ["Africa", "Asia", "Europe", "North America", "Oceania", "South America"]
    country_continents: dict[str, set[str]] = {}

    for h in doc.xpath("//div[contains(@class, 'mw-heading')]/h2"):
        htext = clean_text("".join(h.itertext()))
        matched_cont = next((c for c in continent_names if c.lower() == htext.lower()), None)
        if not matched_cont:
            continue
        parent_div = h.getparent()
        nxt = parent_div.getnext()
        while nxt is not None and not (
            nxt.tag == "div" and "mw-heading" in (nxt.get("class") or "") and nxt.xpath("./h2")
        ):
            for tbl in ([nxt] if nxt.tag == "table" else nxt.xpath(".//table")):
                if "wikitable" not in (tbl.get("class") or ""):
                    continue
                for tr in tbl.xpath(".//tr")[1:]:
                    cells = tr.xpath("./th|./td")
                    if not cells:
                        continue
                    first_cell = cells[0]
                    raw_first = clean_text("".join(first_cell.itertext()))
                    if not raw_first or "↓" in raw_first or "↑" in raw_first:
                        continue
                    # Extract common name before "–" / "—" or from first link
                    links = [
                        a
                        for a in first_cell.xpath(".//a[not(ancestor::sup)]")
                        if (a.get("href") or "").startswith("https://en.wikipedia.org/wiki/")
                        and not (a.get("href") or "").endswith(".svg")
                        and clean_text("".join(a.itertext()))
                    ]
                    common_name = clean_text("".join(links[0].itertext())) if links else raw_first.split("–")[0].strip()
                    country = normalize_country(common_name)
                    if not country or country.lower() in SKIP_NAMES:
                        continue
                    country_continents.setdefault(country, set()).add(matched_cont)
            nxt = nxt.getnext()

    return country_continents


def parse_capitals(doc) -> dict[str, list[str]]:
    tbl = doc.xpath("//table[contains(@class, 'wikitable')]")[0]
    capitals: dict[str, list[str]] = {}
    current_country: str | None = None
    remaining_rowspan = 0

    for tr in tbl.xpath(".//tr")[1:]:
        cells = tr.xpath("./th|./td")
        if not cells:
            continue
        city = clean_text("".join(cells[0].itertext()))
        if not city or city in ("—", "-", "–"):
            if remaining_rowspan > 0:
                remaining_rowspan -= 1
            continue

        if remaining_rowspan > 0 and len(cells) < 2:
            country = current_country
            remaining_rowspan -= 1
        elif len(cells) >= 2:
            country = normalize_country("".join(cells[1].itertext()))
            rs = int(cells[1].get("rowspan") or 1)
            current_country = country
            remaining_rowspan = max(rs - 1, 0)
        else:
            continue

        if country:
            capitals.setdefault(country, [])
            if city not in capitals[country]:
                capitals[country].append(city)

    return capitals


def build_info_df(
    country_continents: dict[str, set[str]], capitals: dict[str, list[str]]
) -> pd.DataFrame:
    records = []
    for country in sorted(country_continents.keys()):
        continent = " / ".join(sorted(country_continents[country]))
        cap_list = capitals.get(country, [])
        capital = "; ".join(cap_list) if cap_list else None
        records.append({"Country": country, "Continent": continent, "Capital": capital})
    return pd.DataFrame(records, columns=["Country", "Continent", "Capital"])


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
    parser = argparse.ArgumentParser(description="Build countries.xlsx from Wikipedia.")
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT_XLSX,
        help="Output Excel path",
    )
    args = parser.parse_args()

    html_pop, ts_pop = fetch_page(URL_POPULATION)
    html_area, ts_area = fetch_page(URL_AREA)
    html_cont, ts_cont = fetch_page(URL_CONTINENT)
    html_cap, ts_cap = fetch_page(URL_CAPITALS)

    df_pop = parse_population(html.fromstring(html_pop))
    df_area = parse_area(html.fromstring(html_area))
    country_continents = parse_continents(html.fromstring(html_cont))
    capitals = parse_capitals(html.fromstring(html_cap))
    df_info = build_info_df(country_continents, capitals)

    df_sources = pd.DataFrame(
        [
            {"Sheet": "Population", "URL": URL_POPULATION, "Retrieved": ts_pop},
            {"Sheet": "Area", "URL": URL_AREA, "Retrieved": ts_area},
            {"Sheet": "Info", "URL": URL_CONTINENT, "Retrieved": ts_cont},
            {"Sheet": "Info", "URL": URL_CAPITALS, "Retrieved": ts_cap},
        ],
        columns=["Sheet", "URL", "Retrieved"],
    )

    wb = openpyxl.Workbook()
    wb.remove(wb.active)

    write_sheet_table(wb, "Population", "tblPopulation", df_pop, {"Population": "#,##0"})
    write_sheet_table(wb, "Area", "tblArea", df_area, {"Area_km2": "#,##0"})
    write_sheet_table(wb, "Info", "tblInfo", df_info, {})
    write_sheet_table(wb, "Sources", "tblSources", df_sources, {})

    wb.save(args.output)

    for sname, df in [
        ("Population", df_pop),
        ("Area", df_area),
        ("Info", df_info),
        ("Sources", df_sources),
    ]:
        print(f"{sname}: {len(df)} rows")


if __name__ == "__main__":
    main()
