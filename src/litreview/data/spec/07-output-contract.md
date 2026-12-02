## 7. Output: `InputGatedEvidence.md`

- **R-7-01** The engine MUST deliver exactly one file, `InputGatedEvidence.md`, containing the six numbered sections below in this order.
- **R-7-02** **1. Protocol.** As approved in Phase 0, or as revised under §4.5. The engine MUST identify the approved execution profile and waivers, and MUST report structural, factual-source and interpretation verification separately. It MUST list the sources by class with the route used for each and any waived class, MUST state the approved citation-chasing mode, trigger decisions by subtopic, whether required chasing ran and any limitations, and MUST give one line with the number of included studies per publisher family.
- **R-7-03** **2. Taxonomy tree.** As specified in §5.3. It MUST precede the narrative so that it orients the reader.
- **R-7-04** **3. Literature review.** The narrative from Phase 3.
- **R-7-05** **4. Next-search worklist.** A short, forward-looking list of at most 12 lines under four headings. *Open work*: required chase seeds not yet read, the candidates awaiting abstracts and the unresolved records, each by ID or short title, taken from the unmet obligations. *Gaps*: tree branches or subtopics with no `[E]` citation, or whose only drawn citations are `{sim}`, or whose included papers are all not drawn, named as unassessed and never as absent. *Terms to try*: up to 8 terms or phrases that occur in included papers' titles, abstracts or table rows and are not approved scope terms or method families. *Where to look*: sources or venues in which included papers cluster that were not planned sources.
- **R-7-06** Every item of the worklist MUST be a proposal: nothing in it changes the protocol until approved under §4.5, and it MUST make no claim of absence (I5). It MUST list no past query string, count, exclusion or screening decision from the working state; these belong only to the distinct Protocol provenance summary, not the forward-looking worklist. When the status is `PROTOCOL_MET` and no tree branch is unassessed, the engine MUST write `None proposed`.
- **R-7-07** **5. Paper table.** One row per DELTA record, with columns: ID, title, authors, year, venue, publication type, peer-review status, D, E, L, T, key finding, limitations, E–T–A appraisal (three labels with concise grounded rationale), access status, identifier.
- **R-7-08** **6. BibTeX.** Every cited entry, in a fenced `bibtex` block. It is the single bibliographic source of truth: citation keys map to the inline citations, and no separate reference list is kept. The engine MUST tag each entry's tier with `keywords = {evidence|anchor|adjacent|grey}`.

**Search provenance and aggregate screening summary (mandatory, within Protocol).**

- **R-7-09** The engine MUST supply a compact Markdown table with one row **per executed or explicitly reused distinct query**: query ID, exact query string, subtopic, source, execution date, route, observed screened count, observable unscreened count, and stop reason.
- **R-7-10** Counters MUST follow the source's declared `retrieval_observability` level (§2, §4.2): use `not observable (declared none|partial)` where the level exposes nothing, and reserve `unknown` for a counter the level exposes and the run did not recover. For a source declared `none`, the stop reason MUST be `not observable`, or `stop_not_certifiable (unobservable)` when the stop is decided at subtopic level (§4.2).
- **R-7-11** The engine MUST include citation-chase routes and seeds in a separate short table when performed, and MUST include observed aggregate counts of hits, duplicates, title/abstract exclusions, stage-2 exclusions, unresolved, eligible, capped-but-not-selected and included studies, emitting only observed counts and no invented reconciliation. Where no applicable source exposes a countable pool, it MUST report the reconciliation base as `undefined_by_environment` (§3.1) rather than filling it with `unknown` placeholders.
- **R-7-12** The engine MUST preserve record-level screening judgments and individual exclusion reasons in working state, not in the report. If the table's identity fields (ID, exact string, subtopic, source, date, route) cannot be produced from actual state, it MUST report a G1 unmet obligation and `PROTOCOL_PARTIAL`; a counter the declared level does not expose is instead the bounded item of rule (d) (§3.1), listed under Unmet obligations.
- **R-7-13** The engine MUST NOT claim external reproducibility, and MUST state that replaying queries later may produce different results.

**Factual and interpretive assurance disclosure (mandatory, within Protocol).**

- **R-7-14** If SI-01 was used, the engine MUST disclose `semantic_assessment` mode and its limits; model-assessed evidence is never independent checking.
- **R-7-15** The engine MUST give three independent fields: `structural_verification`, `source_claim_check`, and `scientific_interpretation_check`. For source-claim checks it MUST distinguish source-accessible/locator-grounded from independently rechecked, specifying the checked claim IDs and evidence locators when checks really occurred.
- **R-7-16** The engine MUST NOT let `PROTOCOL_MET` imply that factual or interpretive verification happened. Neither a machine schema validator nor the model's own source rereading is an independent reviewer.

