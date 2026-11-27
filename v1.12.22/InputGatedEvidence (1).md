# Optimal Experimental Design in Vertical Electrical Sounding: bounded evidence map
**LitReviewE v1.12.22 | Search date: 10 November 2026 | Output: `InputGatedEvidence.md`**

## 1. Protocol
**Completion status: `PROTOCOL_PARTIAL` | `state_valid`: limited auditability, no contradicted observed sample equations | `verification: manual` | `state: file`.**

**Verification scope (manual, required wording):** "No script ran. The model checked state structure, gates, coverage, counts, IDs, tier constraints and Markdown/BibTeX integrity by recomputation from the state. Retrieval, screening judgment, and the factual accuracy of extracted values and claims were judged by the model alone and were not independently checked."

**Correction to the scope statement:** The line above describes the manual review mode, not comprehensive verification: due to batched searches, query-specific hit accounting, coverage audit, and full retrieval reconciliation could **not** be completed. A local writing script assembled the report and checked only the arithmetic of the 15 screened sample records; no LitReviewE validator ran.

- `structural_verification`: **manual (partial scope only)**. A local file-generation script checked sample arithmetic and file generation; it did **not** run the optional protocol validator.
- `source_claim_check`: **not_independently_checked**; the model inspected abstracts and selected publisher HTML, not an independent reviewer.
- `scientific_interpretation_check`: **not_independently_checked**. `semantic_assessment: not_run` (SI-01 not used).
- **Approved question:** *How is Optimal Experimental Design (OED) formulated, implemented, and evaluated in Vertical Electrical Sounding (VES)?*
- **Frozen scope:** S1 OED formulation (mathematical objectives, information/sensitivity/uncertainty criteria, constraints); S2 implementation (electrode configurations, quadripole/spacing selection, numerical optimization, acquisition); S3 evaluation (simulation/field validation, resolution, uncertainty, robustness, efficiency). General ERT and optimization *of an inversion after data collection* do not qualify without demonstrated VES experimental-design applicability.
- **Profile / limits:** `standard`; 1 January 2022–10 November 2026; English; journal articles, conference papers, preprints, reviews and technical reports; `landscape`; method families evidence-derived; no maximum paper cap; `query_budget = 6 distinct queries/S`; `per_query_stop = 20 consecutive screened no-yield results`; unresolved eligibility tolerance 0.10; `citation_chasing = conditional`, one round maximum.
- **Sources/routes:** I—OpenAlex (web-domain search; direct API not reached); P—Springer Nature (web-domain search) and ScienceDirect/Elsevier (web-domain search; direct full-page access sometimes HTTP 403); G—SciELO (web-domain search, for S1–S3; observed indexed results largely historical and/or Portuguese). No source class waived. All 12 source × subtopic combinations received a submitted query, but auditable per-query coverage cells are **not established**.
- **Prior state:** no existing run state was found; no queries or decisions reused.

### Unmet obligations (effort)
1. **G1:** Search results from multiple domain-restricted queries were returned in merged batches without per-query hit order, screened/unscreened counts, or stop reasons. The exact strings are recorded below, but counts and whether each source/subtopic coverage cell yielded observable individual query results cannot be audited.
2. **G1 / stopping:** 27 query strings were submitted against an initial allocation of 18. Since the strict distinct-query test was not logged at execution, the actual approved *distinct* ceiling compliance cannot be certified. Neither the two-distinct-no-yield saturation condition nor a formally eligible budget stop can be reconstructed. No additional query-budget amendment is implied.
3. **G2:** The 15 individually identifiable screened examples are a diagnostic subset of the pooled returned results, not a fully auditable deduplicated retrieval set. Mandatory comprehensive disposition accounting was not met.
4. **G3/G4:** No study was established as directly investigating VES-specific experimental design in the diagnostic subset. With zero included studies, DELTA appraisals and an evidence-derived level-2 taxonomy cannot be produced. This is an evidence and execution limit, not a demonstration that eligible studies do not exist.

