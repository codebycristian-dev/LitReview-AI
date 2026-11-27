# InputGatedEvidence — OED in Vertical Electrical Sounding (VES)

## 1. Protocol

**Run ID:** `VESOED-20261111-1` · **Search date:** 2026-11-11 · **Specification:** `LitReviewE_v1.12.23.md` · **State:** `file` (separate working JSON)

**Completion status: `PROTOCOL_PARTIAL`** · **`state_valid: true`** · **`verification: manual`**

> No script ran for the review specification’s validation interface. The model checked state structure, gates, coverage, counts, IDs, tier constraints and Markdown/BibTeX integrity by recomputation from the state. Retrieval, screening judgment, and the factual accuracy of extracted values and claims were judged by the model alone and were not independently checked.

- **Structural verification:** `manual` (a separate Python consistency calculation checked selected accounting invariants and query-budget allocation; it was not the v1.12.23 companion validator).
- **Source-claim check:** `not_independently_checked`; no included-study claims exist to recheck. Screen-exclusion decisions were model-assessed from linked source extracts.
- **Scientific interpretation check:** `not_independently_checked` (single model reviewer).
- **Semantic assessment (SI-01):** `not_run`.

### Approved Phase 0 protocol

**Research question:** How is Optimal Experimental Design (OED) formulated, implemented, and evaluated in Vertical Electrical Sounding (VES)?

- **S1:** OED formulation in VES — objectives, design variables, physical constraints, information/uncertainty criteria.
- **S2:** OED implementation in VES — algorithms, electrode configurations, measurement selection and deployment.
- **S3:** OED evaluation in VES — validation, metrics, comparisons and limitations.
- **Eligibility:** English journal articles, conference papers, preprints, surveys/reviews and technical reports dated 2022–2026 (to November 11, 2026) that directly investigate experimental measurement design in DC VES. VES inversion alone, routine fixed-array surveys and ERT-only OED are outside the question.
- **Method families and contexts:** none predefined; any level-2 families must emerge from included studies. No listed exclusions beyond eligibility; no source-class waiver.
- **Profile:** `standard`; **taxonomy:** `landscape`; **citation chasing:** `conditional`, maximum one round; **diversity:** diagnostic, not binding; **max_papers:** unlimited.
- **Limits:** `per_query_stop=20` consecutive *observably* no-yield screened hits; unresolved-eligibility operational fraction `≤0.10`; `anchors_per_leaf=2`, `context_per_branch=3`. No changes were approved.

### Source coverage and observability

| Class | Approved source | Executed route | Frozen observability | Actual coverage |
|---|---|---|---|---|
| I | OpenAlex | Web search restricted to `openalex.org/works` | `none` | **Incomplete:** restricted searches surfaced no usable record list and attempted API access failed; this is **not** zero scholarly yield |
| P | ScienceDirect / Elsevier | Publisher-domain web search; direct records frequently 403 | `none` | Queries executed and candidate text found in search extracts; no source-returned ordered hit list |
| G | USGS Publications Warehouse | Domain-restricted web search | `none` | Queries executed; some older background documents seen, but no claim of 2022–2026 zero yield |

No previously persisted review state was available for reuse; all queries below were executed on this date. The Phase 0 connectivity description of OpenAlex could not be reproduced for search retrieval with the available interface.

### Query-budget and source/subtopic coverage

| Subtopic | Mandatory coverage queries (I/P/G) | Narrowed | Contingency | Planned total / ceiling | Observed stop |
|---|---:|---:|---:|---:|---|
| S1 | 3 | 2 | 2 | 7 / 7 | `stop_not_certifiable (unobservable)`; OpenAlex cell incomplete |
| S2 | 3 | 2 | 2 | 7 / 7 | `stop_not_certifiable (unobservable)`; OpenAlex cell incomplete |
| S3 | 3 | 2 | 2 | 7 / 7 | `stop_not_certifiable (unobservable)`; OpenAlex cell incomplete |

**Unapproved extra searches:** 9 identifiable additional searches (Q04–Q06, Q13–Q18). They comprise S1: 3, S2: 5, S3: 1; actual distinct query counts were S1: 10, S2: 12, S3: 8 against approved ceilings of 7 each. The extras are disclosed below, are **not** retroactively authorized as a source or budget amendment, and constitute a material procedural deviation. The approved seven source-specific queries per subtopic (21) are all logged; source coverage is not certified when the source was unreachable. Two contingency queries were used per subtopic. No three-contingency override is claimed. No heuristic saturation is claimed.

