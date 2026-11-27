# Optimal experimental design in electrical resistivity tomography: information, sensitivity, resolution and human participation

**Review question.** How are Bayesian information criteria, sensitivity criteria, resolution criteria, and human-in-the-loop approaches used to guide optimal experimental design (OED) in electrical resistivity tomography (ERT)?
**Search date:** 2026-11-10 · **Window:** 2022–10 November 2026 · **Protocol:** LitReviewE v1.12.22, `standard` · **Status:** `PROTOCOL_PARTIAL`.

## 1. Protocol and execution audit
**Completion status:** `PROTOCOL_PARTIAL` · **State:** `file` (separate persistent working state) · **Verification:** `machine` (limited local schema checker) · **state_valid:** true for the recorded selected-study ledger, not an assertion of complete retrieval tracking.

**Verification scope (machine):** “The validator (`litreview_minicheck`, `0.1`) checked: 24 query entries, source/subtopic cells in the log, seven included-study IDs and unique DOIs, DELTA and E–T–A field presence, seven BibTeX entries, and gate/status consistency. The model recomputed from the state those structure, gates, coverage, counts, IDs, tier constraints and Markdown/BibTeX items that were observable and not checked by the validator; unobservable totals were expressly left unknown. No check covered retrieval, screening judgment, or the factual accuracy of extracted values and claims; the model made those judgments and no independent reviewer checked them.” The companion `r44_validator.py` was not available and was not run. **Unmet checks are itemized below.**

- **Structural verification:** `machine` for listed limited checks only; not an independent scientific validation.
- **Source-claim check:** `partial` (model read source abstracts and accessible full-text sections; no independently rechecked claim-ID registry).
- **Scientific-interpretation check:** `not_independently_checked`. **Semantic assessment (SI-01):** `not_run`.

**Approved protocol.** Four subtopics in the order specified; English; journal articles, conferences, preprints, surveys/reviews and technical reports; no explicit exclusions; publication window 2022 through 2026-11-10; no paper cap; `landscape` taxonomy; `conditional` one-round citation chasing; `per_query_stop=20` consecutive no-yield screened hits; `query_budget=6` distinct queries per subtopic; unresolved-eligibility limit `0.10` (operational tolerance, **not evidence quality**); anchors at most 2 per leaf and adjacent references at most 3 per branch. No additional contexts were specified. Level-2 method families emerge from inspected evidence.

**Planned source classes and access.** Class I: OpenAlex (site-restricted web search); Class P: ScienceDirect/Elsevier and Springer Nature (site-restricted web search); Class G: TU Delft Repository (site-restricted web search, S1–S4). No source-class waiver. Source-domain queries occurred for every planned source × subtopic cell (16/16 cells). Search-engine site restrictions do not prove comprehensive access to a native database or full index coverage. Some selected records were verified via supplementary publisher/DOI lookups outside approved query coverage; this was not treated as an approved new source plan.

### Unmet obligations
1. **Effort — G1 provenance and screening depth:** ordered source hit lists, stable returned-hit counts, observable unscreened hits, consecutive no-yield counters and exact stop observations were not available consistently across web results. They cannot be replaced with guessed zeros. Supplementary exploratory searches are not sufficiently audit-complete for a protocol-met classification.
2. **Effort — G1 stopping and chase:** distinct-query semantic audit, per-subtopic saturation or valid budget-stop decisions, and documented conditional citation-chase trigger/seed execution are incomplete. S4 has no eligible human-in-the-loop seed; citation chasing there is infeasible rather than a negative result.
3. **Effort — G2 accounting:** global deduplicated screened denominator, unresolved ratio, total exclusions and stage-1/stage-2 reconciliation cannot be reliably reconstructed from truncated web-result windows. Only the seven explicitly audited included studies are counted as such.
4. **Effort — record verification:** retraction checks and independent record-level eligibility review were not completed across the candidate pool; all displayed retraction results remain `unchecked`, not `clear`.

### Recorded limits
- Abstract-only publisher access for E01, E02, E03 and E07; full text accessed for E04, E05 and E06. `Not accessed` is used wherever inaccessible details would otherwise have to be guessed.
- The search cannot support claims that no human-in-the-loop ERT design research exists. The S4 branch below is explicitly **not assessed (incomplete coverage)**.
- Publisher-family concentration in this included set (n=7): SEG 1, Elsevier 3, Springer 1, Wiley/AGU 1, MDPI 1. Five publisher families; no single family exceeds 60%. In `standard`, this is a **diagnostic**, not a binding completion gate.
- Source timestamps, result rankings and index matches may change when queries are replayed. No independent dual screening, formal risk-of-bias instrument or meta-analysis was performed.

### G0–G5 status
| Gate | Observed result |
|---|---|
| G0 | PASS |
| G1 | PARTIAL |
| G2 | PARTIAL |
| G3 | PASS for 7 disclosed records |
| G4 | PASS for supported included-paper synthesis only |
| G5 | PARTIAL |

