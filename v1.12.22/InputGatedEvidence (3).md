# Optimal Experimental Design in Electrical Capacitance Tomography: Evidence Map
**Review question:** *How is OED formulated, implemented, and evaluated in ECT?*  
**Search date:** 10 November 2026  |  **Skill:** LitReviewE v1.12.22  |  **Scope:** S1–S3

## 1. Protocol

**Completion status: `PROTOCOL_PARTIAL`**  |  **verification: manual (partial)**  |  **state: file (working `state.json`, not delivered)**  |  **state_valid: not certified**

**Verification-scope disclosure.** No standalone validator script ran. The model assembled and checked the available query inventory, paper IDs, tree tiers, DOI-shaped bibliographic entries and included-paper count against the saved working state. It **could not** recompute complete retrieval/screening counts, per-query stopping counters, eligibility-resolution fractions or all gates. Search interpretation and factual claims were model-assessed from accessible source pages/abstracts, not independently reviewed.

**Protocol approval (G0):** explicitly approved by the user on 2026-11-10. `execution_profile=standard`; English-language journal articles, conference papers, preprints, reviews and technical reports published 2022-01-01 through 2026-11-10; no predefined technique family, no preselected context and no stated exclusion; `taxonomy_mode=landscape`; `citation_chasing=conditional` (one round maximum); `max_papers=none`; `per_query_stop=20` consecutive screened no-yield hits; `bounded_limits=0.10`; `anchors_per_leaf=2`; `context_per_branch=3`.

**Approved level-1 lenses:** S1 — Formulation (design variables, criteria, constraints); S2 — Implementation (optimization and acquisition procedures); S3 — Evaluation (resolution, sensitivity, reconstruction, information, cost, robustness). The method families below are *derived from examined abstracts*, not predefined in G0.

**Sources / classes and actual access routes.** Class I: OpenAlex (source/domain-targeted web search); class P: IEEE Xplore and ScienceDirect (source/domain-targeted web search; publication pages often blocked); class G: University of Manchester Research Explorer (source/domain-targeted web search; one article abstract and metadata successfully opened). Each source was queried for each of S1–S3 at least once, but complete hit-level screening evidence was not retained. None of the source classes was waived.

**Publisher-family distribution among the 10 provisionally included records:** Elsevier 8; IEEE 2 (80%/20%). This is concentrated relative to the default diagnostic of >=3 families and <=60% per family; the `standard` profile does **not** make that diagnostic a binding gate. AIP metadata candidate U01 is **not included**.

### Gate outcomes and obligations

| Gate | Observed result |
|---|---|
| **G0** | PASS: protocol explicitly approved |
| **G1** | FAIL: incomplete per-query hit counters, undetermined citation-chasing evaluation, S2 budget exceeded |
| **G2** | FAIL: unique screened denominator, calibration log and disposition accounting incomplete |
| **G3** | PARTIAL: structured DELTA and E-T-A entries for 10 provisional candidates; missing source access disclosed |
| **G4** | PARTIAL: scoped tree and article citations, but full screening audit unavailable |
| **G5** | DELIVERED WITH PROTOCOL_PARTIAL label |

**Unmet obligations — effort:**

- **G1 hit-level provenance:** a reproducible query-by-query list exists, but most response-level screened/unscreened counts, returned hit order and genuine per-query stopping counters were not captured. Those cells therefore cannot be declared fully executed under §4.2.
- **G1 search stop and approved ceiling:** S1 and S3 have six distinct queries each, S2 has seven, exceeding the approved S2 ceiling of six (one unapproved extra narrow search). No qualifying two-query no-yield saturation observation was demonstrated. This is a deviation, **not** a validated saturation claim.
- **G1 citation chasing:** the §4.6 conditional triggers could not be definitively evaluated against calibrated, per-study search yield; no seed/reference/citing-list chase was executed. Required chasing cannot be ruled out.
- **G2 screening and bounded limits:** the calibration record, deduplicated title/abstract denominator, unique-study disposition log, exclusion-clause tallies and full-stage accounting were not retained. At least one borderline record (U01) remains uncertain; the *total* unresolved count is unknown, so 10% tolerance cannot be tested.
- **Retraction/identifier verification:** systematic retraction checks and bounded retries were not completed for every listed record. Metadata discrepancies for Qin et al. remain open. Included records are provisional until those checks complete.

**Recorded limits (do not imply scientific adequacy):** search-engine preview windows expose only a subset of any database result set; several Elsevier pages returned HTTP 403 and IEEE required JavaScript; publisher abstracts were often accessible only as indexed snippets. All 10 records below were appraised on accessible **abstract-level** evidence, not full-text examination. Independent reviewer, source-claim recheck and SI-01 semantic evaluation were not performed. The study set is a **provisional thematic map**, not an exhaustively screened eligible corpus. Review conclusions are correspondingly qualified.

### Exact executed keyword queries and search provenance

All 19 queries were run through web search, constrained to the named source or its domain (the `Q04` search also used an explicit `site:` operator). The date shown is the actual retrieval date, not the publication date. The same 2026-11-10 date applies to all entries. “Not retained” indicates a missing observed-hit audit, **not zero results**; “response window” does not imply source exhaustion. Some initial index queries were replayed individually to inspect previews; these were not new distinct query terms.

