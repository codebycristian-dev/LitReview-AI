# Synthesis — run `sdr-rfemf-2026` (§5.2)

Map for this synthesis: `delta/tree.md` (R-5.2-01). Evidence: the 29 included DELTA
records only. Every claim below is traceable to named study ids; appraisal vectors are
used to qualify claims and never to rank, exclude or score (R-5.1.1-09, R-5.1.1-10).

## 1. What this synthesis can and cannot see

The run reached 353 unique screened studies and advanced 124 to stage 2. Of those, 29
were included, 4 were excluded at full text, and **91 remain `unresolved`** and
therefore carry no evidence at all in this synthesis: 37 abstract-only and 54
metadata-only. The approved `bounded_limits` tolerance was 35 unresolved records out of
353 (10 %); the observed 91 (25.8 %) exceeds it by 56, which is why the run's completion
status is `PROTOCOL_PARTIAL` and why no statement here may read as a description of the
field. The 91 unresolved records are a **limit on what this synthesis can see**, not
evidence about what exists: nothing below should be read as a statement that some
approach is unexplored.

Two further limits are structural. (a) Amendment A1 widened the window to 2019–2026
after the subtopic-1 OpenAlex query had run with the 2022 filter, so 2019–2021 is not
retrieved on OpenAlex for branch 1 (`O-Q-S1-01-WINDOW-DELTA`). (b) Amendment A3 reworded
branch 2; its five coverage queries ran under the superseded wording and only two
narrowed queries (`Q-S2-06`, `Q-S2-07`) exercised the amended question, so branch 2's
two included studies rest on a visibly narrower retrieval base than branches 1 and 3
(`O-Q-S2-AMENDMENT-DELTA`). Twelve of the 29 included studies carry
`retraction: unchecked`; unchecked is not retracted, but it means their retraction
verification is still open (`O-RETRACTION-UNCHECKED`).

## 2. Trends over the publication window, with their basis

Each trend is a property of the included set, stated with the evidence that carries it.
Raw study counts are not offered as a measure of importance or effectiveness (R-5.2-06).

- **From sub-6 GHz measurement campaigns to mmWave/26–28 GHz modelling.** Basis: the
  records whose D field is a sub-6 GHz deployment are dated 2020–2024 (S0139 2.63 GHz
  2020; S0145 2021; S0021 5G NR 2022; S0058 2023; S0062 2023; S0047 3.775 GHz 2024),
  while the 26–28 GHz entries are 2022–2024 and are all models rather than field
  campaigns (S0122 28 GHz 2022; S0346 28 GHz 2024; S0367 26 GHz 2024). The two groups
  do not overlap in method: below 6 GHz the included evidence measures, above 6 GHz it
  computes.
- **From measurement procedures to estimator-based reconstruction and forecasting.**
  Basis: every record whose T field is a learned estimator or generative model is dated
  2024–2026 (S0006 2024, S0297 2024, S0095 2025, S0264 2025, S0253 2026, S0306 2026,
  S0308 2026), while the earlier records' T fields are measurement procedures,
  analytical models or ray launching (S0150, S0032, S0045, S0092, S0122, S0021, S0062,
  S0058, S0139, S0145, S0047). Branch 3 shows the same shift internally: its 2020–2022
  records are campaigns (S0257, S0247) and its 2024–2026 records are learned estimators
  (S0297, S0306, S0308, S0253) or a reviewer of instruments (S0244).
- **Uncertainty is reported unevenly, and the direction of change is recent.** Basis:
  the metrology records state uncertainty budgets or calibration chains (S0021 95 %,
  k = 2; S0062 εr within about ±10 % with extremes −17 % to +24 %; S0124 0.13–0.17 dB;
  S0139/S0145 traceable NPL calibration), while the estimator records mostly report
  point errors only (S0264 MSE; S0297 MSE; S0308 MAE/SSIM; S0006 RMSE; S0095 NMSE).
  The two 2025–2026 records that add a calibration statement are S0264 (split-conformal
  intervals) and S0306 (empirical coverage 79.17 % against a nominal 95 %).
- **Exposure conclusions move from "below the limits" to "exposure is a random
  variable".** Basis: the earlier assessment records conclude compliance (S0045 all
  below ICNIRP-2020 and the IEC immunity level; S0058 levels orders of magnitude below
  ICNIRP; S0047 beamforming lowers near-UE exposure), whereas S0145 concludes that
  exposure is governed by concurrent beams, loading and user position and that a
  single-configuration worst case is inadequate. S0139 supports the spatial half of that
  claim: across eight scenarios the maximum varied between 1.37 V/m and 3.09 V/m and
  stayed at the antenna plane.