### Exact executed-query provenance

For approved sources, declared `none` means result order, screened-hit count and observable-unscreened count are not exposed by the intermediary search interface. The **individual records actually inspected** are screened in the internal working state; the entire source-result pool is not. The query row stop reason `not observable` refers to unavailable within-query stopping observation, not a claim of source exhaustion.

| ID | Exact submitted query | Subtopic | Source | Date | Route | Screened | Observable unscreened | Stop reason / status |
|---|---|---|---|---|---|---|---|---|
| Q01 | `site:openalex.org/works "vertical electrical sounding" "optimal experimental design" 2022..2026` | S1 | OpenAlex | 2026-11-11 | web search | not observable | not observable | `not observable` |
| Q02 | `site:openalex.org/works "vertical electrical sounding" "electrode spacing" "optimization" 2022..2026` | S2 | OpenAlex | 2026-11-11 | web search | not observable | not observable | `not observable` |
| Q03 | `site:openalex.org/works "vertical electrical sounding" "sensitivity" "validation" 2022..2026` | S3 | OpenAlex | 2026-11-11 | web search | not observable | not observable | `not observable` |
| Q04 | `optimal experimental design vertical electrical sounding resistivity 2023 2024 2025` | S1 | unrestricted web | 2026-11-11 | web search | not observable | not observable | **outside approved protocol**; not observable |
| Q05 | `vertical electrical sounding optimized electrode spacing sounding arrays 2022 2026` | S2 | unrestricted web | 2026-11-11 | web search | not observable | not observable | **outside approved protocol**; not observable |
| Q06 | `vertical electrical sounding geophysical inversion Bayesian survey design 2022 2026` | S1 | unrestricted web | 2026-11-11 | web search | not observable | not observable | **outside approved protocol**; not observable |
| Q07 | `site:sciencedirect.com/science/article/ "vertical electrical sounding" "optimal electrode" 2022 2026` | S1 | ScienceDirect | 2026-11-11 | web search | not observable | not observable | `not observable` |
| Q08 | `site:sciencedirect.com/science/article/ "vertical electrical sounding" "survey design" optimization` | S2 | ScienceDirect | 2026-11-11 | web search | not observable | not observable | `not observable` |
| Q09 | `site:sciencedirect.com/science/article/ "vertical electrical sounding" "evaluation" "electrode spacing"` | S3 | ScienceDirect | 2026-11-11 | web search | not observable | not observable | `not observable` |
| Q10 | `site:pubs.usgs.gov "vertical electrical sounding" "optimal" electrode spacing` | S1 | USGS Publications Warehouse | 2026-11-11 | web search | not observable | not observable | `not observable` |
| Q11 | `site:pubs.usgs.gov "vertical electrical sounding" "survey design" 2022 2026` | S2 | USGS Publications Warehouse | 2026-11-11 | web search | not observable | not observable | `not observable` |
| Q12 | `site:pubs.usgs.gov "vertical electrical sounding" "resolution" "evaluation" 2022 2026` | S3 | USGS Publications Warehouse | 2026-11-11 | web search | not observable | not observable | `not observable` |
| Q13 | `OpenAlex "A Wenner array routine for optimum electrode spacing selection"` | S2 | unrestricted web | 2026-11-11 | web search | not observable | not observable | **outside approved protocol**; not observable |
| Q14 | `site:openalex.org "A Wenner array routine"` | S2 | unrestricted web | 2026-11-11 | web search | not observable | not observable | **outside approved protocol**; not observable |
| Q15 | `site:sciencedirect.com/science/article "VES" "optimal" "electrode spacing" 2023` | S1 | ScienceDirect | 2026-11-11 | web search | not observable | not observable | **outside approved protocol**; not observable |
| Q16 | `site:sciencedirect.com/science/article "VES" "survey design" "sensitivity" 2024` | S2 | ScienceDirect | 2026-11-11 | web search | not observable | not observable | **outside approved protocol**; not observable |
| Q17 | `site:sciencedirect.com/science/article "VES" "optimized array" resistivity sounding` | S3 | ScienceDirect | 2026-11-11 | web search | not observable | not observable | **outside approved protocol**; not observable |
| Q18 | `site:pubs.usgs.gov/publication/ resistivity sounding electrode spacing 2023` | S2 | USGS Publications Warehouse | 2026-11-11 | web search | not observable | not observable | **outside approved protocol**; not observable |
| Q19 | `site:sciencedirect.com/science/article "vertical electrical sounding" "design" "sensitivity" 2022..2024` | S1 | ScienceDirect | 2026-11-11 | web search | not observable | not observable | `not observable` |
| Q20 | `site:sciencedirect.com/science/article "vertical electrical sounding" "information" "experimental design" 2025..2026` | S1 | ScienceDirect | 2026-11-11 | web search | not observable | not observable | `not observable` |
| Q21 | `site:sciencedirect.com/science/article "electrical sounding" "optimized acquisition" 2022..2026` | S1 | ScienceDirect | 2026-11-11 | web search | not observable | not observable | `not observable` |
| Q22 | `site:sciencedirect.com/science/article "resistivity sounding" "optimal measurement" "electrode" 2022..2026` | S1 | ScienceDirect | 2026-11-11 | web search | not observable | not observable | `not observable` |
| Q23 | `site:sciencedirect.com/science/article "vertical electrical sounding" "spacing" "optimization" 2022..2024` | S2 | ScienceDirect | 2026-11-11 | web search | not observable | not observable | `not observable` |
| Q24 | `site:sciencedirect.com/science/article "vertical electrical sounding" "design" "field" 2025..2026` | S2 | ScienceDirect | 2026-11-11 | web search | not observable | not observable | `not observable` |
| Q25 | `site:sciencedirect.com/science/article "Wenner" "optimum" "resistivity measurements" "sounding" 2022..2026` | S2 | ScienceDirect | 2026-11-11 | web search | not observable | not observable | `not observable` |
| Q26 | `site:pubs.usgs.gov "resistivity soundings" "data acquisition" "spacing" 2024..2026` | S2 | USGS Publications Warehouse | 2026-11-11 | web search | not observable | not observable | `not observable` |
| Q27 | `site:sciencedirect.com/science/article "vertical electrical sounding" "performance comparison" "array" 2022..2024` | S3 | ScienceDirect | 2026-11-11 | web search | not observable | not observable | `not observable` |
| Q28 | `site:sciencedirect.com/science/article "vertical electrical sounding" "electrode spacing" "field validation" 2025..2026` | S3 | ScienceDirect | 2026-11-11 | web search | not observable | not observable | `not observable` |
| Q29 | `site:sciencedirect.com/science/article "resistivity sounding" "experimental design" "resolution" 2022..2026` | S3 | ScienceDirect | 2026-11-11 | web search | not observable | not observable | `not observable` |
| Q30 | `site:pubs.usgs.gov "vertical electrical sounding" "comparison" "uncertainty" 2022..2026` | S3 | USGS Publications Warehouse | 2026-11-11 | web search | not observable | not observable | `not observable` |

