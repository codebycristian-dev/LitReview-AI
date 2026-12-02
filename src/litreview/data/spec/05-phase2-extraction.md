## 5. Phase 2: Extraction and synthesis

### 5.1 DELTA record (the extraction form)

- **R-5.1-01** The engine MUST give each included paper exactly one DELTA record, and that record MUST be the only per-paper extraction in the review, apart from the placement records used when `max_papers` binds (§4.4). It is the internal form that the tree, the paper table and the synthesis are built from.
- **R-5.1-02** DELTA is a custom schema for this skill; the engine MUST NOT present it as related to the TDWG taxonomic standard.

| Field | Content |
|---|---|
| **D** Domain | Application area, system, population, or operating context |
| **E** Evidence | Validation design: analytical, simulation, testbed/experiment, field/empirical, or mixed |
| **L** Lens | The scope subtopic, plus the specific problem addressed |
| **T** Technique | The method or model family used |
| **A** Assessment | The reported outcomes and metrics, plus a one-sentence key finding |

- **R-5.1-03** Each record MUST also carry the paper's limitations, its access status (I5), and a descriptive E–T–A methodological appraisal (§5.1.1).
- **R-5.1-04** If SI-01 is enabled, claims are governed by §5.1.2, but there MUST still be exactly one final DELTA record per included paper.
- **R-5.1-05** Fields MAY take several values. The engine MUST normalize synonyms and MUST state the mapping once, as a note under the tree.
- **R-5.1-06** The engine MUST use `Not reported` when the paper was read in the part that would hold the value and gives none; `Not accessed` when the access status (I5) does not let the model read that part (a paper whose relevant part could not be read has its access status lowered accordingly); and `Not applicable` only when the field genuinely does not apply.

### 5.1.1 DELTA-derived methodological appraisal (mandatory; non-exclusionary)

**Purpose and timing.**

- **R-5.1.1-01** The engine MUST appraise the methodological support and reporting transparency of *included* studies after eligibility screening and any `max_papers` selection (§4.4), as part of the same single DELTA record in Phase 2.
- **R-5.1.1-02** The engine MUST NOT use appraisal to decide eligibility, apply a quality cut-off, select under the cap, or alter terminal screening counts (I3).
- **R-5.1.1-03** The engine MUST present the appraisal as a calibrated descriptive aid to synthesis and MUST NOT present it as a formal risk-of-bias instrument, a validated reliability measure, or independent source verification.

**Appraisal dimensions.**

- **R-5.1.1-04** The engine MUST derive the assessment from DELTA fields **E**, **T** and **A** only. **D** characterizes domain applicability and **L** anchors scope eligibility; neither is a quality score.
- **R-5.1.1-05** The engine MUST evaluate the following criteria relative to the paper's *own* claim and type (a theoretical paper, survey or simulation MUST NOT be penalized merely for lacking a field trial):

| Dimension | Criterion | Grounding question |
|---|---|---|
| **E — Evidence adequacy** | Fit between validation design and the strength of the claims | Does the inspected analysis, simulation, testbed, field evidence, or synthesis method substantiate the claim actually made? |
| **T — Technique transparency** | Reproducibility and clarity of the method | Are assumptions, method steps, model settings, datasets/protocols or derivations reported sufficiently to understand and scrutinize the technique? |
| **A — Assessment adequacy** | Metrics, comparisons, uncertainty and limitations proportionate to claims | Do reported outcomes and comparisons support the stated conclusion, with material uncertainties and limitations disclosed or clearly identifiable? |

**Per-dimension judgments.**

- **R-5.1.1-06** The engine MUST record, for each dimension, one of `Adequate`, `Limited`, `Inadequate`, `Not reported`, `Not accessed`, or `Not applicable`, plus a short source-grounded rationale and an accessible evidence locator (section/page/URL when available).
- **R-5.1.1-07** `Adequate` means the accessible evidence substantively addresses the criterion for the claim and study type; `Limited` means a material weakness restricts interpretation without demonstrating a decisive mismatch; `Inadequate` requires affirmative evidence that the design/method/assessment cannot substantiate a material claim. `Not reported` means the relevant inspected portion provides no criterion information; `Not accessed` means the relevant portion was not available; and `Not applicable` requires a study-type-specific explanation.
- **R-5.1.1-08** The engine MUST NEVER code missingness as `Inadequate`. If a judgment cannot be substantiated, it MUST use the corresponding missingness label instead of guessing, and it MUST NOT infer absent methodological detail from metadata or an abstract.

**Aggregation and use.**

- **R-5.1.1-09** The engine MUST NOT compute an aggregate numeric quality score, rank studies by E–T–A judgment, or apply a pass/fail criterion.
- **R-5.1.1-10** The engine MUST preserve the vector `(E_appraisal, T_appraisal, A_appraisal)` and the paper's limitations, and MUST use it to qualify the strength and uncertainty of synthesis claims in §5.2, considering study design and evidence access.
- **R-5.1.1-11** Conflicting findings MUST be reported regardless of appraisal level. An `Adequate` judgment is *not* a certificate of factual correctness or low risk of bias.
- **R-5.1.1-12** For claims about the publication window, I5 still requires citations to included evidence, and the model MUST distinguish reported results from its own interpretation.

