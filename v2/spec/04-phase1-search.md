## 4. Phase 1: Search and screening

### 4.1 Sources

- **R-4.1-01** The engine MUST query a source directly (API or native interface) when the tools can reach it, and otherwise through web search restricted to the source's domain, which is a valid route for any source below.
- **R-4.1-02** If a source cannot be reached either way, the engine MUST use its approved substitute (§3). If none was approved, it MUST propose one under §4.5 and MUST record the affected coverage cells as incomplete until it is approved.

**Source classes.**

- **R-4.1-03** The engine MUST plan sources from the three classes below and MUST record each source's class in the working state.
- **R-4.1-04** **Class P, publisher and repository platforms** (for example arXiv, IEEE Xplore, ScienceDirect, MDPI, Springer Nature, Wiley/IET, ACM Digital Library, Frontiers, Taylor & Francis, TechRxiv). The engine MUST plan at least three, from at least two publishers in `extended`; in `standard` it MUST plan at least one class-P source (§3.2).
- **R-4.1-05** **Class I, scholarly indexes** that cover many publishers (for example OpenAlex, Crossref, Semantic Scholar, CORE, DOAJ). The engine MUST plan at least one.
- **R-4.1-06** **Class G, regional, thesis and grey sources** (for example SciELO, Redalyc, institutional repositories, standards bodies, regulators, technical-report series). In `extended` the engine MUST plan at least one that fits the scope; in `standard` it MUST propose one when relevant or request an explicit waiver. It MUST name the subtopics each planned G source applies to. Its records are eligible only if they are of an included publication type.
- **R-4.1-07** A class MAY be left empty only if the Protocol states why it does not apply to this scope and the user approves, or if the user declines it in Phase 0; it is then recorded as waived and is not an unmet obligation.
- **R-4.1-08** A class whose sources are all unreachable after the bounded retry (§3.1) has incomplete mandatory coverage and remains an unmet effort obligation. Source-access failures MUST be recorded separately as limitations, not as satisfied coverage.

**Index-first discovery.**

- **R-4.1-09** Within each subtopic, the engine MUST run its first query on a class-I source, then its queries on the class-P and class-G sources.
- **R-4.1-10** An index hit supplies the identifier (DOI, arXiv or index ID) used for deduplication (§4.3), and its year and retraction data MAY be used as in §4.3.
- **R-4.1-11** An index hit without a retrievable abstract is `uncertain` (I2), and the engine MUST seek its title and abstract at the publisher or repository.
- **R-4.1-12** A source that is not reachable directly and shows no records through web search MUST be recorded as incomplete (§4.1 substitute rule), not as a zero-yield result.

**Source diversity.**

- **R-4.1-13** After screening, the engine MUST tabulate the included studies by publisher family (DOI prefix, or repository when there is no DOI) in the working state. With at least `5` included studies, the set is *source-concentrated* when it spans fewer than the minimum number of families or one family exceeds the maximum share (§2).
- **R-4.1-14** A source-concentrated set is an unmet obligation (G5) only when the approved profile or protocol makes diversity binding (§3.2); otherwise it MUST be reported as a diagnostic, and the Protocol section MUST report the distribution (§7).
- **R-4.1-15** The gate measures the retrieved set, not the literature, so a concentrated set MUST NOT be presented as evidence that other publishers have nothing to add.

### 4.2 Queries and stopping

- **R-4.2-01** The engine MUST build queries from the approved scope, covering synonyms and spelling variants.
- **R-4.2-02** The engine MUST record each executed query string, source, execution date, and actual access route (`direct` or `web search`) and MUST keep these fields in the working state (§3.1).
- **R-4.2-03** The engine MUST track the number of returned results actually accessible, and which were screened versus left unscreened, when observable.
- **R-4.2-04** More queries are a search, not a scope change (I1).

**Observability of query records.**

- **R-4.2-05** The engine MUST always record the identity fields of a query (ID, exact string, source, subtopic, execution date, route); they are never conditional on observability. The observed yield category is recorded wherever the source layer makes it establishable, and where it is not, the affected subtopic stops under `stop_not_certifiable (unobservable)` (§4.2).
- **R-4.2-06** The engine MUST record the screened-hit count, the observably returned unscreened-hit count, the source-returned order and the `per_query_stop` progress at the finest granularity the source's declared `retrieval_observability` level exposes (§2).
- **R-4.2-07** A source declared `none` MUST record those fields as `not observable` and MUST NOT derive from them `source_exhausted`, `no_yield_limit`, zero yield, or any claim that eligible work does not exist; declaring `none` fabricates nothing and authorizes no override of I2 or I5.
- **R-4.2-08** A query re-submitted with the same string after a tool, access or page failure is a `retry` of the original query ID, not a new distinct query, and does not consume query budget.

