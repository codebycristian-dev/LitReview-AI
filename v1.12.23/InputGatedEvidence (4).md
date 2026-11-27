# InputGatedEvidence — Optimal Experimental Design in ERT

**LitReviewE v1.12.23 | Research date:** 2026-11-11  
**Research question:** How are Bayesian information criteria, sensitivity criteria, resolution criteria, and human-in-the-loop approaches used to guide optimal experimental design (OED) in electrical resistivity tomography (ERT)?  
**Interpretation:** bounded scoping/evidence map, not an exhaustive systematic review.

## 1. Protocol

- **completion_status:** `PROTOCOL_PARTIAL`  
- **state_valid:** `true` for the explicitly bounded curated state; source-wide search quantities are undefined, not reconstructed.  
- **verification:** `manual` (no companion LitReviewE validator ran); **state:** `file` (`state.json`, working asset).  
- **structural_verification:** manual, with programmatic row/count checks and model judgment for scientific fields.  
- **source_claim_check:** `partial` (same model inspected publisher sections and abstracts; not independently rechecked).  
- **scientific_interpretation_check:** `not_independently_checked`; **semantic_assessment:** `not_run`.

**Verification scope (manual, transparently adapted):** The optional LitReviewE companion validator did **not** run. A local script generated this report and checked its row counts and selected internal identifiers; the model checked the remaining state/gate, evidence-tier, citation and synthesis items. Retrieval, screening judgment, extracted values and scientific claims were assessed by the model alone, without independent review. This does not constitute machine validation of the full protocol.

**Frozen Phase 0.** Approved `standard` profile; window 2022-01-01 through 2026-11-11; English; journal/conference/preprint/review/technical report; `landscape` taxonomy; no max-paper cap; conditional backward+forward citation chasing (one round); `per_query_stop=20` consecutive screened no-yield hits; `bounded_limits=0.10` operational unresolved-eligibility tolerance; max two anchors per leaf and three adjacent items per branch; source diversity diagnostic only, not binding. No separate application-context coverage cells. User-approved families and level-1 branches, in order, are S1 Bayesian information, S2 sensitivity, S3 resolution and S4 human-in-the-loop.

**Eligibility.** In-window English permitted publication type + directly addresses OED-guided ERT survey or configuration selection + no exclusion/retraction. A study about ERT *inversion only*, routine fixed survey usage, or electrical impedance tomography outside the ERT context fails the direct-scope clause. Inclusion is evidence-positive; missing essential evidence is **uncertain**, not excluded. Eligibility is independent of DELTA E–T–A appraisal. Screening was by one model reviewer, calibrated on clear and borderline ERT-vs-EIT and inversion-vs-measurement-design cases, then reconsidered. This is not dual review.

### Approved sources and search access

| Class | Approved source | Applicability | Actual route | Retrieval observability | Observed reach |
|---|---|---|---|---|---|

| I | OpenAlex | S1, S2, S3, S4 | domain-restricted web search | `none` | some OpenAlex record pages accessible, but record lists not enumerable |

| P | Springer Nature | S1, S2, S3, S4 | domain-restricted web search | `none` | publisher full text accessible for selected hits |

| P | arXiv | S1, S2, S3, S4 | domain-restricted web search | `none` | no in-window matching record positively retrieved from scoped queries; source-domain result for older EIT work noted |

| G | USGS Publications | S2, S3 | domain-restricted web search | `none` | no matching source record surfaced; effective source coverage uncertain |

**Observability declaration:** all sources remained `none` as approved at G0. The search interface returned a selective, aggregated link set rather than each source's ordered/countable results. Neither retrieved-hit totals nor per-query screened/unscreened counts, rank, no-yield progress or zero-yield claims can be certified. A record page's existence is not proof of source-search coverage. The USGS and arXiv scoped searches did not give auditable in-window matching record lists; G1 is not upgraded on the basis of their Phase 0 probes.

### Query budgets and stopping

| Subtopic | Required coverage | Narrowed queries | Contingency | Total executed / ceiling | Stop |
|---|---:|---:|---:|---:|---|
| S1 Bayesian | 3 | 2 | 2 | 7 submissions / ceiling 7 distinct | **incomplete:** Q25 redundant with Q21; remaining query distinctness insufficient |
| S2 Sensitivity | 4 | 2 | 2 | 8 submissions / ceiling 8 distinct | **incomplete:** qualifying narrowed coverage not fully demonstrated (Q23 off-target) |
| S3 Resolution | 4 | 2 | 2 | 8 submissions / ceiling 8 distinct | **incomplete:** distinctness and stop requirements not certified |
| S4 Human-in-the-loop | 3 | 2 | 2 | 7 submissions / ceiling 7 distinct | **incomplete:** narrowed/HITL relevance not certified |

