# InputGatedEvidence — OED in Vertical Electrical Sounding (VES)

## 1. Protocol

**Completion status: `PROTOCOL_PARTIAL`**  
**state_valid: `true` for the recorded, explicitly bounded observations**  
**verification: `manual`**  
**state: `file` (separate working JSON state)**  
**Execution/search date:** 2026-11-10  
**Skill:** `LitReviewE_v1.12.22`  
**Run ID:** `2026-11-10-R01`

> **Manual-verification scope:** No script ran. The model checked state structure, gates, coverage, counts, IDs, tier constraints and Markdown/BibTeX integrity by recomputation from the state. Retrieval, screening judgment, and the factual accuracy of extracted values and claims were judged by the model alone and were not independently checked.

**Verification-scope clarification:** The mandated `manual` scope line uses “script” to mean an executable validator; a separate report-generation script with limited self-checks was used and is not a comprehensive validation engine.

**Important interpretation:** This is a *partial execution and context-only evidence map*, not a completed review demonstrating the absence of OED research in VES. No eligible direct VES-OED study was confirmed **among the 16 individually tracked records**. The complete observed search-hit denominator and query-level accounting were not recoverable from batched search results. This cannot be converted into a universal zero-result or saturation claim.

### Approved question and frozen scope

> How is Optimal Experimental Design (OED) applied to Vertical Electrical Sounding (VES) to optimize measurement quadripole selection, spatiotemporal monitoring, and acquisition design under physical deployment constraints?

The three frozen subtopics (and level-1 taxonomy branches) are:

1. **S1 — Measurement quadripole selection**: design/selection of VES four-electrode measurement configurations and spacings.
2. **S2 — Spatiotemporal monitoring**: design of repeated VES observations and spatial/temporal sampling.
3. **S3 — Acquisition design under physical deployment constraints**: VES design under siting, cable, access, noise, contact, instrumentation or labor limitations.

**Boundary:** Direct evidence requires a prospective or explicitly evaluated acquisition-design decision for VES/1-D electrical sounding, not mere optimization of inversion parameters, generic resistivity tomography, or heuristic site selection without a documented OED procedure. ERT-only work is adjacent context, not included direct evidence. This operational distinction follows the approved question, not a new exclusion.

**Fixed defaults:** English; journal/conference papers, preprints, reviews and technical reports; publication window **2022-01-01 through 2026-11-10**; standard profile; no max-paper cap; taxonomy `landscape`; no additional topic exclusions; no predefined method families (derive from eligible evidence); at most 2 anchors per leaf and 3 contextual references per top-level branch; conditional citation chasing (one round); `per_query_stop=20` consecutive no-yield screened results; `bounded_limits=0.10` unresolved unique studies / unique stage-1 screened studies; source diversity diagnostic, not binding. The latter limits are operational and provide **no evidentiary-quality guarantee**.

**Eligibility:** In window, English, eligible publication type, direct OED acquisition-design relevance to VES, and not covered by a declared exclusion. The evidence-sufficiency ledger uses `established_pass`/`established_fail`/`unresolved`; undecidable work stays *uncertain*, not excluded. Post-eligibility DELTA E–T–A appraisal is non-exclusionary; it cannot justify dropping a study.

### Planned sources, classes, and observed access

| Class | Source | Planned subtopics | Actual access | Observation |
|---|---|---|---|---|
| I | OpenAlex | S1, S2, S3 | Domain-targeted web search | An identifiable 2024 ERT-only record appeared, but batch attribution was not preserved. |
| P | ScienceDirect (Elsevier) | S1, S2, S3 | Domain-targeted web search | VES inversion, applications, and historical three-point sounding found; publisher article openings sometimes returned 403. |
| P | Springer Nature | S1, S2, S3 | Domain-targeted web search; HTML publisher pages opened | VES case studies and a broad resistivity-methods review examined. |
| G | USGS Publications Warehouse | S3 | Domain-targeted web search | Historical VES reports appeared; several PDF results were not further screened. No in-window direct-OED study verified. |

No source class was waived. The **standard** profile has no binding publisher-diversity gate; there are zero included studies and hence no included-study publisher-family distribution to calculate (`none included`). No source substitutions were applied. Prior state: none available in this project workspace; no queries were reused.