### Recorded limits
- Some publisher pages were accessible as HTML; other ScienceDirect full pages returned HTTP 403 and were assessed from searchable abstract/excerpt text. Do not treat unavailable full text as a negative result.
- Retraction status for context-only references was not independently resolved; therefore neither is admitted as `[E]` and their retraction state is `unchecked`. No paper is described as cleared merely because no retraction was visible in a snippet.
- This is a single-reviewer model-assisted search; no independent screening, formal risk-of-bias analysis, or independent source-claim verification was performed. The DELTA E–T–A rubric is not a risk-of-bias instrument.
- Query replay at a later date can return different results. The search engine does not expose a reliable complete per-query total in these batched calls; all missing counts are marked `unknown`, never zero.

### Gates G0–G5
| Gate | Recorded outcome |
|---|---|
| G0 | PASS approved |
| G1 | FAIL per-query provenance/coverage and stop counts not auditable |
| G2 | PARTIAL: 15 diagnostic candidates assessed, not full retrieval |
| G3 | NOT APPLICABLE: 0 eligible DELTA records |
| G4 | LIMITED: no [E] evidence available for a substantive taxonomy |
| G5 | DELIVERED AS PROTOCOL_PARTIAL |

### Query-level provenance (actually submitted)
All queries below ran by **web-domain search on 2026-11-10**. A query row does not imply that one-by-one search results or counts were observed. Source-returned results were merged across each batch; `unknown` indicates genuinely unobservable attribution.