| ID | Subtopic | Source | Exact query | Date | Route | Screened hits | Observable unscreened | Query stop/observation |
|---|---|---|---|---|---|---|---|---|
| Q01 | S1 | OpenAlex | electrical capacitance tomography optimal experimental design Fisher information sensor design 2022 2026 | 2026-11-10 | Web search | Not retained | Unknown | Response window; further results unobserved |
| Q02 | S2 | OpenAlex | electrical capacitance tomography sensor electrode configuration optimization experimental design 2022 2026 | 2026-11-10 | Web search | Not retained | Unknown | Response window; further results unobserved |
| Q03 | S3 | OpenAlex | electrical capacitance tomography optimal measurement selection reconstruction performance evaluation 2022 2026 | 2026-11-10 | Web search | Not retained | Unknown | Response window; further results unobserved |
| Q04 | S1 | IEEE Xplore | site:ieeexplore.ieee.org/document "electrical capacitance tomography" "sensor design" "optimization" 2022 2023 2024 2025 2026 | 2026-11-10 | Web search | 0 previews returned | Unknown | No previews shown (not proven zero source hits) |
| Q05 | S1 | IEEE Xplore | electrical capacitance tomography electrode optimization design 2024 2025 | 2026-11-10 | Web search | Not retained | Unknown | Response window; further results unobserved |
| Q06 | S2 | IEEE Xplore | electrical capacitance tomography sparse measurements electrode excitation selection strategy 2022 2023 2024 2025 | 2026-11-10 | Web search | Not retained | Unknown | Response window; further results unobserved |
| Q07 | S3 | IEEE Xplore | electrical capacitance tomography capacitance selection correlation image reconstruction performance 2024 2025 2026 | 2026-11-10 | Web search | Not retained | Unknown | Response window; further results unobserved |
| Q08 | S1 | ScienceDirect | electrical capacitance tomography sensor electrode geometry optimal design FEM 2023 2024 2025 | 2026-11-10 | Web search | Not retained | Unknown | Response window; further results unobserved |
| Q09 | S2 | ScienceDirect | electrical capacitance tomography electrode rotation measurement optimization acquisition strategy 2023 2024 2025 2026 | 2026-11-10 | Web search | Not retained | Unknown | Response window; further results unobserved |
| Q10 | S3 | ScienceDirect | electrical capacitance tomography image spatial resolution sensitivity selection measurement evaluation 2022 2023 2024 2025 2026 | 2026-11-10 | Web search | Not retained | Unknown | Response window; further results unobserved |
| Q11 | S1 | University of Manchester Research Explorer | electrical capacitance tomography optimal sensor design electrode sensitivity optimization | 2026-11-10 | Web search | Not retained | Unknown | Response window; further results unobserved |
| Q12 | S2 | University of Manchester Research Explorer | electrical capacitance tomography excitation electrode strategies sensor optimization experimental measurement 2022 2023 2024 2025 | 2026-11-10 | Web search | Not retained | Unknown | Response window; further results unobserved |
| Q13 | S3 | University of Manchester Research Explorer | electrical capacitance tomography spatial resolution measurement electrode noise sensitivity evaluation 2022 2023 2024 2025 2026 | 2026-11-10 | Web search | Not retained | Unknown | Response window; further results unobserved |
| Q14 | S1 | OpenAlex | electrical capacitance tomography Fisher information matrix D optimal electrode design 2022 2023 2024 2025 2026 | 2026-11-10 | Web search | Not retained | Unknown | Response window; further results unobserved |
| Q15 | S2 | ScienceDirect | electrical capacitance tomography measurement pair subset selection optimized capacitance 2022 2023 2024 2025 2026 | 2026-11-10 | Web search | Not retained | Unknown | Response window; further results unobserved |
| Q16 | S2 | IEEE Xplore | electrical capacitance tomography combined electrode measurement configuration sparse pattern acquisition 2025 2026 | 2026-11-10 | Web search | Not retained | Unknown | Response window; further results unobserved |
| Q17 | S2 | ScienceDirect | electrical capacitance tomography rotating sensor measurement positions optimize number rotation 2024 2025 | 2026-11-10 | Web search | Not retained | Unknown | Response window; further results unobserved |
| Q18 | S3 | OpenAlex | electrical capacitance tomography 2026 signal-to-noise ratio modulation transfer function electrode count resolution | 2026-11-10 | Web search | Not retained | Unknown | Response window; further results unobserved |
| Q19 | S3 | ScienceDirect | electrical capacitance tomography 2025 2026 signal noise resolution sensitivity MTF sensor design | 2026-11-10 | Web search | Not retained | Unknown | Response window; further results unobserved |

**Query budget, per-query depth and stopping:** S1 6/6, S2 7/6 (deviation), S3 6/6 distinct queries. No qualifying subtopic-level saturation indicator was demonstrated. Observed `no_yield_limit` stops: **not reconstructible**; do not interpret this as zero. Total screened and unscreened previews: **unknown**. No per-query-stop extension was approved or applied. Actual collection ends at the available search-result windows, with unobserved additional results possible.

**Citation-chase decision record:** S1=undetermined (missing calibrated per-subtopic yield ledger); S2=undetermined (same); S3=undetermined (same). Eligible seed candidates exist in all three lenses, but no one-round backward/forward chase took place. The possibility that conditional chasing was required remains an unmet G1 obligation. No seed route or result is invented.

### Aggregate screening and eligibility accounting

| Measure | Observed |
|---|---:|
| Retrieved search hits | Unknown; returned previews not consolidated |
| Duplicate hits merged | Unknown |
| Unique studies identified | Unknown |
| Unscreened unique studies | Unknown |
| Unique title/abstract screened | Unknown |
| Title/abstract exclusions | Unknown |
| Advanced to stage 2 | Unknown |
| Full-text exclusions, by clause | Unknown |
| Known unresolved boundary case | 1 (U01); total unknown |
| Eligible studies before any cap | Unknown |
| Eligible but not selected (cap) | 0; no cap approved |
| Provisional directly relevant records analyzed | 10 |