All query IDs and exact strings above are generated from the working state. Replaying them later may yield different results; this table **does not guarantee database-level retrieval reproducibility**.

### Screening, bounds, and citation chasing

| Measure | Observed or permitted value |
|---|---|
| Total source-returned hits / duplicates / unique retrieved pool | `undefined_by_environment` (no complete countable results from approved sources) |
| Distinct identifiable ScienceDirect works individually title/abstract-screened | **10**, sampled from surfaced search extracts; **not** the total retrieved pool |
| Stage-1 exclusions among individually screened works | **10** (named clause: not direct OED in VES) |
| Stage-2 advanced / stage-2 exclusions / unresolved / admitted eligible / included | **0 / 0 / 0 / 0 / 0**, limited to assessed records; no claim for unobservable results |
| Capped-but-not-selected | **0** (no cap) |
| Reconciliation of source-retrieved hits to unique screened studies | `undefined_by_environment` |
| `bounded_limits.max_fraction` | 0.10, operational only; numerator/denominator and ratio `undefined_by_environment`, assessed **not applicable**, not passed |
| Per-query `no_yield_limit` stops | **0 verifiably observed**; unobservable source result orders do not authorize a 20-hit depth claim |
| Per-query screened / observable-unscreened totals | `not observable (declared none)` for all three sources |

**Calibration / screening method:** Before tallying outcomes, the model compared a fixed station-layout VES survey (P01), inversion optimization (P02) and a VES-as-ERT-prior study (P04). The substantive boundary was that **OED optimizes which measurements to acquire**, whereas **inversion minimizes mismatch for measurements already acquired**. The examined records were re-evaluated using the same test. Individual failed-clause reasons, identifiers and access statuses remain in the separate working state. No unseen source-side result was screened or excluded by presumption.

**Citation-chasing trigger decisions:**

