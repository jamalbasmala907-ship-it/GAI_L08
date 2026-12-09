# Graph Report - kg-b  (2026-12-09)

## Corpus Check
- Corpus is ~5,614 words - fits in a single context window. You may not need a graph.

## Summary
- 478 nodes · 1392 edges · 32 communities (27 shown, 5 thin omitted)
- Extraction: 83% EXTRACTED · 17% INFERRED · 0% AMBIGUOUS · INFERRED: 232 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- US & Medicine Laureates
- Chemistry & Israel Laureates
- ByCountry Summary Table
- Physics, France & Russia
- Nobel Excel Builder Script
- Japan & Norway Laureates
- Literature & 2015 Prizes
- UK, 2016 & 2024 Prizes
- Germany, 2021 & 2026 Prizes
- Peace Laureates & Orgs
- Economic Sciences & 2010/2022
- Dataset Schema & 2012 Prizes
- 2005 Nobel Laureates
- 2020 Nobel Laureates
- 2002 Nobel Laureates
- 2003 Nobel Laureates
- 2025 Nobel Laureates
- 2019 Nobel Laureates
- 2018 Nobel Laureates
- 2001 Nobel Laureates
- South Asia Peace Laureates
- 2011 Peace Co-Laureates
- 2018 Peace Co-Laureates
- China Nobel Laureates
- 2001 UN & Ghana Peace
- 2021 Press Freedom Peace
- South Korea Laureates
- Belarus Literature Laureate
- Colombia Peace Laureate
- Ethiopia Peace Laureate
- Kenya Peace Laureate
- Netherlands & OPCW Peace

## God Nodes (most connected - your core abstractions)
1. `United States (426 laureates)` - 137 edges
2. `Sheet: ByCountry` - 85 edges
3. `Physics (231 laureates)` - 73 edges
4. `Chemistry (202 laureates)` - 70 edges
5. `Physiology or Medicine (235 laureates)` - 67 edges
6. `Economic Sciences (101 laureates)` - 58 edges
7. `United Kingdom (143 laureates)` - 41 edges
8. `Peace (144 laureates)` - 39 edges
9. `Sheet: Laureates` - 33 edges
10. `Literature (123 laureates)` - 28 edges

## Surprising Connections (you probably didn't know these)
- `Sheet: ByCountry` --references--> `Nobel Prize Dataset (nobel.xlsx)`  [EXTRACTED]
  graphify-out/converted/nobel_622da880.md → graphify-out/converted/nobel_622da880.md  _Bridges community 11 → community 2_
- `Sheet: ByCountry` --references--> `Australia (15 laureates)`  [EXTRACTED]
  graphify-out/converted/nobel_622da880.md → graphify-out/converted/nobel_622da880.md  _Bridges community 2 → community 12_
- `Sheet: ByCountry` --references--> `Austria (25 laureates)`  [EXTRACTED]
  graphify-out/converted/nobel_622da880.md → graphify-out/converted/nobel_622da880.md  _Bridges community 2 → community 6_
- `Sheet: ByCountry` --references--> `Bangladesh (1 laureates)`  [EXTRACTED]
  graphify-out/converted/nobel_622da880.md → graphify-out/converted/nobel_622da880.md  _Bridges community 2 → community 9_
- `Sheet: ByCountry` --references--> `Belarus (6 laureates)`  [EXTRACTED]
  graphify-out/converted/nobel_622da880.md → graphify-out/converted/nobel_622da880.md  _Bridges community 2 → community 27_

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Six Nobel Prize Categories** — graphify_out_converted_nobel_622da880_category_physiology_or_medicine, graphify_out_converted_nobel_622da880_category_physics, graphify_out_converted_nobel_622da880_category_chemistry, graphify_out_converted_nobel_622da880_category_peace, graphify_out_converted_nobel_622da880_category_literature, graphify_out_converted_nobel_622da880_category_economic_sciences [EXTRACTED 1.00]
- **Nobel Dataset Workbook Sheets** — graphify_out_converted_nobel_622da880_sheet_bycountry, graphify_out_converted_nobel_622da880_sheet_laureates, graphify_out_converted_nobel_622da880_sheet_bycategory, graphify_out_converted_nobel_622da880_sheet_sources [EXTRACTED 1.00]
- **International Organizations Awarded Nobel Peace Prize (No Country Listed)** — graphify_out_converted_nobel_622da880_laureate_united_nations, graphify_out_converted_nobel_622da880_laureate_international_atomic_energy_agency, graphify_out_converted_nobel_622da880_laureate_grameen_bank, graphify_out_converted_nobel_622da880_laureate_intergovernmental_panel_on_climate_change, graphify_out_converted_nobel_622da880_laureate_european_union, graphify_out_converted_nobel_622da880_laureate_international_campaign_to_abolish_nuclear_weapons, graphify_out_converted_nobel_622da880_laureate_world_food_programme [INFERRED 0.95]

