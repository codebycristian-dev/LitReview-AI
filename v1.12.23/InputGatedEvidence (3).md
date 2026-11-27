# InputGatedEvidence — Optimal Experimental Design in Electrical Capacitance Tomography (ECT)

**Search-assistance date:** 2026-11-11  
**Engine specification:** LitReviewE v1.12.23  
**Research question:** How are optimal experimental design methods applied to Electrical Capacitance Tomography (ECT) to improve information-driven measurement selection, spatiotemporal monitoring, and the optimization of measurement configurations under physical deployment constraints?

## 1. Protocol

**Completion status: `PROTOCOL_PARTIAL`**  
**Verification: `machine` (structural only); state: `file` (internal working state `.ect_state.json`).**  
**Structural verification:** `machine` (ect_structural_validator v0.1); **source_claim_check:** `partial` (the same model compared included claims with read publisher sections, not independent); **scientific_interpretation_check:** `not_independently_checked`; **semantic_assessment:** `not_run`.

> The validator (ect_structural_validator, v0.1) checked: unique query IDs, four-source coverage-cell structure, 8-query subtopic allocations, known-study disposition reconciliation, required report sections, included study IDs, BibTeX keys, and evidence annotations. The model recomputed from the state the structure, gates, coverage, counts, IDs, tier constraints and Markdown/BibTeX integrity items that the validator did not report. No check covered retrieval, screening judgment, or the factual accuracy of extracted values and claims; the model made those judgments and no independent reviewer checked them.

The attached skill was executed as a **bounded mapping review**, not a comprehensive systematic review, meta-analysis, or formal risk-of-bias assessment. This document is a partial output because mandatory index and publisher access could not be completed. **No negative finding means that the wider ECT literature contains no such work.** Dates before 2022 appear only as tagged historical anchors.

### Approved settings

- **Phase 0 approval:** 2026-11-11; profile `standard`; English; 2022–2026 inclusive (through search date); journal articles, conferences, preprints, reviews and technical reports.
- **Frozen S1:** Information-driven measurement selection.
- **Frozen S2:** Spatiotemporal monitoring.
- **Frozen S3:** Optimization of measurement configurations under physical deployment constraints.
- **Method families:** Derived from inspected ECT evidence. No preapproved method families or additional context cells.
- `taxonomy_mode=landscape`; no explicit exclusions; `max_papers` uncapped; `anchors_per_leaf=2`; `context_per_branch=3`; `citation_chasing=conditional` (one backward/forward round per triggered subtopic).
- `bounded_limits.max_fraction=0.10` (unresolved-eligibility operational tolerance, **not** evidence validity); `per_query_stop=20` consecutive screened no-yield results per query/seed (an operational depth limit, **not** literature saturation).
- Query ceilings: **S1: 4 coverage + 2 narrowed + 2 contingency = 8; S2: 8; S3: 8**, altogether 24 distinct planned searches. The source/context coverage obligation is separate from these ceilings; no budget extension was approved or performed.

### Source reachability and declared retrieval observability

| Approved class | Source | Approved route | Declared level | Observed execution result |
|---|---|---|---|---|
| I | OpenAlex | Domain-restricted web search | `none` | Source work search not accessible; OpenAlex web app required JavaScript and API request failed. All three mandatory class-I coverage cells **incomplete**. |
| P | IEEE Xplore | Domain-restricted web search | `none` | Publisher records redirected to a bot/JavaScript challenge; no directly screenable IEEE index result for planned queries. Three mandatory cells **incomplete**. |
| P | MDPI | Domain-restricted web search | `none` | Multiple ECT article pages and full-text sections accessible. Executed in all S1–S3. |
| G | University of Manchester Research Explorer | Domain-restricted web search | `none` | Historical ECT sensor-design repository record accessible; no claim of in-window zero yield. Executed in all S1–S3. |

`none` describes query-result **ordering and counts**, not whether a specific known article can be read. The web layer returned aggregated/batched summaries, not one auditable source-native ordered hit list per query. Even when specific MDPI articles could be read, the result totals and attribution to individual searches remain **not observable (declared none)**. Retrying the same query in a different search route did not supply OpenAlex/IEEE source-native content. A separately surfaced out-of-plan publisher article is not counted as approved source coverage or silently incorporated as evidence.

### Gates and assurance

