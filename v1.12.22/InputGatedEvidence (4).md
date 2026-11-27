# InputGatedEvidence — Constraints on optimal experimental design in ERT

**Review question.** How do nuisance effects, geometric factors, geometric/deployment restrictions and signal-to-noise ratio constrain optimal experimental design (OED) in electrical resistivity tomography (ERT)?

**Review date:** 2026-11-10 · **Engine specification:** LitReviewE v1.12.22 · **Approach:** bounded, systematic search and evidence mapping; **not** a systematic-review completeness claim.

## 1. Protocol, execution provenance and verification

### 1.1 Approved Phase 0 and completion classification

- **Completion:** `PROTOCOL_PARTIAL` · **Recorded working-state consistency:** `state_valid = true` for the explicitly recorded subset; this is not a claim that unobserved retrieval/screening records were reconciled.
- **State medium:** `file` (separate internal project state; not delivered).
- **G0:** approved by the user before retrieval. **G1:** incomplete. **G2:** incomplete. **G3:** completed for the eight documented evidence records, subject to access/missingness. **G4:** internally reconciled for the documented eight-record synthesis, but depends on incomplete G1/G2. **G5:** delivered as partial with limitations, not protocol-complete.
- **Execution profile:** `standard`. Publication window **2022-01-01 through 2026-11-10**, English; journal articles, conference papers, preprints, surveys/reviews and technical reports eligible. No cap; no stated exclusions. Four immutable subtopics, in order: **S1** nuisance effects; **S2** geometric factors; **S3** geometric/deployment restrictions; **S4** signal-to-noise ratio. Method families are *evidence-derived*, not predefined. No additional contexts were specified.
- **Taxonomy:** `landscape`; optional tiers [A] anchors, [X] adjacent, and [G] grey material are *not* populated because independent verification and retraction-screening for those items were not sufficient. [E] refers only to the eight selected, record-verified in-window papers.
- **Source classes and routes approved:** scholarly index **OpenAlex** (I: S1–S4), publisher **ScienceDirect/Elsevier** (P: S1–S4), publisher **Wiley Online Library/AGU** (P: S1–S4), and **USGS Publications Warehouse** (G: S2–S3). All were approached by domain-restricted web search; some selected articles were subsequently opened on publisher or repository pages, and one SEG record was verified through GeoScienceWorld/GeoRef as a reference-following lookup. A query issued to a web index is **not** evidence of a successful native-source search or full source pagination. USGS returned a relevant 2023 publication record (Mitchell & Oldenburg), but no eligible new *USGS-authored technical report* was verified.
- **Source diversity (diagnostic, not binding in `standard`):** Elsevier 5/8 (62.5%), Wiley/AGU 2/8 (25.0%), SEG 1/8 (12.5%); three families, but the largest share exceeds the 60% diagnostic threshold. These counts describe this selected set only.
- **Search and screening method:** title/abstract followed by available full-text/section inspection; same-model judgment, not dual screening; DOI/title/year cross-checks attempted; no methodological quality cutoff. The DELTA fields `D/E/L/T/A` and separate descriptive `E–T–A` appraisal are shown below. A limited-access paper supplies only abstract-supported facts; details not read are *Not accessed*.

**Structural-verification mode:** `manual`. **Source-claim check:** `partial` (publisher-accessible text/abstracts and individual locators inspected for listed papers; no independent second checker). **Scientific-interpretation check:** `not_independently_checked`. **Semantic assessment (SI-01):** `not_run`. **Independent screening:** not performed. **Validator:** no dedicated schema validator was executed. **Verification scope:** “No script ran. The model checked state structure, gates, coverage, counts, IDs, tier constraints and Markdown/BibTeX integrity by recomputation from the state. Retrieval, screening judgment, and the factual accuracy of extracted values and claims were judged by the model alone and were not independently checked.” Here “No script ran” concerns the *optional validator*, not the utility used to construct the report and audit its formatting.

### 1.2 Unmet obligations and recorded limits

**Unmet effort obligations:**

1. **G1 retrieval observability:** the search interface returned merged or bounded web windows and did not expose reliably attributable, source-ordered hit streams for every query. Thus executed query strings are preserved, but per-query hit counts, source-returned order, `per_query_stop` outcomes and mandatory coverage **cannot be certified** from the query log. A query issued for a planned coverage cell must not be counted as a verified, fully screened cell.
2. **G2 screening accountability:** because an exact deduplicated registry of every observed hit and its screening disposition was not recoverable, duplicate, stage-1-excluded, stage-2-excluded, pending and unresolved denominators cannot be rigorously reconciled. The eight curated eligible studies are documented; the broader eligible pool is unknown. Screening calibration was informal and its record-level audit trail insufficient.
3. **Conditional citation chasing:** required-trigger decisions could not be certified for all four subtopics. Specific referenced studies were followed and verified, but a documented **one-round backward and forward** pass, including seed-by-seed counts, was not completed. S2 showed terminology fragmentation (e.g., *optimized array* vs *Bayesian experimental design*); this is a plausible trigger, **not** a verified finished chase.
4. **Subtopic stop rules:** all approved distinct-query ceilings were used, but the absence of complete per-query observed yield/order means that neither two-query heuristic saturation nor an auditable budget-stop outcome can be certified. A source-window/ordering stop is not scientific saturation.

**Recorded limits (not converted to fabricated negative findings):** two full-text records (E01, E07) and six abstract/preview-level records; DOI/year/title checks made for the selected set; no fully machine-readable retraction status was available for each selected paper after the permitted source-route checks, so each remains **`retraction_status=unchecked`** (not evidence of retraction or clearance). The absence of accessible detailed source passages limits E–T–A appraisal. Index search may omit journal items even when publisher snippets are findable. Records returned only as unscreened previews have not been silently excluded. There is no claim of exhaustive 2026 coverage or an independently verified search.

### 1.3 Source coverage, query budget and saturation

