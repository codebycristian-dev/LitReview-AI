# Optimal Experimental Design in Vertical Electrical Sounding (VES) — InputGatedEvidence

## 1. Protocol

**Completion status: `PROTOCOL_PARTIAL`**  
**state_valid: `true` for the recorded working subset; global retrieved-hit reconciliation: `undefined_by_environment`**  
**state:** `file` (`state.json`, working state; not part of the review deliverable)  
**structural_verification:** `machine` (limited custom mechanical checker described below)  
**source_claim_check:** `partial` — the model inspected source passages and publisher locators for E001, X002–X004, without independent replication or independent review  
**scientific_interpretation_check:** `not_independently_checked`  
**semantic_assessment:** `not_run` (optional SI-01 not used)

**Machine verification scope line:** The validator (`ves_review_mechanics`, `0.1`) checked: output-section presence, unique recorded query IDs, mandatory query-cell IDs, study disposition reconciliation on the inspected subset, inclusion/BibTeX key presence, the existence of all three E–T–A fields, completion-status/effort consistency, stable-source-identifier uniqueness and URL formatting, and scope wording presence. The model recomputed from the state source access, coverage uncertainty, query-budget deviations, taxonomy tier restrictions and literature interpretation. No check covered retrieval, screening judgment, or the factual accuracy of extracted values and claims; the model made those judgments and no independent reviewer checked them.

### Frozen, user-approved question and boundaries

> How is Optimal Experimental Design (OED) applied to Vertical Electrical Sounding (VES) to optimize measurement quadripole selection, spatiotemporal monitoring, and acquisition design under physical deployment constraints?

**S1** Measurement quadripole selection; **S2** Spatiotemporal monitoring; **S3** Acquisition design under physical deployment constraints. No additional contexts were approved. Level-2 method families are derived from the included evidence; none was specified in advance. Literature limited to English-language journal articles, conference papers, preprints, surveys/reviews and technical reports dated **1 January 2022–11 November 2026**. Eligibility requires direct application to the VES acquisition-design question; optimising *inversion parameters* after acquisition or designing ERT-only experiments does not by itself satisfy it. Uncertain eligibility is not exclusion.

**Profile:** `standard`; **taxonomy:** `landscape`; **citation chasing:** `conditional` (one round if triggered and eligible seeds exist); **publication cap:** none; **unresolved operational tolerance:** 0.10; **per_query_stop:** 20 consecutive screened results without yield; **anchors_per_leaf:** 2; **context_per_branch:** 3; **waived source classes:** none. Source diversity is a diagnostic, not a binding gate under the approved `standard` protocol. The user approved source classes I / P / G and the source-specific observability declarations at G0.

### Actual source access / observability

| Class | Approved source | Actual access | Frozen retrieval observability | Observed limitation |
|---|---|---|---|---|
| I | Crossref | Site-restricted web search; one direct metadata/API retry | `none` | Domain-restricted discovery returned no identifiable records; API requests were inaccessible; **not credited as working class-I candidate retrieval** |
| P | Springer Nature | Web discovery and directly readable publisher HTML | `none` | Returned excerpts are not the native ordered/countable complete source list |
| P | ScienceDirect | Web discovery; direct article open attempted | `none` | Direct fetch failed (HTTP 403); indexed abstracts/method excerpts were available for some records |
| G | USGS Publications, S3 only | Web discovery of dated USGS materials | `none` | Historical VES report reached; this does not certify retrieval of eligible 2022–2026 studies |

Source observability `none` does **not** authorize interpreting an unsuccessful search as zero yield, an exhausted source, or absence of eligible evidence. The web interface merged results from batched queries, so individual search-hit attribution and source order are not certifiable. URL/DOI-level manual checks are traceable separately. The sources and observability levels were not silently revised after G0.

### Executed approved-source query provenance

The **22 planned source-restricted submissions** are listed exactly below; source result order, screened/unscreened totals and stop condition are *not observable* from the approved web-search layer. The recorded queries are real submissions, not reconstructed or assumed native-database executions. Later replay may differ as indexes evolve.