**Per-query screening-depth disclosure.**

- **R-7-17** In the Protocol section the engine MUST report the approved `per_query_stop` value, the count of queries (and required citation-chase seeds) stopped with `no_yield_limit`, and observed screened/unscreened hit totals where measurable.
- **R-7-18** The engine MUST state which sources were declared unobservable and therefore carry no counter, MUST state when the source did not expose further hits, and MUST NOT estimate them. It MUST report any approved extension and its reason.
- **R-7-19** The engine MUST present a `no_yield_limit` stop as an operational decision only, never as a statement of scientific adequacy, completeness, or exclusion of unscreened studies.

**Unresolved-eligibility disclosure.**

- **R-7-20** In the Protocol section the engine MUST state the approved `bounded_limits` fraction and its operational (not evidentiary) role, the observed numerator and denominator, the ratio, or `undefined` if there are no screened unique studies, or `undefined_by_environment` when no applicable source exposes a countable pool (§3.1, G2), and whether the bound was exceeded.
- **R-7-21** Without publishing the record-level screening log, the engine MUST identify any `potentially consequential` or `indeterminate` unresolved studies by stable ID or short title, MUST name the affected subtopics or conclusions and limitations, and MUST summarize attempted resolution at a high level. Full decision and attempt histories MUST be preserved in working state only.
- **R-7-22** The engine MUST distinguish an unresolved study from an excluded or included study, and MUST NOT interpret a compliant proportion as proof of trustworthy or comprehensive evidence. Any amended limit MUST be approved and recorded in the Protocol.

**Query-budget disclosure.**

- **R-7-23** In the Protocol section the engine MUST identify the approved distinct-query ceiling per subtopic with its composition (applicable sources + subtopic × context cells + narrowed + contingency), whether each subtopic stopped on the heuristic saturation indicator, on budget exhaustion, or as `stop_not_certifiable (unobservable)`, any contingency queries used, any unexecuted mandatory coverage, and any proposed extension.
- **R-7-24** The engine MUST NOT let a budget stop support a claim of exhaustive or scientifically adequate retrieval.

**Completion status.**

- **R-7-25** The engine MUST state `PROTOCOL_MET`, `PROTOCOL_MET_BOUNDED` or `PROTOCOL_PARTIAL`, the verification mode, the state medium and the scope line (§3.1), at the top of the Protocol section.
- **R-7-26** Under the status the engine MUST give two separate lists: **Unmet obligations**, each marked effort or bounded (empty only for `PROTOCOL_MET`), and **Recorded limits**, items that do not change the status, such as the access level of each paper, identifier-derived years, authors or venues not retrieved, and the reviewer and verification mode.
- **R-7-27** For `PROTOCOL_PARTIAL` and `PROTOCOL_MET_BOUNDED` the engine MUST avoid definitive absence-of-evidence claims for the affected portions.
- **R-7-28** The status MUST agree with G0–G5 (§3.1).

**Accounting schema (minimum; detailed study-level state remains internal; aggregate counts are emitted in the Protocol provenance summary).**

- **R-7-29** The engine MUST record counts for observed retrieved hits, duplicate hits merged, unique studies identified, unique studies left unscreened at stage 1 (if any), unique studies screened at title/abstract, stage-1 exclusions, studies advanced to stage 2, full-text exclusions, unresolved eligibility (with numerator, unique title/abstract-screened denominator, ratio, impact tags, and resolution-attempt records), eligible studies before any cap, eligible-but-not-selected under `max_papers`, and included studies.
- **R-7-30** The engine MUST summarize full-text exclusions by named clause and retraction, and MUST ensure reason counts total the full-text exclusion count.
- **R-7-31** For each query or chase seed the engine MUST retain observed screened-hit counts, observably returned unscreened-hit counts, and stop reason (`no_yield_limit` when applicable), each only at the granularity the source's declared `retrieval_observability` level exposes (§4.2); for a query stopped early it MUST report observable unscreened hits separately; if unique-study deduplication of those hits is unavailable, it MUST NOT fold raw hit counts into unique-study equations.
- **R-7-32** The engine MUST NEVER estimate counts hidden by an API, inaccessible pages, result caps, or unavailable pagination; it MUST describe those limits instead.