- **Methodological diversity is itself an observation, not a criterion (R-5.2-08).**
  The included set spans analytical derivations (S0032, S0367, S0092), ray-traced
  simulation (S0006, S0095, S0122, S0297, S0308, S0323, S0346, S0045), testbed
  measurement (S0047, S0139, S0145, S0021), field campaigns (S0003, S0045, S0058, S0062,
  S0247, S0253, S0257, S0258, S0306, S0324) and literature synthesis (S0118, S0244).
  Simulation-only evidence is not treated as intrinsically poor (R-5.2-04): S0006 is
  simulation-only and still reaches `Adequate` on two of its three dimensions, and
  S0308's technique transparency is `Adequate` on simulator output alone.

## 3. Strength of evidence under each node

Vectors are `(E, T, A)` from each record, reproduced without aggregation.

- **Exposure metrology procedures and calibration chains.** S0003 (A/A/L), S0021
  (A/A/A), S0062 (A/A/A), S0124 (L/A/A). This node is measurement-grounded: three of the
  four papers join an in-situ campaign to a reference instrument (S0003 against a
  Tektronix RTSA with tripod probe, S0062 across four long-term series plus three
  independent validation series, S0021 bench plus three LOS sites). Its recurring
  weakness is the `A` dimension: S0003 does not propagate its
  band-wise uncertainty (Tab. 2) into its exposure tables; S0124's efficiency claim is a
  point-count argument without measured acquisition time.
- **5G and massive-MIMO exposure measurement.** S0047 (L/A/L), S0058 (A/A/A), S0139
  (A/A/L), S0145 (A/A/L). The `E` dimension is strong and the `A` dimension weak for
  three of four: S0047 emulates the beam with a horn, S0139 and S0145 present CDFs and
  prose trends without per-scenario tables or uncertainty. S0058 is the one record whose
  comparisons carry confidence intervals and a sensitivity analysis; that is a statement
  about its reporting, not a certificate of correctness (R-5.1.1-11).
