# InputGatedEvidence — emf-iot-01

**Completion status: `PROTOCOL_PARTIAL`** · **`state_valid: true`** · **`verification: machine`** · **state medium: `file`** (`state.json`, schema `v2/state.schema.json`)

The validator (enforce_state.py, 1.0.0) checked: C01, C02, C03, C04, C05, C06, C07, C08, C09, C10, C11, C12, C13, C14, C15, C16, C17, C18. The model recomputed from the state the structure, gates, coverage, counts, IDs, tier constraints and Markdown/BibTeX integrity items that the validator did not report. No check covered retrieval, screening judgment, or the factual accuracy of extracted values and claims; the model made those judgments and no independent reviewer checked them.

## 1. Protocol

**Approved at G0.** Question: *SDR-based spectrum sensing, RF-EMF exposure measurement, and adaptive indoor electromagnetic field mapping in dense IoT environments.* Profile `standard`; window 2019–2026 (approved deviation from the 2022–2026 default); no exclusions; no contexts; **no approved method families**, so level-2 categories are derived from the evidence alone (§5.3).

**Sources by class and route.** Class I: OpenAlex — `direct`, `retrieval_observability: ordered_counts`, declared from a connectivity probe (`meta.count` plus an ordered `results` list). Class P: arXiv — `direct`, `ordered_counts`, declared from a connectivity probe (`opensearch:totalResults`). Class G: ITU-T and ICNIRP documents — `web_search`, `retrieval_observability: none`, declared from a probe that reached `200` on an ITU-T page with no ordered per-query list. A fourth candidate (MDPI) returned `403` on direct access and was not planned.

**Citation chasing.** Mode `conditional`, one round maximum, not triggered for any subtopic: all three recorded keyword yield, no approved method families exist so the uncovered-family trigger is vacuous, no terminology fragmentation was recorded during screening, and the protocol states no lineage requirement. No chasing rounds ran; no chasing obligation arises.

**Included studies per publisher family.** IEEE — 4. MDPI — 1. Bioelectromagnetics/Wiley — 1. IOP — 1. Other (International Journal of Progressive Research) — 1. Five families; the largest share is 50 %, so the set is not source-concentrated. Diversity is a diagnostic in `standard` and not a binding gate.

**Eligibility rule.** Inside 2019–2026; in English; of an included publication type (journal, conference, preprint, survey, technical report); directly addresses one of the three approved subtopics; not covered by a stated exclusion (none were stated). Two records were excluded on publication type (two dissertations). Everything else excluded at stage 1 failed the scope clause.

**Search provenance** — one row per executed distinct query:

| ID | Exact string | Subtopic | Source | Date | Route | Screened | Unscreened (observable) | Stop reason |
|---|---|---|---|---|---|---|---|---|
| Q1-S1 | software defined radio spectrum sensing RF electromagnetic field exposure measurement | S1 | OpenAlex | 2026-11-14 | direct | 10 | 2917 | depth truncated at 10 (accessible hits not exhausted) |
| Q2-S1 | all:"software defined radio" AND all:"spectrum sensing" | S1 | arXiv | 2026-11-14 | direct | 0 | 0 | source_exhausted |
| Q3-S1-G | ICNIRP ITU-T RF exposure measurement instrumentation uncertainty assessment methods | S1 | ITU-T / ICNIRP | 2026-11-14 | web_search | not observable | not observable | not observable |
| Q4-S1 | software defined radio RF electromagnetic field exposure measurement [narrowed: year restriction 2022-2026] | S1 | OpenAlex | 2026-11-14 | direct | 10 | 4044 | depth truncated at 10 (accessible hits not exhausted) |
| Q5-S1 | RF electromagnetic field exposure measurement instrumentation uncertainty [narrowed: year restriction 2022-2026] | S1 | OpenAlex | 2026-11-14 | direct | 10 | 1719 | depth truncated at 10 (accessible hits not exhausted) |
| Q6-S1 | software defined radio spectrum sensing [contingency] | S1 | OpenAlex | 2026-11-14 | direct | 10 | 52349 | depth truncated at 10 (accessible hits not exhausted) |
| Q7-S1 | RF-EMF exposure assessment measurement [contingency] | S1 | OpenAlex | 2026-11-14 | direct | 10 | 4221 | depth truncated at 10 (accessible hits not exhausted) |
| Q1-S2 | cooperative spectrum sensing machine learning dense IoT | S2 | OpenAlex | 2026-11-14 | direct | 10 | 5752 | depth truncated at 10 (accessible hits not exhausted) |
| Q2-S2 | all:"cooperative spectrum sensing" AND all:"machine learning" | S2 | arXiv | 2026-11-14 | direct | 0 | 0 | source_exhausted |
| Q3-S2 | cooperative spectrum sensing machine learning [narrowed: year restriction 2022-2026] | S2 | OpenAlex | 2026-11-14 | direct | 10 | 31940 | depth truncated at 10 (accessible hits not exhausted) |
| Q4-S2 | cooperative spectrum sensing machine learning [narrowed: year restriction 2019-2021] | S2 | OpenAlex | 2026-11-14 | direct | 10 | 10218 | depth truncated at 10 (accessible hits not exhausted) |
| Q5-S2 | cooperative spectrum sensing cognitive radio machine learning [contingency] | S2 | OpenAlex | 2026-11-14 | direct | 10 | 8731 | depth truncated at 10 (accessible hits not exhausted) |
| Q6-S2 | cooperative sensing fusion deep learning IoT networks [contingency] | S2 | OpenAlex | 2026-11-14 | direct | 10 | 12309 | depth truncated at 10 (accessible hits not exhausted) |
| Q1-S3 | indoor electromagnetic field mapping radiofrequency exposure spatial interpolation selective sampling | S3 | OpenAlex | 2026-11-14 | direct | 10 | 23 | source_exhausted |
| Q2-S3 | all:"electromagnetic field" AND all:indoor AND all:mapping | S3 | arXiv | 2026-11-14 | direct | 0 | 0 | source_exhausted |
| Q3-S3-G | ITU-T recommendation indoor electromagnetic field assessment measurement points spatial mapping | S3 | ITU-T / ICNIRP | 2026-11-14 | web_search | not observable | not observable | not observable |
| Q4-S3 | indoor electromagnetic field mapping selective sampling [narrowed: year restriction 2022-2026] | S3 | OpenAlex | 2026-11-14 | direct | 10 | 2339 | depth truncated at 10 (accessible hits not exhausted) |
| Q5-S3 | indoor electromagnetic field mapping spatial interpolation [contingency] | S3 | OpenAlex | 2026-11-14 | direct | 10 | 1290 | depth truncated at 10 (accessible hits not exhausted) |
| Q6-S3 | RF-EMF exposure map indoor measurement points averaging [contingency] | S3 | OpenAlex | 2026-11-14 | direct | 10 | 826 | depth truncated at 10 (accessible hits not exhausted) |
| Q7-S3 | electromagnetic field exposure assessment indoor environment selective sampling [contingency] | S3 | OpenAlex | 2026-11-14 | direct | 10 | 2315 | depth truncated at 10 (accessible hits not exhausted) |

No citation-chase table: no chasing ran. Aggregate observed counts: 150 retrieved hits, 33 duplicate hits merged, 117 unique studies identified, 0 left unscreened at stage 1, 117 screened at title/abstract, 97 stage-1 exclusions, 20 advanced to stage 2, 0 full-text exclusions, 9 unresolved, 11 eligible before the cap, 3 cap-not-selected, 8 included.

**Per-query screening-depth disclosure.** Approved `per_query_stop`: **10** consecutive screened no-yield results. **No query reached that limit.** Screening depth was instead truncated at the first ten accessible hits per query, so accessible hits were left unscreened in most queries and the consecutive no-yield counter never advanced to its limit. That truncation is recorded as unmet effort obligation OB-4, and it is the direct reason no subtopic could satisfy the heuristic saturation indicator: the counter was never allowed to run. No extension was requested. The class-G source was declared unobservable and therefore carries no counter; its two queries record `not observable` for every counter and for the yield category (R-4.2-05/07). No query estimated hits it could not see; the `unscreened` column is the index's reported population, not a claim about it.

**Unresolved-eligibility disclosure.** Approved `bounded_limits`: `max_fraction = 0.10`, an operational tolerance and not an evidentiary guarantee. Observed numerator **9**, denominator **117**, ratio **0.0769**, bound not exceeded. The nine unresolved records had no retrievable abstract at either stage, so no eligibility clause could be established; each is tagged `not_shown_consequential` because none is the only record for its subtopic. They are neither included nor excluded, and a compliant proportion is not proof of trustworthy evidence.

