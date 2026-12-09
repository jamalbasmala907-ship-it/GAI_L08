# Token Cost Comparison & Break-Even Analysis

## Comparison Table

| method | cost per question | answer (full / partial) |
| --- | --- | --- |
| Direct read of both Excel files (`kg-a/countries.xlsx` & `kg-b/nobel.xlsx`) | N/A | full |
| Querying both knowledge graphs (`kg-a/graphify-out/graph.json` & `kg-b/graphify-out/graph.json`) | N/A | full (all 5 countries and numbers matched the direct Excel query) |
| Building both graphs (one-time: `kg-a` + `kg-b`) | 0 input / 0 output tracked tokens (`cost.json` one-time total) | — (one-time build) |

### Measurement Notes

- **Per-question token costs (`N/A`):** As recorded in `measure.md` (rows `9 · קריאה ישירה` and `10 · דרך הגרף`), Antigravity CLI (`agy`) does not display a live token counter in the terminal UI, so exact per-question token counts for both direct Excel reads and knowledge graph queries are recorded as `N/A`.
- **One-time build cost (`cost.json` & `GRAPH_REPORT.md`):** Both `kg-a/graphify-out/cost.json` (run `2026-12-09T18:31:21Z`, 2 files) and `kg-b/graphify-out/cost.json` (run `2026-12-09T18:00:31Z`, 2 files) exist and report `total_input_tokens: 0` and `total_output_tokens: 0`, matching `Token cost: 0 input · 0 output` in both `GRAPH_REPORT.md` files (because extraction ran without billed external API calls logged to `cost.json`). For scale context, `GRAPH_REPORT.md` reports ~7,402 words (329 nodes, 1,139 edges) for `kg-a` and ~5,614 words (478 nodes, 1,392 edges) for `kg-b` (~13,016 words combined), noting that both fit inside a single context window.
- **Answer completeness:** Both methods returned the exact same full top-5 answer: Faroe Islands (17.98), Saint Lucia (10.86), Iceland (7.54), Sweden (3.20), and Switzerland (2.94) Nobel laureates per million inhabitants.

## Break-Even

$$\text{break\_even\_questions} = \frac{\text{build\_cost}}{\text{direct\_cost} - \text{graph\_cost}}$$

- **Actual build cost from our files:** `0` tracked input tokens and `0` tracked output tokens across `kg-a/graphify-out/cost.json` and `kg-b/graphify-out/cost.json` (though in-session semantic extraction over the ~13,016-word combined corpus still consumed unmeasured agent session tokens).
- **Why an exact numeric break-even cannot be computed here:** Because Antigravity CLI (`agy`) does not expose live per-turn token counts, both `direct_cost` and `graph_cost` are `N/A` in `measure.md`, leaving the per-question savings term `(direct_cost - graph_cost)` unknown.
- **How break-even behaves once query costs are measured:** A graph pays off on tokens only when `graph_cost < direct_cost`, breaking even once the number of questions exceeds `build_cost / (direct_cost - graph_cost)`. For example, if building both graphs costs 20,000 tokens and each query saves 4,000 tokens (`direct_cost - graph_cost = 4,000`), the graph breaks even after 5 questions; conversely, if `graph_cost >= direct_cost`, the graph never breaks even on token count alone.

## When Would You Build a Graph?

I would build a knowledge graph when a large, multi-file corpus will be queried repeatedly so that the one-time build cost is amortized across many questions where targeted subgraph retrieval uses far fewer tokens than reading raw source files. I would also build one when questions require linking entities across separate sources, tracing structural relationships, or preserving complete structured metadata without risking missed rows or context-window truncation. Conversely, for small corpora like `kg-a` and `kg-b` (~13,016 words combined) or one-off analytical queries that already fit comfortably in a single context window, direct reading is faster and avoids unnecessary upfront build overhead.