| ID | S | Source | Exact executed query | Screened hits | Unscreened observed | Stop reason |
|---|---|---|---|---:|---:|---|
| Q01 | S1 | OpenAlex | site:openalex.org/works "vertical electrical sounding" "optimal experimental design" 2022..2026 | unknown | unknown | unverified (merged batch) |
| Q02 | S2 | OpenAlex | site:openalex.org/works "vertical electrical sounding" optimization electrode spacing 2022..2026 | unknown | unknown | unverified (merged batch) |
| Q03 | S3 | OpenAlex | site:openalex.org/works "vertical electrical sounding" "sensitivity" "resolution" 2022..2026 | unknown | unknown | unverified (merged batch) |
| Q04 | S2 | Springer Nature | site:link.springer.com/article/ "vertical electrical sounding" "optimal" "electrode" 2023 2024 2025 | unknown | unknown | unverified (merged batch) |
| Q05 | S1 | ScienceDirect | site:sciencedirect.com/science/article/ "vertical electrical sounding" "optimal design" 2022 2023 2024 2025 | unknown | unknown | unverified (merged batch) |
| Q06 | S2 | SciELO | site:scielo.org "sondagem elétrica vertical" "otimização" eletrodos 2022 2024 | unknown | unknown | unverified (merged batch) |
| Q07 | S1 | Springer Nature | site:link.springer.com/article/ "vertical electrical sounding" "inversion" "optimization" 2022..2026 | unknown | unknown | unverified (merged batch) |
| Q08 | S2 | ScienceDirect | site:sciencedirect.com/science/article/ "vertical electrical sounding" "acquisition" "design" resistivity 2022..2026 | unknown | unknown | unverified (merged batch) |
| Q09 | S3 | SciELO | site:scielo.org "vertical electrical sounding" "optimization" "uncertainty" 2022..2026 | unknown | unknown | unverified (merged batch) |
| Q10 | S1 | Springer Nature | site:link.springer.com/article "Schlumberger" "optimal experimental design" "sounding" 2022 2023 2024 2025 2026 | unknown | unknown | unverified (merged batch) |
| Q11 | S2 | ScienceDirect | site:sciencedirect.com/science/article "Schlumberger sounding" "electrode spacing" "optimisation" 2023 2024 2025 | unknown | unknown | unverified (merged batch) |
| Q12 | S2 | SciELO | site:scielo.br "sondagem elétrica vertical" "espaçamento" "otimização" 2023 2024 2025 | unknown | unknown | unverified (merged batch) |
| Q13 | S3 | Springer Nature | site:link.springer.com/article "vertical electrical sounding" "uncertainty" "sensitivity analysis" 2023 2024 2025 | unknown | unknown | unverified (merged batch) |
| Q14 | S3 | ScienceDirect | site:sciencedirect.com/science/article "vertical electrical sounding" "validation" "sensitivity" 2022 2023 2024 | unknown | unknown | unverified (merged batch) |
| Q15 | S3 | SciELO | site:scielo.org "sondagem elétrica vertical" "incerteza" "resolução" 2022 2024 2025 | unknown | unknown | unverified (merged batch) |
| Q16 | S2 | SciELO | site:scielo.br/j/ "sondagem elétrica vertical" "planejamento" "2023" | unknown | unknown | unverified (merged batch) |
| Q17 | S1 | SciELO | site:scielo.org "vertical electrical sounding" "optimal survey design" | unknown | unknown | unverified (merged batch) |
| Q18 | S3 | SciELO | site:scielo.br "eletrorresistividade" "sondagem elétrica vertical" "2024" | unknown | unknown | unverified (merged batch) |
| Q19 | S1 | OpenAlex | site:openalex.org/works "experimental design" "electrical sounding" "2024" | unknown | unknown | unverified (merged batch) |
| Q20 | S2 | Springer Nature | site:link.springer.com/article "optimal" "sounding locations" "VES" "2024" | unknown | unknown | unverified (merged batch) |
| Q21 | S2 | ScienceDirect | site:sciencedirect.com/science/article "optimal" "VES locations" "survey" "2025" | unknown | unknown | unverified (merged batch) |
| Q22 | S1 | OpenAlex | site:openalex.org/works "vertical electrical sounding" "optimal sampling" 2022 2026 | unknown | unknown | unverified (merged batch) |
| Q23 | S1 | OpenAlex | site:openalex.org/works "geoelectric sounding" "experimental design" 2023 2024 | unknown | unknown | unverified (merged batch) |
| Q24 | S3 | OpenAlex | site:openalex.org/works "vertical electrical sounding" "uncertainty quantification" "electrode" 2023 | unknown | unknown | unverified (merged batch) |
| Q25 | S2 | SciELO | site:scielo.br/j/ "sondagem elétrica vertical" "eletrodos" "resistividade" | unknown | unknown | unverified (merged batch) |
| Q26 | S2 | SciELO | site:scielo.org/scielo.php "sondaje eléctrico vertical" "optimización" | unknown | unknown | unverified (merged batch) |
| Q27 | S1 | SciELO | site:scielo.org "sondeo eléctrico vertical" "diseño" "resistividad" | unknown | unknown | unverified (merged batch) |

**Search counts and stopping:** 27 raw web-query submissions (`S1=9`, `S2=11`, `S3=7`); audited distinct-query totals **unknown** (synonym, spelling and content-term conditions were not logged); approved operational ceiling 6 distinct queries per subtopic; saturation per subtopic **indeterminate**; 20-consecutive-no-yield counters not observable; actual `no_yield_limit` stops **unknown**, rather than 0. No per-query returned-hit totals were exposed. Consequently no search-adequacy or source-exhaustion claim is made.

### Citation-chasing decisions
| S | Trigger observation | Decision and feasibility |
|---|---|---|
| S1 | No verified eligible seed among the sampled candidates; complete initial-screened yield unobservable | Low-yield trigger plausible but not fully evaluable; **triggered without seed / no chase performed**. No backward or forward reference list claimed. |
| S2 | No verified eligible seed among the sampled candidates; complete initial-screened yield unobservable | Low-yield trigger plausible but not fully evaluable; **triggered without seed / no chase performed**. No backward or forward reference list claimed. |
| S3 | No verified eligible seed among the sampled candidates; complete initial-screened yield unobservable | Low-yield trigger plausible but not fully evaluable; **triggered without seed / no chase performed**. No backward or forward reference list claimed. |
A triggered condition without an included seed is not falsely recorded as a completed chase; trigger evaluation remains incomplete because the keyword-screened pool is incomplete.