| ID | Exact executed query | Subtopic | Source | Date / route | Screened | Unscreened | Stop |
|---|---|---|---|---|---|---|---|
| Q01 | site:crossref.org "vertical electrical sounding" "optimal" "electrode" 2022 2023 2024 2025 2026 | S1 | Crossref | 2026-11-11 / web search | not observable (none) | not observable (none) | not observable |
| Q02 | site:crossref.org "vertical electrical sounding" "time lapse" "monitoring" optimization 2022 2025 | S2 | Crossref | 2026-11-11 / web search | not observable (none) | not observable (none) | not observable |
| Q03 | site:crossref.org "vertical electrical sounding" "survey design" "constraints" 2022 2025 | S3 | Crossref | 2026-11-11 / web search | not observable (none) | not observable (none) | not observable |
| Q04 | site:link.springer.com/article/ "vertical electrical sounding" "optimization" electrodes | S1 | Springer Nature | 2026-11-11 / web search | not observable (none) | not observable (none) | not observable |
| Q05 | site:link.springer.com/article/ "vertical electrical sounding" "monitoring" "time" 2024 | S2 | Springer Nature | 2026-11-11 / web search | not observable (none) | not observable (none) | not observable |
| Q06 | site:link.springer.com/article/ "vertical electrical sounding" "survey" "constraints" 2023 2025 | S3 | Springer Nature | 2026-11-11 / web search | not observable (none) | not observable (none) | not observable |
| Q07 | site:sciencedirect.com/science/article/ "vertical electrical sounding" "optimized" "electrode" 2023 2024 | S1 | ScienceDirect | 2026-11-11 / web search | not observable (none) | not observable (none) | not observable |
| Q08 | site:sciencedirect.com/science/article/ "vertical electrical sounding" "temporal" "monitoring" 2024 2025 | S2 | ScienceDirect | 2026-11-11 / web search | not observable (none) | not observable (none) | not observable |
| Q09 | site:sciencedirect.com/science/article/ "vertical electrical sounding" "survey design" "field" 2022 2025 | S3 | ScienceDirect | 2026-11-11 / web search | not observable (none) | not observable (none) | not observable |
| Q10 | site:pubs.usgs.gov/ "vertical electrical sounding" "site selection" constraints 2022 2025 | S3 | USGS Publications | 2026-11-11 / web search | not observable (none) | not observable (none) | not observable |
| Q11 | site:link.springer.com/article/ "vertical electrical sounding" "Fisher information" electrodes 2024 | S1 | Springer Nature | 2026-11-11 / web search | not observable (none) | not observable (none) | not observable |
| Q12 | site:sciencedirect.com/science/article/ "vertical electrical sounding" "sensitivity" "electrode spacing" 2022 2026 | S1 | ScienceDirect | 2026-11-11 / web search | not observable (none) | not observable (none) | not observable |
| Q13 | site:link.springer.com/article/ "vertical electrical sounding" "time-lapse" "experimental design" 2023 | S2 | Springer Nature | 2026-11-11 / web search | not observable (none) | not observable (none) | not observable |
| Q14 | site:sciencedirect.com/science/article/ "vertical electrical sounding" "adaptive" "monitoring" 2025 2026 | S2 | ScienceDirect | 2026-11-11 / web search | not observable (none) | not observable (none) | not observable |
| Q15 | site:link.springer.com/article/ "vertical electrical sounding" "terrain" "electrode spacing" 2023 2026 | S3 | Springer Nature | 2026-11-11 / web search | not observable (none) | not observable (none) | not observable |
| Q16 | site:sciencedirect.com/science/article/ "vertical electrical sounding" "accessibility" "optimization" 2024 | S3 | ScienceDirect | 2026-11-11 / web search | not observable (none) | not observable (none) | not observable |
| Q17 | site:link.springer.com/article/ "Wenner" "optimal" "sounding" "2024" "2025" | S1 | Springer Nature | 2026-11-11 / web search | not observable (none) | not observable (none) | not observable |
| Q18 | site:sciencedirect.com/science/article/ "1D electrical sounding" "optimal electrode" "2023" "2026" | S1 | ScienceDirect | 2026-11-11 / web search | not observable (none) | not observable (none) | not observable |
| Q19 | site:link.springer.com/article/ "VES" "monitoring" "time-lapse" "2022" "2026" | S2 | Springer Nature | 2026-11-11 / web search | not observable (none) | not observable (none) | not observable |
| Q20 | site:sciencedirect.com/science/article/ "VES" "temporal optimization" "2022" "2026" | S2 | ScienceDirect | 2026-11-11 / web search | not observable (none) | not observable (none) | not observable |
| Q21 | site:link.springer.com/article/ "VES" "physical obstacles" "survey" "2024" "2026" | S3 | Springer Nature | 2026-11-11 / web search | not observable (none) | not observable (none) | not observable |
| Q22 | site:pubs.usgs.gov/ "sounding" "electrode" "field conditions" 2025 | S3 | USGS Publications | 2026-11-11 / web search | not observable (none) | not observable (none) | not observable |

