---
name: literature-review-engine
description: Index of the phase-split normative specification for a protocol-gated, search-assisted literature review (an evidence map) on a stated question and scope. Read this index, then only the specification files for the phase you are executing. Delivers InputGatedEvidence.md with a tiered taxonomy tree, narrative, paper table and BibTeX.
---

# Systematic Literature Review Engine — specification index

This file is an index. It carries no normative body: every obligation lives in `spec/`, in the RFC-2119 register, and is identified by a stable rule ID.

## Metadata

| Field | Value |
|---|---|
| Skill name | `literature-review-engine` (alias `literature_review_engine`) |
| Version | 2.1.0 — phase-split normative corpus. Supersedes the monolithic 1.12.23 document; the rules, thresholds, enumerations and verbatim strings are inherited unchanged from 1.12.23 and its optional v0.6 SI-01 semantic-assessment integration, except the added manual-verification record of §3.1 and §7 (`99-revision-history.md`). The entry-point filename `LitReviewE_v2.0.0.md` is the stable index path and is not the corpus version. |
| Category | Academic research and knowledge synthesis |
| Trigger | A request to review, survey, or map the literature on a stated question or topic |
| Prerequisites | Web search and page extraction. Optional: scholarly APIs (arXiv, Crossref, Semantic Scholar, OpenAlex), code execution for deduplication and BibTeX, and a writable working file for the state (§3.1). |
| Optional execution support | LitReviewE Engine v0.6 + SI-01: SQLite evidence registry, grounded assertion checks, semantic assessment interface, and fixture-tested integration (§5.1.2, §9). Not required for the skill to run. |
| Companion validator | Optional enforcer `tools/enforce_state.py` over `state.schema.json`, called the validator in this specification. It recomputes the accounting equations and the G0–G5 gates over the working state and must report which checks it ran (§3.1). It does not perform retrieval, screening judgment or independent review. Its absence changes no obligation: the engine then performs the closed check set of §3.1 by recomputation and retains the recomputation log that §7 requires it to disclose (§3.1, §7). |
| Output | One file, `InputGatedEvidence.md` |

## How to read this specification

Progressive disclosure is deliberate. Do not load the whole corpus to execute one phase.

- Read `spec/01-purpose-invariants.md` first. Invariants I1–I6 bind **every** phase and are stated only there; no other file repeats them.
- Read `spec/02-inputs.md` once, before Phase 0.
- Then read only the files for the phase in progress, in the order of `## Execution order` below. The gates, statuses and obligation kinds in `spec/03.1-execution-assurance.md` are the exception: every phase writes into that state, so that file is the shared machine contract and is re-read at each gate.
- `spec/08-example.md` and `spec/99-revision-history.md` are informative and carry no normative rules.
- `spec/informative-open-questions.md` records known tensions in the inherited rules. It is not part of the assembled corpus and it changes no obligation.

## Normative register

The corpus uses RFC 2119 keywords, in uppercase only, with these meanings:

- **MUST / MUST NOT** — an obligation whose violation invalidates delivery. A failed `[V]` item of the Final check means `state_valid = false`.
- **SHOULD / SHOULD NOT** — an obligation with a stated default that the approved protocol may override; the override is recorded in the protocol, and changing it after G0 requires §4.5 approval.
- **MAY** — a genuinely optional capability. Its absence is not an unmet obligation unless the approved protocol made it binding.

The actor is **the engine**: the agent executing this specification. Prose that describes the skill in the third person is rationale, not obligation.

Every obligation carries a stable rule ID of the form `R-<section>-<nn>`, for example `R-4.2-07`. The section part mirrors the specification section the rule lives in, and the number ascends in document order within that section. Rule IDs are stable identifiers: they may be cited, tested and checked mechanically, and they are never renumbered by an editorial change.

Non-normative content is marked, never mixed: a `> Rationale:` blockquote explains a rule without obliging anything, and table rows state data rather than obligations.

Assembly is mechanical. `tools/build_spec.py` concatenates `spec/` in the order below and verifies the invariants of this register:

- every line that carries an uppercase register keyword also carries a rule ID, except table rows, fenced blocks and rationale blockquotes;
- rule IDs are well formed, unique, and ascending within their section;
- every heading of the inherited corpus is present with the same rank and text, so section numbers and the cross-references `§3.1`, `§4.2`, `§4.6`, `§7` remain valid;
- this section map matches the assembly order.

Run `python3 tools/build_spec.py --check` to verify all of it.

## Section map

| Section | File | What it governs |
|---|---|---|
| §1 | `01-purpose-invariants.md` | Purpose and the frozen invariants I1–I6 that bind every phase |
| §2 | `02-inputs.md` | The inputs, their requiredness, and the defaults presented for approval at G0 |
| §3 | `03-phase0-protocol.md` | Phase 0: the protocol, the eligibility rule, and the stop-and-wait gate |
| §3.1 | `03.1-execution-assurance.md` | Working state, gates G0–G5, obligation kinds, statuses, verification, the manual recomputation log, recovery |
| §3.2 | `03.2-execution-profiles.md` | `standard` and `extended` effort profiles and their waivers |
| §4 | `04-phase1-search.md` | Phase 1: source classes, queries and stopping, deduplication, screening, cap |
| §4.5 | `04.5-protocol-changes.md` | How an approved protocol may change |
| §4.6 | `04.6-citation-chasing.md` | Optional citation chasing, its triggers and its execution |
| §5 | `05-phase2-extraction.md` | Phase 2: the DELTA record, its appraisal, and the optional SI-01 assessment |
| §5.2 | `05.2-synthesis.md` | What synthesis must cover |
| §5.3 | `05.3-taxonomy-tree.md` | Tree levels, citation tiers, markers, annotations, rendering |
| §6 | `06-phase3-drafting.md` | Phase 3: the draft outline and its condensation rule |
| §7 | `07-output-contract.md` | The output contract, the disclosure blocks, the accounting schema, the manual verification line, the Final check |
| §8 | `08-example.md` | Informative worked Phase-0 input |
| §9 | `09-integration.md` | Optional executable integration, preflight and regression expectations |
| Revision history | `99-revision-history.md` | Informative revision note |

## Execution order

| Step | Gate | Files that govern it | Output of the step |
|---|---|---|---|
| Protocol | G0 | §1, §2, §3, §3.2, §4.5 | Approved protocol; no search before approval |
| Retrieval | G1 | §3.1, §4, §4.2, §4.6 | Executed queries, coverage cells, chase outcomes |
| Screening | G2 | §4.3, §4.4 | One final disposition per unique study, plus unresolved records |
| Extraction | G3 | §5, §5.1.1, §5.1.2 | One DELTA record and one E–T–A vector per included study |
| Synthesis | G4 | §5.2, §5.3 | Tree placements and the narrative map |
| Delivery | G5 | §6, §7 | `InputGatedEvidence.md` with its status, scope line and accounting |

A step may not start before its gate is evaluated against recorded state (§3.1). A gate that fails is recorded as an unmet obligation or a bounded item, never as a silent pass.
