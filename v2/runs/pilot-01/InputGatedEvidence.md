# InputGatedEvidence — pilot-01

**Completion status: `PROTOCOL_MET_BOUNDED`** · **`state_valid: true`** · **`verification: machine`** · **state medium: `file`** (`state.json`, schema `state.schema.json`)

The validator (enforce_state.py, 1.0.0) checked: C01, C02, C03, C04, C05, C06, C07, C08, C09, C10, C11, C12, C13, C14, C15, C16, C17, C18. The model recomputed from the state the structure, gates, coverage, counts, IDs, tier constraints and Markdown/BibTeX integrity items that the validator did not report. No check covered retrieval, screening judgment, or the factual accuracy of extracted values and claims; the model made those judgments and no independent reviewer checked them.

## 1. Protocol

**Approved at G0** by the user, unchanged from the presented protocol. Execution profile: `standard`. Waived class: **G** (reason: no regional, thesis or standards source is planned for this reduced-scope pilot; approved at G0).

**Sources by class and route.** Class I: OpenAlex (`direct`), `retrieval_observability: ordered_counts`, declared from a connectivity probe (`meta.count` plus an ordered `results` list). Class P: arXiv (`direct`), `ordered_counts`, declared from a connectivity probe (`opensearch:totalResults`). Class G: none, waived.

**Citation chasing.** Mode `conditional`. Per-subtopic trigger decisions: *Stochastic Resonance* — `not triggered` (7 eligible included seeds found by keyword retrieval; no uncovered approved method family; no terminology fragmentation recorded; no lineage requirement in the protocol). *POMDP-based methods* — `not triggered` (1 eligible included seed; the approved family `POMDP / belief-state sensing policies` is represented; no lineage requirement). No chasing round ran, so no chasing obligation arises.

**Included studies per publisher family.** IEEE — 3. Research Square — 1. Two families, one of them at 75%, so the set is *source-concentrated*; diversity is a reported diagnostic in `standard` and not a binding gate, and a concentrated set is not evidence that other publishers have nothing to add.

**Eligibility rule applied.** Inside the 2022–2026 window; in English; of an included publication type; directly addresses the question within the scope; not covered by a stated exclusion. Two clauses were exercised in calibration. First, the exclusion *Deep-learning optimization* (`context`) was read as covering papers whose sensing or allocation method **is** a deep-learning/DRL optimiser, not papers that merely use a classifier downstream of a resonance detector; that reading is why `10.1109/tccn.2023.3287236` was retained as eligible while `10.1109/lcomm.2024.3384387` was excluded. Second, a preprint and its version of record would have been linked as one study; no such pair occurred.

**Search provenance** — one row per executed distinct query:

| ID | Exact string | Subtopic | Source | Date | Route | Screened | Unscreened (observable) | Stop reason |
|---|---|---|---|---|---|---|---|---|
| Q-SR-01 | stochastic resonance spectrum sensing | Stochastic Resonance | OpenAlex | 2026-11-14 | direct | 8 | 0 | source_exhausted (page 2 screened separately) |
| Q-SR-01P2 | stochastic resonance spectrum sensing [page 2] | Stochastic Resonance | OpenAlex | 2026-11-14 | direct | 7 | 0 | source_exhausted |
| Q-SR-02 | all:"stochastic resonance" AND all:"spectrum sensing" | Stochastic Resonance | arXiv | 2026-11-14 | direct | 0 | 0 | source_exhausted |
| Q-SR-03 | stochastic resonance IoT spectrum sensing | Stochastic Resonance | OpenAlex | 2026-11-14 | direct | 0 | 0 | source_exhausted |
| Q-SR-04 | bistable stochastic resonance detector spectrum sensing | Stochastic Resonance | OpenAlex | 2026-11-14 | direct | 1 | 0 | source_exhausted |
| Q-PO-01 | POMDP spectrum sensing | POMDP-based methods | OpenAlex | 2026-11-14 | direct | 8 | 0 | source_exhausted (page 2 screened separately) |
| Q-PO-01P2 | POMDP spectrum sensing [page 2] | POMDP-based methods | OpenAlex | 2026-11-14 | direct | 8 | 0 | source_exhausted |
| Q-PO-02 | all:POMDP AND all:"spectrum sensing" | POMDP-based methods | arXiv | 2026-11-14 | direct | 0 | 0 | source_exhausted |
| Q-PO-03 | POMDP IoT spectrum sensing | POMDP-based methods | OpenAlex | 2026-11-14 | direct | 1 | 0 | source_exhausted |
| Q-PO-04 | belief state POMDP spectrum sensing | POMDP-based methods | OpenAlex | 2026-11-14 | direct | 3 | 0 | source_exhausted |
| Q-PO-05 | partially observable Markov decision process spectrum access | POMDP-based methods | OpenAlex | 2026-11-14 | direct | 8 | 0 | no_yield_limit |
| Q-PO-06 | POMDP based spectrum sensing policy belief [contingency: spelling variant] | POMDP-based methods | OpenAlex | 2026-11-14 | direct | 1 | 0 | no_yield_limit |