| Subtopic | Observable trigger | Included seed | Chasing outcome |
|---|---|---|---|
| S1 | Low observed eligible seed yield in inspected sample; overall pool not observable. Family coverage N/A; terminology fragmentation undetermined; lineage not requested | None | `triggered without seed` — one-round chasing not feasible |
| S2 | Low observed eligible seed yield in inspected sample; overall pool not observable. Family coverage N/A; terminology fragmentation undetermined; lineage not requested | None | `triggered without seed` — one-round chasing not feasible |
| S3 | Low observed eligible seed yield in inspected sample; overall pool not observable. Family coverage N/A; terminology fragmentation undetermined; lineage not requested | None | `triggered without seed` — one-round chasing not feasible |

**Publisher-family distribution:** No admitted studies, so distribution and source-diversity diagnostic are not meaningful. **Retraction checks:** no record reached stage-2 admission or tier admission; therefore no eligible work is falsely marked checked.

### Gates and obligations

| Gate | Result | Basis |
|---|---|---|
| G0 Protocol | **Pass** | User explicitly approved the frozen 2022–2026 standard protocol, sources, observability and budget |
| G1 Retrieval | **Fail** | Class-I OpenAlex mandatory coverage unconfirmed; unauthorised additional exploratory queries executed |
| G2 Screening | **Limited pass** | All *individually processed* studies have grounded dispositions; unobservable retrieved set and denominator disclosed, not fabricated |
| G3 Extraction | **Vacuous** | No included studies; no DELTA records or E–T–A judgments can legitimately be generated |
| G4 Synthesis | **Vacuous** | No `[E]` placements or within-window paper claims; absence not inferred |
| G5 Delivery | **Fail for protocol completion** | File structure produced but G1 obligations remain; label cannot exceed `PROTOCOL_PARTIAL` |

**Unmet obligations**

- **EFFORT:** Three index-class OpenAlex cells have unconfirmed coverage: restricted web-index searches and an API link were inaccessible; no substitute approved.
- **EFFORT:** Nine supplemental/exploratory search strings were executed outside the frozen source-specific query budget before this audit; an amendment was not approved and they are not silently counted as compliant mandatory/narrowed/contingency searches.
- **BOUNDED:** None-level observability for the three approved sources prevents source result order, per-query screened/unscreened counters and total search pool reconciliation; retrieved denominator undefined_by_environment.
- **BOUNDED:** S1–S3 end stop_not_certifiable (unobservable) after two narrowed and two contingency queries, not verified saturation.

**Recorded limits** (do not independently determine the status)

- Only individually examined records received a screening disposition; unspecified results of opaque search summaries remain unclassified.
- Direct publisher records sometimes blocked; search-engine extracts are the inspected access route.
- No complete OpenAlex ranked results or USGS in-window candidate list.
- Externally observed in-scope paper not admitted because the frozen source list excludes its discovery source.
- No paper received a retraction check because no paper reached the stage-2 or evidence-tier admission point.
- No independent reviewers or source-claim check were available.

## 2. Taxonomy tree

The taxonomy cannot be populated with evidence-based method families because no candidate was legitimately admitted from the approved retrieval set. In particular, no level-2 family is invented from adjacent ERT or inversion studies.

```text
Optimal Experimental Design (OED) in Vertical Electrical Sounding (VES)
├── S1. OED formulation in VES — not assessed (incomplete coverage)
├── S2. OED implementation in VES — not assessed (incomplete coverage)
└── S3. OED evaluation in VES — not assessed (incomplete coverage)
```

**Synonym mapping:** VES = vertical electrical sounding; DC resistivity sounding = 1-D electrical sounding when performed with sequential electrode spacings. No method-family synonym mapping is supported by `[E]` studies.

**Not drawn:** Not applicable — no included papers. **Tier usage:** no `[E]`, `[A]`, `[X]`, or `[G]` works admitted; this is not a claim that such studies do not exist.

## 3. Literature review

### Context

The fundamental distinction for this question is whether the decision variables control **future VES measurements** (candidate spacings, electrode deployment, sounding stations, repetition allocation and measurement order) or instead control an **inverse-model solver** after data have been collected. This boundary was applied in screening. A web-accessible 2023 study specifically on selecting optimum Wenner electrode spacings was encountered outside the frozen planned sources; it is flagged as a proposal for an approved source extension, not represented as eligible 2022–2026 evidence in this review.

### S1. OED formulation in VES

#### No admitted formulation family (unassessed)