| Dimension | Approved | Observed | Protocol interpretation |
|---|---|---|---|
| Distinct-query ceilings | S1=5; S2=6; S3=6; S4=5 | 5 / 6 / 6 / 5 recorded exact query strings (22 total) | Ceilings exhausted, **not** proof of completeness or saturation |
| Required source × subtopic cells | Four I, four Elsevier, four Wiley, two USGS: **14** | All 14 targeted by at least one query; fully auditable screening coverage **unverified** | G1 incomplete |
| `per_query_stop` | 20 consecutive screened no-yield hits | Source-ordered screen counts unavailable; **zero stops verifiably logged as `no_yield_limit`** | Not evidence that the bound was never reached |
| Observable screened hits | Record per query or seed | **unknown** | No manufactured totals |
| Observably returned, unscreened hits | Record per query or seed | **unknown** | No assumed zero |
| Citation chasing | `conditional`, one backward/forward round if triggered | Targeted reference verification occurred; complete seed rounds **not demonstrated** | G1 incomplete |
| `bounded_limits.max_fraction` | 0.10 (operational only) | Unique stage-1 screened denominator **unknown**; unresolved numerator **unknown**; fraction **undefined/unassessable** | Do not claim compliance or absence of consequential unknowns |
| Heuristic saturation | 2 consecutive distinct zero-yield queries after coverage, one narrowed | **Not observed in auditable form** for S1–S4 | No subtopic declared saturated |

**Saturation by subtopic:** S1 `not verified; ceiling 5/5`; S2 `not verified; ceiling 6/6`; S3 `not verified; ceiling 6/6`; S4 `not verified; ceiling 5/5`. A future extension of the query ceilings, depth limit, source list or search window would require a separately approved §4.5 protocol amendment.

### 1.4 Exact executed-query provenance

The following table retains the exact source-targeted *web-search strings* recorded during the run, not reconstructed native OpenAlex/Wiley/Elsevier/USGS API calls. The interface did not expose results in an independently attributable query order; therefore hit counts cannot be partitioned reliably across these rows. “Not auditable” is a limitation, not an empty-result observation. Replaying the same strings at a later date may return different results.

| Query ID | Exact executed string | Subtopic | Source / class | Date | Route | Screened hits | Observable unscreened | Stop reason |
|---|---|---|---|---|---|---:|---:|---|
| Q01 | `site:openalex.org/works electrical resistivity tomography nuisance parameters experimental design 2022 2023 2024 2025` | S1 | OpenAlex (I) | 2026-11-10 | web search | unknown | unknown | source-window/ordering not auditable |
| Q02 | `site:openalex.org/works electrical resistivity tomography geometric factor optimized electrode array 2022 2023 2024 2025` | S2 | OpenAlex (I) | 2026-11-10 | web search | unknown | unknown | source-window/ordering not auditable |
| Q03 | `site:openalex.org/works electrical resistivity tomography survey design electrode placement constraints 2022 2023 2024 2025` | S3 | OpenAlex (I) | 2026-11-10 | web search | unknown | unknown | source-window/ordering not auditable |
| Q04 | `site:openalex.org/works electrical resistivity tomography signal to noise optimal survey design 2022 2023 2024 2025` | S4 | OpenAlex (I) | 2026-11-10 | web search | unknown | unknown | source-window/ordering not auditable |
| Q05 | `site:sciencedirect.com/science/article/pii resistivity tomography optimal survey design nuisance uncertainty 2022 2023 2024 2025` | S1 | ScienceDirect (Elsevier) (P) | 2026-11-10 | web search | unknown | unknown | source-window/ordering not auditable |
| Q06 | `site:onlinelibrary.wiley.com/doi electrical resistivity tomography optimal survey design nuisance temperature contact resistance 2022 2023 2024 2025` | S1 | Wiley Online Library (P) | 2026-11-10 | web search | unknown | unknown | source-window/ordering not auditable |
| Q07 | `site:sciencedirect.com/science/article electrical resistivity tomography geometric factor quadrupole optimization noise 2022 2023 2024 2025` | S2 | ScienceDirect (Elsevier) (P) | 2026-11-10 | web search | unknown | unknown | source-window/ordering not auditable |
| Q08 | `site:agupubs.onlinelibrary.wiley.com/doi electrical resistivity tomography geometrical factor measurement array optimized 2022 2023 2024 2025` | S2 | Wiley Online Library (P) | 2026-11-10 | web search | unknown | unknown | source-window/ordering not auditable |
| Q09 | `site:sciencedirect.com/science/article electrical resistivity tomography optimized survey electrode placement obstacle borehole tunnel urban restricted 2022 2023 2024 2025` | S3 | ScienceDirect (Elsevier) (P) | 2026-11-10 | web search | unknown | unknown | source-window/ordering not auditable |
| Q10 | `site:agupubs.onlinelibrary.wiley.com/doi electrical resistivity tomography optimal electrode placement topography survey access constraints monitoring 2022 2023 2024 2025` | S3 | Wiley Online Library (P) | 2026-11-10 | web search | unknown | unknown | source-window/ordering not auditable |
| Q11 | `site:sciencedirect.com/science/article electrical resistivity tomography survey design signal-to-noise ratio noise current injection optimal measurements 2022 2023 2024 2025 2026` | S4 | ScienceDirect (Elsevier) (P) | 2026-11-10 | web search | unknown | unknown | source-window/ordering not auditable |
| Q12 | `site:agupubs.onlinelibrary.wiley.com/doi resistivity tomography optimized measurement signal noise geometric factors uncertainty 2022 2023 2024 2025 2026` | S4 | Wiley Online Library (P) | 2026-11-10 | web search | unknown | unknown | source-window/ordering not auditable |
| Q13 | `site:pubs.usgs.gov electrical resistivity tomography geometric factor electrode array configuration optimization 2022 2023 2024 2025` | S2 | USGS Publications Warehouse (G) | 2026-11-10 | web search | unknown | unknown | source-window/ordering not auditable |
| Q14 | `site:pubs.usgs.gov electrical resistivity tomography electrode deployment limited access boreholes monitoring 2022 2023 2024 2025` | S3 | USGS Publications Warehouse (G) | 2026-11-10 | web search | unknown | unknown | source-window/ordering not auditable |
| Q15 | `site:sciencedirect.com/science/article electrical resistivity tomography survey optimization electrode contact resistance errors nuisance 2024 2025 2026` | S1 | ScienceDirect (Elsevier) (P) | 2026-11-10 | web search | unknown | unknown | source-window/ordering not auditable |
| Q16 | `site:agupubs.onlinelibrary.wiley.com/doi electrical resistivity tomography survey design nuisance parameter temporal smearing uncertainty 2025` | S1 | Wiley Online Library (P) | 2026-11-10 | web search | unknown | unknown | source-window/ordering not auditable |
| Q17 | `site:openalex.org/works "Optimized arrays for electrical resistivity tomography survey using Bayesian experimental design" 2022` | S2 | OpenAlex (I) | 2026-11-10 | web search | unknown | unknown | source-window/ordering not auditable |
| Q18 | `site:sciencedirect.com/science/article "Using DC resistivity ring array surveys" model resolution 2023` | S2 | ScienceDirect (Elsevier) (P) | 2026-11-10 | web search | unknown | unknown | source-window/ordering not auditable |
| Q19 | `site:sciencedirect.com/science/article electrical resistivity tomography 2023 urban cross street restricted electrode placements optimal design` | S3 | ScienceDirect (Elsevier) (P) | 2026-11-10 | web search | unknown | unknown | source-window/ordering not auditable |
| Q20 | `site:agupubs.onlinelibrary.wiley.com/doi electrical resistivity tomography 2025 monitoring borehole geometry physical constraint acquisition time optimized` | S3 | Wiley Online Library (P) | 2026-11-10 | web search | unknown | unknown | source-window/ordering not auditable |
| Q21 | `site:sciencedirect.com/science/article electrical resistivity tomography reconstruction limited base measurements error propagation absolute relative 2026` | S4 | ScienceDirect (Elsevier) (P) | 2026-11-10 | web search | unknown | unknown | source-window/ordering not auditable |
| Q22 | `site:agupubs.onlinelibrary.wiley.com/doi electrical resistivity tomography electrical noise SNR reciprocity high geometric factors survey 2025` | S4 | Wiley Online Library (P) | 2026-11-10 | web search | unknown | unknown | source-window/ordering not auditable |