No citation-chase table: no chasing ran. Aggregate observed counts: 45 retrieved hits, 7 duplicate hits merged, 38 unique studies identified, 0 left unscreened at stage 1, 38 screened at title/abstract, 28 stage-1 exclusions, 10 advanced to stage 2, 0 full-text exclusions, 2 unresolved, 8 eligible before the cap, 4 cap-not-selected, 4 included.

**Per-query screening-depth disclosure.** Approved `per_query_stop`: 8 consecutive screened no-yield results. Two queries stopped at that operational limit (`Q-PO-05`, `Q-PO-06`); no extension was requested. Neither source was unobservable, so both carried full counters. No query estimated hits it could not see. A `no_yield_limit` stop is an operational decision only and is not a statement of scientific adequacy, completeness, or exclusion of unscreened studies.

**Unresolved-eligibility disclosure.** Approved `bounded_limits`: `max_fraction = 0.10`, an operational tolerance and not an evidentiary guarantee. Observed numerator 2, denominator 38 unique studies screened at title/abstract, ratio **0.0526**, bound not exceeded. The two unresolved records are `10.1016/j.phycom.2025.102704` (*potentially consequential*: it is the only POMDP-specific spectrum-prediction paper retrieved, and its absence could reshape the POMDP branch) and `10.1109/icct56141.2022.10073446` (*not shown consequential*: cross-layer Bayesian reinforcement learning whose abstract does not establish a belief-state formulation). Attempted resolution for both: index abstract sought (none retrievable for the first), publisher page not reachable without subscription; no further approved route existed. Neither is counted as included or excluded. A compliant proportion is not proof of trustworthy or comprehensive evidence.

**Query-budget disclosure.** *Stochastic Resonance*: ceiling 7 = 3 mandatory (2 sources + 1 context cell) + 2 narrowed + 2 contingency; used 5 (3 coverage, 1 narrowed, 1 contingency); stopped on the **heuristic saturation indicator** — `Q-SR-03` and `Q-SR-04` were two consecutive distinct queries adding no yield, and the narrowed query `Q-SR-04` added the approved method family `Stochastic-resonance detectors`. *POMDP-based methods*: ceiling 7, composition identical; used 7 (3 coverage, 2 narrowed, 2 contingency); stopped on the same indicator — `Q-PO-05` and `Q-PO-06` added no yield after `Q-PO-04` reset the counter, and `Q-PO-05` was the narrowed query carrying the approved family. No mandatory coverage cell was left unexecuted, no contingency query exceeded the approved two, and no ceiling was exceeded. A saturation stop is not evidence of scientific search adequacy.

**Assurance.** `structural_verification: machine` (18 checks). `source_claim_check: not_independently_checked`. `scientific_interpretation_check: not_independently_checked`. `semantic_assessment: not_run` (SI-01 not used). `PROTOCOL_MET_BOUNDED` does not imply that factual or interpretive verification happened.

**Unmet obligations.** None.

**Recorded limits** (these do not change the status): abstract-level access for all four included studies, and metadata-only access for `Pulkkinen 2024`; identifier-derived years, venues and author lists; single-model screening with no independent reviewer; no `[A]`, `[X]` or `[G]` citation placed, so the landscape tiers are empty; a `max_papers` cap of 4 with 4 eligible records not selected, so the included set may be incomplete; a source-concentrated publisher distribution.