## Communities (32 total, 5 thin omitted)

### Community 0 - "US & Medicine Laureates"
Cohesion: 0.08
Nodes (60): Physiology or Medicine (235 laureates), Sweden (34 laureates), United States (426 laureates), Adam Riess (2011, Physics), Al Gore (2007, Peace), Andrew Fire (2006, Physiology or Medicine), Arvid Carlsson (2000, Physiology or Medicine), Barry Barish (2017, Physics) (+52 more)

### Community 1 - "Chemistry & Israel Laureates"
Cohesion: 0.11
Nodes (37): Chemistry (202 laureates), Denmark (14 laureates), Israel (14 laureates), Aaron Ciechanover (2004, Chemistry), Ada Yonath (2009, Chemistry), Arieh Warshel (2013, Chemistry), Avram Hershko (2004, Chemistry), Barack Obama (2009, Peace) (+29 more)

### Community 2 - "ByCountry Summary Table"
Cohesion: 0.06
Nodes (36): Algeria (2 laureates), Argentina (5 laureates), Azerbaijan (1 laureates), Brazil (1 laureates), Bulgaria (1 laureates), Chile (2 laureates), Costa Rica (1 laureates), Cyprus (1 laureates) (+28 more)

### Community 3 - "Physics, France & Russia"
Cohesion: 0.12
Nodes (34): Physics (231 laureates), France (78 laureates), New Zealand (3 laureates), Russia (30 laureates), Alain Aspect (2022, Physics), Alan J. Heeger (2000, Chemistry), Alan MacDiarmid (2000, Chemistry), Albert Fert (2007, Physics) (+26 more)

### Community 4 - "Nobel Excel Builder Script"
Cohesion: 0.14
Nodes (10): fetch_page(), load_info_countries(), main(), norm_text(), parse_by_country_sections(), parse_by_country_summary(), parse_category_from_text(), parse_laureates_and_categories() (+2 more)

### Community 5 - "Japan & Norway Laureates"
Cohesion: 0.13
Nodes (28): Japan (34 laureates), Norway (14 laureates), Edvard Moser (2014, Physiology or Medicine), Eric Betzig (2014, Chemistry), Françoise Barré-Sinoussi (2008, Physiology or Medicine), Harald zur Hausen (2008, Physiology or Medicine), Hiroshi Amano (2014, Physics), Isamu Akasaki (2014, Physics) (+20 more)

### Community 6 - "Literature & 2015 Prizes"
Cohesion: 0.12
Nodes (24): Literature (123 laureates), Austria (25 laureates), Canada (30 laureates), Hungary (16 laureates), Ireland (11 laureates), Turkey (3 laureates), Alice Munro (2013, Literature), Angus Deaton (2015, Economic Sciences) (+16 more)

### Community 7 - "UK, 2016 & 2024 Prizes"
Cohesion: 0.16
Nodes (24): Poland (19 laureates), United Kingdom (143 laureates), Ben Feringa (2016, Chemistry), Bengt R. Holmström (2016, Economic Sciences), Daron Acemoglu (2024, Economic Sciences), David Baker (2024, Chemistry), David J. Thouless (2016, Physics), Demis Hassabis (2024, Chemistry) (+16 more)

### Community 8 - "Germany, 2021 & 2026 Prizes"
Cohesion: 0.13
Nodes (23): Belgium (12 laureates), Germany (116 laureates), Italy (21 laureates), Abdulrazak Gurnah (2021, Literature), Ardem Patapoutian (2021, Physiology or Medicine), Benjamin List (2021, Chemistry), David Julius (2021, Physiology or Medicine), David MacMillan (2021, Chemistry) (+15 more)

### Community 9 - "Peace Laureates & Orgs"
Cohesion: 0.13
Nodes (20): Peace (144 laureates), Bangladesh (1 laureates), Egypt (6 laureates), Finland (5 laureates), Iran (2 laureates), Tunisia (2 laureates), Ukraine (7 laureates), Venezuela (2 laureates) (+12 more)

### Community 10 - "Economic Sciences & 2010/2022"
Cohesion: 0.20
Nodes (19): Economic Sciences (101 laureates), Spain (8 laureates), Akira Suzuki (2010, Chemistry), Annie Ernaux (2022, Literature), Ben Bernanke (2022, Economic Sciences), Christopher A. Pissarides (2010, Economic Sciences), Dale T. Mortensen (2010, Economic Sciences), David Card (2021, Economic Sciences) (+11 more)

