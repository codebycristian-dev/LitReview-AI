# InputGatedEvidence — OED in Electrical Capacitance Tomography (ECT)

## 1. Protocol

**Research question.** How is Optimal Experimental Design (OED) formulated, implemented, and evaluated in Electrical Capacitance Tomography (ECT)?

**Execution date and cutoff:** 11 November 2026 (America/Bogota). **Skill:** LitReviewE v1.12.23. **Profile:** `standard`. **State:** `file`. **Completion:** `PROTOCOL_PARTIAL`. **Verification:** `machine` (local structural/accounting checks only). **State validity:** `true` for the 16 individually screened records; the wider retrieval pool is unobservable.

**Verification scope:** The validator (`ECT-OED local checks`, version `1.0`) checked: number/identity and per-subtopic budgets of the 21 executed query records; included/advanced/excluded disposition equations for the 16 explicitly tracked candidates; DOI uniqueness; presence of four DELTA and E–T–A records; required document sections and BibTeX/citation keys. The model recomputed from the state the source-coverage caveats, gate statuses, tier constraints and scientific interpretation items not covered by the validator. **No check certified database retrieval, screening judgments, bibliographic truth, or factual accuracy; no independent scientific reviewer checked this report.**

- `structural_verification`: `machine` — only the specific checks listed above.
- `source_claim_check`: `partial` — model reread primary/secondary source excerpts and accessible sections for P01–P04; no independent recheck. Checked locators include Rasel §§2,6–7,10; Qin IEEE abstract; Lu PMC indexed §§2–4 and Tables 1–10; Gong PubMed abstract.
- `scientific_interpretation_check`: `not_independently_checked`.
- `semantic_assessment`: `not_run` (optional SI-01 integration unavailable/not used).
- `state`: `file`; no prior persisted state was available for reuse; this run begins with an empty project state.

### Frozen Phase 0 scope and eligibility

- **S1 — Formulation:** mathematical statements, objective functions, information criteria, and constraints for OED in ECT.
- **S2 — Implementation:** optimization procedures, measurement configurations, computational methods, and experimental implementations.
- **S3 — Evaluation:** evaluation metrics, baselines, simulations, experimental validation, and limitations.
- Method families: **not pre-approved**; taxonomic method categories derived from eligible retrieved evidence only. No extra contexts or subtopic×context cells.
- English-language works from **2022 to 11 November 2026**; journal articles, conference papers, preprints, reviews and technical reports; direct relevance to acquisition or experimental-configuration choice in ECT/ECVT, not merely optimization of an inverse reconstruction algorithm. No other exclusions.
- Evidence-sufficiency: inclusion only if all eligibility clauses positively established from accessed material; retraction handled separately. Uncertain records would stay uncertain, never excluded for lack of text. Appraisal is subsequent and non-exclusionary. A `FULL_TEXT` label denotes that substantive methods/results passages were inspected; for P03 indexed full-text excerpts were available while direct publisher full HTML was rate-limited, so complete article inspection is not claimed.
- `taxonomy_mode=landscape`; `per_query_stop=20` consecutive *observable* no-yield screened hits (operational depth limit, not absence/completeness evidence); `max_papers` unset; `anchors_per_leaf=2`; `context_per_branch=3` (no anchors or adjacent citations were admitted to the final tree); no section-length cap.
- `bounded_limits.max_fraction=0.10`: operational unresolved-eligibility tolerance, **not scientific reliability**. Denominator/fraction `undefined_by_environment` here; compliance **not assessed** (see accounting).
- Class-G sources **waived explicitly in approved Phase 0**. Source diversity is a diagnostic rather than a binding gate under this standard profile.
- No citation influence rankings were attempted; no citation-count source was approved for influence claims.

### Sources, connectivity, and observability

| Class | Approved source | Executed route | Declared observability | Outcome/constraint |
|---|---|---|---|---|
| I | OpenAlex | Source-domain-constrained web search; filtered API unavailable | `none` | Some title pages can be surfaced (e.g. Wu 2026), but S1 and S2 source-returned candidate coverage is **not verifiable**; result layer intermixes off-domain records |
| P | IEEE Xplore | Source-domain-constrained web search | `none` | Conference metadata and abstract indexed; direct publisher access challenged/blocked |
| P | MDPI | Source-domain-constrained web search and publisher HTML for found records | `none` | Review and 2022 articles accessible; 2026 Sensors article direct publisher returned 429, indexed PMC methods/results exposed |
| G | Regional, thesis, grey | **Approved waiver** | n/a | Not searched |

All three planned sources were submitted to searches for every subtopic in an *index-first query sequence*. A submitted, domain-restricted OpenAlex query **is not evidence of an OpenAlex-returned result** when the general search layer also returns unrelated domains. Therefore G1 is incomplete, not zero-yield. Every `none` declaration derives from the approved Phase 0 source connectivity assessment; it does not authorize inventing result counts or absence-of-evidence claims.