| Gate | Outcome | Recorded basis |
|---|---|---|
| G0: protocol | **PASS** | User explicitly approved question, source classes/instances, limits and defaults. |
| G1: retrieval | **FAIL** | OpenAlex and IEEE Xplore source cells inaccessible; triggered forward citation lists incompletely retrieved. |
| G2: screening | **PASS (bounded observable subset)** | Each *individually recorded* candidate has a final compatible disposition; global hit reconciliation and bounded-limits ratio are `undefined_by_environment`. |
| G3: extraction | **PASS (included subset)** | Three included studies have one DELTA record each and descriptive E–T–A judgments. |
| G4: synthesis | **PASS (qualified)** | Narrative limited to retrieved evidence, with an explicit non-drawn review and historical-only anchors. |
| G5: delivery | **PARTIAL** | Mandatory G1 obligations remain, even though the report/state are structurally consistent. |

**Unmet obligations** (effort and bounded items are different; all status-bearing items are retained):

1. **[effort]** OpenAlex class-I records were not reachable through the approved route; mandatory S1/S2/S3 cells were attempted but cannot be certified as executed *at source*.
2. **[effort]** IEEE Xplore source records were blocked by anti-bot/JavaScript gate; mandatory S1/S2/S3 cells were attempted but not completed as publisher retrieval.
3. **[effort]** The triggered one-round forward citation-chasing lists were not obtained for the included seeds through the approved routes.
4. **[bounded]** Declared `none` result observability prevents per-query hit-order/count and global hit-denominator accounting (`undefined_by_environment`).
5. **[bounded]** All S1–S3 stops are `stop_not_certifiable (unobservable)` after use of the approved narrowed and contingency margins, **not** heuristic saturation or evidence adequacy.
6. **[bounded]** Retraction status for the two historical anchors could not be independently established by an accessible publisher/index retraction field; both remain `unchecked` rather than assumed clear.

**Recorded limits** (do not independently determine the status): searches have nonreproducible live ranking; eligibility screening is single-model after a six-record calibration and reassessment; reviewer independence, forward citation lists and bibliometric source-impact checks are absent; available review evidence describes mostly pre-2022 techniques; signal-processing/mode studies are **engineering acquisition design**, not formal Bayesian/D-/A-/E-optimal design; no study is inferred to demonstrate a criterion it did not report. The 2023 study's raw data are available only by request (commercial restriction). No paper cap or source-diversity threshold was binding in the approved `standard` profile.

**Source distribution of included papers:** MDPI: **3/3 (100%)**. This is a **diagnostic concentration** and does not prove absence in IEEE, IOP, Elsevier or other publishers.

### Exact executed-query provenance

The following are the **24 distinct planned web-search submissions** on 2026-11-11, plus later retries of unchanged strings (retries do not count as additional distinct queries). Mandatory queries were *submitted*, but OpenAlex/IEEE source-side execution could not be verified. The tool batched results across queries: candidate attribution, returned order, per-query counts and yield status are not observable. All stop reasons in this table therefore read `not observable`; subtopic-level stopping is listed separately.

