# Graph Report - kg-a  (2026-12-09)

## Corpus Check
- Corpus is ~7,402 words - fits in a single context window. You may not need a graph.

## Summary
- 329 nodes · 1139 edges · 8 communities
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS · INFERRED: 4 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Africa & Population Sheet
- Asia & Info Sheet
- North America & Caribbean
- European Countries & Territories
- Area Sheet & Special Territories
- Oceania & Pacific Territories
- ETL Pipeline & Workbook Sources
- South America & Territories

## God Nodes (most connected - your core abstractions)
1. `Sheet: Info` - 279 edges
2. `Sheet: Area` - 278 edges
3. `Sheet: Population` - 242 edges
4. `Africa` - 63 edges
5. `Asia` - 60 edges
6. `Europe` - 60 edges
7. `North America` - 46 edges
8. `Oceania` - 39 edges
9. `South America` - 17 edges
10. `main()` - 11 edges

## Surprising Connections (you probably didn't know these)
- `parse_population()` --references--> `Sheet: Population`  [INFERRED]
  build_countries.py → graphify-out/converted/countries_22812207.md
- `parse_area()` --references--> `Sheet: Area`  [INFERRED]
  build_countries.py → graphify-out/converted/countries_22812207.md
- `build_info_df()` --references--> `Sheet: Info`  [INFERRED]
  build_countries.py → graphify-out/converted/countries_22812207.md
- `write_sheet_table()` --references--> `countries.xlsx`  [INFERRED]
  build_countries.py → graphify-out/converted/countries_22812207.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **countries.xlsx Workbook and Four Worksheets** — graphify_out_converted_countries_22812207_countries_xlsx, graphify_out_converted_countries_22812207_sheet_population, graphify_out_converted_countries_22812207_sheet_area, graphify_out_converted_countries_22812207_sheet_info, graphify_out_converted_countries_22812207_sheet_sources [EXTRACTED 1.00]
- **Wikipedia Data Sources Catalogued in Sources Sheet** — graphify_out_converted_countries_22812207_sheet_sources, graphify_out_converted_countries_22812207_source_wikipedia_population, graphify_out_converted_countries_22812207_source_wikipedia_area, graphify_out_converted_countries_22812207_source_wikipedia_continents, graphify_out_converted_countries_22812207_source_wikipedia_capitals [EXTRACTED 1.00]
- **World Continents Referenced in Info Sheet** — graphify_out_converted_countries_22812207_sheet_info, graphify_out_converted_countries_22812207_continent_africa, graphify_out_converted_countries_22812207_continent_asia, graphify_out_converted_countries_22812207_continent_europe, graphify_out_converted_countries_22812207_continent_north_america, graphify_out_converted_countries_22812207_continent_oceania, graphify_out_converted_countries_22812207_continent_south_america [EXTRACTED 1.00]

## Communities (8 total, 0 thin omitted)

### Community 0 - "Africa & Population Sheet"
Cohesion: 0.06
Nodes (61): Algeria, Angola, Benin, Botswana, Burkina Faso, Burundi, Cameroon, Cape Verde (+53 more)

### Community 1 - "Asia & Info Sheet"
Cohesion: 0.07
Nodes (60): Abkhazia, Afghanistan, Akrotiri and Dhekelia, Armenia, Ashmore and Cartier Islands, Azerbaijan, Bahrain, Bangladesh (+52 more)

### Community 2 - "North America & Caribbean"
Cohesion: 0.04
Nodes (45): Anguilla, Antigua and Barbuda, Aruba, Bahamas, Barbados, Belize, Bermuda, Bonaire (+37 more)

### Community 3 - "European Countries & Territories"
Cohesion: 0.05
Nodes (39): Åland, Andorra, Belarus, Belgium, Bosnia and Herzegovina, Bulgaria, Europe, Croatia (+31 more)

### Community 4 - "Area Sheet & Special Territories"
Cohesion: 0.05
Nodes (38): Adélie Land, Albania, Antarctica, Argentine Antarctica, Australian Antarctic Territory, Austria, British Antarctic Territory, Chilean Antarctic Territory (+30 more)

### Community 5 - "Oceania & Pacific Territories"
Cohesion: 0.05
Nodes (38): American Samoa, Australia, Baker Island, Clipperton Island, Oceania, Cook Islands, Coral Sea Islands, Fiji (+30 more)

### Community 6 - "ETL Pipeline & Workbook Sources"
Cohesion: 0.13
Nodes (16): build_info_df(), clean_text(), fetch_page(), main(), normalize_country(), parse_area(), parse_capitals(), parse_continents() (+8 more)

### Community 7 - "South America & Territories"
Cohesion: 0.12
Nodes (17): Argentina, Bolivia, Bouvet Island, Brazil, Chile, Colombia, South America, Ecuador (+9 more)

## Knowledge Gaps
- **20 isolated node(s):** `Adélie Land`, `Antarctica`, `Argentine Antarctica`, `Australian Antarctic Territory`, `British Antarctic Territory` (+15 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 28 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Sheet: Area` connect `Area Sheet & Special Territories` to `Africa & Population Sheet`, `Asia & Info Sheet`, `North America & Caribbean`, `European Countries & Territories`, `Oceania & Pacific Territories`, `ETL Pipeline & Workbook Sources`, `South America & Territories`?**
  _High betweenness centrality (0.374) - this node is a cross-community bridge._
- **What connects `Adélie Land`, `Antarctica`, `Argentine Antarctica` to the rest of the system?**
  _20 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Africa & Population Sheet` be split into smaller, more focused modules?**
  _Cohesion score 0.06284153005464481 - nodes in this community are weakly interconnected._
- **Why does `Sheet: Info` connect `Asia & Info Sheet` to `Africa & Population Sheet`, `North America & Caribbean`, `European Countries & Territories`, `Area Sheet & Special Territories`, `Oceania & Pacific Territories`, `ETL Pipeline & Workbook Sources`, `South America & Territories`?**
  _High betweenness centrality (0.356) - this node is a cross-community bridge._
- **Should `Asia & Info Sheet` be split into smaller, more focused modules?**
  _Cohesion score 0.06610169491525424 - nodes in this community are weakly interconnected._
- **Why does `Sheet: Population` connect `Africa & Population Sheet` to `Asia & Info Sheet`, `North America & Caribbean`, `European Countries & Territories`, `Area Sheet & Special Territories`, `Oceania & Pacific Territories`, `ETL Pipeline & Workbook Sources`, `South America & Territories`?**
  _High betweenness centrality (0.218) - this node is a cross-community bridge._
- **Should `North America & Caribbean` be split into smaller, more focused modules?**
  _Cohesion score 0.044444444444444446 - nodes in this community are weakly interconnected._