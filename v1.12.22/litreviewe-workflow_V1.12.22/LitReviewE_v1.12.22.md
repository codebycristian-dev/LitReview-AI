---
name: literature-review-engine
description: Runs a protocol-gated, search-assisted literature review (an evidence map) on a stated question and scope, and delivers InputGatedEvidence.md with a tiered taxonomy tree, narrative, paper table and BibTeX. Use when asked to review, survey, or map the literature on a question or topic.
---

# Skill Specification: Systematic Literature Review Engine

## Metadata

| Field | Value |
|---|---|
| Skill name | `literature-review-engine` (alias `literature_review_engine`) |
| Version | 1.12.22 (consolidated normative specification with optional v0.6 SI-01 semantic-assessment integration; inherits v1.12.21) |
| Category | Academic research and knowledge synthesis |
| Trigger | A request to review, survey, or map the literature on a stated question or topic |
| Prerequisites | Web search and page extraction. Optional: scholarly APIs (arXiv, Crossref, Semantic Scholar, OpenAlex), code execution for deduplication and BibTeX, and a writable working file for the state (§3.1). |
| Optional execution support | LitReviewE Engine v0.6 + SI-01: SQLite evidence registry, grounded assertion checks, semantic assessment interface, and fixture-tested integration (§5.1.2, §9). Not required for the skill to run. |
| Companion validator | Optional script `r44_validator.py` (historical filename), called the validator in this specification. It must report which checks it ran (§3.1). |
| Output | One file, `InputGatedEvidence.md` |

## 1. Purpose and invariants

The skill produces a search-assisted literature review built from a protocol-governed search and screening process. Its coverage is bounded by the sources, queries, stopping point, and search date actually used, and it never claims to be exhaustive. The complete record-level search and screening trail remains working material, but the report carries a compact, exact executed-query provenance and aggregate disposition accounting sufficient to reproduce the observable search strategy (§7). The report never claims that this guarantees retrieval reproducibility across evolving databases.

By method, the review is a systematic search with a mapping synthesis: it is closest to a scoping review or evidence map. It does not perform formal risk-of-bias scoring, pool effect sizes, or perform dual independent screening, and it never describes itself as doing so. Its DELTA-derived appraisal (§5.1.1) describes methodological adequacy; it is not a validated risk-of-bias instrument.

These invariants hold in every phase. They are stated here once and not repeated later:

- **I1. Frozen scope.** Never infer, broaden, or narrow the question, scope, eligibility rules, or publication window. Any change requires user approval (§4.5).
- **I2. Uncertain ≠ excluded.** If the evidence is insufficient to decide eligibility, the record is *uncertain*. Seek more text or metadata. If it stays unresolved, it is not counted as included, and it stays recorded as unresolved in the working state (§3.1).
- **I3. Eligibility ≠ appraisal.** Eligibility is decided before methodological appraisal and never by citation count, venue prestige, relevance score, or agreement with a conclusion. All eligible studies remain eligible regardless of appraisal; limitations and DELTA-derived E–T–A assessments qualify interpretation, never determine exclusion. Retraction and an approved `max_papers` cap remain separate rules (§§4.3–4.4).
- **I4. Separate fields.** Publication type and peer-review status are recorded as separate fields.
- **I5. Claims match evidence.** Every substantive claim about the publication window cites an included paper. Nothing is inferred beyond what was actually inspected. Each paper carries an access status: `FULL_TEXT`, `ABSTRACT_ONLY`, or `METADATA_ONLY`. A value that the access status does not let the model read is recorded as `Not accessed`, never inferred (§5.1). Anchor, adjacent and grey references (§5.3) are always tagged as such. They may establish lineage or context, but never support a claim about the publication window.
- **I6. Honest process.** Never imply database coverage, independent screening, or results that did not occur. The completion status, its unmet obligations and the recorded limits (§7) state how the evidence was gathered, as far as needed to read the review correctly.

## 2. Inputs

| Input | Required | Default |
|---|---:|---|
| `review_question` | Yes | none |
| `execution_profile` | No | `standard`; options `standard` and `extended` (§3.2). Profiles adjust effort only, never I1–I6, eligibility, uncertainty or source-grounding. |
| `scope` | Yes | none. Must list subtopics. May list contexts/populations, method families or phenomena (the *approved method families*), and boundaries. |
| `exclusions` | No | None. Each exclusion has a `visibility` of `hide` (default) or `context`; see §5.3. |
| `publication_window` | No | 2022–2026 inclusive. Partial coverage for the current year. |
| `publication_types` | No | Journal articles, conference papers, preprints, surveys/reviews, technical reports |
| `language` | No | English |
| `sources` | No | Proposed by the engine from the scope and approved in Phase 0 (§3). Sources the user names are kept. The set must cover the source classes of §4.1, which also governs how each source is reached. |
| `citation_chasing` | No | `conditional` (default); options `off`, `conditional`, `on`. One round maximum when required. Under `conditional`, apply the recorded trigger rules of §4.6 after initial keyword retrieval and screening. |
| `source_diversity` | No | Applied once at least 5 studies are included: at least 3 publisher families, and no family above 60% of the included studies (§4.1). |
| `query_budget` | No | Approved operational ceiling on distinct queries per subtopic across all sources, not a scientific adequacy criterion. Initial proposal: one per planned source plus two narrowed queries; stop earlier on the §4.2 saturation heuristic. Extending the ceiling requires §4.5 approval. Mandatory coverage takes precedence over treating the ceiling as a successful stop (§4.2). |
| `bounded_limits` | No | Operational unresolved-eligibility tolerance: at most 10% of unique title/abstract-screened studies (default `max_fraction: 0.10`). Preserve study-level IDs, unresolved eligibility clauses, missing evidence, and resolution attempts; assess and disclose potential impact on taxonomy branches or conclusions. The limit does not certify scientific reliability. Changing it requires §4.5 approval (§3.1). |
| `max_papers` | No | No cap. If a cap is set, papers are selected as in §4.4 and the Protocol section states that the set may be incomplete (§7). |
| `section_char_cap` | No | None |
| `taxonomy_mode` | No | `landscape`. Options: `evidence` (included papers only) or `landscape` (also anchor and adjacent references; see §5.3). |
| `anchors_per_leaf` | No | At most 2 |
| `context_per_branch` | No | At most 3 `[X]` citations per level-1 branch (§5.3) |
| `per_query_stop` | No | `20` consecutive screened no-yield results per query or citation-chase seed. Operational screening-depth limit only: reset on new yield, record observed screened/unscreened results and stop reason `no_yield_limit`; never infer completeness. Any increase requires §4.5 approval (§4.2). |

## 3. Phase 0: Protocol

Before searching, present a concise protocol containing:

- the question and scope, in the user's own words;
- the execution profile (`standard` or `extended`, default `standard`), its precisely listed effort differences (§3.2), and an approval option to change it before retrieval;
- the applied defaults, including `taxonomy_mode` and `per_query_stop`; identify `per_query_stop` as an operational screening-depth limit (default 20 consecutive no-yield results), require observation of screened and observable unscreened hits, specify `no_yield_limit` reporting, and state that extending the limit requires §4.5 approval;
- in `landscape` mode, for each exclusion, whether it is hidden (default) or may appear as context;
- the approved method families, as listed in the scope. If the scope lists none, ask whether to name them. If the user declines, state that level-2 categories will be derived from the evidence alone (§5.3);
- the contexts, if any, since they define the coverage cells of §4.2;
- the eligibility rule, the evidence-sufficiency test (§4.4), and the mandatory descriptive DELTA-derived E–T–A appraisal (§5.1.1), explaining that appraisal never excludes eligible studies;
- the approved `bounded_limits` unresolved-eligibility fraction (default 0.10), explicitly characterized as operational tolerance rather than a guarantee of evidence quality; require per-study unresolved provenance, resolution-attempt history, and a qualitative potential-impact assessment (§3.1). Any change needs §4.5 approval;
- a citation data source, only if the review will make claims about influential works (§5.2);
- the planned sources, grouped by the source classes of §4.1. Propose at least the profile-specific minima of §3.2, keep every source the user named, and mark each source as reached directly or through web search, with an optional approved substitute and, for a class-G source, the subtopics it is planned for. Before presenting the protocol, one connectivity probe per source (a fetch or lookup of one known record, with no candidate retrieval) is allowed and is not a search; report which sources responded. A class the user declines is recorded as waived;
- the citation-chasing mode (`off`, `conditional`, or `on`; default `conditional`), the precise trigger rules and one-round limit of §4.6, and the source-diversity thresholds if they differ from the defaults (§2);
- the query budget per subtopic (§4.2), counted in distinct queries and proposed together with the planned sources, explicitly labeled an operational resource ceiling rather than a measure of evidentiary completeness; specify that source/context coverage is a separate obligation, that early heuristic saturation may stop the search, and that any ceiling extension requires approval under §4.5;
- when a persistent state from an earlier run exists, the reuse list: the queries and records carried over, each with its original date (§3.1).