### Community 11 - "Dataset Schema & 2012 Prizes"
Cohesion: 0.22
Nodes (14): Alvin E. Roth (2012, Economic Sciences), Brian K. Kobilka (2012, Chemistry), European Union (2012, Peace), John B. Gurdon (2012, Physiology or Medicine), Lloyd S. Shapley (2012, Economic Sciences), Robert J. Lefkowitz (2012, Chemistry), Shinya Yamanaka (2012, Physiology or Medicine), Nobel Prize Dataset (nobel.xlsx) (+6 more)

### Community 12 - "2005 Nobel Laureates"
Cohesion: 0.27
Nodes (13): Australia (15 laureates), Barry Marshall (2005, Physiology or Medicine), Harold Pinter (2005, Literature), John L. Hall (2005, Physics), Richard R. Schrock (2005, Chemistry), Robert Aumann (2005, Economic Sciences), Robert H. Grubbs (2005, Chemistry), Robin Warren (2005, Physiology or Medicine) (+5 more)

### Community 13 - "2020 Nobel Laureates"
Cohesion: 0.26
Nodes (13): Andrea M. Ghez (2020, Physics), Charles M. Rice (2020, Physiology or Medicine), Emmanuelle Charpentier (2020, Chemistry), Harvey J. Alter (2020, Physiology or Medicine), Jennifer Doudna (2020, Chemistry), Louise Glück (2020, Literature), Michael Houghton (2020, Physiology or Medicine), Paul Milgrom (2020, Economic Sciences) (+5 more)

### Community 14 - "2002 Nobel Laureates"
Cohesion: 0.28
Nodes (13): Daniel Kahneman (2002, Economic Sciences), H. Robert Horvitz (2002, Physiology or Medicine), Jimmy Carter (2002, Peace), John B. Fenn (2002, Chemistry), John Sulston (2002, Physiology or Medicine), Koichi Tanaka (2002, Chemistry), Kurt Wüthrich (2002, Chemistry), Masatoshi Koshiba (2002, Physics) (+5 more)

### Community 15 - "2003 Nobel Laureates"
Cohesion: 0.26
Nodes (12): South Africa (12 laureates), Alexei Abrikosov (2003, Physics), Anthony James Leggett (2003, Physics), Clive Granger (2003, Economic Sciences), J. M. Coetzee (2003, Literature), Paul Lauterbur (2003, Physiology or Medicine), Peter Agre (2003, Chemistry), Peter Mansfield (2003, Physiology or Medicine) (+4 more)

### Community 16 - "2025 Nobel Laureates"
Cohesion: 0.35
Nodes (11): Jordan (1 laureates), Fred Ramsdell (2025, Physiology or Medicine), Joel Mokyr (2025, Economic Sciences), Mary E. Brunkow (2025, Physiology or Medicine), Omar M. Yaghi (2025, Chemistry), Peter Howitt (2025, Economic Sciences), Philippe Aghion (2025, Economic Sciences), Richard Robson (2025, Chemistry) (+3 more)

### Community 17 - "2019 Nobel Laureates"
Cohesion: 0.36
Nodes (11): Switzerland (27 laureates), Abhijit Banerjee (2019, Economic Sciences), Akira Yoshino (2019, Chemistry), Didier Queloz (2019, Physics), Esther Duflo (2019, Economic Sciences), Jim Peebles (2019, Physics), John B. Goodenough (2019, Chemistry), M. Stanley Whittingham (2019, Chemistry) (+3 more)

### Community 18 - "2018 Nobel Laureates"
Cohesion: 0.33
Nodes (11): Arthur Ashkin (2018, Physics), Donna Strickland (2018, Physics), Frances H. Arnold (2018, Chemistry), George Smith (2018, Chemistry), Greg Winter (2018, Chemistry), Gérard Mourou (2018, Physics), James P. Allison (2018, Physiology or Medicine), Paul Romer (2018, Economic Sciences) (+3 more)

### Community 19 - "2001 Nobel Laureates"
Cohesion: 0.35
Nodes (11): Carl Wieman (2001, Physics), Eric Allin Cornell (2001, Physics), George Akerlof (2001, Economic Sciences), Joseph Stiglitz (2001, Economic Sciences), Leland H. Hartwell (2001, Physiology or Medicine), Michael Spence (2001, Economic Sciences), Paul Nurse (2001, Physiology or Medicine), Tim Hunt (2001, Physiology or Medicine) (+3 more)

### Community 20 - "South Asia Peace Laureates"
Cohesion: 0.40
Nodes (5): India (13 laureates), Pakistan (2 laureates), Kailash Satyarthi (2014, Peace), Malala Yousafzai (2014, Peace), Navi Pillay (2026, Peace)

### Community 21 - "2011 Peace Co-Laureates"
Cohesion: 0.60
Nodes (5): Liberia (2 laureates), Yemen (1 laureates), Ellen Johnson Sirleaf (2011, Peace), Leymah Gbowee (2011, Peace), Tawakel Karman (2011, Peace)