#### Additional diagnostic searches — **unapproved protocol deviation**

The following additional discovery and identifier-location searches were actually performed and **are not concealed as approved-source queries**. D01–D10 exceed the proposed operational query plan or cannot be allocated to its approved source class, making the budget requirement incomplete. D11 is a metadata-verification search, not a planned source query. These searches do **not** repair Crossref source coverage. Query results arrived in aggregate form, so no native per-query hit counts are claimed.

| ID | Exact executed query | Subtopic | Source | Date / route | Screened | Unscreened | Stop |
|---|---|---|---|---|---|---|---|
| D01 | "vertical electrical sounding" "optimal experimental design" | S1 | cross-source diagnostic web search | 2026-11-11 / web search | not observable (none) | not observable (none) | not observable |
| D02 | "vertical electrical sounding" "survey design" "Bayesian" | S2 | cross-source diagnostic web search | 2026-11-11 / web search | not observable (none) | not observable (none) | not observable |
| D03 | "vertical electrical sounding" "array optimization" 2024 | S1 | cross-source diagnostic web search | 2026-11-11 / web search | not observable (none) | not observable (none) | not observable |
| D04 | "vertical electrical sounding" "experimental design" electrode 2022 2023 2024 2025 2026 | S1 | cross-source diagnostic web search | 2026-11-11 / web search | not observable (none) | not observable (none) | not observable |
| D05 | "vertical electrical sounding" "optimal measurement" "spacing" 2024 | S1 | cross-source diagnostic web search | 2026-11-11 / web search | not observable (none) | not observable (none) | not observable |
| D06 | "1D resistivity sounding" "optimal experimental design" 2022 2025 | S1 | cross-source diagnostic web search | 2026-11-11 / web search | not observable (none) | not observable (none) | not observable |
| D07 | "Schlumberger" "optimal experimental design" sounding 2024 | S1 | cross-source diagnostic web search | 2026-11-11 / web search | not observable (none) | not observable (none) | not observable |
| D08 | Crossref "vertical electrical sounding" optimized survey design 2024 | S3 | cross-source diagnostic web search | 2026-11-11 / web search | not observable (none) | not observable (none) | not observable |
| D09 | site:search.crossref.org "vertical electrical sounding" 2024 | S1 | cross-source diagnostic web search | 2026-11-11 / web search | not observable (none) | not observable (none) | not observable |
| D10 | site:api.crossref.org "vertical electrical sounding" electrode 2025 | S1 | cross-source diagnostic web search | 2026-11-11 / web search | not observable (none) | not observable (none) | not observable |
| D11 | Crossref works DOI 10.1007/s42452-023-05332-9 | S1 | cross-source diagnostic web search | 2026-11-11 / web search | not observable (none) | not observable (none) | not observable |

**Distinct-query ceilings approved:** S1 = 3 mandatory + 2 narrowed + 2 contingency = **7**; S2 = **7**; S3 = 4 mandatory + 2 narrowed + 2 contingency = **8**. All 10 planned source × subtopic submissions were made, plus 6 narrowed and 6 contingency submissions. All 6 approved contingency queries were used. The 10 extra discovery queries and Crossref reachability failure prevent certification that the frozen operational ceilings and source coverage were satisfied. No amended budget or substitute index source has been approved. The subtopics therefore carry **`stop_not_certifiable (unobservable)`**, *not* a claimed two-query heuristic saturation, zero-yield certification or evidence of literature exhaustiveness.

**Per-query depth:** `per_query_stop=20` was approved, but the web layer exposed neither the returned source order nor a countable screened pool. `no_yield_limit` stoppages, screened-hit and observable-unscreened-hit totals are therefore **not observable**, not zero. No limit was increased. Nothing has been inferred about unseen hits or native source-page limits.