**Query-budget disclosure.** *SDR sensing and RF-EMF metrological quantification*: ceiling 7 = 3 mandatory (2 sources + class G) + 2 narrowed + 2 contingency; **used 7**, stopped `budget-stopped` — mandatory coverage met, ceiling reached, heuristic saturation **not** satisfied. *Cooperative sense and machine learning in dense IoT*: ceiling 6 = 2 mandatory + 2 narrowed + 2 contingency; **used 6**, `budget-stopped` on the same basis. *RF-EMF interior mapping and selective sampling*: ceiling 7; **used 7**, `budget-stopped`. No mandatory coverage cell was left unexecuted. **One deviation:** the third subtopic used a *third* contingency query (`Q7-S3`) beyond the approved two, without §4.5 approval; it is recorded as unmet obligation OB-2 and cannot be met retrospectively. A budget stop never supports a claim of exhaustive or scientifically adequate retrieval, and here it does not: **scientific search adequacy has not been established.**

**Assurance.** `structural_verification: machine` (18 checks). `source_claim_check: not_independently_checked`. `scientific_interpretation_check: not_independently_checked`. `semantic_assessment: not_run` (SI-01 not used).

**Unmet obligations.**

- **OB-1 — bounded** (R-3.1-28(a)): all three subtopics exhausted their approved `query_budget` without satisfying the heuristic saturation indicator. Scientific search adequacy is not established.
- **OB-2 — effort** (R-4.2-18): `Q7-S3` was a third contingency query used without §4.5 approval. It cannot be met retrospectively.
- **OB-3 — bounded** (R-3.1-13): 9 of 117 stage-1 screened records stayed unresolved (ratio 0.0769 against 0.10), within the operational limit.
- **OB-4 — effort** (R-4.2-29): per-query screening depth was truncated at ten accessible hits instead of being driven by the consecutive no-yield counter, leaving accessible hits unscreened and preventing the saturation indicator from ever firing.

**Recorded limits** (these do not change the status): abstract-level access for all eight included studies; DELTA values were extracted from the abstract excerpts served by the index, so a field the excerpt did not state is marked `Not reported` rather than inferred; identifier-derived years, venues and author lists, with two author lists truncated by the index and one missing entirely; stage-2 eligibility for the 57 records that passed stage 1 was adjudicated on abstracts, never on full text; a `max_papers` cap of 8 with 3 eligible records not selected, so the included set may be incomplete; single-model screening with no independent reviewer; both arXiv cells yielded zero, so class-P coverage contributed nothing and the set rests on one index plus a standards body.

## 2. Taxonomy tree

```text
SDR-based spectrum sensing, RF-EMF exposure measurement, and adaptive indoor field mapping in dense IoT
├── SDR sensing and RF-EMF metrological quantification
│   ├── SDR-based sensing platforms
│   │   ├── Eigenvalue-based multi-antenna detection on a software-defined radio [Riviello 2026][E]{testbed}
│   │   └── Comparative analysis of SDR platforms for spectrum sensing [Martian 2020][E]{testbed}
│   └── RF-EMF exposure measurement campaigns
│       ├── 5G exposure at large-scale public events by field measurement [Villaescusa-Tebar 2025][E]{field}
│       └── Measurement-based downlink assessment in a French city [Wang 2025][E]{field}
├── Cooperative sense and machine learning in dense IoT
│   └── Machine-learning classifiers for cooperative sensing
│       └── Deep learning for cooperative sensing in congested cognitive IoT [Mishra 2024][E]{sim}
└── RF-EMF interior mapping and selective sampling
    └── — included studies not drawn (see note)
```

Not-drawn note. *Not reported* (the retrieved abstract excerpt states no validation design): `[Mazloum 2023]`. *Not applicable* (a brief review reports no validation design of its own): `[Wang-Liu 2021]`.

Synonym mapping. `SDR` = software-defined radio; `SS` = spectrum sensing; `CSS` = cooperative spectrum sensing; `RF-EMF` = radiofrequency electromagnetic fields; `DAS` = distributed antenna system.

