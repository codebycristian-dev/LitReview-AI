## 3. Phase 0: Protocol

**R-3-01** Before searching, the engine MUST present a concise protocol containing:

- **R-3-02** the question and scope, in the user's own words;
- **R-3-03** the execution profile (`standard` or `extended`, default `standard`), its precisely listed effort differences (§3.2), and an approval option to change it before retrieval;
- **R-3-04** the applied defaults, including `taxonomy_mode` and `per_query_stop`; identify `per_query_stop` as an operational screening-depth limit (default 20 consecutive no-yield results), require observation of screened and observable unscreened hits, specify `no_yield_limit` reporting, and state that extending the limit requires §4.5 approval;
- **R-3-05** in `landscape` mode, for each exclusion, whether it is hidden (default) or may appear as context;
- **R-3-06** the approved method families, as listed in the scope. If the scope lists none, ask whether to name them. If the user declines, state that level-2 categories will be derived from the evidence alone (§5.3);
- **R-3-07** the contexts, if any, since they define the coverage cells of §4.2;
- **R-3-08** the eligibility rule, the evidence-sufficiency test (§4.4), and the mandatory descriptive DELTA-derived E–T–A appraisal (§5.1.1), explaining that appraisal never excludes eligible studies;
- **R-3-09** the approved `bounded_limits` unresolved-eligibility fraction (default 0.10), explicitly characterized as operational tolerance rather than a guarantee of evidence quality; require per-study unresolved provenance, resolution-attempt history, and a qualitative potential-impact assessment (§3.1). Any change needs §4.5 approval;
- **R-3-10** a citation data source, only if the review will make claims about influential works (§5.2);
- **R-3-11** the planned sources, grouped by the source classes of §4.1. Propose at least the profile-specific minima of §3.2, keep every source the user named, and mark each source as reached directly or through web search, with an optional approved substitute and, for a class-G source, the subtopics it is planned for. Before presenting the protocol, one connectivity probe per source (a fetch or lookup of one known record, with no candidate retrieval) is allowed and is not a search; report which sources responded. A class the user declines is recorded as waived;
- **R-3-12** the declared `retrieval_observability` level of each planned source (§2), taken from that probe, and the resulting granularity of the per-query counters the report will carry. State explicitly that a `none` declaration forbids invented counts and absence-of-evidence claims, and that a counter the declared level does not expose is listed under Unmet obligations as a bounded item (§3.1) rather than as an unmet effort obligation; the level is frozen at G0 and changing it requires §4.5 approval;
- **R-3-13** the citation-chasing mode (`off`, `conditional`, or `on`; default `conditional`), the precise trigger rules and one-round limit of §4.6, and the source-diversity thresholds if they differ from the defaults (§2);
- **R-3-14** the query budget per subtopic (§4.2), counted in distinct queries and proposed together with the planned sources, computed with the §4.2 formula and stated per subtopic, explicitly labeled an operational resource ceiling rather than a measure of evidentiary completeness; specify that source/context coverage is a separate obligation, that coverage queries and recorded retries do not draw on the narrowed or contingency margin, that early heuristic saturation may stop the search, that a third contingency query and any exceeding of the total ceiling require approval under §4.5;
- **R-3-15** when a persistent state from an earlier run exists, the reuse list: the queries and records carried over, each with its original date (§3.1).

**R-3-16** **Eligibility rule.** A record MUST be treated as eligible if it meets all of the following:

- **R-3-17** it falls inside the publication window;
- **R-3-18** it is in the specified language;
- **R-3-19** it is of an included publication type;
- **R-3-20** it directly addresses the question within the scope;
- **R-3-21** it is not covered by a stated exclusion.

**R-3-22** **Stop and wait for the user to approve the protocol before running any search.** The engine MUST NOT run any search before that approval, and MUST ask about material ambiguities, including in the eligibility rule, at this point.
