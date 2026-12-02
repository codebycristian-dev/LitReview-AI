# LitReview-AI-GCPDS

**A protocol-governed literature-review engine, and the machinery that makes its own completion claims checkable.**

This repository is not a paper and not a chat prompt. It is a specification corpus that defines exactly how an AI agent must run a literature review, plus a state enforcer that recomputes — from the run's own records — whether the agent's declared completion status and delivery verdict are true.

The central claim of the project is narrow and defensible: *a completion status that only the model asserts is not evidence.* Everything here exists to turn that assertion into something a third party can recompute with a Python one-liner.

### Credit and origin

Author: **codebycristian-dev**. The specification corpus, the enforcer and the runs are the author's work. The
idea — treating a literature review as a protocol that must close its own accounting — comes from the
**Grupo de Control de Procesamiento Digital de Señales (GCPDS)**, Universidad Nacional de Colombia – Sede
Manizales, which is why the name carries the suffix. The debt to the group is intellectual and it is named
here instead of being buried in an acknowledgements line. Licensed under Apache-2.0 (`LICENSE`).

---

## 1. The problem this repository answers

An LLM agent asked to "do a literature review" will produce something that looks like a review. It will have sections, numbered references, and a confident summary. What it will not have, unless forced, is:

- a **frozen protocol** decided before the search, so that scope cannot drift to fit whatever the search returned;
- a **record-level trail** from query to retrieved hit to screened record to included study, with nothing dropped silently;
- **arithmetic that closes**, so that every retrieved hit is accounted for as duplicate, excluded, unresolved, or included;
- a **status vocabulary** in which "partial" is a first-class, honest outcome rather than a failure to be edited away;
- a **verifier that disagrees** with the agent when the agent is wrong.

LitReviewE (the specification) and its enforcer (the tool) are the attempt to make those five things structural. The bet is that if the accounting cannot close, the run cannot claim completion — and a tool, not the same model that wrote the claim, has to do the closing.

---

## 2. What the method actually is (and is not)

By method, the engine produces a **systematic search with a mapping synthesis** — closest in kind to a scoping review or an evidence map. This is stated as a normative invariant, not as marketing, because the honesty of the output depends on the reader knowing what kind of review they are holding.

It explicitly **must not**:

- claim exhaustiveness (`R-1-03`);
- claim retrieval reproducibility across evolving databases (`R-1-06`);
- perform formal risk-of-bias scoring, pool effect sizes, or run dual independent screening (`R-1-07`);
- present its appraisal as a validated risk-of-bias instrument (`R-1-08`).

What it does instead is a **descriptive appraisal derived from a DELTA record** — one structured record per included study carrying description, evaluation, limitations, treatment, and adequacy fields — reported as a statement about methodological adequacy, with every claim traceable to an access status of `FULL_TEXT`, `ABSTRACT_ONLY` or `METADATA_ONLY`. A value the access status does not allow the model to read must be written as `Not accessed`, never inferred.

---

## 3. The six invariants

These hold in every phase and are stated once in the corpus (`spec/01-purpose-invariants.md`), then never restated. They are the constitution of the engine; every rule that follows is an application of one of them.

| # | Invariant | What it forbids in practice |
| --- | --- | --- |
| **I1** | **Frozen scope** | Inferring, broadening or narrowing the question, eligibility rules or window without explicit user approval (§4.5) |
| **I2** | **Uncertain ≠ excluded** | Counting an unresolved record as included, or dropping it from the working state |
| **I3** | **Eligibility ≠ appraisal** | Excluding a study because of its limitations, venue, citation count, or because it disagrees with the emerging conclusion |
| **I4** | **Separate fields** | Collapsing publication type and peer-review status into one judgement |
| **I5** | **Claims match evidence** | Citing anything about the publication window that is not an included paper; inferring past what was inspected |
| **I6** | **Honest process** | Implying coverage, independent screening, or results that did not occur |

I3 is the one that changes the shape of the output. Because limitations qualify interpretation but never determine exclusion, a run can end with a fully accounted-for corpus that includes weak papers — and must say so. That is the opposite of the usual retrieval-relevance filter, and it is deliberate.

