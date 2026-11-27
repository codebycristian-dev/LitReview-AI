# Taxonomy tree — run `sdr-rfemf-2026` (§5.3)

Working artifact of Phase 2, rendered under **R-5.3-01** at `taxonomy_mode: landscape`
(protocol §3). Level 1 is the three approved subtopics in the requester's order (I1);
level 2 categories are functional families derived from the evidence and the four
approved method families (protocol §5); level 3 leaves are techniques from the 29
included DELTA records. Only DELTA records were used for placement.

```text
SDR-based spectrum sensing, RF-EMF exposure measurement, and adaptive indoor electromagnetic field mapping in dense IoT environments
├── SDR sensing and RF-EMF metrological quantification
│   ├── Exposure metrology procedures and calibration chains
│   │   ├── Band-wise dosimeter body-shadowing correction (quadratic-mean reference comparison) [Ben Chikha 2024][E]{field+testbed}
│   │   ├── Traffic-channel maximum-power extrapolation for 5G NR [Adda 2022][E]{testbed+field}
│   │   ├── Hourly extrapolation factor from short-time measurements [Adda 2023][E]{field}
│   │   └── Non-redundant spherical near-field sampling for incident power density [Zheng 2026][E]{sim}
│   ├── 5G and massive-MIMO exposure measurement
│   │   ├── Beamformed active-antenna-system measurement with emulated beam [Kumar 2024][E]{testbed}
│   │   ├── Handset-versus-base-station exposure separation (5G-EA framework) [Chiaraviglio 2023][E]{field}
│   │   ├── Massive-MIMO testbed exposure across beamforming scenarios [Loh 2020][E]{testbed}
│   │   └── Stochastic exposure characterisation over beams, loading and position [Loh 2021][E]{testbed}
│   ├── System-specific exposure modelling and compliance assessment
│   │   ├── UHF-RFID reader field mapping with 3D ray launching [Ramos 2022][E]{field+testbed+sim}
│   │   ├── RIS placement rule from closed-form peak field [Cui 2024][E]{analytic+sim}
│   │   ├── Monte Carlo power-reduction factors for mmWave arrays [Xu 2022][E]{sim}
│   │   └── Cylindrical-monopole SAR model with spectrum-analyser testbed [Andriychuk 2023][E]{analytic+testbed}
│   ├── SDR-based spectrum-measurement platforms
│   │   └── Crowd-sourced SDR measurement node (Sitara) [Smith 2019][E]{testbed+field}
│   ├── Sparse-observation field-map reconstruction
│   │   ├── Convolutional neural tangent kernel imputation [Mallik 2024a][E]{sim}
│   │   └── Physics-informed diffusion reconstruction with Helmholtz loss [Jia 2025][E]{sim}
│   └── SDR classification and jamming front-ends (adjacent: outside the approved method families)  — no included evidence (bounded search)
│       └── FPGA SDR modulation classification and jamming mitigation [Inam ul Haq 2026][X]  — no included evidence (bounded search)
├── Machine-learning-assisted RF-EMF and spectrum sensing in dense IoT deployments
│   ├── Exposure-aware RIS deployment assessment
│   │   └── Multi-active-RIS placement optimisation with power-density check [Salem 2024][E]{sim}
│   └── Focused-beam downlink dosimetry
│       └── Multi-layer skin dosimetry of MRT-focused 26 GHz exposure [Herssens 2024][E]{analytic+sim}
└── RF-EMF interior mapping and selective sampling
    ├── In-situ exposure measurement campaigns
    │   ├── Seven-year band-resolved monitoring with kriging maps [Kiouvrekis 2026][E]{field}
    │   ├── Urban pollution mapping by mesh campaign and Delaunay triangulation [Henao 2020][E]{field}
    │   └── Bystander microenvironment survey with exposimeter bands [Delidimitriou 2026][E]{field}
    ├── Learning-based spatial exposure reconstruction
    │   ├── Untrained generative map completion from under 1 % of pixels [Mallik 2024b][E]{sim}
    │   ├── Bayesian neural exposure map with kriging benchmark [Liu 2026][E]{field}
    │   └── Layout- and antenna-conditioned transformer map prediction [Kim 2026][E]{sim}
    ├── Data-driven exposure-level prediction and forecasting
    │   ├── Multi-regressor frequency-selective prediction with spatial cross-validation [Berisha 2026][E]{field}
    │   └── Patch-based forecaster with conformal intervals [Mootoo 2025][E]{sim}
    └── Indoor room-level field quantification and dosimetry
        ├── CST room simulation of wired, hybrid and wireless IoT [Raveendran 2022][E]{sim}
        └── EAS-gate magnetic-field mapping with impedance-method dosimetry [Ikuyo 2022][E]{field+sim}
```

**Synonym and value mapping (R-5.1-05).** Evidence values are normalized from each
record's own E wording as follows: "field/empirical", "in-situ", "campaign",
"deployment" → `field`; "bench", "bench reference", "testbed/experiment" →
`testbed`; "simulation", "numerical", "ray tracing", "computational benchmark" →
`sim`; "analytical" → `analytic`; several designs named separately are joined with
`+`, and `{mixed}` is not used anywhere because every record separates its designs.
Technique synonyms are normalized once here and used consistently in
`synthesis.md`: kriging = Gaussian-process/universal-kriging interpolation;
mMIMO = massive MIMO; RIS = reconfigurable intelligent surface (RO/BO = reflective-only/
beamforming-only); IPD = incident power density; psSab = peak spatial absorbed power
density; MRT = maximum-ratio transmission; EMF = RF-EMF; SDR = software-defined radio.