| ID | Exact query string | Subtopic | Source | Role | Date | Route | Screened | Observable unscreened | Stop reason |
|---|---|---|---|---|---|---|---|---|---|
| S1-Q01 | `site:openalex.org/works "electrical capacitance tomography" "measurement selection" 2023 2024 2025` | S1 | OpenAlex | coverage | 2026-11-11 | web search | not observable (declared none) | not observable (declared none) | not observable |
| S1-Q02 | `site:ieeexplore.ieee.org "electrical capacitance tomography" "measurement" "selection" 2022 2025` | S1 | IEEE Xplore | coverage | 2026-11-11 | web search | not observable (declared none) | not observable (declared none) | not observable |
| S1-Q03 | `site:mdpi.com "electrical capacitance tomography" "measurement" "optimization" 2023 2025` | S1 | MDPI | coverage | 2026-11-11 | web search | not observable (declared none) | not observable (declared none) | not observable |
| S1-Q04 | `site:research.manchester.ac.uk "electrical capacitance tomography" "measurement" "optimal"` | S1 | Manchester Research Explorer | coverage | 2026-11-11 | web search | not observable (declared none) | not observable (declared none) | not observable |
| S1-Q05 | `site:mdpi.com "electrical capacitance tomography" "excitation" "electrode" "optimization" 2024 2025` | S1 | MDPI | narrowed | 2026-11-11 | web search | not observable (declared none) | not observable (declared none) | not observable |
| S1-Q06 | `site:ieeexplore.ieee.org "electrical capacitance tomography" "adaptive measurement" "electrodes" 2024` | S1 | IEEE Xplore | narrowed | 2026-11-11 | web search | not observable (declared none) | not observable (declared none) | not observable |
| S1-Q07 | `site:mdpi.com "electrical capacitance tomography" "sensitivity" "measurement" "pattern" 2023 2025` | S1 | MDPI | contingency | 2026-11-11 | web search | not observable (declared none) | not observable (declared none) | not observable |
| S1-Q08 | `site:ieeexplore.ieee.org "electrical capacitance tomography" "fisher information" "optimal"` | S1 | IEEE Xplore | contingency | 2026-11-11 | web search | not observable (declared none) | not observable (declared none) | not observable |
| S2-Q01 | `site:openalex.org/works "electrical capacitance tomography" "dynamic" "monitoring" 2024` | S2 | OpenAlex | coverage | 2026-11-11 | web search | not observable (declared none) | not observable (declared none) | not observable |
| S2-Q02 | `site:ieeexplore.ieee.org "electrical capacitance tomography" "dynamic" "monitoring" 2022 2025` | S2 | IEEE Xplore | coverage | 2026-11-11 | web search | not observable (declared none) | not observable (declared none) | not observable |
| S2-Q03 | `site:mdpi.com "electrical capacitance tomography" "dynamic" "monitoring" 2023 2024 2025` | S2 | MDPI | coverage | 2026-11-11 | web search | not observable (declared none) | not observable (declared none) | not observable |
| S2-Q04 | `site:research.manchester.ac.uk "electrical capacitance tomography" "dynamic" "monitoring"` | S2 | Manchester Research Explorer | coverage | 2026-11-11 | web search | not observable (declared none) | not observable (declared none) | not observable |
| S2-Q05 | `site:mdpi.com "electrical capacitance tomography" "temporal" "dynamic" "flow" 2023 2025` | S2 | MDPI | narrowed | 2026-11-11 | web search | not observable (declared none) | not observable (declared none) | not observable |
| S2-Q06 | `site:ieeexplore.ieee.org "electrical capacitance tomography" "dual-plane" "velocity" 2024` | S2 | IEEE Xplore | narrowed | 2026-11-11 | web search | not observable (declared none) | not observable (declared none) | not observable |
| S2-Q07 | `site:mdpi.com "electrical capacitance volume tomography" "velocity" "monitoring" 2024 2025` | S2 | MDPI | contingency | 2026-11-11 | web search | not observable (declared none) | not observable (declared none) | not observable |
| S2-Q08 | `site:ieeexplore.ieee.org "electrical capacitance tomography" "spatiotemporal" "2024"` | S2 | IEEE Xplore | contingency | 2026-11-11 | web search | not observable (declared none) | not observable (declared none) | not observable |
| S3-Q01 | `site:openalex.org/works "electrical capacitance tomography" "electrode design" optimization 2024` | S3 | OpenAlex | coverage | 2026-11-11 | web search | not observable (declared none) | not observable (declared none) | not observable |
| S3-Q02 | `site:ieeexplore.ieee.org "electrical capacitance tomography" "electrode" "configuration" optimization` | S3 | IEEE Xplore | coverage | 2026-11-11 | web search | not observable (declared none) | not observable (declared none) | not observable |
| S3-Q03 | `site:mdpi.com "electrical capacitance tomography" "sensor design" "optimization" 2023 2025` | S3 | MDPI | coverage | 2026-11-11 | web search | not observable (declared none) | not observable (declared none) | not observable |
| S3-Q04 | `site:research.manchester.ac.uk "electrical capacitance tomography" "sensor design" "electrodes"` | S3 | Manchester Research Explorer | coverage | 2026-11-11 | web search | not observable (declared none) | not observable (declared none) | not observable |
| S3-Q05 | `site:mdpi.com "electrical capacitance tomography" "electrode geometry" "design" 2022 2025` | S3 | MDPI | narrowed | 2026-11-11 | web search | not observable (declared none) | not observable (declared none) | not observable |
| S3-Q06 | `site:ieeexplore.ieee.org "electrical capacitance tomography" "electrode arrangement" "optimal" 2025` | S3 | IEEE Xplore | narrowed | 2026-11-11 | web search | not observable (declared none) | not observable (declared none) | not observable |
| S3-Q07 | `site:mdpi.com "electrical capacitance tomography" "electrode" "spacing" "optimization" 2023` | S3 | MDPI | contingency | 2026-11-11 | web search | not observable (declared none) | not observable (declared none) | not observable |
| S3-Q08 | `site:ieeexplore.ieee.org "electrical capacitance tomography" "electrode number" "optimizing" 2025` | S3 | IEEE Xplore | contingency | 2026-11-11 | web search | not observable (declared none) | not observable (declared none) | not observable |