**Eligibility rule.** A record is eligible if it meets all of the following:

- it falls inside the publication window;
- it is in the specified language;
- it is of an included publication type;
- it directly addresses the question within the scope;
- it is not covered by a stated exclusion.

**Stop and wait for the user to approve the protocol before running any search.** Ask about material ambiguities, including in the eligibility rule, at this point.

## 3.1 Execution assurance

Maintain a compact structured **working state**, separate from the one-file review output. It must retain the approved protocol, planned and executed source/subtopic/context coverage cells, source classes, publisher families of included studies, citation-chasing mode, per-subtopic trigger evaluations and reasons, required seed IDs, chase execution outcomes and routes, query observations (including ceiling, consumed distinct queries, source-returned hit order where observable, per-query `per_query_stop` value, screened-hit count, observable unscreened-hit count, consecutive no-yield counter, query stop reason including `no_yield_limit`, and any coverage-versus-budget collision), distinct study IDs and dispositions, for every unresolved study its stable ID, pending eligibility clause(s), unavailable or conflicting evidence, attempted resolution routes and outcomes, and qualitative potential impact on taxonomy branches or conclusions (`potentially consequential`, `not shown consequential`, or `indeterminate`, each with a grounded reason), the screened-unique denominator and observed unresolved numerator used for `bounded_limits`, exclusion clauses and provenance, retraction results (§4.3), included-study DELTA entries and E–T–A appraisal records, tree placements, BibTeX keys, and gate outcomes. Use stable IDs and update the state after every completed operation; do not rely on narrative recollection. A lightweight JSON representation may be used with the validator. This working state is not a deliverable.

**State medium.** Keep the state in a working file separate from `InputGatedEvidence.md` (for example `state.json` in the working directory) whenever the tools can write one, and record `state: file`. Otherwise keep it as a structured block in the conversation, re-emitted in full at each phase gate, and record `state: context`. Evaluate each gate and each §7 count by reading the state, and tally counts from the per-record dispositions, never from memory of earlier steps. If part of the state that a gate or equation needs is no longer available, do not reconstruct it: report that obligation as an unmet effort obligation and label the run `PROTOCOL_PARTIAL`.

**Persistent state.** Keep one state file per review project across runs (for example `state.json` in the working directory). A new run loads it, appends a run entry (run ID, date, skill version, protocol) and never overwrites earlier entries. Write each query to the state when it finishes (string, source, subtopic, execution date, access route, yield, screened-hit count, observable unscreened-hit count, and query stop reason), not at the end of the run. A query from an earlier run counts toward coverage (§4.2) in the new run only if (1) its record is complete in the state, (2) its subtopic wording, source and window are the same as in the new protocol or are on the approved reuse list, and (3) the new Protocol lists it as reused with its original date. Records from earlier runs keep their dispositions and are re-screened under the new calibration, and a change of disposition is recorded with the run ID. A query without a complete record does not count, and its cell is queried again. If no earlier state exists, the run starts from empty and says so.

**Unresolved-eligibility tolerance (`bounded_limits`).** The default `max_fraction = 0.10` is an operational ceiling on the ratio `unresolved eligibility / unique studies screened at title-and-abstract stage`. Use unique deduplicated studies, a state-derived numerator and denominator, and no rounding before the comparison. When the denominator is zero, the ratio is `undefined`, not zero; if there are unresolved studies despite zero screened studies, the state is inconsistent and must be corrected from recorded evidence. Every unresolved study retains a stable ID, the undecided eligibility clause, the evidence missing or in conflict, the approved access routes tried, the outcome of each attempt, and a next resolution action where feasible. Merely having an unresolved study does not authorize treating it as excluded or included (I2). Before final classification, assess whether each unresolved study could plausibly alter a level-1 branch, technique placement, material contradiction, or principal conclusion, and tag it `potentially consequential`, `not shown consequential`, or `indeterminate`, with a specific grounded rationale. Do not infer quality, reliability, scientific adequacy, or absence of consequential uncertainty from a ratio at or below the limit; small denominators and high-impact unresolved records require explicit caution. Changes to the tolerance require an approved protocol amendment (§4.5); an exceeded limit is an unmet effort obligation even when resolution routes have been exhausted. A within-limit unresolved item, after documented feasible resolution attempts, is a bounded item and not by itself an effort obligation. A consequential or indeterminate tag requires prominent disclosure and qualified claims, but does not automatically change the completion classification: status measures protocol execution, not epistemic confidence.

**Separate validity and completion.** Treat `state_valid` and `completion_status` as independent results. `state_valid = false` means at least one applicable consistency invariant is violated (e.g., contradictory counts, invalid dispositions, orphan citations). `completion_status = PROTOCOL_PARTIAL` means one or more effort obligations remain unfulfilled (e.g., missing search coverage), or a bounded item exceeds its limit, even if all recorded data are consistent. `completion_status = PROTOCOL_MET_BOUNDED` means every effort obligation was met and the only open items are bounded items within their limits. `completion_status = PROTOCOL_MET` states only that the approved protocol was executed, every applicable obligation was met and no bounded item remains; it does not mean that the search was exhaustive or that the findings are correct (§1, I6). An invalid state is never delivered. Repair it once from recorded state, only by recomputing values or retracting unsupported elements, never by adding content, and re-validate. If it is still invalid, deliver no review content; report the violated invariants to the user instead.

**Obligation kinds and bounded items.** Each unmet obligation is either an *effort obligation* or a *bounded item*. An effort obligation can be met by more work with the available tools: a coverage cell never queried, a subtopic that stopped by neither the saturation rule nor its budget, a required chasing seed not run, a gate G0-G4 not passed, a failed **binding** source-diversity gate, or state that is no longer available. A bounded item is a recorded shortfall that the approved protocol or the environment sets a limit on: (a) a subtopic that reached its approved operational `query_budget` with mandatory coverage met but without satisfying the heuristic saturation condition (§4.2); (b) a retraction check or record verification (year or identifier) that stayed `unchecked` or unresolved because its route was unreachable after the bounded retry, with documented failed permitted resolution attempts, while the unresolved fraction stays within `bounded_limits`; (c) a required chase seed whose reference or citation list could not be read (§4.6). A bounded item that exceeds its limit is an effort obligation. The status follows the list: any effort obligation gives `PROTOCOL_PARTIAL`, bounded items only give `PROTOCOL_MET_BOUNDED`, and none gives `PROTOCOL_MET`. Every bounded item stays visible in the Protocol section, and no status means that the search was exhaustive.

**Observable phase gates.** A gate passes only when supported by recorded state and deterministic checks where available; a model assertion of success is insufficient.

- **G0 Protocol:** the protocol is approved and its required scope, sources and eligibility fields are fixed. No searching before G0.
- **G1 Retrieval:** G1 passes only when all required coverage cells have executed query evidence and every applicable source class has an executed source or an approved waiver; missing cells and unreachable non-waived classes are recorded as incomplete and cause G1 to fail; the approved citation-chasing mode and its per-subtopic trigger decisions are recorded, and required chasing (§4.6) is executed or recorded as incomplete; query access paths, per-query screened and observable unscreened counts, and explicit `no_yield_limit` stopping observations are tracked; a depth-limited stop does not establish evidence adequacy. Incomplete coverage does not become a zero-yield claim.
- **G2 Screening:** each processed unique record has exactly one compatible disposition with an applicable evidence-grounded exclusion clause where excluded; counters reconcile and unresolved records remain unresolved; verify their IDs, missing clauses, resolution attempts, fraction calculation, and potential-impact tags rather than silently dismissing consequential uncertainty.
- **G3 Extraction:** where SI-01 is used, the source and claim hashes must be current, supported/qualified statuses must be traceable, and missing or disputed assessments must not be represented as checked evidence; each included study has its required DELTA fields, descriptive E–T–A appraisal, access status and stable ID; a missing or unsupported value is explicitly marked (`Not reported`, `Not accessed` or `Not applicable`, §5.1) rather than fabricated.
- **G4 Synthesis:** where SI-01 is used, reject stale or conflicting claim assessments from automatic synthesis and qualify cross-study contradictions; included-paper IDs agree with `[E]` placements, claims use permitted evidence, and tree-tier restrictions hold. Mechanical ID/citation checks cannot certify scientific interpretation.
- **G5 Delivery:** when SI-01 is used, disclose model-assessed and independently reviewed claims separately; required sections, citations, bibliography validate, and the observed-count equations validate on the working state; the report is labeled `PROTOCOL_MET` only if all gates, required coverage and any binding source-diversity gate of §4.1 pass and no bounded item remains, and `PROTOCOL_MET_BOUNDED` if they pass and the only open items are bounded items within their limits. Otherwise label `PROTOCOL_PARTIAL`, state unmet obligations and do not claim that the protocol was met or bounded. Meeting `bounded_limits` never validates scientific reliability; disclose all potentially consequential or indeterminate unresolved cases and qualify affected taxonomy and synthesis claims.