**Publisher-family diagnostic:** MDPI **2** included (P01, P03); IEEE **1** (P02); AIP **1** (P04). Only four studies were included, so the ≥5-study diversity diagnostic is not activated; no binding diversity gate applies.

### Query budgets and stopping

Budget per subtopic: **7 distinct queries** = **3 mandatory source queries + 2 narrowed + 2 contingency**; no context cells. Executed: S1 7, S2 7, S3 7; contingency consumption: S1 2, S2 2, S3 2. Required source-domain query submissions were made for each subtopic. Distinctness is by differing substantive sensing/design terms, not word order. Every subtopic is tagged **`stop_not_certifiable (unobservable)`** after its two narrowed and two contingency attempts: individual query yield cannot be attributed reliably to the aggregated tool output. Neither heuristic saturation nor search adequacy was established. No third contingency or limit expansion was attempted.

`per_query_stop=20`; **0 observed `no_yield_limit` stops** (the stop counter itself was unobservable); exact screened and source-visible unscreened hit totals are **not observable** for all three sources. The absence of an exposed extra page is not a claim that no extra hits exist. No threshold extension was approved. Search reruns may return different records.

**Actual submitted distinct queries** (all dated 2026-11-11; routes and strings are from the executed web-search calls, not reconstructed hypothetical queries):

| Query ID | Exact executed query string | Subtopic | Planned source | Date | Actual route | Screened hits | Observable unscreened hits | Query stop reason |
|---|---|---|---|---|---|---|---|---|
| Q01 | electrical capacitance tomography optimal experimental design 2022 2026 | S1 | OpenAlex | 2026-11-11 | web search (fast; domain=openalex.org) | not observable (declared none) | not observable (declared none) | not observable |
| Q02 | electrical capacitance tomography optimal experimental design sensor optimization 2023 2024 2025 | S1 | IEEE Xplore | 2026-11-11 | web search (fast; domain=ieeexplore.ieee.org) | not observable (declared none) | not observable (declared none) | not observable |
| Q03 | electrical capacitance tomography experimental design formulation objective function sensitivity optimization 2022 2026 | S1 | MDPI | 2026-11-11 | web search (fast; domain=mdpi.com) | not observable (declared none) | not observable (declared none) | not observable |
| Q04 | electrical capacitance tomography measurement configuration electrode excitation optimization 2022 2026 | S2 | OpenAlex | 2026-11-11 | web search (fast; domain=openalex.org) | not observable (declared none) | not observable (declared none) | not observable |
| Q05 | ECT capacitance tomography measurement selection electrode arrangement optimization 2023 2025 | S2 | IEEE Xplore | 2026-11-11 | web search (fast; domain=ieeexplore.ieee.org) | not observable (declared none) | not observable (declared none) | not observable |
| Q06 | electrical capacitance tomography optimized sensing strategy electrode design measurement 2022 2026 | S2 | MDPI | 2026-11-11 | web search (fast; domain=mdpi.com) | not observable (declared none) | not observable (declared none) | not observable |
| Q07 | electrical capacitance tomography evaluation optimized experimental design imaging reconstruction 2022 2026 | S3 | OpenAlex | 2026-11-11 | web search (fast; domain=openalex.org) | not observable (declared none) | not observable (declared none) | not observable |
| Q08 | electrical capacitance tomography optimal sensor configuration experimental validation metrics 2022 2026 | S3 | IEEE Xplore | 2026-11-11 | web search (fast; domain=ieeexplore.ieee.org) | not observable (declared none) | not observable (declared none) | not observable |
| Q09 | electrical capacitance tomography electrode optimization evaluation sensitivity error 2022 2026 | S3 | MDPI | 2026-11-11 | web search (fast; domain=mdpi.com) | not observable (declared none) | not observable (declared none) | not observable |
| Q10 | site:ieeexplore.ieee.org/document/ "electrical capacitance tomography" "optimal" "sensitivity" 2024 2025 | S1 | IEEE Xplore | 2026-11-11 | web search (slow; site query) | not observable (declared none) | not observable (declared none) | not observable |
| Q11 | site:mdpi.com "electrical capacitance tomography" "electrode" "optimization" 2023 2024 2025 | S3 | MDPI | 2026-11-11 | web search (slow; site query) | not observable (declared none) | not observable (declared none) | not observable |
| Q12 | site:openalex.org "electrical capacitance tomography" "electrode" "optimization" 2024 2025 | S1 | OpenAlex | 2026-11-11 | web search (slow; site query) | not observable (declared none) | not observable (declared none) | not observable |
| Q13 | site:ieeexplore.ieee.org/document "electrical capacitance tomography" "measurement" "strategy" 2025 2026 | S2 | IEEE Xplore | 2026-11-11 | web search (slow; site query) | not observable (declared none) | not observable (declared none) | not observable |
| Q14 | site:mdpi.com "electrical capacitance tomography" "sensing strategy" "optimization" 2022 2026 | S2 | MDPI | 2026-11-11 | web search (slow; site query) | not observable (declared none) | not observable (declared none) | not observable |
| Q15 | site:openalex.org "electrical capacitance tomography" "measurement configuration" "adaptive" 2022 2026 | S2 | OpenAlex | 2026-11-11 | web search (slow; site query) | not observable (declared none) | not observable (declared none) | not observable |
| Q16 | site:mdpi.com/ "electrical capacitance tomography" electrode array geometry optimized comparative evaluation 2024 2025 2026 | S3 | MDPI | 2026-11-11 | web search (fast; site query) | not observable (declared none) | not observable (declared none) | not observable |
| Q17 | site:ieeexplore.ieee.org/document/ "electrical capacitance tomography" adaptive electrode excitation design reconstruction 2024 2025 | S2 | IEEE Xplore | 2026-11-11 | web search (fast; site query) | not observable (declared none) | not observable (declared none) | not observable |
| Q18 | site:openalex.org/ "electrical capacitance tomography" "optimal" "sensor" 2023 2024 2025 2026 | S1 | OpenAlex | 2026-11-11 | web search (fast; site query) | not observable (declared none) | not observable (declared none) | not observable |
| Q19 | site:mdpi.com "electrical capacitance tomography" "mutual capacitance" "measurement" "strategy" 2024 2025 | S1 | MDPI | 2026-11-11 | web search (fast; site query) | not observable (declared none) | not observable (declared none) | not observable |
| Q20 | site:ieeexplore.ieee.org/document/ "electrical capacitance tomography" "sensor design" "experiment" 2024 2025 | S3 | IEEE Xplore | 2026-11-11 | web search (fast; site query) | not observable (declared none) | not observable (declared none) | not observable |
| Q21 | site:openalex.org/ "electrical capacitance tomography" "accuracy" "optimization" "electrode" 2024 2025 2026 | S3 | OpenAlex | 2026-11-11 | web search (fast; site query) | not observable (declared none) | not observable (declared none) | not observable |