**Query-stopping audit:** S1 = 8/8, S2 = 8/8, S3 = 8/8; two narrowed and two contingency searches each (12 narrowed/contingency across the full review); no third contingency query or exceeded ceiling. All three subtopics: `stop_not_certifiable (unobservable)`; not two observed consecutive zero-yield results. Source/context cells requested: 12; source-access incomplete: 6 (three OpenAlex and three IEEE). Observably countable per-query no-yield stops: **not available**; `no_yield_limit` stops cannot be asserted. Per-query screened/unscreened totals: **not observable (declared none)**. No per-query absence or zero-yield inference is made. The retry submissions did not produce a new auditable source-result list.

### Conditional citation chasing

Triggers were evaluated once against the observed inspected titles, abstracts and sections, **not** against assumed exhaustive retrieval. They were true for each subtopic because the in-scope terminology was fragmented: S1 `cross-plane acquisition` versus `channel deactivation` [Rasel, 2022, §7]; S2 `velocity profiling` versus `flow velocimetry` [Rasel, 2022, §8]; S3 `adaptive ECVT` versus `synthetic electrode scanning` [Rasel, 2022, §6]. Those technical alternatives are not represented together in the exact approved queries. There is no extra low-yield or uncovered-family claim.

| Seed | Subtopic(s) | One backward round | One forward round | Outcome |
|---|---|---|---|---|
| ECT-001 [Rasel, 2022] | S1, S2, S3 | Read publisher references (including refs 50–59, 65–66); screened identifiable in-window velocity/reconstruction records as out-of-scope for *experiment selection*. | Attempted OpenAlex citing-list and restricted web source routes; no source-native citing list accessible. | `triggered but incomplete` |
| ECT-002 [Wanta, 2022] | S1, S3 | Inspected publisher references; historical sources kept separate. | No usable list from approved index. | `triggered but incomplete` |
| ECT-003 [Ramakrishnan, 2023] | S1, S3 | Inspected publisher references and deduplicated the already observed Rasel/Wanta works. | No usable list from approved index. | `triggered but incomplete` |

Chase hit order and unobserved references are **not observable** under the approved source-route declarations. The forward failure is not treated as a zero-yield chase, nor is backward reference-list inspection a claim of exhaustive chasing.

### Observed screening/accounting

| Accounting field | Observed value / boundary |
|---|---|
| Retrieved hits (complete pool) | `undefined_by_environment` |
| Duplicate hits merged (complete pool) | `undefined_by_environment` (known duplicate sightings linked to existing study IDs, not counted as exhaustive) |
| Unique studies identified in complete pool | `undefined_by_environment` |
| Observably source-returned studies left unscreened | `undefined_by_environment` |
| **Individually catalogued, title/abstract screened unique candidates** | **10** (the known subset only) |
| Stage-1 exclusions in catalogued set | **7** (direct-question mismatch; includes 2 backward-chase studies) |
| Advanced to stage 2 | **3** |
| Stage-2 exclusions | **0** within individually catalogued set |
| Unresolved in catalogued set | **0 documented; unobserved pool cannot be assessed** |
| Eligible before cap | **3** |
| Eligible but not selected by cap | **0** (no cap) |
| Included studies | **3** |

**Local subset reconciliation** (not a global search-count equation): 10 documented screened = 7 stage-1 exclusions + 3 advanced; 3 advanced = 0 stage-2 exclusions + 0 documented unresolved + 3 included; 3 eligible = 3 included + 0 capped-out. The global hit/duplicate/unique equations are **not applicable**, not falsely populated from isolated search snippets.

`bounded_limits` approved tolerance = **0.10**. The screened-unique denominator and unresolved ratio over the *source-observable retrieved pool* are **`undefined_by_environment`**; the operational tolerance is **not assessable**, **not demonstrated compliant**. No individually tracked case remains unresolved, but the missed mandatory sources could materially affect **all S1/S2/S3 branches**, especially claims about formal information criteria and adaptive monitoring. These missing source-side studies have no invented study IDs or dispositions. Accessible full text was attempted for each positive candidate; the 2022/2023 selected studies have publisher HTML full text. For selected studies, publisher pages were checked for retraction notices and none was observed; this is not an independent Crossref retraction audit.

## 2. Taxonomy tree