**Not-drawn note (R-5.3-11, R-5.3-14).** Two included papers are not drawn, grouped
by reason: **not applicable** — [López 2022] (S0118, opinion article whose E field is a
narrative, citation-based argument with no validation design) and [Bhatt 2022] (S0244,
invited narrative review whose E field is a database-search synthesis, not a validation
design). **Not reported or not accessed** — none: all 29 included studies carry
`access_status: FULL_TEXT`. Both entries keep their DELTA record and their E–T–A
vector (S0118 `Limited / Adequate / Limited`; S0244 `Limited / Limited /
Limited`) and are appraised at table level in `synthesis.md`, not treated as weak.
Following R-5.3-15, S0244's would-be category (instrument and protocol review) is
omitted because all of its included papers are not drawn, and S0118's leaf is omitted
from the "Exposure metrology procedures" category; no branch was left without a drawn
category.

**Tier accounting (R-5.3-02..R-5.3-03, R-5.3-07).** All 29 included studies are `[E]`
and 27 of them are drawn; tier precedence leaves no included paper eligible for `[A]`,
`[X]` or `[G]`. One `[X]` is placed: [Inam ul Haq 2026] (S0005), a record excluded at
full text (`not_question`) whose verification is complete (`retraction: clear`) and
whose category name states the adjacency — it is adjacent context only and
supports no claim about the window. The other three records excluded at full text
(S0120, S0121, S0123) are **not** placed: their `retraction` status is `unchecked`, so
§4.3 verification is incomplete and R-5.3-02's admission condition for `[X]` is not
met yet. No `[A]` anchors and no `[G]` grey-literature entries are placed: no backward
citation chasing or targeted lookup of a named foundational work was performed in this
run, and the class-G retrievals (ITU-R, ETSI) sit among the 91 unresolved records,
which are not drawn in any tier.

**BibTeX key mapping (R-5.3-13).** Every in-tree short form maps to one study id and
one proposed BibTeX key; the `§7` BibTeX block must emit exactly these keys with the
tier in `keywords`. Short forms use the first author of the version read and the year
recorded for the study.

| Short form | Study | Proposed key | Tier |
|---|---|---|---|
| Ben Chikha 2024 | S0003 | `benChikha2024` | evidence |
| Adda 2022 | S0021 | `adda2022` | evidence |
| Adda 2023 | S0062 | `adda2023` | evidence |
| Zheng 2026 | S0124 | `zheng2026` | evidence |
| Kumar 2024 | S0047 | `kumar2024` | evidence |
| Chiaraviglio 2023 | S0058 | `chiaraviglio2023` | evidence |
| Loh 2020 | S0139 | `loh2020` | evidence |
| Loh 2021 | S0145 | `loh2021` | evidence |
| Ramos 2022 | S0045 | `ramos2022` | evidence |
| Cui 2024 | S0092 | `cui2024` | evidence |
| Xu 2022 | S0122 | `xu2022` | evidence |
| Andriychuk 2023 | S0032 | `andriychuk2023` | evidence |
| Smith 2019 | S0150 | `smith2019` | evidence |
| Mallik 2024a | S0006 | `mallik2024a` | evidence |
| Jia 2025 | S0095 | `jia2025` | evidence |
| Inam ul Haq 2026 | S0005 | `inamulHaq2026` | adjacent |
| Salem 2024 | S0346 | `salem2024` | evidence |
| Herssens 2024 | S0367 | `herssens2024` | evidence |
| Kiouvrekis 2026 | S0247 | `kiouvrekis2026` | evidence |
| Henao 2020 | S0257 | `henao2020` | evidence |
| Delidimitriou 2026 | S0258 | `delidimitriou2026` | evidence |
| Mallik 2024b | S0297 | `mallik2024b` | evidence |
| Liu 2026 | S0306 | `liu2026` | evidence |
| Kim 2026 | S0308 | `kim2026` | evidence |
| Berisha 2026 | S0253 | `berisha2026` | evidence |
| Mootoo 2025 | S0264 | `mootoo2025` | evidence |
| Raveendran 2022 | S0323 | `raveendran2022` | evidence |
| Ikuyo 2022 | S0324 | `ikuyo2022` | evidence |
| López 2022 | S0118 | `lopez2022` | evidence (not drawn) |
| Bhatt 2022 | S0244 | `bhatt2022` | evidence (not drawn) |

**Placement accounting.** 29 included studies: 27 drawn as `[E]` leaves, 2 not drawn
(S0118, S0244), 0 unplaceable. Per level-1 branch: SDR sensing and RF-EMF metrological
quantification 15 `[E]` drawn + 1 `[X]` (16 included, 1 not drawn); Machine-learning-
assisted RF-EMF and spectrum sensing in dense IoT deployments 2 `[E]`; RF-EMF interior
mapping and selective sampling 10 `[E]` (11 included, 1 not drawn). Branch labels are
the retrieval lens recorded in each DELTA record's L field, not an eligibility
condition: two placements follow their record even though the topic of the paper
differs from the branch theme (S0253 is outdoor street-level data in the interior-
mapping branch; S0367 has no learning component in the ML-assisted branch).
The 4 full-text-excluded and 91 unresolved studies are placed in no tier; the markers
on the adjacent category claim only that nothing was included there (R-5.3-09).