**Targeted record verification outside query-budget accounting:** (i) Wiley DOI searches concerning the Qiang 2022 reference; (ii) an Elsevier-domain lookup of that reference; and (iii) `10.1190/geo2021-0408.1 "Optimized arrays" "Qiang" abstract 2022`. These were *reference/identifier verification lookups*, not claimed as additional distinct queries meeting mandated coverage. Publisher DOI/abstract openings were also used to verify the eight curated studies. A complete citation-chase seed table is not supplied because no complete seed round was conducted.

### 1.5 Aggregate retrieval and screening accountability

| Quantity | Confirmed observation |
|---|---:|
| Web-search retrieved hits, in exact source-returned order | unknown |
| Duplicate hits merged | unknown |
| Unique studies identified in full screened pool | unknown |
| Unique studies left unscreened at stage 1 | unknown |
| Unique studies screened at title/abstract | unknown |
| Stage-1 exclusions | unknown |
| Advanced to stage 2 | unknown |
| Stage-2 exclusions, by eligibility clause/retraction | unknown |
| Pending stage-2 assessment | unknown |
| Unresolved eligibility, numerator/denominator | unknown / unknown |
| Eligible studies before cap, **total** | unknown (at least the eight documented below) |
| Cap-not-selected | 0 (no cap imposed) |
| Selected included studies documented here | **8** |

The 8 records each have one unique DOI and one included-paper ID; **8 = 2 full-text + 6 abstract/preview level**. This local equality **does not** reconcile the unknown full search pool. The 10% unresolved tolerance cannot be evaluated; unresolved studies must not be silently treated as excluded. The potentially consequential effect is **indeterminate** for all four branches given the incomplete denominator and record-by-record ledger. The report is therefore deliberately `PROTOCOL_PARTIAL`.

### 1.6 Gate assessment

| Gate | Status | Observable basis |
|---|---|---|
| **G0 — Protocol** | **PASS** | User explicitly approved the protocol and default/adapted scope |
| **G1 — Retrieval** | **INCOMPLETE** | Query strings and source targeting logged; coverage counters, source-order screening and conditional chasing unresolved |
| **G2 — Screening** | **INCOMPLETE** | Eight selected, deduplicated DOI records; full disposition accounting and unresolved fraction unavailable |
| **G3 — Extraction** | **PASS for selected subset** | Eight DELTA + E–T–A records with access labels and explicit missingness |
| **G4 — Synthesis** | **PASS for selected subset** | Four approved branches, evidence-tier citations and paper/BibTeX alignment checked; interpretive findings remain model-only |
| **G5 — Delivery** | **PARTIAL** | Required report sections and explicit incompleteness supplied; `PROTOCOL_MET`/`PROTOCOL_MET_BOUNDED` unsupported |

## 2. Tiered taxonomy tree

This tree reflects only the **eight documented papers**, without inventing a filled category where evidence was not screened. Method-family names below are grounded in the techniques actually reported; no initial families were imposed. Multiple placement means a study addresses multiple constraints, not duplicate inclusion.

```text
OED in ERT: nuisance, geometric, deployment, and SNR constraints
├── S1. Nuisance effects
│   ├── Bayesian uncertainty-aware sensing and prediction
│   │   └── BEL/PCA/CCA uncertainty-guided data fusion [Thibaut 2022][E]{sim}
│   └── Time-dependent acquisition mismatch
│       └── Adaptive spatial–temporal Pareto search [Han 2025][E]{sim}
├── S2. Geometric factors
│   ├── Information-gain selection of measurement arrays
│   │   ├── Bayesian relative-entropy quadrupole design [Qiang 2022][E]{sim}
│   │   └── Bayesian DC–IP combined survey design [Qiang 2024][E]{sim}
│   ├── Geometry- and sensitivity-guided subset selection
│   │   ├── Tunnel ring-array TX/RX screening [Mitchell 2023][E]{sim}
│   │   └── ROI-specific resolution–time optimization [Han 2025][E]{sim}
│   └── Prediction utility of electrode-array protocols
│       └── Multiple-gradient versus dipole–dipole comparison [Thibaut 2022][E]{sim}
├── S3. Geometric/deployment restrictions
│   ├── Alternative electrode layout under physical access limits
│   │   ├── Cross-street two-line 3-D imaging [Fang 2023][E]{sim+field}
│   │   └── Accessible tunnel ring arrays [Mitchell 2023][E]{sim}
│   ├── Deployment-constrained algorithmic search
│   │   └── Modified harmony search at tunnel faces [Yoon 2023][E]{testbed}
│   └── Operational acquisition/time restriction
│       ├── Adaptive Pareto survey-time allocation [Han 2025][E]{sim}
│       └── Efficient virtual-site DC–IP acquisition [Qiang 2024][E]{sim}
└── S4. Signal-to-noise ratio
    ├── Noise-robust information-driven arrays
    │   ├── Relative-entropy array selection under noise [Qiang 2022][E]{sim}
    │   └── Multiple-gradient sensing/predictor conditioning [Thibaut 2022][E]{sim}
    ├── Geometric-factor noise admissibility
    │   └── High-geometric-factor candidate filtering [Han 2025][E]{sim}
    └── Reconstruction noise propagation
        └── pdPP/pdPD base-measurement reconstruction [Che 2026][E]{sim+field}
```