The **14 source/subtopic coverage submissions**, plus **8 nominal narrowed and 8 nominal contingency submissions**, were sent to the search interface. However, submission is not the same as a *distinct qualifying query*: Q25 is redundant with Q21 (the same Qiang paper), and Q23/Q17 do not establish the required sensitivity/HITL narrowing. Therefore **no branch has a certified `budget-stopped`, heuristic-saturated or `stop_not_certifiable` end condition**; all four are incomplete G1 effort obligations. There are no context cells, and arXiv/USGS source-readability remains unconfirmed. No observed no-yield counter, certified saturation, source-exhaustion assertion, or approved extension occurred. **Thirty domain-restricted strings** were submitted, plus **six out-of-protocol unrestricted general search strings** (recorded below); the latter do not count toward the approved source-query ceilings. Publisher article `open`/`find` operations were access/verification operations, not extra search-query submissions.

### Exact executed-query provenance

*All dates are 2026-11-11; access route for each query was web search restricted by a `site:` domain. The `none` source declaration makes the screened/unscreened fields unobservable. `stop reason` is therefore unobservable for each query; subtopic stops are separately declared above.*

| ID | Scope | Source | Type | Exact executed query | Date | Route | Screened | Observable unscreened | Stop |
|---|---|---|---|---|---|---|---|---|---|

| Q01 | S1 | OpenAlex | coverage | `site:openalex.org/works "electrical resistivity tomography" "Bayesian" "design" 2022..2026` | 2026-11-11 | web search | N/O (none) | N/O (none) | not observable |

| Q02 | S2 | OpenAlex | coverage | `site:openalex.org/works "electrical resistivity tomography" "sensitivity" "electrode" "design" 2022..2026` | 2026-11-11 | web search | N/O (none) | N/O (none) | not observable |

| Q03 | S3 | OpenAlex | coverage | `site:openalex.org/works "electrical resistivity tomography" "resolution" "survey design" 2022..2026` | 2026-11-11 | web search | N/O (none) | N/O (none) | not observable |

| Q04 | S4 | OpenAlex | coverage | `site:openalex.org/works "electrical resistivity tomography" "human" "interactive" "design" 2022..2026` | 2026-11-11 | web search | N/O (none) | N/O (none) | not observable |

| Q05 | S1 | Springer Nature | coverage | `site:link.springer.com/article "electrical resistivity tomography" "optimal design" 2023 OR 2024 OR 2025` | 2026-11-11 | web search | N/O (none) | N/O (none) | not observable |

| Q06 | S1 | arXiv | coverage | `site:arxiv.org/abs "electrical resistivity tomography" "Bayesian experimental design" 2022..2026` | 2026-11-11 | web search | N/O (none) | N/O (none) | not observable |

| Q07 | S2 | Springer Nature | coverage | `site:link.springer.com/article "electrical resistivity tomography" "sensitivity" "electrode configuration" 2023 2024 2025` | 2026-11-11 | web search | N/O (none) | N/O (none) | not observable |

| Q08 | S2 | arXiv | coverage | `site:arxiv.org "electrical resistivity tomography" "sensitivity" "survey design" 2022..2026` | 2026-11-11 | web search | N/O (none) | N/O (none) | not observable |

| Q09 | S2 | USGS Publications | coverage | `site:pubs.usgs.gov "electrical resistivity tomography" "sensitivity" "survey design" 2022..2026` | 2026-11-11 | web search | N/O (none) | N/O (none) | not observable |

| Q10 | S3 | Springer Nature | coverage | `site:link.springer.com/article "electrical resistivity tomography" "resolution" "survey design" 2023 2024 2025` | 2026-11-11 | web search | N/O (none) | N/O (none) | not observable |

| Q11 | S3 | arXiv | coverage | `site:arxiv.org "electrical resistivity tomography" "resolution" "optimal" 2022..2026` | 2026-11-11 | web search | N/O (none) | N/O (none) | not observable |

| Q12 | S3 | USGS Publications | coverage | `site:pubs.usgs.gov "electrical resistivity tomography" "resolution" "design" 2022..2026` | 2026-11-11 | web search | N/O (none) | N/O (none) | not observable |

| Q13 | S4 | Springer Nature | coverage | `site:link.springer.com/article "electrical resistivity tomography" "expert" "survey" "design" 2022..2026` | 2026-11-11 | web search | N/O (none) | N/O (none) | not observable |

| Q14 | S4 | arXiv | coverage | `site:arxiv.org "electrical resistivity tomography" "interactive" "survey design" 2022..2026` | 2026-11-11 | web search | N/O (none) | N/O (none) | not observable |

| Q15 | S1 | Springer Nature | narrowed | `2022 2023 2024 2025 optimal survey design electrical resistivity tomography Bayesian information gain ERT site:link.springer.com` | 2026-11-11 | web search | N/O (none) | N/O (none) | not observable |

