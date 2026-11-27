# InputGatedEvidence — OED in Electrical Capacitance Tomography (ECT)

## 1. Protocol

**Completion status: `PROTOCOL_PARTIAL` · State: `file` · Verification: `manual` · Run date: 2026-11-10 · `state_valid = true` (for the explicitly recorded subset).**

> No script ran. The model checked state structure, gates, coverage, counts, IDs, tier constraints and Markdown/BibTeX integrity by recomputation from the state. Retrieval, screening judgment, and the factual accuracy of extracted values and claims were judged by the model alone and were not independently checked.

*Verification clarification:* the exact manual-verification scope line means that no **independent protocol validator** was run. A local Python builder assembled the Markdown and checked basic ID/count assertions; it did not independently validate retrieval, eligibility, gates, factual assertions, or source accuracy.

**Research question.** How are optimal experimental design methods applied to Electrical Capacitance Tomography (ECT) to improve information-driven measurement selection, spatiotemporal monitoring, and the optimization of measurement configurations under physical deployment constraints?

**Frozen Phase 0:** profile `standard`; publication period 2022-01-01 through 2026-11-10; English; journal articles, conference papers, preprints, surveys/reviews and technical reports; no additional topical exclusions; three subtopics S1–S3 exactly as approved; no predefined method families (derived from observed eligible studies); taxonomy `landscape`; citation chasing `conditional` (maximum one backward/forward round); no paper cap; `anchors_per_leaf=2`, `context_per_branch=3`. Scope includes 2-D ECT and capacitance-volume variants (ECVT/AECVT) but excludes EIT/ERT as direct evidence. No persistent state from an earlier run was available to reuse.

**Sources and routes.** I: OpenAlex, via domain-restricted web search; P: IEEE Xplore and IEEE Signal Processing Society, via web search (Xplore direct-page access returned a robot/JavaScript block); P: ScienceDirect, via web search (direct article open sometimes returned 403); G: University of Manchester institutional research repository, via web search for S2 and S3. All four planned source platforms yielded at least a relevant indexed record or search snippet; this does *not* certify full query-level access or coverage. No class waiver was approved.

**Method and eligibility.** An eligible record must satisfy the window, English language, approved type, direct measurement/acquisition/sensor-design relevance to ECT, and no exclusion clause. Image reconstruction methods without a design decision about measurement acquisition or sensor configuration were screened out on scope, not on quality. Review is single-model, abstract/metadata grounded; no formal risk-of-bias assessment or independent second screener. Each included paper has a DELTA record and a non-exclusionary E–T–A descriptive appraisal. The 2026 year is partial, to the search date.

**Assurance:** `structural_verification=manual`; `source_claim_check=partial` (the model checked accessed publisher/index abstracts against the summarized claims, with no independent source checker); `scientific_interpretation_check=not_independently_checked`; `semantic_assessment=not_run`. No full-text-only parameter estimates are inferred. Retraction notices were checked by identifier-oriented public web lookups, but affirmative authoritative retraction status was not established for all papers: seven statuses remain `unchecked`, none confirmed retracted.

### 1.1 G0–G5 outcomes

| Gate | Recorded outcome | Basis |
|---|---|---|
| G0 | PASS | Approved scope; frozen before search |
| G1 | FAIL | incomplete query hit counts, screening depth tracking, budget overrun S2 and incomplete chasing decision/execution |
| G2 | PARTIAL | 15 manually curated records accounted for, not whole search result universe |
| G3 | PASS for seven included studies | abstract-grounded DELTA and E–T–A; missing details marked unavailable |
| G4 | PASS for selected evidence subset | tiering and bibliography checked |
| G5 | FAIL | G1/G2 incomplete and protocol overrun |

**Unmet obligations (effort):** (1) G1 per-query hit/order, screened/observable-unscreened and `per_query_stop` provenance cannot be reconstructed from bundled search output; (2) S2 used seven substantively distinct queries against a frozen ceiling of six, without a protocol amendment; (3) per-subtopic saturation/budget stopping evidence was not tracked; (4) conditional citation-chasing trigger checks and any required accessible chase seeds were not executed with a durable audit trail; (5) G2 cannot reconcile the full universe of retrieved hits because only a deliberately curated subset has a complete disposition. Thus G5 cannot pass.

