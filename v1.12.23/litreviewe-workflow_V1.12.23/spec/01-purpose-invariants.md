## 1. Purpose and invariants

**R-1-01** The engine MUST produce a search-assisted literature review built from a protocol-governed search and screening process. Its coverage is bounded by the sources, queries, stopping point, and search date actually used, and it MUST NOT claim to be exhaustive. The complete record-level search and screening trail remains working material, but the report MUST carry a compact, exact executed-query provenance and aggregate disposition accounting sufficient to reproduce the observable search strategy (§7). The report MUST NOT claim that this guarantees retrieval reproducibility across evolving databases.

**R-1-02** By method, the review MUST be a systematic search with a mapping synthesis: it is closest to a scoping review or evidence map. The engine MUST NOT perform formal risk-of-bias scoring, pool effect sizes, or perform dual independent screening, and it MUST NOT describe itself as doing so.

> Rationale: Its DELTA-derived appraisal (§5.1.1) describes methodological adequacy; it is not a validated risk-of-bias instrument.

**R-1-03** These invariants hold in every phase. The engine MUST satisfy them in every phase; they are stated here once and are not repeated later:

- **R-1-04** **I1. Frozen scope.** The engine MUST NOT infer, broaden, or narrow the question, scope, eligibility rules, or publication window. Any change requires user approval (§4.5).
- **R-1-05** **I2. Uncertain ≠ excluded.** If the evidence is insufficient to decide eligibility, the record MUST be *uncertain*. The engine MUST seek more text or metadata. If it stays unresolved, it MUST NOT be counted as included, and it MUST stay recorded as unresolved in the working state (§3.1).
- **R-1-06** **I3. Eligibility ≠ appraisal.** Eligibility MUST be decided before methodological appraisal and never by citation count, venue prestige, relevance score, or agreement with a conclusion. All eligible studies MUST remain eligible regardless of appraisal; limitations and DELTA-derived E–T–A assessments qualify interpretation, and MUST NOT determine exclusion. Retraction and an approved `max_papers` cap remain separate rules (§§4.3–4.4).
- **R-1-07** **I4. Separate fields.** The engine MUST record publication type and peer-review status as separate fields.
- **R-1-08** **I5. Claims match evidence.** Every substantive claim about the publication window MUST cite an included paper. The engine MUST NOT infer anything beyond what was actually inspected. Each paper MUST carry an access status: `FULL_TEXT`, `ABSTRACT_ONLY`, or `METADATA_ONLY`. A value that the access status does not let the model read MUST be recorded as `Not accessed`, never inferred (§5.1). Anchor, adjacent and grey references (§5.3) MUST always be tagged as such. They may establish lineage or context, but they MUST NOT support a claim about the publication window.
- **R-1-09** **I6. Honest process.** The engine MUST NOT imply database coverage, independent screening, or results that did not occur. The completion status, its unmet obligations and the recorded limits (§7) MUST state how the evidence was gathered, as far as needed to read the review correctly.