| Q16 | S3 | Springer Nature | narrowed | `2024 2025 2026 "optimized" "electrode" "ERT" site:link.springer.com/article` | 2026-11-11 | web search | N/O (none) | N/O (none) | not observable |

| Q17 | S4 | arXiv | narrowed | `site:arxiv.org/abs geophysical resistivity tomography adaptive experimental design electrode` | 2026-11-11 | web search | N/O (none) | N/O (none) | not observable |

| Q18 | S1 | arXiv | narrowed | `site:arxiv.org/pdf geoelectrical electrical resistivity tomography optimal experimental design` | 2026-11-11 | web search | N/O (none) | N/O (none) | not observable |

| Q19 | S2 | USGS Publications | narrowed | `site:pubs.usgs.gov "electrical resistivity tomography" "survey design" 2024` | 2026-11-11 | web search | N/O (none) | N/O (none) | not observable |

| Q20 | S3 | USGS Publications | contingency | `site:usgs.gov "electrical resistivity tomography" "optimized" "electrode" 2025` | 2026-11-11 | web search | N/O (none) | N/O (none) | not observable |

| Q21 | S1 | OpenAlex | contingency | `site:openalex.org/works "Optimized arrays for electrical resistivity tomography survey using Bayesian experimental design"` | 2026-11-11 | web search | N/O (none) | N/O (none) | not observable |

| Q22 | S3 | OpenAlex | narrowed | `site:openalex.org/works "Optimized experimental design strategies for ERT monitoring of transient flow processes"` | 2026-11-11 | web search | N/O (none) | N/O (none) | not observable |

| Q23 | S2 | OpenAlex | narrowed | `site:openalex.org/works "Quantitative phenotyping of crop roots with spectral electrical impedance tomography"` | 2026-11-11 | web search | N/O (none) | N/O (none) | not observable |

| Q24 | S3 | OpenAlex | contingency | `site:openalex.org/works "A Review on Applications of Time-Lapse Electrical Resistivity Tomography"` | 2026-11-11 | web search | N/O (none) | N/O (none) | not observable |

| Q25 | S1 | OpenAlex | contingency | `site:openalex.org/works "Optimized arrays" "Bayesian experimental design" Qiang Shi Kang` | 2026-11-11 | web search | N/O (none) | N/O (none) | not observable |

| Q26 | S2 | Springer Nature | contingency | `site:link.springer.com/article "electrical resistivity tomography" "adaptive" "Jacobian" "electrode" 2022..2026` | 2026-11-11 | web search | N/O (none) | N/O (none) | not observable |

| Q27 | S2 | OpenAlex | contingency | `site:openalex.org/works "sensitivity" "optimized" "resistivity tomography" 2024` | 2026-11-11 | web search | N/O (none) | N/O (none) | not observable |

| Q28 | S4 | Springer Nature | narrowed | `site:link.springer.com/article "ERT" "interactive decision" "electrode placement" 2022..2026` | 2026-11-11 | web search | N/O (none) | N/O (none) | not observable |

| Q29 | S4 | OpenAlex | contingency | `site:openalex.org/works "resistivity tomography" "human-in-the-loop" "survey"` | 2026-11-11 | web search | N/O (none) | N/O (none) | not observable |

| Q30 | S4 | arXiv | contingency | `site:arxiv.org/abs "ERT" "expert-guided" "electrode" geophysics` | 2026-11-11 | web search | N/O (none) | N/O (none) | not observable |

**Replication caution:** Search strings are exact records of submissions, but results were aggregated by the search interface; rerunning later may retrieve different links. No source-returned record counts or ordered hit lists are claimed. Q25 repeats the target work in Q21 and is flagged `redundant` in state rather than counted as a new distinct query; source observation and qualifying narrowed query counts remain uncertifiable.

#### Supplemental queries outside the approved source plan (not approved coverage)

During verification/exploration, six **unrestricted** searches were also executed. This was a protocol deviation, recorded rather than hidden. No paper discovered solely by these queries was automatically included; Han, Menzel and Qu remain unadmitted leads. Source-returned counts/order/stops are not observable.

| ID | Exact submitted query | Date | Route | Count / stop |
|---|---|---|---|
| S01 | `"Optimized arrays for electrical resistivity tomography survey using Bayesian experimental design" doi methods` | 2026-11-11 | unrestricted web search (unapproved) | not observable |
| S02 | `"electrical resistivity tomography" "optimal experimental design" 2024 2025 Bayesian sensitivities` | 2026-11-11 | unrestricted web search (unapproved) | not observable |
| S03 | `"electrical resistivity tomography" "human-in-the-loop" survey design` | 2026-11-11 | unrestricted web search (unapproved) | not observable |
| S04 | `"electrical resistivity tomography" "expert-in-the-loop" electrode acquisition` | 2026-11-11 | unrestricted web search (unapproved) | not observable |
| S05 | `"Utilizing NWCR optimized arrays for 2D ERT survey" details results DOI` | 2026-11-11 | unrestricted web search (unapproved) | not observable |
| S06 | `"optimized arrays" "electrical resistivity tomography" "2024" "2025" design resolution` | 2026-11-11 | unrestricted web search (unapproved) | not observable |