**Unresolved-eligibility ratio:** numerator = unknown total (at least 1); denominator = unknown unique title/abstract-screened studies; ratio **undefined / not computable**, not zero. The approved 0.10 ceiling is an operational tolerance only. U01, Song et al. (2026), requires confirmation that the gap-electrode capacitance array is used for tomographic image reconstruction and not solely a capacitance sensor. Its status is `uncertain`, not excluded or included; its effect on the S1 gap-electrode branch is **indeterminate**. OpenAlex metadata and search snippets were inspected; publisher full text could not be obtained. The known U01 is excluded from the evidence tree and table pending resolution.

**Observed-accounting reconciliation:** standard equations for retrieved hits → duplicates + uniques; uniques → unscreened + stage-1 screened; screened → excluded + advanced; and advanced → excluded + unresolved + eligible **cannot** be computed because the upstream counts are unknown. The numeric statement *10 provisional included records = 8 Elsevier + 2 IEEE* was checked against the working state; it is not a substitute for a complete screening ledger. Replaying the exact strings on another date may return different hits.

## 2. Taxonomy tree (provisional)

`[E]` = in-window, abstract-grounded provisional ECT evidence. The letter E does **not** certify complete protocol inclusion. Braces indicate the reported validation design; `sim` simulation; `testbed` physical experiment; `analytic` analytical support.

```text
OED in electrical capacitance tomography
├── S1 — Formulation
│   ├── Geometry and topology as design variables
│   │   ├── Internal/external electrode count + radius [Liu 2022][E]{sim+testbed}
│   │   ├── Electrode gap ratios in noncircular systems [Hu 2025][E]{sim+testbed}
│   │   ├── Flexible constant electrode-to-gap ratio [Xiao 2025][E]{sim+testbed}
│   │   └── 2D/3D architecture and electrode count [Xu 2026][E]{sim+testbed}
│   └── Measurement-set choice as a constrained design
│       ├── AHP-weighted redundant-channel elimination [Cao 2024][E]{sim+testbed}
│       ├── Physics-guided harmful-channel screening [Li 2025][E]{analytic+sim+testbed}
│       └── Composite sparse acquisition [Qin 2025][E]{sim+testbed}
├── S2 — Implementation
│   ├── Physical sensor configuration
│   │   ├── EOI/EO excitation and annular topology [Liu 2022][E]{sim+testbed}
│   │   ├── Multiangle/weighted gripper-electrode data [Hu 2025][E]{sim+testbed}
│   │   └── Diameter-adaptive clamp-on electrode array [Xiao 2025][E]{sim+testbed}
│   ├── Subset and composite measurement acquisition
│   │   ├── AHP channel pruning [Cao 2024][E]{sim+testbed}
│   │   ├── Channel filtering under thick-wall effects [Li 2025][E]{analytic+sim+testbed}
│   │   └── Combined electrode sensing with inference [Qin 2025][E]{sim+testbed}
│   └── Sequential / multiview acquisition
│       ├── Rotated sensor + wavelet fusion [Zhang 2024][E]{testbed}
│       └── Comparative 3D digital-twin configuration [Xu 2026][E]{sim+testbed}
└── S3 — Evaluation
    ├── Image quality and error metrics
    │   ├── Reconstruction contrast and noise susceptibility [Liu 2022][E]{sim+testbed}
    │   ├── Relative image-error reduction [Li 2025][E]{analytic+sim+testbed}
    │   ├── Correlation in application-specific phantom cases [Hu 2025][E]{sim+testbed}
    │   └── RMSE/MAE/SSIM and uncertainty in twins [Xu 2026][E]{sim+testbed}
    ├── Physical spatial resolution and noise
    │   ├── Cryogenic spatial-resolution assessment [Gao 2025][E]{sim+testbed}
    │   └── 32-electrode MTF/SNR trade-off [Wanta 2026][E]{sim+testbed}
    └── Acquisition economy and comparative tests
        ├── 28-to-7 reading reduction [Qin 2025][E]{sim+testbed}
        ├── Channel redundancy removal [Cao 2024][E]{sim+testbed}
        └── Multiview image fusion testing [Zhang 2024][E]{testbed}
```

**Synonym normalization:** *capacitance screening / channel selection / redundant capacitance elimination* are grouped as measurement-set selection; *sparse sensing / combined sensing* as composite acquisition; *MTF* denotes modulation transfer function. These are analytical groupings inferred from the observed abstracts, **not** proof that the primary authors used classical OED terminology. **Not drawn:** none of the 10 provisionally included records has an unreported E validation-design field.

## 3. Literature review

### Context and interpretive boundary

ECT estimates spatial permittivity from electrode capacitances through a nonlinear, spatially varying forward relationship. An experiment-design choice changes what is physically measured: electrode positions, topology, excitation, sensor geometry, subset of channels, acquisition views or operating conditions. A reconstruction-only algorithm that minimizes an image-loss function **without changing the experimental measurement operator** is not automatically OED. This review uses “OED” broadly for explicit experimental configuration and measurement-choice problems, because the retrieved ECT authors do not consistently formulate formal Fisher-information or Bayesian utilities. That broad terminology is a **reviewer interpretation**, not a claim of a unified OED definition in the literature.

A useful conceptual formulation for comparing the cases is

\[\underset{d\in\mathcal D}{\mathrm{choose}}\; \Phi\!\left(F(d),\,\Sigma_\eta(d),\,\widehat\epsilon(d),\,C(d)\right)\quad\text{subject to }g(d)\le 0,\]