**Accounting reconciliation (on the working state).**

- **R-7-33** With fully observed and deduplicated retrieved hits, the engine MUST verify `retrieved hits = duplicate hits merged + unique studies identified`.
- **R-7-34** The engine MUST verify `unique studies identified = unscreened unique studies + title/abstract screened unique studies`.
- **R-7-35** The engine MUST verify `title/abstract screened = title/abstract excluded + advanced to stage 2`.
- **R-7-36** The engine MUST verify `advanced to stage 2 = full-text excluded + unresolved + eligible before cap` only if every advanced study received a final disposition; otherwise it MUST add a separately reported `pending stage-2 assessment` count.
- **R-7-37** The engine MUST verify `eligible before cap = included + cap-not-selected`.
- **R-7-38** The engine MUST ensure a study never contributes to two terminal dispositions.
- **R-7-39** If retrieval is only partially observable or full-text counts use other unit definitions, the engine MUST state the limitation explicitly and MUST reconcile only observed, comparable units. Where no applicable source exposes a countable pool, it MUST mark the reconciliation base `undefined_by_environment`, keep every observed count, and report the missing equality as a bounded item (§3.1) rather than as a failed equation.
- **R-7-40** The engine MUST NOT include a record-level screening log or separate methods record, and MUST NOT deliver additional files. The mandatory compact query-level provenance and aggregate screening summary belong in the Protocol section; they are not a record-level screening log. The worklist (item 4) is none of these: it proposes work and records no past query, count or exclusion. The working state of §3.1 is not a deliverable.

### Final check