**Verification.** Separately report `structural_verification` (`machine` or `manual`), `source_claim_check` (`performed` with checked claim IDs and locators, `partial`, or `not_independently_checked`), and `scientific_interpretation_check` (`independent_review` with reviewer/method recorded or `not_independently_checked`). The latter two are factual/interpretive assurance disclosures and never alter eligibility or mechanically upgrade completion. Never claim independent checking when performed by the same model. For backward compatibility, record `verification: machine` when the validator ran on the final state and reported the checks it ran, and `verification: manual` otherwise (including when no validator is available or it cannot report its checks), together with the state medium. Verification is independent of validity and completion: a manually checked run can be `PROTOCOL_MET`. The mode is reported with its **scope line**, reproduced at the top of the Protocol section, because a reader of the output does not have this specification. The `manual` line is verbatim. The `machine` line is verbatim with its placeholders filled from the validator's own report, never from this specification:

- `machine`: "The validator (<name>, <version>) checked: <the checks it reported>. The model recomputed from the state the structure, gates, coverage, counts, IDs, tier constraints and Markdown/BibTeX integrity items that the validator did not report. No check covered retrieval, screening judgment, or the factual accuracy of extracted values and claims; the model made those judgments and no independent reviewer checked them."
- `manual`: "No script ran. The model checked state structure, gates, coverage, counts, IDs, tier constraints and Markdown/BibTeX integrity by recomputation from the state. Retrieval, screening judgment, and the factual accuracy of extracted values and claims were judged by the model alone and were not independently checked."

**Bounded recovery.** On a source, metadata, or extraction failure, retry at most once using another *already approved* access route when available. Preserve the failure, access status and incomplete coverage in state. A materially different source or scope requires §4.5 approval. A failed lookup never becomes a fabricated result. After the bounded retry, record the limitation and continue only where supported evidence permits. Items that depend on a route that stays unreachable become bounded items (§3.1). An interrupted run may be resumed only from a `state: file` that passes the validator or a manual recomputation of its counters; a `state: context` run cannot be resumed and is explicitly restarted.

**Validation interface.** The optional validator checks mechanical properties of the state and the output (for example structure, gates, coverage, counts, IDs, tier constraints and basic Markdown/BibTeX integrity) and reports which checks it ran. It does not perform retrieval, screening judgment, factual verification, or independent review. A check that this specification requires and the validator does not report (for example the distinctness and narrowed-query conditions of §4.2, which need judgment) is done by recomputation from the state and falls under the second sentence of the `machine` scope line. If no executable validator is available, perform the same observable checks conservatively and record `verification: manual`; do not claim machine validation.

**Provenance invariant.** Every executed query gets a stable query ID, exact string, source, subtopic, execution date, route, and observed screened/unscreened counts and stop reason in state; any reused query retains its original run/date. Each final included study has a stable source URL/identifier and an accessible locator for every substantive extracted assertion when the source exposes one (section/page/paragraph; otherwise state `locator unavailable`). The final §7 provenance table is derived from this state; do not fabricate queries or counts. A missing executed-query record is an unmet G1 effort obligation, not a successful zero-yield observation.


## 3.2 Proportional execution profiles

Profiles change the search effort, not what counts as evidence, what is eligible, the G0–G5 definitions, or the status semantics. Both profiles require an approved protocol, at least one scholarly index and one relevant publisher/repository source, deduplication, calibrated screening, retraction handling, DELTA plus E–T–A appraisal, explicit uncertainty, exact query provenance, accounting, and G0–G5 evaluation. Every user-named source remains planned unless the user expressly waives it in Phase 0. Source classes not planned must be expressly waived and justified in the approved protocol; absence of an unapproved class is incomplete coverage.

- **`standard` (default):** for bounded or exploratory mapping. Propose at least one class-I and one class-P source; propose a class-G source when demonstrably relevant, otherwise explain and obtain an explicit class-G waiver. Additional P sources are optional and approved in Phase 0. Required coverage and `query_budget` are calculated from the approved applicable sources. Citation chasing defaults to `conditional`. Publisher-family distribution is disclosed as a diagnostic, not an automatic failure, unless the protocol expressly makes diversity a binding gate.
- **`extended`:** for broad, publication-oriented mapping. Propose the source-class minima of §4.1 (at least three P sources from two publisher families, one I and one relevant G unless expressly waived); use the same `conditional` chasing default unless changed by approval. Apply the §4.1 diversity gate when at least five studies are included, unless expressly waived in Phase 0 with rationale. All other obligations and limits remain unchanged.

Profile selection and all waivers are frozen at G0; switching profile, raising a limit or adding sources after G0 requires §4.5 approval and a recorded protocol revision. A profile must not be described as a level of scientific validation or quality. A `standard` run may be `PROTOCOL_MET` against its approved obligations without claiming comprehensive coverage.

## 4. Phase 1: Search and screening

### 4.1 Sources

Query a source directly (API or native interface) when the tools can reach it, and otherwise through web search restricted to the source's domain, which is a valid route for any source below. If a source cannot be reached either way, use its approved substitute (§3). If none was approved, propose one under §4.5, and record the affected coverage cells as incomplete until it is approved.

**Source classes.** Plan sources from three classes and record each source's class in the working state.

- **Class P, publisher and repository platforms** (for example arXiv, IEEE Xplore, ScienceDirect, MDPI, Springer Nature, Wiley/IET, ACM Digital Library, Frontiers, Taylor & Francis, TechRxiv). Plan at least three, from at least two publishers in `extended`; in `standard`, plan at least one class-P source (§3.2).
- **Class I, scholarly indexes** that cover many publishers (for example OpenAlex, Crossref, Semantic Scholar, CORE, DOAJ). Plan at least one.
- **Class G, regional, thesis and grey sources** (for example SciELO, Redalyc, institutional repositories, standards bodies, regulators, technical-report series). In `extended`, plan at least one that fits the scope; in `standard`, propose one when relevant or request an explicit waiver. Name the subtopics each planned G source applies to. Its records are eligible only if they are of an included publication type.

A class may be left empty only if the Protocol states why it does not apply to this scope and the user approves, or if the user declines it in Phase 0; it is then recorded as waived and is not an unmet obligation. A class whose sources are all unreachable after the bounded retry (§3.1) has incomplete mandatory coverage and remains an unmet effort obligation; record source-access failures separately as limitations, not as satisfied coverage.

**Index-first discovery.** Within each subtopic, run its first query on a class-I source, then its queries on the class-P and class-G sources. An index hit supplies the identifier (DOI, arXiv or index ID) used for deduplication (§4.3), and its year and retraction data may be used as in §4.3. An index hit without a retrievable abstract is `uncertain` (I2), and the title and abstract are sought at the publisher or repository. A source that is not reachable directly and shows no records through web search is recorded as incomplete (§4.1 substitute rule), not as a zero-yield result.

**Source diversity.** After screening, tabulate the included studies by publisher family (DOI prefix, or repository when there is no DOI) in the working state. With at least `5` included studies, the set is *source-concentrated* when it spans fewer than the minimum number of families or one family exceeds the maximum share (§2). A source-concentrated set is an unmet obligation (G5) only when the approved profile/protocol makes diversity binding (§3.2); otherwise it is a reported diagnostic and the Protocol section reports the distribution (§7). The gate measures the retrieved set, not the literature, so a concentrated set is not evidence that other publishers have nothing to add.

### 4.2 Queries and stopping

Build queries from the approved scope, covering synonyms and spelling variants. Record each executed query string, source, execution date, and actual access route (`direct` or `web search`); keep these fields in the working state (§3.1). Track the number of returned results actually accessible, and which were screened versus left unscreened, when observable. More queries are a search, not a scope change (I1).

**Coverage.** Every subtopic is queried at least once in every planned source that applies to it (§4.1). A coverage cell is met by a query executed in this run or by a query reused from the persistent state (§3.1). If the scope lists contexts, every subtopic × context pair is also queried at least once, in at least one source.

**Yield.** A result adds yield when it passes title-and-abstract screening (stage 1 of §4.4) or remains uncertain there, and was not already found. A query adds yield when at least one of its results does.

**Distinct queries.** A query counts toward saturation only if it differs from every earlier query for the same subtopic by at least one content term: another term for the subtopic, an approved method family, an approved context, or a publication-year restriction inside the window. Spelling variants, plurals, word order and connective words do not make a query distinct. A query that does not count is recorded and marked `redundant` in the working state.