## 2. Taxonomy tree

```text
How are stochastic methods used in spectrum sensing?
├── Stochastic Resonance
│   ├── Resonance-based detection
│   │   ├── Adaptive bistable stochastic resonance detector (low-SNR sensing) [Liu 2023][E]{sim}
│   │   └── Monostable SR with SOM neural network [He 2024][E]{sim}
│   └── Cooperative fusion
│       └── Static spectrum fusion weighting under SR [Serdar 2025][E]{sim}
└── POMDP-based methods
    └── — included studies not drawn (see note)
```

Not-drawn note. *Not accessed* (metadata-only access, so the E field could not be read): `[Pulkkinen 2024]`. No included paper is in the *not reported* or *not applicable* group.

Synonym mapping. `SR` = stochastic resonance; `SOM` = self-organizing map; `SSFW` = static spectrum fusion weighting; `POMDP` = partially observable Markov decision process.

## 3. Literature review

**Stochastic resonance in detection.** The SR branch of this small set is methodological rather than comparative: three of the four included studies propose a resonance-based detector for low-SNR spectrum sensing and evaluate it in simulation. `[Liu 2023]` builds an adaptive bistable SR detector aimed at low-SNR sensing; `[He 2024]` pairs monostable SR with a self-organizing map for the decision stage, so the resonance stage is followed by a learned classifier; both report detection improvements in simulation only. Neither paper's abstract reports a field deployment or a hardware testbed, and neither compares against a common baseline from a shared dataset, so the reported gains are not comparable across the two studies on the evidence inspected.

**Fusion under resonance.** `[Serdar 2025]` is the one study in the set that pushes against the trend: it revisits static spectrum fusion weighting under SR and reports that its performance degrades under nonstationary noise perturbations. That is a qualifying finding for the branch above — if fusion weighting degrades exactly where resonance detectors are most useful, aggregate cooperative gains may be smaller than single-detector results suggest. The preprint status and the abstract-only access both limit how far this can be pushed.

**Belief-state methods.** One included study, `[Pulkkinen 2024]`, is a partially observable model-based learning approach for ISAC resource allocation. Its abstract was not retrievable from the index and the full text was not accessible, so no claim is made about it beyond its title and venue. The POMDP branch therefore rests on a single unread record, and this report does not characterise it.

**Gaps.** Retrieval reached 45 hits and 38 unique studies, and 28 of those were excluded at title/abstract as off-topic — the majority of them unrelated material that the index surfaced at lower relevance. The arXiv queries returned nothing for either subtopic, and the context queries returned nothing new. The search therefore reached a bounded, concentrated slice of the literature, not the literature: no claim about absence is made here.

## 4. Next-search worklist

**Open work**
- `10.1016/j.phycom.2025.102704` — POMDP spectrum prediction; abstract not retrievable, impact tagged *potentially consequential*.
- `10.1109/icct56141.2022.10073446` — cross-layer Bayesian RL; belief-state formulation unestablished.

**Gaps**
- The *POMDP-based methods* branch has no drawn `[E]` citation: its single included paper is not drawn because access was metadata-only.
- The *Resonance-based detection* and *Cooperative fusion* categories have no comparative or field evidence: every drawn citation is `{sim}`.

**Terms to try**
- belief-state policy, point-based POMDP, spectrum prediction, partially observable, fusion weighting, nonstationary noise.

**Where to look**
- Research Square and IEEE conference proceedings dominated the retrieved set; a class-I index with abstract coverage (Semantic Scholar, Crossref) and one regional or theatre repository would broaden the publisher families beyond the two observed here.

## 5. Paper table