### Citation chasing decisions

| Branch | Conditional trigger status | Evidence / outcome |
|---|---|---|
| S1 | Not triggered | One eligible direct VES acquisition-design study; no named approved family remains uncovered; no qualifying terminology fragmentation conclusively demonstrated |
| S2 | Triggered without seed | The inspected time-lapse work optimises ERT or applies conventional VES, not OED of VES; no eligible VES OED seed, so a one-round chase was not feasible |
| S3 | Triggered without seed | Inspected constrained VES deployment examples do not describe optimisation of the VES measurement design; no eligible OED-VES seed |

The triggered-without-seed outcomes are observed limitations, not completed citation-chasing exercises. No reference/citation-list chase was represented as having run.

### Observed screened-study accounting (inspected subset, not source universe)

| Accounting field | Observed or reportable value |
|---|---:|
| Source-returned hits and duplicate-hit total | `undefined_by_environment` |
| Source-side deduplicated retrieved total | `undefined_by_environment` |
| Independently identified distinct studies inspected and stage-1 screened | **9** (a *curated observable subset*, not a full search denominator) |
| Excluded at title/abstract | **5** |
| Advanced to stage-2 eligibility assessment | **4** |
| Excluded at full text | **3** (all: relevance to OED-in-VES not established; retraction exclusions: 0 observed among assessed studies) |
| Unresolved among these inspected studies | **0 observed** (not a source-wide unresolved count) |
| Eligible before cap | **1** |
| Eligible but not selected due to cap | **0** |
| Included | **1** |
| Unscreened unique source results | `undefined_by_environment` |
| Unresolved/unique-screened tolerance fraction | `undefined_by_environment` — 0.10 limit **not assessable**, no claim of compliance |

**Reconciliation for the observed study subset only:** 9 = 5 + 4; 4 = 3 + 0 unresolved + 1 eligible; 1 = 1 included + 0 unselected. These are not equations for the unobserved complete retrieval pool. Publisher families among included studies: **Springer Nature: 1**; diversity below the five-study diagnostic threshold.

**Unresolved record disclosure:** No unresolved eligibility case was identified within the selected inspected subset; that is not proof that no such cases exist in unobservable results. The 10% `bounded_limits` fraction is `undefined_by_environment` and therefore **not assessed**, not passed. No source-wide denominator or unseen-record dispositions have been invented. Potential consequence: unobserved OED-in-VES works could change each branch and principal conclusion, especially S2/S3.

### Gates and completion

| Gate | Recorded result |
|---|---|
| G0 — Protocol | **PASS**: explicit approval obtained, approved fields fixed |
| G1 — Retrieval | **FAIL**: Crossref class-I discovery inaccessible; no approved source substitute; unapproved diagnostic query overrun; per-query source pools unobservable |
| G2 — Screening | **PASS (inspected subset)**; aggregate count base `undefined_by_environment`, with bounded disclosure |
| G3 — Extraction | **PASS** for E001: one complete DELTA record and E–T–A vector |
| G4 — Synthesis | **PASS (structural)**: tier mapping and qualified claims use inspected records, no independent scientific certification |
| G5 — Delivery | **PASS for delivery of a correctly labeled partial report**, not completion of G1 |

**Unmet obligations (effort):**

- `[effort]` Class-I Crossref source discovery was not successfully reached for candidate retrieval, despite a bounded alternate-route attempt; no user-approved substitute exists, so S1–S3 class-I cells remain incomplete.
- `[effort]` Additional diagnostic searches D01–D10 exceeded or bypassed approved distinct-query/source ceilings without a §4.5 amendment. A fresh approved protocol or explicit amendment is required before claiming fully met execution.

**Unmet obligations (bounded):**

- `[bounded]` All approved sources are declared `none` observability; source-returned order and hit counters are unavailable. Retrieved-hit reconciliation and the bounded-limits denominator are `undefined_by_environment`.
- `[bounded]` Subtopic saturation is not certifiable from grouped search summaries after use of narrowed and contingency allocations; stop reason `stop_not_certifiable (unobservable)`.