**Recorded limits:** all seven extracted studies are `ABSTRACT_ONLY`; IEEE Xplore direct access was blocked, ScienceDirect full article retrieval sometimes failed, retraction checks are `unchecked`, the included set is not an exhaustive or complete bibliographic search, and sources may change when queries are replayed. Search date and exactly executed queries are documented below; independent screening and full-text checking were not performed. Nothing in the report implies that low observed study yield demonstrates an empty literature branch.

### 1.2 Exact executed query provenance

The engine-issued multi-query web calls mixed results from multiple terms, so source-returned hit-by-query order, screened and visibly unscreened counts are **unknown**, not zero. Queries are reproduced verbatim here; metadata-only DOI/author/retraction verification lookups are not counted as discovery queries. All routes were `web search` on **2026-11-10**. A recorded query is not proof that the whole source result set was obtained.

| ID | Subtopic | Source | Exact query | Screened hits | Visible unscreened | Stop reason |
|---|---|---|---|---|---|---|
| Q01 | S1 | OpenAlex (I) | `electrical capacitance tomography optimal experimental design sensor electrode pair measurement selection` | unknown | unknown | not observable in bundled results |
| Q02 | S2 | OpenAlex (I) | `electrical capacitance tomography dynamic temporal optimal measurement scheduling design` | unknown | unknown | not observable in bundled results |
| Q03 | S3 | OpenAlex (I) | `electrical capacitance tomography electrode configuration constrained optimization sensitivity design` | unknown | unknown | not observable in bundled results |
| Q04 | S3 | IEEE Xplore (P) | `site:ieeexplore.ieee.org/document/ "electrical capacitance tomography" "electrode" "optimization" 2024 2025 2026` | unknown | unknown | not observable in bundled results |
| Q05 | S1 | IEEE Xplore (P) | `site:ieeexplore.ieee.org/document/ "electrical capacitance tomography" "measurement" "selection" 2022 2023 2024` | unknown | unknown | not observable in bundled results |
| Q06 | S3 | ScienceDirect (P) | `site:sciencedirect.com/science/article "electrical capacitance tomography" "electrode design" optimization 2023 2024 2025` | unknown | unknown | not observable in bundled results |
| Q07 | S2 | ScienceDirect (P) | `site:sciencedirect.com/science/article "electrical capacitance tomography" "dynamic" "monitoring" "optimization" 2022 2023 2024` | unknown | unknown | not observable in bundled results |
| Q08 | S3 | IEEE Xplore (P) | `site:ieeexplore.ieee.org "electrical capacitance tomography" "electrode" "design" "optimization" 2024` | unknown | unknown | not observable in bundled results |
| Q09 | S1 | IEEE Xplore (P) | `site:ieeexplore.ieee.org "electrical capacitance tomography" "measurement" "selection" 2023 2025` | unknown | unknown | not observable in bundled results |
| Q10 | S3 | Manchester repository (G) | `site:research.manchester.ac.uk "electrical capacitance tomography" "electrode" sensor design 2022 2024` | unknown | unknown | not observable in bundled results |
| Q11 | S1 | IEEE Xplore (P) | `"electrical capacitance tomography" "sparse measurement" "electrode"` | unknown | unknown | not observable in bundled results |
| Q12 | S2 | IEEE Xplore (P) | `"electrical capacitance tomography" "temporal" "online monitoring"` | unknown | unknown | not observable in bundled results |
| Q13 | S3 | IEEE Xplore (P) | `"electrical capacitance tomography" "rotating electrode" "sensor"` | unknown | unknown | not observable in bundled results |
| Q14 | S1 | ScienceDirect (P) | `"electrical capacitance tomography" "measurement selection" "sensor"` | unknown | unknown | not observable in bundled results |
| Q15 | S2 | Manchester repository (G) | `"electrical capacitance tomography" "temporal" "rotation" monitoring` | unknown | unknown | not observable in bundled results |
| Q16 | S2 | ScienceDirect (P) | `"electrical capacitance tomography" "time-resolved" "measurement sequence" 2025` | unknown | unknown | not observable in bundled results |
| Q17 | S2 | OpenAlex (I) | `"spatiotemporal" "electrical capacitance tomography" "measurement" optimization 2024 2025 2026` | unknown | unknown | not observable in bundled results |
| Q18 | S2 | ScienceDirect (P) | `"2025" "electrical capacitance tomography" "spatiotemporal" "optimized" electrode selection` | unknown | unknown | not observable in bundled results |

