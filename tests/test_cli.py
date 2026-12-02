"""CLI contract tests for the ``litreview`` console script (F1).

The tests drive the CLI as a subprocess, so exit codes, stdout and stderr are the
real contract. They never import the package: the enforcer's behaviour is already
covered by ``v2/test_enforce_state.py`` and the corpus by ``v2/test_spec_v2.py``.

Run: uv run --with pytest pytest tests/ -q
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
PILOT = ROOT / "v2" / "runs" / "pilot-01" / "state.json"
SCHEMA_PACKAGE = SRC / "litreview" / "state.schema.json"
SCHEMA_SOURCE = ROOT / "v2" / "state.schema.json"


def run_cli(*args: object) -> subprocess.CompletedProcess[str]:
    """Run ``python -m litreview`` from the repository root, uninstalled."""
    env = dict(os.environ)
    existing = env.get("PYTHONPATH")
    env["PYTHONPATH"] = str(SRC) if not existing else str(SRC) + os.pathsep + existing
    return subprocess.run(
        [sys.executable, "-m", "litreview", *(str(arg) for arg in args)],
        capture_output=True,
        text=True,
        env=env,
        cwd=str(ROOT),
        check=False,
    )


def test_version_reports_package_version() -> None:
    proc = run_cli("--version")
    assert proc.returncode == 0, proc.stderr
    assert "2.1.0" in proc.stdout


def test_list_checks_prints_all_eighteen_checks() -> None:
    proc = run_cli("--list-checks")
    assert proc.returncode == 0, proc.stderr
    lines = [line for line in proc.stdout.splitlines() if line.strip()]
    assert len(lines) == 18, proc.stdout
    assert lines[0].split("\t")[0] == "C01"
    assert all(len(line.split("\t")) == 3 for line in lines), proc.stdout


def test_validate_passing_state_exits_zero() -> None:
    proc = run_cli("validate", PILOT)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "state_valid" in proc.stdout
    assert "delivery" in proc.stdout


def test_validate_mutated_state_exits_one(tmp_path: Path) -> None:
    state = json.loads(PILOT.read_text(encoding="utf-8"))
    state["counts"]["retrieved_hits"] += 1
    mutated = tmp_path / "state.json"
    mutated.write_text(json.dumps(state), encoding="utf-8")
    proc = run_cli("validate", mutated)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    assert "fail" in proc.stdout.lower()


def test_validate_missing_file_exits_two(tmp_path: Path) -> None:
    proc = run_cli("validate", tmp_path / "absent.json")
    assert proc.returncode == 2, proc.stdout + proc.stderr


def test_validate_invalid_json_exits_two(tmp_path: Path) -> None:
    broken = tmp_path / "broken.json"
    broken.write_text("{not json", encoding="utf-8")
    proc = run_cli("validate", broken)
    assert proc.returncode == 2, proc.stdout + proc.stderr


def test_validate_json_report_keeps_exit_code() -> None:
    proc = run_cli("validate", PILOT, "--json")
    assert proc.returncode == 0, proc.stderr
    report = json.loads(proc.stdout)
    assert isinstance(report["checks"], list)
    assert len(report["checks"]) == 18
    assert report["exit_code"] == 0


def test_pyproject_declares_the_console_script() -> None:
    # tomllib is 3.11+; on 3.10 this assertion is covered by the 3.12 matrix leg.
    tomllib = pytest.importorskip("tomllib")
    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
    assert project["version"] == "2.1.0"
    assert project["requires-python"] == ">=3.10"
    assert not project.get("dependencies")
    assert project["scripts"]["litreview"] == "litreview.cli:main"


def test_packaged_schema_matches_the_reference_copy() -> None:
    assert SCHEMA_PACKAGE.read_bytes() == SCHEMA_SOURCE.read_bytes(), (
        "src/litreview/state.schema.json drifted from v2/state.schema.json; "
        "the packaged copy is what the enforcer loads, the reference copy is what "
        "the inherited suite validates against"
    )
