# F1 — `litreview` CLI, packaging and CI

Feature: turn the v2 engine into something installable and rememberable in three commands. The validator
(`v2/tools/enforce_state.py`, 18 checks C01–C18, stdlib only) already works and already passes on the committed
runs; what is missing is an entrypoint, a package and a gate that keeps them honest. F1 changes no rule, no
threshold, no enumeration and no accounting equation.

## Specs

**S1** — "F1 — medio día, riesgo cero: `pyproject.toml` + `litreview validate` envolviendo `enforce_state.py` sin
tocar una línea de lógica + CI + tag `v2.1.0`."

**S2** — Non-goals, stated so they are not smuggled in later: no retrieval, no sources, no `litreview run`, no
`init`/`gate`/`status`/`export` verbs (F2), no `v2/runs/` relocation (F1.5), no change to `spec/`, no change to the
working-state contract.

## Tasks

| ID | Spec | Route | Commit |
|---|---|---|---|
| T1 | S1 | inline — feature doc, branch `feat/f1-litreview-cli`, baseline measurement | — |
| T2 | S1 | worker → inline fallback — RED `tests/test_cli.py`: version, `--list-checks`, exit 0/1/2, `--json` | `d3a4b8a` |
| T3 | S1 | worker → inline fallback — `pyproject.toml` (hatchling, `litreview = "litreview.cli:main"`), package skeleton | `5d4a605` |
| T4 | S1 | worker → inline fallback — move enforcer to `src/litreview/enforce.py`, keep `v2/tools/enforce_state.py` as a zero-install shim | `5d4a605` |
| T5 | S1 | worker → inline fallback — schema sync guard: package copy vs `v2/state.schema.json` must stay byte-identical | `d3a4b8a` |
| T6 | S1 | worker → inline fallback — README `## Install` + three-command quick start above §12 "Running it" | `e84a4b1` |
| T7 | S1 | worker → inline fallback — `.github/workflows/ci.yml`: pytest matrix 3.10/3.12, corpus check, install smoke | `a743f32` |
| T8 | S1 | inline verify — both inherited suites, new CLI suite, `uv tool install .` smoke on a clean venv | `e84a4b1` |
| T9 | S1 | authorized — work-unit commits, push, annotated tag `v2.1.0` | `e84a4b1` + tag |


Work units landed as four commits on `feat/f1-litreview-cli`, each green on its own, followed by the annotated tag
`v2.1.0` and one bookkeeping commit recording these identities.

**L7** (release evidence, measured on the remote): CI run `46871925805` on the tagged commit — `CLI contract
(py3.10)` success, `CLI contract (py3.12)` success, `Corpus and inherited suites` success, `Install smoke test`
success, 15s. Branch run `46871896583` on the same tree: success, 17s. The tag is on the feature branch tip
(`e84a4b1`), because `main` does not yet contain F1; moving it after the merge is a separate, explicit decision.
## Decisions

**D1** — The enforcer moves, it is not rewritten. `src/litreview/enforce.py` is `v2/tools/enforce_state.py` with one
changed line (`SCHEMA_PATH` becomes package-relative). Any second edit is a defect against S1.

**D2** — `v2/tools/enforce_state.py` survives as a shim that prepends the repository `src/` to `sys.path` and
delegates to `litreview.enforce.main`. Two consumers depend on that path with zero installation: the documented
command in `v2/spec/03.1-execution-assurance.md` and the 35-test suite `v2/test_enforce_state.py`
(`TOOL = HERE / "tools" / "enforce_state.py"`, invoked as a subprocess).

**D3** — The schema is duplicated, deliberately, and drift is a test failure. `v2/state.schema.json` is referenced by
the inherited suite; `src/litreview/state.schema.json` is package data loaded by the moved enforcer. `T5` asserts
byte equality, so the duplication cannot rot silently.

**D4** — Version `2.1.0` is the package version and the tag name. It matches the corpus version declared in
`v2/LitReviewE_v2.0.0.md` and `v2/spec/99-revision-history.md`; the project has no prior release, so no semver
negotiation is needed.

**D5** — `uv.lock` is not committed. The package has zero runtime dependencies and CI installs `pytest` with
`uv run --with pytest`, so a lock file would pin nothing that matters to a consumer of the engine.

**D6** — The `--version` and `--list-checks` surfaces live in `cli.py`; `validate` dispatches to
`enforce.main()` unchanged. `NAME = "enforce_state.py"` and `VERSION = "1.0.0"` inside the enforcer stay
untouched even though the module moved: the specification requires that identity verbatim in
`verification.manual_recomputation_log` (`R-3.1-73`), and `v2/test_enforce_state.py:48` asserts the literal string.

## Log

**L1** (user, verbatim): "F1"

**L2** (baseline evidence, measured): `python3 v2/tools/enforce_state.py v2/runs/isac-wifi-sensing-2026/state.json`
→ `17 pass, 0 fail, 1 not_applicable`, `state_valid: recorded=True derived=True`,
`completion_status: derived=PROTOCOL_PARTIAL recorded=PROTOCOL_PARTIAL`, `exit: 0`. The engine is not the problem.

**L3** (baseline evidence, measured): the repository has no `pyproject.toml`, no `.github/`, no `LICENSE`, no
`CHANGELOG.md` and 2 commits; `git log --oneline` → `a75a97a`, `5451eb6`. No global `pytest` on the host; `uv` is
available, so local and CI runs go through `uv run --with pytest`.

**L4** (RED, observed): `tests/test_cli.py` written first, `uv run --with pytest pytest tests/ -q` → 9 failed
(`ModuleNotFoundError` for `litreview`, `FileNotFoundError` for `pyproject.toml` and for the packaged schema).

**L5** (GREEN, observed after T3–T7): `pytest tests/ -q` → 9 passed on 3.12; 8 passed, 1 skipped on 3.10 (the
`pyproject` assertion uses `tomllib`, 3.11+, and is covered by the 3.12 leg); `v2/test_enforce_state.py` → 35 PASS;
`v2/test_spec_v2.py` → 35 PASS; `v2/tools/build_spec.py --check` → `OK: 16 files, 376 rules, 744 lines`;
`v2/tools/enforce_state.py v2/runs/isac-wifi-sensing-2026/state.json` unchanged at 17 pass / 0 fail / 1
not_applicable, exit 0; `uv tool install .` → `litreview 2.1.0`, `--list-checks` → 18 lines, `validate
v2/runs/pilot-01/state.json` → exit 0.

**L6** (deviation, reported): the bounded writer could not be launched — `subagent_run` returned "Writer
repository preparation was unavailable or its session/target changed" and then "Writer bootstrap requires the
original safe project root"; the session cwd is not inside a Git clone, so no worktree can be registered either.
T2–T7 were executed inline by the parent under the same test-first discipline, and each definition-of-done command
above was run and recorded rather than assumed.