### Gates G0–G5

| Gate | Outcome | Evidence / limitation |
|---|---|---|
| G0 — Protocol | **PASS** | User approved S1–S3, sources, standard profile, defaults and window. |
| G1 — Retrieval | **FAIL** | Initial searches were batched without per-query hit-order or screened/unscreened accounting. One S3 query exceeded the approved distinct-query ceiling. Several USGS hits not screened. |
| G2 — Screening | **PASS on tracked subset only** | Sixteen named study records with unique IDs and one supported disposition each; untracked source hits prevent a complete-run claim. |
| G3 — Extraction | **Not applicable** | No eligible `[E]` studies positively established for DELTA/E–T–A extraction. |
| G4 — Synthesis | **Limited structural pass** | Context-only `[A]`/`[X]` taxonomy, no `[E]` citations or claims of in-window effectiveness. |
| G5 — Delivery | **FAIL for full protocol** | Required query provenance and screening accounting incomplete; status remains `PROTOCOL_PARTIAL`. |

### Unmet obligations — effort

- **Query provenance:** Q01–Q10 were sent in merged batches, preventing faithful source-returned hit-order and per-query screened/unscreened observations; they cannot be backfilled as zero-yield.
- **Approved ceiling:** S1 used 5/5 distinct queries and S2 used 5/5; S3 used **7 against its approved 6-query limit**, an unapproved operational deviation. The additional USGS lookup is disclosed rather than hidden.
- **Retrieval accounting:** Search interfaces did not provide a complete auditable hit list; duplicate counts, global unique screened denominator, and complete full-text disposition totals are **unknown**. Five USGS PDF results remained observably unscreened in a follow-up query.
- **State-timing:** Working state was reconstructed after the searches, rather than persisted at the end of every query as §3.1 requires. No historical run was falsely reused.

### Recorded limits — separate from obligations

- Keyword and domain-targeted search engines return changing, partial ranked windows; repeat executions can differ.
- ScienceDirect article open attempts encountered **403** for the Robain anchor and the Al Ain field study. Their search-extracted abstracts/sections were not treated as complete publisher full text.
- The historical Robain anchor has retraction status `unchecked` after an unsuccessful publisher page opening; absence of a retraction hit in generic search was not recorded as a clear result. The three Springer context pages were inspected for publisher retraction notices; the 2026 Singh study displays an **August 2026 correction**, not a retraction notice.
- All retrieval, eligibility and interpretation decisions were made by **one model reviewer**; no independent duplicate screening, expert assessment or factual audit took place.
- `semantic_assessment: not_run`; `structural_verification: manual`; `source_claim_check: partial` (same-model publisher HTML checking, not independent); `scientific_interpretation_check: not_independently_checked`.

### Exact executed-query provenance

Operational ceilings: S1 **5**, S2 **5**, S3 **6** distinct queries. An unapproved seventh S3 query, **Q17**, is retained in the record. For Q01–Q10, `unknown` means the combined response prevented attribution; it **does not** mean zero screened or zero returned. For later individually requested queries, shown screened counts describe visible top-level hits only; additional undisplayed source hits may exist. Search-date and route refer to actual execution. No query achieved a verified `no_yield_limit` stop; none had 20 observable consecutive screened no-yield hits. The absence of that stop says nothing about recall.