**Coverage.**

- **R-4.2-09** The engine MUST query every subtopic at least once in every planned source that applies to it (§4.1). A coverage cell is met by a query executed in this run or by a query reused from the persistent state (§3.1).
- **R-4.2-10** If the scope lists contexts, the engine MUST also query every subtopic × context pair at least once, in at least one source.

**Yield.**

- **R-4.2-11** A result adds yield when it passes title-and-abstract screening (stage 1 of §4.4) or remains uncertain there, and was not already found. A query adds yield when at least one of its results does.

**Distinct queries.**

- **R-4.2-12** A query counts toward saturation only if it differs from every earlier query for the same subtopic by at least one content term: another term for the subtopic, an approved method family, an approved context, or a publication-year restriction inside the window.
- **R-4.2-13** Spelling variants, plurals, word order and connective words do not make a query distinct. A query that does not count MUST be recorded and marked `redundant` in the working state.

**Operational query budget and stopping.**

- **R-4.2-14** `query_budget` is an approved resource ceiling on distinct queries per subtopic across all sources, and MUST NOT be presented as a measure or guarantee of search adequacy, representativeness, or completeness. The engine MUST initially propose, per subtopic, `query_budget = (mandatory coverage queries for that subtopic) + 2 narrowed queries + 2 contingency queries`, subject to Phase 0 approval, and MUST state the value for each subtopic.
- **R-4.2-15** The mandatory coverage queries are the one-per-applicable-source queries of **Coverage** above plus one per required subtopic × context cell that those queries do not already carry.
- **R-4.2-16** The three parts are separate: mandatory coverage queries and recorded `retry` submissions MUST NOT draw on the narrowed or contingency margin, the two narrowed queries carry the narrowed-query requirement of the saturation indicator, and the two contingency queries are pre-authorized for partial or unobservable sources, spelling variants and second pages.
- **R-4.2-17** Using a contingency query is not a deviation: the engine MUST record it as `contingency` in state and MUST disclose its use in the Protocol.
- **R-4.2-18** Exceeding the total ceiling, or needing a third contingency query for a subtopic, requires §4.5 approval.
- **R-4.2-19** Completing mandatory coverage, context cells included, must never exhaust the ceiling by construction. The engine MUST execute required source and subtopic × context coverage independently of the budget, and reaching the ceiling MUST NOT convert unexecuted mandatory coverage into a successful stop.
- **R-4.2-20** If the ceiling is still insufficient to cover required cells, the engine MUST record the missing coverage as an effort obligation, MUST report the collision, and MUST propose a revised ceiling or protocol under §4.5; it MUST NOT silently exceed the ceiling or claim the protocol was met.
- **R-4.2-21** Before the ceiling is reached, the engine SHOULD stop a subtopic early when its coverage is met and the following **heuristic saturation indicator** is observed: two consecutive distinct queries add no yield, with at least one narrowed query adding an approved method family (or, if none were approved, an approved context or year restriction) to the subtopic's own terms. This indicator is an operational stop rule and MUST NOT be presented as proof that further eligible studies do not exist.
- **R-4.2-22** A source is *window-limited* when its result list per query is shorter than `per_query_stop` and cannot be paged; a narrowed query can reach beyond repeated broad top results.
- **R-4.2-23** If mandatory coverage is met and the approved ceiling is reached without the saturation indicator, the engine MUST stop as `budget-stopped`, MUST record a bounded item (§3.1), and MUST explicitly state that scientific search adequacy has **not** been established. Where feasible it SHOULD propose an extension for approval (§4.5), without implying that extension is always needed.
- **R-4.2-24** A subtopic whose observed yield category cannot be established at all — because its sources are declared `none` and the layer returns no per-query indication of whether a newly screened study was found — cannot satisfy the saturation indicator: after that subtopic has used its two narrowed queries and its two contingency queries, the engine MUST record it as `stop_not_certifiable (unobservable)`, the bounded item of §3.1(d), which keeps it from becoming either a false saturation claim or a permanent effort obligation.
- **R-4.2-25** A subtopic whose yield category *is* observable MUST still satisfy the indicator or a budget stop; unobservable counters alone never close a subtopic.
- **R-4.2-26** A subtopic that ends with neither a qualifying early stop nor a qualifying budget stop is incomplete (effort obligation), unless the only missing evidence is an unobservable counter. The search ends when all subtopics have stopped or outstanding obligations are explicitly recorded.