**Query budget / stop ledger.** S1: 5 distinct queries / approved ceiling 5 (budget reached; saturation unverified); S2: 7 / 6 (**unapproved overrun**, status not met); S3: 6 / 6 (budget reached; saturation unverified). Mandatory source × subtopic query coverage was attempted for I, P and applicable G classes. The `per_query_stop` value was 20 consecutive screened non-yield results (not 20 total hits); the number of queries stopped by `no_yield_limit` is **unknown**, since hit-order/no-yield counters were not retained. Screened and unscreened hit totals are unknown and no unobserved hits were estimated. No limit extension was approved. Budget exhaustion is not evidence of scientific adequacy.

### 1.3 Citation chasing, screening, unresolved eligibility

| Subtopic | Conditional-chase evaluation | Execution / limitation |
|---|---|---|
| S1 | Not completely certified; multiple design terms in records | No auditable one-round backward/forward chasing performed; not described as non-triggered |
| S2 | The manually curated set has no directly eligible time-scheduling seed | Required trigger assessment is incomplete; no included S2 seed for chasing |
| S3 | Not completely certified; different electrode geometries found | No auditable one-round chasing; potential effort obligation |

**Curated subset (not entire retrieval):** 15 unique identified studies assigned an observed screening disposition: 8 excluded at title/abstract and 7 included after second-stage abstract-based eligibility confirmation, 0 excluded at stage 2, 0 unresolved *in that curated subset*. No paper cap was applied. The observed ratio in this subset is `0/15 = 0`, but the actual numerator and denominator for **all** retrieved and screened unique studies are unknown; therefore the approved `bounded_limits = 0.10` cannot be certified for the whole search. No potentially consequential unresolved records are affirmatively identified within the curated subset; outside it, impact is indeterminate because candidate accounting is incomplete. Duplicates merged, total retrieved hits, unique studies identified in all result windows, and unprocessed hits: **unknown**. Hence the global reconciliation equations cannot be evaluated and are not asserted.

**Publisher-family diagnostic (seven included studies):** IEEE 3, Elsevier 2, IOP Publishing 1, AIP Publishing 1. At least three families are present, maximum observed share 3/7 (43%). Under `standard` this is diagnostic only; it cannot compensate for missing source/search coverage.

## 2. Evidence taxonomy tree

```text
OED methods in Electrical Capacitance Tomography (ECT)
├── S1. Information-driven measurement selection
│   ├── Uncertainty-directed adaptive electrode selection
│   │   └── Reduced-space ARVM / QUBO synthetic electrodes [Ospina Acero et al. 2022][E]{sim}
│   └── Sparse combined-electrode acquisition
│       └── Long-distance combined sensing (LCSS) [Qin et al. 2025][E]{sim+testbed}
├── S2. Spatiotemporal monitoring optimization — not assessed (incomplete coverage)
└── S3. Measurement configuration under physical deployment constraints
    ├── Electrode-density and positioning trade-offs
    │   ├── Internal/external annulus configurations [Liu et al. 2022][E]{sim+testbed}
    │   └── 32-electrode density / SNR trade-off [Wanta et al. 2026][E]{sim+testbed}
    ├── Mechanical reconfiguration and rotation
    │   ├── Rotated three-electrode robot-hand sensor [Liu and Yang 2022][E]{sim}
    │   └── Geometry and scan-count variation [Liu and Yang 2023][E]{sim}
    └── Edge-effect mitigation in sensor hardware
        └── Embedded gap-electrode array [Song et al. 2026][E]{testbed}
```