**Synonym and notation mapping:** `ERT` = electrical resistivity tomography; `DC/ERT` = direct-current resistivity tomography, where directly relevant to the approved question; `DCIP` = direct-current resistivity plus induced polarization; `TX/RX` = current-source/transmitter and potential receiver configurations; `quadrupole/four-electrode configuration` = one pair of injection electrodes and one pair of potential electrodes; `BOED/BEL` = Bayesian optimal experimental design/Bayesian evidential learning; `pdPP/pdPD` = pseudo–Pole–Pole / pseudo–Pole–Dipole. *Measurement signal strength or geometric-factor screening* is treated as a relevant SNR constraint, not as a claim that every study measured SNR directly. **Not drawn:** none of the eight curated studies is missing an E validation-design type. No [A]/[X]/[G] tier entries were admitted under incomplete retraction/context verification.

## 3. Literature review

### 3.1 Context and formal constraint interpretation

ERT optimizes a set of current-injection and potential-measurement electrode quadruples subject to physical electrode availability, an acquisition-time budget, and data quality. For a four-electrode reading, the conventional geometric-factor relationship is

\[
\rho_a = K(\mathbf{x}_A,\mathbf{x}_B,\mathbf{x}_M,\mathbf{x}_N)\,\frac{\Delta V}{I},
\]

where \(K\) depends on electrode geometry. This expression is a **general physical interpretation**, not a newly extracted finding from a specific paper. If the potential difference is small while voltage noise is non-negligible, geometric configurations with large \(|K|\) can be less useful despite nominal sensitivity. Han et al. explicitly exclude large-geometric-factor candidates because they tend to be noisy; the argument is an **eligibility-of-measurements constraint**, not merely an after-the-fact inversion weight [Han, 2025].

An interpretive synthesis of the selected evidence is a constrained subset problem:

\[
\mathcal{Q}^{\star} =\arg\max_{\mathcal{Q}\subseteq \mathcal{Q}_{\mathrm{feasible}}}
U(\mathcal{Q}\mid \text{prior, noise, target, nuisance}),
\qquad T(\mathcal{Q})\leq T_{\max}.
\]

Here \(U\) may be expected information gain, predictive accuracy, sensitivity/resolution or a multiobjective Pareto criterion; the studies **do not** establish that all these utilities are equivalent. The relevant point is that *feasibility, uncertainty and measurement error change which quadrupoles are valuable* [Qiang, 2022; Thibaut, 2022; Han, 2025].

### 3.2 S1 — Nuisance effects

#### Bayesian uncertainty-aware sensing and prediction

Thibaut et al. (2022) compare time-lapse geophysical resistance measurements and borehole temperature logs within a Bayesian experimental-design framework for predicting a 3-D/4-D temperature field. Their simulated application draws on site-motivated geophysics and uncertainty in the subsurface parameter field. They apply dimensional reduction and Bayesian Evidential Learning (BEL) to select data-source combinations by prediction utility, rather than only by the raw number of readings. The distinction matters for nuisance effects: model uncertainty and the predictor-to-target transformation can determine which acquired data are informative. Their full text reports **848** multiple-gradient (MG) quadrupoles versus **1,100** dipole–dipole (DD) quadrupoles; MG performs better as a single protocol for the study, while indiscriminately applying PCA after pooling both arrays may reduce predictive power. The latter reflects a property of the chosen **preprocessing and target**, not proof that additional physically independent data always reduce information [Thibaut, 2022; §2.2–3.2].

For nuisance handling, the supported finding is therefore **target-aware selection under prior and surrogate uncertainty**. The study does not establish field-wide nuisance-parameter marginalization across contact impedance, electrode positioning, anisotropy, topographic mismatch and correlated hardware drift in a single validated objective. Those additional effects remain open within this bounded map.

#### Time-dependent acquisition mismatch

Han et al. (2025) demonstrate that **motion during the survey** is an operational nuisance: a tracer plume moves while a nominally static inversion data set is collected, violating the assumption of constant properties across measurements. Their full-text synthetic 3-D aquifer study adapts NSGA-II to seek a Pareto balance between target-region spatial resolution and total measurement count/acquisition time. Compared with the standard data set in that scenario, estimates of total solute-mass evolution improve by **up to 22%**. Longer data sets can be inferior when they smear a changing target. The result is **scenario-specific synthetic validation**, not prospective demonstration on a fast-migrating real plume [Han, 2025; abstract and §2].

Across these papers, nuisance parameters affect OED by altering **what is estimated**, **how its uncertainty is encoded**, and **whether the object remains stationary while it is observed**. Neither paper establishes one general-purpose nuisance covariance model for all ERT deployments; this is an inference about the *scope of the inspected papers*, not a literature-wide gap claim.

### 3.3 S2 — Geometric factors

#### Information-gain selection of measurement arrays