### Screening and uncertainty accounting

| Quantity | Observed value / status |
|---|---|
| Source-returned search hits; duplicates merged; total unique returned pool | `undefined_by_environment` / not observable; grouped web results are not a countable returned list |
| Identifiable *candidate studies* that were individually screened (partial observed set only) | **16** |
| Title-and-abstract stage 1 exclusions (explicitly inspected subset) | **9** |
| Advanced to stage 2 | **7** |
| Stage 2 exclusions | **3**, each failed `directly_addresses_OED_acquisition_design` (pulse-modality feasibility without OED selection; geometric measurement compensation without configuration selection; Jacobian acceleration for the inverse problem) |
| Stage 2 unresolved | **0 among the 7 assessed**, not a census of unobserved retrieved hits |
| Eligible before cap / capped-not-selected / included | **4 / 0 / 4** |
| Unscreened unique studies in the complete search pool | `not observable` |
| Approved 10% unresolved fraction: numerator / denominator / ratio | **`undefined_by_environment`** for the source-returned pool; **not assessed**, not called within threshold |

The **local, explicitly tracked** candidate equations are 16 = 9 stage-1 exclusions + 7 advanced and 7 = 3 stage-2 exclusions + 0 unresolved + 4 eligible; 4 eligible = 4 included + 0 capped-not-selected. These **do not reconcile the unobservable source-returned pool** and must not be presented as comprehensive retrieved-hit counts. Deduplicated tracked studies use DOI when available; duplicate hits across opaque query batches cannot be counted.

A calibration pass considered clearly unrelated EIT studies, ECT reconstruction-only studies, ECT sensor-design abstracts, and borderline pulse-measurement work before final candidate screening. This was one model reviewer (no independent duplicate screening or agreement statistic). Stage 2 access attempts were made for borderline records; evidence insufficiency is not an exclusion clause.

### Conditional one-round citation chasing

Trigger evaluation was performed after keyword screening. **S1, S2 and S3: triggered** by observable terminology fragmentation among the screened in-scope works (examples: `cross-plane acquisitions` versus `synthetic electrodes` in S1; `LCSS` versus `ER-ECT` in S2; `capacitance resolution` versus `correlation coefficient` in S3). Low-yield trigger was false for all three: at least one in-scope study was observed in each; method-family-gap trigger inapplicable because none were approved; historical-lineage trigger false because Phase 0 did not require lineage. The same four eligible seeds occurred across the three subtopics; the following is **one shared backward/forward chase round, not three successive hops**.

