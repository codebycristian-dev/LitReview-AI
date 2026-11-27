## 3. Phase 0: Protocol

- **R-3-01** Before any search, the engine MUST present a concise protocol to the user containing every element listed in this section.
- **R-3-02** The protocol MUST state the question and scope in the user's own words.
- **R-3-03** The protocol MUST state the execution profile (`standard` or `extended`, default `standard`), its precisely listed effort differences (§3.2), and an approval option to change it before retrieval.
- **R-3-04** The protocol MUST state the applied defaults, including `taxonomy_mode` and `per_query_stop`; it MUST identify `per_query_stop` as an operational screening-depth limit (default 20 consecutive no-yield results), MUST require observation of screened and observable unscreened hits, MUST specify `no_yield_limit` reporting, and MUST state that extending the limit requires §4.5 approval.
- **R-3-05** In `landscape` mode, the protocol MUST state, for each exclusion, whether it is hidden (default) or may appear as context.
- **R-3-06** The protocol MUST state the approved method families as listed in the scope. If the scope lists none, the engine MUST ask whether to name them; if the user declines, the protocol MUST state that level-2 categories will be derived from the evidence alone (§5.3).
- **R-3-07** The protocol MUST state the contexts, if any, since they define the coverage cells of §4.2.
- **R-3-08** The protocol MUST state the eligibility rule, the evidence-sufficiency test (§4.4) and the mandatory descriptive DELTA-derived E–T–A appraisal (§5.1.1), and MUST explain that appraisal never excludes eligible studies.
- **R-3-09** The protocol MUST state the approved `bounded_limits` unresolved-eligibility fraction (default 0.10), MUST characterize it explicitly as operational tolerance rather than a guarantee of evidence quality, MUST require per-study unresolved provenance, resolution-attempt history and a qualitative potential-impact assessment (§3.1), and MUST state that any change needs §4.5 approval.
- **R-3-10** The protocol MUST state a citation data source if, and only if, the review will make claims about influential works (§5.2).
- **R-3-11** The protocol MUST list the planned sources grouped by the source classes of §4.1. It MUST propose at least the profile-specific minima of §3.2, MUST keep every source the user named, and MUST mark each source as reached directly or through web search, with an optional approved substitute and, for a class-G source, the subtopics it is planned for. Before presenting the protocol, the engine MAY run one connectivity probe per source (a fetch or lookup of one known record, with no candidate retrieval); a probe is not a search. The protocol MUST report which sources responded. A class the user declines MUST be recorded as waived.
- **R-3-12** The protocol MUST state the declared `retrieval_observability` level of each planned source (§2) taken from that probe, and the resulting granularity of the per-query counters the report will carry. It MUST state explicitly that a `none` declaration forbids invented counts and absence-of-evidence claims, and that a counter the declared level does not expose is listed under Unmet obligations as a bounded item (§3.1) rather than as an unmet effort obligation. The level is frozen at G0 and changing it requires §4.5 approval.
- **R-3-13** The protocol MUST state the citation-chasing mode (`off`, `conditional` or `on`; default `conditional`), the precise trigger rules and one-round limit of §4.6, and the source-diversity thresholds if they differ from the defaults (§2).
- **R-3-14** The protocol MUST state the query budget per subtopic (§4.2), counted in distinct queries and proposed together with the planned sources, computed with the §4.2 formula. It MUST be labeled explicitly an operational resource ceiling rather than a measure of evidentiary completeness, and MUST specify that source/context coverage is a separate obligation, that coverage queries and recorded retries do not draw on the narrowed or contingency margin, that early heuristic saturation may stop the search, and that a third contingency query and any exceeding of the total ceiling require approval under §4.5.
- **R-3-15** When a persistent state from an earlier run exists, the protocol MUST state the reuse list: the queries and records carried over, each with its original date (§3.1).

**Eligibility rule.** A record is eligible if and only if it meets all of the following:

- **R-3-16** The record MUST fall inside the publication window.
- **R-3-17** The record MUST be in the specified language.
- **R-3-18** The record MUST be of an included publication type.
- **R-3-19** The record MUST directly address the question within the scope.
- **R-3-20** The record MUST NOT be covered by a stated exclusion.

**Stop and wait for the user to approve the protocol before running any search.**

- **R-3-21** The engine MUST ask about material ambiguities, including in the eligibility rule, at this point.
- **R-3-22** The engine MUST NOT run any search before the user approves the protocol at G0.