Qiang et al. (2022) formulate optimized ERT-array selection through Bayesian experimental design, maximizing **relative entropy / expected information gain**, rather than constructing a full resolution matrix for every candidate. Four-electrode responses are synthesized by superposition from two-electrode calculations to reduce computational cost. Their reported 2-D and 3-D synthetic static/time-lapse cases achieve resolution comparable to Compare-R with better robustness under tested noise perturbations and **up to 38% and 89% lower computational cost** in the respective cases. These numerical percentages are *reported case-specific results*, not guaranteed scaling factors [Qiang, 2022; abstract].

Qiang et al. (2024) extend optimized survey design to combined **DC resistivity and induced polarization (DCIP)** monitoring of DNAPL evolution at a virtual aquifer site. Their reported improvements over conventional arrays are **8–19% monitoring accuracy**, depending on the observed DCIP property, with a separate idealized numerical test showing **up to 83% shorter measurement time at equal reported resolution**. They also evaluate limited/no-prior-information cases. Because this is combined DCIP, one cannot assume every number directly transfers to resistivity-only ERT; its relevance is in the *array-design and geometric-information tradeoff* [Qiang, 2024; abstract].

#### Geometry- and sensitivity-guided subset selection

Mitchell and Oldenburg (2023) tackle a different constraint: an around-tunnel 3-D target is not well localized by a single linear electrode line. They introduce ring-array geometries on accessible tunnel surfaces and a physics-based transmitter/receiver selection method using charge response and sensitivity. Their simulated configurations retain much of the resolution gain using approximately **6% of the complete transmitters** and **0.5% of receivers**. Importantly, the authors explicitly state that the method is **not strictly mathematically optimal**; it is a pragmatic balancing strategy [Mitchell & Oldenburg, 2023; abstract].

Han et al. (2025) use geometry-sensitive candidate screening and a target **region of interest (ROI)** in the resolution objective. Measurements that appear informative globally may be redundant or noisy for the actual ROI, and geometric-factor exclusion changes the feasible pool *before* multiobjective optimization [Han, 2025; §2.1].

#### Prediction utility of electrode-array protocols

Thibaut et al. (2022) show a key distinction between geometric *coverage* and downstream *task utility*: the 848-configuration MG array outperforms a larger 1,100-configuration DD array for their temperature-prediction objective. Adding both arrays is not automatically better when dimensionality reduction discards target-relevant structure. This is an empirical computational comparison **within the reported prior and surrogate**, not a universal ordering of MG and DD [Thibaut, 2022; §3].

Together, S2 demonstrates that \(K\) is only one piece of geometry. Geometric factor, sensitivity distribution, source-receiver position, ROI, forward-model cost and task-specific utility jointly determine whether a quadrupole is worth acquiring. The *physical relation* \(\rho_a=K\Delta V/I\) is general; the *preferred design* is context-specific.

### 3.4 S3 — Geometric/deployment restrictions

#### Alternative electrode layout under physical access limits

Fang et al. (2023) describe cross-street resistivity imaging motivated by buildings, hardened pavement and river-network obstacles in urban environments. Their proposed two-line arrangement is intended to image a 3-D road subsurface where conventional dense electrode layouts are impractical. The available article preview reports both numerical comparisons and a **field application at Zhejiang University's Zijingang campus**. It demonstrates a *feasible alternative physical layout*, but the accessible material does not establish globally optimal electrode locations under a quantitative OED criterion. Accordingly the work is considered **deployment-constrained array-design evidence**, and is **not** claimed to solve formal Bayesian or Pareto OED [Fang, 2023; abstract and sections “Numerical simulation results analysis” and “Application case”].

Mitchell and Oldenburg (2023) similarly turn restricted tunnel access into an explicit design variable: ring electrodes may surround the target from the tunnel surface, and further boreholes/rings can be introduced adaptively after reconnaissance. Their simulations show that *where electrodes can be placed* may dominate the ability to disambiguate off-axis structures, even before algorithmic subset selection [Mitchell & Oldenburg, 2023].

#### Deployment-constrained algorithmic search

Yoon et al. (2023) address resistivity investigation ahead of a tunnel face with a modified harmony-search algorithm to optimize a feasible survey for anomaly prediction. Publisher-accessible highlights report **laboratory-scale chamber tests** and a field-applicability comparison against a field test in a reference study. It would be inaccurate to describe the latter as a new independent field trial of the proposed optimized system. Full algorithm settings and comparative statistics were not accessible for this extraction [Yoon, 2023; highlights/abstract].

#### Operational acquisition/time restriction

Han et al. (2025) put acquisition time directly into a two-objective search. A spatially dense array that requires too long to collect violates temporal fidelity for rapidly moving plumes; hence a seemingly more informative geometry can be **operationally inferior**. The Pareto front exposes, rather than hides, the tradeoff between resolution and time [Han, 2025].

Qiang et al. (2024) document analogous efficiency gains for optimized DCIP acquisition at a virtual field site, but the synthetic validation and extra modality mean that transferring the exact time reduction to inaccessible ERT field sites would require new tests [Qiang, 2024].

S3 thus covers distinct constraints: physically inaccessible electrodes, restrictive **topology** (only two lines or tunnel rings), bounded *measurement count*, and time-varying targets. A formal model for a new survey should represent inaccessible positions as a fixed feasible set rather than letting an optimizer propose unrealizable layouts.

### 3.5 S4 — Signal-to-noise ratio

#### Noise-robust information-driven arrays

Qiang et al. (2022) explicitly test noise perturbations and report that their Bayesian relative-entropy-selected configurations are more noise-robust than Compare-R in their synthetic setups. This suggests that equal nominal resolution need not imply equal measurement reliability [Qiang, 2022]. Thibaut et al. (2022) identify the MG protocol as attractive partly because of favorable SNR, but their principal reported endpoint is temperature-field predictive accuracy through BEL. It would overstate the paper to present its comparison as a controlled, general SNR benchmark [Thibaut, 2022].

#### Geometric-factor noise admissibility

Han et al. (2025) explicitly state that very large geometric factors are removed from the combinatorial candidate pool because such readings tend to be noisier under field conditions. Thus the noise limit functions as a **hard candidate-selection constraint**, and only then do spatial and temporal utility drive Pareto optimization. In practical use, one may combine a geometric-factor threshold with current-injection and absolute-voltage limits, but numerical threshold values cannot be generalized from the inspected study [Han, 2025; §2.1].

#### Reconstruction noise propagation

