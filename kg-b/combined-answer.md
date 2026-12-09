# Top 10 Countries by Nobel Laureates per Million Inhabitants

## Methodology & Data Provenance

- **Laureate counts (B):** Queried directly from `kg-b\graphify-out\graph.json` by the coordinator session (`efce0039-e052-46a6-9c24-23e1bd03fbd4`) for the top 25 countries by total Nobel laureates (`Sheet: ByCountry`, lines L6–L30). `nobel.xlsx` was not read (`graphify.exe` was blocked by Windows Application Control policy).
- **Population figures (A):** Queried via a one-shot `agy -p` command executed in `C:\Users\jamal\OneDrive - Bar-Ilan University - Students\Desktop\GAI\L08\kg-a`, instructed to read ONLY `kg-a\graphify-out\graph.json` for those exact 25 country names (without reading `countries.xlsx` or using the web).
- **Formula:** `per_1m = laureates / (population / 1,000,000)`

## Top 10 Countries by Nobel Laureates per Million Inhabitants

| Country | Laureates (B) | Population (A) | per 1M | Source Session |
|---|---:|---:|---:|---|
| 1. Sweden | 34 | 10,623,148 | 3.20 | coordinator (kg-b graph) / one-shot kg-a (kg-a graph.json) |
| 2. Switzerland | 27 | 9,175,991 | 2.94 | coordinator (kg-b graph) / one-shot kg-a (kg-a graph.json) |
| 3. Austria | 25 | 9,228,795 | 2.71 | coordinator (kg-b graph) / one-shot kg-a (kg-a graph.json) |
| 4. Norway | 14 | 5,646,598 | 2.48 | coordinator (kg-b graph) / one-shot kg-a (kg-a graph.json) |
| 5. Denmark | 14 | 6,044,001 | 2.32 | coordinator (kg-b graph) / one-shot kg-a (kg-a graph.json) |
| 6. United Kingdom | 143 | 69,487,000 | 2.06 | coordinator (kg-b graph) / one-shot kg-a (kg-a graph.json) |
| 7. Ireland | 11 | 5,525,600 | 1.99 | coordinator (kg-b graph) / one-shot kg-a (kg-a graph.json) |
| 8. Hungary | 16 | 9,488,428 | 1.69 | coordinator (kg-b graph) / one-shot kg-a (kg-a graph.json) |
| 9. Germany | 116 | 83,298,787 | 1.39 | coordinator (kg-b graph) / one-shot kg-a (kg-a graph.json) |
| 10. Israel | 14 | 10,310,300 | 1.36 | coordinator (kg-b graph) / one-shot kg-a (kg-a graph.json) |

## Verification Calculations (Calculator Check)

Using `per_1m = laureates / (population / 1,000,000)`:

- **Sweden (#1):**
  - `population / 1,000,000 = 10,623,148 / 1,000,000 = 10.623148`
  - `per_1m = 34 / 10.623148 = 3.200557876...` → **3.20** laureates per 1M inhabitants
- **Israel (#10):**
  - `population / 1,000,000 = 10,310,300 / 1,000,000 = 10.3103`
  - `per_1m = 14 / 10.3103 = 1.357865436...` → **1.36** laureates per 1M inhabitants

## Remaining Ranked Countries (11–25 from Top-25 Laureate Pool)

| Country | Laureates (B) | Population (A) | per 1M | Source Session |
|---|---:|---:|---:|---|
| 11. United States | 426 | 341,784,857 | 1.25 | coordinator (kg-b graph) / one-shot kg-a (kg-a graph.json) |
| 12. Netherlands | 22 | 18,192,693 | 1.21 | coordinator (kg-b graph) / one-shot kg-a (kg-a graph.json) |
| 13. France | 78 | 69,081,996 | 1.13 | coordinator (kg-b graph) / one-shot kg-a (kg-a graph.json) |
| 14. Belgium | 12 | 11,956,868 | 1.00 | coordinator (kg-b graph) / one-shot kg-a (kg-a graph.json) |
| 15. Canada | 30 | 41,798,407 | 0.72 | coordinator (kg-b graph) / one-shot kg-a (kg-a graph.json) |
| 16. Belarus | 6 | 9,056,080 | 0.66 | coordinator (kg-b graph) / one-shot kg-a (kg-a graph.json) |
| 17. Australia | 15 | 27,921,150 | 0.54 | coordinator (kg-b graph) / one-shot kg-a (kg-a graph.json) |
| 18. Poland | 19 | 37,212,000 | 0.51 | coordinator (kg-b graph) / one-shot kg-a (kg-a graph.json) |
| 19. Italy | 21 | 58,946,570 | 0.36 | coordinator (kg-b graph) / one-shot kg-a (kg-a graph.json) |
| 20. Japan | 34 | 122,430,000 | 0.28 | coordinator (kg-b graph) / one-shot kg-a (kg-a graph.json) |
| 21. Ukraine | 7 | 28,500,000 | 0.25 | coordinator (kg-b graph) / one-shot kg-a (kg-a graph.json) |
| 22. Russia | 30 | 146,028,325 | 0.21 | coordinator (kg-b graph) / one-shot kg-a (kg-a graph.json) |
| 23. South Africa | 12 | 63,522,380 | 0.19 | coordinator (kg-b graph) / one-shot kg-a (kg-a graph.json) |
| 24. Spain | 8 | 49,935,642 | 0.16 | coordinator (kg-b graph) / one-shot kg-a (kg-a graph.json) |
| 25. India | 13 | 1,429,404,000 | 0.01 | coordinator (kg-b graph) / one-shot kg-a (kg-a graph.json) |

## Missing Data & Scope Notes

- **Missing population matches among the 25 queried countries:** None (`0 of 25` missing). All 25 countries from `kg-b\graphify-out\graph.json` had an exact population match in `kg-a\graphify-out\graph.json`.
- **Scope note (top-25 cutoff in `kg-b`):** This ranking covers the top 25 countries by total Nobel laureates (`ByCountry` lines L6–L30 in `kg-b\graphify-out\graph.json`). Three additional countries tied at 6 laureates (`Czech Republic`, `Egypt`, `Taiwan`) and smaller countries with fewer than 6 total laureates (e.g., `Iceland` with 3 laureates) were outside the top-25 query scope, so no population figures were queried or invented for them.