| Seed and affected subtopics | Backward attempt | Forward attempt | Outcome |
|---|---|---|---|
| P01 Rasel 2022 (S1–S3) | MDPI §§6–7 reference list inspected; named cross-plane/adaptive works cited there date to pre-2022 | Indexed citing-title lookup attempted; complete citing list not available | Backward inspected; forward list bounded inaccessible |
| P02 Qin 2025 (S1–S3) | IEEE references blocked; alternative indexed institutional record checked | Indexed DOI/title check; no countable citing list | Both directions bounded inaccessible |
| P03 Lu 2026 (S1–S3) | PMC-indexed full-text excerpts plus PubMed references inspected; complete ordered references unavailable | Indexed title lookup; citing list unavailable | Backward partial, forward bounded inaccessible |
| P04 Gong 2026 (S1–S3) | PubMed abstract, publisher and alternative indexed lookup | Indexed title lookup; citing list unavailable | Both directions bounded inaccessible |

No new in-window eligible paper was **confirmed from these inspected chase routes**; this is **not** a claim of zero candidates in inaccessible reference lists. A pre-2022 work can inform lineage but was not used as `[E]`. Required inaccessible chase lists remain disclosed bounded items, not successful zero-yield searches.

### Gate and completion assessment

| Gate | Outcome | Grounded basis |
|---|---|---|
| G0 Protocol | **PASS** | Explicit user approval, including class-G waiver and `none` observability levels |
| G1 Retrieval | **FAIL** | OpenAlex S1/S2 source-returned candidate coverage not demonstrable in mixed-domain results. Accessible required chase routes attempted, inaccessible portions bounded |
| G2 Screening | **PASS on 16 observed candidates** | Unique tracked dispositions and named exclusion clauses reconcile; full retrieval-pool denominator undefined-by-environment disclosed |
| G3 Extraction | **PASS within accessible evidence** | Four included studies have DELTA, access status, E–T–A judgments and locators |
| G4 Synthesis | **PASS within evidence constraints** | Tree uses included evidence only; limited-access claims qualified; no independent fact check |
| G5 Delivery | **PASS for a partial-labelled review** | Required sections, state-based provenance and bibliography provided; G1 prohibits met status |

**Unmet obligations (type and consequence):**

1. **[Effort]** OpenAlex class-I source-returned coverage for S1 and S2 cannot be demonstrated through the approved `none`-observable, domain-restricted search proxy. G1 fails; a direct countable index route or approved substitute/amendment would be required for a met label.
2. **[Bounded]** All three declared-`none` source layers hide per-query returned order/counters, source-side hit totals, and full-pool unique denominator; `bounded_limits` ratio `undefined_by_environment` is **not** evidence of 10% compliance.
3. **[Bounded]** S1/S2/S3 used the approved 7-query ceiling and stopped `stop_not_certifiable (unobservable)` without a certifiable yield/saturation indicator; no claim of sufficient search coverage.
4. **[Bounded]** Part of the one-round backward/forward citation-chasing material could not be obtained after the permitted alternative indexed route; inaccessible seed lists are not treated as screened.
5. **[Bounded]** P02 IEEE paper has an unresolved retraction-status check: indexed record and identifier inspected, publisher metadata/retraction route inaccessible. Status `unchecked`, not `clear`; not presumed retracted.

**Recorded limits (do not independently change status):** Single-reviewer screening, partial source text for P02/P04, intermittent publisher access for P03, 2026 partial-year coverage, non-exhaustive bounded search and no independent source-claim/scientific interpretation verification. The explicit set of 16 individually screened items is an **observed subset**, not the total number retrieved. The zero unresolved *among that set* cannot certify the operational 10% limit for the unobservable source pool.

## 2. Taxonomy tree

Categories below are **derived from the four included works**, not imposed method families. A review/survey whose E field is `Not applicable` is cited in prose/table but **not** drawn as an evidence leaf; no unobserved technique is represented as a proven gap.

