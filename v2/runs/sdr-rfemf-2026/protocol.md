# Phase 0 protocol — run `sdr-rfemf-2026`

Skill: `literature-review-engine` v2.0.0 (`LitReviewE_v2.0.0.md`).
Status: **FROZEN AT G0.** Approved by the requester: profile `standard`, window
2022–2026, four named method families, no contexts. Retrieval may run (R-3-22
satisfied). Protocol fields are frozen; changing `retrieval_observability`, the
window, the families, the contexts or the profile requires §4.5 approval.

## 1. Question and scope, in the requester's words (R-3-02)

> topic: "SDR-based spectrum sensing, RF-EMF exposure measurement, and adaptive indoor electromagnetic field mapping in dense IoT environments."

Subtopics, verbatim:

- "SDR sensing and RF-EMF metrological quantification"
- "Machine-learning-assisted RF-EMF and spectrum sensing in dense IoT deployments"
- "RF-EMF interior mapping and selective sampling"

The three subtopics define the three level-1 taxonomy branches and, with no
contexts declared (§6), the three coverage cells of §4.2.

## 2. Execution profile (R-3-03)

`standard` (default). Effort differences, precisely: at least one class-I and one
class-P source; a class-G source when demonstrably relevant, otherwise an
explicit class-G waiver; citation chasing `conditional`; required coverage and
`query_budget` computed with the §4.2 formula over the approved sources;
publisher-family distribution disclosed as a diagnostic, not a binding gate
(R-3.2-04, R-4.1-14). `extended` would raise this to at least three class-P
sources from at least two publishers plus a mandatory fitting class-G source
(R-4.1-04, R-4.1-06). A profile adjusts effort only, never I1–I6, eligibility,
uncertainty or source grounding. Changing it is open at this gate.

## 3. Applied defaults (R-3-04)

| Input | Value | Note |
|---|---|---|
| `taxonomy_mode` | `landscape` | includes anchor and adjacent `[X]` references (§5.3); `anchors_per_leaf` ≤ 2, `context_per_branch` ≤ 3 |
| `per_query_stop` | `20` | **operational screening-depth limit**, not a completeness claim: 20 consecutive screened results without yield per query or chase seed; the counter resets on new yield; the stop reason is recorded as `no_yield_limit`; screened hits and observable unscreened hits are recorded; raising it requires §4.5 approval |
| `bounded_limits` | `0.10` | operational unresolved-eligibility tolerance over unique title/abstract-screened studies, **not** a guarantee of evidence quality; per-study provenance, resolution attempts and a qualitative potential-impact assessment are mandatory; changing it requires §4.5 approval |
| `citation_chasing` | `conditional` | trigger rules of §4.6 evaluated after initial retrieval and screening; **one round maximum** |
| `publication_window` | **2019–2026** (§4.5 amendment) | G0 approved 2022–2026; amended to 2019–2026 by §4.5 after screening showed the 2022 cut removed the SDR-for-exposure foundation. Partial coverage for the current year |
| `publication_types` | journal, conference, preprint, survey/review, technical report | as §2 |
| `language` | English | as §2 |
| `max_papers` | **no cap** | if a cap is set later, §4.4 selection applies and §7 must state the set may be incomplete |
| `section_char_cap` | none | as §2 |
| `source_diversity` | ≥ 3 publisher families and no family above 60% with ≥ 5 included studies | diagnostic unless the profile makes it binding; reported in the Protocol section either way |
| `query_budget` | see §7 | operational resource ceiling, not a measure of evidentiary completeness |
| `retrieval_observability` | see §7 | declared per source from the connectivity probe; frozen at G0 |

## 4. Exclusions (R-3-05)

None declared by the requester. Nothing is hidden or shown as context on that
basis. Any exclusion added later carries `visibility: hide` (default) or
`context`, and in `landscape` mode the Protocol states which (R-3-05).

## 5. Approved method families (R-3-06)

The scope lists no method families, so this was answered explicitly at G0. The
four families below are **approved** and are the approved method families for
level-2 categories:

1. SDR and embedded spectrum-monitoring front-ends (wideband capture, energy and
   cyclostationary detection, calibration chains)
2. Cooperative sensing and learning-based detection in dense IoT deployments
3. RF-EMF metrological quantification (probe and chain calibration, uncertainty,
   exposure metrics)