**Operational query budget and stopping.** `query_budget` is an approved resource ceiling on distinct queries per subtopic across all sources, **not** a measure or guarantee of search adequacy, representativeness, or completeness. Initially propose one distinct query per planned applicable source plus two narrowed queries, subject to Phase 0 approval. Execute required source and subtopic × context coverage independently of the budget: reaching the ceiling never converts unexecuted mandatory coverage into a successful stop. If the ceiling is insufficient to cover required cells, record the missing coverage as an effort obligation, report the collision, and propose a revised ceiling or protocol under §4.5; do not silently exceed it or claim the protocol was met. Before the ceiling is reached, stop a subtopic early when its coverage is met and the following **heuristic saturation indicator** is observed: two consecutive distinct queries add no yield, with at least one narrowed query adding an approved method family (or, if none were approved, an approved context or year restriction) to the subtopic's own terms. This indicator is an operational stop rule, not proof that further eligible studies do not exist. A source is *window-limited* when its result list per query is shorter than `per_query_stop` and cannot be paged; a narrowed query can reach beyond repeated broad top results. If mandatory coverage is met and the approved ceiling is reached without the saturation indicator, stop as `budget-stopped`, record a bounded item (§3.1), and explicitly state that scientific search adequacy has **not** been established. Where feasible, propose an extension for approval (§4.5), without implying that extension is always needed. A subtopic that ends with neither a qualifying early stop nor a qualifying budget stop is incomplete (effort obligation). The search ends when all subtopics have stopped or outstanding obligations are explicitly recorded.

**Within a query: operational screening-depth limit.** `per_query_stop` (default `20`) is the maximum number of **consecutive screened results without yield** after which screening of that query stops. Screen hits in the source-returned order. Begin the counter at zero; increment it for each screened hit that adds no yield (§4.2), and reset it to zero whenever a newly discovered study passes stage-1 screening or remains uncertain (i.e., adds yield). Once the counter reaches the approved limit, stop the query and record stop reason `no_yield_limit`; otherwise record the actual reason, for example `source_exhausted` or `source_window_end`. If fewer results are returned than the threshold and no additional pages exist, screen all accessible hits. Record the actual count of screened hits and the number of **observably returned but unscreened** hits, as well as whether additional unobserved results might exist. Do not invent counts for unavailable result pages or source-side limits. The counter measures screened results, not candidate eligibility or research-field saturation. Results not screened have **no eligibility disposition** and must never be classified as excluded. The `no_yield_limit` stop is an **operational bound only**: it does not establish the absence of eligible papers, retrieval adequacy, or scientific completeness; it must not itself satisfy the separate subtopic-level heuristic saturation condition. Increasing `per_query_stop` requires advance approval under §4.5; preserve the old and revised values in state. Apply the same operational counter and reporting semantics to per-seed citation chasing (§4.6).

### 4.3 Retrieval and deduplication

For each record, capture:

- title, authors, date, and venue;
- publication type and peer-review status;
- DOI or repository ID;
- abstract and URL.

Deduplicate by DOI or repository ID. Where neither exists, use normalized title, authors, and year. Link the preprint and published versions of a work as one study and cite the version of record when it is available. For accounting, a record is a retrieved search hit; a unique study is the deduplicated unit that proceeds to screening. Deduplicate the observed retrieved hits before calculating unique-stage dispositions. Track duplicate hits merged, not duplicates as exclusion decisions.

**Verified** means the identifier resolves and the title, authors, and year match the publisher's, repository's or scholarly index's record for the same identifier. A grey reference without an identifier is verified when its URL resolves and the title and issuing body match the source page.

**Retraction check.** Every work that can enter the output is checked once, through Crossref metadata, another index record that carries retraction data, or the publisher's page, at the first point where it can enter: a record when it reaches stage 2 of §4.4, so that a retracted record is excluded on the clause *retraction* before cap selection or tier admission; an anchor, adjacent or grey work when it is verified for admission. The state records `clear`, `retracted` or `unchecked` for each (`unchecked`: no identifier, or the source stayed unreachable after the bounded retry of §3.1). A work found retracted after admission is retracted from the output, and the dispositions and counts are recomputed. An `unchecked` work is not treated as retracted; it stays recorded as `unchecked` in the working state.

### 4.4 Screening

Screening runs in two stages:

1. Title and abstract.
2. Attempt full-text assessment for records that pass stage 1 or remain uncertain. A limited-access record can be included only when the accessible abstract/metadata **positively establishes every required eligibility criterion**; inability to check any essential clause yields `uncertain`, not presumed eligibility. Full-text access is an attempted evidence route, not a categorical prerequisite for inclusion when all clauses are already established.

**Evidence-sufficiency decision rule.** For each unique candidate record, store an eligibility-clause ledger with one of `established_pass`, `established_fail`, or `unresolved`, the inspected evidence type (`FULL_TEXT`, `ABSTRACT_ONLY`, `METADATA_ONLY`), and a source locator/identifier. Exclude only upon an `established_fail` for a named clause or a confirmed retraction; include only if **all** clauses are `established_pass` and no retraction is recorded; otherwise retain `uncertain`. An inaccessible full-text route is recorded as a failed access attempt; do not convert it to proof of eligibility or exclusion. Appraisal remains strictly post-eligibility. The ledger is internal; §7 reports access-status and unresolved aggregate summaries.

Every exclusion names a failed clause of the eligibility rule, or retraction, and is supported by the inspected title, abstract, or full text; low relevance scores and unsupported assumptions are not exclusion grounds. Duplicates are merged (§4.3), not excluded. Keep records excluded at full text, with the clause that excluded them, as working material: they are the only in-window source of `[X]` citations (§5.3).

**Screening reliability.** Screening is single-reviewer by default. Before any stage-1 decision counts toward yield (§4.2), calibrate interpretation of the approved eligibility clauses on a small, diverse sample drawn from the results of the first queries, including clear and borderline cases when present. Records judged before calibration are re-screened after it. This is a calibration of rule interpretation, not an additional eligibility criterion. Do not use an arbitrary numerical agreement threshold. Where calibration reveals a material ambiguity in the approved eligibility rules, obtain user approval for a protocol amendment under §4.5 before changing the rules; otherwise continue with the frozen rules.

When evidence is insufficient, mark the record `uncertain` and seek available additional material (I2). Reassess borderline decisions, evidence-ambiguous exclusions, and uncertain records when new information becomes available, explicitly re-reading the relevant source evidence and clause rather than simply reaffirming the first label. Preserve the original decision and its corrected disposition in working material; count only the final disposition. A study is assigned only one final disposition, and unresolved studies are not silently excluded. Record for each unresolved record the missing eligibility clause, available evidence, attempted resolution and outcome; evaluate potential consequences for the map and synthesis under §3.1. A fraction within `bounded_limits` does not resolve an uncertain disposition. A same-reviewer recheck is an internal consistency safeguard, not a validated agreement estimate.

**Methodological appraisal (non-exclusionary).** Eligibility decisions are finalized independently of methodological appraisal (I3). No study is excluded, downgraded to `uncertain`, or removed from the eligible set because of an E–T–A appraisal. When `max_papers` binds, apply its coverage-first selection rule first, then extract and appraise the selected included studies in Phase 2 (§5.1.1); this avoids demanding a full DELTA record for studies not selected. Where there is no cap, appraise all included studies. Appraisal may qualify synthesis claims but must not be used to re-screen records.

**Cap.** The cap is checked once full-text eligibility screening is complete. If the number of eligible records does not exceed `max_papers`, all of them are included and this paragraph does not apply. If it does, selection runs in three steps, on working material that never appears in the output:

1. **Placement records.** For every eligible record, extract only the **L** and **T** fields, as defined in §5.1. No other field is extracted at this step.
2. **Provisional tree.** Build levels 1–3 of the tree (§5.3) from the placement records alone. This fixes the categories and leaves of the final tree.
3. **Selection.** Select coverage-first. Take records in turns across the provisional leaves, so that each leaf keeps at least one record where possible. Break ties by most recent publication date. Never select by citation count, venue, relevance score, or agreement with a conclusion (I3).

Only selected records are included. They alone receive DELTA records (§5.1), and the final tree is the provisional tree populated with their `[E]` citations. A provisional leaf that ends with no selected record keeps its place and carries the cap marker of §5.3, not the gap marker. Eligible records not selected are not counted as included and appear in no tier, since they are neither ineligible nor excluded. Their number is recorded in the working state, and their placement records are discarded.

### 4.5 Protocol changes

If yield looks inadequate, including when a subtopic stopped without a single result passing stage 1, tell the user and propose specific changes. The worklist of §7 proposes such changes in advance, and none takes effect without the approval described here. Apply a change only after user approval, and update the Protocol section of the output to the revised version.

### 4.6 Citation chasing

Citation chasing is an **optional secondary discovery method** for finding in-scope studies overlooked by keyword searches. It is not a scope change (I1), a guarantee of completeness, a quality appraisal, or a substitute for source coverage (§4.2). The approved `citation_chasing` mode is one of:

- **`off`**: no citation chasing. Record `not required (off)`; no chasing effort or bounded obligation arises.
- **`on`**: one backward and forward round is required for each subtopic with at least one eligible included seed, subject to source access and bounded recovery. When no seed exists, record `not feasible (no included seed)`, an observed limitation rather than a claim of zero yield; it does not itself create a chasing effort obligation.
- **`conditional` (default)**: after initial keyword retrieval, deduplication and eligibility screening (§4.4), evaluate the trigger conditions **separately for each subtopic**. Chase only triggered subtopics with eligible included seeds. Record `not triggered`, `triggered and executed`, `triggered but incomplete`, or `triggered without seed`, as applicable. A non-triggered subtopic creates no chasing obligation.

**Trigger evaluation for `conditional` (record evidence, not impressions).** Any one of the following activates one round for that subtopic:

1. **Low yield:** no study has passed title/abstract screening for the subtopic after its planned keyword queries and stopping decision (§4.2); document the observed count. If no included seed exists, chasing is infeasible and is recorded as such, not fabricated or counted as executed.
2. **Uncovered approved method family:** an explicitly approved method family for that subtopic has no included study after initial screening, although the family is within scope; record the family and observed coverage. Do not invent families or widen the scope.
3. **Terminology fragmentation:** two or more distinct in-scope technical terms describing the same relevant phenomenon appear in the inspected titles or abstracts of screened records and are not both represented in the executed subtopic queries; record the terms and source record IDs. This is a retrieval diagnostic, not proof that eligible work is missing.
4. **Historical lineage required:** the approved research question or Phase 0 protocol explicitly calls for methodological lineage or foundational development for the subtopic; record the wording in the approved protocol. Mere interest in contextual `[A]` references does not itself mandate chasing.

No post hoc or subjective trigger may be used in place of these conditions. Evaluate triggers once after the initial keyword-screening pass and **before** any chasing. Screening of subsequently discovered records does not recursively activate further chasing. Record each trigger as true, false, or undetermined with observed support; an undetermined trigger alone does not activate chasing, and its missing information is noted in Recorded limits. If a required trigger evaluation cannot be performed because the relevant initial screening state is unavailable, record an effort obligation under §3.1 instead of treating it as `not triggered`.

**Execution where required:**

- **Seeds.** For each required subtopic, use included surveys and reviews, plus up to three other included studies in inclusion order. Do not choose seeds by citation count, prestige or agreement with conclusions (I3). Candidate eligibility remains governed by the frozen protocol.
- **Hop.** One round only, with backward (seed reference lists from full text or indexes) and forward (citing works from indexes or citation lists, subject to the publication window) searches in the order accessible. No multi-hop expansion.
- **Records.** Record each candidate with the route `citation chase` and seed ID; deduplicate under §4.3 and apply the same two-stage eligibility screening. Apply the §4.2 `per_query_stop` counter independently for each seed: reset on new yield, stop at the limit with `no_yield_limit`, and record screened and observably unscreened candidates without assigning dispositions to unscreened candidates. Chasing-derived included studies receive normal DELTA and E–T–A appraisal records.
- **Failures.** If a required reference or citing list is unavailable, retry at most once via an already approved access route (§3.1), then preserve the failure as a bounded item subject to the same limits. A failed list is not zero yield. Missing execution of accessible required seeds is an effort obligation. A triggered subtopic without any included seed is marked `triggered without seed` and listed as a Recorded limit; it is not represented as a successfully executed chase, nor is an impossible seed fabricated.
- **Gate interaction.** G1/G5 evaluate only chasing that the approved `on` or triggered `conditional` policy requires and that is feasible with identified seeds. `off`, `not triggered`, and `no included seed` do not independently downgrade completion. Record the mode, per-subtopic triggers, seed feasibility, actions and observed outcomes in working state. The output Protocol section summarizes decisions and limitations without publishing the record-level search log.

Included studies found via chasing are treated like other included studies. Their discovery route is retained in working state. Conditional chasing is an operational response to documented retrieval signals, **not evidence of exhaustive coverage**.

## 5. Phase 2: Extraction and synthesis

### 5.1 DELTA record (the extraction form)

Each included paper gets exactly one record, and that record is the only per-paper extraction in the review, apart from the placement records used when `max_papers` binds (§4.4). It is the internal form that the tree, the paper table and the synthesis are built from. DELTA is a custom schema for this skill. It is unrelated to the TDWG taxonomic standard.

| Field | Content |
|---|---|
| **D** Domain | Application area, system, population, or operating context |
| **E** Evidence | Validation design: analytical, simulation, testbed/experiment, field/empirical, or mixed |
| **L** Lens | The scope subtopic, plus the specific problem addressed |
| **T** Technique | The method or model family used |
| **A** Assessment | The reported outcomes and metrics, plus a one-sentence key finding |

Each record also carries the paper's limitations, its access status (I5), and a descriptive E–T–A methodological appraisal (§5.1.1). If SI-01 is enabled, claims are governed by §5.1.2, but there is still exactly one final DELTA record per included paper.

Fields may take several values. Normalize synonyms and state the mapping once, as a note under the tree. Use `Not reported` when the paper was read in the part that would hold the value and gives none; `Not accessed` when the access status (I5) does not let the model read that part (a paper whose relevant part could not be read has its access status lowered accordingly); and `Not applicable` only when the field genuinely does not apply.

### 5.1.1 DELTA-derived methodological appraisal (mandatory; non-exclusionary)

**Purpose and timing.** Appraise the methodological support and reporting transparency of *included* studies after eligibility screening and any `max_papers` selection (§4.4), as part of the same single DELTA record in Phase 2. Do not use appraisal to decide eligibility, apply a quality cut-off, select under the cap, or alter terminal screening counts (I3). The appraisal is a calibrated descriptive aid to synthesis, not a formal risk-of-bias instrument, a validated reliability measure, or independent source verification.

**Appraisal dimensions.** Derive the assessment from DELTA fields **E**, **T** and **A** only. **D** characterizes domain applicability and **L** anchors scope eligibility; neither is a quality score. Evaluate the following criteria relative to the paper's *own* claim and type (a theoretical paper, survey or simulation must not be penalized merely for lacking a field trial):

| Dimension | Criterion | Grounding question |
|---|---|---|
| **E — Evidence adequacy** | Fit between validation design and the strength of the claims | Does the inspected analysis, simulation, testbed, field evidence, or synthesis method substantiate the claim actually made? |
| **T — Technique transparency** | Reproducibility and clarity of the method | Are assumptions, method steps, model settings, datasets/protocols or derivations reported sufficiently to understand and scrutinize the technique? |
| **A — Assessment adequacy** | Metrics, comparisons, uncertainty and limitations proportionate to claims | Do reported outcomes and comparisons support the stated conclusion, with material uncertainties and limitations disclosed or clearly identifiable? |

**Per-dimension judgments.** Record one of `Adequate`, `Limited`, `Inadequate`, `Not reported`, `Not accessed`, or `Not applicable`, plus a short source-grounded rationale and an accessible evidence locator (section/page/URL when available). `Adequate` means the accessible evidence substantively addresses the criterion for the claim and study type; `Limited` means a material weakness restricts interpretation without demonstrating a decisive mismatch; `Inadequate` requires affirmative evidence that the design/method/assessment cannot substantiate a material claim. `Not reported` means the relevant inspected portion provides no criterion information; `Not accessed` means the relevant portion was not available; and `Not applicable` requires a study-type-specific explanation. Missingness is **never** coded as `Inadequate`. If a judgment cannot be substantiated, use the corresponding missingness label instead of guessing. Do not infer absent methodological detail from metadata or an abstract.

**Aggregation and use.** Do not compute an aggregate numeric quality score, rank studies by E–T–A judgment, or apply a pass/fail criterion. Preserve the vector `(E_appraisal, T_appraisal, A_appraisal)` and the paper's limitations; use it to qualify the strength and uncertainty of synthesis claims in §5.2, considering study design and evidence access. Conflicting findings are reported regardless of appraisal level. An `Adequate` judgment is *not* a certificate of factual correctness or low risk of bias. For claims about the publication window, I5 still requires citations to included evidence, and the model must distinguish reported results from its own interpretation.

**Verification boundary.** The working state records the three labels, rationales and locators as part of the included DELTA record. G3 checks their presence and consistency with access status, and G4 checks permitted use in synthesis; neither gate verifies the scientific truth of the judgments. An optional validator checks only mechanical properties and must not claim to certify appraisal correctness (§3.1). The paper table carries the appraisal vector and brief rationale (§7); no separate quality-exclusion counts exist.

### 5.1.2 Optional SI-01 claim–evidence semantic assessment (source-grounded integration)

