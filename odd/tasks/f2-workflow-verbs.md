# F2 — Workflow verbs, installed skill, installer

Feature: F1 made the validator reachable. F2 makes a review *startable*: a question becomes a run directory, a run
becomes a frozen protocol, an approval becomes a recorded gate with the protocol's digest, and the normative corpus
becomes a skill an agent can discover. Still no retrieval and no synthesis — nothing here searches, screens or writes a
narrative. Every judgement remains in `enforce.py`.

## Specs

**S1** — F2 as planned after F1: `init / status / gate / export`, skill scaffold into `.agents/skills/` with symlinks,
and `install.sh` adapted from the codeanvil pattern without its `sudo`, without `sed -i.bak`, with `--dry-run` and
`--help`.

**S2** — Non-goals, frozen: no retrieval, no sources connectors, no screening, no synthesis, no change to any rule,
threshold, enumeration, accounting equation or gate predicate, no change to `v2/spec/`, no relocation of `v2/runs/`.

## Tasks

| ID | Spec | Route | Commit |
|---|---|---|---|
| T1 | S1 | inline — RED `tests/test_workflow.py`: 10 failing before any implementation | — |
| T2 | S1 | inline — `protocol.py`: defaults transcribed from `spec/02-inputs.md`, initial state, protocol renderer | — |
| T3 | S1 | inline — `workflow.py` + `cli.py`: `init`, `status`, `gate`, `scaffold` | — |
| T4 | S1 | inline — packaged corpus `src/litreview/data/{SKILL.md,spec/*}` with a drift guard test | — |
| T5 | S1 | inline — `install.sh`: `--help`, `--dry-run`, `--uninstall`, `--ref`, no `sudo`, no remote pipe, real rc backup | — |
| T6 | S1 | inline — CI `install` job exercises the four verbs from the installed wheel | — |
| T7 | S1 | inline — README workflow section, this document | — |
| T8 | S1 | inline verify — 22 CLI/workflow tests, 35 + 35 inherited, wheel carries the corpus | — |

## Decisions

**D1 — `init` refuses to invent the scope.** `--subtopics` is mandatory and `--sources` is mandatory. Both are marked
`Required` in `spec/02-inputs.md`, so a CLI that filled them in with placeholders would be producing a protocol nobody
wrote, which is the exact failure mode this project exists to make visible.

**D2 — sources enter with `retrieval_observability: none`.** The schema requires at least one source and requires the
level to be declared. `none` is the only level that asserts nothing — the specification says declaring it "fabricates
nothing and authorizes no zero-yield or absence-of-evidence claim" — so it is the only honest value before a
connectivity probe. The protocol document says so in the same table.

**D3 — `gate` records, it does not judge.** It writes `{"passed": true, "detail": "protocol_sha256=…; approved …;
evidence: …"}` and refuses to skip a gate in the chain. It does not set `state_valid` and it does not claim the run is
complete: `validate` still decides, and on a fresh run it exits 1.

**D4 — `state_valid` has no write-back.** The enforcer recomputes it, the recorded value stays whatever the run last
wrote. A `--write-back` flag would be convenient and is deliberately out of scope: silently mutating the field under
test is how a validator stops being one.

**D5 — `export` is deferred, and the reason is structural.** The deliverable assembly exists twice today, as
`v2/runs/*/build/{gen,assemble}.py`, written per run. Making it a verb means porting a generator with no generic
contract, and F2's value is starting runs honestly, not shipping a half-generic renderer. It becomes F2.5 with its own
spec; the deferral is recorded here rather than discovered later.

**D6 — the corpus ships inside the wheel.** `scaffold` must work from an installed package, so `v2/spec/*` and the index
are packaged as `litreview/data/`. That is a second copy of normative text, so a test compares both byte for byte and
fails on drift, exactly as F1 does for `state.schema.json`.

**D7 — the installer keeps its own guarantees.** No `sudo`, no `curl | sh` of a remote bootstrap, no `sed -i` without a
kept backup, `--dry-run` that changes nothing, and `--uninstall` that removes the marked PATH block it added. Two tests
assert those properties by reading the script, so the guarantees cannot rot quietly either.

## Log

**L1** (RED, observed): `tests/test_workflow.py` written first → 10 failed (`ModuleNotFoundError` for the new verbs,
no packaged corpus, no installer).

**L2** (schema evidence): `state.schema.json` requires `sources` with `minItems: 1` and each entry with `name`, `class`,
`route`, `retrieval_observability`, `waiver`, `subtopics`. The first `init` produced `sources: []` and the enforcer
refused it: `R-3.1-02: $.sources: fewer than minItems 1`. That refusal is what forced D1 and D2 — the contract rejected
a state that had not named where it would search.

**L3** (defect found by reading the enforcer's output, not by trusting the display): the first `status` printed
`G0 recorded=false enforcer=pass`, because C11–C16 were being reported as "the gate". They are not: they check that the
recorded decision is *consistent* with the state, and they pass when the run agrees that a gate is still closed. The
column is now `consistency=` with a line saying a consistency pass is not a passed gate.

**L4** (GREEN, observed): `pytest tests/` → 22 passed, 1 skipped on 3.10 (the `tomllib` assertion, covered by the 3.12
leg); `v2/test_enforce_state.py` → 35 PASS; `v2/test_spec_v2.py` → 35 PASS; `build_spec.py --check` → OK; `uv build` →
wheel carries `litreview/data/SKILL.md` and 17 spec files; the CI `install` job's sequence was replayed locally against
the installed wheel and passed end to end.