### Aggregate screening account (only the identifiable, diagnostic candidate subset)
| Count / disposition | Observed sample | Universe of returned search results |
|---|---:|---|
| Retrieved search hits | unknown | unknown |
| Duplicate hits merged | unknown | unknown |
| Unique studies identified by all source queries | unknown | unknown |
| Unique studies left unscreened at title/abstract | unknown | unknown |
| Unique candidate records actually screened in diagnostic subset | 15 | unknown |
| Sample title/abstract exclusions | 11 | unknown |
| Sample advanced to stage 2 | 4 | unknown |
| Sample stage-2 exclusions: *direct OED scope criterion* | 4 | unknown |
| Sample unresolved | 0 | unknown |
| Sample eligible before cap | 0 | unknown |
| Sample eligible-not-selected | 0 | unknown |
| Sample included | 0 | unknown |

**Reconciliation limited to this sample:** 15 = 11 stage-1 exclusions + 4 stage-2 assessments; 4 = 4 stage-2 exclusions + 0 unresolved + 0 eligible; 0 eligible = 0 included + 0 capped. These are *not* global retrieval counts. Global hit/duplicate/unique equations are **not assessable** due to merged search results; no additional records were assigned dispositions from unobserved hits.

**Unresolved eligibility bound:** approved 0.10 maximum. The diagnostic subset has 0 unresolved among 15 unique screened (0/15=0); the overall search-wide numerator/denominator and ratio are **unknown**, so compliance cannot be claimed. No identifiable sample record is tagged consequential or indeterminate; this does not evaluate the untracked search remainder.

**Publisher-family distribution of included studies:** none; `included=0`. Source diversity is diagnostic (non-binding for `standard`) and cannot be evaluated at the five-paper threshold.

## 2. Taxonomy tree
The branches are the **exact approved subtopics**. No level-2 functional family is created without eligible DELTA evidence. The required incomplete-coverage markers are retained.

```text
Optimal Experimental Design (OED) in Vertical Electrical Sounding (VES)
├── S1. OED formulation in VES — not assessed (incomplete coverage)
├── S2. OED implementation in VES — not assessed (incomplete coverage)
└── S3. OED evaluation in VES — not assessed (incomplete coverage)
```

**Synonym mapping:** VES = vertical electrical sounding = 1-D resistivity/depth sounding = SEV (Portuguese/Spanish usage), where genuinely referring to the same acquisition method. This is a terminology aid, not an expansion of study eligibility. **Not-drawn included papers:** none; no included paper had a missing or inapplicable E field because none was admitted.

## 3. Literature review
### 3.1 Context
The review question concerns optimization of **which VES measurements to acquire**, for example a choice of electrode geometry, station locations, spacing schedule or acquisition budget, and evaluation of that decision. It does **not** equate optimization of a fitted layered-earth model after measurements have been taken with optimal experimental design. The distinction is an eligibility rule approved at Phase 0, not an empirical finding about the field.

Within the identifiable diagnostic candidate subset, no work was verified to meet *every* inclusion clause for a VES-specific OED formulation, implementation, or evaluation. Accordingly, the text below does not synthesize in-window methods, trends, comparative performance or contradictions that the included evidence cannot support. In particular, **zero included in the diagnostic subset is not evidence that the literature has zero relevant papers.**