`[E]` is an eligible in-window paper; `[A]` is historical context only, not eligible evidence for 2022–2026. Classification labels are **functional observations**, not asserted formal OED families. In particular, selecting/benchmarking measurement **modes** is weaker than optimizing measurement **subsets** against an information objective.

```text
OED-related acquisition design in Electrical Capacitance Tomography (ECT)
├── Information-driven measurement selection
│   ├── Excitation and signal-representation choices
│   │   ├── Complex capacitance from pulse excitation [Wanta 2022][E]{sim}
│   │   └── Time-domain single-pulse estimation [Ramakrishnan 2023][E]{sim+testbed}
│   └── Cross-plane channel selection (historical context) — not assessed (incomplete coverage)
│       └── Distance-based cross-plane pruning [Rasel 2019][A] — not assessed (incomplete coverage)
├── Spatiotemporal monitoring — included studies not drawn (see note)
└── Optimization of measurement configurations under physical deployment constraints
    ├── Noise-aware acquisition parameterization
    │   ├── Sampling/filter-window tradeoffs [Ramakrishnan 2023][E]{sim+testbed}
    │   └── Pulse-driven complex-admittance sensing [Wanta 2022][E]{sim}
    └── Geometry-constrained electrode arrangements (historical context) — not assessed (incomplete coverage)
        ├── Electrode size, shielding and practical layout [Yang 2010][A] — not assessed (incomplete coverage)
        └── Separation-limited cross-plane channels [Rasel 2019][A] — not assessed (incomplete coverage)
```

**Synonyms mapping:** `electrical capacitance volume tomography` = `ECVT` (volumetric ECT); `adaptive ECVT` = `AECVT`; `channel pruning` = omission/deactivation of specified inter-electrode measurements; `single-pulse time-domain` = impulse-response-based capacitance estimation rather than instantaneous spatial selection.

**Included but not drawn — not applicable:** [Rasel 2022] (narrative review, no original E-field validation classification). **Not reported/not accessed:** None among included papers. The S2 branch retains the included review in the paper table and narrative but has no drawable in-window primary OED experiment in the observed set; it must **not** be presented as a proven research void.

## 3. Literature review

### Context

ECT seeks to infer spatial permittivity changes from inter-electrode capacitance measurements. Sensor geometry, excitation protocol, selected channel pairs, noise and dynamics determine the informational content available to the inverse model. The inspected in-window papers distinguish (a) **physical acquisition design** and (b) downstream **image reconstruction optimization**. The latter is *not* automatically optimal experimental design. [Rasel, 2022, §§2, 6–8; Wanta, 2022, §2; Ramakrishnan, 2023, §§2–3].

The clearest observation-selection lineage found in the in-window **review** originates before 2022: cross-plane ECVT acquisitions can be reduced when widely separated layers produce weak, highly correlated capacitance signals, while axial resolution and electrode height alter the benefit of retaining more channels [Rasel, 2022, §7; Rasel et al., 2019]. The 2019 study is an **anchor**, not 2022–2026 direct experimental evidence. Historical adaptive ECVT groups physical segments into synthetic electrodes to increase usable measurement diversity without arbitrarily shrinking effective electrode area below an SNR-acceptable size [Rasel, 2022, §6].

### Information-driven measurement selection

#### Excitation and signal-representation choices

Wanta et al. [2022] study pulse excitation to estimate **real and imaginary complex capacitance** from sampled integrator responses. Their numerical tests, circuit analysis and field simulations concern **which physical information one excitation can recover**, rather than a Bayesian information-gain objective or optimization of a subset of electrode pairs. Under the simulated measurement range, the authors report better capacitance linearity than conductance linearity and use complex-valued inversion to reconstruct permittivity and conductivity. The study is in scope as **acquisition-protocol engineering**, not as demonstrated formal OED [Wanta, 2022, §§2.3–2.5, 3–4].

Ramakrishnan et al. [2023] propose a **time-domain single-pulse** acquisition chain, deriving inter-electrode capacitance from sampled voltages with an explicit circuit model. The reported tests cover a 15-electrode open curved prototype (105 distinct pairs), synthetic signals, and physical mineral-oil/water experiments. In the simulations, a noise-dependent Savitzky–Golay filter-length choice trades residual noise against signal distortion; at SNR = 45 dB their maximum capacitance error changes from **8.2%** without filtering to **2.1%** at the reported 50-sample filter setting, rising again for excessive smoothing. This is a tangible *measurement-processing design choice* but not optimized electrode-pair selection [Ramakrishnan, 2023, §§2.3, 3.5, 3.7].

#### Cross-plane channel selection (historical context)