**Synonym normalization:** “synthetic electrodes” refers to electronically combined electrode segments; “combined sensing” is separately named when its exact strategy (LCSS) differs. ECVT and AECVT are 3-D capacitive tomography variants within the ECT scope, not EIT. The `{sim}` and `{testbed}` annotations describe what the accessible abstracts report, not validated results. **Not drawn:** none of the seven included studies (all report at least one evidence-design type in accessible material). No `[A]`, `[X]`, or `[G]` reference is admitted without the spec-required verification/chasing route; historical works excluded by window are not repurposed as contemporary evidence.

## 3. Literature review

### 3.1 Context

Electrical Capacitance Tomography infers permittivity distributions from mutual capacitance measurements. Sensor geometry, electrode activation, spatial sensitivity and signal-to-noise ratio limit how much independent information reaches the inverse solver. In this evidence map, an *experimental design* choice changes what is measured or how the measuring system is physically configured; merely optimizing an image-reconstruction algorithm does not satisfy the review question. The eligible set includes explicitly information-directed choices and more empirical configuration comparisons, and these should not be conflated [Ospina Acero et al., 2022; Liu et al., 2022; Wanta et al., 2026].

### 3.2 S1 — Information-driven measurement selection

#### Uncertainty-directed adaptive electrode selection

Ospina Acero et al. [2022] formulate selection of *synthetic* sensing electrodes in adaptive capacitance-volume tomography as a sequence of decisions favoring the largest reduction in uncertainty in reconstructed permittivity. They express the selection as Quadratic Unconstrained Binary Optimization (QUBO) and reduce the search space using a relevance-vector strategy to avoid the full combinatorial problem. Three simulated AECVT scenarios are reported, and the acquisition concept constrains the minimal synthetic-electrode area by signal-to-noise requirements. This is the strongest explicit information-directed design criterion in the accessible curated subset. The provided extract does not document a measured field-level uncertainty calibration, so the result is limited to the claims in the accessible source [Ospina Acero et al., 2022].

#### Sparse combined-electrode acquisition

Qin et al. [2025] propose long-distance combined-electrode sensing with a learning-based step to recover the capacitance representation required for image reconstruction. For eight electrodes, their abstract reports seven rather than 28 acquisition measurements (a 75% reduction), approximately 60% lower dynamic change rate, and maintained reconstructed-image quality in simulations and experiments. This is an acquisition-budget optimization rather than a demonstrated Bayesian information-gain or Fisher-information optimum. Its relevance to rapid online sensing does not, by itself, prove optimally timed measurements of a changing process [Qin et al., 2025].

### 3.3 S2 — Spatiotemporal monitoring optimization

**Unassessed under incomplete coverage.** The curated directly included studies did not establish a specifically optimized temporal sampling calendar, variable-rate time stepping, longitudinal sensor scheduling policy, or formally optimized spatiotemporal placement strategy for changing ECT processes. Faster acquisition and sequential/adaptive electrode selection are related but not synonymous with optimal *temporal* experimental design. This must be treated as insufficiently assessed, not evidence that no ECT literature addresses S2. The missing search-depth and chase records particularly constrain this branch [Qin et al., 2025; Ospina Acero et al., 2022].

### 3.4 S3 — Configurations under physical deployment constraints

#### Electrode-density and positioning trade-offs

Liu et al. [2022] compare concentric annulus sensors with 12 external electrodes and 4, 6 or 8 internal electrodes, including external-opposite-internal and external-opposite excitation. In reported simulation and experimental comparison, a 12+4 design under a specified reconstruction/excitation regime performs favorably; simply increasing electrode count is not universally beneficial. This is a physically constrained sensor-design search, not a global optimum demonstrated across all geometries [Liu et al., 2022].

Wanta et al. [2026] demonstrate a 32-electrode arrangement with high-SNR electronics and machine-learning reconstruction, evaluating spatial resolution using modulation transfer function (MTF) experiments. Increased electrode count can improve spatial sampling, but smaller electrode area weakens capacitance and introduces SNR and imaging-rate constraints. Their work provides instrument-level constraint evidence, although it does not solve a formal information-theoretic electrode-selection objective, and the effects of reconstruction and geometry cannot be isolated from the abstract alone [Wanta et al., 2026].