---

## 4. The pipeline: gates, phases, and what is frozen when

The run advances through six gates. A gate is not a progress marker; it is a **certification that has a predicate**, and G0 is a human decision point.

| Gate | Certifies | Consequence if not passed |
| --- | --- | --- |
| **G0** | The protocol is written, budgeted, probed and **approved by the requester** | No search may run at all (`R-3.1-42`). The run stops and waits |
| **G1** | Every planned coverage cell has an executed source and query, or an approved waiver | Completion status cannot be `MET`; delivery blocked |
| **G2** | Stage-1 and stage-2 screening are complete to the declared bound; no pending assessments | Same |
| **G3** | Extraction is complete: one DELTA record per included study, access statuses consistent | Same |
| **G4** | The assembled document satisfies the §7 output contract | Same |
| **G5** | The final status, obligations and limits are recorded and internally consistent | Delivery blocked |

Phase order is **Phase 0 (protocol) → Phase 1 (search and screening) → Phase 2 (extraction and appraisal) → Phase 3 (drafting and assembly) → §7 output contract**. §4.5 governs protocol changes (a change is a new approval, not an edit), and §4.6 governs citation chasing, which is bounded and non-recursive.

The frozen-scope rule is what makes the protocol a protocol: once G0 is approved, the *only* legal way to change the question is a separate user-approved amendment. The agent cannot follow where the data leads.

---

## 5. The five accounting equations

The enforcer's core is arithmetic that must close over the run's own recorded counters:

```
1  retrieved_hits      = duplicates + unique_records
2  unique_records      = unscreened + stage1_screened
3  stage1_screened     = stage1_excluded + advanced_to_stage2
4  advanced_to_stage2  = fulltext_excluded + unresolved + eligible
5  eligible            = included + cap_not_selected
```

Note what these equations *do not* allow: there is no slot for "dropped because it looked irrelevant", and `unresolved` is a mandatory term rather than a silent subtraction. If a run cannot make the five equations balance using only honest categories, the state is invalid and no review content may be delivered.

From the same state the enforcer derives the **completion status** and the **delivery verdict** independently of what the model wrote:

- derived status is compared against the recorded label — disagreement is a failure (`C17`), not a warning;
- `delivery: permitted` requires `state_valid` **and** effective G5 **and** derived status equal to the recorded status. Nothing else permits delivery.

The status vocabulary distinguishes `PROTOCOL_MET` (every obligation met), `PROTOCOL_MET_BOUNDED` (met within explicitly disclosed bounds), and `PROTOCOL_PARTIAL` (obligations remain unmet — an acceptable, honest end state). `PROTOCOL_PARTIAL` is not a bug in the run; it is the run telling the truth about its own effort budgets.

---

## 6. The v2 architecture

The specification is not one document. It is a **normative corpus assembled from phase-scoped files**, behind an index:

```
v2/LitReviewE_v2.0.0.md        index: read order, no normative body
v2/spec/01-purpose-invariants.md
v2/spec/02-inputs.md
v2/spec/03-phase0-protocol.md
v2/spec/03.1-execution-assurance.md      gates, statuses, verification
v2/spec/03.2-execution-profiles.md
v2/spec/04-phase1-search.md
v2/spec/04.5-protocol-changes.md
v2/spec/04.6-citation-chasing.md
v2/spec/05-phase2-extraction.md          includes the §5.1.1 DELTA appraisal
v2/spec/05.2-synthesis.md
v2/spec/05.3-taxonomy-tree.md
v2/spec/06-phase3-drafting.md
v2/spec/07-output-contract.md
v2/spec/08-example.md
v2/spec/09-integration.md
v2/spec/99-revision-history.md           informative pointer, not assembled
```

Sixteen normative files are assembled into the corpus (376 rules, 744 lines);
`99-revision-history.md` and `informative-open-questions.md` are informative and sit outside it.

Four design decisions make this work:

1. **Stable rule IDs.** Every obligation is labelled `R-<section>-<nn>`, and the enforcer's checks cite the rule they enforce. A check is never anonymous; you can always ask "which rule does this failure belong to?" and get one answer.
2. **RFC 2119 register.** Prose obligations became MUST/SHOULD/MAY with no semantic change. The conversion is the risky step, so it is guarded (point 3).
3. **An explicit assembly order.** `tools/build_spec.py` carries an `ORDER` manifest rather than sorting filenames, because lexicographic order is wrong here: `03-phase0-protocol.md` sorts *after* `03.1-execution-assurance.md` since `-` (0x2D) precedes `.` (0x2E). Section numbers are preserved verbatim so every internal cross-reference (§3.1, §4.2, §4.6, §7) keeps resolving.
4. **A drift oracle.** The register conversion must not lose content, so delivery is gated on a literal check: every backticked, fenced or double-quoted literal of the inherited monolith must still occur in the assembled corpus. 208 literals collected, 0 lost. The inherited baseline is kept byte-identical (`cbcfddb9…20b20d96`) inside the package and in `v1.12.23/`.

### The enforcer

`v2/tools/enforce_state.py` is a **standard-library-only** validator (no runtime dependencies) that reads a run's `state.json` against `state.schema.json`, recomputes the five equations and the G0–G5 predicates, and reports 18 stable checks `C01`–`C18`, each bound to its rule ID:

```
C01  schema conformance including the G0-frozen protocol
C02–C06  the five accounting equations, one check each
C07–C09  exclusion clauses, terminal dispositions, bounded-limit ratio
C10  facts undefined_by_environment reported not applicable, with disclosure
C11–C16  G0 approval, G1 coverage, G2 screening, G3 extraction, G4 synthesis, G5 delivery
C17  completion status derived from obligation kinds and limits
C18  state_valid as the conjunction of the consistency checks
```

Each check prints the rule IDs it enforces, so a failure is never anonymous. `C10` is the
check that keeps an unreachable source from becoming a silent zero: a counter the environment
cannot expose is reported `not_applicable` with its disclosure, never counted as achieved.

The validator is **optional by design** (`R-9-03`): a human-grounded review is not invalidated by the absence of a tool. But when a run declares `verification: machine`, the claim now rests on a program that prints what it checked.

---

## 7. Version progression

Each version exists because running the previous one surfaced something that could not be fixed by being more careful. The progression is: *make the method honest → make the honest claim checkable → make the checkable claim auditable.*

| Version | Kind of change | The pressure that caused it |
| --- | --- | --- |
| **1.12.22** | Baseline | The original monolithic skill document. Six real outputs produced with it all ended `PROTOCOL_PARTIAL` for reasons that were partly environmental, not methodological |
| **1.12.23** | Reachability, additive | A run was being pushed into `PROTOCOL_PARTIAL` by *facts about the environment* that its own approved protocol already disclosed — sources that physically cannot expose a counter. Added per-source `retrieval_observability` (a counter the source cannot expose becomes a bounded item, not an unmet obligation) and a `query_budget` formula that separates coverage, narrowed and contingency margins so mandatory coverage can never consume the ceiling. No invariant relaxed: `none` still fabricates nothing |
| **2.0.0** | Editorial + structural, semantics unchanged | One 98 KB monolith forced an agent to hold §1–§9 in context at once, and a 27-test regression suite that could not even run (`FileNotFoundError: 'LitReviewE_v1.12.22.md'`). Split into phase-scoped files behind an index, converted to RFC 2119, gave every obligation a stable ID. Thresholds, enumerations, verbatim strings, equations and gate predicates were inherited **unchanged**; inherited tensions were *recorded, not resolved*, in `spec/informative-open-questions.md` |
| **2.1.0** | Additive, one gap | `verification: manual` could still reach `PROTOCOL_MET`, but nothing retained the recomputation that claim rested on — a manual check was indistinguishable from a check never performed. §3.1 now requires a **recomputation log** (one entry per applicable gate and per §7 equation, with fields read, values used, result), withholds `PROTOCOL_MET` when it is missing or partial, and §7 requires a line naming it |
| **2.1.0 (schema)** | Additive, found by execution | During the third run, a §4.6 citation-chase record had no legal `queries[].kind`: the enum was `coverage|narrowed|contingency|retry` while the schema already carried `route: citation_chase`. `chase` was added |