Rasel et al. [2022, §7] synthesize earlier methods for omitting long-axial-distance cross-plane pairs in ECVT, limiting low-SNR, highly correlated inputs and computational burden. Their discussion states that the preferred separation cutoff depends on electrode axial height and axial resolution. This is a physical, testable *selection rule* supplied in a 2022 review and illustrated from **pre-window** studies; it must not be misattributed as a newly validated 2022 optimization result [Rasel et al., 2019]. The approved coverage did not provide a newly inspected primary 2022–2026 pair-selection study.

### Spatiotemporal monitoring

#### Included review not drawable as primary evidence

Rasel et al. [2022, §8] discuss ECVT-based velocimetry (cross-correlation and sensitivity-gradient methods), tracking evolving multiphase-flow patterns and obtaining profiles from temporally separated capacitance observations. Their review describes the measurement dimension and the need to combine spatial sensitivities with changing flow signals; however, the cited underlying experiments largely predate the window. **Monitoring a process over time is not equivalent to optimizing when or where to take measurements**. The observed set does not substantiate an in-window temporal-sampling OED policy, closed-loop measurement scheduler, or objective-based spatiotemporal sensor placement. That statement is restricted to the accessible, source-concentrated sample.

### Optimization of measurement configurations under physical deployment constraints

#### Noise-aware acquisition parameterization

Wanta et al. [2022, §4] explicitly discuss a tradeoff in choosing **pulse excitation** instead of sinusoidal schemes: acquiring complex admittance information from response samples is feasible in their model, but measurement uncertainty differs substantially between capacitance and conductance and is affected by coupling. It is a feasibility assessment under physical measurement constraints, not a general solution to constrained OED.

Ramakrishnan et al. [2023, §§3.5–3.7] analyze the impact of noise, sampling/denoising parameters, unknown stray capacitance to ground, lead-wire parasitic coupling and electrode separation. In the physical prototype the authors report a total relative capacitance difference against their FEM reference of **7.22% for oil** and **22.49% for water**; they observe smaller SNR for more distant electrode pairs (below 20 dB in some cases) than for nearby pairs (above 55 dB). These are configuration-relevant *constraints*; the paper does not claim a globally optimized geometry or information-maximizing excitation pattern.

#### Geometry-constrained electrode arrangements (historical context)

Yang [2010] identifies electrode number and length, vessel-wall thickness, grounded screens, driven guard electrodes, temperature/pressure, and diameter as sensor-design factors. Rasel et al. [2019] directly analyze the cross-plane selection tradeoff. Both are tagged historical anchors, excluded from the claims concerning progress specifically in 2022–2026. The full publisher record of Rasel 2019 was restricted, so its abstract and the verified 2022 review are the only sources used for its contextual description.

### Cross-cutting findings

**Convergence:** the sources emphasize that longer-range or more numerous measurement pairs do not automatically yield independent, high-SNR information; the value of a channel depends on electrode geometry, capacitance magnitude, noise and target region [Rasel, 2022, §§6–7; Ramakrishnan, 2023, §3.7]. **Tradeoff:** pulse-domain and filtering choices can recover useful signal information efficiently but do not themselves establish a statistically optimal observation policy [Wanta, 2022, §4; Ramakrishnan, 2023, §3.5]. **Contradictions:** none could be assessed at the level of comparable formal OED objectives and matched deployments: the retrieved designs answer different instrument questions. This is **not** evidence of literature-wide agreement.

**Strength of evidence:** Ramakrishnan 2023 provides numerical plus prototype evidence for a particular acquisition approach, with constrained materials and proprietary raw data; Wanta 2022 provides detailed analytical/numerical feasibility under assumed parameters; Rasel 2022 is a narrative synthesis with no independent primary experimental estimate. Their E–T–A judgments below concern **their own study claims**, not an independent verification of OED effectiveness across ECT.

### Open challenges

1. Evaluate electrode-pair or excitation-pattern selection using explicitly specified information objectives (e.g. information-matrix conditioning or posterior uncertainty) **in ECT itself** and compare against matched acquisition costs; these are **research proposals**, not methods established by the included papers.
2. Validate a spatiotemporal *sampling design*—rather than solely a reconstruction algorithm—against physical flow dynamics, frame-rate and latency constraints.
3. Jointly account for weak distant-channel SNR, electrode geometry, parasitic capacitance, scan rate and deployment safety in reproducible hardware experiments.
4. Resolve index/publisher access gaps and enlarge publisher diversity before drawing conclusions about 2022–2026 methodological prevalence.