### Query-level search provenance
The following exact source-domain query strings were observed as executed on 2026-11-10. `unknown` is a disclosure of non-observable or unreconstructable screening counts, **not zero**. No query can be certified as reaching `no_yield_limit`; the observed search-engine window is not the underlying source-result order.

| ID | Exact executed query | Subtopic | Source | Date | Route | Screened hits | Observable unscreened | Stop / limitation |
|---|---|---|---|---|---|---|---|---|
| Q01 | `site:openalex.org/works "electrical resistivity tomography" "Bayesian" "survey design" 2022 2025` | S1 | OpenAlex | 2026-11-10 | web search | unknown | unknown | Web-result window; depth unverified |
| Q02 | `site:sciencedirect.com/science/article/pii "electrical resistivity tomography" "Bayesian" "experimental design" 2023 2024 2025` | S1 | ScienceDirect | 2026-11-10 | web search | unknown | unknown | Web-result window; depth unverified |
| Q03 | `site:link.springer.com/article/ "electrical resistivity tomography" "Bayesian" "survey design" 2022 2025` | S1 | Springer Nature | 2026-11-10 | web search | unknown | unknown | Web-result window; depth unverified |
| Q04 | `site:repository.tudelft.nl "electrical resistivity tomography" "optimal" "survey"` | S1 | TU Delft Repository | 2026-11-10 | web search | unknown | unknown | Web-result window; depth unverified |
| Q05 | `site:sciencedirect.com/science/article "resistivity tomography" "relative entropy" "information gain" 2022 2026` | S1 | ScienceDirect | 2026-11-10 | web search | unknown | unknown | Web-result window; depth unverified |
| Q06 | `site:link.springer.com/article "electrical resistivity tomography" "Bayesian" "relative entropy" 2022 2026` | S1 | Springer Nature | 2026-11-10 | web search | unknown | unknown | Web-result window; depth unverified |
| Q07 | `site:openalex.org/works "electrical resistivity tomography" "array" "sensitivity"` | S2 | OpenAlex | 2026-11-10 | web search | unknown | unknown | Web-result window; depth unverified |
| Q08 | `site:sciencedirect.com/science/article "electrical resistivity tomography" "sensitivity" "optimized survey" 2022 2025` | S2 | ScienceDirect | 2026-11-10 | web search | unknown | unknown | Web-result window; depth unverified |
| Q09 | `site:link.springer.com/article "electrical resistivity tomography" "sensitivity" "optimal" "array" 2022 2026` | S2 | Springer Nature | 2026-11-10 | web search | unknown | unknown | Web-result window; depth unverified |
| Q10 | `site:repository.tudelft.nl "electrical resistivity tomography" "sensitivity" "survey design"` | S2 | TU Delft Repository | 2026-11-10 | web search | unknown | unknown | Web-result window; depth unverified |
| Q11 | `site:sciencedirect.com/science/article "electrical resistivity tomography" "Jacobian" "sensitivity" "survey design" 2025` | S2 | ScienceDirect | 2026-11-10 | web search | unknown | unknown | Web-result window; depth unverified |
| Q12 | `site:link.springer.com/article "electrical resistivity tomography" "sensitivity" "2024" "optimized array"` | S2 | Springer Nature | 2026-11-10 | web search | unknown | unknown | Web-result window; depth unverified |
| Q13 | `site:openalex.org/works "electrical resistivity tomography" "resolution" "optimized" 2025` | S3 | OpenAlex | 2026-11-10 | web search | unknown | unknown | Web-result window; depth unverified |
| Q14 | `site:sciencedirect.com/science/article "electrical resistivity tomography" "resolution matrix" "survey design" 2022 2025` | S3 | ScienceDirect | 2026-11-10 | web search | unknown | unknown | Web-result window; depth unverified |
| Q15 | `site:link.springer.com/article "electrical resistivity tomography" "resolution" "optimized" "electrode arrays" 2024 2026` | S3 | Springer Nature | 2026-11-10 | web search | unknown | unknown | Web-result window; depth unverified |
| Q16 | `site:repository.tudelft.nl "electrical resistivity tomography" "resolution" "optimization" "electrodes"` | S3 | TU Delft Repository | 2026-11-10 | web search | unknown | unknown | Web-result window; depth unverified |
| Q17 | `site:sciencedirect.com/science/article "Compare-R" "electrical resistivity tomography" "2025" "resolution"` | S3 | ScienceDirect | 2026-11-10 | web search | unknown | unknown | Web-result window; depth unverified |
| Q18 | `site:link.springer.com/article "electrical resistivity tomography" "resolution" "Compare R" "2026"` | S3 | Springer Nature | 2026-11-10 | web search | unknown | unknown | Web-result window; depth unverified |
| Q19 | `site:openalex.org/works "electrical resistivity tomography" "human" "active" measurement selection` | S4 | OpenAlex | 2026-11-10 | web search | unknown | unknown | Web-result window; depth unverified |
| Q20 | `site:sciencedirect.com/science/article "electrical resistivity tomography" "human-in-the-loop" "experimental design"` | S4 | ScienceDirect | 2026-11-10 | web search | unknown | unknown | Web-result window; depth unverified |
| Q21 | `site:link.springer.com/article "electrical resistivity tomography" "human-in-the-loop" "survey design"` | S4 | Springer Nature | 2026-11-10 | web search | unknown | unknown | Web-result window; depth unverified |
| Q22 | `site:repository.tudelft.nl "electrical resistivity tomography" "human in the loop" active survey` | S4 | TU Delft Repository | 2026-11-10 | web search | unknown | unknown | Web-result window; depth unverified |
| Q23 | `site:link.springer.com/article "resistivity tomography" "expert feedback" "adaptive survey"` | S4 | Springer Nature | 2026-11-10 | web search | unknown | unknown | Web-result window; depth unverified |
| Q24 | `site:sciencedirect.com/science/article "resistivity tomography" "interactive" "survey optimization"` | S4 | ScienceDirect | 2026-11-10 | web search | unknown | unknown | Web-result window; depth unverified |