| ID | Exact search string | Subtopic | Source | Date | Route | Screened hits visible | Observable unscreened | Observed stop/limit |
|---|---|---|---|---|---|---:|---:|---|
| Q01 | `site:openalex.org/works "vertical electrical sounding" "optimal experimental design" "electrode" 2022 2026` | S1 | OpenAlex | 2026-11-10 | Web search | unknown | unknown | batch merged; query-specific counts not exposed |
| Q02 | `site:openalex.org/works "vertical electrical sounding" "time lapse" "monitoring" sampling 2022 2026` | S2 | OpenAlex | 2026-11-10 | Web search | unknown | unknown | batch merged; query-specific counts not exposed |
| Q03 | `site:openalex.org/works "vertical electrical sounding" "survey design" "electrode spacing" 2022 2026` | S3 | OpenAlex | 2026-11-10 | Web search | unknown | unknown | batch merged; query-specific counts not exposed |
| Q04 | `site:sciencedirect.com/science/article "vertical electrical sounding" "optimization" "electrode" 2023 2024 2025` | S1 | ScienceDirect | 2026-11-10 | Web search | unknown | unknown | batch merged; query-specific counts not exposed |
| Q05 | `site:link.springer.com/article "vertical electrical sounding" "array" "optimization" 2022 2023 2024 2025` | S1 | Springer Nature | 2026-11-10 | Web search | unknown | unknown | batch merged; query-specific counts not exposed |
| Q06 | `site:sciencedirect.com/science/article "vertical electrical sounding" "time-lapse" "monitoring" 2022 2025` | S2 | ScienceDirect | 2026-11-10 | Web search | unknown | unknown | batch merged; query-specific counts not exposed |
| Q07 | `site:link.springer.com/article "vertical electrical sounding" "temporal" "monitoring" "design" 2022 2025` | S2 | Springer Nature | 2026-11-10 | Web search | unknown | unknown | batch merged; query-specific counts not exposed |
| Q08 | `site:sciencedirect.com/science/article "vertical electrical sounding" "field constraints" "survey design" electrode 2022 2026` | S3 | ScienceDirect | 2026-11-10 | Web search | unknown | unknown | batch merged; query-specific counts not exposed |
| Q09 | `site:link.springer.com/article "vertical electrical sounding" "electrode spacing" "survey" 2023 2024 2025` | S3 | Springer Nature | 2026-11-10 | Web search | unknown | unknown | batch merged; query-specific counts not exposed |
| Q10 | `site:pubs.usgs.gov "vertical electrical sounding" "survey design" electrodes 2022 2025` | S3 | USGS Publications Warehouse | 2026-11-10 | Web search | unknown | unknown | batch merged; query-specific counts not exposed |
| Q11 | `site:sciencedirect.com/science/article/pii "vertical electrical sounding" "optimal design" quadripole selection 2022 2023 2024 2025` | S1 | ScienceDirect | 2026-11-10 | Web search | 1 | unknown | source-window end; complete result count not exposed |
| Q12 | `site:link.springer.com "vertical electrical sounding" "optimal electrode configuration" "sensitivity" 2022 2026` | S1 | Springer Nature | 2026-11-10 | Web search | 1 | unknown | source-window end; complete result count not exposed |
| Q13 | `site:sciencedirect.com/science/article "vertical electrical sounding" "time-lapse" "optimal" sampling frequency 2022 2025` | S2 | ScienceDirect | 2026-11-10 | Web search | 3 | unknown | source-window end; complete result count not exposed |
| Q14 | `site:link.springer.com "vertical electrical sounding" "repeated measurements" "seasonal" design 2022 2025 2026` | S2 | Springer Nature | 2026-11-10 | Web search | 3 | unknown | source-window end; complete result count not exposed |
| Q15 | `site:pubs.usgs.gov "vertical electrical sounding" "electrode" survey report 2022 2023 2024 2025 2026` | S3 | USGS Publications Warehouse | 2026-11-10 | Web search | 1 | 5 | visible returned results partly unscreened |
| Q16 | `site:sciencedirect.com/science/article "vertical electrical sounding" "accessibility" "electrode spacing" "survey" 2024 2025 2026` | S3 | ScienceDirect | 2026-11-10 | Web search | 6 | unknown | source-window end; complete result count not exposed |
| Q17 | `site:link.springer.com/article "vertical electrical sounding" "survey design" "constraints" "electrode" 2022 2026` | S3 | Springer Nature | 2026-11-10 | Web search | 1 | unknown | source-window end; complete result count not exposed |

Distinctness note: Queries Q11–Q17 use added terms such as *optimal design*, *sensitivity*, *seasonal*, *report*, *accessibility*, or *constraints* compared with the earlier same-subtopic queries; no distinct-query assumption rests on inflection or word order alone. **No subtopic achieved protocol-verified heuristic saturation**: the two-consecutive-distinct-no-yield rule cannot be established from merged source returns. The ceilings were reached/exceeded as shown, which is only an operational stop and not a demonstration of adequate search coverage.

### Calibration, citation-chase decisions, and subset screening accounting