```text
OED in ECT: formulation, implementation, and evaluation
├── S1 — Formulation
│   ├── Measurement information and conditioning
│   │   └── Electrode subdivision and increased sensing constraints [Lu 2026][E]{sim+testbed}
│   └── Practical performance-constrained configurations
│       ├── Sparse-measurement count versus usable imaging [Qin 2025][E]{sim+testbed}
│       └── Rotation angle and equivalent sensor mode [Gong 2026][E]{testbed}
├── S2 — Implementation
│   ├── Electronically reconfigurable acquisition
│   │   ├── Long-distance combined-electrode sparse sensing [Qin 2025][E]{sim+testbed}
│   │   └── Electronically rotated subdivided electrodes [Lu 2026][E]{sim+testbed}
│   └── Mechanically reconfigurable acquisition
│       └── Motor-driven two-electrode rotation [Gong 2026][E]{testbed}
└── S3 — Evaluation
    ├── Measurement efficiency and sensing hardware
    │   ├── Measurement-count and dynamic-change reduction [Qin 2025][E]{sim+testbed}
    │   └── Capacitance resolution and rotational modes [Gong 2026][E]{testbed}
    └── Reconstructed-image utility
        └── Phantom image error, CC and SSIM [Lu 2026][E]{sim+testbed}
```

**Synonym normalization:** `electronic rotation`, `electrode subdivision` and `combined excitation` are specific forms of reconfigurable sensing, not interchangeable algorithms; `ECVT` is the 3D/volumetric capacitance-tomography extension of ECT. `CC` means image correlation coefficient, `RE` relative reconstruction error and `SSIM` structural similarity index. **Included not drawn — E = Not applicable:** [Rasel 2022][E], a review (no new primary validation design). **Not drawn — E not reported/not accessed:** none.

## 3. Literature review

### 3.1. Context

ECT infers a spatial permittivity field from measurements of electrode-pair capacitance. In a linearized model, a measured capacitance vector is related to image pixels/voxels through a sensitivity operator, `c = S g`; for `n` electrodes a conventional complete independent-pair set contains `n(n−1)/2` measurements. These physical limits matter because fewer independent measurements than unknown image parameters, correlated sensor responses, and low-SNR long-distance electrode pairs make reconstruction difficult [Rasel, 2022].

**Interpretation boundary.** Here *acquisition-oriented OED* means choosing or varying electrode sets, excitation/grouping patterns or measurement configurations against an explicitly reported sensing/reconstruction trade-off. **No included primary study was verified to implement a formal Fisher-information, Bayesian expected-information-gain, D-/A-optimal or posterior-variance criterion.** This statement concerns **only the four included studies in a partial search**, not the existence or nonexistence of such techniques in ECT generally. Optimization of a fixed-data inverse solver is **not** treated as OED.

### 3.2. S1 — Formulation

#### Measurement information and conditioning

Rasel et al. present the linearized ECVT forward model and the use of a combination matrix `P` to describe the capacitances under an adaptive excitation scheme: `c_a = P S g = S_a g`. The survey explains that merely increasing the number of physical electrode segments may produce redundant channels, and that minimum SNR and spatial correlation constrain useful measurement diversity. It also reviews the importance of the axial electrode height and electrode-layer separation when omitting low-information cross-plane channels [Rasel, 2022; §6–7]. These are **reviewed trade-offs** based largely on older primary sources, not evidence of a new 2022 optimum algorithm.

Lu et al. frame the 12-electrode traditional scheme as 66 independent measurements and motivate electronic electrode subdivision/grouping to add measurement constraints and improve the numerical condition of the sensitivity operator. Their three-segment design yields 198 reported independent measurements over multiple electronically rotated configurations. Their study characterizes useful information mainly through **conditioning, measurement diversity and downstream reconstruction**, rather than an explicitly optimized Bayesian utility [Lu, 2026; §§2–3].

#### Practical performance-constrained configurations

Qin et al. choose a long-distance combined-electrode sparse sensing scheme to reduce acquisition burden while preserving image reconstruction. The observed abstract-level objective combines **measurement count**, **capacitance dynamic range/change** and **reconstruction usefulness**; the actual configuration-search objective and optimum certification are **not accessed** [Qin, 2025]. Gong et al. vary mechanical electrode angle and compare equivalent four- versus eight-electrode imaging modes, but no mathematical criterion establishing a globally best angle is accessible in the abstract [Gong, 2026].

### 3.3. S2 — Implementation

#### Electronically reconfigurable acquisition

In an eight-electrode ECT setup, Qin et al. employ long-distance combined sensing and a learning model to recover independent capacitance information. Their indexed abstract reports **7 rather than 28 measurements**, a **75% reduction**, with a reported roughly **60% smaller dynamic capacitance change**. Simulation and experimentation are reported, but the protocol details and uncertainty remain uninspected [Qin, 2025].

Lu et al. split each of twelve physical electrode sectors into three electronically addressable segments and regroup them to emulate angular rotation without moving the sensor. The paper reports an expanded measurement representation (66 to 198) and applies a Transformer to the resulting data. This has **two distinct interventions**: acquisition reconfiguration and nonlinear data-to-image reconstruction, which must be separated when interpreting reported performance improvements [Lu, 2026].

#### Mechanically reconfigurable acquisition