where `d` controls the acquisition system (e.g., electrode placement or selected pairs), `F` is the ECT forward measurement operator, `Ση` measurement-noise covariance, `ε̂` reconstructed permittivity, and `C` experimental cost. **This equation is the review's unifying abstraction, not a verified equation copied from any included paper.** The literature below typically evaluates such choices through image quality, physical sensor feasibility, or measurement economy rather than a single published closed-form utility.

### S1 — Formulation: how experimental choice is represented

#### Geometry and topology as design variables

Liu et al. [2022] varied internal electrode count and annular geometry, comparing external-opposite-internal (EOI) and external-opposite (EO) excitation, with the sensitivity-matrix normalization and reconstruction method held in the evaluation loop. Increasing the number of internal electrodes did not straightforwardly improve quality, illustrating a discrete and non-monotonic configuration space. Hu et al. [2025] considered the group-gap/intragroup-gap ratio for the three-finger gripper geometry; their optimized weighting and multiview fusion depend on the geometry. Xiao et al. [2025] describe a clamp-on configuration constrained by a constant electrode-to-gap ratio across tube diameters. Xu et al. [2026] compare 2D versus 3D geometries and 12–24 electrode counts using a digital-twin architecture. Together these reports support a design space of integer electrode counts, geometric ratios, allowable mounting geometries and excitation patterns; they do **not** establish a field-wide optimum.

#### Objective functions and measurement-set criteria

Cao et al. [2024] formulate redundant-capacitance elimination using analytic hierarchy process (AHP)-based weights; lower-contribution measurements can be removed. Li et al. [2025] identify capacitance channels that degrade reconstructions when thick pipe walls intervene and screen channels using a physics-informed criterion; the authors report error reduction of up to 68% in tested cases. Qin et al. [2025] instead use combined measurements to compress the acquisition from 28 pairwise readings to seven measurements for an eight-electrode system and reconstruct data using a learning-assisted method. The selection target varies: representativeness of information, avoidance of harmful channels, or acquisition economy. The accessible materials do not show a common mathematically defined D-, A-, or E-optimality framework; its absence **among these abstracts** must not be interpreted as absence from all ECT research.

#### Constraints and decision coupling

The examined configurations reflect constraints including accessible physical electrode layouts, pipe walls, gripper geometry, sensor circumference and varying diameters, and changing measurement-noise susceptibility [Liu, 2022; Li, 2025; Hu, 2025; Xiao, 2025]. A recurring identification issue is that measurement designs are sometimes compared jointly with different image-reconstruction techniques, making it difficult to isolate the value of the *experiment* from the value of the *algorithm* [Liu, 2022; Hu, 2025]. No paper-level assumption about noise covariance, optimization gradients or Bayesian priors is supplied when it cannot be accessed.

### S2 — Implementation: how designs are realized

#### Electrode and excitation configuration

The 2022 annular study numerically and experimentally tested external/internal electrode layouts and EOI/EO excitation with LBP and Landweber reconstruction [Liu, 2022]. The 2025 gripper study mounted four electrodes on each finger and compared weighted measurement-pair and fusion strategies across gap-ratio settings [Hu, 2025]. The variable-diameter design preserves a geometric electrode-to-gap relationship while accommodating different pipe sizes [Xiao, 2025]. These are tangible sensor design decisions, rather than purely post-hoc image processing.

#### Channel screening and acquisition compression

AHP-weighted capacitance pruning [Cao, 2024] and adverse-channel screening for thick-wall sensors [Li, 2025] are **subset-selection** approaches. By contrast, the sparse-composite strategy [Qin, 2025] is best described as **measurement mixing with inference**: seven combined readings replace 28 direct pair readings under the published model and experimental tests. A measurement count reduction is not intrinsically an information gain; the relevant comparison is accuracy and robustness at matched acquisition resources. The reviewed abstracts do not establish that the learned recovery generalizes to all flow regimes or dielectric contrasts.

#### Multiple views and digital twins

Zhang et al. [2024] acquire measurements from a rotated electrode sensor and fuse the reconstructed views with wavelets; complementary angular positions increase measurement diversity, while the fusion stage complicates direct attribution. Xu et al. [2026] integrate 2D/3D architectural comparisons with a digital-twin ECT workflow and subsequent experimental tests. Wanta et al. [2026] demonstrate how increasing electrode count toward 32 channels must be accompanied by sufficiently capable instrumentation and learned reconstruction to manage noise and weak signals. In all three cases, evaluation should control for changes in both acquisition hardware and reconstruction.

### S3 — Evaluation: how OED-like choices are judged

#### Reconstruction-oriented metrics

Li et al. [2025] report up to 68% lower relative reconstruction error after removing harmful capacitance channels in the investigated thick-wall configuration. Hu et al. [2025] report condition-specific correlation coefficients: their experimental gripper cases yielded CC pairs of 0.91/0.96 for stratified targets, 0.94/0.87 for annular targets and 0.86/0.82 for two-object targets. The paired values refer to the cases and metrics in their abstract, **not** pooled effects. Xu et al. [2026] compare architecture choices using RMSE, MAE, SSIM and uncertainty, emphasizing that the criterion used to judge designs changes the preferred configuration. Reconstruction contrast, correlation, structural similarity and relative error measure different aspects; they must not be collapsed into one unqualified “accuracy” measure.

#### Resolution, SNR and spatial observability