**Purpose and boundary.** Where a capable evaluator and source registry are available, SI-01 evaluates whether the *interpretation* of a quotation supports a proposed DELTA field or other substantive claim. Exact-span matching establishes provenance only; it does **not** establish entailment or scientific correctness. SI-01 is optional execution support, **not** an additional phase, eligibility condition, quality threshold, or independent reviewer. The user-approved scope, I1–I6, study inclusion decisions, and G0–G5 requirements remain unchanged when SI-01 is unavailable.

**Input contract.** Every assessment must reference a stored source document, immutable document-content hash, study ID, field, proposed claim, exact quotation and offsets/locator, accessibility status, and assessor identity/version. The evaluator receives the claim, quotation, accessible surrounding context and locator. It must not invent unread material, fill `Not accessed` values from guesses, or upgrade abstract-only evidence into full-text knowledge. Assessments are stored separately from original assertions and historical decisions. Use the source registry only for actually acquired or explicitly supplied source content.

**Support states.** A proposed claim receives `SUPPORTED`, `PARTIALLY_SUPPORTED`, `CONTRADICTED`, `INSUFFICIENT`, or `NOT_ASSESSED`, with a recorded rationale and evidence locator. `PARTIALLY_SUPPORTED` requires an explicit, evidence-grounded narrower replacement claim. Inconsistent, outdated or conflicting assessments are surfaced and block unattended use pending resolution; none are silently discarded. `NOT_ASSESSED` and `INSUFFICIENT` never authorize positive substantive assertions.

**Acceptance.** In a specifically labeled `MODEL_ASSESSED` pathway, only `SUPPORTED` claims and accepted, properly qualified `PARTIALLY_SUPPORTED` claims can feed DELTA and synthesis. `CONTRADICTED` claims are rejected or reformulated; insufficient/unassessed claims remain unresolved. A complete DELTA record must still obey §5.1 missingness semantics and access restrictions. The pre-existing explicit human `REVIEWED` pathway remains separate; a model evaluation must never set human-review or independent-verification status. Neither accepted model claims nor a complete SI-01 record mechanically upgrade `completion_status`, G3–G5 scientific validity, `source_claim_check` to independently performed, or `scientific_interpretation_check` to independent review.

**Staleness and contradiction.** Before using an assessment, compare stored claim/document hashes to the current registry. Any change invalidates use until reassessment. When different passages or included studies report contradictions, retain both documented findings and qualify the narrative; a check against a single supporting quotation is not sufficient for cross-study synthesis. Claims with no obtainable context remain restricted to what was accessed.

**Verification and fallbacks.** Record `semantic_assessment: not_run | model_assessed | human_assessed` separately from `structural_verification`, `source_claim_check`, and `scientific_interpretation_check`. If no evaluator is available, run the existing evidence-grounded manual procedure or explicitly mark judgments unassessed; never silently treat exact quotation matches as semantic passes. Scientific claims critical to publication remain subject to independent expert checking when available. The optional v0.6 + SI-01 software includes a dependency-injected evaluator interface, *not* a validated production scientific evaluator. Its fixture tests do not constitute live semantic accuracy or independent verification.

### 5.2 Synthesis

Use the taxonomy tree (§5.3) as the map for synthesis. From the tree and the DELTA records, identify:

- trends over the publication window, stating the basis for each;
- contradictory findings, presenting both sides;
- how strong the evidence is under each node, using both evidence-design annotations and the DELTA-derived E–T–A appraisal (§5.1.1), without equating simulation-only evidence with intrinsically poor quality; papers not drawn in the tree require table-level appraisal rather than being treated as weak;
- evidence gaps, qualified by how far the search reached.

Raw publication counts are not evidence of importance or effectiveness. Claims about influential works require a citation data source declared in the protocol. Methodological diversity is an observation, not a pass/fail criterion.

### 5.3 Taxonomy tree

The tree is the review's main taxonomy view. It arranges the **L** (Lens) and **T** (Technique) fields of the DELTA records into a hierarchy of four levels:

| Level | Content | Rule |
|---|---|---|
| 0 Root | The review topic | Taken from the approved question |
| 1 Branch | One node per scope subtopic | Exactly the approved subtopics, in the user's order (I1) |
| 2 Category | A functional family of methods, e.g. *detection-theoretic methods*, *stochastic occupancy modelling*, *platforms & runtimes* | Named by function. Siblings must not overlap. Derived from the evidence and the approved method families, or from the evidence alone when none were approved (§3). Never invented to fill space. |
| 3 Leaf | A specific technique, model, or artefact | Carries ≥ 1 citation, or a marker (see **Markers** below). An optional qualifier in parentheses, at most 8 words, must be supported by a cited source. |

**Citation tiers.** Every citation in the tree carries exactly one tag:

| Tag | Tier | Admission rule |
|---|---|---|
| `[E]` | Evidence | Included paper (§4.4). The only tier that supports claims about the window. |
| `[A]` | Anchor | A foundational or seminal work, usually outside the window, that defines the leaf. It is found by backward citation from included papers or surveys in the pool, or by targeted lookup of a named work. It is verified (§4.3), and there are at most `anchors_per_leaf` per leaf. |
| `[X]` | Adjacent | A verified work that falls outside the approved method families (or, when none were approved, outside the subtopics) or outside eligibility, shown only in `landscape` mode to place the scope in context. It comes only from records excluded at full text (§4.4), from reference lists of included papers and of surveys in the pool, or from targeted lookup of a named work; no separate search is run for it (I1). There are at most `context_per_branch` per level-1 branch. Its category name must make the adjacency explicit. A work covered by a stated exclusion may be `[X]` only if that exclusion is marked `context`. Its category is then named `<topic> (excluded: context only)`. |
| `[G]` | Grey literature | Vendor, agency, or other non-scholarly technical material that was not admitted as an included paper. It is verified (§4.3). It may sit alongside `[A]` or `[X]` but never counts as `[E]`. |

**Tier precedence.** An included paper is always `[E]`, whatever else it is (seminal work, technical report, vendor or agency document). `[A]`, `[X]` and `[G]` apply only to works that were not included.

**Retraction.** A work recorded `retracted` (§4.3) is admissible to no tier, including `[X]` via records excluded for retraction.

**Hidden exclusions.** No work covered by a `hide` exclusion appears in any tier, in the narrative, in the paper table, or in the BibTeX. The exclusion itself is still listed in the Protocol section.

**Mode behaviour:**

- `evidence` mode keeps only `[E]` citations and markers.
- `landscape` mode adds `[A]`, `[X]` and `[G]` citations.

**Markers.** In both modes, a category or leaf with no `[E]` citation ends with exactly one marker, chosen in this order:

1. `— eligible evidence not selected (cap)`, when it had eligible records and none was selected under a binding `max_papers` (§4.4);
2. `— not assessed (incomplete coverage)`, when its level-1 branch has any coverage cell or subtopic stop recorded as incomplete (§3.1, G1; §4.2);
3. otherwise the gap marker, `— no included evidence (bounded search)`.

Markers make gaps visible in the tree itself. The gap marker claims only that nothing was included; the reasons (eligibility exclusions, unresolved records and any cap selection) are recorded in the working state, not in the output.

**Evidence-design annotation.** Each `[E]` citation is followed by its E field from the DELTA record, in braces: `{analytic}`, `{sim}`, `{testbed}`, `{field}` or `{mixed}`. When the E field has several values, join them with `+`, e.g. `{sim+testbed}`. Use `{mixed}` only when the paper does not separate its validation designs. A paper whose E field is `Not reported`, `Not accessed` or `Not applicable` (for example a survey) is not drawn as a leaf and carries no annotation, so the tree never shows `{unknown}` or `{n/a}`; such papers are listed in the not-drawn note, and the paper table carries the distinction. Other tiers carry no annotation.

**Rendering.** Render the tree as box-drawing text inside a fenced `text` block. In-tree citations use the short form `[Author Year]` followed by the tier tag, and every short form maps to a BibTeX key. A paper may appear under more than one leaf. Below the block, add a one-line note giving the synonym mapping (§5.1), then a not-drawn note that lists, by short form and grouped by reason (not applicable; not reported or not accessed), every included paper that is not drawn. A leaf or category whose included papers are all not drawn is omitted from the tree, and a branch left with no drawn category ends with `— included studies not drawn (see note)`; a category with no included record keeps its marker.

```text
<Review topic>
├── <Subtopic 1>
│   ├── <Category>
│   │   ├── <Technique> (<qualifier>) [Author 2024][E]{field}
│   │   ├── <Technique> [Author 2023][E]{sim+testbed}
│   │   ├── <Technique> [Author 2022][E]{testbed}
│   │   └── <Technique> [Author 2009][A]  — no included evidence (bounded search)
│   ├── <Adjacent category: context>  — no included evidence (bounded search)
│   │   └── <Technique> [Author 2005][X]  — no included evidence (bounded search)
│   └── <Topic> (excluded: context only)  — no included evidence (bounded search)
│       └── <Technique> [Author 2017][X]  — no included evidence (bounded search)
└── <Subtopic 2>
    └── <Category>  — no included evidence (bounded search)
        └── <Technique> [Vendor][G]  — no included evidence (bounded search)
```