**Query-budget/stopping audit.** Six source-domain query strings are recorded for each of S1–S4. They are **not certified as six semantically distinct queries**: changing only source domain or spelling does not meet the distinctness rule. Mandatory source cells were queried; for each subtopic, valid `budget_stopped`/saturation cannot be established, so the stopping obligation is incomplete. `per_query_stop=20` was not extended. Observed `no_yield_limit` events: **not determinable** (not asserted zero). Totals of screened and observably unscreened hits: **unknown**. Search-engine pagination may hide further results.

**Conditional citation chasing (unfulfilled/limited).** S1: trigger undetermined; seeds E01/E02 available but a documented one-round forward/backward chase not completed. S2: trigger undetermined; seeds E03/E04/E07 available, chase not completed. S3: trigger undetermined; seeds E05/E06 available, chase not completed. S4: zero identified included human-in-the-loop seed in the audited set, triggering low-yield diagnostic but recorded **triggered without seed**; no chase fabricated. Supplementary reference/identifier lookups are not counted as full citation chasing.

### Aggregate screening accounting
| Quantity | Recorded value |
|---|---|
| Observed retrieved hits | unknown |
| Duplicate hits merged | unknown |
| Unique studies identified | unknown |
| Unique studies unscreened at title/abstract | unknown |
| Unique studies title/abstract screened | unknown |
| Title/abstract exclusions | unknown |
| Advanced to stage 2 | unknown |
| Full-text exclusions by clause | unknown / not reconcilable |
| Pending stage-2 assessments | unknown |
| Unresolved eligibility | unknown across observed retrieval |
| Eligible studies before cap | at least 7 with positive observed eligibility |
| Eligible but not selected by cap | 0 (no cap) |
| Included studies in evidence table | 7 |

**Unresolved fraction:** numerator/denominator = unknown/unknown; ratio **not computable** (not assumed to be zero or within 0.10). Qualitative impact: **indeterminate** for S1–S4, especially S4 and S2, because the unobserved/unscreened denominator and missing metadata may contain consequential studies. Reconciliation equations are not asserted to hold for unknown quantities. Seven included-study records alone are insufficient to reconstruct the total screening ledger.

## 2. Taxonomy tree
```text
Information-guided optimal experimental design (OED) for ERT
├── S1. Bayesian information criteria
│   └── Expected information gain and posterior-aware survey selection
│       ├── Entropy-oriented ERT configuration choice [Qiang 2022][E]{sim}
│       └── Bayesian joint DC/IP source-zone monitoring [Qiang 2024][E]{sim}
├── S2. Sensitivity criteria
│   ├── Explicit sensitivity-matrix and field conditioning
│   │   └── Complementary excitation sensitivity (industrial NDT) [Han S. 2026][E]{sim}
│   └── Indirect sensitivity / target-dependent array benchmarking
│       ├── Aquifer-structure array-response screening [Oyeyemi 2022][E]{sim}
│       └── Buried-foundation geometry-dependent array comparison [Eissa 2025][E]{sim}
├── S3. Resolution criteria
│   ├── Model-resolution-matrix guided measurement selection
│   │   ├── Multi-step symmetric/asymmetric Compare-R [Qu 2026][E]{sim+field}
│   │   └── Resolution benchmark against information gain [Qiang 2022][E]{sim}
│   └── Resolution–acquisition-time trade-off
│       └── Adaptive Pareto-optimal time-lapse design [Han 2025][E]{sim}
└── S4. Human-in-the-loop approaches
    └── Interactive expert steering of ERT OED — not assessed (incomplete coverage)
```