#### Mechanical reconfiguration and rotation

Liu and Yang [2022] explore a three-electrode robotic-hand design where mechanical rotation creates multiple capacitance perspectives; simulations measure image error and correlation. They report that adding rotations need not improve reconstruction quality monotonically. In a subsequent journal article, they vary sensor geometry, rotation count, starting angle and rotation diameter, evaluating permittivity recovery with LBP and Landweber reconstruction [Liu and Yang, 2022; Liu and Yang, 2023]. These studies show a deployment constraint—limited contact geometry—can shift the design variable from simultaneous sensor count to mechanically acquired viewpoints. Physical actuation burden and repeatability were not established by the accessible abstracts.

#### Edge-effect mitigation in hardware

Song et al. [2026] study a capacitive sensor with embedded gap electrodes to reduce edge effects. The abstract describes more uniform sensitivity, reduced output dynamic range, improved image quality and experimental validation. This is geometry-directed acquisition design rather than optimization of post-acquisition image processing; however, parameter sweeps and numerical advantages are not accessible in the abstract [Song et al., 2026].

### 3.5 Cross-cutting findings

Across the included work, design objectives are **not interchangeable**: uncertainty reduction in adaptive selection [Ospina Acero et al., 2022], fewer acquired capacitances [Qin et al., 2025], reconstruction fidelity under internal-electrode/excitation alternatives [Liu et al., 2022], signal-quality versus density [Wanta et al., 2026], rotation cost versus scan diversity [Liu and Yang, 2022; Liu and Yang, 2023], and sensitivity uniformity [Song et al., 2026]. Their endpoints and systems differ, so cross-paper superiority cannot be ranked. In the curated span, the 2022 papers already illustrate both algorithmically adaptive selection and empirically compared hardware layouts; 2025–2026 examples emphasize sparse acquisition, high-density instrument trade-offs and localized field shaping. These observations reflect **this subset**, not counts or trends for the full ECT literature.

The evidence is heterogeneous: simulated-only work supports controlled design comparisons; simulated plus physical measurements offers direct hardware corroboration, but none is automatically rated low or high quality based on test type alone. The E–T–A vectors below generally find **technique transparency** and **assessment adequacy** limited by abstract-only access, not established methodological defects. A notable non-monotonic observation is that more electrodes or more robot rotations do not universally improve quality [Liu et al., 2022; Liu and Yang, 2022]. This is not necessarily contradiction because instrumentation and objective functions differ.

### 3.6 Open challenges

The limited record suggests opportunities—**not established absence claims**—for end-to-end capacitance-measurement design comparing information criteria on equal sensor and hardware budgets; jointly optimizing electrode topology, SNR, acquisition time and actuator burden; evaluating uncertainty calibration against physical experiments; and formally studying policies that choose both electrode configuration and sampling time under evolving flow conditions. Independent full-text inspection and rerunnable index/publisher searches are prerequisites before interpreting these as field-wide research gaps.

### 3.7 Conclusion

Within a manually curated 2022–2026 evidence subset, ECT optimal-design practice includes (i) explicit uncertainty-guided adaptive measurement selection, (ii) reduced-channel combined sensing, and (iii) constrained empirical optimization of electrode geometry, density, excitation, rotation and field uniformity. The third subtopic has multiple measured or simulated examples, while dedicated **spatiotemporal sampling optimization remains unassessed** under this incomplete search. Because the approved retrieval and audit obligations were not fully met, these findings should be used as a qualified evidence map rather than a protocol-complete systematic review.

## 4. Next-search worklist (proposals; no protocol changes authorized)

**Open work**
- Recover source-specific hit-order, screen all retrieved candidates with calibrated clauses, repeat retraction checks via authoritative index/publisher metadata, and complete any triggered one-hop citation chasing.
- Obtain and assess full texts of E01–E07 and review temporal scheduling vs fast reconstruction distinctions.

**Gaps**
- S2: optimized temporal measurement policies are not assessed under incomplete coverage.
- S1: physical uncertainty-calibration validation remains insufficiently documented in the accessible abstracts.