- **R-7-41** Before delivery the engine MUST confirm each item below. A failed `[V]` item means `state_valid = false` (§3.1). A failed `[C]` item that is an effort obligation means `PROTOCOL_PARTIAL`, and one that is a bounded item (§3.1) means `PROTOCOL_MET_BOUNDED` unless it exceeds its limit. Each failure MUST be stated as an unmet obligation.
- **R-7-42** `[V]` the completion status, verification mode, state medium and scope line match the recorded gates, coverage and validator report (a `machine` scope line lists exactly the checks the validator reported); bounded retries did not silently change approved sources or evidence access.
- **R-7-43** `[V]` each of invariants I1–I6 holds.
- **R-7-44** `[V]` profile, source minima, waivers, and any binding publisher-diversity rule agree with the approved G0 protocol; no profile change bypassed §4.5.
- **R-7-45** `[V]` every final inclusion has all eligibility clauses positively established in its source-grounded ledger, regardless of access status; every unresolved clause leaves the record uncertain, and appraisal cannot modify a disposition.
- **R-7-46** `[C]` every actually executed/reused distinct query appears with its query ID, exact string, subtopic, date, source and route in the Protocol provenance summary; missing identity fields are an effort obligation, and a recorded `retry` is bound to its original query ID; per-query counters follow the source's declared `retrieval_observability` (§2), so a missing counter the level exposes is an effort obligation while one it does not expose is a bounded item (§3.1).
- **R-7-47** `[V]` structural, source-claim and scientific-interpretation assurance declarations distinguish actual checking from model judgment and never equate `PROTOCOL_MET` with factual certification.
- **R-7-48** `[V]` the planned sources cover each class of §4.1 or record it as waived, the publisher-family distribution is tabulated from the included records, and every citation-chase record carries its seed ID, with recorded conditional trigger decisions.
- **R-7-49** `[C]` every coverage requirement of §4.2 was met, and every subtopic either met coverage and the heuristic saturation stop, or met coverage and exhausted its approved operational `query_budget`, or is recorded as `stop_not_certifiable (unobservable)` after the two narrowed and two contingency queries of §4.2 were used; the budget stop and the unobservable stop are bounded items, the saturation stop is not, and none of them is evidence of scientific adequacy; coverage queries and `retry` submissions did not consume the narrowed or contingency margin, and no contingency query was used beyond the approved two without §4.5 approval; uncovered required cells remain effort obligations even if the ceiling was reached.
- **R-7-50** `[V]` the recorded query list (working state) matches actual query strings, sources, dates, access routes, and order; each query and required chase seed applies the approved `per_query_stop` counter with reset-on-yield, records observed screened/unscreened counts where the declared `retrieval_observability` exposes them and `not observable` where it does not, records the true stopping reason (`no_yield_limit` if hit), never infers completeness from the limit or excludes unscreened hits, and any increase has §4.5 approval; every unmet coverage cell is recorded as incomplete.
- **R-7-51** `[V]` every query reused from an earlier run carries its original string, source, date and route in the persistent state, and the Protocol lists the reuse.
- **R-7-52** `[V]` the Protocol separates Unmet obligations from Recorded limits, and the status agrees with the kinds of the listed obligations (§3.1).
- **R-7-53** `[V]` each unresolved study has a stable ID, pending eligibility clause, missing or conflicting evidence, documented feasible resolution attempts, and grounded potential-impact tag; the unique-study unresolved ratio is recalculated from state without premature rounding (`undefined` for zero denominator, `undefined_by_environment` where no applicable source exposes a countable pool, assessed not applicable with disclosure and never as compliance), changes to `bounded_limits` were approved, the Protocol discloses potentially consequential or indeterminate cases and qualifies affected claims, and no threshold compliance is called scientific reliability.
- **R-7-54** `[V]` the worklist has at most 12 lines, every term in it occurs in an included paper's title, abstract or table row, it names no past query string, count or exclusion, and each proposal is left to approval under §4.5.
- **R-7-55** `[V]` every citation resolves to a BibTeX entry.
- **R-7-56** `[V]` if SI-01 is used, its input assertions have exact source spans, current document/claim hashes, recorded evaluator provenance and nonempty rationales; qualified partial claims remain qualified; contradicted, stale, insufficient, and unassessed claims are not silently used; model assessments do not overwrite human attestations or imply independent scientific verification.
- **R-7-57** `[V]` every DELTA field of every included paper has a value, or an explicit `Not reported`, `Not accessed` or `Not applicable`; every included paper has three non-exclusionary E–T–A appraisal judgments and grounded rationales under §5.1.1.
- **R-7-58** `[V]` every included paper appears in at least one leaf of the tree, or in the not-drawn note when its E field is `Not reported`, `Not accessed` or `Not applicable`, and is tagged `[E]` (tier precedence).
- **R-7-59** `[V]` every category and leaf without an `[E]` citation carries exactly one marker, chosen as in §5.3.
- **R-7-60** `[V]` if `max_papers` bound, no placement record or unselected eligible record appears in the output.
- **R-7-61** `[V]` every `[E]` citation in the tree carries an evidence-design annotation, none carries `{unknown}` or `{n/a}`, and the not-drawn note holds exactly the papers whose E field is `Not reported`, `Not accessed` or `Not applicable`.
- **R-7-62** `[V]` every `[X]` citation comes from a permitted source, and each branch is within `context_per_branch`.
- **R-7-63** `[V]` every work in any tier has a recorded retraction result, and no work recorded `retracted` appears in any tier.
- **R-7-64** `[V]` no work covered by a `hide` exclusion appears anywhere in the output.
- **R-7-65** `[V]` the level-1 nodes match the approved subtopics exactly.
- **R-7-66** `[V]` publication type and peer-review status are separate columns in the paper table.
- **R-7-67** `[V]` citation-chasing modes, per-subtopic trigger evidence, seed feasibility, and required execution outcomes follow §4.6; `not triggered` and `off` generate no chasing obligation, while incomplete required chasing is classified under §3.1.
- **R-7-68** `[V]` the working-state counts cover the §7 minimum schema and satisfy every applicable reconciliation equation, except that a count or equation whose state is no longer available (§3.1) is an unmet `[C]` obligation, and a count reported `undefined_by_environment` is the bounded item of §3.1(d), neither a `[V]` failure nor a delivery block.
- **R-7-69** `[V]` screening followed §4.4: calibration preceded any yield-counting decision, each final exclusion is grounded in a named clause, uncertain records were not forced into exclusions, no E–T–A appraisal was used to exclude or select studies, and any rule amendment was approved under §4.5.

### Manual verification

- **R-7-70** When the verification mode is `manual`, the Protocol MUST also state one line naming the retained recomputation log (§3.1, R-3.1-73), in the form "Manual recomputation log: <state location>; checks: <the R-3.1-75 items it covers>". That line MUST NOT be merged into the verbatim `manual` scope line (R-3.1-59) and MUST NOT claim a mechanical check the engine did not run.
- **R-7-71** `[V]` when the verification mode is `manual`, the log named in R-7-70 exists in the state, covers every applicable gate G0–G5 and every §7 observed-count equation, and its recorded results agree with the delivered status. A missing, partial or silent log fails this item; as a Final-check item of R-7-41 it means `state_valid = false`.