Che et al. (2026) investigate **pseudo–Pole–Pole (pdPP)** and **pseudo–Pole–Dipole (pdPD)** reconstruction of four-electrode data from a limited set of base measurements. They analyze propagation of absolute and relative noise and validate their interpretation with synthetic models and **two field sites in Sweden**. Under tested relative-error assumptions, pdPP yields lower reconstruction error than pdPD; with absolute errors, the number of contributing base measurements controls error accumulation and the two can perform similarly. Error-weighted inversion makes reconstructed data usable, but reconstruction does **not** create independent information or remove the original base-reading noise [Che, 2026; abstract].

S4's cross-paper implication is that SNR should enter OED as more than an after-the-fact data-quality check: in measurement admissibility (large |K|), expected utility (noise robustness), data-processing choice (PCA conditioning), and covariance/error propagation when a smaller physical survey is expanded algebraically [Qiang, 2022; Thibaut, 2022; Han, 2025; Che, 2026]. No reviewed paper demonstrates one empirically standardized SNR penalty that optimizes all such effects jointly.

### 3.6 Cross-cutting findings, contradictions and evidential strength

**Convergent direction, conditional details.** Both Qiang et al. (2022) and Han et al. (2025) make measurement selection computational, but their objectives differ: expected information gain versus spatial resolution *and time*. Mitchell and Oldenburg (2023) demonstrate a physically useful selection without claiming global mathematical optimality. The methods are not substitutes without specifying the target and constraints.

**Apparently conflicting findings are objective-dependent.** A larger array is not always superior: Thibaut et al. (2022) report that MG outperforms DD for a specific temperature-prediction task, while Han et al. (2025) show too many acquisitions blur a changing plume. These do not contradict the physical fact that more independent, good-quality observations can improve a suitably specified stationary inverse problem; they expose *preprocessing* and *time-dependence* as conditions under which more raw measurements are not equivalent to more usable information. They do not justify a blanket “less data is better” claim.

**Evidence distribution and appraisal.** The selected set is predominantly **simulation-based**. Only Fang et al. (2023) and Che et al. (2026) report field applications in accessible material, while Yoon et al. (2023) contributes laboratory tests. The strongest method-detail access is for the two full-text Wiley papers [Thibaut, 2022; Han, 2025]. Limited publisher abstracts prevent strong claims about reproducibility or uncertainty quantification for other studies. Simulation is not intrinsically a deficient validation design: adequacy must be judged relative to each paper's *own* theoretical or synthetic claims, not by penalizing lack of field trials.

### 3.7 Open challenges

1. **Joint nuisance/noise modeling:** compare designs after propagating realistic heteroscedastic voltage noise, electrode-position and contact-related errors, anisotropy, and prior-model uncertainty, rather than considering only one at a time. **Research proposal** inferred from cross-study separation, not an established absence in the global literature.
2. **Strict geometric feasibility:** encode site-specific no-go electrode locations, cable lengths, tunnel/road topology, injection-current restrictions, and observable channels *before* optimization [Fang, 2023; Mitchell & Oldenburg, 2023].
3. **Prospective time-lapse verification:** measure whether noise- and time-aware designs improve deployed inference with moving anomalies under switching delays and changing boundary conditions; Han et al. (2025) remains synthetic for its key improvement.
4. **Error-aware reduced acquisition:** validate reconstructed data against real instrument noise covariance and inversion error weighting before treating algebraic pseudo-arrays as equivalent to independent readings [Che, 2026].
5. **Reproducible comparable benchmarks:** publish exact candidate quadrupoles, geometric-factor rules, uncertainty models, timing budgets and noise/error simulations alongside resolution and target-estimation metrics.

### 3.8 Conclusion

For the **documented 2022–2026 evidence subset**, OED in ERT is constrained by (i) uncertainty in the forward model, target and measurement-to-target map; (ii) geometry-dependent sensitivity and noise characteristics; (iii) physically accessible electrode layouts and acquisition duration; and (iv) signal error that can be intensified by high geometric factors or by reconstructing many pseudo-measurements from a small base. The literature represented here favors a *target-aware feasible subset* over maximizing raw quadrupole count. Bayesian information-gain, physics/sensitivity-guided selection, evolutionary multiobjective search and noise-propagation analysis are complementary method families, not one validated universal optimum [Thibaut, 2022; Qiang, 2022; Mitchell & Oldenburg, 2023; Qiang, 2024; Han, 2025; Che, 2026]. Because G1/G2 are incomplete, this conclusion is **bounded to the eight paper records**, and does **not** certify the absence of further relevant techniques or contradicting studies.

## 4. Next-search worklist (proposals; no approved protocol changes)

**Open work**
1. Recover ordered OpenAlex and publisher result pages per Q01–Q22, calibrate screening, and reconcile all unique-study dispositions before judging G1/G2.
2. Obtain full methodological sections for E02–E06 and E08, complete a retraction-status route, and recompute E–T–A appraisal where warranted.
3. Evaluate S1–S4 conditional-chase triggers from a complete initial screening state; if triggered, execute one seed-limited backward/forward pass with observable counts.

**Gaps (unassessed rather than absent)**
4. S1 combined, experimentally evaluated nuisance-parameter marginalization under field noise: not established in this bounded search.
5. S2–S4 field validation of formal information/Pareto optimization with measured geometry-dependent error: only limited field design evidence in the selected sample.

**Terms to try**
6. “relative entropy”; “temporal smearing”; “ring array”; “pseudo–Pole–Dipole”; “multiple gradient”; “cross-street”.

**Where to look**
7. *Geophysics*/Society of Exploration Geophysicists for Bayesian array design (one identified paper outside planned publisher sources), and relevant articles in *Measurement*.

## 5. Paper table — DELTA and descriptive E–T–A appraisal

**Reading:** `D` domain/context; `E` evidence design (`sim`, `testbed`, `field`, combined); `L` scope lens; `T` specific technique; `A` assessed reported finding. Each paper has **one** record, even where it appears on multiple tree leaves. `Adequate`/`Limited` describes support for that paper's **own claim**, not trustworthiness of the result or an exclusion criterion. `Not accessed` in an appraisal means the relevant material could not be inspected, **not** that it was absent from the publication. Unless otherwise stated, peer-review status is inferred from the journal's normal article category, not independently confirmed with the editorial office.