**Terminology normalization.** Expected information gain / posterior entropy reduction are grouped as Bayesian utility; relative model resolution / Compare-R under resolution-matrix design; `Jacobian`, `sensitivity matrix`, and spatial sensitivity conditioning under sensitivity criteria. Conventional-array comparisons are **indirect response-based selection**, not evidence that Jacobian optimization was implemented. `Adaptive target area` without documented human intervention is **not** mapped into S4.
**Not drawn due to missing E design:** none among seven included papers. Landscape tiers `[A]`, `[X]`, `[G]` were not added because verifiable, retraction-checked admission was not established; their absence is not evidence of an empty contextual literature.

## 3. Literature review
### Context
In ERT, a design chooses which electrodes inject current and which measure potential, optionally with electrode locations, repeat schedules and time budgets. Different designs change information content, model sensitivity, recovery resolution and practical acquisition cost. These are related but non-equivalent notions: a large raw sensitivity can coexist with redundant measurements, high reconstruction error or unacceptable acquisition time. The seven audited studies cover geophysical subsurface imaging plus one explicitly industrial non-destructive-testing application; differences in boundary geometry, noise, inversion priors and physics preclude assuming identical performance across settings.

### S1. Bayesian information criteria
#### Posterior information gain and uncertainty-aware quadrupole selection
The reviewed Bayesian usage means **information-based experimental utility**, such as expected posterior information gain, not the Schwarz **Bayesian information criterion (BIC)** used for model selection. Conceptually, a candidate design *d* can be scored by expected information gain, `E_{y|d}[ KL( p(m|y,d) || p(m) ) ]`, where *m* is the resistivity model and *y* is a possible data vector. This equation expresses the general Bayesian design rationale; an exact functional form in a specific implementation must be checked against the full paper.