Single-reviewer screening calibration compared an **ERT-only time-lapse record**, a **VES inversion-optimizer record**, and a **VES field-layout record**. The distinction between prospective acquisition design and post-acquisition inversion optimization was applied in the tracked sample. The sample record IDs and clauses remain in working state, not reproduced as a record-level exclusion log here.

| Subtopic | Conditional trigger | Eligible included seed | Decision |
|---|---|---:|---|
| S1 | Low included yield observed in tracked sample | 0 | Triggered without seed; backward/forward chase infeasible |
| S2 | Low included yield observed in tracked sample | 0 | Triggered without seed; backward/forward chase infeasible |
| S3 | Low included yield observed in tracked sample | 0 | Triggered without seed; backward/forward chase infeasible |

No citation-chase reference lists were executed, because the approved conditional policy requires an **included** seed for a triggered subtopic. This is an observed limit, not successful citation chasing.

**Subset-only accounting (16 individually tracked, deduplicated candidate works):** 16 unique records screened; 9 stage-1 exclusions (including historical/out-of-scope studies); 7 advanced to stage 2; 7 stage-2 exclusions on the **direct-scope** eligibility clause; 0 unresolved among this tracked subset; 0 eligible before cap; 0 selected cap exclusions; **0 included in this tracked subset**. These sample arithmetic identities reconcile (`16 = 9 + 7`, `7 = 7 + 0 + 0`, `0 = 0 + 0`). However, these are **not** totals for all search hits. Overall retrieved hits, duplicate merges, unique screened denominator, unresolved numerator and unresolved ratio are all **unknown/undefined from the available observations**; the 10% tolerance cannot be certified at the run level. Any hidden or unprocessed borderline paper may materially affect S1–S3, so **potential consequential impact is indeterminate**. Unscreened records are not excluded or treated as uncertain studies.

## 2. Taxonomy tree

**Legend:** `[E]` included evidence; `[A]` historical anchor; `[X]` adjacent contextual paper; `[G]` grey context. Only `[E]` can support claims about the publication window. **There are no `[E]` leaves in this partial run.** All no-evidence markers therefore mean *not assessed adequately under incomplete coverage*, not absence from the literature.

```text
OED for Vertical Electrical Sounding (VES)
├── S1. Measurement quadripole selection
│   ├── Rapid, reduced-spread electrical soundings (historical context)
│   │   └── Three-point Bayesian sounding [Robain 2001][A]
│   │       — not assessed (incomplete coverage)
│   └── Adjacent: electrode-array performance reviews
│       └── Array sensitivity and VES layouts [Akingboye 2025][X]
│           — not assessed (incomplete coverage)
├── S2. Spatiotemporal monitoring
│   └── Adjacent: VES repeatability and baseline surveys
│       └── Selected-site repeated measurements [Singh 2026][X]
│           — not assessed (incomplete coverage)
└── S3. Acquisition design under physical deployment constraints
    └── Adjacent: practical VES field layouts
        ├── Landslide-axis sounding stations [Christopher 2023][X]
        │   — not assessed (incomplete coverage)
        └── Array logistics and interference [Akingboye 2025][X]
            — not assessed (incomplete coverage)
```

**Synonym note:** *VES*, *1-D electrical sounding*, *electrical depth sounding* and *Schlumberger sounding* were treated as context-sensitive related terms, not automatically interchangeable evidence of a formal optimal-design method. *Quadripole* and *four-electrode array* describe the same measurement roles (two current plus two potential electrodes), without equating every ERT quadrupole with a VES acquisition plan.

**Included studies not drawn:** None; the included-study set is empty. The non-`[E]` references are historical or adjacent context; none has a DELTA E field or `[E]{sim}` annotation.

## 3. Literature review

### 3.1 Context

Vertical Electrical Sounding changes electrode separations to investigate apparent resistivity versus depth under a layered-earth interpretation. Planning a VES campaign requires decisions about the current/potential electrode arrangement and spacing sequence, site positioning, repeated observations, and what field conditions permit. The crucial distinction for this review is **prospective experiment choice versus retrospective interpretation**: a low-misfit fitted model does not imply that the measured quadripoles were chosen optimally.

