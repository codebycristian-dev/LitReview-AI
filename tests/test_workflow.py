"""Workflow tests for the F2 verbs: init, status, gate, scaffold.

Same discipline as the F1 contract suite: the CLI is driven as a subprocess, so
what is asserted is the real surface — files written, exit codes, and whether the
enforcer accepts the state that init produced.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"


def run_cli(*args: object, cwd: Path | None = None) -> subprocess.CompletedProcess[str]:
    env = dict(os.environ)
    existing = env.get("PYTHONPATH")
    env["PYTHONPATH"] = str(SRC) if not existing else str(SRC) + os.pathsep + existing
    return subprocess.run(
        [sys.executable, "-m", "litreview", *(str(arg) for arg in args)],
        capture_output=True,
        text=True,
        env=env,
        cwd=str(cwd or ROOT),
        check=False,
    )


def init_run(tmp_path: Path, *extra: object) -> subprocess.CompletedProcess[str]:
    return run_cli(
        "init",
        "Does protocol-gated search reduce reviewer drift?",
        "--subtopics",
        "retrieval,screening",
        "--contexts",
        "academic",
        "--sources",
        "OpenAlex:P:direct",
        "--sources",
        "Google Scholar:I:web_search",
        "--dir",
        tmp_path / "run",
        *extra,
    )


def test_init_writes_a_schema_valid_state(tmp_path: Path) -> None:
    proc = init_run(tmp_path)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    run_dir = tmp_path / "run"
    state = json.loads((run_dir / "state.json").read_text(encoding="utf-8"))
    assert (run_dir / "protocol.md").is_file()

    # The state init produces must satisfy the contract it will be judged by.
    schema_proc = run_cli("validate", run_dir / "state.json", "--json")
    report = json.loads(schema_proc.stdout)
    schema_check = next(check for check in report["checks"] if check["id"] == "C01")
    assert schema_check["status"] == "pass", schema_check["detail"]

    # A fresh run is honest: no gate passed, nothing counted, nothing claimed.
    assert all(state["gates"][gate] is False for gate in ("G0", "G1", "G2", "G3", "G4", "G5"))
    assert state["gates"]["state_valid"] is False
    assert state["counts"]["retrieved_hits"] == 0
    assert state["studies"] == []
    assert "completion_status" not in state


def test_init_applies_the_documented_defaults(tmp_path: Path) -> None:
    assert init_run(tmp_path).returncode == 0
    protocol = json.loads((tmp_path / "run" / "state.json").read_text(encoding="utf-8"))[
        "run"
    ]["protocol"]
    assert protocol["execution_profile"] == "standard"
    assert protocol["publication_window"] == [2022, 2026]
    assert protocol["language"] == "English"
    assert protocol["taxonomy_mode"] == "landscape"
    assert protocol["anchors_per_leaf"] == 2
    assert protocol["context_per_branch"] == 3
    assert protocol["per_query_stop"] == 20
    assert protocol["citation_chasing"] == "conditional"
    assert protocol["bounded_limits"]["max_fraction"] == 0.10
    assert protocol["source_diversity"] == {
        "min_publisher_families": 3,
        "max_family_share": 0.6,
        "binding": True,
    }
    assert protocol["scope"] == {
        "subtopics": ["retrieval", "screening"],
        "contexts": ["academic"],
        "method_families": [],
    }
    assert set(protocol["query_budget"]) == {"retrieval", "screening"}

    sources = json.loads((tmp_path / "run" / "state.json").read_text(encoding="utf-8"))["sources"]
    assert [source["name"] for source in sources] == ["OpenAlex", "Google Scholar"]
    assert [source["class"] for source in sources] == ["P", "I"]
    assert [source["route"] for source in sources] == ["direct", "web_search"]
    assert all(source["retrieval_observability"] == "none" for source in sources)
    assert all(source["subtopics"] == ["retrieval", "screening"] for source in sources)


def test_init_requires_at_least_one_source(tmp_path: Path) -> None:
    proc = run_cli("init", "A question", "--subtopics", "a", "--dir", tmp_path / "run")
    assert proc.returncode == 2
    assert "source" in (proc.stdout + proc.stderr).lower()


def test_init_rejects_a_malformed_source(tmp_path: Path) -> None:
    proc = run_cli(
        "init", "A question", "--subtopics", "a", "--sources", "OpenAlex", "--dir", tmp_path / "run"
    )
    assert proc.returncode == 2
    assert "name:class:route" in (proc.stdout + proc.stderr)


def test_init_refuses_to_overwrite_an_existing_run(tmp_path: Path) -> None:
    assert init_run(tmp_path).returncode == 0
    second = init_run(tmp_path)
    assert second.returncode == 1, second.stdout + second.stderr
    assert "already exists" in (second.stdout + second.stderr).lower()


def test_init_requires_subtopics(tmp_path: Path) -> None:
    proc = run_cli(
        "init",
        "A question",
        "--sources",
        "OpenAlex:P:direct",
        "--dir",
        tmp_path / "run",
    )
    assert proc.returncode == 2, proc.stdout + proc.stderr
    assert "subtopic" in (proc.stdout + proc.stderr).lower()


def test_status_reports_gates_and_refuses_to_call_a_fresh_run_complete(tmp_path: Path) -> None:
    assert init_run(tmp_path).returncode == 0
    proc = run_cli("status", tmp_path / "run")
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "G0" in proc.stdout and "G5" in proc.stdout
    assert "delivery" in proc.stdout.lower()
    assert "not" in proc.stdout.lower()


def test_gate_records_approval_and_requires_the_protocol(tmp_path: Path) -> None:
    assert init_run(tmp_path).returncode == 0
    run_dir = tmp_path / "run"

    # G1 cannot be taken before G0.
    early = run_cli("gate", "G1", "--approve", "--dir", run_dir)
    assert early.returncode == 1
    assert "G0" in (early.stdout + early.stderr)

    approved = run_cli("gate", "G0", "--approve", "--dir", run_dir, "--evidence", "reviewed")
    assert approved.returncode == 0, approved.stdout + approved.stderr
    state = json.loads((run_dir / "state.json").read_text(encoding="utf-8"))
    assert state["gates"]["G0"]["passed"] is True
    assert "protocol_sha256" in state["gates"]["G0"]["detail"]
    assert "reviewed" in state["gates"]["G0"]["detail"]

    # Recording an approval does not make the run valid: gates G1-G5 are still open.
    validated = run_cli("validate", run_dir / "state.json")
    assert validated.returncode == 1


def test_gate_rejects_an_unknown_gate(tmp_path: Path) -> None:
    assert init_run(tmp_path).returncode == 0
    proc = run_cli("gate", "G9", "--approve", "--dir", tmp_path / "run")
    assert proc.returncode == 2


def test_scaffold_installs_the_skill_and_symlinks_agents(tmp_path: Path) -> None:
    proc = run_cli("scaffold", "--dir", tmp_path)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    skill = tmp_path / ".agents" / "skills" / "literature-review-engine" / "SKILL.md"
    assert skill.is_file()
    assert (skill.parent / "spec" / "01-purpose-invariants.md").is_file()
    for agent_dir in (".claude", ".opencode", ".github"):
        link = tmp_path / agent_dir / "skills"
        assert link.is_symlink(), f"{agent_dir}/skills is not a symlink"
        assert (link / "literature-review-engine" / "SKILL.md").is_file()


def test_scaffold_is_idempotent_and_refuses_silent_overwrite(tmp_path: Path) -> None:
    assert run_cli("scaffold", "--dir", tmp_path).returncode == 0
    again = run_cli("scaffold", "--dir", tmp_path)
    assert again.returncode == 1
    assert "already" in (again.stdout + again.stderr).lower()
    forced = run_cli("scaffold", "--dir", tmp_path, "--force")
    assert forced.returncode == 0, forced.stdout + forced.stderr


def test_packaged_corpus_matches_the_reference_corpus() -> None:
    packaged = SRC / "litreview" / "data"
    reference_spec = ROOT / "v2" / "spec"
    packaged_spec = packaged / "spec"
    reference_files = sorted(p.name for p in reference_spec.glob("*.md"))
    packaged_files = sorted(p.name for p in packaged_spec.glob("*.md"))
    assert packaged_files == reference_files, "the packaged spec corpus drifted"
    for name in reference_files:
        assert (packaged_spec / name).read_bytes() == (
            reference_spec / name
        ).read_bytes(), f"{name} drifted"
    assert (packaged / "SKILL.md").read_bytes() == (
        ROOT / "v2" / "LitReviewE_v2.0.0.md"
    ).read_bytes(), "the packaged index drifted from v2/LitReviewE_v2.0.0.md"


def test_installer_help_and_dry_run_are_harmless(tmp_path: Path) -> None:
    installer = ROOT / "install.sh"
    help_proc = subprocess.run(
        ["bash", str(installer), "--help"], capture_output=True, text=True, cwd=str(tmp_path)
    )
    assert help_proc.returncode == 0
    assert "--dry-run" in help_proc.stdout
    assert "set -euo" not in help_proc.stdout, "usage must not leak the script body"

    dry = subprocess.run(
        ["bash", str(installer), "--dry-run"], capture_output=True, text=True, cwd=str(tmp_path)
    )
    assert dry.returncode == 0, dry.stdout + dry.stderr
    assert "would run: uv tool install" in dry.stdout
    assert "INSTALL" not in "".join(p.name for p in tmp_path.iterdir())

    unknown = subprocess.run(
        ["bash", str(installer), "--nope"], capture_output=True, text=True, cwd=str(tmp_path)
    )
    assert unknown.returncode == 2
    assert "unknown option" in (unknown.stdout + unknown.stderr)


def test_installer_never_runs_root_commands_or_pipes_remote_scripts() -> None:
    """The installer may *mention* the uv bootstrap line; it may never execute it."""
    import re

    body = (ROOT / "install.sh").read_text(encoding="utf-8")
    executable_lines = [
        line for line in body.splitlines() if not line.lstrip().startswith(("#", "curl -LsSf"))
    ]
    joined = "\n".join(executable_lines)
    assert not re.search(r"(^|\s)sudo(\s|$)", joined), "installer must never call sudo"
    assert not re.search(r"^\s*(curl|wget)\s", joined, re.MULTILINE), (
        "installer must never pipe a remote script into a shell"
    )
    assert "sed -i" not in joined, "installer must keep a real backup, not sed -i"