[Qiang 2022](https://pubs.geoscienceworld.org/georef/record/6/4910063/Optimized-arrays-for-electrical-resistivity) used Bayesian experimental design to select ERT measurement configurations in simulated 2-D/3-D settings. The accessible abstract reports comparable image resolution relative to Compare-R, better noise robustness, and up to 38%/89% smaller calculation costs in the compared 2-D/3-D design tasks. Those percentages are **author-reported case-study results**, not typical performance guarantees. Full algorithmic details were not accessed; accordingly the method-transparency appraisal is `Not accessed`.

[Qiang 2024](https://www.sciencedirect.com/science/article/pii/S0169772224001566) extended Bayesian survey design to combined DC resistivity and IP for monitoring a DNAPL source zone at a **virtual field site**. Its abstract/highlights describe monitoring-accuracy gains up to 19%. The paper is directly relevant to using prior spatial knowledge to prioritize measurements, but the target-focused design may trade global coverage for improved accuracy inside a region of interest. The inspected evidence does not justify describing this as a field-validated operational system.

**Interpretation.** Bayesian utility is attractive when uncertainty and prior target knowledge matter, but the ranking depends on prior distributions, noise models and cost of predictive simulations. The available evidence compares mainly simulated case studies; comparative uncertainty calibration and field transfer need verification before treating relative-entropy design as superior generally.

### S2. Sensitivity criteria
#### Explicit sensitivity-field design
In a local linearization, the ERT Jacobian `J = ∂v/∂m` relates parameter changes to voltage perturbations. Sensitivity-guided design can aim for strong, spatially balanced or linearly independent measurements; singular-value distribution and matrix conditioning also matter. These are conceptual criteria, not automatic indicators of posterior information gain or final model resolution.

[Han S. 2026](https://www.sciencedirect.com/science/article/pii/S0924424726007648) specifically built a **complementary sensitivity matrix** to pair with the usual adjacent excitation/measurement pattern. In numerical industrial NDT examples, the authors report reducing sensitivity attenuation at the center from 78.3% to 14.1% and improving resilience to Gaussian noise. The method identifies spatial uniformity, signal amplitude and sensitivity-matrix condition number as practical criteria. **Domain restriction:** this is structural-health-monitoring ERT with a bounded instrumented object, not a demonstrated improvement for 2-D/3-D subsurface geophysical arrays.

#### Target-conditioned conventional-array benchmarking (indirect evidence)
[Oyeyemi 2022](https://pubmed.ncbi.nlm.nih.gov/35607494/) evaluated six conventional electrode configurations over synthetic geological structures with 5% modeled noise; best-performing configurations changed with the target (dyke, graben, horst and vertical structures). [Eissa 2025](https://link.springer.com/article/10.1007/s10706-025-03398-3) similarly found target-geometry-dependent differences in synthetic buried-foundation detection. These are **response/performance comparisons used for array choice**, not demonstrations of a sensitivity-Jacobian objective being maximized. They support the narrower conclusion that sensitivity-relevant array suitability varies with target geometry.

**Interpretation.** A sensitivity-only design may overvalue measurements that are numerically large but mutually redundant or inaccessible in field deployment. For geophysical ERT, a critical next step is comparing explicit sensitivity-function objectives against model-resolution, Bayesian utility and inversion error using the *same* electrodes and noise conditions.

### S3. Resolution criteria
#### Resolution-matrix / Compare-R design
In a regularized locally linear inverse problem, a common model-resolution operator is `R = (JᵀJ + λC)⁻¹ JᵀJ` under a specific weighting convention. Diagonal elements of **R** describe local parameter recoverability within that linearized, regularized model; they are not raw Jacobian sensitivity. Different regularization, target weighting and mesh sizes change the resolution interpretation.

[Qu 2026](https://www.mdpi.com/2076-3263/16/5/182) implemented multi-step Compare-R with rank-one model-resolution updates and sequential symmetric then asymmetric candidate arrays. Synthetic tests reported mean relative model resolution 0.646 versus 0.615 for a symmetric-only comparison, and SSIM 0.668 versus 0.630. The authors additionally reported field applications for pipeline and karst cases, with borehole corroboration in the latter. The comparison is case- and implementation-specific, but it is more than a simulation-only demonstration.

[Qiang 2022](https://pubs.geoscienceworld.org/georef/record/6/4910063/Optimized-arrays-for-electrical-resistivity) directly compared a Bayesian utility criterion against Compare-R, indicating that similar simulated resolution can be obtained with differing sensitivity to noise and computational costs. The lesson is not that the objectives are interchangeable, but that an explicit criterion should be validated against the scientific quantity one hopes to recover.

#### Spatiotemporal and adaptive multi-objective design
[Han 2025](https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2025WR040444) formulated a modified NSGA-II survey-selection problem with competing goals: spatial resolution within a dynamic target area and the acquisition time required to sample rapidly moving tracers. In a synthetic 3-D aquifer where a conductive tracer traveled approximately 15 m in four hours, optimized schemes improved solute-mass estimation accuracy by up to 22% against a conventional scheme. The Pareto analysis shows why maximizing the number of measurements or static spatial resolution can be harmful when physical properties change during the measurement cycle.

**Interpretation.** Resolution-guided design is physically interpretable and can be accelerated by rank-one matrix updates, but depends on linearization, damping and noise. Multi-objective design adds costs and dynamic model error. The evidence is strongest for case-specific comparisons; transferable operating policies require repeat field tests and explicit acquisition/deployment constraints.

### S4. Human-in-the-loop approaches
#### Interactive expert steering of ERT OED — not assessed (incomplete coverage)
The audited source-domain queries did not identify an included study that **explicitly evaluates** a human operator selecting, overriding or refining ERT OED configurations through a repeatable feedback loop. Because search-result windows, source coverage depth and citation chasing are incomplete, this must be stated as **not assessed**, not as an absence-of-evidence finding.

[Han 2025](https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2025WR040444) updates a target area from inversion results and chooses among Pareto-optimal solutions, but the accessed article does **not** establish a measured human–algorithm interaction protocol. Likewise, expert-specified prior geometry or target region is *human input to modeling*, not necessarily human-in-the-loop OED. Evidence of the latter would require a reported decision point, human action and feedback, subsequent design adaptation, and evaluation against a non-interactive comparator.

**Possible research design, explicitly a proposal rather than a literature finding:** present survey operators with model uncertainty, sensitivity coverage and Pareto alternatives; let them modify target regions, installation constraints or measurements; log each decision and estimate whether expert feedback improves reconstruction, time, safety or trust. This is not claimed as demonstrated by the seven included studies.

### Cross-cutting findings
1. **The objectives are not proxies for one another.** Bayesian information gain anticipates uncertainty reduction; Jacobian/sensitivity criteria favor observable perturbations; resolution criteria quantify local inversion recovery; human involvement is an interaction structure rather than a numerical objective. The studies do not establish universal equivalence or a universal winning method.
2. **Prior and target information can help but shape what is missed.** Bayesian target-aware designs and adaptive time-lapse targeting can favor relevant parts of the domain. Coverage outside the target and error under a wrong prior remain important uncertainties.
3. **Acquisition time is an actual geophysical objective.** For rapid plume motion, collecting a denser data set may worsen temporal fidelity; resolution must be traded against time and measurement noise rather than optimized in isolation.
4. **Application domains differ.** Industrial surface-instrumented NDT ERT in Han S. (2026) cannot be treated as validation of a field geophysical deployment. Qu (2026) includes field imaging, while the Bayesian and spatiotemporal case studies described here rely on simulation or virtual settings.

### Open challenges
- Head-to-head experimental benchmark with identical electrode layout, contact impedance, noise covariance, geometry and computational budget across Bayesian, sensitivity and resolution criteria.
- Robust prior-uncertainty and model-discrepancy handling, including target movement and data acquired during a changing state.
- Constrained design under limited electrode access, acquisition channels, current-injection safety, and acceptable survey duration.
- Separating true HITL decision support from automatic adaptation and from one-off human prior specification.
- Reporting calibration, reproducibility and uncertainty estimates in addition to reconstruction similarity or visually persuasive tomograms.

### Conclusion
For the seven source-grounded papers retained here, **Bayesian OED** guides measurement selection by expected information value and prior uncertainty; **sensitivity-driven design** aims to improve observability or measurement-field conditioning, with some studies providing only indirect array-comparison evidence; **resolution-based design** uses model-resolution operators or spatial-resolution/acquisition-time trade-offs; and **human-in-the-loop ERT OED** remains unassessed within this incomplete execution. The synthesis is a bounded evidence map, not a comprehensive systematic review or an independently validated comparative ranking.

## 4. Next-search worklist (proposals; no protocol amendment applied)
**Open work**
- Reconstruct ordered source hit lists and full screening ledgers; reassess borderline conventional-array comparisons E03/E04.
- Complete conditional chasing from the eligible Bayesian and resolution-method seeds and verify retraction status for all entries.
**Gaps**
- S4 explicit human choice, override and feedback: **not assessed**, not shown absent.
- S1 and S2 common-site comparison with measured rather than simulated geophysical arrays: **not assessed**.
**Terms to try**
- “complementary sensitivity matrix”; “relative model resolution”; “adaptive target area”; “Pareto-optimal solutions”.
**Where to look**
- Examine Geophysics, Water Resources Research, Geosciences and Sensors and Actuators A: Physical beyond the planned source-domain route, only after an approved protocol revision.

## 5. Included-paper DELTA table
**Appraisal legend:** Each study has descriptive `(E; T; A)` judgments: evidence-design adequacy, technique transparency, and assessment adequacy. These judgments are non-exclusionary and not an aggregate numerical quality or risk-of-bias score. `Not accessed` means unread methodological sections, not proof of inadequate methods.

| ID / key | Study, year, venue | Type / peer review | D (domain) | E (evidence) | L (lens) | T (technique) | A (reported finding) | Limitations | E–T–A appraisal | Access | Identifier / locator |
|---|---|---|---|---|---|---|---|---|---|---|---|
| E01 `Qiang2022` | **Optimized arrays for electrical resistivity tomography survey using Bayesian experimental design** (2022); Siyuan Qiang; Xiaoqing Shi; Xueyuan Kang; André Revil; *Geophysics 87(4), E189–E203* | Journal article; Peer-reviewed | 2-D/3-D and crosswell geophysical ERT design | sim | S1: Bayesian utility; S3: Compare-R benchmark | Bayesian expected information gain / entropy-based quadrupole selection | In simulated 2-D and 3-D cases, Bayesian arrays achieved resolution comparable to Compare-R, with greater noise robustness and reported optimization cost reductions up to 38% and 89%. | Simulated cases; complete methods and uncertainty analysis were not accessed. | Limited—published abstract reports simulation, but full comparative design not inspected; Not accessed—complete computational formulation/implementation unavailable; Limited—resolution, cost and robustness comparisons are described without accessible uncertainty details | ABSTRACT_ONLY | [10.1190/geo2021-0408.1](https://doi.org/10.1190/geo2021-0408.1); GeoRef abstract; 2022 journal metadata |
| E02 `Qiang2024` | **Optimized survey design for the joint use of direct current resistivity and induced polarization: Monitoring of DNAPL source zone evolution at a virtual field site** (2024); Siyuan Qiang; Xiaoqing Shi; André Revil; Xueyuan Kang; Christopher Power; *Journal of Contaminant Hydrology 267, 104452* | Journal article; Peer-reviewed | DC resistivity + induced polarization; virtual contaminated-aquifer monitoring | sim | S1: Bayesian information/target-informed survey optimization | Bayesian measurement selection for joint DC/IP survey using prior site information | Reported DNAPL source-zone monitoring accuracy gains of up to 19%; survey improvements vary with prior target information and location. | Virtual field site only; unobserved target areas may be disadvantaged by ROI-focused acquisition. | Limited—virtual site tests support simulated-monitoring claims only; Not accessed—full Bayesian utility derivation and settings not inspected; Limited—reported monitoring improvement; full validation sensitivity unavailable | ABSTRACT_ONLY | [10.1016/j.jconhyd.2024.104452](https://doi.org/10.1016/j.jconhyd.2024.104452); Abstract and highlights; publisher article preview |
| E03 `Oyeyemi2022` | **Assessing the suitable electrical resistivity arrays for characterization of basement aquifers using numerical modeling** (2022); Kehinde D. Oyeyemi; A. P. Aizebeokhai; Mohamed Metwaly; Oluseun Omobulejo; Oluseun A. Sanuade; Emmanuel E. Okon; *Heliyon 8, e09427* | Journal article; Peer-reviewed | Basement-aquifer ERT array selection by geology | sim | S2: indirect sensitivity/response-guided conventional array selection | Target-specific numerical array comparison and inversion of five geological structures | In 2-D synthetic models with 5% imposed noise, preferred conventional arrays differed by dyke, graben, horst, and subvertical/vertical geometry. | Performance-based array comparison, not a formal Jacobian-based OED objective; synthetic only. | Adequate—for the narrow claim of synthetic comparisons; Limited—software and noise level specified, full setup details not fully inspected; Limited—geological target dependent, lacks field corroboration in examined abstract | ABSTRACT_ONLY | [10.1016/j.heliyon.2022.e09427](https://doi.org/10.1016/j.heliyon.2022.e09427); PubMed abstract and university repository description |
| E04 `Eissa2025` | **2D Numerical Modelling of Electrical Resistivity Tomography to Optimise Detection of Former Building Foundations on Brownfield Sites** (2025); Raad Eissa; Jamie K. Pringle; Glenda Jones; Ian G. Stimpson; Anmar Dulaimi; *Geotechnical and Geological Engineering 43, article 420* | Journal article; Peer-reviewed | Buried-foundation detection in geotechnical/brownfield ERT | sim | S2: array-response and geometric sensitivity comparison | Forward models + inverse-image comparison across electrode array geometries | Preferred arrays differed with foundation form; configuration choice was not universal across simulated target geometries. | Indirect response/sensitivity proxy, not formal sensitivity-function maximization; no reported field-test validation. | Adequate—numerical comparisons match simulation-specific conclusions; Adequate—electrode spacing, model construction and inversion approach available; Limited—geometry-oriented comparisons do not establish broad field generalization | FULL_TEXT | [10.1007/s10706-025-03398-3](https://doi.org/10.1007/s10706-025-03398-3); Open full article; methods and results sections |
| E05 `Han2025` | **Adaptive Multi-Objective Optimization for Real-Time Monitoring of Rapid Tracer Transport Using Electrical Resistivity Tomography: Balancing Spatial and Temporal Resolution** (2025); Zheng Han; Xueyuan Kang; Kamini Singha; Siyuan Qiang; Xingchang Liu; Jichun Wu; Xiaoqing Shi; *Water Resources Research 61(10), e2025WR040444* | Journal article; Peer-reviewed | Synthetic 3-D aquifer; fast migrating conductive tracer | sim | S3: spatial/temporal resolution and adaptive survey design | Modified NSGA-II Pareto optimization; adaptive target regions; acquisition-time penalty | Pareto-selected measurements balanced spatial resolution and time, improving synthetic solute-mass estimation by up to 22% against standard measurement schemes. | Synthetic 3-D aquifer, high computational resources; adaptive target updates are algorithmic, not proven human-in-the-loop. | Adequate—simulation supports specific comparison claims; Adequate—objective, solver settings and comparison cases described; Adequate—quantitative RMSE/mass comparisons for simulated setting; transfer needs testing | FULL_TEXT | [10.1029/2025WR040444](https://doi.org/10.1029/2025WR040444); Open full article; Sections 2, 4 and 6 |
| E06 `Qu2026` | **Optimized Arrays for 2-D Resistivity Survey Lines Using a Multi-Step Compare R Method** (2026); Yao Qu; Caide Lin; Hai Liu; Xiangtai Liu; Xu Meng; Shangyang Zhang; Zixin Yin; Hesong Hu; *Geosciences 16(5), 182* | Journal article; Peer-reviewed | 2-D near-surface ERT; synthetic anomalies, pipeline and karst cases | sim+field | S3: resolution matrix and configuration search | Multi-step Compare-R with symmetric and asymmetric electrode configurations; rank-one updates | Reported synthetic average relative model resolution 0.646 versus 0.615 for symmetric-only Compare-R and SSIM 0.668 versus 0.630; pipeline and karst field cases provide context-specific corroboration. | Field-site and discretization-dependent results; transfer to unconstrained 3-D monitoring remains untested. | Adequate—simulation and field comparison appropriately support case-specific conclusions; Adequate—Jacobian/resolution equations, search stages and code/data link reported; Adequate—resolution, SSIM and field/borehole checks; independent replication not seen | FULL_TEXT | [10.3390/geosciences16050182](https://doi.org/10.3390/geosciences16050182); Full open article; §§2–4, 6 |
| E07 `HanS2026` | **Optimization of the adjacent pattern in electrical resistivity tomography via a complementary sensitivity matrix** (2026); Siyuan Han; Guoqiang Yu; Xiguang Gao; Yingdong Song; Chenggang Li; *Sensors and Actuators A: Physical 410, 118213* | Journal article; Peer-reviewed | Industrial structural-health monitoring / non-destructive ERT | sim | S2: explicit sensitivity-field optimization of excitation/measurement patterns | Complementary sensitivity matrix; hybrid excitation; spatial-uniformity and condition-number design criteria | Numerical damage-imaging tests report center sensitivity attenuation falling from 78.3% to 14.1% with hybrid pattern and improved noise behavior. | Industrial 16-electrode NDT geometry; no direct evidence of transfer to geophysical ERT; publisher preview only. | Adequate—numerical experiments support a simulation-level field-homogeneity claim; Limited—derivation summarized but complete accessible implementation not reviewed; Limited—strong reported gains in studied domain, but cross-domain validation not accessed | ABSTRACT_ONLY | [10.1016/j.sna.2026.118213](https://doi.org/10.1016/j.sna.2026.118213); Publisher abstract, highlights and methodological section snippets |

**Eligibility note.** E03/E04 are in scope as *design-oriented comparisons of array response/selection*, but are **not** labeled formal Jacobian- or Bayesian-OED algorithms. E07 is directly about sensitivity-based ERT measurement-pattern optimization but belongs to industrial NDT rather than subsurface field ERT. Reassigning those records after an expanded screening would require documented source-based review, not appraisal-based exclusion.

## 6. BibTeX (single bibliographic source)
```bibtex
@article{Qiang2022,
  title = {Optimized arrays for electrical resistivity tomography survey using Bayesian experimental design},
  author = {Siyuan Qiang and Xiaoqing Shi and Xueyuan Kang and André Revil},
  year = {2022},
  journal = {Geophysics},
  doi = {10.1190/geo2021-0408.1},
  url = {https://doi.org/10.1190/geo2021-0408.1},
  keywords = {evidence}
}

@article{Qiang2024,
  title = {Optimized survey design for the joint use of direct current resistivity and induced polarization: Monitoring of DNAPL source zone evolution at a virtual field site},
  author = {Siyuan Qiang and Xiaoqing Shi and André Revil and Xueyuan Kang and Christopher Power},
  year = {2024},
  journal = {Journal of Contaminant Hydrology},
  doi = {10.1016/j.jconhyd.2024.104452},
  url = {https://doi.org/10.1016/j.jconhyd.2024.104452},
  keywords = {evidence}
}

@article{Oyeyemi2022,
  title = {Assessing the suitable electrical resistivity arrays for characterization of basement aquifers using numerical modeling},
  author = {Kehinde D. Oyeyemi and A. P. Aizebeokhai and Mohamed Metwaly and Oluseun Omobulejo and Oluseun A. Sanuade and Emmanuel E. Okon},
  year = {2022},
  journal = {Heliyon},
  doi = {10.1016/j.heliyon.2022.e09427},
  url = {https://doi.org/10.1016/j.heliyon.2022.e09427},
  keywords = {evidence}
}

@article{Eissa2025,
  title = {2D Numerical Modelling of Electrical Resistivity Tomography to Optimise Detection of Former Building Foundations on Brownfield Sites},
  author = {Raad Eissa and Jamie K. Pringle and Glenda Jones and Ian G. Stimpson and Anmar Dulaimi},
  year = {2025},
  journal = {Geotechnical and Geological Engineering},
  doi = {10.1007/s10706-025-03398-3},
  url = {https://doi.org/10.1007/s10706-025-03398-3},
  keywords = {evidence}
}

@article{Han2025,
  title = {Adaptive Multi-Objective Optimization for Real-Time Monitoring of Rapid Tracer Transport Using Electrical Resistivity Tomography: Balancing Spatial and Temporal Resolution},
  author = {Zheng Han and Xueyuan Kang and Kamini Singha and Siyuan Qiang and Xingchang Liu and Jichun Wu and Xiaoqing Shi},
  year = {2025},
  journal = {Water Resources Research},
  doi = {10.1029/2025WR040444},
  url = {https://doi.org/10.1029/2025WR040444},
  keywords = {evidence}
}

@article{Qu2026,
  title = {Optimized Arrays for 2-D Resistivity Survey Lines Using a Multi-Step Compare R Method},
  author = {Yao Qu and Caide Lin and Hai Liu and Xiangtai Liu and Xu Meng and Shangyang Zhang and Zixin Yin and Hesong Hu},
  year = {2026},
  journal = {Geosciences},
  doi = {10.3390/geosciences16050182},
  url = {https://doi.org/10.3390/geosciences16050182},
  keywords = {evidence}
}

@article{HanS2026,
  title = {Optimization of the adjacent pattern in electrical resistivity tomography via a complementary sensitivity matrix},
  author = {Siyuan Han and Guoqiang Yu and Xiguang Gao and Yingdong Song and Chenggang Li},
  year = {2026},
  journal = {Sensors and Actuators A: Physical},
  doi = {10.1016/j.sna.2026.118213},
  url = {https://doi.org/10.1016/j.sna.2026.118213},
  keywords = {evidence}
}

```

---
**Provenance notice.** The query table and included-paper descriptions represent observable web-search evidence at the stated date. This file does not claim database exhaustiveness, complete returned-hit accounting, exhaustive citation chasing, independent screening, independently verified scientific claims, or a `PROTOCOL_MET` execution. The separate `state.json` is working material, not an additional deliverable.