### Conclusion

In the **observed and protocol-partial set**, recent ECT literature provides practical acquisition-design ingredients: pulse excitation, time-domain estimation, noise-aware filter setting, and synthesis of geometric/channel-selection tradeoffs. A robust **formal information-driven OED framework** and prospective **spatiotemporal acquisition scheduling** were **not established by the included primary studies**. That bounded finding **does not claim that such methods do not exist**; source inaccessibility and incomplete forward chasing prevent that conclusion.

## 4. Next-search worklist

**Open work**
- Retrieve source-native OpenAlex work records and IEEE publisher metadata for the three frozen subtopics; recover cited-by lists for seeds ECT-001, ECT-002 and ECT-003, then rescreen any new in-window works under an approved protocol revision.

**Gaps**
- S2: in-window primary ECT spatiotemporal *measurement design* rather than only flow reconstruction remains **unassessed**.
- S1/S3: recent experimental cross-plane/synthetic-electrode **choice rules** remain **unassessed** outside the accessible publisher set.

**Terms to try**
- `cross-plane acquisition`; `synthetic electrodes`; `adaptive ECVT`; `flow velocimetry`; `coupling capacitance`; `time-series voltages`; `single-pulse excitation`; `sensitivity gradient`.

**Where to look**
- IEEE Sensors Journal and IEEE Transactions on Instrumentation and Measurement, which recur in the included 2022 review's citations; expand access only after a protocol amendment.

## 5. DELTA paper table

The E–T–A appraisal is descriptive and **non-exclusionary**. `Not applicable` for the review's original validation-design tag means it is not plotted as an `[E]` leaf, **not** that the study is excluded. `Limited` does not imply invalidity. The locators and accessible citations are part of the factual basis, but the checking was performed by the same model.