**Recorded limits (do not alter status):** single-model screening, incomplete Elsevier publisher text, limited 2026 coverage as of search date, lack of independent factual/interpretive audit, and selective in-browser source visibility. Full text was directly readable for E001 and the context-only Springer studies; Elsevier was treated as accessible indexed abstract/method excerpts only. An in-scope design method may be missed or misclassified. No study was excluded for its methodological appraisal, citation count or prestige. **Neither `PROTOCOL_PARTIAL` nor source-level `none` supports a claim that the literature contains no OED-in-VES research.**

## 2. Taxonomy tree

The level-1 nodes reproduce the three approved subtopics in order. Category names below reflect methods identified in the inspected evidence and adjacent records, not an a priori family list.

```text
OED applied to VES acquisition design
├── Measurement quadripole selection
│   └── Forward-model-based electrode-spacing choice
│       └── Asymptotic two-layer Wenner spacing rule [Eluwole 2023][E]{sim+field}
├── Spatiotemporal monitoring
│   └── Adjacent: ERT time-lapse with conventional VES context — not assessed (incomplete coverage)
│       └── Two-season time-lapse ERT and VES lithology [Eze 2026][X] — not assessed (incomplete coverage)
└── Acquisition design under physical deployment constraints
    └── Adjacent: access-driven, non-OED VES station placement — not assessed (incomplete coverage)
        ├── Magnetic-guided, accessible VES traverses [Adebisi 2026][X] — not assessed (incomplete coverage)
        └── Grid-centred VES shifted for terrain access [Husain 2026][X] — not assessed (incomplete coverage)
```

**Synonym normalization:** "VES" = "vertical electrical sounding" = "1-D resistivity sounding" only where a paper explicitly describes the 1-D electrode-spacing experiment; Wenner spacing optimization is not equated with quadripole ranking by Fisher information, and ERT is not equated with VES. **Included papers not drawn:** none. `[E]` supports in-window synthesis; `[X]` is explicitly adjacent, full-text-inspected and *not* evidence of OED performance in VES. S2/S3 markers reflect incomplete index coverage and unobservable search adequacy, not demonstrated absence. The `[X]` records were included as context from inspected full-text studies excluded for failing the direct OED-in-VES relevance clause.

## 3. Literature review

### Context

OED concerns choosing observations **before or during acquisition** to improve an experiment with respect to an objective such as sensitivity, uncertainty, resolution or a physical cost. VES typically uses four electrodes, changing their separations to obtain a depth-sounding response. Optimising a resistivity inversion algorithm **after data collection** is a different problem from choosing informative VES measurements. The present bounded review found one direct 2022–2026 VES *acquisition-spacing* optimization study but did not establish from that study a formal Fisher-information, Bayesian expected-information-gain, D-optimal or adaptive OED framework. This is a **classification of inspected evidence only** [Eluwole, 2023].

### 3.1 Measurement quadripole selection

#### Forward-model-based electrode-spacing choice

Eluwole et al. (2023) modelled a two-layer Wenner VES system to derive electrode spacings targeted to shallow soil resistivity. Their method varies layer resistivities, upper-layer thicknesses and electrode spacing under Hummel image theory; uses curve asymptotes and sensitivity maps to locate informative ranges; and derives regression-based selection charts. Twenty-five Wenner VES measurement points on a 6 m × 6 m grid provided a field comparison. For the reported 5–100 cm target thickness range, upper-layer measurement spacing below roughly half the thickness reduced lower-layer interference; to recover lower-layer resistivity the authors propose spacing of approximately six times upper-layer thickness for resistive cover, or twelve times for conductive cover. They report a strong spacing–thickness relationship (R = 0.99) [Eluwole, 2023, Abstract; §§3,6–8].

This is a **reproducible physics-guided acquisition-design rule in its stated two-layer setting**; it is **not** evidence that a complete set of candidate quadripoles was ranked by Fisher information, posterior uncertainty or model-resolution optimality. It optimizes the **spacing of a fixed Wenner four-electrode arrangement** rather than all possible (A,B,M,N) combinations. Transferring its spacing ratios to deeper VES surveys, arbitrary multilayer models, Schlumberger geometries or noisy field conditions would be a *new hypothesis*, not a finding of the study [Eluwole, 2023].

**Appraisal synthesis:** E = Limited (simulation and a small field grid, but no broad independent validation); T = Adequate (equations and procedures available, not a verified reusable code release); A = Limited (regression/spacing rules reported but limited uncertainty and out-of-setting comparison). These judgments are descriptive, non-exclusionary and not an instrument of formal risk-of-bias assessment.