| ID | Title | Authors | Year | Venue | Publication type | Peer-review status | D | E | L | T | Key finding | Limitations | E–T–A appraisal | Access status | Identifier |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1 | A Novel Detector Based on Adaptive Bistable Stochastic Resonance for Spectrum Sensing at Low Signal-to-Noise Ratios | Jin Liu; Zan Li; Qiguang Miao | 2023 | NaNA 2023 | conference paper | peer-reviewed | CR spectrum sensing at low SNR | sim | Stochastic Resonance; detection at low SNR | adaptive bistable stochastic resonance detector | an adaptive bistable SR detector is proposed to improve detection at low SNR, evaluated in simulation | simulation-only evidence; abstract truncated in the index, so baselines and datasets are not inspectable | E Adequate; T Limited; A Limited | ABSTRACT_ONLY | 10.1109/nana60121.2023.00019 |
| E2 | Spectrum Sensing Based on Stochastic Resonance and SOM Neural Network | Jing He; Bingfeng Zheng; Yonghua Wang | 2024 | ICACI 2024 | conference paper | peer-reviewed | low-SNR spectrum decisions | sim | Stochastic Resonance; decision accuracy | monostable SR followed by a self-organizing map | a monostable SR plus SOM pipeline is proposed to recover detection performance in low-SNR conditions | simulation-only; the learned decision stage is not ablated in the inspected abstract | E Adequate; T Limited; A Limited | ABSTRACT_ONLY | 10.1109/icaci60820.2024.10537014 |
| E3 | Performance Degradation of Static Fusion under Stochastic Resonance: Revisiting the SSFW Method | Hasan Serdar | 2025 | Research Square | preprint | not peer-reviewed | SR-based spectrum sensing fusion | sim | Stochastic Resonance; cooperative fusion | static spectrum fusion weighting (SSFW) | SSFW efficiency holds in stable noise but degrades under nonstationary noise perturbations | preprint status; no peer review; abstract-only access | E Adequate; T Limited; A Limited | ABSTRACT_ONLY | 10.21203/rs.3.rs-7637977/v1 |
| E4 | Partially Observable Model-Based Learning FOR ISAC Resource Allocation | Petteri Pulkkinen; Visa Koivunen | 2024 | ICASSP 2024 | conference paper | peer-reviewed | Not accessed | Not accessed | POMDP-based methods | Not accessed | Not accessed | Not accessed: abstract not retrievable from the index and full text not accessible | E Not accessed; T Not accessed; A Not accessed | METADATA_ONLY | 10.1109/icassp48485.2024.10448312 |

## 6. BibTeX

```bibtex
@inproceedings{liu2023adaptive,
  author    = {Liu, Jin and Li, Zan and Miao, Qiguang},
  title     = {A Novel Detector Based on Adaptive Bistable Stochastic Resonance for Spectrum Sensing at Low Signal-to-Noise Ratios},
  booktitle = {International Conference on Networking and Network Applications (NaNA)},
  year      = {2023},
  pages     = {64--71},
  doi       = {10.1109/nana60121.2023.00019},
  keywords  = {evidence}
}

@inproceedings{he2024som,
  author    = {He, Jing and Zheng, Bingfeng and Wang, Yonghua},
  title     = {Spectrum Sensing Based on Stochastic Resonance and SOM Neural Network},
  booktitle = {International Conference on Advanced Computational Intelligence (ICACI)},
  year      = {2024},
  pages     = {87--92},
  doi       = {10.1109/icaci60820.2024.10537014},
  keywords  = {evidence}
}

@misc{serdar2025ssfw,
  author    = {Serdar, Hasan},
  title     = {Performance Degradation of Static Fusion under Stochastic Resonance: Revisiting the SSFW Method},
  year      = {2025},
  publisher = {Research Square},
  doi       = {10.21203/rs.3.rs-7637977/v1},
  keywords  = {evidence}
}

@inproceedings{pulkkinen2024isac,
  author    = {Pulkkinen, Petteri and Koivunen, Visa},
  title     = {Partially Observable Model-Based Learning for ISAC Resource Allocation},
  booktitle = {IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)},
  year      = {2024},
  pages     = {12996--13000},
  doi       = {10.1109/icassp48485.2024.10448312},
  keywords  = {evidence}
}
```

Every in-tree citation resolves to an entry above. No `[A]`, `[X]` or `[G]` citation was placed, so no anchor, adjacent or grey entry appears.

**Final check.** All `[V]` items confirmed against the recorded state; the two `[C]` items (query provenance completeness, coverage and stopping) pass with the provenance table and the budget disclosure above. `state_valid = true`, gates G0–G5 recorded and mechanically supported, and the derived completion status agrees with the label printed at the top of this document (R-3.1-50).