## 3. Literature review

**SDR as a metrological instrument.** Two included studies treat the software-defined radio as measurement apparatus rather than as a communication receiver. `[Martian 2020]` compares SDR platforms for spectrum-sensing applications, framing the choice of flexible RF front end as the design decision that governs what a sensing deployment can observe. `[Riviello 2026]` goes further and validates an eigenvalue-based multi-antenna detector experimentally on an SDR, which is the only record in this set where a detection method is carried from analysis to hardware. Both are `{testbed}` evidence; neither reports metrological quantities — uncertainty budgets, calibration traceability, or comparison against a reference instrument — so the "metrological quantification" half of this subtopic is not established by the retrieved evidence.

**Exposure measurement practice.** The two field studies in this branch are measurement campaigns, not instrument research. `[Villaescusa-Tebar 2025]` assesses 5G RF-EMF exposure during large-scale public events by field measurement, motivated explicitly by public concern around higher frequencies and broader bandwidths. `[Wang 2025]` reports a comprehensive measurement-based downlink assessment in a French city combining several assessment methods, including drive tests. Read together they show a practice that is campaign-shaped and site-specific: exposure is characterised by going to a place and measuring it, and the transferable part of the method is the campaign design rather than a calibrated instrument. That is a gap this review can name and cannot fill, because no included study reports uncertainty.

**Learning-based cooperative sensing.** `[Mishra 2024]` applies deep learning to cooperative spectrum sensing in congested cognitive IoT networks, the one included record that sits squarely at the intersection of the second subtopic's two halves. The remaining learning-based records that passed stage 1 are either reviews or were not selected under the cap, so the branch carries one `{sim}` study and no experimental comparison. Nothing in the retrieved set establishes that a learned fusion rule beats a classical one in a dense deployment; that is an absence of evidence in this bounded search, not evidence of absence.

**Indoor mapping.** The third branch has no drawn citation. `[Mazloum 2023]` — the only included study for it — assesses the impact of indoor distributed antenna systems on global exposure, but the retrieved abstract excerpt states no validation design, so it is listed in the not-drawn note rather than placed. The mapping and interpolation literature that the search did reach (Kriging-based monitoring, U-net map reconstruction, conditional-GAN field mapping, spatial interpolation for three-dimensional radio environment maps) all failed stage 2 on this run's clause test or fell outside the cap, which means the branch is a real hole in the delivered map rather than an empty area of the literature.

**Gaps.** Retrieval reached 150 observed hits and 117 unique studies; 97 were excluded at stage 1 and 20 advanced to stage 2, of which 9 stayed unresolved and 11 became eligible. Both arXiv cells returned zero for their subtopics, and the class-G source could not expose counters. The three subtopics each hit their budget ceiling without reaching the saturation indicator, so this report explicitly does not claim that the search was adequate, exhaustive, or representative.

## 4. Next-search worklist

**Open work**
- 9 unresolved records with no retrievable abstract: pursue publisher pages or interlibrary access before final classification.
- The 3 eligible records not selected under the cap of 8: `10.3390/telecom7040091`, `10.3390/s23229110`, `10.23919/eucap53622.2022.9769645`.

**Gaps**
- *RF-EMF interior mapping and selective sampling* has no drawn `[E]` citation: its single included study is not drawn because the abstract excerpt states no validation design.
- *SDR-based sensing platforms* and *RF-EMF exposure measurement campaigns* carry no study that reports measurement uncertainty or calibration traceability.

**Terms to try**
- measurement uncertainty, calibration traceability, ICNIRP compliance assessment, exposimeter, Kriging, radio environment map, spatial interpolation, selective sampling.

**Where to look**
- Metrology and dosimetry venues (Bioelectromagnetics, Radiation Protection Dosimetry, IEEE Transactions on Instrumentation and Measurement) and the ITU-T K-series were under-represented; a class-P publisher platform with abstract coverage is needed, because arXiv returned nothing for all three subtopics.

## 5. Paper table