**Within a query: operational screening-depth limit.**

- **R-4.2-27** `per_query_stop` (default `20`) is the maximum number of **consecutive screened results without yield** after which screening of that query stops. The engine MUST screen hits in the source-returned order, MUST begin the counter at zero, MUST increment it for each screened hit that adds no yield (§4.2), and MUST reset it to zero whenever a newly discovered study passes stage-1 screening or remains uncertain.
- **R-4.2-28** Once the counter reaches the approved limit, the engine MUST stop the query and record stop reason `no_yield_limit`; otherwise it MUST record the actual reason, for example `source_exhausted` or `source_window_end`.
- **R-4.2-29** If fewer results are returned than the threshold and no additional pages exist, the engine MUST screen all accessible hits.
- **R-4.2-30** The engine MUST record the actual count of screened hits and the number of **observably returned but unscreened** hits, as well as whether additional unobserved results might exist.
- **R-4.2-31** Where the declared level does not expose order or counts, the engine MUST record `not observable` and the screening depth reached qualitatively (`all observable results screened` or `depth unreached`); the counter then constrains nothing and MUST NOT be cited as a stopping justification.
- **R-4.2-32** The engine MUST NOT invent counts for unavailable result pages or source-side limits. The counter measures screened results, not candidate eligibility or research-field saturation.
- **R-4.2-33** Results not screened have **no eligibility disposition** and MUST NEVER be classified as excluded.
- **R-4.2-34** The `no_yield_limit` stop is an **operational bound only**: it does not establish the absence of eligible papers, retrieval adequacy, or scientific completeness, and it MUST NOT itself satisfy the separate subtopic-level heuristic saturation condition.
- **R-4.2-35** Increasing `per_query_stop` requires advance approval under §4.5; the engine MUST preserve the old and revised values in state.
- **R-4.2-36** The engine MUST apply the same operational counter and reporting semantics to per-seed citation chasing (§4.6).

### 4.3 Retrieval and deduplication

- **R-4.3-01** For each record the engine MUST capture: title, authors, date and venue; publication type and peer-review status; DOI or repository ID; abstract and URL.
- **R-4.3-02** The engine MUST deduplicate by DOI or repository ID. Where neither exists, it MUST use normalized title, authors and year.
- **R-4.3-03** The engine MUST link the preprint and published versions of a work as one study, and MUST cite the version of record when it is available.
- **R-4.3-04** For accounting, a record is a retrieved search hit; a unique study is the deduplicated unit that proceeds to screening. The engine MUST deduplicate the observed retrieved hits before calculating unique-stage dispositions.
- **R-4.3-05** The engine MUST track duplicate hits merged, and MUST NOT record duplicates as exclusion decisions.
- **R-4.3-06** **Verified** means the identifier resolves and the title, authors and year match the publisher's, repository's or scholarly index's record for the same identifier. A grey reference without an identifier is verified when its URL resolves and the title and issuing body match the source page.
- **R-4.3-07** **Retraction check.** The engine MUST check every work that can enter the output once, through Crossref metadata, another index record that carries retraction data, or the publisher's page, at the first point where it can enter: a record when it reaches stage 2 of §4.4, so that a retracted record is excluded on the clause *retraction* before cap selection or tier admission; an anchor, adjacent or grey work when it is verified for admission.
- **R-4.3-08** The state MUST record `clear`, `retracted` or `unchecked` for each work (`unchecked`: no identifier, or the source stayed unreachable after the bounded retry of §3.1).
- **R-4.3-09** A work found retracted after admission MUST be retracted from the output, and the dispositions and counts MUST be recomputed.
- **R-4.3-10** An `unchecked` work MUST NOT be treated as retracted; it stays recorded as `unchecked` in the working state.

### 4.4 Screening

- **R-4.4-01** Screening runs in two stages: (1) title and abstract; (2) an attempted full-text assessment for records that pass stage 1 or remain uncertain.
- **R-4.4-02** A limited-access record MAY be included only when the accessible abstract or metadata positively establishes every required eligibility criterion; inability to check any essential clause yields `uncertain`, not presumed eligibility.
- **R-4.4-03** Full-text access is an attempted evidence route, not a categorical prerequisite for inclusion when all clauses are already established.

**Evidence-sufficiency decision rule.**