**Terms to try**
- “synthetic electrodes”; “reduced search space”; “long-distance electrode”; “rotation times”; “modulation transfer function”; “dynamic range”.

**Where to look**
- IEEE Transactions on Computational Imaging, Measurement, and Measurement Science and Technology appear in the curated venue set; any additional source or ceiling requires a user-approved protocol amendment.

## 5. Paper table — one DELTA record per included study

| ID | Title / authors | Year / venue | Type; peer review | D | E | L | T | A: key finding | Limitations | E–T–A appraisal (rationale) | Access | Identifier |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E01 | Reduced-Space Relevance Vector Machine for Adaptive Electrical Capacitance Volume Tomography — Daniel Ospina Acero; Qussai M. Marashdeh; Fernando L. Teixeira | 2022; IEEE Transactions on Computational Imaging 8 | journal article; yes (journal) | 3-D adaptive ECVT | simulation | S1 | Reduced adaptive relevance-vector selection of synthetic electrode configurations; QUBO reduction | Sequential configuration selection targets reduced reconstruction uncertainty with fewer capacitance measurements; simulations cover three AECVT scenarios. | Simulation-based; exact uncertainty reduction and physical timing details not accessed. | **Limited / Limited / Limited**. E: three simulated scenarios; T: QUBO and reduced search described, implementation details inaccessible; A: uncertainty outcome claimed without numerical uncertainty intervals in accessible material. Locator: [abstract](https://signalprocessingsociety.org/publications-resources/ieee-transactions-computational-imaging/2023/01/reduced-space-relevance-vector-machine-adaptive-electrical-capacitance-volume-tomography) | ABSTRACT_ONLY | [DOI](https://doi.org/10.1109/TCI.2021.3137149) |
| E02 | A Sparse Measurement Strategy and Efficient Image Reconstruction for Electrical Capacitance Tomography — Kexin Qin; Yong Ye; Mengna Ruan; Lu Y; Lixia Yang (author list from institutional index; IEEE display incomplete) | 2025; 2025 International Applied Computational Electromagnetics Society Symposium (ACES-China) | conference paper; not independently verified | 8-electrode ECT / online detection | simulation+experimental | S1 | Long-distance electrode combined sensing strategy (LCSS) and ML inversion | Reported reduction from 28 to 7 acquired measurements (75%) and approximately 60% lower dynamic change rate with maintained image quality. | IEEE full text blocked by access check; generalization beyond reported 8-electrode scenarios not established. | **Adequate / Limited / Limited**. E: simulation and experiment both reported; T: electrode combination and ML identified, implementation unavailable; A: 28-to-7 ratio explicit, further image-quality metrics inaccessible. Locator: [abstract](https://ieeexplore.ieee.org/document/11333123/) | ABSTRACT_ONLY | [DOI](https://doi.org/10.23919/ACES-China66523.2025.11333123) |
| E03 | Optimization of large scale concentric-annulus electrical capacitance tomography sensor with internal electrodes — Zaixing Liu; Haigang Wang; Wuqiang Yang; Ruihuan Ge | 2022; Measurement 188, 110604 | journal article; yes (journal) | large concentric-annulus ECT vessels | simulation+experimental | S3 | Compare 12 external plus 4/6/8 internal electrodes and EOI versus EO excitation | Reported 12+4 EOI favorable for LBP image quality; adding more internal electrodes was not invariably beneficial; simulations compared with measurements. | Performance depends on reconstruction algorithm, noise level and geometric annulus ratios. | **Adequate / Limited / Limited**. E: numerical plus measurements reported; T: electrode counts/excitation and geometry stated, full method not accessed; A: comparative outcomes stated without extracted complete quantitative tables. Locator: [abstract](https://www.sciencedirect.com/science/article/pii/S0263224121014767) | ABSTRACT_ONLY | [DOI](https://doi.org/10.1016/j.measurement.2021.110604) |
| E04 | Three-electrode ECT sensor with rotation for use with a robot hand — Xiaofei Liu; Wuqiang Yang | 2022; IEEE International Conference on Imaging Systems and Techniques (IST) | conference paper; yes (Manchester repository labels peer-reviewed) | three-finger robotic grasping | simulation | S3 | Rotational three-electrode placement and number of scans | Simulated ECT images possible with three rotating electrodes; increasing the number of rotations did not necessarily improve correlation/error. | Software simulations rather than physical robot acquisition in accessible abstract. | **Adequate / Limited / Limited**. E: simulations match feasibility claim; T: geometry and rotation variable identified, deeper procedures unavailable; A: RE and CC named but their values not accessed. Locator: [abstract](https://research.manchester.ac.uk/en/publications/three-electrode-ect-sensor-with-rotation-for-use-with-a-robot-han/) | ABSTRACT_ONLY | [DOI](https://doi.org/10.1109/IST55454.2022.9827749) |
| E05 | Robot sensing based on electrical capacitance tomography sensor with rotation — Xiaofei Liu; Wuqiang Yang | 2023; Measurement Science and Technology 34(8), 085125 | journal article; yes (Manchester repository labels peer-reviewed) | robot-hand dielectric object sensing | simulation | S3 | Compare three-electrode geometry, rotation counts, start positions and rotation diameters | A rotational three-electrode configuration recovered representative permittivity patterns in simulation. | Performance inferred from simulations; field robustness/real robot deployment not established by accessible abstract. | **Adequate / Limited / Limited**. E: simulations directly evaluate configuration alternatives; T: four design dimensions identified, complete settings inaccessible; A: reconstruction feasibility noted without accessible numeric comparisons. Locator: [abstract](https://research.manchester.ac.uk/en/publications/robot-sensing-based-on-electrical-capacitance-tomography-sensor-w/) | ABSTRACT_ONLY | [DOI](https://doi.org/10.1088/1361-6501/acd56e) |
| E06 | Spatial resolution-enhanced electrical capacitance tomography using 32-electrode sensor and neural network training based on synthetic data — Damian Wanta; Szymon Klimaszewski; Waldemar T. Smolik; Mikhail Ivanenko; Przemysław Wróblewski; Mateusz Midura | 2026; Measurement 258(C), 119300 | journal article; yes (journal) | 32-electrode process ECT | simulation+experimental | S3 | High-density electrode configuration evaluated under SNR, resolution and speed trade-offs | Study reports improved spatial resolution using 32 electrodes and high-SNR electronics; uses MTF to assess resolution and highlights speed/SNR constraints. | Combines sensor-density change with ML reconstruction, complicating causal attribution; not an explicitly solved formal OED objective. | **Adequate / Limited / Limited**. E: simulated and real measurements reported; T: sensor and MTF methods outlined, full configurations not read; A: resolution/SNR trade-off described but full comparisons inaccessible. Locator: [abstract](https://www.sciencedirect.com/science/article/pii/S0263224125026594) | ABSTRACT_ONLY | [DOI](https://doi.org/10.1016/j.measurement.2025.119300) |
| E07 | Design of a gap electrode capacitance array sensor based on capacitive edge effects — Zhen Song; Xuezhen Cheng; Zhenghao Cao; Xu Pan | 2026; Review of Scientific Instruments 97(6), 064701 | journal article; yes (journal) | multiphase-flow ECT | experimental | S3 | Gap-electrode array to mitigate edge effects and improve sensitivity field | Reported improved sensitivity uniformity, reduced measurement dynamic range and better reconstructed images in experiments. | Abstract lacks quantified electrode-layout comparisons and deployment-cost evaluation. | **Adequate / Limited / Limited**. E: experiments claimed in the abstract; T: gap geometry rationale but design/parameter details inaccessible; A: improvements reported qualitatively without full metrics. Locator: [abstract](https://openalex.org/W7163042071) | ABSTRACT_ONLY | [DOI](https://doi.org/10.1063/5.0308784) |

**Review provenance note.** This table is intentionally limited to seven defensibly supported, directly relevant records; it must not be read as the results of a complete eligible literature census. All included citation keys below resolve to a DOI. Author-list completeness for E02 is based on an institutional index, not IEEE Xplore itself. There is no separate in-window `[X]` bibliography because no qualifying full-text-excluded contextual records were verified for tier admission.

## 6. BibTeX (single reference source of truth)

```bibtex
@article{OspinaAcero2022,
  title = {Reduced-Space Relevance Vector Machine for Adaptive Electrical Capacitance Volume Tomography},
  author = {Daniel Ospina Acero and Qussai M. Marashdeh and Fernando L. Teixeira},
  year = {2022},
  journal = {IEEE Transactions on Computational Imaging 8},
  doi = {10.1109/TCI.2021.3137149},
  url = {https://signalprocessingsociety.org/publications-resources/ieee-transactions-computational-imaging/2023/01/reduced-space-relevance-vector-machine-adaptive-electrical-capacitance-volume-tomography},
  keywords = {evidence},
}

@inproceedings{Qin2025,
  title = {A Sparse Measurement Strategy and Efficient Image Reconstruction for Electrical Capacitance Tomography},
  author = {Kexin Qin and Yong Ye and Mengna Ruan and Lu Y and Lixia Yang},
  year = {2025},
  booktitle = {2025 International Applied Computational Electromagnetics Society Symposium (ACES-China)},
  doi = {10.23919/ACES-China66523.2025.11333123},
  url = {https://ieeexplore.ieee.org/document/11333123/},
  keywords = {evidence},
}

@article{LiuEtAl2022,
  title = {Optimization of large scale concentric-annulus electrical capacitance tomography sensor with internal electrodes},
  author = {Zaixing Liu and Haigang Wang and Wuqiang Yang and Ruihuan Ge},
  year = {2022},
  journal = {Measurement 188, 110604},
  doi = {10.1016/j.measurement.2021.110604},
  url = {https://www.sciencedirect.com/science/article/pii/S0263224121014767},
  keywords = {evidence},
}

@inproceedings{LiuYang2022,
  title = {Three-electrode ECT sensor with rotation for use with a robot hand},
  author = {Xiaofei Liu and Wuqiang Yang},
  year = {2022},
  booktitle = {IEEE International Conference on Imaging Systems and Techniques (IST)},
  doi = {10.1109/IST55454.2022.9827749},
  url = {https://research.manchester.ac.uk/en/publications/three-electrode-ect-sensor-with-rotation-for-use-with-a-robot-han/},
  keywords = {evidence},
}

@article{LiuYang2023,
  title = {Robot sensing based on electrical capacitance tomography sensor with rotation},
  author = {Xiaofei Liu and Wuqiang Yang},
  year = {2023},
  journal = {Measurement Science and Technology 34(8), 085125},
  doi = {10.1088/1361-6501/acd56e},
  url = {https://research.manchester.ac.uk/en/publications/robot-sensing-based-on-electrical-capacitance-tomography-sensor-w/},
  keywords = {evidence},
}

@article{WantaEtAl2026,
  title = {Spatial resolution-enhanced electrical capacitance tomography using 32-electrode sensor and neural network training based on synthetic data},
  author = {Damian Wanta and Szymon Klimaszewski and Waldemar T. Smolik and Mikhail Ivanenko and Przemysław Wróblewski and Mateusz Midura},
  year = {2026},
  journal = {Measurement 258(C), 119300},
  doi = {10.1016/j.measurement.2025.119300},
  url = {https://www.sciencedirect.com/science/article/pii/S0263224125026594},
  keywords = {evidence},
}

@article{SongEtAl2026,
  title = {Design of a gap electrode capacitance array sensor based on capacitive edge effects},
  author = {Zhen Song and Xuezhen Cheng and Zhenghao Cao and Xu Pan},
  year = {2026},
  journal = {Review of Scientific Instruments 97(6), 064701},
  doi = {10.1063/5.0308784},
  url = {https://openalex.org/W7163042071},
  keywords = {evidence},
}

```

---
**Integrity notes.** The working state (not a deliverable) is kept separately in `ect_oed_work/state.json`. This review file contains the required public-level provenance and aggregate limitations. The same model performed extraction and consistency checking; no independent scientific evaluation took place.