### Conditional citation chasing

| Branch | Trigger decision | Actual route and candidates | Incompleteness |
|---|---|---|---|
| S1 | Bayesian EIG not covered by initial included methods: triggered | Backward reference in Dimech (2022) → Qiang (2022), E04 | Seed-reference work and forward citing lists not comprehensively executed |
| S2 | NWCR / sensitivity-vs-resolution terminology fragmentation: triggered | Backward reference in Akingboye (2025) → Abdullah (2022), E05 | Other eligible seed directions and forward citing lists not completed |
| S3 | Compare-R / noise-weighted Compare-R terminology fragmentation: triggered | Backward reference in Akingboye (2025) → Abdullah (2022), E05 | Other eligible seed directions and forward citing lists not completed |
| S4 | Local screened subset has no included seed; global low-yield trigger **undetermined** | Not feasible: no in-scope included seed | Cannot establish zero-yield from source-level counts |

One bounded backward reference lookup per identifiable cited work was performed; this does **not** fulfill all required backward/forward seeds. Missing forward-list work is an **effort obligation**, rather than being reported as a successful chase. No candidate from a second citation hop was admitted. No per-seed `no_yield_limit` stop is observable.

### Curated screening ledger summary

The source-wide retrieved-hit count, duplicates, total unique retrieval denominator, source-level unscreened hits, and source-wide reconciliation equations are **`undefined_by_environment`**. Separately, a deliberately bounded set of identifiable studies was actually examined and can be counted:

| Unit (curated inspected subset only) | Observed |
|---|---:|
| Unique studies individually assessed | 17 |
| Stage-1 exclusions (named clause) | 10 |
| Advanced to stage 2 | 7 |
| Stage-2 exclusions | 2 |
| Stage-2 unresolved in this curated set | 0 |
| Eligible before cap | 5 |
| Cap-not-selected | 0 |
| Included | 5 |

Curated-only reconciliation: `17 = 10 + 7`, `7 = 2 + 0 + 5`, `5 = 5 + 0`. This is **not** a reconciliation over all results that could have been returned by the approved sources. The two full-text exclusions were EIT/sEIT-not-ERT (Michels 2024) and no documented OED objective despite adaptive field spacing (Alao 2024). Stage-1 exclusions include out-of-window papers and works on inversion or general ERT applications without objective-driven survey selection; study-level evidence remains in working state.

**Unresolved-eligibility bound:** approved tolerance `0.10`, operational, **not a reliability guarantee**. In the identifiable curated subset, unresolved `0/17`; the required source-wide numerator/denominator and fraction are `undefined_by_environment`. Accordingly **compliance with `bounded_limits` is not assessable**, not presumed. The unsupported coverage of S4 and the incomplete source pools could be consequential; no missing paper is represented as excluded or included.

**Publisher-family distribution among five included studies:** Springer Nature 3; Society of Exploration Geophysicists 1; Elsevier 1. Three families, largest share 60%; nonbinding under the approved standard profile.

### Gates and completion

| Gate | Status | Basis |
|---|---|---|
| G0 Protocol | PASS | User approved exact scope, sources, `none` observability and budgets |
| G1 Retrieval | **FAIL / incomplete** | Search submissions cannot be certified as distinct/narrowed per §4.2; arXiv/USGS hit coverage not auditable; six extra general searches outside frozen sources; citation chasing incomplete |
| G2 Screening | PASS for curated subset only; source-wide bounded | Explicit deduplicated sampled studies/dispositions, but global pool undefined |
| G3 Extraction | PASS for 5 E-tier records | DELTA + non-exclusionary E–T–A; missing full-text portions marked `Not accessed` |
| G4 Synthesis | PASS for bounded five-paper set | Citation/tree IDs reconcile; unassessed branch marked |
| G5 Delivery | **PARTIAL** | Structural delivery complete, but G1 effort obligations prevent protocol-met label |

**Unmet obligations — effort:** (1) recover auditable source records/coverage for the approved arXiv and USGS routes or seek an approved waiver/substitute; (2) finish the one-round backward/forward chasing for all required feasible seeds; (3) verify/re-execute qualifying **distinct** narrowed and contingency queries for the four branches (Q25 is redundant, Q23 and Q17 fail clear approved-family narrowing), subject to approval before exceeding any distinct-query ceiling; (4) the six out-of-plan general searches are logged as a **deviation**, and expanded publisher/index discovery for their leads requires an approved protocol amendment; (5) if a new accessible counter source becomes available, amend the frozen observability classification only with approval.