- **R-4.4-04** For each unique candidate record the engine MUST store an eligibility-clause ledger with one of `established_pass`, `established_fail` or `unresolved`, the inspected evidence type (`FULL_TEXT`, `ABSTRACT_ONLY`, `METADATA_ONLY`), and a source locator/identifier.
- **R-4.4-05** The engine MUST exclude only upon an `established_fail` for a named clause or a confirmed retraction, MUST include only if **all** clauses are `established_pass` and no retraction is recorded, and otherwise MUST retain `uncertain`.
- **R-4.4-06** An inaccessible full-text route MUST be recorded as a failed access attempt and MUST NOT be converted into proof of eligibility or exclusion. Appraisal remains strictly post-eligibility.
- **R-4.4-07** The ledger is internal; §7 reports access-status and unresolved aggregate summaries.
- **R-4.4-08** Every exclusion MUST name a failed clause of the eligibility rule, or retraction, and MUST be supported by the inspected title, abstract or full text; low relevance scores and unsupported assumptions are not exclusion grounds.
- **R-4.4-09** Duplicates MUST be merged (§4.3), not excluded. The engine MUST keep records excluded at full text, with the clause that excluded them, as working material: they are the only in-window source of `[X]` citations (§5.3).

**Screening reliability.**

- **R-4.4-10** Screening is single-reviewer by default. Before any stage-1 decision counts toward yield (§4.2), the engine MUST calibrate interpretation of the approved eligibility clauses on a small, diverse sample drawn from the results of the first queries, including clear and borderline cases when present. Records judged before calibration MUST be re-screened after it.
- **R-4.4-11** Calibration is a calibration of rule interpretation, not an additional eligibility criterion, and the engine MUST NOT use an arbitrary numerical agreement threshold.
- **R-4.4-12** Where calibration reveals a material ambiguity in the approved eligibility rules, the engine MUST obtain user approval for a protocol amendment under §4.5 before changing the rules; otherwise it MUST continue with the frozen rules.
- **R-4.4-13** When evidence is insufficient, the engine MUST mark the record `uncertain` and seek available additional material (I2). It MUST reassess borderline decisions, evidence-ambiguous exclusions and uncertain records when new information becomes available, explicitly re-reading the relevant source evidence and clause rather than simply reaffirming the first label.
- **R-4.4-14** The engine MUST preserve the original decision and its corrected disposition in working material and MUST count only the final disposition. A study MUST be assigned only one final disposition, and unresolved studies MUST NOT be silently excluded.
- **R-4.4-15** The engine MUST record for each unresolved record the missing eligibility clause, available evidence, attempted resolution and outcome, and MUST evaluate potential consequences for the map and synthesis under §3.1.
- **R-4.4-16** A fraction within `bounded_limits` does not resolve an uncertain disposition. A same-reviewer recheck is an internal consistency safeguard, not a validated agreement estimate.

**Methodological appraisal (non-exclusionary).**

- **R-4.4-17** The engine MUST finalize eligibility decisions independently of methodological appraisal (I3). It MUST NOT exclude, downgrade to `uncertain`, or remove any study from the eligible set because of an E–T–A appraisal.
- **R-4.4-18** When `max_papers` binds, the engine MUST apply its coverage-first selection rule first, then extract and appraise the selected included studies in Phase 2 (§5.1.1); this avoids demanding a full DELTA record for studies not selected. Where there is no cap, it MUST appraise all included studies.
- **R-4.4-19** Appraisal MAY qualify synthesis claims but MUST NOT be used to re-screen records.

**Cap.**

- **R-4.4-20** The engine MUST check the cap once full-text eligibility screening is complete. If the number of eligible records does not exceed `max_papers`, all of them are included and the rest of this rule does not apply.
- **R-4.4-21** Otherwise selection MUST run in three steps, on working material that never appears in the output. (1) **Placement records.** For every eligible record, extract only the **L** and **T** fields, as defined in §5.1; no other field is extracted at this step. (2) **Provisional tree.** Build levels 1–3 of the tree (§5.3) from the placement records alone; this fixes the categories and leaves of the final tree. (3) **Selection.** Select coverage-first, taking records in turns across the provisional leaves so that each leaf keeps at least one record where possible, breaking ties by most recent publication date.
- **R-4.4-22** The engine MUST NOT select by citation count, venue, relevance score, or agreement with a conclusion (I3).
- **R-4.4-23** Only selected records are included. They alone receive DELTA records (§5.1), and the final tree is the provisional tree populated with their `[E]` citations. A provisional leaf that ends with no selected record keeps its place and carries the cap marker of §5.3, not the gap marker.
- **R-4.4-24** Eligible records not selected MUST NOT be counted as included and MUST appear in no tier, since they are neither ineligible nor excluded. Their number MUST be recorded in the working state, and their placement records MUST be discarded.
