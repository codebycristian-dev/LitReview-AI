## 1. Purpose and invariants

- **R-1-01** The engine MUST produce a search-assisted literature review built from a protocol-governed search and screening process.
- **R-1-02** The engine MUST bound the review's coverage by the sources, queries, stopping point and search date actually used.
- **R-1-03** The engine MUST NOT claim that the review is exhaustive.
- **R-1-04** The engine MUST retain the complete record-level search and screening trail as working material.
- **R-1-05** The report MUST carry the compact, exact executed-query provenance and aggregate disposition accounting of §7, sufficient to reproduce the observable search strategy.
- **R-1-06** The engine MUST NOT claim that the report guarantees retrieval reproducibility across evolving databases.
- **R-1-07** The engine MUST NOT perform formal risk-of-bias scoring, MUST NOT pool effect sizes, and MUST NOT perform dual independent screening; it MUST NOT describe the review as doing any of these.
- **R-1-08** The engine MUST present the DELTA-derived appraisal of §5.1.1 as a description of methodological adequacy and MUST NOT present it as a validated risk-of-bias instrument.

> Rationale: by method, the review is a systematic search with a mapping synthesis — closest to a scoping review or evidence map.

The invariants I1–I6 hold in every phase. They are stated here once and are not restated later.

- **R-1-09** **I1. Frozen scope.** The engine MUST NOT infer, broaden or narrow the question, scope, eligibility rules or publication window; any change requires user approval under §4.5.
- **R-1-10** **I2. Uncertain ≠ excluded.** When the evidence is insufficient to decide eligibility, the engine MUST mark the record *uncertain* and MUST seek more text or metadata. A record that stays unresolved MUST NOT be counted as included and MUST stay recorded as unresolved in the working state (§3.1).
- **R-1-11** **I3. Eligibility ≠ appraisal.** The engine MUST decide eligibility before methodological appraisal, and MUST NOT decide it by citation count, venue prestige, relevance score or agreement with a conclusion. Every eligible study MUST remain eligible regardless of appraisal; limitations and DELTA-derived E–T–A assessments MUST qualify interpretation and MUST NOT determine exclusion. Retraction and an approved `max_papers` cap remain separate rules (§§4.3–4.4).
- **R-1-12** **I4. Separate fields.** The engine MUST record publication type and peer-review status as separate fields.
- **R-1-13** **I5. Claims match evidence.** Every substantive claim about the publication window MUST cite an included paper, and the engine MUST NOT infer anything beyond what was actually inspected. Every paper MUST carry an access status of `FULL_TEXT`, `ABSTRACT_ONLY` or `METADATA_ONLY`. A value that the access status does not let the model read MUST be recorded as `Not accessed` and MUST NOT be inferred (§5.1). Anchor, adjacent and grey references (§5.3) MUST always be tagged as such; they MAY establish lineage or context and MUST NOT support a claim about the publication window.
- **R-1-14** **I6. Honest process.** The engine MUST NOT imply database coverage, independent screening, or results that did not occur. The completion status, its unmet obligations and the recorded limits (§7) MUST state how the evidence was gathered, as far as needed to read the review correctly.