Gong et al. implement a dual-electrode rotor using a motor controller in place of conventional fixed-array electrode switching. The abstract reports investigation of rotation angles and equivalent four-/eight-electrode imaging, with measured capacitance resolution **100 aF**. The accessible record does not establish acquisition-cycle time, motor repeatability distributions, or a formal constrained optimum [Gong, 2026].

### 3.4. S3 — Evaluation

#### Measurement efficiency and sensing hardware

The strongest directly reported acquisition-efficiency figure in the included primary studies is Qin et al.'s abstract-level **28-to-7** measurement reduction; however, the indexed abstract alone does not let one verify the underlying test matrix or confidence intervals [Qin, 2025]. Gong et al. report **100 aF** resolution and hardware feasibility, not a calibrated cross-study superiority claim against electronic methods [Gong, 2026].

#### Reconstructed-image utility

Lu et al. compare four phantom patterns and conventional reconstruction procedures, reporting measures including relative error (`RE`), correlation coefficient (`CC`) and structural similarity (`SSIM`). Indexed full-text sections describe COMSOL-based simulations, static measurements, noise stress tests and a leave-one-class-out comparison. As one example, their method reduces the **reported average RE** when moving from the traditional 66-measurement arrangement to a 198-measurement configuration; the indexed Table 3 shows average RE **0.720, 0.687 and 0.643** for one-, two- and three-segment designs, respectively. This within-paper trend is informative but is **not an independent, cross-study OED benchmark**, and the learned inverse-model contribution makes causal attribution to the measurement configuration alone difficult [Lu, 2026].

Rasel et al.'s review illustrates why **more channels do not monotonically imply better information**: long electrode separations in cross-plane 3D ECVT can be noise-dominated, so discarding certain measurements can improve robustness. This qualitative trade-off is important when judging newer studies focused on maximizing nominal channel count [Rasel, 2022]. The review and Lu et al. are not necessarily contradictory, because they address different geometries, grouping operations, and empirical performance criteria. A unified, noise-weighted comparison was not established among the inspected studies.

### 3.5. Cross-cutting findings

1. **Design variables dominate the observed acquisition literature.** The included primary studies manipulate electrode grouping, long-distance combinations or mechanical rotation, rather than optimizing an explicit probabilistic design utility [Qin, 2025; Lu, 2026; Gong, 2026].
2. **Opposing design pressures are visible.** More virtual electrode patterns may improve spatial constraints [Lu, 2026], while restricting low-utility or redundant measurements may shorten acquisition and improve noise robustness [Rasel, 2022; Qin, 2025]. These are different regimes, not a head-to-head contradiction.
3. **Reported evaluation is heterogeneous.** The papers variously emphasize sensing counts, dynamic capacitance change, capacitance resolution, image RE/CC/SSIM and phantom recognition; cross-paper effect sizes cannot be pooled responsibly [Qin, 2025; Lu, 2026; Gong, 2026].
4. **Evidence access is asymmetric.** Full review text is available for Rasel et al.; substantial indexed methodological/results text is visible for Lu et al.; only abstracts were accessible for Qin et al. and Gong et al. Thus abstract-derived advantages cannot be given the same detailed methodological scrutiny [Rasel, 2022; Qin, 2025; Lu, 2026; Gong, 2026].

### 3.6. Open challenges

- Demonstrate whether ECT acquisition selection can be optimized directly by noise-weighted sensitivity, mutual information, experimental information gain or posterior prediction uncertainty; **none of these formal OED implementations was established in the included primary records** (partial retrieval, not an absence claim).
- Decouple gains from **acquisition design** and from **reconstruction-model changes**, preferably using a factorial ablation with fixed solver/data assumptions.
- Quantify **hardware constraints**: sensor area, channel cross-talk, dynamic range, time per acquisition, electronic switch settling, thermal drift, servo accuracy and spatial coverage.
- Use **comparable tests**: matched phantoms, controlled SNR, reconstruction solvers, temporal repetition, confidence intervals and wall-clock/energy measurements.
- Evaluate generalization beyond simple/static flow configurations under drift, noisy industrial operation and changes of geometry.

### 3.7. Conclusion

Within the four included records, **ECT OED appears principally as experimental/acquisition configuration design**: how to group or rotate electrodes, how many independent capacitance values to collect, and what image-quality and measurement-efficiency trade-offs to accept [Rasel, 2022; Qin, 2025; Lu, 2026; Gong, 2026]. The accessible primary studies demonstrate different engineering strategies but **do not collectively validate a common formal OED objective or benchmark**. Because class-I source coverage was not fully verifiable, this conclusion is explicitly **provisional and bounded by the inspected evidence**, not a comprehensive systematic-review conclusion.

## 4. Next-search worklist