The historical three-point Bayesian method reduces the number of electrical sounding spacings needed for a **two-layer** model and uses probabilistic inversion to discuss equivalent solutions [Robain, Lajarthe, and Florsch, 2001] **`[A]`**. It is a useful conceptual antecedent, **not** eligible 2022–2026 evidence and not proof of general robustness for arbitrary layered-earth models.

### 3.2 S1 — Measurement quadripole selection

#### Rapid measurement-set reduction: historical context only

The three-point method is a rare directly VES-relevant example in the observed material where **which spacings to measure** is itself a field-procedure decision [Robain, Lajarthe, and Florsch, 2001] **`[A]`**. Its underlying two-layer assumption limits transfer to multi-layer VES and cannot be replaced by a simple claim that three readings are generally sufficient.

#### Array sensitivity and layout: adjacent context only

Akingboye [2025] **`[X]`** reviews electrode arrays, sensitivity, depth of investigation, noise, array spacing, and limitations of one-dimensional sounding. Because its central synthesis is broader electrical and seismic methods, it is presented here as orientation rather than evidence of a directly tested modern VES-OED method.

**Direct in-window evidence outcome:** No verified included study in the tracked sample; identification of specific Fisher-information, Bayesian-expected-utility, or resolution-matrix optimizers *for VES acquisitions* remains unassessed because complete retrieval provenance is lacking.

### 3.3 S2 — Spatiotemporal monitoring

#### Repeat readings versus optimized monitoring

Singh [2026] **`[X]`** describes repeated readings at selected VES sites for repeatability/measurement uncertainty. The article also says seasonal fluctuations were **not** fully captured. These observations are **not** a temporal-design algorithm: repeating a measurement for quality control differs from choosing monitoring times, locations, and electrode spacings by an information criterion.

**Direct in-window evidence outcome:** No included VES-specific joint space–time optimal monitoring study was verified in the tracked sample. This is not evidence that none exists.

### 3.4 S3 — Acquisition design under physical deployment constraints

#### Field feasibility versus optimized constrained design

Christopher et al. [2023] **`[X]`** used four VES stations along a landslide axis and documents the Schlumberger array and actual electrode-spacing schedule. That shows a concrete, bounded field deployment but does not demonstrate that those stations or spacings were chosen by maximizing a predeclared information objective.

Akingboye [2025] **`[X]`** discusses the practical roles of electrode geometry, deployment conditions, noise, and access limitations in resistivity surveys. These are plausible inputs to a future constrained VES design formulation but do not by themselves certify OED implementation.

**Direct in-window evidence outcome:** The retrieved contextual descriptions identify constraints and operational practice, but no fully verified source in this tracked sample establishes a VES experiment optimized jointly over information gain and physical deployment costs.

### 3.5 Cross-cutting findings

1. **Methodological boundary:** Optimization of VES **inversion parameters** is not the same intervention as optimization of VES **measurements**. The distinction was necessary to avoid inflating the paper table with related but ineligible work.
2. **Evidence strength:** No DELTA/E–T–A appraisals can be reported without a positively established `[E]` study. Nothing supports claims that a given contemporary VES acquisition optimizer is superior.
3. **Historical lineage:** A reduced-measurement Bayesian sounding approach exists outside the publication window [Robain, Lajarthe, and Florsch, 2001] **`[A]`**; transfer to modern multi-layer/spatiotemporal VES needs direct evaluation.
4. **Contradictions/trends:** No supported comparison of in-window VES-OED studies or year-to-year trend is possible from an empty, incompletely sampled `[E]` set. Raw search hit counts cannot be interpreted as scientific prevalence.

### 3.6 Open challenges (research proposals, not measured literature findings)

A targeted, source-grounded next review pass could evaluate whether an information criterion (e.g. Fisher-information matrix conditioning or Bayesian expected information gain) can select VES spacings while penalizing cable length, electrode installation time, electrical contact resistance, low signal-to-noise ratio, access restrictions, and restrictions on site relocation. For S2, a defensible next test would compare *fixed-rate repeated surveys* with *state/uncertainty-triggered surveys*, while separating actual subsurface change from electrode/contact drift. **These are proposed test designs**, not implementations verified by the current evidence set.