**Unmet obligations — bounded:** (1) all thirty approved-source query submissions lack source-side ordered counts, screened/unscreened totals and per-query yield under frozen `none` observability; (2) source-wide pool and unresolved fraction are `undefined_by_environment`; (3) Qiang 2022 and Abdullah 2022 have `unchecked` retraction status after publisher-access failures, not treated as retracted.

**Recorded limits (do not independently change status):** this review is a **selective evidence map** under one model screener; no original paper's empirical claim was independently reproduced. Publisher abstract/index material for E04/E05 was accessible but complete publisher full text was not obtained. Ancillary general/verification lookups found *Menzel et al.* (DOI `10.1093/gji/ggaf523`), *Han et al.* (`10.1029/2025WR040444`) and *Qu et al.* (`10.3390/geosciences16050182`). These are relevant **unadmitted discovery leads**, not `[E]` evidence, not included in the paper table, and cannot justify an in-window conclusion under the frozen discovery plan. They need an approved retrieval-route amendment. Citation year on Menzel differs between online-first 2025 and volume 2026. Retracted works were not knowingly included; a source accessibility failure does not prove clear retraction status. Completion status is based on execution obligations, not on scientific reliability.

## 2. Taxonomy tree

`[E]` = eligible in-window study. Evidence annotations: `{sim}` synthetic/analytical numerical validation, `{field}` field/empirical test. Included methodological reviews with evidence-design `Not applicable` are **not drawn** and appear below.

```text
Optimal Experimental Design (OED) in electrical resistivity tomography
├── S1. Bayesian information criteria
│   └── Expected information gain / entropy objectives
│       └── Relative entropy with simulated quadrupoles [Qiang 2022][E]{sim}
├── S2. Sensitivity criteria
│   └── Noise-weighted sensitivity / Compare-R updates
│       └── Noise-Weighted Compare-R (NWCR) [Abdullah 2022][E]{field}
├── S3. Resolution criteria
│   ├── Resolution-matrix-guided configuration selection
│   │   ├── Bayesian vs Compare-R resolution comparison [Qiang 2022][E]{sim}
│   │   └── Noise-weighted Compare-R imaging [Abdullah 2022][E]{field}
│   └── Target-specific synthetic array evaluation
│       └── Foundation-geometry array selection [Eissa 2025][E]{sim}
└── S4. Human-in-the-loop approaches
    └── — not assessed (incomplete coverage)
```

**Synonym mapping:** CR = Compare-R; NWCR = noise-weighted Compare-R; *measurement protocol*, *measurement scheme* and *four-electrode configuration subset* are acquisition-design synonyms here; *model resolution* and *sensitivity* remain distinct objectives even where combined.

**Included but not drawn:** `Not applicable` evidence-design — [Dimech 2022] and [Akingboye 2025] (methodological reviews, not original tests). `Not accessed` / `Not reported` evidence-design — none. No `[A]`, `[X]` or `[G]` tiers were admitted because their verification/retraction and applicable citation-chase obligations were not fully executed. Omission is not a field-level claim of absence.

## 3. Literature review

### Context

Geophysical ERT survey design chooses electrode locations, current-potential measurement combinations and acquisition schedules, subject to geometry, noise, depth and time budgets. The objective differs from inversion: **experimental design chooses what to measure before or during acquisition**, whereas inversion estimates resistivity after data are observed. The included in-window reviews note that optimized quadrupole selection seeks a practical compromise between spatial resolution, the number of measurements and temporal update frequency [Dimech, 2022; Akingboye, 2025].

### S1. Bayesian information criteria

#### Expected information gain and entropy

Qiang et al. [2022] frame measurement selection for a target region using Bayesian experimental design and relative entropy interpreted as expected information gain. Their scheme evaluates candidate measurements without needing the full model-resolution-matrix computation, and exploits superposition of simulated two-electrode responses to form four-electrode measurement responses. On synthetic static/time-lapse examples, they report resolution broadly comparable to Compare-R, improved response to imposed noise, and reduced computational cost by up to **38% in 2-D** and **89% in 3-D**. These are **authors' reported synthetic-study results**, not an independent benchmark. Because only the abstract could be inspected through publisher/index routes, posterior-prior specification and full uncertainty tests remain `Not accessed` in the E–T–A record.

The Bayesian-design criterion should not be conflated with Bayesian *inversion*: optimizing the posterior of a model using already acquired data does not automatically optimize which quadrupoles to acquire. This distinction was enforced at screening.

### S2. Sensitivity criteria

#### Noise-weighted sensitivity and Compare-R