## 6. Phase 3: Drafting

Write in an academic register with `[Author, Year]` citations. The draft is structured as follows:

1. Context.
2. One section per level-1 node of the tree, in the tree's order, with one subsection per level-2 node and one for any category omitted from the tree under §5.3. Within these, cover the methods reported in the literature and their developments over time, where the evidence supports them.
3. Cross-cutting findings.
4. Open challenges.
5. Conclusion.

"Methods" here means methods in the reviewed literature. The review's own procedure is described only in the Protocol section (§7).

If `section_char_cap` is set, condense or split sections without dropping material findings.

Share sections for feedback when the user asks for it. If feedback introduces a new subtopic, it falls under §4.5.

## 7. Output: `InputGatedEvidence.md`

1. **Protocol.** As approved in Phase 0, or as revised under §4.5. Identify the approved execution profile and waivers, and report structural, factual-source and interpretation verification separately. It lists the sources by class with the route used for each and any waived class, states the approved citation-chasing mode, trigger decisions by subtopic, whether required chasing ran and any limitations, and gives one line with the number of included studies per publisher family.
2. **Taxonomy tree.** As specified in §5.3. It precedes the narrative so that it orients the reader.
3. **Literature review.** The narrative from Phase 3.
4. **Next-search worklist.** A short, forward-looking list of at most 12 lines under four headings. *Open work*: required chase seeds not yet read, the candidates awaiting abstracts and the unresolved records, each by ID or short title, taken from the unmet obligations. *Gaps*: tree branches or subtopics with no `[E]` citation, or whose only drawn citations are `{sim}`, or whose included papers are all not drawn, named as unassessed and never as absent. *Terms to try*: up to 8 terms or phrases that occur in included papers' titles, abstracts or table rows and are not approved scope terms or method families. *Where to look*: sources or venues in which included papers cluster that were not planned sources. Every item is a proposal: nothing in it changes the protocol until approved under §4.5, and it makes no claim of absence (I5). It lists no past query string, count, exclusion or screening decision from the working state; these belong only to the distinct Protocol provenance summary, not the forward-looking worklist. When the status is `PROTOCOL_MET` and no tree branch is unassessed, write `None proposed`.
5. **Paper table.** One row per DELTA record, with columns: ID, title, authors, year, venue, publication type, peer-review status, D, E, L, T, key finding, limitations, E–T–A appraisal (three labels with concise grounded rationale), access status, identifier.
6. **BibTeX.** Every cited entry, in a fenced `bibtex` block. This is the single bibliographic source of truth: citation keys map to the inline citations, and no separate reference list is kept. Tag each entry's tier with `keywords = {evidence|anchor|adjacent|grey}`.

**Search provenance and aggregate screening summary (mandatory, within Protocol).** Supply a compact Markdown table with one row **per executed or explicitly reused distinct query**: query ID, exact query string, subtopic, source, execution date, route, observed screened count, observable unscreened count or `unknown`, and stop reason. Include citation-chase routes/seeds in a separate short table when performed. Include observed aggregate counts of hits, duplicates, title/abstract exclusions, stage-2 exclusions, unresolved, eligible, capped-but-not-selected and included studies, with `unknown` where unobservable and no invented reconciliation. Preserve record-level screening judgments and individual exclusion reasons in working state, not the report. If the provenance table cannot be produced from actual state, report a G1 unmet obligation and `PROTOCOL_PARTIAL`; do not claim external reproducibility. State that replaying queries later may produce different results.

**Factual and interpretive assurance disclosure (mandatory, within Protocol).** If SI-01 was used, disclose `semantic_assessment` mode and its limits; model-assessed evidence is never independent checking. Give three independent fields: `structural_verification`, `source_claim_check`, and `scientific_interpretation_check`. For source-claim checks, distinguish source-accessible/locator-grounded from independently rechecked, specifying the checked claim IDs and evidence locators when checks really occurred. `PROTOCOL_MET` never implies that factual or interpretive verification happened. Neither a machine schema validator nor the model's own source rereading is an independent reviewer.

**Per-query screening-depth disclosure.** In the Protocol section, report the approved `per_query_stop` value, the count of queries (and required citation-chase seeds) stopped with `no_yield_limit`, and observed screened/unscreened hit totals where measurable. State when the source did not expose further hits and do not estimate them. Report any approved extension and its reason. A `no_yield_limit` stop is an operational decision only, never a statement of scientific adequacy, completeness, or exclusion of unscreened studies.

**Unresolved-eligibility disclosure.** In the Protocol section, state the approved `bounded_limits` fraction and its operational (not evidentiary) role, the observed numerator and denominator, the ratio or `undefined` if there are no screened unique studies, and whether the bound was exceeded. Without publishing the record-level screening log, identify any `potentially consequential` or `indeterminate` unresolved studies by stable ID or short title, name the affected subtopics or conclusions and limitations, and summarize attempted resolution at a high level. Preserve full decision and attempt histories in working state only. Distinguish an unresolved study from an excluded or included study; do not interpret a compliant proportion as proof of trustworthy or comprehensive evidence. Any amended limit must be approved and recorded in the Protocol.

**Query-budget disclosure.** In the Protocol section, identify the approved distinct-query ceiling per subtopic, whether each subtopic stopped on the heuristic saturation indicator or budget exhaustion, any unexecuted mandatory coverage, and any proposed extension. A budget stop never supports a claim of exhaustive or scientifically adequate retrieval.

**Completion status.** State `PROTOCOL_MET`, `PROTOCOL_MET_BOUNDED` or `PROTOCOL_PARTIAL`, the verification mode, the state medium and the scope line (§3.1), at the top of the Protocol section. Under the status, give two separate lists: **Unmet obligations**, each marked effort or bounded (empty only for `PROTOCOL_MET`), and **Recorded limits**, items that do not change the status, such as the access level of each paper, identifier-derived years, authors or venues not retrieved, and the reviewer and verification mode. For `PROTOCOL_PARTIAL` and `PROTOCOL_MET_BOUNDED`, avoid definitive absence-of-evidence claims for the affected portions. The status must agree with G0–G5 (§3.1).

**Accounting schema (minimum; detailed study-level state remains internal; aggregate counts are emitted in the Protocol provenance summary).** Record counts for observed retrieved hits, duplicate hits merged, unique studies identified, unique studies left unscreened at stage 1 (if any), unique studies screened at title/abstract, stage-1 exclusions, studies advanced to stage 2, full-text exclusions, unresolved eligibility (with numerator, unique title/abstract-screened denominator, ratio, impact tags, and resolution-attempt records), eligible studies before any cap, eligible-but-not-selected under `max_papers`, and included studies. Summarize full-text exclusions by named clause and retraction; ensure reason counts total the full-text exclusion count. For each query or chase seed, retain observed screened-hit counts, observably returned unscreened-hit counts, and stop reason (`no_yield_limit` when applicable); for a query stopped early, report observable unscreened hits separately; if unique-study deduplication of those hits is unavailable, do not fold raw hit counts into unique-study equations. Never estimate counts hidden by an API, inaccessible pages, result caps, or unavailable pagination; describe those limits instead.

**Accounting reconciliation (on the working state).** With fully observed and deduplicated retrieved hits, verify `retrieved hits = duplicate hits merged + unique studies identified`; `unique studies identified = unscreened unique studies + title/abstract screened unique studies`; `title/abstract screened = title/abstract excluded + advanced to stage 2`; `advanced to stage 2 = full-text excluded + unresolved + eligible before cap` only if every advanced study received a final disposition; otherwise add a separately reported `pending stage-2 assessment` count. Finally, verify `eligible before cap = included + cap-not-selected`. Ensure a study never contributes to two terminal dispositions. If retrieval is only partially observable or full-text counts use other unit definitions, state the limitation explicitly and reconcile only observed, comparable units.

Do not include a record-level screening log or separate methods record, and do not deliver additional files. Include the mandatory compact query-level provenance and aggregate screening summary in the Protocol section; it is not a record-level screening log. The worklist (item 4) is none of these: it proposes work and records no past query, count or exclusion. The working state of §3.1 is not a deliverable.

### Final check

Before delivery, confirm each item. A failed `[V]` item means `state_valid = false` (§3.1). A failed `[C]` item that is an effort obligation means `PROTOCOL_PARTIAL`, and one that is a bounded item (§3.1) means `PROTOCOL_MET_BOUNDED` unless it exceeds its limit. Each is stated as an unmet obligation.