| ID | Title | Authors | Year | Venue | Type | Peer review | D (domain) | E (design) | L (lens) | T (technique) | A (key finding and metrics) | Limitations | E–T–A appraisal with rationale | Access | Identifier |
|---|---|---|---:|---|---|---|---|---|---|---|---|---|---|---|---|
| ECT-001 | Review of Selected Advances in Electrical Capacitance Volume Tomography for Multiphase Flow Monitoring | R. K. Rasel; S. M. Chowdhury; Q. M. Marashdeh; F. L. Teixeira | 2022 | *Energies* 15(14):5285 | Review | Peer-reviewed journal | ECVT/ECT multiphase flow | Not applicable (narrative review) | S1 channel configurations; S2 flow monitoring; S3 geometry/SNR | Narrative synthesis of AECVT, cross-plane pruning and flow-velocity sensing | Describes reduced distant-channel sets under SNR/axial-resolution tradeoffs; cites earlier experimental/simulation studies [§§6–8] | Secondary, mixed-year evidence; not systematic search or original OED trial | **E Limited:** synthesis supports historical overview, not new comparative OED effect [§§6–8]; **T Not reported:** no systematic search/selection procedure in inspected review [§1/§9]; **A Limited:** primarily illustrative method comparisons [§§6–8] | FULL_TEXT | [doi:10.3390/en15145285](https://doi.org/10.3390/en15145285) |
| ECT-002 | Numerical Evaluation of Complex Capacitance Measurement Using Pulse Excitation in Electrical Capacitance Tomography | D. Wanta; O. Makowiecka; W. T. Smolik; J. Kryszyn; G. Domański; M. Midura; P. Wróblewski | 2022 | *Electronics* 11(12):1864 | Journal article | Peer-reviewed journal | Complex ECT/ECT-like dielectric imaging | Simulation | S1 excitation protocol; S3 measurement feasibility | Pulse/sampled-integrator complex admittance estimation; field and circuit simulations | Numerical feasibility of real/imaginary component estimation and imaging; capacitance/conductance relative uncertainties reported [§3] | Simulation/model validation only for intended hardware; not optimal pair subset/scheduling | **E Adequate:** numerical feasibility fits stated claim [§3]; **T Adequate:** equations, assumptions, signal parameters reported [§§2–3]; **A Limited:** no independent physical-system scan-speed benchmark [§4] | FULL_TEXT | [doi:10.3390/electronics11121864](https://doi.org/10.3390/electronics11121864) |
| ECT-003 | Capacitance Estimation for Electrical Capacitance Tomography Sensors Using Digital Processing of Time-Domain Voltage Response to Single-Pulse Excitation | P. K. Ramakrishnan; T. Westwood; T. M. Gouveia; M. Taani; K. de Jager; K. Murdoch; A. A. Orlov; M. S. Ozhgibesov; T. V. Propodalina; N. Wojtowicz | 2023 | *Electronics* 12(15):3242 | Journal article | Peer-reviewed journal | Planar/open-geometry ECT prototype | Simulation + testbed | S1 signal acquisition; S3 noise/geometry | Per-electrode pulse multiplexing, time-series inversion, window/filter selection | Error 8.2%→2.1% at SNR 45 dB in stated filter comparison; physical FEM discrepancy oil 7.22%, water 22.49% [§§3.5,3.7] | Limited material/geometry tests, commercial raw data unavailable, not explicit information-optimal electrode selection | **E Adequate:** simulations and prototype support feasibility [§3]; **T Limited:** detailed methods but raw dataset restricted [Data Availability]; **A Limited:** two experimental materials, simulation/reference mismatch [§3.7] | FULL_TEXT | [doi:10.3390/electronics12153242](https://doi.org/10.3390/electronics12153242) |

## 6. BibTeX

Each cited work has exactly one canonical entry and a tier `keywords={evidence|anchor}`. The 2019 and 2010 anchors do **not** count as in-window evidence. Other works mentioned as stage-1 screening candidates are deliberately absent from this bibliography.

```bibtex
@article{Rasel2022,
  title = {Review of Selected Advances in Electrical Capacitance Volume Tomography for Multiphase Flow Monitoring},
  author = {Rasel, Rafiul K. and Chowdhury, Shah M. and Marashdeh, Qussai M. and Teixeira, Fernando L.},
  year = {2022}, journal = {Energies}, volume = {15}, number = {14}, pages = {5285},
  doi = {10.3390/en15145285}, url = {https://www.mdpi.com/1996-1073/15/14/5285},
  keywords = {evidence}
}
@article{Wanta2022,
  title = {Numerical Evaluation of Complex Capacitance Measurement Using Pulse Excitation in Electrical Capacitance Tomography},
  author = {Wanta, Damian and Makowiecka, Oliwia and Smolik, Waldemar T. and Kryszyn, Jacek and Domański, Grzegorz and Midura, Mateusz and Wróblewski, Przemysław},
  year = {2022}, journal = {Electronics}, volume = {11}, number = {12}, pages = {1864},
  doi = {10.3390/electronics11121864}, url = {https://www.mdpi.com/2079-9292/11/12/1864},
  keywords = {evidence}
}
@article{Ramakrishnan2023,
  title = {Capacitance Estimation for Electrical Capacitance Tomography Sensors Using Digital Processing of Time-Domain Voltage Response to Single-Pulse Excitation},
  author = {Ramakrishnan, Praveen Kalarickel and Westwood, Timothy and Gouveia, Tomé Magalhães and Taani, Mahdi and de Jager, Kylie and Murdoch, Kenny and Orlov, Andrey A. and Ozhgibesov, Mikhail S. and Propodalina, Tatiana V. and Wojtowicz, Natalia},
  year = {2023}, journal = {Electronics}, volume = {12}, number = {15}, pages = {3242},
  doi = {10.3390/electronics12153242}, url = {https://www.mdpi.com/2079-9292/12/15/3242},
  keywords = {evidence}
}
@article{Yang2010,
  title = {Design of Electrical Capacitance Tomography Sensors},
  author = {Yang, Wuqiang}, year = {2010},
  journal = {Measurement Science and Technology}, volume = {21}, number = {4}, pages = {042001},
  doi = {10.1088/0957-0233/21/4/042001},
  url = {https://research.manchester.ac.uk/en/publications/design-of-electrical-capacitance-tomography-sensors/},
  keywords = {anchor}
}
@article{Rasel2019,
  title = {Cross-Plane Acquisitions in Electrical Capacitance Volume Tomography},
  author = {Rasel, Rafiul K. and Sines, Joshua N. and Marashdeh, Qussai and Teixeira, Fernando L.},
  year = {2019}, journal = {IEEE Sensors Journal}, volume = {19}, number = {19}, pages = {8767--8774},
  doi = {10.1109/JSEN.2019.2923123}, url = {https://doi.org/10.1109/JSEN.2019.2923123},
  keywords = {anchor}
}
```

**Audit boundary:** The live retrieval was executed only where tools exposed accessible records. This report does not claim independently verified record-level coverage, a full OpenAlex search, an IEEE Xplore session, complete forward chasing, a formal ECT-OED effect estimate, or any unperformed numerical check. Repeating these queries later can produce different results.