- **System-specific exposure modelling and compliance assessment.** S0045 (L/A/L), S0092
  (L/A/L), S0122 (A/A/A), S0032 (L/L/I). Three of four validate an analytical or
  ray-launched result only against itself or against an illustrative limit (S0092 uses
  "10 V/m for illustration purposes" and verifies RO mode only; S0045 reports "good
  agreement" without an uncertainty budget). S0032's `A — Inadequate` is affirmative, not
  missingness: the record shows no SAR or field outcome and no model–experiment
  comparison, so the stated aim to compare computation and experiment is unmet.
- **SDR-based spectrum-measurement platforms.** S0150 (A/A/L): bench metrics plus real
  multi-device deployments, with metrics resting on one or two devices and no dispersion.
- **Sparse-observation field-map reconstruction (branch 1).** S0006 (L/A/A), S0095
  (L/L/L). Both are validated only against ray-traced ground truth; S0095 additionally
  has a headline "37.2 % accuracy enhancement" that matches no table entry. Their `E —
  Limited` is a statement about the reference used, not about the usefulness of the
  method.
- **Exposure-aware RIS deployment assessment and focused-beam downlink dosimetry
  (branch 2).** S0346 (L/L/L), S0367 (A/A/L). Both are simulation/analytical, both are
  single-scenario, and both have an `A` dimension restricted for a specific reason:
  S0346's guideline normalisations are irreconcilable (see §4), S0367's results stay
  relative in N and d and are never normalised to reference levels. Both records come
  from the narrowed branch-2 queries of §1, so this node rests on the most restricted
  retrieval in the run.
- **In-situ exposure measurement campaigns (branch 3).** S0247 (L/L/I), S0257 (L/L/L),
  S0258 (A/A/L). The node is measurement-rich and reporting-poor: S0247's instruments,
  RBW and per-band cross-validation are missing and its headline claim contradicts its
  own outliers; S0257 reports no levels, point counts or uncertainty and its Table 2 E/S
  pairs are inconsistent (33.06 W/m² with 87 V/m); S0258's 153–175 % expanded
  uncertainty exceeds most of the contrasts it draws.
- **Learning-based spatial exposure reconstruction (branch 3).** S0297 (L/L/L), S0306
  (A/A/L), S0308 (L/A/L). The split is exactly by reference data: the record benchmarked
  on measured drive-test data (S0306) scores `A/A` and the two trained on simulator
  output (S0297, S0308) do not; S0308's TTA row also contradicts its own reported gain.
- **Data-driven exposure-level prediction and forecasting.** S0253 (A/A/A), S0264
  (A/A/L). Both use leakage-controlled validation (S0253 five-fold buffered spatial CV
  plus leave-one-date-out; S0264 five seeds and conformal intervals) and both restrict
  their own conclusions in ways worth carrying: S0253 reports out-of-region R² of 0.529
  against 0.765 on the random hold-out, and downlink R² of 0.048 and −0.005.
- **Indoor room-level field quantification and dosimetry.** S0323 (L/L/I), S0324
  (A/A/A). S0324 reaches `Adequate` on all three dimensions and pairs measurement with
  dosimetry; S0323's `A — Inadequate` is affirmative: its
  headline percentage rests on a zero-by-assumption wired baseline its own Table 2
  contradicts.
- **Not drawn, appraised at table level (R-5.2-04).** S0118 (L/A/L) is an opinion whose
  assertions are each anchored to a named standard. S0244 (L/L/L) is a narrative review
  with a stated window and three databases but unreported screening yield. Neither is
  weak evidence for a measurement claim; neither can carry one, because neither
  measures.

## 4. Conflicting findings, both sides reported (R-5.2-03, R-5.1.1-11)

- **Is one short-term measurement enough?** S0062 reports that working-hour 6-min
  samples overestimate the 24-h average by +5 % to +30 % and that a single hourly factor
  (eq. 2) brings estimates within about ±10 % on three independent series. S0118 argues
  from the same protocol literature that extrapolation factors are "not enough to
  compensate the overestimation of the power density" and that protocols should record
  per-band peak, modulation and frequency instead. Both positions are kept; the conflict
  is not resolved by appraisal level (S0062 `A/A/A`, S0118 `L/A/L` and not drawn).
- **Does beamforming lower or raise local exposure?** S0047 reports downlink E falling
  from 1.58 to 0.81 V/m between 10 and 400 cm with a directive beam, and simultaneously
  reports uplink values of 19.44/21.22 V/m at 10 cm under weak RSRP (−111 dBm) against
  6.99/7.12 V/m at −96 dBm. S0145 reports that more simultaneous beams raise the
  probability of higher field values. S0058 reports the opposite emphasis for a
  commercial network: 5G is at most 38 % of the handset total, RBS traffic exposure is
  "almost imperceptible", and LOS sits about an order of magnitude below NLOS. S0139
  reports the maximum staying at the antenna plane (1.37–3.09 V/m) whatever the beam
  profile. The four records measure different objects (emulated beam, SDR testbed,
  commercial deployment, testbed room), so the divergence is partly design-driven; the
  records do not settle it, and none of the four states an uncertainty interval wide
  enough to explain the whole gap.
- **How accurate is learned map reconstruction?** On simulated ground truth the reported
  errors are small (S0006 RMSE 4.35×10⁻³ V/m at 100 sensors against GP-RFF 5.64×10⁻³;
  S0297 MSE 2.679×10⁻⁵ against GRIP 1.736×10⁻⁴; S0308 MAE 0.0461 against 0.0616;
  S0095 NMSE 0.0031). On measured ground truth S0306 reports RMSE 0.357 V/m against
  kriging 0.670 V/m but with 79.17 % empirical coverage for nominal 95 %, and S0253
  reports R² falling from 0.765 to 0.529 when validation moves from a random hold-out to
  buffered spatial folds. Read together, the included set reports good simulated accuracy
  and worse measured or out-of-region generalisation; it does not show that the two
  references are interchangeable.
- **Are reference levels approached or not?** S0247 concludes that all values "remained
  far below the corresponding ICNIRP reference limits" while its own Table 1/Table 4
  outliers reach 25–60 V/m against the 28 V/m level it cites for 10–400 MHz
  (`A — Inadequate`). S0258 reports a mean of 0.42 mW/m² (0.40 V/m) with band peaks to
  82 % at 3.6 GHz. S0324 adds a third position with a metric distinction: B_IC reaches
  34–411 % of the reference level while the induced field stays at 4.3 % and 47 % of the
  basic restriction. The records disagree about how far exposure sits from the limits
  partly because they compare against different quantities; the synthesis reports all
  three and does not choose.
- **Does a RIS change exposure?** S0092 derives that a reflective-only RIS is
  exposure-negligible and that beamforming operation needs the derived distance/height
  rule, verified in RO mode only. S0346 reports passive RIS leaving exposure unchanged and
  active RIS raising maximum power density from 24.92 to 33.65 dBm/m² ("about 7.5 times
  higher"), but its own percentages imply three different ICNIRP limits (62 %, 84 % and
  "75 % at 30 dBm/m²" give 0.50, 2.76 and 1.33 W/m²) and 84 %/62 % = 1.35 contradicts
  7.5×. Both sides stand; S0346's quantitative factor is not usable as stated.
- **Internal contradictions are reported, not resolved.** S0323's abstract claims
  "26.55 % more radiation than wired" while its Table 2 gives wired = 0. S0021's record
  carries an impossible pair, "t = 0.14 … p < 0.01", which cannot both be true; the t
  value still supports the paper's non-difference conclusion. S0308
  lists the best and the TTA model at the same 0.0461 against a stated −6.3 % TTA gain.
  S0264 reports only MSE, so its 53.97 % improvement claim cannot be checked against the
  plotted series, and its CNN and MLP columns are identical in 12 of 20 rows.

## 5. Evidence gaps, qualified by how far the search reached

These are statements about what the included evidence supports, not about the field.
Each is scoped to the 29 records and remains open to revision by the 91 unresolved
studies.

- **The approved method family "cooperative sensing and learning-based detection in
  dense IoT deployments" carries no drawn category.** No included record's T field is a
  detection or classification method; the two branch-2 records put learning in a design
  role (S0346 KNN placement clustering) or in precoding analysis (S0367 MRT), and the one
  classification front-end in the tree is adjacent context only ([Inam ul Haq 2026],
  `[X]`, excluded at full text for quantifying no field quantity). The tree records this
  by omission — no level-2 category is derived from that family, because a category must
  come from the evidence and is never invented to fill space (§5.3) — and this synthesis
  states the omission so that it is not silent.
- **SDR appears twice in two different roles.** As a platform whose own metrology is the
  object of study: S0150 (crowd-sourced node, 64/104 kS/s, 18–180 mW, localisation about
  9 m from truth). As a testbed instrument: S0139 and S0145 (128-channel SDR massive-MIMO
  rooms). The included set supports statements about both roles separately; it does not
  support treating them as one line of work.
- **Above 6 GHz, the included evidence is modelling.** S0122, S0346 and S0367 all compute
  (full-wave, ray tracing, analytical) and only S0122 has a near-field/far-field
  comparison with a Monte Carlo sample of 1000 draws. S0122's own limitation names the
  missing element: live-network experimental data. Because these are the only
  above-6 GHz records, measurements at 26–28 GHz are not represented in this synthesis.
- **Indoor versus outdoor.** The records whose D field is explicitly indoor or
  single-room are S0045 (hospital ward, care room), S0139 and S0145 (testbed rooms),
  S0323 (one apartment) and S0324 (library room); the large campaigns are street-level
  or national outdoor series (S0247, S0257, S0258, S0306, S0253, and the Lille 1 km²
  simulations of S0006 and S0297). S0258's own limitation says outdoor data came only
  from Thessaloniki. The "adaptive indoor" half of the question therefore rests on five
  records, two of them room simulations or room dosimetry, rather than on the campaigns
  that carry the outdoor statements.
- **Temporal resolution.** Only S0062 (6-min samples over 23–61 days per site) and S0264
  (6-min Rome/Turin series plus 15-s Ordu series) treat time as the object of analysis;
  S0247's trend tests use semester means with n = 12 (6 for 700/3600 MHz) and no
  multiplicity adjustment. Long-term claims rest on these three records.
- **What the search did not see.** 91 unresolved records, 12 unchecked retractions, the
  branch-2 retrieval delta of §1, and the OpenAlex 2019–2021 gap of §1. Any of these can
  change every statement in this section, which is why the run is `PROTOCOL_PARTIAL`
  rather than `PROTOCOL_MET`.

## 6. Record limits: claims the DELTA records cannot carry

The following are places where a claim I would otherwise have made is not supported by
the records, and is therefore not made.

- **No author-level or venue-level influence claim is made.** The protocol declares no
  citation-data source, so R-5.2-07 forbids statements about influential works; the
  records also carry no citation counts.
- **No pooled effect or aggregate quality statement is made.** No aggregate score, mean
  vector or quality cut-off is computed or implied (R-5.1.1-09), and no study is ranked
  by appraisal.
- **No compliance verdict for mmWave small cells is derivable.** S0346's percentages
  cannot be reconciled to one limit, S0367 is never normalised to a reference level, and
  S0122's PRFs (0.15/0.12 against 0.32 below 6 GHz) are computed for one array. The
  records do not carry the missing normalisation, so the synthesis states the values and
  stops there.
- **No causal attribution of exposure trends to 5G rollout.** S0247 reports increasing
  trends at 800 MHz (p = 1.56×10⁻⁵), 1800, 2100, 2600, VHF and UHF-TV with none at 900,
  FM, 700 or 3600, and no record separates 5G from other drivers of those bands.
- **No transfer of simulator-trained estimators to measured fields.** S0006, S0095,
  S0297 and S0308 report simulator-only accuracy; no record tests a simulator-trained
  model on measured data, so the synthesis does not assert that the reported errors
  travel to real deployments.
- **No human-exposure or health outcome claim.** The records carry field, power-density
  and SAR-type quantities only; S0118 and S0244 discuss health framing but measure
  nothing.
- **Quantity-of-evidence statements are kept descriptive.** Counts of studies appear in
  this synthesis only as the basis for a temporal or design statement or as coverage
  accounting, never as evidence of importance or effectiveness (R-5.2-06).