In ERT, a sensitivity/Jacobian row describes how a selected apparent-resistivity datum responds locally to model-resistivity variations. The approved evidence includes noise-weighted Compare-R measurement selection, which uses this sensitivity information to evaluate model-resolution changes when candidate quadrupoles are added [Abdullah, 2022]. The included reviews summarize electrode spacing, geometric layout, sensitivity and data quality as interdependent practical design considerations [Dimech, 2022; Akingboye, 2025].

Abdullah et al. [2022] compare NWCR-optimized datasets with conventional dipole-dipole and Wenner–Schlumberger surveys at two Penang sites. Their abstract reports better agreement for optimized arrays with a low-shear-wave-velocity weakness zone at one site and with a borehole-constrained granitic interface at the other. These field comparisons provide application evidence but do not isolate each sensitivity/noise-weight term independently; full implementation and variability details were not accessed.

### S3. Resolution criteria

#### Model-resolution-based array selection

Model-resolution-aware methods favor quadrupoles that improve the recoverability of model cells in an area of interest. In the inspected sources, this is operationalized through Compare-R and noise-weighted derivatives, contrasted with Bayesian information gain [Qiang, 2022; Abdullah, 2022]. Resolution improvement is not interchangeable with model accuracy: the design is conditional on an assumed model, electrode geometry, noise model and inverse regularization. Dimech et al. [2022] describe the competing temporal costs of dense time-lapse acquisition; Akingboye [2025] describes optimized arrays and perimeter geometries.

#### Target-specific forward/inverse simulation

Eissa et al. [2025] simulate ERT responses to buried foundations and compare five established arrays. Their simulations suggest dipole-dipole for particular footing geometries and pole-based arrays for pile targets; the study reports **3–24%** error in estimated foundation-base positions. This is useful for **site-specific pre-survey array selection**, though it is not the same as an automated combinatorial quadrupole optimizer. The study itself points to limits from 2-D approximation, omitted topography and geological heterogeneity.

### S4. Human-in-the-loop approaches

#### Not assessed (incomplete coverage)

No source-qualified eligible **human-in-the-loop ERT-OED study** was admitted from the curated set. This does **not** establish an empty research field: the source-wide search pool and this branch's low-yield trigger are unobservable. Expert choice among fixed arrays, human interpretation of inversion results and feedback from an *algorithm* are distinct from an explicit workflow in which expert input modifies acquisition choices. Formal HITL criteria and human-in-the-loop validation therefore remain an **open search obligation**, not a supported zero-evidence conclusion.

### Cross-cutting findings

- **Different objective functions:** Bayesian information gain targets expected informativeness [Qiang, 2022]; Compare-R favors incremental recoverable model resolution [Abdullah, 2022]; target-specific simulations compare the imaging behavior of a small set of conventional arrays [Eissa, 2025]. These are not equivalent mathematical objectives.
- **Noise and physical feasibility matter:** noise-aware array selection can outperform otherwise reasonable conventional choices in specific field settings [Abdullah, 2022]; long-term monitoring faces electrode-contact, depth, geometric and acquisition-time constraints [Dimech, 2022]. The sampled designs do not share a standardized benchmark.
- **Evidence designs differ:** Qiang and Eissa provide mainly synthetic testing; Abdullah includes two field cases; the two reviews support terminology and method lineage but are not direct head-to-head OED trials [Qiang, 2022; Eissa, 2025; Abdullah, 2022; Dimech, 2022; Akingboye, 2025]. Their outcomes should not be quantitatively pooled.
- **Appraisal is descriptive:** inadequate access to full algorithm details in an abstract-only study is marked `Not accessed`, never called evidence of a method's inadequacy.

### Open challenges

Consistent benchmarking would require identical candidate electrode pools, noise models, acquisition budgets and inversion settings. A practical comparison should report information gain or posterior covariance, sensitivity distribution, resolution/point-spread behavior, acquisition duration and field feasibility **on the same test cases**. In this bounded review, a rigorous HITL decision-loop study remains unassessed. The results are limited by the frozen source plan and incomplete citation chasing, so neither publication trends nor claimed absence of studies can be inferred.

### Conclusion

Within the **five inspected and admitted publications**, ERT-OED is supported principally by Bayesian information gain, Jacobian/sensitivity-informed optimized configurations, and model-resolution-targeted designs. Bayesian design and Compare-R can select different configurations under different objectives, with noise and measurement time affecting practical performance. Evidence on explicit human-in-the-loop OED was **not established by this run**; resolving that branch and formally broadening publisher coverage require further approved searches. The scientific adequacy and comprehensiveness of the literature remain undetermined while `PROTOCOL_PARTIAL`.

## 4. Next-search worklist