### 3.2 Spatiotemporal monitoring

#### Adjacent: time-lapse ERT with conventional VES context

The retrieved full-text case described by Eze et al. (2026) acquired repeated ERT data across seasons to assess changes in moisture and contamination; VES observations helped interpret underlying lithology. The time-lapse acquisition/monitoring method is **ERT**, not OED of VES quadripoles, locations or measurement times. The article therefore remains `[X]`, not an included VES-OED experiment [Eze, 2026, §2]. No included study in the inspected subset tests adaptive VES selection using posterior updates or flow-model-driven monitoring schedules. Because G1 coverage is incomplete, the appropriate assessment is **unassessed within this search**, not absent from published research.

### 3.3 Acquisition design under physical deployment constraints

#### Adjacent: access-driven, non-OED VES station placement

Adebisi et al. (2026) orient VES traverses to intersect magnetic evidence of structures and mention accessibility and cultural interference when choosing practical electrode spreads. Husain et al. (2026) report initial grid-centred VES site planning followed by local shifts to achieve straight accessible spreads, while the paper's formal prioritisation concerns recharge/storage sites *after* VES data collection. These are grounded examples of real deployment constraints but neither reports a stated objective for **optimizing the VES measurement set** under those constraints. Both are therefore `[X]` adjacent rather than `[E]` OED-in-VES evidence [Adebisi, 2026; Husain, 2026].

A future *proposal*, not an established result of these studies, would optimize candidate VES electrode spreads or station positions subject to cable-length, accessible-ground, cultural-noise and electrode-contact constraints, with an explicit information objective and withheld validation data. That formulation remains unverified in the present evidence map.

### Cross-cutting findings

The strongest direct, accessible study optimizes the **spacing** of a 1-D Wenner VES array with a deterministic physics-guided rule, rather than comparing all quadripoles under an information criterion [Eluwole, 2023]. Field constraints and spatial/temporal observation strategies appear in related VES/ERT casework, but these cannot be silently promoted to demonstrations of OED for VES [Eze, 2026; Adebisi, 2026; Husain, 2026 — adjacent context only]. The observed distribution of one included study cannot establish the historical evolution or frequency of OED methods in the field.

### Open challenges

1. Test whether Fisher/D-optimal, Bayesian information or posterior-resolution criteria actually improve VES 1-D inversion outcomes compared with a fixed geometric spacing schedule; this is a research question, not a conclusion of the sources.
2. Compare fixed-geometry spacing design with selection among permitted four-electrode configurations, distinguishing VES assumptions from 2-D/3-D ERT.
3. Evaluate whether time-updated measurements can improve VES monitoring with temporal drift, electrode repositioning and conductivity changes, using independent validation.
4. Optimize spatial station placement and quadripole sequence under explicit accessibility, conductor length, contact resistance, safety and time restrictions.
5. Repeat retrieval through an accessible scholarly index and source-native result exports, with a newly approved query budget, to obtain auditable screening-depth and unresolved-eligibility fractions.

### Conclusion

**Inspected in-window evidence supports a narrow claim:** deterministic, forward-model-guided electrode spacing selection has been demonstrated for two-layer Wenner VES in near-surface measurements [Eluwole, 2023]. The inspected monitoring and deployment papers do not demonstrate formal OED of VES acquisition; their results remain context-only. The larger literature question is **not settled** because Crossref index discovery, source-hit observability and the approved operational query constraints were not fully satisfied. Status therefore remains `PROTOCOL_PARTIAL`, not `PROTOCOL_MET` or `PROTOCOL_MET_BOUNDED`.

## 4. Next-search worklist

**Open work**
- Obtain an approved, working class-I scholarly search route for all three subtopics, with source-native export when possible.

**Gaps**
- S2 remains not assessed for direct adaptive spatiotemporal OED of VES.
- S3 remains not assessed for information-objective VES planning under deployment constraints.

**Terms to try** (seen in E001 title, text or extraction)
- "asymptotic resistivity"; "layer sensitivity"; "upper layer thickness"; "electrode spacing".

**Where to look**
- Revisit *SN Applied Sciences* / *Discover Applied Sciences* for forward-model electrode-spacing design studies, with an amended protocol.

