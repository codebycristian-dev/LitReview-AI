# Informative: open questions in the inherited rules

This file is **not** part of the assembled normative corpus and it changes no obligation. It records tensions found while splitting the monolithic 1.12.23 document into the phase-scoped corpus. They are inherited, not introduced: the register conversion deliberately changed no semantics, so each tension is preserved as found and left for an explicit, separately approved decision.

Line references point at the frozen inherited document, `v2/_source/LitReviewE_v1.12.23.md`.

## OQ-1 — Citation-chasing seed circularity

`v2/_source/LitReviewE_v1.12.23.md:228` requires trigger evaluation once, after the initial keyword-screening pass and **before** any chasing. `v2/_source/LitReviewE_v1.12.23.md:232` defines the seeds as *included* surveys and reviews plus up to three other *included* studies. Triggers 1 is defined on stage-1 yield, but triggers 2 and 3 are defined on included status (`:223`–`:224`), which the seeds themselves determine. The rule "screening of subsequently discovered records does not recursively activate further chasing" (`:228`) bounds the recursion but does not remove the ordering dependency.

Affected rule IDs: `R-4.6-11`, `R-4.6-14`, `R-4.6-06`–`R-4.6-09`.

## OQ-2 — The `per_query_stop` counter over lists that have no order

`v2/_source/LitReviewE_v1.12.23.md:234` applies the §4.2 `per_query_stop` counter independently for each citation-chase seed, while §4.2 defines that counter over the source-returned order (`:167`, `R-4.2-27`). A reference list or a citing-works list carries no source-returned order. The inherited text patches this only for counters the declared level does not expose.

Affected rule IDs: `R-4.6-17`, `R-4.6-18`, `R-4.2-27`.

## OQ-3 — Three markers defined, four terminal strings emitted

`v2/_source/LitReviewE_v1.12.23.md:332`–`:336` defines marker choice as an ordered list of exactly three markers. `v2/_source/LitReviewE_v1.12.23.md:342` then introduces a fourth terminal string for a branch whose included papers are all not drawn, `— included studies not drawn (see note)`, and the rendering example at `:357`–`:358` shows markers attached after `[G]` and `[X]` leaf lines. An implementation that reads only the ordered list emits the gap marker where the specification intends the not-drawn string.

Affected rule IDs: `R-5.3-08`, `R-5.3-15`, `R-7-59`.

## OQ-4 — Appraisal input boundary versus evidence need

`v2/_source/LitReviewE_v1.12.23.md:262` requires the assessment to be derived from DELTA fields **E**, **T** and **A** only, while `:270` requires "a short source-grounded rationale and an accessible evidence locator (section/page/URL when available)". The locator and the rationale necessarily come from the inspected source, which is outside E, T and A.

Affected rule IDs: `R-5.1.1-04`, `R-5.1.1-06`.

## OQ-5 — A field consumed by a rule is mutable by a later step

`v2/_source/LitReviewE_v1.12.23.md:256` lowers the access status of a paper whose relevant part could not be read. That lowered access status then determines the `Not accessed` appraisal label (`:270`) and is checked by G3 for consistency (`:274`, `R-3.1-47`). The order in which the mutation is applied therefore decides the verdict of a gate.

Affected rule IDs: `R-5.1-06`, `R-5.1.1-06`, `R-3.1-47`.

## OQ-6 — A manual verification cannot machine-check its own log

`v2/_source/LitReviewE_v1.12.23.md:114` permits `verification: manual`, and `:121` requires the same observable checks "conservatively" when no executable validator is available. `R-3.1-68` inherits that, and `R-3.1-56` lets a manually checked run reach `PROTOCOL_MET`. The retained recomputation log (`R-3.1-73`) and the closed check set (`R-3.1-75`) make the claim auditable after the fact, and `state.schema.json` validates the log's structure when that schema is used, but nothing machine-checks that the log is *complete* or that its recorded values were actually read from the state: the same model produces the log and the claim. Making the validator mandatory for `PROTOCOL_MET`, or requiring a second party's independent recomputation, would close it; both are left for an explicit, separately approved decision. This tension is inherited from 1.12.23 and is neither introduced nor resolved by the phase split or by 2.1.0.

Affected rule IDs: `R-3.1-56`, `R-3.1-68`, `R-3.1-73`, `R-3.1-75`, `R-7-71`.