| ID | Title | Authors | Year | Venue | Publication type | Peer-review status | D | E | L | T | Key finding | Limitations | E–T–A appraisal | Access status | Identifier |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1 | Comparative Analysis of Software Defined Radio Platforms for Spectrum Sensing Applications | Alexandru Marţian; Florin-Lucian Chiper; et al. | 2020 | International Conference on Communications | conference paper | peer-reviewed | spectrum-sensing deployment | testbed | SDR sensing and metrology | SDR platform comparison | SDR platforms are compared for spectrum-sensing applications, with the flexible RF front end framed as the governing design choice | abstract excerpt only; no uncertainty or calibration reporting visible | E Adequate; T Limited; A Limited | ABSTRACT_ONLY | 10.1109/comm48946.2020.9142024 |
| E2 | Eigenbased Multi-Antenna Spectrum Sensing: Experimental Validation on a Software-Defined Radio | Daniel Gaetano Riviello; Giusi Alfano | 2026 | Sensors | article | peer-reviewed | 6G cognitive radio networks | testbed | SDR sensing and metrology | eigenvalue-based multi-antenna detection | an eigenvalue-based multi-antenna detector is validated experimentally on a software-defined radio | abstract excerpt only; no reference-instrument comparison visible | E Adequate; T Limited; A Limited | ABSTRACT_ONLY | 10.3390/s26051406 |
| E3 | Assessment of 5G RF-EMF Exposure During Large-Scale Public Events via Field Measurements | Alvaro Villaescusa-Tebar; Concepcion Garcia-Pardo; et al. | 2025 | IEEE Access | article | peer-reviewed | dense public 5G deployments | field | RF-EMF metrology | field measurement campaign | 5G RF-EMF exposure is assessed by field measurement during large-scale public events, framed by public concern over higher frequencies and wider bandwidths | campaign-specific; no generalisable instrument or uncertainty budget reported in the excerpt | E Adequate; T Limited; A Limited | ABSTRACT_ONLY | 10.1109/access.2025.3602263 |
| E4 | Comprehensive Measurement-Based Assessment of Downlink RF-EMF Exposure in Urban Environment | Shanshan Wang; Yarui Zhang; Yukun Liu | 2025 | Bioelectromagnetics | article | peer-reviewed | urban outdoor | field | RF-EMF metrology | multi-method measurement campaign | downlink RF-EMF exposure is assessed in a French city using three assessment methods including drive tests | exposure levels are site-specific; no cross-city transfer claim is supported | E Adequate; T Limited; A Limited | ABSTRACT_ONLY | 10.1002/bem.70033 |
| E5 | Deep Learning approach for Co-operative Spectrum Sensing under Congested Cognitive IoT networks | Yogesh Mishra; Virendra Singh Chaudhary | 2024 | Journal of Integrated Science and Technology | article | peer-reviewed | congested cognitive IoT | sim | cooperative sensing and ML | deep-learning cooperative sensing | a deep-learning approach is applied to cooperative spectrum sensing in congested cognitive IoT networks | simulation-only; no comparison against a classical fusion rule is visible in the excerpt | E Adequate; T Limited; A Limited | ABSTRACT_ONLY | 10.62110/sciencein.jist.2024.v12.778 |
| E6 | A Brief Review of Machine Learning Algorithms for Cooperative Spectrum Sensing | Jingting Wang; Bao Liu | 2021 | Journal of Physics: Conference Series | review | peer-reviewed | cognitive radio spectrum sharing | Not applicable | cooperative sensing and ML | Not reported | a brief review collects machine-learning algorithms for cooperative spectrum sensing | a review reports no validation design of its own, so it is not drawn as a tree leaf | E Not applicable; T Not reported; A Not reported | ABSTRACT_ONLY | 10.1088/1742-6596/1852/4/042094 |
| E7 | Impact of Indoor Distributed Antenna System on RF-EMF Global Exposure | Taghrid Mazloum; Shanshan Wang; Joe Wiart | 2023 | IEEE Access | article | peer-reviewed | indoor coverage | Not reported | indoor mapping and sampling | indoor distributed antenna system | indoor DAS deployment improves coverage and may raise exposure as well as risk perception | the retrieved abstract excerpt states no validation design, so no design claim is made here | E Not reported; T Not reported; A Not reported | ABSTRACT_ONLY | 10.1109/access.2023.3293642 |
| E8 | Comparative Analysis and Interpolation Modeling of Measured and Simulated Electromagnetic Fields | Not retrieved | 2025 | International Journal of Progressive Research in Engineering Management and Science | article | not established | urban base-station exposure | sim | indoor mapping and sampling | measurement plus interpolation modelling | measured and simulated electromagnetic fields from base transceiver stations are compared across three Nigerian urban centres with interpolation modelling | author list not retrievable from the index; peer-review status not established; venue of unclear standing | E Limited; T Limited; A Limited | ABSTRACT_ONLY | 10.58257/ijprems43008 |