| ID / title | Authors · year · venue · type / review | D · E · L | T · A (reported outcome) | Limitations | E–T–A appraisal (rationale/locator) | Access · identifier |
|---|---|---|---|---|---|---|
| **E01** Comparing Well and Geophysical Data for Temperature Monitoring Within a Bayesian Experimental Design Framework | Thibaut, Compaire, Lesparre, Ramgraber, Laloy & Hermans · **2022** · *Water Resources Research* 58(11) · journal / peer-reviewed | D: hydrothermal/ERT temperature monitoring; E: **sim**; L: S1, S2, S4 | T: BEL; PCA/CCA; Bayesian data-utility design of ERT and well logs. A: MG **848** quadrupoles outperformed DD **1,100** for temperature prediction; separate PCA combination mattered. | Field-motivated but synthetic predictive case; dependent on prior, feature projection and target. | **E Adequate:** repeated modeled scenarios and validation support conditional prediction claim (§2–3); **T Adequate:** BEL/PCA/CCA, arrays and folds described (§2); **A Limited:** target/prior dependence restricts external generalization (§3). | **FULL_TEXT** · [10.1029/2022WR033045](https://doi.org/10.1029/2022WR033045) |
| **E02** Optimized arrays for electrical resistivity tomography survey using Bayesian experimental design | Qiang, Shi, Kang & Revil · **2022** · *Geophysics* 87(4), E189–E203 · journal / peer-reviewed | D: 2-D/3-D geophysical ERT; E: **sim**; L: S2, S4 | T: relative-entropy expected information gain; response superposition. A: Compare-R-like resolution; better noise robustness; computational reduction up to **38% / 89%** for reported 2-D/3-D tests. | Synthetic tests; exact implementation settings and robustness tests not inspected in full. | **E Adequate:** abstract describes static/time-lapse simulation matching bounded claim; **T Not accessed:** full details unavailable; **A Limited:** abstract outcomes without independently examined uncertainty tables. | **ABSTRACT_ONLY** · [10.1190/geo2021-0408.1](https://doi.org/10.1190/geo2021-0408.1) |
| **E03** Using DC resistivity ring array surveys to resolve conductive structures around tunnels or mine-workings | Mitchell & Oldenburg · **2023** · *Journal of Applied Geophysics* 211, 104949 · journal / peer-reviewed | D: tunnel/mine-workings resistivity; E: **sim**; L: S2, S3 | T: ring-array placement, secondary-charge transmitter screening, sensitivity-guided receivers. A: about **6% TX** and **0.5% RX** preserve much of complete-ring resolution gains in simulations; explicitly *not strictly optimal*. | Tunnel geometry and synthetic targets; general field localization and uncertainty not established by accessible abstract. | **E Adequate:** simulation appropriate for topology comparison; **T Limited:** strategy visible, complete procedures not accessed; **A Limited:** percentages scenario-specific, without full uncertainty discussion. | **ABSTRACT_ONLY** · [10.1016/j.jappgeo.2023.104949](https://doi.org/10.1016/j.jappgeo.2023.104949) |
| **E04** Cross-street electrical resistivity imaging for environmental applications | Fang, Jiang, Jin, Zou & Wang · **2023** · *Journal of Applied Geophysics* 217, 105182 · journal / peer-reviewed | D: urban road/subsurface imaging; E: **sim+field**; L: S3 | T: two crossing street lines; nonstandard physically feasible electrode topology. A: 3-D imaging in simulations with an applied campus field case. | Practical survey-layout proposal; **not** shown as formal globally optimized OED by the inspected text. | **E Limited:** preview documents simulation plus campus application but not full case results; **T Limited:** basic layout/protocol described, complete inversion settings not inspected; **A Limited:** access prevents independently evaluating claimed superiority. | **ABSTRACT_ONLY / article preview** · [10.1016/j.jappgeo.2023.105182](https://doi.org/10.1016/j.jappgeo.2023.105182) |
| **E05** Optimization of electrical resistivity survey utilizing modified harmony search algorithm to predict anomalous zone ahead of tunnel faces | Yoon, Choi, Kwon, Hwang & Kang · **2023** · *Measurement*, 113747 · journal / peer-reviewed | D: tunnel-face anomaly prediction; E: **testbed**; L: S3 | T: modified harmony-search survey optimization. A: algorithm examined with lab-scale chamber tests; field applicability uses a **reference** field test. | Full algorithm and field comparison not inspected; do not classify cited field reference as this paper's independently collected trial. | **E Limited:** lab evidence in highlights only; **T Not accessed:** algorithm parameters unavailable; **A Not accessed:** comparative numerical metrics inaccessible. | **ABSTRACT_ONLY** · [10.1016/j.measurement.2023.113747](https://doi.org/10.1016/j.measurement.2023.113747) |
| **E06** Optimized survey design for the joint use of direct current resistivity and induced polarization: Monitoring of DNAPL source zone evolution at a virtual field site | Qiang, Shi, Revil, Kang & Power · **2024** · *Journal of Contaminant Hydrology* 267, 104452 · journal / peer-reviewed | D: contaminant-source-zone virtual aquifer, combined DCIP; E: **sim**; L: S2, S3 | T: Bayesian optimization of DC+IP configurations. A: **8–19%** more accurate modeled DNAPL monitoring; in a separate ideal test **up to 83%** shorter acquisition at stated resolution. | Simulation/virtual field; IP-specific properties and ideal time savings not automatically transferable to resistivity-only field ERT. | **E Adequate:** synthetic test appropriate for feasibility claims; **T Not accessed:** detailed implementation unavailable; **A Limited:** percent benefits depend on virtual-case assumptions. | **ABSTRACT_ONLY** · [10.1016/j.jconhyd.2024.104452](https://doi.org/10.1016/j.jconhyd.2024.104452) |
| **E07** Adaptive Multi-Objective Optimization for Real-Time Monitoring of Rapid Tracer Transport Using Electrical Resistivity Tomography: Balancing Spatial and Temporal Resolution | Han, Kang, Singha, Qiang, Liu, Wu & Shi · **2025** · *Water Resources Research* 61(10), e2025WR040444 · journal / peer-reviewed | D: rapid tracer transport monitoring; E: **sim**; L: S1, S2, S3, S4 | T: NSGA-II ROI-resolution/time Pareto search plus noisy-geometry candidate filtering. A: **up to 22%** better estimated solute-mass evolution vs standard set in a synthetic 3-D moving plume. | Synthetic aquifer and presumed conditions for moving targets; general field instrumental performance not validated. | **E Adequate:** comparative scenario supports synthetic-case result (abstract/§3); **T Adequate:** objectives, candidate rules, algorithm reported (§2); **A Limited:** improvements dependent on synthetic velocities, priors and survey timing (§4–5). | **FULL_TEXT** · [10.1029/2025WR040444](https://doi.org/10.1029/2025WR040444) |
| **E08** Reconstruction of electrical resistivity tomography (ERT) data using different base measurements | Che, Hedblom & Dahlin · **2026** · *Journal of Applied Geophysics* 249, 106199 · journal / peer-reviewed | D: ERT survey-data reconstruction, two Swedish test sites; E: **sim+field**; L: S4 | T: pdPP/pdPD pseudo-array reconstruction; absolute/relative linear error propagation. A: pdPP usually gives smaller relative-noise reconstruction error; absolute-noise behavior depends on number of base readings; plausible error-weighted inversions. | Reconstructed readings are correlated functions of base data, not independent acquired samples; full field and uncertainty tables not inspected. | **E Adequate:** synthetic plus two field cases for reported reconstruction capability; **T Not accessed:** complete derivations unavailable; **A Limited:** abstract reports contrasts without detailed covariance evaluation accessible. | **ABSTRACT_ONLY** · [10.1016/j.jappgeo.2026.106199](https://doi.org/10.1016/j.jappgeo.2026.106199) |

## 6. BibTeX — single bibliography for all evidence citations

Every citation in the narrative/tree maps to one key below. All eight works are included `[E]`; no external contextual work is presented as in-window supporting evidence.

```bibtex
@article{Thibaut2022,
  author = {Thibaut, Robin and Compaire, Nicolas and Lesparre, Nolwenn and Ramgraber, Maximilian and Laloy, Eric and Hermans, Thomas},
  title = {Comparing Well and Geophysical Data for Temperature Monitoring Within a Bayesian Experimental Design Framework},
  journal = {Water Resources Research},
  year = {2022},
  volume = {58},
  number = {11},
  pages = {e2022WR033045},
  doi = {10.1029/2022WR033045},
  keywords = {evidence}
}
@article{Qiang2022,
  author = {Qiang, Siyuan and Shi, Xiaoqing and Kang, Xueyuan and Revil, Andr{\'e}},
  title = {Optimized arrays for electrical resistivity tomography survey using {B}ayesian experimental design},
  journal = {Geophysics},
  year = {2022},
  volume = {87},
  number = {4},
  pages = {E189--E203},
  doi = {10.1190/geo2021-0408.1},
  keywords = {evidence}
}
@article{Mitchell2023,
  author = {Mitchell, Michael A. and Oldenburg, Douglas W.},
  title = {Using {DC} resistivity ring array surveys to resolve conductive structures around tunnels or mine-workings},
  journal = {Journal of Applied Geophysics},
  year = {2023},
  volume = {211},
  pages = {104949},
  doi = {10.1016/j.jappgeo.2023.104949},
  keywords = {evidence}
}
@article{Fang2023,
  author = {Fang, Hongshuang and Jiang, Lincheng and Jin, Guoqing and Zou, Anxing and Wang, Bangbing},
  title = {Cross-street electrical resistivity imaging for environmental applications},
  journal = {Journal of Applied Geophysics},
  year = {2023},
  volume = {217},
  pages = {105182},
  doi = {10.1016/j.jappgeo.2023.105182},
  keywords = {evidence}
}
@article{Yoon2023,
  author = {Yoon, Yuemyung and Choi, Hangseok and Kwon, Kibeom and Hwang, Byeonghyun and Kang, Minkyu},
  title = {Optimization of electrical resistivity survey utilizing modified harmony search algorithm to predict anomalous zone ahead of tunnel faces},
  journal = {Measurement},
  year = {2023},
  pages = {113747},
  doi = {10.1016/j.measurement.2023.113747},
  keywords = {evidence}
}
@article{Qiang2024,
  author = {Qiang, Siyuan and Shi, Xiaoqing and Revil, Andr{\'e} and Kang, Xueyuan and Power, Christopher},
  title = {Optimized survey design for the joint use of direct current resistivity and induced polarization: Monitoring of {DNAPL} source zone evolution at a virtual field site},
  journal = {Journal of Contaminant Hydrology},
  year = {2024},
  volume = {267},
  pages = {104452},
  doi = {10.1016/j.jconhyd.2024.104452},
  keywords = {evidence}
}
@article{Han2025,
  author = {Han, Zheng and Kang, Xueyuan and Singha, Kamini and Qiang, Siyuan and Liu, Xingchang and Wu, Jichun and Shi, Xiaoqing},
  title = {Adaptive Multi-Objective Optimization for Real-Time Monitoring of Rapid Tracer Transport Using Electrical Resistivity Tomography: Balancing Spatial and Temporal Resolution},
  journal = {Water Resources Research},
  year = {2025},
  volume = {61},
  number = {10},
  pages = {e2025WR040444},
  doi = {10.1029/2025WR040444},
  keywords = {evidence}
}
@article{Che2026,
  author = {Che, Haoran and Hedblom, Per and Dahlin, Torleif},
  title = {Reconstruction of electrical resistivity tomography ({ERT}) data using different base measurements},
  journal = {Journal of Applied Geophysics},
  year = {2026},
  volume = {249},
  pages = {106199},
  doi = {10.1016/j.jappgeo.2026.106199},
  keywords = {evidence}
}
```

---

*Evidence-use boundary:* Numerical results are attributed to the individual authors' reported modeled or field cases; the report does not treat the eight curated studies as a comprehensive search result, and it never uses unchecked historical/grey references to establish a claim about the 2022–2026 window.
