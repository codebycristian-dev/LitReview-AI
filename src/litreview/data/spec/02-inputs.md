## 2. Inputs

- **R-2-01** The engine MUST resolve every input below before the protocol gate G0 (§3.1). The `Required` column states whether the input must be supplied; the `Default` column states the value the engine applies when the input is absent, and that value is then presented in the Phase 0 protocol for approval.

| Input | Required | Default |
|---|---:|---|
| `review_question` | Yes | none |
| `execution_profile` | No | `standard`; options `standard` and `extended` (§3.2). Profiles adjust effort only, never I1–I6, eligibility, uncertainty or source-grounding. |
| `scope` | Yes | none. It MUST list subtopics and MAY list contexts/populations, method families or phenomena (the *approved method families*), and boundaries. |
| `exclusions` | No | None. Each exclusion MUST carry a `visibility` of `hide` (default) or `context`; see §5.3. |
| `publication_window` | No | 2022–2026 inclusive. Partial coverage for the current year. |
| `publication_types` | No | Journal articles, conference papers, preprints, surveys/reviews, technical reports |
| `language` | No | English |
| `sources` | No | Proposed by the engine from the scope and approved in Phase 0 (§3). Sources the user names MUST be kept. The set MUST cover the source classes of §4.1, which also governs how each source is reached. |
| `retrieval_observability` | No | Declared per source, from that source's connectivity probe (§3), and frozen at G0 like every other protocol field. Values: `ordered_counts` (the source exposes an ordered, countable result list), `partial` (order or counts observable for some queries or pages only), `none` (the source is reached through a layer that returns neither result order nor per-query counts, for example a chat web-search summary or an aggregated answer with a few links). A level that is not declared is an unmet G0 effort obligation, not a default: the engine MUST declare it from the connectivity probe before any search, and MUST NOT rest on an undeclared source for any coverage claim. The level governs which per-query counters are required (§3.1, §4.2). Declaring `none` fabricates nothing and authorizes no zero-yield or absence-of-evidence claim. |
| `citation_chasing` | No | `conditional` (default); options `off`, `conditional`, `on`. One round maximum when required. Under `conditional`, the engine MUST apply the recorded trigger rules of §4.6 after initial keyword retrieval and screening. |
| `source_diversity` | No | Applied once at least 5 studies are included: at least 3 publisher families, and no family above 60% of the included studies (§4.1). |
| `query_budget` | No | Approved operational ceiling on distinct queries per subtopic across all sources; it is a resource ceiling, not a scientific adequacy criterion. Initial proposal uses the §4.2 formula: `(mandatory coverage queries for that subtopic) + 2 narrowed queries + 2 contingency queries`, where the mandatory coverage queries are the one-per-applicable-source queries plus one per required subtopic × context cell that those queries do not already carry. Coverage queries and recorded retries never consume the narrowed or contingency margin, so completing mandatory coverage can never exhaust the ceiling. The engine SHOULD stop earlier on the §4.2 saturation heuristic. Exceeding the total ceiling, or using more than two contingency queries, requires §4.5 approval. Mandatory coverage takes precedence over treating the ceiling as a successful stop (§4.2). |
| `bounded_limits` | No | Operational unresolved-eligibility tolerance: at most 10% of unique title/abstract-screened studies (default `max_fraction: 0.10`). The engine MUST preserve study-level IDs, unresolved eligibility clauses, missing evidence and resolution attempts, and MUST assess and disclose potential impact on taxonomy branches or conclusions. The limit does not certify scientific reliability, and changing it requires §4.5 approval (§3.1). |
| `max_papers` | No | No cap. If a cap is set, papers MUST be selected as in §4.4 and the Protocol section MUST state that the set may be incomplete (§7). |
| `section_char_cap` | No | None |
| `taxonomy_mode` | No | `landscape`. Options: `evidence` (included papers only) or `landscape` (also anchor and adjacent references; see §5.3). |
| `anchors_per_leaf` | No | At most 2 |
| `context_per_branch` | No | At most 3 `[X]` citations per level-1 branch (§5.3) |
| `per_query_stop` | No | `20` consecutive screened no-yield results per query or citation-chase seed. It is an operational screening-depth limit only: the engine MUST reset it on new yield, MUST record observed screened and unscreened results, MUST record the stop reason `no_yield_limit`, and MUST NOT infer completeness from it. Any increase requires §4.5 approval (§4.2). |