4. Spatial interpolation and selective sampling for indoor exposure maps

## 6. Contexts and coverage cells (R-3-07)

No contexts or populations were declared, so coverage is **three cells**, one per
subtopic. Declaring contexts (for example industrial vs. residential indoor
environments) multiplies the coverage cells and raises the ceiling below; that is
open at this gate.

## 7. Planned sources by class, probes and query budget (R-3-11..R-3-14)

One connectivity probe per source was run before this protocol: a single lookup
of a known record, no candidate retrieval. Results below are observed, not
assumed.

| Source | Class | Route | `retrieval_observability` | Probe (one known record) |
|---|---|---|---|---|
| OpenAlex | I | direct API | `ordered_counts` | 200, JSON work record returned |
| Crossref | I | direct API | `ordered_counts` | 200, JSON work record returned. **Class-I retrieval source after amendment A2** (substitute for Semantic Scholar). Also the retraction-check route (R-4.3-07) |
| Semantic Scholar | I | direct API | `ordered_counts` | API answered; the probe DOI is not indexed there (404 record, not an unreachable source). **Replaced under amendment A2**: HTTP 429 on the coverage query and on one bounded retry, no approved substitute existed at that time |
| arXiv | P | direct API | `ordered_counts` | 200 on `https://export.arxiv.org` (the `http://` endpoint 301-redirects), Atom feed with an ordered entry list |
| IEEE Xplore | P | web search restricted to domain | `partial` | 202 with no body: bot-gated, no order or counts exposed by direct fetch |
| MDPI | P | web search restricted to domain | `partial` | 403 Access Denied on direct fetch |
| Frontiers | P | web search restricted to domain | `partial` | site answered, requested record 404; no result list exposed |
| ITU-R (SM series) | G | web search restricted to domain | `partial` | 200, recommendation page returned. Applies to subtopics 1 and 3 |
| ETSI (EMF exposure standards) | G | web search restricted to domain | `partial` | site answered, probed deliverable path 404. Applies to subtopics 1 and 3 |

A `none` declaration would forbid invented counts and absence-of-evidence
claims; no source here is declared `none`. At the declared levels, a counter a
source does not expose is listed under Unmet obligations as a bounded item
(§3.1), not as an unmet effort obligation. Levels are frozen at G0; changing one
requires §4.5 approval (R-3.12).

Applicability and ceiling, computed with the §4.2 formula
`query_budget = mandatory coverage queries + 2 narrowed + 2 contingency`, where
mandatory coverage is one query per applicable source plus one per
subtopic × context cell not already carried:

| Subtopic | Applicable sources | Mandatory | Narrowed | Contingency | `query_budget` |
|---|---|---:|---:|---:|---:|
| 1. SDR sensing and RF-EMF metrological quantification | OpenAlex, Semantic Scholar, arXiv, IEEE Xplore, MDPI, Frontiers, ITU-R, ETSI | 8 | 2 | 2 | **12** |
| 2. Machine-learning-assisted RF-EMF and spectrum sensing in dense IoT deployments | OpenAlex, Crossref, arXiv, IEEE Xplore, MDPI | 5 | 2 | 2 | **9** |
| 3. RF-EMF interior mapping and selective sampling | OpenAlex, Semantic Scholar, arXiv, IEEE Xplore, MDPI, Frontiers, ITU-R, ETSI | 8 | 2 | 2 | **12** |
| **Total ceiling** | | | | | **33 distinct queries** |

This ceiling is an operational resource limit, not a measure or guarantee of
evidentiary completeness. Source and context coverage is a separate obligation:
coverage queries and recorded retries never draw on the narrowed or contingency
margin, so completing mandatory coverage cannot exhaust the ceiling by
construction (R-4.2-19). An early stop is available on the §4.2 saturation
heuristic. A third contingency query, or exceeding the total ceiling, requires
§4.5 approval. Reaching the ceiling without the saturation indicator is a
`budget-stopped` bound item and cannot support a claim of exhaustive or
scientifically adequate retrieval (R-4.2-23, R-7-24). Index-first order per
subtopic: a class-I query first, then class-P and class-G (R-4.1-09).

## 8. Eligibility rule (R-3-08, R-3-16..R-3-20)