### Community 22 - "2018 Peace Co-Laureates"
Cohesion: 0.50
Nodes (4): Democratic Republic of the Congo (1 laureates), Iraq (1 laureates), Denis Mukwege (2018, Peace), Nadia Murad (2018, Peace)

### Community 23 - "China Nobel Laureates"
Cohesion: 0.67
Nodes (3): China (3 laureates), Liu Xiaobo (2010, Peace), Mo Yan (2012, Literature)

### Community 24 - "2001 UN & Ghana Peace"
Cohesion: 0.67
Nodes (3): Ghana (1 laureates), Kofi Annan (2001, Peace), United Nations (2001, Peace)

### Community 25 - "2021 Press Freedom Peace"
Cohesion: 0.67
Nodes (3): Philippines (1 laureates), Dmitry Muratov (2021, Peace), Maria Ressa (2021, Peace)

### Community 26 - "South Korea Laureates"
Cohesion: 0.67
Nodes (3): South Korea (3 laureates), Han Kang (2024, Literature), Kim Dae-jung (2000, Peace)

## Knowledge Gaps
- **35 isolated node(s):** `Czech Republic (6 laureates)`, `Taiwan (6 laureates)`, `Argentina (5 laureates)`, `Romania (4 laureates)`, `Iceland (3 laureates)` (+30 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 45 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **5 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `United States (426 laureates)` connect `US & Medicine Laureates` to `Chemistry & Israel Laureates`, `ByCountry Summary Table`, `Physics, France & Russia`, `Japan & Norway Laureates`, `Literature & 2015 Prizes`, `UK, 2016 & 2024 Prizes`, `Germany, 2021 & 2026 Prizes`, `Economic Sciences & 2010/2022`, `Dataset Schema & 2012 Prizes`, `2005 Nobel Laureates`, `2020 Nobel Laureates`, `2002 Nobel Laureates`, `2003 Nobel Laureates`, `2025 Nobel Laureates`, `2019 Nobel Laureates`, `2018 Nobel Laureates`, `2001 Nobel Laureates`?**
  _High betweenness centrality (0.322) - this node is a cross-community bridge._
- **What connects `Czech Republic (6 laureates)`, `Taiwan (6 laureates)`, `Argentina (5 laureates)` to the rest of the system?**
  _35 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `US & Medicine Laureates` be split into smaller, more focused modules?**
  _Cohesion score 0.08022598870056497 - nodes in this community are weakly interconnected._
- **Why does `Sheet: ByCountry` connect `ByCountry Summary Table` to `US & Medicine Laureates`, `Chemistry & Israel Laureates`, `Physics, France & Russia`, `Japan & Norway Laureates`, `Literature & 2015 Prizes`, `UK, 2016 & 2024 Prizes`, `Germany, 2021 & 2026 Prizes`, `Peace Laureates & Orgs`, `Economic Sciences & 2010/2022`, `Dataset Schema & 2012 Prizes`, `2005 Nobel Laureates`, `2003 Nobel Laureates`, `2025 Nobel Laureates`, `2019 Nobel Laureates`, `South Asia Peace Laureates`, `2011 Peace Co-Laureates`, `2018 Peace Co-Laureates`, `China Nobel Laureates`, `2001 UN & Ghana Peace`, `2021 Press Freedom Peace`, `South Korea Laureates`, `Belarus Literature Laureate`, `Colombia Peace Laureate`, `Ethiopia Peace Laureate`, `Kenya Peace Laureate`, `Netherlands & OPCW Peace`?**
  _High betweenness centrality (0.275) - this node is a cross-community bridge._
- **Should `Chemistry & Israel Laureates` be split into smaller, more focused modules?**
  _Cohesion score 0.1111111111111111 - nodes in this community are weakly interconnected._
- **Why does `Physics (231 laureates)` connect `Physics, France & Russia` to `US & Medicine Laureates`, `Chemistry & Israel Laureates`, `Japan & Norway Laureates`, `Literature & 2015 Prizes`, `UK, 2016 & 2024 Prizes`, `Germany, 2021 & 2026 Prizes`, `Dataset Schema & 2012 Prizes`, `2005 Nobel Laureates`, `2020 Nobel Laureates`, `2002 Nobel Laureates`, `2003 Nobel Laureates`, `2019 Nobel Laureates`, `2018 Nobel Laureates`, `2001 Nobel Laureates`?**
  _High betweenness centrality (0.073) - this node is a cross-community bridge._
- **Should `ByCountry Summary Table` be split into smaller, more focused modules?**
  _Cohesion score 0.05555555555555555 - nodes in this community are weakly interconnected._