The screened works did not establish an **admissible, attributable** 2022–2026 VES OED objective or mathematical criterion under the approved retrieval protocol. This does **not** mean that VES OED formulation methods are absent from published literature. In particular, the source restriction and incomplete index retrieval preclude a claim about trends, common criteria or mathematical optimality.

### S2. OED implementation in VES

#### No admitted implementation family (unassessed)

The identifiable ScienceDirect papers included routine fixed-spacing sounding campaigns and optimization of *inversion* (for example, particle-swarm estimation of layered resistivity). These were correctly excluded from a review about optimizing acquisition. Implementation evidence for how selected candidate soundings would be generated, constrained and deployed therefore remains **unassessed**, not absent.

### S3. OED evaluation in VES

#### No admitted evaluation family (unassessed)

The observed source extracts described field interpretation or borehole correlation, but those evaluations do not by themselves compare *optimized VES measurement designs* against fixed/logarithmic-spacing baselines. Thus no validated 2022–2026 VES OED effect size, design gain, uncertainty reduction, measurement-cost saving or uncertainty interval can be extracted from admitted studies.

### Cross-cutting findings

**Methodological distinction:** Inversion misfit, convergence speed and reconstructed-layer accuracy are not equivalent to information gained *because an electrode layout or measurement subset was chosen optimally*. A legitimate design comparison would hold the inversion procedure reasonably consistent across optimized and reference acquisitions. This is an **analytic screening principle**, not a synthesis claim about admitted studies.

**Adjacent literature was located but not admitted:** a 2023 Wenner spacing-selection article (Springer) is potentially directly relevant but was found through an unapproved discovery source; a 2025-first-published ERT transient-flow design study (Oxford) is outside the VES-only scope. Neither is elevated to an `[E]` citation by similarity of terminology.

### Open challenges (proposed research design, **not** an included-study finding)

A reproducible **future** VES-OED investigation could explicitly define a finite set of permissible electrode spacings or quadripoles `S`, a layered-earth forward response `g(m,s)`, an assumed noise covariance `C`, and a Jacobian `J_S = ∂g/∂m`. One *proposed*, unverified objective is to choose `S` within a field cost/length budget to maximize `log det(J_Sᵀ C⁻¹ J_S + Λ)`, where `Λ` is prior precision or regularization. Other objectives (parameter variance, depth-sensitive resolution or expected utility) would need justification and source-based benchmarking before being attributed to VES scholarship. An evaluation plan would compare selected and conventional logarithmic sounding sequences across layer contrasts, noise regimes, electrode errors, model misspecification, acquisition time and independent field data. **No claim is made here that an eligible paper implemented or validated this formulation.**

### Conclusion

This is an **incomplete evidence map**, not a negative systematic finding. The approved searches exposed a sharp distinction between VES inverse-parameter optimization and acquisition OED, but failed to establish a complete, source-grounded set of VES OED papers. The next scientific step is a separately approved protocol revision to include a publisher source that hosts direct electrode-spacing optimization work and a reachable scholarly index or approved substitute.

## 4. Next-search worklist

**Open work**
- Resolve the OpenAlex class-I source access/coverage or approve a verifiably reachable replacement, then repeat unconfirmed S1–S3 cells.

**Gaps**
- S1–S3 remain **not assessed (incomplete coverage)**, not demonstrated empty.

**Terms to try**
- None justified under the rule requiring terms from *included* papers; no new search phrase is imposed without approval.

**Where to look**
- Propose adding **Springer Nature / SN Applied Sciences**, where the identified candidate “A Wenner array routine for optimum electrode spacing selection for resistivity measurements over thin subsurface media” ([Eluwole et al., 2023](https://doi.org/10.1007/s42452-023-05332-9)) is hosted. This is a **candidate for a revised protocol**, not an included study.

## 5. Paper table — DELTA + descriptive E–T–A appraisal

No paper was admitted under the frozen protocol, so the required single DELTA record per included study cannot be generated without fabrication. The inspected but scope-excluded records and the externally found candidate remain in **working state**, not in this eligible-paper table.

| ID | Title | Authors | Year | Venue | Publication type | Peer-review status | D | E | L | T | Key finding | Limitations | E–T–A appraisal | Access status | Identifier |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| *No included evidence* | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — |

## 6. BibTeX

No tier-admitted or inline-cited studies were available under the approved protocol. No bibliography entries have been fabricated. The external candidate in the worklist is a research lead only, not a citation supporting the literature review.

```bibtex
% No admitted E/A/X/G entries for this PROTOCOL_PARTIAL run.
```