**Open work**
- Complete forward/backward citation lists for seeds E01–E03 and identified candidates; investigate E04/E05 publisher full text and retraction metadata.
- Submit an amendment to admit the independently discovered Menzel, Han and Qu papers through the relevant publisher routes.

**Gaps**
- S4 human-in-the-loop remains *unassessed*, with incomplete retrieval; no conclusion about absence of literature.
- S1 Bayesian optimization has only synthetic original evidence in this admitted set; independent field validation remains unassessed.

**Terms to try**
- `noise-weighted Compare R`; `measurement protocol`; `crosswell`; `model resolution`; `forward modelling`.

**Where to look**
- Geophysics, Geophysical Journal International, Water Resources Research and Geosciences (only after source changes are approved).

## 5. Paper table — DELTA and E–T–A

`E` = evidence design (not grade). Non-exclusionary `E/T/A` labels respectively indicate evidence adequacy, method transparency and assessment adequacy. “Not accessed” indicates material unavailable under abstract-level access and is not a negative quality finding.

| ID / reference | Authors, year, venue, publication type, peer-review status | D / E | L / T | A — findings and limitations | E–T–A appraisal (source-grounded) | Access / identifier |
|---|---|---|---|---|---|---|

| **E01** A Review on Applications of Time-Lapse Electrical Resistivity Tomography Over the Last 30 Years: Perspectives for Mining Waste Monitoring [doi](https://doi.org/10.1007/s10712-022-09731-2) | Adrien Dimech et al.; 2022; Surveys in Geophysics; review; peer-reviewed | D: Time-lapse ERT for long-term environmental and mine-waste monitoring; E: `Not applicable` | S2, S3; T: Review of acquisition protocols, sensitivity and spatial/temporal resolution | Identifies trade-off between number of quadrupoles and time-lapse temporal resolution (§4). **Limits:** Broad narrative/systematic application review, not an original head-to-head OED experiment. | Limited: Secondary synthesis and cited examples, no direct controlled OED validation; §4; Adequate: Surveys and explains electrode layout, protocol and monitoring constraints; §2.2 and §4; Limited: No unified quantitative cross-paper OED comparison; §4 | `FULL_TEXT`; DOI `10.1007/s10712-022-09731-2` |

| **E02** Electrical and seismic refraction methods: Fundamental concepts, current trends, and emerging machine learning prospects [doi](https://doi.org/10.1007/s44288-025-00169-8) | Adedibu Sunny Akingboye; 2025; Discover Geoscience; review; peer-reviewed | D: Geophysical ERT with seismic methods; survey-array design; E: `Not applicable` | S2, S3; T: Overview of Compare-R and noise-weighted optimized perimeter/line arrays | Describes sensitivity, array noise and resolution factors in optimized ERT acquisition (§3.2). **Limits:** Broad joint ERT/SRT review; no original OED experiment in reviewed §3.2. | Limited: Method comparison described through prior studies, not a new experimental OED test; §3.2; Adequate: Array families and optimization mechanisms are identified; §3.2; Limited: Comparisons lack harmonized uncertainty quantification; §3.2 | `FULL_TEXT`; DOI `10.1007/s44288-025-00169-8` |

| **E03** 2D Numerical Modelling of Electrical Resistivity Tomography to Optimise Detection of Former Building Foundations on Brownfield Sites [doi](https://doi.org/10.1007/s10706-025-03398-3) | Raad Eissa et al.; 2025; Geotechnical and Geological Engineering; journal article; peer-reviewed | D: Shallow foundations at brownfield sites; E: `sim` | S3; T: Forward-inverse synthetic assessment of Wenner, Wenner-Schlumberger, pole-pole, pole-dipole, dipole-dipole arrays | Array suitability varies by footing/piling target; foundation-base localization error reported as 3–24% (§4). **Limits:** 2D synthetic geometry, simplified topography, field transfer not demonstrated. | Adequate: Five arrays and multiple foundation geometries evaluated in forward/inverse simulations; abstract, §4; Adequate: Array definitions, geometry and inversion workflow disclosed; methods; Limited: Target-specific simulated comparison; field transfer and topography remain untested; §4 | `FULL_TEXT`; DOI `10.1007/s10706-025-03398-3` |

| **E04** Optimized arrays for electrical resistivity tomography survey using Bayesian experimental design [doi](https://doi.org/10.1190/geo2021-0408.1) | Siyuan Qiang, Xiaoqing Shi, Xueyuan Kang, André Revil; 2022; Geophysics; journal article; peer-reviewed | D: Static and time-lapse synthetic ERT, including 2D/3D configurations; E: `sim` | S1, S3; T: Bayesian expected information gain / relative entropy; superposition to evaluate quadrupoles | Comparable resolution to Compare-R, stronger reported noise robustness; computational reduction up to 38% (2D) and 89% (3D) (abstract). **Limits:** Accessible abstract reports synthetic experiments; full methodological settings not accessed. | Limited: Synthetic comparison and noise perturbations described in accessible abstract; publisher abstract; Not accessed: Full implementation details and derivations unavailable in inspected text; Limited: Resolution, noise and cost outcomes reported in abstract; uncertainty/parameter-level settings not accessed | `ABSTRACT_ONLY`; DOI `10.1190/geo2021-0408.1` |

| **E05** Utilizing NWCR optimized arrays for 2D ERT survey to identify subsurface structures at Penang Island, Malaysia [doi](https://doi.org/10.1016/j.jappgeo.2021.104518) | Fathi M. Abdullah et al.; 2022; Journal of Applied Geophysics; journal article; peer-reviewed | D: Two 2D ERT field surveys in Penang, Malaysia; E: `field` | S2, S3; T: Noise-Weighted Compare-R (NWCR) optimized quadrupoles versus DD and Wenner–Schlumberger | NWCR imaging better aligned with shear-wave interpretation and borehole-derived granitic surface than selected conventional arrays (abstract). **Limits:** Two case studies; full evaluation protocol and statistical uncertainty not accessed. | Adequate: Two field cases cross-compared with geophysical/borehole references; abstract; Not accessed: Full implementation settings, noise-weighting details unavailable; Limited: Qualitative + borehole/shear-wave corroboration; controlled uncertainty not accessible | `ABSTRACT_ONLY`; DOI `10.1016/j.jappgeo.2021.104518` |

**Study-level disclosure:** E04 and E05 passed eligibility on positive abstract metadata, but full publisher articles were inaccessible (publisher 403). Their methodological E–T–A details are deliberately qualified; the full-text route was attempted and the DOI/index fallback used. The three Springer records were inspected in page text. The manuscript years shown are publisher/index publication years, not inferred from DOI digits.

## 6. BibTeX — single bibliographic source of truth

```bibtex
@article{Dimech2022,
  author = {Dimech, Adrien and Cheng, Lizhen and Chouteau, Michel and Chambers, Jonathan and Uhlemann, Sebastian and Wilkinson, Paul and Meldrum, Philip and Mary, Benjamin and Fabien-Ouellet, Gabriel and Isabelle, Anne},
  title = {A Review on Applications of Time-Lapse Electrical Resistivity Tomography Over the Last 30 Years: Perspectives for Mining Waste Monitoring},
  journal = {Surveys in Geophysics}, year = {2022}, volume = {43}, pages = {1699--1759},
  doi = {10.1007/s10712-022-09731-2}, url = {https://doi.org/10.1007/s10712-022-09731-2}, keywords = {evidence}
}
@article{Akingboye2025,
  author = {Akingboye, Adedibu Sunny},
  title = {Electrical and seismic refraction methods: Fundamental concepts, current trends, and emerging machine learning prospects},
  journal = {Discover Geoscience}, year = {2025}, volume = {3}, number = {87},
  doi = {10.1007/s44288-025-00169-8}, url = {https://doi.org/10.1007/s44288-025-00169-8}, keywords = {evidence}
}
@article{Eissa2025,
  author = {Eissa, Raad and Pringle, Jamie K. and Jones, Glenda and Stimpson, Ian G. and Dulaimi, Anmar},
  title = {2D Numerical Modelling of Electrical Resistivity Tomography to Optimise Detection of Former Building Foundations on Brownfield Sites},
  journal = {Geotechnical and Geological Engineering}, year = {2025}, volume = {43}, number = {420},
  doi = {10.1007/s10706-025-03398-3}, url = {https://doi.org/10.1007/s10706-025-03398-3}, keywords = {evidence}
}
@article{Qiang2022,
  author = {Qiang, Siyuan and Shi, Xiaoqing and Kang, Xueyuan and Revil, Andre},
  title = {Optimized arrays for electrical resistivity tomography survey using Bayesian experimental design},
  journal = {Geophysics}, year = {2022}, volume = {87}, number = {4}, pages = {E189--E203},
  doi = {10.1190/geo2021-0408.1}, url = {https://doi.org/10.1190/geo2021-0408.1}, keywords = {evidence}
}
@article{Abdullah2022,
  author = {Abdullah, Fathi M. and Loke, Meng H. and Nawawi, Mohd and Abdullah, Khiruddin and Younis, Abdellatif and Arisona, Arisona},
  title = {Utilizing NWCR optimized arrays for 2D ERT survey to identify subsurface structures at Penang Island, Malaysia},
  journal = {Journal of Applied Geophysics}, year = {2022}, volume = {196}, pages = {104518},
  doi = {10.1016/j.jappgeo.2021.104518}, url = {https://doi.org/10.1016/j.jappgeo.2021.104518}, keywords = {evidence}
}
```
