# DELTA calibration — first three full-text records

Produced by a delegated read-only explorer (`gentle-ai-explore`) on 2026-11-16 from
`fulltext/txt-raw/`, under `spec/05-phase2-extraction.md` §5.1 and §5.1.1. **Not yet
validated by the parent**: every number below is the explorer's reading of the PDF
extraction and must be re-checked against the source before any record is treated as
final. This file exists to calibrate the record format, not to certify content.

---

## S0021

**Access**: `FULL_TEXT` · query Q-S1-01 · subtopic 1 (SDR sensing and RF-EMF metrological quantification) · doi 10.1109/ACCESS.2022.3145674

- **D**: 5G NR (gNB) maximum human-exposure assessment; three outdoor line-of-sight sites (Ivrea, Rome, Turin, two vendors) plus a controlled bench setup.
- **E**: Testbed/experiment (mixed). Coaxial VSG→VSA controlled session; on-site campaigns with VSA/SA and a UE forcing traffic; channel-power (CP) measurement used as reference; Turin measured morning and afternoon "to check for repeatability".
- **L**: Metrological quantification of RF-EMF. Specific problem: maximum-power extrapolation (MPE) for beamforming 5G — which quantity bounds maximum exposure when traffic beams exceed SSB/broadcast power ("the detected power for traffic beams could be much higher than the corresponding power of broadcast beams", Abstract).
- **T**: MPE from directly measured PDSCH power per resource element, `Pmax = Nsc(µ,B)·FTDC·PPDSCH-RE,max` (§II, eq. 2): vector route (frame demodulation, RE mean/median) and scalar route (zero-span AVG traces, RMS detector, kernel-density mode, eq. 3), with a UE directing the traffic beam at the probe.
- **A**: Extrapolated Pmax vs reference CP at each site with 95 % (k=2) expanded uncertainty (Tab. 7); scalar/vector agreement via t-test "t = 0.14 … p < 0.01" (§IV-D); lower uncertainty for vector. Key finding: forcing the traffic beam toward the measurement point makes the measured PDSCH RE power a valid maximum-power reference without correction factors.
- **Limitations (stated)**: "the ZS procedure … requires signal acquisition in average mode, therefore a uniformly full loaded frame is required" (§V); three LOS sites only; some scalar points "at the lower bound of the CP uncertainty interval"; numerology/SSB case/Cell ID must be established first (Appendix A).
- **E — Adequate**: bench plus three independent sites compared against an in-situ reference; matches a procedural measurement claim (loc. §III, §IV-B).
- **T — Adequate**: equations, configurations (SWT 20/33/40 ms, RBW 1–6 MHz, 505–1001 points, n=100 traces) and a step-by-step appendix; caveat: Tab. 1–4 did not survive extraction (loc. §III, Appendix).
- **A — Adequate**: uncertainty-qualified comparison to a reference method plus a significance test; residual constraint: comparison against one reference metric at a single site for the t-test (loc. §IV-D, §V).

## S0253

**Access**: `FULL_TEXT` · query Q-S3-01 · subtopic 3 (RF-EMF interior mapping and selective sampling) · doi 10.21203/rs.3.rs-11202257/v1

- **D**: Urban street-level (1.5 m) frequency-selective RF-EMF in Prishtina, Kosovo; seven GSM/UMTS-LTE/5G bands, NARDA SRM-3006 in Safety Evaluation Mode; 15 measurement dates, June 2023–December 2024.
- **E**: Field/empirical. 39,333 band-level observations (from 42,413 raw) under three validation lenses — random 80/20 hold-out, five-fold buffered spatial CV (201 ~100 m cells, 100 m exclusion buffer), 15-fold leave-one-date-out — plus temporal/spatial feature ablation and a semivariogram check.
- **L**: ML-based exposure prediction. Specific problem: how validation strategy and feature type govern transferability of frequency-selective E-field prediction across bands, locations and dates.
- **T**: Twelve regressors (OLS, KNN, SVR, MLP, GRNN, RBFNN, RF, Extra Trees, GB, LightGBM, XGBoost, CatBoost) on 12 predictors (cyclic hour, weekday, weekend, days-since-start, distances to 3 nearest of 20 base stations, counts within 250/500/1000 m, proximity score); RandomizedSearchCV re-tuned inside every fold (1,764 configurations, seed 42).
- **A**: R², RMSE, MAE, MAPE, NRMSE, band-balanced; Friedman + Conover/Holm. Mean RMSE 0.131 V/m (hold-out) vs 0.190 V/m (spatial CV); best R² "0.765" (RF, hold-out) vs "0.529" (CatBoost, spatial); leave-one-date-out NRMSE 0.82–0.96; GSM/UMTS downlink fall to R² 0.048 / −0.005 under spatial CV. Key finding: ensemble trees lead under hold-out and spatial CV, but error rises to 82–96 % of each band's mean for unseen dates, so geographic and temporal generalization are distinct and no single model wins on both.
- **Limitations (stated)**: no transmit power, antenna, line-of-sight or traffic-load predictors; leave-one-date-out is "not strictly prospective, forecast-style generalization"; the 100 m buffer "reduced, but did not fully eliminate" autocorrelation; fixed 20-base-station inventory; single 1.5 m height; no beam-level 5G resolution; Friedman blocks are seven non-independent bands (limited power); hold-out is one fixed split without variability estimate; data and code only "upon reasonable request".
- **E — Adequate**: large real in-situ dataset with nested, leakage-controlled evaluation under three lenses and an ablation, matching the generality claims (loc. §3.3.2, §4.5).
- **T — Adequate**: full search spaces, feature definitions, fold counts, seed, hardware and metric equations reported; analyzer settings and open data/code absent (loc. §3.3, Table 3).
- **A — Adequate**: multiple error metrics, band-level breakdown, non-parametric tests and a self-critical discussion of metric artifacts and statistical power (loc. §4.3, §5).