A record is eligible if and only if it satisfies all five conditions:

1. inside the approved publication window;
2. in the approved language;
3. of an included publication type;
4. directly addresses the question within the approved scope;
5. is not covered by a stated exclusion.

Eligibility is decided before appraisal and never by citation count, venue
prestige, relevance score or agreement with a conclusion (I3). Every eligible
study stays eligible regardless of appraisal; the §4.4 evidence-sufficiency test
and the mandatory DELTA-derived descriptive E–T–A appraisal (§5.1.1) qualify
interpretation and never exclude.

## 9. Reuse from an earlier run (R-3-15)

None. No persistent state exists for this question; this is a fresh run.

## 10. Working state and validator

The §3.1 working state will be created at `/runs/sdr-rfemf-2026/state.json` once
this protocol is frozen at G0, and validated with
`python3 tools/enforce_state.py state.json` (schema `state.schema.json`, §7
accounting equations and gates G0–G5). The validator performs no retrieval, no
screening judgment and no independent review (R-3.1-65/66).

## 11. G0 decision record (R-3-21, R-3-22)

| Question | Answer |
|---|---|
| Profile | `standard` |
| Publication window | 2022–2026 (the §2 default; the 2015–2026 proposal was declined) |
| Method families | Named and approved, the four in §5 |
| Contexts | None declared: three coverage cells, ceiling 33 |
| Protocol | Approved and frozen at G0 |

**§4.5 amendment A1 (after G0).** `publication_window` changed from
2022–2026 to **2019–2026**, approved by the requester after the first class-P
screening showed that 5 of the 24 hits excluded only by the window were the
SDR-for-RF-exposure foundation (low-cost SDR RF exposure assessment 2019, USRP
isotropic near-field 2021, ANN uplink prediction from multi-floor indoor
campaigns 2021, 5G/B5G exposure assessment limits 2021, 5G EMF open questions
2021). The 5 records were re-screened to stage 2; 2 records (2015 and 2017) stay
out of window. `Q-S1-01` on OpenAlex ran with the pre-amendment filter, so
2019–2021 is not retrieved on that source: recorded as effort obligation
`O-Q-S1-01-WINDOW-DELTA`. No other frozen field changed.

**§4.5 amendment A2 (after G0).** Semantic Scholar returned HTTP 429 on its
subtopic-1 coverage query and on one bounded retry (R-4.1-02, R-4.1-08). The
requester approved **Crossref as the class-I substitute**. Crossref was already
probed (200, ordered JSON records) and also carries the retraction check
(R-4.3-07). The substitution is one-for-one, so the §4.2 formula yields the same
ceilings (12 / 9 / 12 = 33): no ceiling change. Semantic Scholar leaves the
planned set and its three coverage cells become Crossref cells.

**§4.5 amendment A3 (after G0).** Subtopic 2 reworded with requester approval.
Old wording, verbatim: "Cooperative sense and machine learning in dense IoT".
New wording, verbatim: "Machine-learning-assisted RF-EMF and spectrum sensing in
dense IoT deployments". Reason: under the old wording the branch produced zero
eligible studies (`O-SUBTOPIC-2-ZERO`); the 65 screened hits were cognitive-radio
detection and classification, which the explicit eligibility rule excludes. The
new wording keeps machine learning and spectrum sensing but binds them to RF-EMF
measurement, exposure estimation or field characterisation. Consequences: the 5
recorded subtopic-2 coverage queries (`Q-S2-01` … `Q-S2-05`) ran under the
superseded wording and are therefore not evidence that the amended question is
covered, and the 65 `not_question` exclusions were decided against the old wording
and are not re-screened yet. The subtopic ceiling stays 9 (5 coverage + 2 narrowed
+ 2 contingency), so four query slots remain unspent. Recorded as effort
obligation `O-Q-S2-AMENDMENT-DELTA` (R-4.2-19). The coverage cells stay `met`
because every planned source was queried for this branch; the wording delta is
carried by the obligation, not by resetting cells that were in fact queried. The
subtopic-2 source list in the budget table was also corrected for amendment A2
(Semantic Scholar → Crossref). No other frozen field changed.

G0 is passed. No other ambiguity was left open, so retrieval proceeds under this
frozen protocol. Any later change to a frozen field goes through §4.5 approval.