### 3.2 S1 — OED formulation in VES
**Not assessed to protocol standard.** No eligible extracted study supports an account of mathematical OED objectives, information criteria or sensitivity-based design formulations for VES. No specific objective function is attributed to the reviewed literature. The required evidence would explicitly define feasible measurement choices, the optimized design criterion, noise/uncertainty assumptions and the quantity of interest.

### 3.3 S2 — OED implementation in VES
**Not assessed to protocol standard.** The diagnostic screening distinguished survey-configuration or station-selection descriptions from an explicit selection/optimization procedure for VES measurements. Without an eligible study, no implementation algorithm, acquisition geometry or measured optimization gain can be reported as literature-supported OED. A future inclusion should show the actual selection rule, feasible configurations and how it alters data acquisition relative to a declared baseline.

### 3.4 S3 — OED evaluation in VES
**Not assessed to protocol standard.** There is no included DELTA assessment supporting a comparative claim about uncertainty, resolution, sensitivity, coverage, cost, robustness or field performance of an optimized VES acquisition plan. Evaluating inversion fit on a fixed data set is analytically different from evaluating the informational value of alternative experimental designs.

### 3.5 Cross-cutting findings
The defensible result of this run is **a protocol-execution and eligibility-boundary finding**, not a field-wide scientific conclusion: search-query attribution and title/abstract screening were incomplete, and no direct OED-in-VES evidence was positively established within the diagnostic subset. Because there is no `[E]` set, strength-of-evidence rankings, longitudinal trends and contradictions are **not assessed**.

### 3.6 Open challenges
To address the original scientific question, the next protocol-compliant run needs independent per-query results (or directly paginated scholarly APIs), complete study-level de-duplication, positive eligibility ledgers, and full/abstract-level extraction that distinguishes survey design from inversion and groundwater-target decisions. Comparisons should predefine information gain, parameter resolution, noise robustness, or acquisition cost; these are **proposed assessment directions**, not reported findings of included papers.

### 3.7 Conclusion
**No defensible evidence-based answer to how OED is formulated, implemented and evaluated in VES can yet be drawn from this partial run.** Search and screening gaps prevent inference about prevalence, effectiveness, novelty or absence. The next priority is to repeat the approved source × subtopic coverage with per-query observation accounting and complete the eligibility screen, without silently loosening the approved direct-OED requirement.

## 4. Next-search worklist (proposals; no protocol amendments made)
**Open work**
- Re-execute source × subtopic searches individually or through an exportable scholarly API with stable returned-hit IDs and auditable screening counts.
- Resolve full texts for any in-window borderline measurements-design candidates before new inclusion decisions.
**Gaps**
- S1 formulation, S2 implementation and S3 evaluation are **unassessed**, not demonstrated absent.
**Terms to try**
- None extracted from included papers (the included set is empty); new synonyms would need a documented search amendment as applicable.
**Where to look**
- No additional venue can be identified from a verified included-paper cluster. A source amendment would require approval.

## 5. Paper table (DELTA)
No included studies were positively established in the diagnostic subset. Therefore there are **zero DELTA rows** and no E–T–A appraisal vectors to report. This is not a quality-based exclusion. The 15 diagnostic dispositions reside in the separate internal working state, not in this report.

| ID | Title | Authors | Year | Venue | Publication type | Peer-review status | D | E | L | T | Key finding | Limitations | E–T–A appraisal | Access status | Identifier |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| — | No included studies; no extracted record | — | — | — | — | — | — | — | — | — | — | — | — | — | — |

## 6. BibTeX
No `[E]`, `[A]`, `[X]` or `[G]` in-tree or narrative citations were admitted; hence there are **no cited entries** and no bibliography is fabricated from screened-out candidates.

```bibtex
% No admitted citations in this PROTOCOL_PARTIAL run.
```

---
**Interpretive boundary:** This document deliberately makes no substantive publication-window claims from nonincluded material. `PROTOCOL_PARTIAL` is an execution outcome under the approved skill, not evidence that OED-in-VES is absent, nor that the screened examples were poor-quality research.