Gao et al. [2025] assess cryogenic ECT spatial resolution using spatial-response and noise-related metrics, including modulation transfer function (MTF), edge spread function (ESF) and line spread function (LSF). Wanta et al. [2026] investigate spatial resolution with a 32-electrode architecture and a synthetic-data-trained neural network, exposing the balance between increased sampling and low-level capacitance signals. Both papers are relevant to the **evaluation** of a measurement design; their accessible abstracts do not demonstrate a solved global OED problem. Evaluation against phantoms, acquisition noise and realistic deployment is essential for meaningful comparisons.

#### Measurement economy, stability, and replicability

The seven-versus-28 combined-measurement result [Qin, 2025] yields an observed 75% reduction in the number of measurement outputs, with a reported capacitance-change-rate reduction of approximately 60% in the assessed configuration. A rigorous comparison would also account for switching time, conditioning of the composite acquisition, noise propagation, reconstruction latency, calibration burden and out-of-distribution targets; the accessible papers do not provide a fully standardized comparison across all these dimensions. The 2022 and 2025 sensor studies suggest that reconstruction algorithm choice and noise level interact strongly with geometry [Liu, 2022; Hu, 2025].

### Cross-cutting findings

**Finding F1 — the dominant design lens in this bounded, abstract-level set is task-specific engineering, not a shared classical OED optimality theorem.** Studies alter electrode count/geometry [Liu, 2022; Xiao, 2025; Xu, 2026], pair selection [Cao, 2024; Li, 2025] or excitation/combined sensing [Liu, 2022; Qin, 2025] and compare outcomes. The term “optimal” must always be qualified by the measured criterion and feasible region.

**Finding F2 — more readings or more electrodes are not inherently better.** Annular 12+4 electrode designs outperformed some denser internal-electrode options for particular reconstruction algorithms [Liu, 2022], while 32-electrode systems require noise-aware electronics and reconstruction [Wanta, 2026]. Conversely, sparse acquisition can be useful if it preserves target accuracy [Qin, 2025].

**Finding F3 — OED and the inverse algorithm are often coupled.** Rotational wavelet fusion, weighted-pair fusion and learned composite measurement recovery [Zhang, 2024; Hu, 2025; Qin, 2025] mean that a comparison of `design A + algorithm A` versus `design B + algorithm B` does not identify a design-only effect. The literature should be interpreted as **system-level** performance evidence unless controlled ablations are available.

**Finding F4 — evaluation remains application dependent.** Pipe-wall screening and gripper configurations [Li, 2025; Hu, 2025] cannot automatically generalize to cryogenic flow or variable-diameter clamp-on sensing [Gao, 2025; Xiao, 2025]. No universal performance ordering of techniques is supported by the inspected material.

### Open challenges

1. **Formal, interpretable objective functions:** obtain direct ECT studies deriving design utilities from sensitivity/Jacobian, posterior covariance, mutual information, Fisher information or reconstruction-task risk; do not transfer evidence from electrical impedance/resistivity tomography without identifying its different measurement physics.
2. **Fair comparative experimental design:** fixed reconstruction architecture and fixed calibration/noise model when changing electrode design, plus complementary `sensor × reconstruction` ablations.
3. **Physical deployment constraints:** explicitly report electrode dimensions/gaps, shields, finite conductivity, pipe wall, access restrictions, electrode-scan time, acquisition electronics, and model mismatch.
4. **Benchmark uncertainty:** common phantom sets, uncertainty budget, measured SNR, field diversity, sensitivity to dielectric distributions, and precision–cost/latency trade-offs.
5. **Publication and indexing verification:** retrieve full text where possible, check retraction and bibliographic records, complete source-coverage, calibrated screening and conditional citation-chasing obligations before promoting this map to a completed protocol.

### Conclusion

Within the **10 abstract-grounded provisional records** retrieved from the approved source classes, OED-like work in ECT is formulated largely as constrained choices among sensor geometries and electrode configurations, measurement subsets or combined readings, and multiview acquisition; it is implemented through simulation/physical prototypes and sometimes digital twins, AHP, learned reconstruction or physics-guided channel screening; and it is evaluated with reconstruction error, contrast/correlation, MTF/SNR-related resolution, uncertainty and acquisition cost. **This conclusion is explicitly limited by `PROTOCOL_PARTIAL`: no exhaustive search, validated yield saturation, fully reconciled screening counts, or independently checked synthesis is claimed.**

## 4. Next-search worklist (proposals only)

**Open work**
- Resolve U01 (gap-electrode array) with a source specifying actual tomographic reconstruction and record its eligibility clause.
- Resolve Qin et al. (2025) last-author metadata and complete identifier/retraction checks and accessible full-text retrieval for provisional records.
- Reconstruct or rerun calibrated query-hit logs and evaluate conditional citation-chasing triggers before any compliance claim.

**Gaps**
- Formal information-optimal design criteria linked explicitly to ECT acquisition remain **unassessed**, not demonstrated absent, in this incomplete retrieval.
- Robust cross-condition physical sensor design with controlled inverse-algorithm comparisons remains insufficiently assessed.

**Terms to try**
- “analytic hierarchy process”; “redundant capacitance elimination”; “combined sensing”; “electrode-to-gap ratio”; “modulation transfer function”; “standard uncertainty”.

**Where to look**
- Follow source/index records in *Measurement* and *IEEE Transactions on Instrumentation and Measurement* for full-text and citation-list access (extension requires approval).

## 5. Paper table — provisional DELTA extraction and E–T–A appraisal

The E–T–A judgments are **descriptive and non-exclusionary**, grounded only in the access shown for each record; “Limited” means available reporting limits interpretation and is **not** an adverse quality score. All records require full-text and source-level verification before a `PROTOCOL_MET` claim. Published journal articles are peer reviewed as identified by journal or institutional records; a conference publication does not imply a separately verified independent review process.