The enforcer itself grew the same way — not by design review but by being run against real states. Four defects in its schema and verdict logic, plus the chase gap, were found by execution rather than reading (see §9).

---

## 8. The three runs

A run is a complete, real execution — real queries, real retrieved records, real PDFs, real state — kept in the repository as evidence. None of them is a fixture.

| Run | Question | Outcome | What it established |
| --- | --- | --- | --- |
| **`pilot-01`** | Small scoping review of a narrow topic | 12 queries, 45 hits, 38 unique, 4 included. 18 checks: 17 pass, 1 n/a. `PROTOCOL_MET_BOUNDED`, delivery permitted | The loop closes: the enforcer derived the same status the model wrote. It also stopped at G0 and waited for a human |
| **`sdr-rfemf-2026`** | SDR spectrum sensing / RF-EMF metrology / indoor EMF mapping | 29 included, 4 full-text excluded, 91 pending at delivery. 17 pass / 0 fail. Derived `PROTOCOL_PARTIAL`, but **no status label was recorded in that state** (§10) | The corpus survives a messy real search: 33 exclusion rows verified as literal substrings of source text, and post-delivery content verification found **4 fabricated quotations** which were corrected in the DELTA records and the document |
| **`isac-wifi-sensing-2026`** | ISAC systems: direction-of-arrival mapping and Wi-Fi sensing | 346 included, 346 BibTeX entries, 37 query-provenance rows, 996 KB assembled document. 17 pass / 0 fail / 1 n/a. `PROTOCOL_PARTIAL`, delivery permitted | Scale. Also the run that found the chase-`kind` schema defect and the `retrieved_hits`-vs-depth gap |

**What the pilot actually proved.** The interesting result is not that the two statuses agreed at the end — it is that they disagreed three times *before* agreeing, and every disagreement was a harness defect, not a run defect. Agreement after four fixes is evidence; agreement on the first try would have been a coincidence.

The empirical cost is also worth recording honestly: the ISAC run took **20 h 25 m** wall-clock, of which **12 h 59 m** was an active window and **7 h 26 m** wrote not a single byte. The idle time was not model latency; it was the interaction between single-page API queries that end at `page_depth_reached` rather than `source_exhausted` (so no subtopic had a certifiable stop) and sequential PDF acquisition. That is a protocol-level cost that a successor protocol should address.

---

## 9. Defects found by execution

This is the most transferable output of the project. Every item below was invisible to reading and obvious to running.

| # | Defect | How it surfaced | Fix |
| --- | --- | --- | --- |
| 1 | `state.schema.json` set `additionalProperties: false` on `run.protocol` while omitting nine fields the spec requires to be frozen at G0 | First enforcer run on a real state: exit 2. A *compliant* protocol could not pass `C01` | All nine added and made required; 28 fixtures went red and gained the same fields |
| 2 | Delivery was `permitted` whenever `state_valid` was true — even with all six gates not passed and zero searches run | The enforcer printed `delivery: permitted` beside six failed gates | Permitted only when valid **and** effective G5 **and** derived == recorded. Two tests added |
| 3 | `queries[].route` could not represent a contingency query, though the spec requires recording one | `C01` rejected two real queries | Added `queries[].kind` (`coverage\|narrowed\|contingency\|retry`) — the schema had modelled a budget composition as an access route |
| 4 | The class waiver was read from `gates.G1.waived_classes`, a location the schema never declares | `C12` failed G1 against a correctly approved waiver | Reader now uses `protocol.waived_classes` plus per-source substitutes |
| 5 | `queries[].kind` had no `chase` value, so a §4.6 citation-chase record had no legal kind | A worker refused to mislabel chase queries as `coverage` and escalated instead | `chase` added, with a RED-then-GREEN test |
| 6 | Gates were recorded *after* the document was assembled, so the document quoted `delivery: blocked` and `G4/G5 passed: false` | Independent verification caught four blockers in a delivered document | Order fixed: record gates → assemble → verify |