### 3.7 Conclusion

The current bounded execution **cannot substantiate an evidence-based answer to how OED is currently applied directly to VES during 2022–2026**. It does substantiate a narrower methodological conclusion from the inspected materials: ordinary VES data acquisition, post-acquisition inverse modeling, and actual prospective measurement-selection OED must be screened as different activities. The historical Bayesian three-point study and clearly tagged adjacent field studies can guide a *hypothesis* for subsequent research, but none qualifies as affirmative in-window VES-OED evidence here. The required next step is to repair query-level retrieval accounting and continue the approved search under a revised, explicitly authorized budget if needed.

## 4. Next-search worklist

**Open work**
- Re-execute the batched source/subtopic cells individually to retain source-visible hit order, screened/unscreened counts and stable identifiers.
- Resolve the S3 query-ceiling deviation through an approved protocol amendment before any further search.
- Screen the visible historical USGS hits that remained unprocessed, and record their actual publication dates and disposition.

**Gaps**
- S1 acquisition-design criteria for VES quadripole spacing remain **unassessed**.
- S2 joint space/time VES sampling remains **unassessed**.
- S3 constrained VES design with quantified field logistics remains **unassessed**.

**Terms to try**
- None proposed from included papers: there are no included papers, so this section cannot invent evidence-grounded candidate terms.

**Where to look**
- Consider approval for an additional relevant scholarly-index route (Semantic Scholar) or a targeted publisher (IEEE Xplore) if the planned sources remain insufficient; neither is part of this executed run.

## 5. Paper table — eligible included papers

There are **zero included DELTA records in the tracked sample**. This table must not be padded with inversion-only or ERT-only studies. Consequently, there is no E–T–A appraisal vector for any included study, and this is **not** an exhaustive statement about the 2022–2026 field.

| ID | Title | Authors | Year | Venue | Publication type | Peer-review status | D | E | L | T | Key finding | Limitations | E–T–A appraisal | Access status | Identifier |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

## 6. BibTeX — cited anchor and adjacent works only

These sources are deliberately **not** in the included paper table. `keywords` identifies their non-evidentiary citation tier. No `[E]` source is cited.

```bibtex
@article{Robain2001,
  author  = {Robain, Henri and Lajarthe, Muriel and Florsch, Nicolas},
  title   = {A rapid electrical sounding method: The three-point method: a Bayesian approach},
  journal = {Journal of Applied Geophysics},
  year    = {2001},
  volume  = {47},
  number  = {2},
  pages   = {83--96},
  doi     = {10.1016/S0926-9851(01)00049-0},
  url     = {https://doi.org/10.1016/S0926-9851(01)00049-0},
  keywords= {anchor}
}

@article{Akingboye2025,
  author  = {Akingboye, Adedibu Sunny},
  title   = {Electrical and seismic refraction methods: Fundamental concepts, current trends, and emerging machine learning prospects},
  journal = {Discover Geoscience},
  year    = {2025},
  volume  = {3},
  pages   = {87},
  doi     = {10.1007/s44288-025-00169-8},
  url     = {https://doi.org/10.1007/s44288-025-00169-8},
  keywords= {adjacent}
}

@article{Singh2026,
  author  = {Singh, Somvir},
  title   = {Geophysical insights into aquifer characteristics of the Tanakpur area in Champawat district, Uttarakhand, India},
  journal = {Discover Geoscience},
  year    = {2026},
  volume  = {4},
  pages   = {303},
  doi     = {10.1007/s44288-026-00636-w},
  url     = {https://doi.org/10.1007/s44288-026-00636-w},
  note    = {Publisher page notes a correction published 31 August 2026},
  keywords= {adjacent}
}

@article{Christopher2023,
  author  = {Christopher, W. A. P. P. and De Silva, Nalin and Attanayake, A. M. A. N. B. and Jayasingha, Pathmakumara},
  title   = {Characterization of landslides: a vertical electrical sounding approach},
  journal = {Geoscience Letters},
  year    = {2023},
  volume  = {10},
  pages   = {18},
  doi     = {10.1186/s40562-023-00274-x},
  url     = {https://doi.org/10.1186/s40562-023-00274-x},
  keywords= {adjacent}
}
```