| ID | Title / authors / year / venue | Type; peer-review | D (domain) | E (evidence) | L (lens) | T (technique) | A (reported finding) | Limitations | E–T–A appraisal with source rationale | Access | Identifier |
|---|---|---|---|---|---|---|---|---|---|---|---|
| E01 | **Optimization of large scale concentric-annulus electrical capacitance tomography sensor with internal electrodes**; Zaixing Liu; Haigang Wang; Wuqiang Yang; Ruihuan Ge (2022); *Measurement 188, 110604* | Journal article; Peer reviewed | Large annular ECT for industrial imaging | sim+testbed | S1, S2, S3 | Internal/external electrode count and spacing; EOI/EO excitation | Compares 12 external electrodes with 4/6/8 internal and alternative excitations; 12+4/EOI with LBP improved relative contrast; gains are not monotonic. | Strong dependence on reconstruction method, sensor normalization and noise; abstract-level inspection. | E: Adequate: numerical and experimental comparisons in abstract<br>T: Limited: geometry and excitation specified, complete procedure not accessed<br>A: Limited: qualitative contrast and noise dependence; uncertainty details not accessed | ABSTRACT_ONLY; University of Manchester Research Explorer: abstract and bibliography | [10.1016/j.measurement.2021.110604](https://doi.org/10.1016/j.measurement.2021.110604) |
| E02 | **Analytic hierarchy process-based capacitive sensor array redundant capacitance elimination method**; Zhenghao Cao; Jiming Li; Zhen Song; Yuang Wang; Xuezhen Cheng (2024); *Measurement 224, 113849* | Journal article; Peer reviewed | Capacitive sensor-array ECT | sim+testbed | S1, S2, S3 | Analytic hierarchy process (AHP) weighted capacitance screening | Ranks measurement contribution and removes low-weight redundant capacitance channels; reports simulation and experimental reconstruction checks. | Weight selection and thresholds require robustness study; full method/results inaccessible. | E: Limited: simulation plus experimental results summarized<br>T: Limited: weighting principle identified, weight construction not fully accessed<br>A: Limited: reported performance without inspectable uncertainty analyses | ABSTRACT_ONLY; ScienceDirect publisher abstract/search excerpt | [10.1016/j.measurement.2023.113849](https://doi.org/10.1016/j.measurement.2023.113849) |
| E03 | **Image reconstruction method based on wavelet fusion in electrical capacitance tomography with rotatable electrode sensor**; Qian Zhang; Hong Mo; Ruxue Li; Chenghua Liang; Junhua Luo; Anatoly A. Bespal’ko (2024); *Measurement, article 115354* | Journal article; Peer reviewed | Rotatable-electrode ECT system | testbed | S2, S3 | Rotational acquisition; multiview wavelet fusion | Rotates a 12-electrode sensor through multiple 6-degree offsets to collect complementary measurements and fuse reconstructed images; improved visual results reported. | Benefits cannot be attributed only to acquisition because reconstruction fusion changes simultaneously; full quantitative metrics not accessed. | E: Limited: experimental validation claimed in abstract<br>T: Limited: sensor-rotation schedule available; fusion details not accessed<br>A: Limited: improvements described without complete effect-size reporting | ABSTRACT_ONLY; ScienceDirect publisher abstract/search excerpt | [10.1016/j.measurement.2024.115354](https://doi.org/10.1016/j.measurement.2024.115354) |
| E04 | **A strategy to screen capacitances of adverse effects on image reconstruction for ECT sensors mounted outside thick pipe wall**; Xiaolin Li; Jiangtao Sun; Te Liang; Kangqi Liu; Peng Suo; Shijie Sun; Jun Long; Lijun Xu (2025); *Measurement, article 116645* | Journal article; Peer reviewed | ECT external to thick-walled industrial pipes | analytic+sim+testbed | S1, S2, S3 | Physics-guided exclusion of harmful electrode-pair capacitances | Analytical/simulation/experimental screening of unfavorable capacitances; reports up to 68% reduction in relative reconstructed-image error under tested conditions. | Angle threshold is configuration-dependent; generalization across pipe materials and arrangements not demonstrated in accessible abstract. | E: Adequate: analysis, simulation and experiment triangulated in abstract<br>T: Limited: selection criterion described; exact implementation not fully accessible<br>A: Limited: maximum reduction reported, distribution/uncertainty unavailable | ABSTRACT_ONLY; ScienceDirect publisher abstract/search excerpt | [10.1016/j.measurement.2025.116645](https://doi.org/10.1016/j.measurement.2025.116645) |
| E05 | **ECT Sensor for Symmetrical Robot Gripper Application**; Yang Hu; Haozheng Bai; Ruixiang Deng; Wuqiang Yang (2025); *IEEE Transactions on Instrumentation and Measurement 74, 1–11* | Journal article; Peer reviewed | Three-finger robot-gripper ECT | sim+testbed | S1, S2, S3 | Gap-ratio study, weighted electrode pairs, multiangle fusion | Simulation and experiments varied group-to-intragroup gaps 1:1–25:1; optimized fusion reported experimental target CCs spanning 0.82–0.96 in selected cases. | Application-specific gripper geometry and fusion confounding; sensor-only effect difficult to isolate. | E: Adequate: matched simulations and experiments reported<br>T: Limited: group-gap sweep and fusion clear, full algorithm unavailable<br>A: Limited: condition-specific CC reported; uncertainty and generality unclear | ABSTRACT_ONLY; Publisher-indexed abstract and bibliographic record | [10.1109/TIM.2025.3595247](https://doi.org/10.1109/TIM.2025.3595247) |
| E06 | **A Sparse Measurement Strategy and Efficient Image Reconstruction for Electrical Capacitance Tomography**; Kexin Qin; Yong Ye; Mengna Ruan; Y. Lu; X. Ren [last author requires verification] (2025); *2025 International Applied Computational Electromagnetics Society Symposium (ACES-China)* | Conference paper; Conference proceedings; review process not independently verified | Eight-electrode ECT | sim+testbed | S1, S2, S3 | Combined electrode sensing with learning-assisted recovery | Reports reducing 28 electrode-pair readings to 7 composite readings (75% reduction), with ~60% capacitance variation-rate reduction and experimental/simulation imaging checks. | Last-author metadata conflict across secondary sources; raw design matrix and cross-domain generalization not accessed. | E: Limited: simulation and experiment signalled in abstract<br>T: Limited: 7/28 configuration described, full recovery model inaccessible<br>A: Limited: compression quantified but detailed uncertainty not accessible | ABSTRACT_ONLY; IEEE Xplore abstract/search excerpt; secondary author listing | [10.23919/ACES-China66523.2025.11333123](https://doi.org/10.23919/ACES-China66523.2025.11333123) |
| E07 | **Variable-diameter ECT clamp-on sensor**; Yewei Xiao; Daoye Yang; Weidong Lu (2025); *Measurement 256, 118268* | Journal article; Peer reviewed | Adjustable clamp-on ECT under changing pipe diameters | sim+testbed | S1, S2, S3 | Flexible electrode geometry with constant electrode-to-gap ratio | Designs a nine-electrode flexible array, evaluated across diameters using simulation and experiment with reconstruction error/correlation. | Operational range and deployment effects insufficiently verified from abstract alone. | E: Limited: numerical and physical tests summarized<br>T: Limited: ratio constraint specified, exact mechanical fabrication not accessed<br>A: Limited: error and correlation named, complete uncertainty not accessed | ABSTRACT_ONLY; ScienceDirect publisher abstract/search excerpt | [10.1016/j.measurement.2025.118268](https://doi.org/10.1016/j.measurement.2025.118268) |
| E08 | **Study on spatial resolution of electrical capacitance tomography for cryogenic fluid**; Xinxin Gao; Cheng Feng; Zenan Tian; Ziru Ren; Xiaobin Zhang (2025); *Measurement 251, 117333* | Journal article; Peer reviewed | Cryogenic two-phase fluid ECT | sim+testbed | S3 | Resolution assessment with MTF/ESF/LSF and noise tests | Evaluates ECT spatial resolution and reconstruction sensitivity with physical/numerical tests and multiple algorithms. | Primarily measurement-architecture assessment, not a demonstrated global OED optimum. | E: Limited: evaluation design and experiments described<br>T: Limited: metric families identified, complete protocols not accessed<br>A: Limited: metrics explicit, full numerical comparisons unavailable | ABSTRACT_ONLY; ScienceDirect publisher abstract/search excerpt | [10.1016/j.measurement.2025.117333](https://doi.org/10.1016/j.measurement.2025.117333) |
| E09 | **Spatial resolution-enhanced electrical capacitance tomography using 32-electrode sensor and neural network training based on synthetic data**; Damian Wanta; Szymon Klimaszewski; Waldemar T. Smolik; Mikhail Ivanenko; Przemysław Wróblewski; Mateusz Midura (2026); *Measurement 258, 119300* | Journal article; Peer reviewed | High-channel-count ECT | sim+testbed | S1, S2, S3 | 32-electrode sensor design with synthetic-data learning and SNR-aware hardware | Couples 32-electrode acquisition with neural-network reconstruction; spatial resolution assessed with modulation-transfer considerations and experimental phantoms. | Hardware and reconstruction co-optimized, limiting causal inference on electrode count; abstract-only access. | E: Limited: experimental comparison claimed<br>T: Limited: hardware and training architecture only partly described<br>A: Limited: MTF-related results without complete benchmark data | ABSTRACT_ONLY; ScienceDirect publisher abstract/search excerpt | [10.1016/j.measurement.2025.119300](https://doi.org/10.1016/j.measurement.2025.119300) |
| E10 | **Methodological quantitative evaluation of digital-twin ECT system architectures for gas–liquid two-phase flow measurement**; Yushu Xu; Shengnan Wang; Ming Kong (2026); *Measurement 275, 121358* | Journal article; Peer reviewed | Digital-twin ECT for gas–liquid two-phase flow | sim+testbed | S1, S2, S3 | Comparative 2D/3D architecture/electrode-count selection | Compares 12–24 electrode and 2D/3D alternatives using RMSE, MAE, SSIM, SNR and uncertainty; 21-electrode 3D system evaluated in a 100-fps testbed. | Selected design ranking applies to simulated operating model and tested flow configurations; full sensitivity analysis not accessed. | E: Adequate: architecture simulations plus physical testbench reported<br>T: Limited: digital-twin workflow summarized, full controls not accessed<br>A: Limited: multiple metrics reported, full uncertainty budget inaccessible | ABSTRACT_ONLY; ScienceDirect publisher abstract/search excerpt | [10.1016/j.measurement.2026.121358](https://doi.org/10.1016/j.measurement.2026.121358) |

**Methodological safeguards:** eligibility was not determined using E–T–A ratings, citation counts, journal prestige or agreement with a conclusion. No numeric E–T–A score was calculated. `Not accessed` is used for criteria that cannot be evaluated from inspected content; limited abstract-only details are not treated as affirmative demonstration of failure. Identifier links above are the source locators for these access-limited entries; exact full-text section/page locators are **not accessed**.

## 6. BibTeX — single bibliographic source of truth

```bibtex
@article{Liu2022,
  author = {Zaixing Liu and Haigang Wang and Wuqiang Yang and Ruihuan Ge},
  title = {{Optimization of large scale concentric-annulus electrical capacitance tomography sensor with internal electrodes}},
  year = {2022},
  doi = {10.1016/j.measurement.2021.110604},
  url = {https://doi.org/10.1016/j.measurement.2021.110604},
  keywords = {evidence},
  journal = {Measurement}
}

@article{Cao2024,
  author = {Zhenghao Cao and Jiming Li and Zhen Song and Yuang Wang and Xuezhen Cheng},
  title = {{Analytic hierarchy process-based capacitive sensor array redundant capacitance elimination method}},
  year = {2024},
  doi = {10.1016/j.measurement.2023.113849},
  url = {https://doi.org/10.1016/j.measurement.2023.113849},
  keywords = {evidence},
  journal = {Measurement}
}

@article{Zhang2024,
  author = {Qian Zhang and Hong Mo and Ruxue Li and Chenghua Liang and Junhua Luo and Anatoly A. Bespal’ko},
  title = {{Image reconstruction method based on wavelet fusion in electrical capacitance tomography with rotatable electrode sensor}},
  year = {2024},
  doi = {10.1016/j.measurement.2024.115354},
  url = {https://doi.org/10.1016/j.measurement.2024.115354},
  keywords = {evidence},
  journal = {Measurement}
}

@article{Li2025,
  author = {Xiaolin Li and Jiangtao Sun and Te Liang and Kangqi Liu and Peng Suo and Shijie Sun and Jun Long and Lijun Xu},
  title = {{A strategy to screen capacitances of adverse effects on image reconstruction for ECT sensors mounted outside thick pipe wall}},
  year = {2025},
  doi = {10.1016/j.measurement.2025.116645},
  url = {https://doi.org/10.1016/j.measurement.2025.116645},
  keywords = {evidence},
  journal = {Measurement}
}

@article{Hu2025,
  author = {Yang Hu and Haozheng Bai and Ruixiang Deng and Wuqiang Yang},
  title = {{ECT Sensor for Symmetrical Robot Gripper Application}},
  year = {2025},
  doi = {10.1109/TIM.2025.3595247},
  url = {https://doi.org/10.1109/TIM.2025.3595247},
  keywords = {evidence},
  journal = {IEEE Transactions on Instrumentation and Measurement}
}

@inproceedings{Qin2025,
  author = {Kexin Qin and Yong Ye and Mengna Ruan and Y. Lu},
  title = {{A Sparse Measurement Strategy and Efficient Image Reconstruction for Electrical Capacitance Tomography}},
  year = {2025},
  doi = {10.23919/ACES-China66523.2025.11333123},
  url = {https://doi.org/10.23919/ACES-China66523.2025.11333123},
  keywords = {evidence},
  booktitle = {International Applied Computational Electromagnetics Society Symposium (ACES-China 2025)},
  note = {Author list beyond the first four requires verification}
}

@article{Xiao2025,
  author = {Yewei Xiao and Daoye Yang and Weidong Lu},
  title = {{Variable-diameter ECT clamp-on sensor}},
  year = {2025},
  doi = {10.1016/j.measurement.2025.118268},
  url = {https://doi.org/10.1016/j.measurement.2025.118268},
  keywords = {evidence},
  journal = {Measurement}
}

@article{Gao2025,
  author = {Xinxin Gao and Cheng Feng and Zenan Tian and Ziru Ren and Xiaobin Zhang},
  title = {{Study on spatial resolution of electrical capacitance tomography for cryogenic fluid}},
  year = {2025},
  doi = {10.1016/j.measurement.2025.117333},
  url = {https://doi.org/10.1016/j.measurement.2025.117333},
  keywords = {evidence},
  journal = {Measurement}
}

@article{Wanta2026,
  author = {Damian Wanta and Szymon Klimaszewski and Waldemar T. Smolik and Mikhail Ivanenko and Przemysław Wróblewski and Mateusz Midura},
  title = {{Spatial resolution-enhanced electrical capacitance tomography using 32-electrode sensor and neural network training based on synthetic data}},
  year = {2026},
  doi = {10.1016/j.measurement.2025.119300},
  url = {https://doi.org/10.1016/j.measurement.2025.119300},
  keywords = {evidence},
  journal = {Measurement}
}

@article{Xu2026,
  author = {Yushu Xu and Shengnan Wang and Ming Kong},
  title = {{Methodological quantitative evaluation of digital-twin ECT system architectures for gas–liquid two-phase flow measurement}},
  year = {2026},
  doi = {10.1016/j.measurement.2026.121358},
  url = {https://doi.org/10.1016/j.measurement.2026.121358},
  keywords = {evidence},
  journal = {Measurement}
}

```

**Search-access reference trail (not an additional bibliography):** evidence was drawn from named publisher/index search-result abstracts and visible records. The Manchester Liu abstract was directly opened at the institutional source, whereas several Elsevier and IEEE full pages were blocked. See Protocol query IDs for exact source-restricted discovery strings and dates; individual paper DOI links above are the stable citation targets.

**Integrity note:** `G0=PASS`; `G1=FAIL`; `G2=FAIL`; `G3=PARTIAL`; `G4=PARTIAL`; `G5=DELIVERED PARTIAL`. The label `PROTOCOL_PARTIAL` intentionally overrides the temptation to declare success based on the presence of a substantial-looking bibliography. Missing search counts and eligibility uncertainty have **not** been filled by inference.