Two lessons generalize. **A schema that contradicts its own specification blocks honest work and produces dishonest workarounds** (defects 1, 3, 4, 5 are all one family). And **waiver state living in three places at once** — `sources[].waiver`, `protocol.waived_classes`, `gates.G1.waived_classes` — is how a correct approval fails a check.

---

## 10. Open obligations and known tensions

Honesty about the project's own gaps is part of the project. Current open items:

- **`C17` accepts an absent recorded status** *(found while writing this document)*. The check exists to verify that the model's declared completion status equals the derived one, but a state that records no label at all passes it: `sdr-rfemf-2026` reports `derived=PROTOCOL_PARTIAL (… recorded=none)` and still passes, so its agreement is vacuous. Closing this needs a behaviour change in the enforcer — a missing label should fail, and that run's state should carry one — with a RED test first. It is not fixed here because this document only describes the system as it is.

- **`OBL-04` / R-7-49 (ISAC run)** — single-page API queries end at `page_depth_reached`, never `source_exhausted`, so no subtopic had a certifiable saturation stop. Recoverable inside the frozen protocol: 8 of 27 narrowed-contingency slots remain unspent.
- **`OBL-01` (ISAC run)** — 19 of 1,075 unique stage-1 records unresolved (ratio 0.0177, inside the 0.10 bound), each with its missing clause, resolution record and impact tag.
- **Retraction unchecked** — 12 of 29 included studies in `sdr-rfemf-2026` came from publisher rounds with no OpenAlex record to query `is_retracted`. Unchecked is not retracted, so they stay in and the check stays open.
- **Frequency bound (successor protocol)** — one study measures 220 Hz–14 kHz (intermediate frequency, not RF) and the frozen protocol declares no frequency bound, so no clause excludes it. A protocol gap to close, not a mis-decision.
- **Six inherited tensions (`OQ-1`…`OQ-6`)** — recorded in `spec/informative-open-questions.md`, deliberately unresolved because resolving them is a semantics change requiring separate approval. The sharpest is `OQ-6`: a `verification: manual` run cannot machine-check its own recomputation log, because the same model produces both the log and the claim. Closing it would mean making the validator mandatory for `PROTOCOL_MET` or requiring an independent second recomputation.

---

## 11. Repository map

```
v1.12.22/                  frozen monolithic baseline
v1.12.23/                  frozen monolithic baseline + original document
v2/
  LitReviewE_v2.0.0.md     index (read order, no normative body)
  spec/                    phase-scoped normative corpus, rule IDs R-<section>-<nn>
  _source/                 the inherited monolith, used as the drift oracle
  state.schema.json        typed working state (subset validator, stdlib)
  tools/build_spec.py      assembles + verifies the corpus (ORDER manifest, literal drift)
  tools/enforce_state.py   recomputes equations and gates; 18 checks C01–C18
  test_spec_v2.py          corpus integrity tests
  test_enforce_state.py    equation/gate tests
  runs/
    pilot-01/              smallest complete run + status comparison
    sdr-rfemf-2026/        29-study run, content-verified DELTA records
    isac-wifi-sensing-2026/ 346-study run, 996 KB deliverable
odd/tasks/                 feature documents: specs, tasks, decisions, verbatim log
test_spec_v1_12_23.py      the inherited 27-test suite, kept unmodified as the oracle
research-question/         the driving research question
src/litreview/             the `litreview` command: cli.py + the enforcer (enforce.py)
tests/                     CLI contract tests for the installed command
pyproject.toml             packaging and the `litreview` console script
```

Every run directory holds the same shape: `protocol.md` (frozen at G0), `state.json` (the single source of truth), `records.tsv` (id ↔ record identity), `delta/` (one record per included study), `resolution/` (per-record resolution attempts), `tree.md` and `synthesis.md` (derived views), `bib/` (BibTeX), and `InputGatedEvidence.md` (**the only deliverable**).

---

## Install

The engine is a package with no runtime dependencies. Install the command once:

```bash
uv tool install git+https://github.com/codebycristian-dev/litreview-ai-gcpds
```

Then validate any run from anywhere, without cloning or remembering a path:

```bash
litreview --version                          # litreview 2.1.0
litreview --list-checks                      # C01..C18 with their rule IDs
litreview validate v2/runs/pilot-01/state.json
#   -> 18 checks, derived status == recorded status, delivery: permitted
```

Exit codes are the contract: `0` every applicable check passed, `1` at least one failed, `2` the input or the schema could not be loaded. Add `--json` for the machine-readable report. Section 12 below remains the reference for the corpus and the two inherited suites; it runs from a clone with no installation at all.

### Workflow

Four verbs cover the path from a question to a frozen protocol. None of them judges a run: `validate` does.

```bash
litreview scaffold --dir .               # install the skill into .agents/skills (+ .claude/.opencode/.github links)
litreview init "your question" \
    --subtopics a,b --contexts c --sources OpenAlex:P:direct --sources "Google Scholar:I:web_search"
litreview status runs/<slug>             # gates, counters, derived status, delivery verdict
litreview gate G0 --approve --dir runs/<slug> --evidence "what you reviewed"
litreview validate runs/<slug>/state.json
```

`init` writes a schema-valid but empty state — no gate passed, every counter at zero, no completion status — plus a
`protocol.md` projection of the frozen choices. Sources are required and enter with `retrieval_observability: none`,
because declaring `none` is the only level that asserts nothing; each source's real level belongs to its connectivity
probe. `gate` records the human approval together with the protocol's SHA-256 and refuses to skip a gate in the chain;
recording an approval never makes a run valid.

---

## 12. Running it

The enforcer has no dependencies beyond Python 3.

```bash
# 1. Reassemble the normative corpus and check it
python3 v2/tools/build_spec.py --check
#    -> OK: 16 files, 376 rules, 744 lines

# 2. List every check the enforcer can run, with its rule ID
python3 v2/tools/enforce_state.py --list-checks

# 3. Validate a run: equations, gates, derived status, delivery verdict
python3 v2/tools/enforce_state.py v2/runs/pilot-01/state.json
#    -> 18 checks, derived status == recorded status, delivery: permitted

# 4. The two suites
python3 v2/test_spec_v2.py        # corpus integrity   -> 35 pass, 0 fail
python3 v2/test_enforce_state.py  # equations and gates -> 35 pass, 0 fail
```

To run a review, read `v2/LitReviewE_v2.0.0.md` in the order it gives. Phase 0 comes first and it ends with G0: a written, budgeted, probed protocol presented to the requester for explicit approval. **No search begins before that approval.** If you are an agent reading this: the first thing you write is a protocol, and the second thing you do is stop and ask.

---

## 13. What this repository is honest about

- The reviews it produces are **bounded systematic searches**, not exhaustive reviews and not meta-analyses.
- Its appraisal is **descriptive**, not a risk-of-bias instrument.
- Its validator is **optional**, so a `manual` run's integrity rests on a log that the same model wrote; the residual self-audit risk is named, not hidden (`OQ-6`).
- The pilot ends **`PROTOCOL_MET_BOUNDED`** within its disclosed bounds; the ISAC run ends **`PROTOCOL_PARTIAL`**; the SDR run *derives* `PROTOCOL_PARTIAL` while recording no label at all — each with its unmet obligations written into its own state. That is the system working: three runs all ending `PROTOCOL_MET` would be the finding that this repository exists to make impossible.
- The acquired fulltext PDFs under `v2/runs/*/fulltext/` are committed so the corpus stays auditable from a fresh clone. They are third-party publisher documents; redistribution rights are not claimed.

---

*Specification revisions: 1.12.22 → 1.12.23 (reachability) → 2.0.0 (phase split, RFC 2119, rule IDs) → 2.1.0 (manual recomputation log). Decisions and evidence for each step are recorded in `odd/tasks/`; inherited tensions in `v2/spec/informative-open-questions.md`; the enforcer's own defect history in §9 above.*
