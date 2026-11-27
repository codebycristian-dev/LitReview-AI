# LitReviewE v1.12.23 — normative register split + state enforcer

Feature: turn `v1.12.23/litreviewe-workflow_V1.12.23/LitReviewE_v1.12.23.md` into a phase-split normative
specification (RFC-2119 register, progressive disclosure, current file as index) and add a machine enforcer
that computes the five accounting equations and the G0–G5 gates over a typed working state.

## Specs

**S1** — "Pasar el cuerpo a registro normativo con MUST/SHOULD/MAY y partirlo en sub-especificaciones por fase
(progressive disclosure), dejando la actual como índice."

**S2** — "Es un día de trabajo y elimina la dispersión."

**S3** — "Escribir el state.schema.json y un enforcer mínimo que compute las cinco ecuaciones y los gates — con eso,
verification: machine empieza a ser una afirmación verdadera."

## Tasks

| ID | Spec | Route | Commit |
|---|---|---|---|
| T1 | S1,S2 | inline — feature doc, layout contract, rule-ID scheme, assembler ordering | — |
| T2 | S1,S2 | worker — `spec/*.md` normative conversion, index rewrite, `tools/build_spec.py` | — |
| T3 | S1,S2 | inline verify — existing 27 text tests unmodified, rule-ID uniqueness, section coverage | — |
| T4 | S1 | inline — fix `test_spec_v1_12_23.py` path resolution to the assembled corpus | — |
| T5 | S3 | inline — `state.schema.json` | — |
| T6 | S3 | inline — RED tests for equations and gates | — |
| T7 | S3 | inline — `tools/enforce_state.py` to GREEN | — |

Commit column stays empty: the repository has zero commits on `master` and the whole corpus is untracked, so there
is no baseline to slice work units against. Reported, not improvised.

## Log

**L1** (user, verbatim): "comienza con 1 Pasar el cuerpo a registro normativo con MUST/SHOULD/MAY y partirlo en
sub-especificaciones por fase (progressive disclosure), dejando la actual como índice. Es un día de trabajo y
elimina la dispersión. 2. Escribir el state.schema.json y un enforcer mínimo que compute las cinco ecuaciones y los
gates — con eso, verification: machine empieza a ser una afirmación verdadera."

**L2** (baseline evidence, measured): `git log` on `master` fails with "no tiene ningún commit todavía"; all paths
untracked. `python3 test_spec_v1_12_23.py` from the workflow directory fails with
`FileNotFoundError: 'LitReviewE_v1.12.22.md'` — the regression suite that was supposed to pin v1.12.23 rules cannot
run as authored. No `state.json` exists anywhere in the workspace although §3.1 mandates a working-state file.

**D1** (decision): assembly is an explicit ORDER manifest inside `tools/build_spec.py`, not lexicographic filename
sort — `03-phase0-protocol.md` would otherwise sort after `03.1-execution-assurance.md` because `-` (0x2D) < `.`
(0x2E). Section numbers are preserved verbatim so every existing internal cross-reference (§3.1, §4.2, §4.6, §7)
stays valid.

**D2** (decision): the index carries no normative body; §1 invariants move to `spec/01-purpose-invariants.md` so the
assembled corpus reproduces §1–§9 in original order and `section(text, number)` parsing keeps working.

**D3** (decision): the 27 existing text tests must pass **unmodified** against the assembled corpus. They are the
no-semantic-drift oracle for the register conversion. A test that genuinely cannot survive conversion is reported,
never silently rewritten.

**D4** (decision): no commits (see Tasks note). No new runtime dependencies: the enforcer validates against a
declared JSON Schema subset with the standard library only.

**D5** (decision, supersedes part of D3): the delivery lives in `v2/`, and `v1.12.23/` stays a frozen baseline. The
worker delegated for T2 died on a network error, so T2 was executed inline. More importantly, `test_spec_v1_12_23.py`
turned out to encode a *version-diff* constraint that forbids the requested work: `test_structure_and_no_unauthorized_drift`
asserts `section(SPEC, n) == section(BASE, n)` for `n` in 1, 4.1, 4.3, 4.4, 4.5, 5.1, 5.1.1, 5.1.2, 5.2, 5.3, 6, 9 —
i.e. the sections that must be rewritten stay byte-identical to v1.12.22. A register conversion cannot satisfy that by
construction. In v2 that one test is replaced by a strictly better drift oracle for a register rewrite: heading/rank
integrity plus *every literal* of the inherited document (backticked, fenced, double-quoted) must still occur. Byte
equality would have forbidden the conversion; literal equality detects semantic loss. The remaining rule tests carry over.

**D6** (decision): the inherited companion validator `r44_validator.py` does not exist in the repository; the v2 metadata
names the optional `tools/enforce_state.py` over `state.schema.json` instead. Recorded in the v2 revision history.

**D7** (decision): exactly three test adaptations were authorized, all of them scoping rather than
semantics. (1) `test_version_is_1_12_23` → `test_version_is_2_0_0`, because the version row lives in the index.
(2) The byte-equality drift test is replaced (D5). (3) `test_persistent_state_counters_defer_to_declaration`
split its region with a bare `split("**")[0]`, which the bold rule ID now ending that line truncated to `"\n\n- "`;
the delimiter became `split("\n**")[0]` and both inherited assertions pass verbatim. No assertion text was
weakened anywhere.

## Evidence

- `v2/tools/build_spec.py --check` → `OK: 16 files, 371 rules, 729 lines`, exit 0.
- `v2/test_spec_v2.py` → 31 PASS / 0 FAIL, exit 0, and green from an unrelated cwd.
- `v2/test_enforce_state.py` → 30 PASS / 0 FAIL, exit 0, after an observed RED run of 28 FAIL with the tool absent.
- `v2/tools/enforce_state.py --list-checks` → 18 stable check IDs C01–C18, each bound to its rule ID.
- Literal-drift oracle: 208 literals collected from `v2/_source/LitReviewE_v1.12.23.md`; 0 lost from the delivered
  package. The only two absent from the assembled corpus itself are the frontmatter/§Metadata skill names, which by
  D2 live in the index.
- `v2/_source/LitReviewE_v1.12.23.md` and `v1.12.23/LitReviewE_v1.12.23.orig.md` are byte-identical
  (`cbcfddb9…20b20d96`), so the inherited baseline is preserved twice.

### T8 — pilot run (added after T1–T7 closed)

**Spec:** S3 ("con eso, verification: machine empieza a ser una afirmación verdadera"). Executed inline as a
single actor, because R-3.1-09 requires each query to be written to the state when it finishes, which a
web-agent/writer-agent split would violate by construction.

- Real state at `v2/runs/pilot-01/state.json`; output at `v2/runs/pilot-01/InputGatedEvidence.md`;
  comparison at `v2/runs/pilot-01/STATUS-COMPARISON.md`.
- G0 stopped the run for explicit human approval; no search ran before it (R-3.1-42).
- Final: 12 queries, 45 retrieved hits, 38 unique studies, 4 included, derived `PROTOCOL_MET_BOUNDED` ==
  recorded, 18 checks (17 pass, 1 `not_applicable`), `delivery: permitted`.
- Four harness defects found by real use and fixed: incomplete protocol schema (9 fields), a permissive
  delivery verdict that ignored the gates, `queries[].route` with no place to record a contingency query
  (now `queries[].kind`), and the class waiver read from `gates.G1` instead of `protocol.waived_classes`.
- Suites after the fixes: 31 + 33 green; `--check` exit 0.