- `[V]` the completion status, verification mode, state medium and scope line match the recorded gates, coverage and validator report (a `machine` scope line lists exactly the checks the validator reported); bounded retries did not silently change approved sources or evidence access;
- `[V]` each of invariants I1–I6 holds;
- `[V]` profile, source minima, waivers, and any binding publisher-diversity rule agree with the approved G0 protocol; no profile change bypassed §4.5;
- `[V]` every final inclusion has all eligibility clauses positively established in its source-grounded ledger, regardless of access status; every unresolved clause leaves the record uncertain, and appraisal cannot modify a disposition;
- `[C]` every actually executed/reused distinct query appears with its exact string/date/source/route and observed counts in the Protocol provenance summary; missing provenance is an effort obligation;
- `[V]` structural/source-claim/scientific-interpretation assurance declarations distinguish actual checking from model judgment and never equate `PROTOCOL_MET` with factual certification;
- `[V]` the planned sources cover each class of §4.1 or record it as waived, the publisher-family distribution is tabulated from the included records, and every citation-chase record carries its seed ID, with recorded conditional trigger decisions;
- `[C]` every coverage requirement of §4.2 was met, and every subtopic either met coverage and the heuristic saturation stop or met coverage and exhausted its approved operational `query_budget` (recorded as a bounded item, never scientific adequacy); uncovered required cells remain effort obligations even if the ceiling was reached;
- `[V]` the recorded query list (working state) matches actual query strings, sources, dates, access routes, and order; each query and required chase seed applies the approved `per_query_stop` counter with reset-on-yield, records observed screened/unscreened counts and the true stopping reason (`no_yield_limit` if hit), never infers completeness from the limit or excludes unscreened hits, and any increase has §4.5 approval; every unmet coverage cell is recorded as incomplete;
- `[V]` every query reused from an earlier run carries its original string, source, date and route in the persistent state, and the Protocol lists the reuse;
- `[V]` the Protocol separates Unmet obligations from Recorded limits, and the status agrees with the kinds of the listed obligations (§3.1);
- `[V]` each unresolved study has a stable ID, pending eligibility clause, missing or conflicting evidence, documented feasible resolution attempts, and grounded potential-impact tag; the unique-study unresolved ratio is recalculated from state without premature rounding (`undefined` for zero denominator), changes to `bounded_limits` were approved, the Protocol discloses potentially consequential or indeterminate cases and qualifies affected claims, and no threshold compliance is called scientific reliability;
- `[V]` the worklist has at most 12 lines, every term in it occurs in an included paper's title, abstract or table row, it names no past query string, count or exclusion, and each proposal is left to approval under §4.5;
- `[V]` every citation resolves to a BibTeX entry;
- `[V]` if SI-01 is used, its input assertions have exact source spans, current document/claim hashes, recorded evaluator provenance and nonempty rationales; qualified partial claims remain qualified; contradicted, stale, insufficient, and unassessed claims are not silently used; model assessments do not overwrite human attestations or imply independent scientific verification;
- `[V]` every DELTA field of every included paper has a value, or an explicit `Not reported`, `Not accessed` or `Not applicable`; every included paper has three non-exclusionary E–T–A appraisal judgments and grounded rationales under §5.1.1;
- `[V]` every included paper appears in at least one leaf of the tree, or in the not-drawn note when its E field is `Not reported`, `Not accessed` or `Not applicable`, and is tagged `[E]` (tier precedence);
- `[V]` every category and leaf without an `[E]` citation carries exactly one marker, chosen as in §5.3;
- `[V]` if `max_papers` bound, no placement record or unselected eligible record appears in the output;
- `[V]` every `[E]` citation in the tree carries an evidence-design annotation, none carries `{unknown}` or `{n/a}`, and the not-drawn note holds exactly the papers whose E field is `Not reported`, `Not accessed` or `Not applicable`;
- `[V]` every `[X]` citation comes from a permitted source, and each branch is within `context_per_branch`;
- `[V]` every work in any tier has a recorded retraction result, and no work recorded `retracted` appears in any tier;
- `[V]` no work covered by a `hide` exclusion appears anywhere in the output;
- `[V]` the level-1 nodes match the approved subtopics exactly;
- `[V]` publication type and peer-review status are separate columns in the paper table;
- `[V]` citation-chasing modes, per-subtopic trigger evidence, seed feasibility, and required execution outcomes follow §4.6; `not triggered` and `off` generate no chasing obligation, while incomplete required chasing is classified under §3.1;
- `[V]` the working-state counts cover the §7 minimum schema and satisfy every applicable reconciliation equation, except that a count or equation whose state is no longer available (§3.1) is an unmet `[C]` obligation, not a `[V]` failure;
- `[V]` screening followed §4.4: calibration preceded any yield-counting decision, each final exclusion is grounded in a named clause, uncertain records were not forced into exclusions, no E–T–A appraisal was used to exclude or select studies, and any rule amendment was approved under §4.5;

## 8. Example

> Run a literature review on how stochastic methods are used in spectrum sensing. Scope: Stochastic Resonance and POMDP-based methods in IoT and UAV systems. Exclude deep-learning optimization and shadowing models. Search arXiv, IEEE Xplore, and ScienceDirect.

```yaml
review_question: "How are stochastic methods used in spectrum sensing?"
scope:
  subtopics: ["Stochastic Resonance", "POMDP-based methods"]
  contexts: ["IoT systems", "UAV systems"]
  method_families: ["Stochastic-resonance detectors", "POMDP / belief-state sensing policies"]
exclusions:
  - {topic: "Deep-learning optimization", visibility: context}
  - {topic: "Shadowing models", visibility: hide}
publication_window: [2022, 2026]
publication_types: [journal, conference, preprint, survey, technical_report]
language: English
sources:
  - {name: arXiv, reached: direct}
  - {name: IEEE Xplore, reached: web search}
  - {name: ScienceDirect, reached: web search}
  # added in Phase 0 and approved: one class-I and one class-G source, and a fourth class-P source
  - {name: MDPI, class: P, reached: web search}
  - {name: Semantic Scholar, class: I, reached: web search}
  - {name: ITU-R and ETSI reports, class: G, reached: web search, subtopics: ["POMDP-based methods"]}
bounded_limits: 0.10  # operational unresolved-eligibility tolerance; not a reliability criterion
citation_chasing: conditional
execution_profile: standard
query_budget: 6   # approved operational ceiling per subtopic, not a completeness criterion
per_query_stop: 20  # consecutive screened no-yield hits; operational depth limit only
taxonomy_mode: landscape
output: InputGatedEvidence.md
```

With this scope, coverage requires each subtopic in the four class-P and class-I sources, the class-G source for its listed subtopic, and each of the four subtopic × context pairs at least once. Because the user named three sources, the engine kept them and proposed the additions in Phase 0 for approval.

## 9. Optional executable integration and regression expectations

The normative requirements in §§1–8 can be executed manually or with suitable tools. The companion **LitReviewE Execution Engine v0.6 + SI-01** provides a partial implementation, not a replacement for this skill. Its persistent SQLite registry can associate retrieved text, exact evidence spans and semantic assessments with studies and DELTA fields. Its `semantic.py` evaluator interface is dependency-injected; the shipped controlled tests use fixture responses. An installed evaluator must be explicitly configured, calibrated on expert-reviewed claims, and evaluated for false-supported and overgeneralized interpretations before relying on unattended scientific interpretation. The engine has not demonstrated dependable live OpenAlex connectivity in the reported environment, nor complete taxonomy and G0–G5 certification.

**Integration preflight.** Check database integrity, stable study/document IDs, access-status compatibility, evaluator availability, assessor provenance, source hash freshness and explicit protocol authorization. If a check fails, block the affected automated operation and record an unmet obligation or limitation using §3.1; do not fabricate evidence or claim a completed review. An unavailable SI-01 evaluator alone does not invalidate an otherwise properly executed human-grounded review.

**SI-01 regression suite.** Exercise: (1) directly supported claims; (2) overgeneralization requiring qualification or insufficient status; (3) source contradiction; (4) unavailable necessary details; (5) empty rationale rejection; (6) model/human status separation; (7) source mutation invalidation; (8) contradictory studies retained and qualified; (9) full DELTA requirements; and (10) missing qualification rejection. Include all existing coverage, screening, I1–I6 and G0–G5 consistency tests. Report fixture, live connectivity, semantic-accuracy and independent-review outcomes separately; a passing fixture suite alone does not imply scientific accuracy.

**Delivery contract.** `InputGatedEvidence.md` remains the **only review deliverable**; working SQLite ledgers, test reports and source caches remain execution assets unless separately requested. Status and verification disclosures follow §§3.1 and 7.

## Revision history

The revision history and the open issues are kept in `CHANGELOG.md`. They are non-normative and are not part of this specification. This supplied-file revision replaces all quality-based exclusion with the mandatory descriptive DELTA-derived appraisal (§5.1.1).