**Open work**
- Seek an approved direct OpenAlex/API or substitute index route for S1 and S2; retry the incomplete source class under a protocol amendment.
- Retrieve full paper and complete bibliography for Qin (P02), and full accessible bibliography/methods for Gong (P04); resolve bounded citation-list limitations.

**Gaps**
- Formally evaluated information criteria for measurement-config selection remain **unassessed**, not demonstrated absent.
- Noise-controlled acquisition-only ablations for electronic rotation, mechanical rotation and sparse sensing remain **inadequately comparable** in this observed set.

**Terms to try**
- `synthetic electrodes`; `cross-plane acquisition`; `electrode subdivision`; `combined excitation`; `long-distance combined sensing`; `capacitance resolution`; `condition number`.

**Where to look**
- *Review of Scientific Instruments* (AIP) for motorized acquisition systems; specialized ACES-China proceedings for sparse sensing (requires an approved new route/source).

## 5. Paper table (one DELTA record per included paper)

**Reading key:** D=domain; E=evidence design; L=lens; T=technique; A=reported assessment. E–T–A labels are descriptive, **not** a validated risk-of-bias grade. `Not accessed` is never coded as `Inadequate`.

| ID | Title | Authors | Year | Venue | Publication type | Peer-review status | D | E | L | T | Key finding / A | Limitations | E–T–A appraisal (with rationale) | Access | Identifier |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P01 | Review of Selected Advances in Electrical Capacitance Volume Tomography for Multiphase Flow Monitoring | Rafiul K. Rasel; Shah M. Chowdhury; Qussai M. Marashdeh; Fernando L. Teixeira | 2022 | Energies 15(14), 5285 | review | Journal-published (peer review presumed, not independently verified) | 3D electrical capacitance volume tomography (ECVT) for multiphase-flow monitoring | Not applicable | S1: measurement/sensitivity model and constraints; S2: adaptive ECVT and cross-plane schemes; S3: comparative methods reported in surveyed work | Synthesis of synthetic-electrode combination; cross-plane channel subset selection | Review describes c=Sg, c_a=P S g, correlated channels, SNR and axial-resolution/measurement-number trade-offs. It does not run a new OED benchmark. | Selective narrative review; several primary designs predate the 2022 window; no systematic OED search or new evaluation. | E Not applicable: Review type; primary experiments not its methodological obligation. §6–7.; T Adequate: Equations (19)–(20) and cross-plane design trade-offs are presented clearly. §6–7.; A Limited: Selective review and illustrative reported comparisons; no pooled uncertainty or design-optimum proof. §7 and §10. Locator: MDPI full HTML, §2, §6, §7, §10 | FULL_TEXT | [DOI 10.3390/en15145285](https://doi.org/10.3390/en15145285) |
| P02 | A Sparse Measurement Strategy and Efficient Image Reconstruction for Electrical Capacitance Tomography | Kexin Qin; Yong Ye; Mengna Ruan; et al. (later authors discrepant across secondary records) | 2025 | 2025 ACES-China (IEEE conference) | conference paper | Published IEEE conference proceeding; review status not independently verified | 2D eight-electrode ECT, online multiphase imaging | sim+testbed | S1: acquisition-count/reconstruction trade-off; S2: combined-electrode sparse sensing; S3: measurement reduction and imaging | Long-distance electrode Combined Sensing Strategy (LCSS); learned recovery of independent capacitances | Abstract reports reduction from 28 to 7 measurements (75%) and approx. 60% smaller dynamic capacitance change, with reported image-quality preservation. | Only indexed abstract accessed; detailed design search, uncertainty, sample size and baseline definitions not checked. | E Limited: Simulation and experiment reported, but experimental protocol inaccessible. IEEE abstract.; T Not accessed: Selection rule, implementation and tuning not available beyond abstract description. IEEE abstract.; A Limited: Headline 28-to-7 comparison, but uncertainty and full imaging metrics not accessed. IEEE abstract. Locator: IEEE Xplore indexed abstract, DOI 10.23919/ACES-China66523.2025.11333123 | ABSTRACT_ONLY | [DOI 10.23919/ACES-China66523.2025.11333123](https://doi.org/10.23919/ACES-China66523.2025.11333123) |
| P03 | Electronically Rotated Electrical Capacitance Tomography Sensing and Image Reconstruction Based on Transformer Model | Chengcheng Lu; Ze Yao; Lu Ma; Hongli Hu | 2026 | Sensors 26(20), 6385 | journal article | Journal-published (peer review presumed, not independently verified) | 12-electrode circular pipeline ECT for four two-phase flow phantoms | sim+testbed | S1: underdetermination/sensitivity-matrix conditioning; S2: electronic dynamic electrode grouping; S3: error/correlation/SSIM and static experiments | ER-ECT: each of 12 electrodes split into three segments, combined in rotated configurations; Transformer-based reconstruction | Measurements expanded from 66 to 198; simulations compare reconstructions over four phantoms; reported RE/CC/SSIM and static tests. Acquisition and reconstruction changes are coupled. | ER-ECT-T comparison is confounded with changing the reconstruction model; training samples and cross-platform dynamic generalization limited. Full publisher page intermittently blocked; indexed PMC methods/results inspected. | E Adequate: COMSOL phantom simulation and static experiments support feasibility, not real-time generality. Indexed PMC §§2–4.; T Limited: Electrode grouping and model outlined, but complete text and code availability not independently checked. Indexed PMC §2.; A Limited: Multiple metrics and baselines reported, but acquisition-only effect cannot always be separated from Transformer. Indexed PMC Tables 1–10, §4. Locator: PMC indexed full-text excerpts §§2–4, Tables 1–10, DOI 10.3390/s26206385 | FULL_TEXT | [DOI 10.3390/s26206385](https://doi.org/10.3390/s26206385) |
| P04 | Rotating electrode electrical capacitance tomography system | Chuntian Gong; Pengfei Wang; Xiaolei Wang; Zhe Kan | 2026 | Review of Scientific Instruments 97(8), 083703 | journal article | Journal-published (peer review presumed, not independently verified) | Rotating-electrode ECT of pipe flow regimes | testbed | S1: compare rotation-angle/number-of-mode choices; S2: mechanical two-electrode rotation; S3: capacitance resolution and image feasibility | Servo-motor rotating dual-electrode arrangement; equivalent four-/eight-electrode acquisition | Abstract reports capacitance resolution 100 aF, imaging of flow patterns in four- and eight-electrode modes; comparative angle effects and reconstruction methods studied. | Only abstract; optimal rotation angle, operating speed, uncertainty and full reconstruction data not accessed. | E Limited: Hardware experiment stated, not inspected in full. PubMed abstract.; T Not accessed: Rotation angles/control strategy described only at abstract level. PubMed abstract.; A Limited: 100 aF and qualitative mode comparisons; detailed errors and statistics not accessed. PubMed abstract. Locator: PubMed PMID 42622503, abstract | ABSTRACT_ONLY | [DOI 10.1063/5.0331062](https://doi.org/10.1063/5.0331062) |

## 6. BibTeX

```bibtex
@article{Rasel2022,
  author = {Rasel, Rafiul K. and Chowdhury, Shah M. and Marashdeh, Qussai M. and Teixeira, Fernando L.},
  title = {Review of Selected Advances in Electrical Capacitance Volume Tomography for Multiphase Flow Monitoring},
  journal = {Energies},
  year = {2022},
  volume = {15},
  number = {14},
  pages = {5285},
  doi = {10.3390/en15145285},
  url = {https://doi.org/10.3390/en15145285},
  keywords = {evidence}
}

@inproceedings{Qin2025,
  author = {Qin, Kexin and Ye, Yong and Ruan, Mengna and others},
  title = {A Sparse Measurement Strategy and Efficient Image Reconstruction for Electrical Capacitance Tomography},
  booktitle = {2025 International Applied Computational Electromagnetics Society Symposium (ACES-China)},
  year = {2025},
  doi = {10.23919/ACES-China66523.2025.11333123},
  url = {https://doi.org/10.23919/ACES-China66523.2025.11333123},
  note = {Additional author names are inconsistent across inspected secondary records; verify original record.},
  keywords = {evidence}
}

@article{Lu2026,
  author = {Lu, Chengcheng and Yao, Ze and Ma, Lu and Hu, Hongli},
  title = {Electronically Rotated Electrical Capacitance Tomography Sensing and Image Reconstruction Based on Transformer Model},
  journal = {Sensors},
  year = {2026},
  volume = {26},
  number = {20},
  pages = {6385},
  doi = {10.3390/s26206385},
  url = {https://doi.org/10.3390/s26206385},
  keywords = {evidence}
}

@article{Gong2026,
  author = {Gong, Chuntian and Wang, Pengfei and Wang, Xiaolei and Kan, Zhe},
  title = {Rotating electrode electrical capacitance tomography system},
  journal = {Review of Scientific Instruments},
  year = {2026},
  volume = {97},
  number = {8},
  pages = {083703},
  doi = {10.1063/5.0331062},
  url = {https://doi.org/10.1063/5.0331062},
  keywords = {evidence}
}
```

---

*Provenance note:* This report cites the **exact indexed/publisher records that were inspectable** and preserves source-limited execution. The report's partial status is not a declaration that formal OED methods are absent in ECT. All citations in the synthesis refer to the four included evidence-tier papers; eligible sources outside the publication window are not silently promoted to in-window evidence.