**Verification boundary.**

- **R-5.1.1-13** The working state MUST record the three labels, rationales and locators as part of the included DELTA record. G3 checks their presence and consistency with access status, and G4 checks permitted use in synthesis; neither gate verifies the scientific truth of the judgments.
- **R-5.1.1-14** An optional validator checks only mechanical properties and MUST NOT claim to certify appraisal correctness (§3.1).
- **R-5.1.1-15** The paper table MUST carry the appraisal vector and brief rationale (§7); no separate quality-exclusion counts exist.

### 5.1.2 Optional SI-01 claim–evidence semantic assessment (source-grounded integration)

**Purpose and boundary.**

- **R-5.1.2-01** Where a capable evaluator and source registry are available, SI-01 MAY evaluate whether the *interpretation* of a quotation supports a proposed DELTA field or other substantive claim. Exact-span matching establishes provenance only; it does **not** establish entailment or scientific correctness.
- **R-5.1.2-02** The engine MUST treat SI-01 as optional execution support, **not** as an additional phase, eligibility condition, quality threshold, or independent reviewer. The user-approved scope, I1–I6, study inclusion decisions, and G0–G5 requirements remain unchanged when SI-01 is unavailable.

**Input contract.**

- **R-5.1.2-03** Every assessment MUST reference a stored source document, immutable document-content hash, study ID, field, proposed claim, exact quotation and offsets/locator, accessibility status, and assessor identity/version.
- **R-5.1.2-04** The evaluator receives the claim, quotation, accessible surrounding context and locator. It MUST NOT invent unread material, MUST NOT fill `Not accessed` values from guesses, and MUST NOT upgrade abstract-only evidence into full-text knowledge.
- **R-5.1.2-05** Assessments MUST be stored separately from original assertions and historical decisions. The source registry MUST be used only for actually acquired or explicitly supplied source content.

**Support states.**

- **R-5.1.2-06** A proposed claim MUST receive `SUPPORTED`, `PARTIALLY_SUPPORTED`, `CONTRADICTED`, `INSUFFICIENT`, or `NOT_ASSESSED`, with a recorded rationale and evidence locator.
- **R-5.1.2-07** `PARTIALLY_SUPPORTED` requires an explicit, evidence-grounded narrower replacement claim.
- **R-5.1.2-08** Inconsistent, outdated or conflicting assessments MUST be surfaced and MUST block unattended use pending resolution; none MAY be silently discarded. `NOT_ASSESSED` and `INSUFFICIENT` NEVER authorize positive substantive assertions.

**Acceptance.**

- **R-5.1.2-09** In a specifically labeled `MODEL_ASSESSED` pathway, only `SUPPORTED` claims and accepted, properly qualified `PARTIALLY_SUPPORTED` claims MAY feed DELTA and synthesis. `CONTRADICTED` claims MUST be rejected or reformulated; insufficient and unassessed claims remain unresolved.
- **R-5.1.2-10** A complete DELTA record MUST still obey §5.1 missingness semantics and access restrictions. The pre-existing explicit human `REVIEWED` pathway remains separate, and a model evaluation MUST NEVER set human-review or independent-verification status.
- **R-5.1.2-11** Neither accepted model claims nor a complete SI-01 record MAY mechanically upgrade `completion_status`, G3–G5 scientific validity, `source_claim_check` to independently performed, or `scientific_interpretation_check` to independent review.

**Staleness and contradiction.**

- **R-5.1.2-12** Before using an assessment, the engine MUST compare stored claim and document hashes to the current registry; any change invalidates use until reassessment.
- **R-5.1.2-13** When different passages or included studies report contradictions, the engine MUST retain both documented findings and qualify the narrative; a check against a single supporting quotation is not sufficient for cross-study synthesis. Claims with no obtainable context remain restricted to what was accessed.

**Verification and fallbacks.**

- **R-5.1.2-14** The engine MUST record `semantic_assessment: not_run | model_assessed | human_assessed` separately from `structural_verification`, `source_claim_check`, and `scientific_interpretation_check`.
- **R-5.1.2-15** If no evaluator is available, the engine MUST run the existing evidence-grounded manual procedure or explicitly mark judgments unassessed; it MUST NOT silently treat exact quotation matches as semantic passes.
- **R-5.1.2-16** Scientific claims critical to publication remain subject to independent expert checking when available.
- **R-5.1.2-17** The engine MUST present the optional v0.6 + SI-01 software as a dependency-injected evaluator interface, *not* as a validated production scientific evaluator, and MUST NOT present its fixture tests as live semantic accuracy or independent verification.