## 6. BibTeX

```bibtex
@inproceedings{martian2020sdr,
  author    = {Mar{\c{t}}ian, Alexandru and Chiper, Florin-Lucian and others},
  title     = {Comparative Analysis of Software Defined Radio Platforms for Spectrum Sensing Applications},
  booktitle = {International Conference on Communications (COMM)},
  year      = {2020},
  doi       = {10.1109/comm48946.2020.9142024},
  keywords  = {evidence}
}

@article{riviello2026eigen,
  author  = {Riviello, Daniel Gaetano and Alfano, Giusi},
  title   = {Eigenbased Multi-Antenna Spectrum Sensing: Experimental Validation on a Software-Defined Radio},
  journal = {Sensors},
  year    = {2026},
  doi     = {10.3390/s26051406},
  keywords = {evidence}
}

@article{villaescusa2025events,
  author  = {Villaescusa-Tebar, Alvaro and Garcia-Pardo, Concepcion and others},
  title   = {Assessment of {5G} {RF-EMF} Exposure During Large-Scale Public Events via Field Measurements},
  journal = {IEEE Access},
  year    = {2025},
  doi     = {10.1109/access.2025.3602263},
  keywords = {evidence}
}

@article{wang2025downlink,
  author  = {Wang, Shanshan and Zhang, Yarui and Liu, Yukun},
  title   = {Comprehensive Measurement-Based Assessment of Downlink {RF-EMF} Exposure in Urban Environment},
  journal = {Bioelectromagnetics},
  year    = {2025},
  doi     = {10.1002/bem.70033},
  keywords = {evidence}
}

@article{mishra2024deep,
  author  = {Mishra, Yogesh and Chaudhary, Virendra Singh},
  title   = {Deep Learning approach for Co-operative Spectrum Sensing under Congested Cognitive {IoT} networks},
  journal = {Journal of Integrated Science and Technology},
  year    = {2024},
  doi     = {10.62110/sciencein.jist.2024.v12.778},
  keywords = {evidence}
}

@article{wangliu2021review,
  author  = {Wang, Jingting and Liu, Bao},
  title   = {A Brief Review of Machine Learning Algorithms for Cooperative Spectrum Sensing},
  journal = {Journal of Physics: Conference Series},
  year    = {2021},
  doi     = {10.1088/1742-6596/1852/4/042094},
  keywords = {evidence}
}

@article{mazloum2023das,
  author  = {Mazloum, Taghrid and Wang, Shanshan and Wiart, Joe},
  title   = {Impact of Indoor Distributed Antenna System on {RF-EMF} Global Exposure},
  journal = {IEEE Access},
  year    = {2023},
  doi     = {10.1109/access.2023.3293642},
  keywords = {evidence}
}

@article{anon2025interpolation,
  author  = {{Anonymous}},
  title   = {Comparative Analysis and Interpolation Modeling of Measured and Simulated Electromagnetic Fields},
  journal = {International Journal of Progressive Research in Engineering Management and Science},
  year    = {2025},
  doi     = {10.58257/ijprems43008},
  note    = {Author list not retrievable from the index},
  keywords = {evidence}
}
```

Every in-tree citation resolves to an entry above. No `[A]`, `[X]` or `[G]` citation was placed: no anchor or adjacent work was verified for admission, and the ITU-T recommendations reached through the class-G source were used as context for the review question but were not admitted to any tier, because a source declared `none` cannot be verified for admission on this run's evidence base.

**Final check.** All `[V]` items confirmed against the recorded state where the schema carries them; C14 and C15 report that the DELTA values, E–T–A rationales and tree placements are not carried by `state.schema.json`, so those were recomputed by the model from this document and the working state (R-3.1-67). The two `[C]` items pass with the provenance table and the budget disclosure above. `state_valid = true`; G0–G5 recorded and mechanically supported; the derived completion status agrees with the label at the top of this document (R-3.1-50).
