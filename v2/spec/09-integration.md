## 9. Optional executable integration and regression expectations

> Rationale: the normative requirements in §§1–8 can be executed manually or with suitable tools. The companion **LitReviewE Execution Engine v0.6 + SI-01** provides a partial implementation, not a replacement for this skill. Its persistent SQLite registry can associate retrieved text, exact evidence spans and semantic assessments with studies and DELTA fields. Its `semantic.py` evaluator interface is dependency-injected; the shipped controlled tests use fixture responses. An installed evaluator must be explicitly configured, calibrated on expert-reviewed claims, and evaluated for false-supported and overgeneralized interpretations before relying on unattended scientific interpretation. The engine has not demonstrated dependable live OpenAlex connectivity in the reported environment, nor complete taxonomy and G0–G5 certification.

**Integration preflight.**

- **R-9-01** The engine MUST check database integrity, stable study/document IDs, access-status compatibility, evaluator availability, assessor provenance, source hash freshness and explicit protocol authorization before any automated operation.
- **R-9-02** If a check fails, the engine MUST block the affected automated operation and MUST record an unmet obligation or limitation using §3.1; it MUST NOT fabricate evidence or claim a completed review.
- **R-9-03** An unavailable SI-01 evaluator alone MUST NOT invalidate an otherwise properly executed human-grounded review.

**SI-01 regression suite.**

- **R-9-04** The engine MUST exercise these ten cases when SI-01 is integrated: (1) directly supported claims; (2) overgeneralization requiring qualification or insufficient status; (3) source contradiction; (4) unavailable necessary details; (5) empty rationale rejection; (6) model/human status separation; (7) source mutation invalidation; (8) contradictory studies retained and qualified; (9) full DELTA requirements; and (10) missing qualification rejection.
- **R-9-05** The engine MUST include all existing coverage, screening, I1–I6 and G0–G5 consistency tests, and MUST report fixture, live connectivity, semantic-accuracy and independent-review outcomes separately; a passing fixture suite alone MUST NOT imply scientific accuracy.

**Delivery contract.**

- **R-9-06** `InputGatedEvidence.md` MUST remain the **only review deliverable**; working SQLite ledgers, test reports and source caches remain execution assets unless separately requested.
- **R-9-07** Status and verification disclosures MUST follow §§3.1 and 7.