## S0367

**Access**: `FULL_TEXT` · query Q-S2-07 · subtopic 2 (Machine-learning-assisted RF-EMF and spectrum sensing in dense IoT deployments) · doi 10.46620/ursiatrasc24/semy1438

- **D**: 26 GHz 5G auto-induced downlink exposure at the skin of a UE held next to the body (wrist/smartwatch case), far-field base station assumed.
- **E**: Analytical/simulation. Closed-form multi-layer slab dosimetry (skin 1.2 mm, fat 4 mm, muscle ∞) with TE/TM plane-wave decomposition, MRT precoding, and a Monte-Carlo draw of 100 random incidence angles/polarizations per configuration; no measurement.
- **L**: Focused downlink exposure. Specific problem: whether MRT focusing of multiple incident plane waves creates a peak spatial absorbed power density (psSab) hotspot at a UE close to the skin, and how psSab depends on N and focus distance d.
- **T**: Multi-layer analytical model with boundary conditions and multiple reflections; MRT precoding weights with the normalization of eq. (4); psSab averaged over a 2 cm line at z = 0 (4 cm², ICNIRP basic restriction 20 W/m²).
- **A**: max|S| 7, 13, 15 dB above the single-wave value (0.73 mW/m²) for N = 10, 40, 70; FWHM ∞ (N=10), 6 mm = 0.52λ (N=40), 5 mm = 0.43λ (N=70); median psSab at d = 30 mm 0.77 vs 2.44 mW/m² (N=10 vs 70), at d = 5 mm 0.97 vs 5.15 mW/m²; N = 1 gives 0.29 mW/m²; psSab peaks spaced ~λ/2 = 5.8 mm. Key finding: more than ~10 incident plane waves are needed for a hotspot, after which psSab rises with N, falls with focus distance, and varies periodically in d.
- **Limitations (stated)**: exposure not "normaliz[ed] to reference levels such that it can be compared with international guidelines"; azimuth fixed (2-D); random incidence assumed, "channel measurements could be used as input to achieve a more realistic exposure"; one UE polarization; the assumption that multilayer-vs-anatomical differences become unimportant under precoding is asserted, not tested; layer thicknesses not varied.
- **E — Adequate**: an analytical model with a 100-sample stochastic draw substantiates the paper's own focusing/periodicity claim (loc. §2.2, §3.1).
- **T — Adequate**: geometry, layer thicknesses, dielectric-property source, governing equations and precoding normalization given (loc. §2.1–2.2).
- **A — Limited**: results are relative only (N, d) and never normalized to reference levels or compared with a full-wave model; the "sample size is validated by repeating the procedure multiple times" check is asserted without reported numbers, so absolute exposure interpretation stays open (loc. §3.2, §4).

---

## What the explorer could not determine

- **S0021**: contents of Tab. 1–4 are referenced but absent from the extraction; only settings quoted in prose were used.
- **S0253**: analyzer acquisition parameters and the density/route protocol are not reported in the text; posting date reads "November 12th, 2026", so a preprint version should be assumed and peer-review status is not determinable.
- **S0367**: dielectric values per layer come from the IT'IS database (ref. [8]) and are not tabulated; no experimental or full-wave cross-check exists.

## Defects it surfaced in the run metadata

1. **`studies-index.tsv` column-format inconsistency**: the 45 rows appended during amendment A3 store the subtopic *name* in the `subtopic` column while the 339 earlier rows store `1`/`2`/`3`. Introduced by the A3 write; fix by normalizing the appended rows to `2`.
2. **S0253 is outdoor street-level**, indexed under subtopic 3 "RF-EMF interior mapping and selective sampling".
3. **S0367 contains no machine learning and no spectrum sensing**, indexed under the amended subtopic 2.

(2) and (3) are the same underlying question: whether a retrieval branch label constrains eligibility. Per the corpus, eligibility is question-level, not branch-level, so a record may be judged eligible while sitting in a branch whose label does not describe it. That decision needs to be recorded once, not decided per paper.