Every item above is a proposed follow-up and requires protocol approval when it changes sources, limits or scope.

## 5. Paper table (DELTA and E–T–A)

| ID | Title | Authors | Year | Venue | Publication type | Peer-review status | D | E | L | T | A: reported key finding | Limitations | E–T–A descriptive appraisal | Access | Identifier |
|---|---|---|---:|---|---|---|---|---|---|---|---|---|---|---|---|
| E001 | A Wenner array routine for optimum electrode spacing selection for resistivity measurements over thin subsurface media | A. B. Eluwole; M. O. Olorunfemi; L. S. Adebiyi; T. E. Olasupo; N. B. Salawu | 2023 | *SN Applied Sciences* 5:112 | Journal research article | Peer-reviewed journal article | Agrogeophysical shallow (5–100 cm) two-layer Wenner VES | Simulation + field (25 points) | S1: spacing of Wenner VES quadripole for target layer | Hummel image-theory forward modelling; asymptotic breakpoints; sensitivity charts and regression | In the investigated settings, upper layer: a ≲ 0.5h; lower layer: a ≳ 6h (resistive overburden) / ≈ 12h (conductive overburden); R=0.99 trend | Two-layer setting, limited soil thickness/contrasts, no formal information-optimal objective, field comparison not external proof; data on request | **E Limited:** synthetic + 25 field points but limited external validation (§§3,6). **T Adequate:** equations and selection charts explicit (§§2–3,7). **A Limited:** reported regressions/ratios without full sensitivity to noise/generalisation (§§7–8). | `FULL_TEXT` | [10.1007/s42452-023-05332-9](https://doi.org/10.1007/s42452-023-05332-9) |

No excluded, uncertain or cap-not-selected study is added to the evidence table; context-only `[X]` records are cited only in the taxonomy/narrative and BibTeX. Appraisal did not determine eligibility.

## 6. BibTeX

```bibtex
@article{Eluwole2023Wenner,
  author    = {Eluwole, Akinola Bolaji and Olorunfemi, Martins Olusola and Adebiyi, Leke Sunday and Olasupo, Temitope Emmanuel and Salawu, Naheem Banji},
  title     = {A Wenner array routine for optimum electrode spacing selection for resistivity measurements over thin subsurface media},
  journal   = {SN Applied Sciences},
  year      = {2023},
  volume    = {5},
  pages     = {112},
  doi       = {10.1007/s42452-023-05332-9},
  url       = {https://link.springer.com/article/10.1007/s42452-023-05332-9},
  keywords  = {evidence}
}

@article{Eze2026TimeLapseERT,
  author    = {Eze, Stanley Uchechukwu and Chinemelu, Ekeoma S. and Alao, Joseph Omeiza and others},
  title     = {Application of time-lapse ERT to assess heterogeneity in soil moisture dynamics and contaminant plume and associated geotechnical and environmental risks},
  journal   = {Discover Geoscience},
  year      = {2026},
  volume    = {4},
  pages     = {17},
  doi       = {10.1007/s44288-026-00393-w},
  url       = {https://link.springer.com/article/10.1007/s44288-026-00393-w},
  keywords  = {adjacent}
}

@article{Adebisi2026MagneticVES,
  author    = {Adebisi, Warith Adewale and Afolabi, Fatai and Babalola, Khadijat Kuburat},
  title     = {Integrated magnetic and electrical sounding investigation of groundwater potential zones in Federal University of Health Sciences, Ila-Orangun permanent site},
  journal   = {Discover Geoscience},
  year      = {2026},
  volume    = {4},
  pages     = {18},
  doi       = {10.1007/s44288-026-00390-z},
  url       = {https://link.springer.com/article/10.1007/s44288-026-00390-z},
  keywords  = {adjacent}
}

@article{Husain2026GISVES,
  author    = {Husain, Mohd. Suhail and Ghodake, Navnath and Warsi, Taufique and Biswas, George},
  title     = {Integrated GIS, VES, and Dar-Zarrouk analysis for delineating groundwater recharge and storage priority zones in Telangana, India},
  journal   = {Water Science},
  year      = {2026},
  volume    = {40},
  pages     = {79},
  doi       = {10.1007/s44533-026-00074-0},
  url       = {https://link.springer.com/article/10.1007/s44533-026-00074-0},
  keywords  = {adjacent}
}
```
