"""The F2 workflow verbs: ``init``, ``status``, ``gate`` and ``scaffold``.

None of these judges a run. ``gate`` records a human decision together with the digest of the protocol it froze;
``status`` reports what the enforcer already computed; ``init`` and ``scaffold`` only write files. The verdict stays
in :mod:`litreview.enforce`, which is the single implementation of every check.
"""

from __future__ import annotations

import datetime
import json
import os
import shutil
import sys
from pathlib import Path

from . import __version__, enforce, protocol

SKILL_NAME = "literature-review-engine"
DATA_DIR = Path(__file__).resolve().parent / "data"
AGENT_SYMLINK_DIRS = (".claude", ".opencode", ".github")

# C11..C16 are the enforcer's gate checks (spec/03.1). They verify that the recorded
# decision agrees with the state; none of them is the gate itself.
GATE_CHECKS = {"G0": "C11", "G1": "C12", "G2": "C13", "G3": "C14", "G4": "C15", "G5": "C16"}


class WorkflowError(Exception):
    """A refusal that has a specific exit code and a message the user can act on."""

    def __init__(self, message: str, code: int = 1) -> None:
        super().__init__(message)
        self.code = code


def slugify(text: str, limit: int = 48) -> str:
    keep = [character.lower() if character.isalnum() else "-" for character in text]
    slug = "".join(keep)
    while "--" in slug:
        slug = slug.replace("--", "-")
    return slug.strip("-")[:limit].strip("-") or "run"


def today() -> str:
    return datetime.date.today().isoformat()


def write_json(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    os.replace(temporary, path)


def resolve_run_dir(target: str | Path) -> Path:
    path = Path(target)
    if path.is_file():
        if path.name != "state.json":
            raise WorkflowError("expected a run directory or a state.json, got %s" % path, 2)
        return path.parent
    if not path.is_dir():
        raise WorkflowError("no such run directory: %s" % path, 2)
    if not (path / "state.json").is_file():
        raise WorkflowError("no state.json in %s" % path, 2)
    return path


def load_state(run_dir: Path) -> dict:
    try:
        state = json.loads((run_dir / "state.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise WorkflowError("cannot read %s: %s" % (run_dir / "state.json", error), 2) from error
    if not isinstance(state, dict):
        raise WorkflowError("state.json must hold a JSON object", 2)
    return state


def parse_sources(specs: list[str]) -> list[dict]:
    """Parse ``name:class:route`` triples.

    ``class`` is P (primary), I (indexed) or G (grey); ``route`` is direct or web_search.
    Observability is deliberately not accepted here: it belongs to the connectivity probe,
    not to a command line, so every source starts at ``none``.
    """
    parsed = []
    for spec in specs:
        parts = [part.strip() for part in spec.split(":")]
        if len(parts) != 3 or not all(parts):
            raise WorkflowError(
                "each --sources entry looks like name:class:route, for example "
                "'OpenAlex:P:direct'; got %r" % spec,
                2,
            )
        name, klass, route = parts
        if klass not in {"P", "I", "G"}:
            raise WorkflowError("source class must be P, I or G; got %r" % klass, 2)
        if route not in {"direct", "web_search"}:
            raise WorkflowError("source route must be direct or web_search; got %r" % route, 2)
        parsed.append({"name": name, "class": klass, "route": route})
    return parsed


def cmd_init(
    *,
    question: str,
    subtopics: list[str],
    sources: list[str],
    contexts: list[str],
    methods: list[str],
    profile: str,
    directory: str | Path | None,
    publication_window: list[int] | None,
    language: str,
    force: bool,
) -> int:
    if not question.strip():
        raise WorkflowError("a review question is required", 2)
    if not [topic for topic in subtopics if topic.strip()]:
        raise WorkflowError(
            "at least one --subtopics entry is required: the scope is the one input the "
            "specification does not default (spec/02-inputs.md)",
            2,
        )
    if not sources:
        raise WorkflowError(
            "at least one --sources entry is required: the working state declares its sources "
            "and a coverage claim may never rest on an undeclared one (spec/02-inputs.md)",
            2,
        )
    if profile not in protocol.EXECUTION_PROFILES:
        raise WorkflowError(
            "--profile must be one of %s" % ", ".join(protocol.EXECUTION_PROFILES), 2
        )
    run_id = slugify(question)
    run_dir = Path(directory) if directory else Path("runs") / run_id
    if run_dir.exists() and not force:
        raise WorkflowError(
            "%s already exists; refusing to overwrite a run (use --force to replace it)"
            % run_dir,
            1,
        )
    state = protocol.build_initial_state(
        run_id=run_dir.name or run_id,
        question=question,
        subtopics=subtopics,
        contexts=contexts,
        method_families=methods,
        sources=parse_sources(sources),
        profile=profile,
        date=today(),
        skill_version=__version__,
        publication_window=publication_window,
        language=language,
    )
    write_json(run_dir / "state.json", state)
    (run_dir / "protocol.md").write_text(
        protocol.render_protocol_md(state, question), encoding="utf-8"
    )
    print("created %s" % (run_dir / "state.json"))
    print("created %s" % (run_dir / "protocol.md"))
    print("")
    print("next: read the protocol, then freeze it with")
    print("  litreview gate G0 --approve --dir %s" % run_dir)
    return 0


def cmd_status(*, directory: str | Path, verbose: bool) -> int:
    run_dir = resolve_run_dir(directory)
    state = load_state(run_dir)
    report = enforce.evaluate(state, enforce.load_schema())

    print("run: %s" % state["run"]["run_id"])
    print("date: %s   skill_version: %s" % (state["run"]["date"], state["run"]["skill_version"]))
    print("")
    print("gates: recorded value, and whether the enforcer finds the recorded decision")
    print("       consistent with the state (a consistency pass is not a passed gate)")
    for gate_id in protocol.GATES:
        check = next(
            (item for item in report["checks"] if item["id"] == GATE_CHECKS[gate_id]), None
        )
        recorded = state["gates"].get(gate_id)
        passed = recorded.get("passed") if isinstance(recorded, dict) else recorded
        print(
            "  %s recorded=%-5s consistency=%s"
            % (gate_id, str(bool(passed)).lower(), (check["status"] if check else "n/a"))
        )
    counts = state["counts"]
    print("")
    print(
        "counts: retrieved=%d unique=%d screened=%d included=%d unresolved=%d"
        % (
            counts.get("retrieved_hits", 0),
            counts.get("unique_studies_identified", 0),
            counts.get("stage1_screened", 0),
            counts.get("included", 0),
            counts.get("unresolved", 0),
        )
    )
    print(
        "completion_status: derived=%s recorded=%s"
        % (
            report["completion_status"]["derived"],
            report["completion_status"]["recorded"] or "none",
        )
    )
    print(
        "delivery: %s -- %s"
        % ("permitted" if report["delivery"]["permitted"] else "not permitted", report["delivery"]["note"])
    )
    failing = [check for check in report["checks"] if check["status"] == "fail"]
    if failing:
        print("")
        print("failing checks: %s" % ", ".join(check["id"] for check in failing))
        if verbose:
            for check in failing:
                print("  %s %s: %s" % (check["id"], check["rule"], check["detail"]))
    return 0


def cmd_gate(*, gate: str, directory: str | Path, evidence: str | None, force: bool) -> int:
    if gate not in protocol.GATES:
        raise WorkflowError("unknown gate %r; expected one of %s" % (gate, ", ".join(protocol.GATES)), 2)
    run_dir = resolve_run_dir(directory)
    protocol_path = run_dir / "protocol.md"
    if not protocol_path.is_file() or not protocol_path.read_text(encoding="utf-8").strip():
        raise WorkflowError(
            "G0 freezes a written protocol and %s is missing or empty" % protocol_path, 1
        )
    state = load_state(run_dir)

    index = protocol.GATES.index(gate)
    for earlier in protocol.GATES[:index]:
        recorded = state["gates"].get(earlier)
        passed = recorded.get("passed") if isinstance(recorded, dict) else recorded
        if passed is not True:
            raise WorkflowError(
                "cannot record %s before %s has passed: the gate chain is sequential and "
                "the enforcer checks it (spec/03.1, R-3.1-42..R-3.1-50)" % (gate, earlier),
                1,
            )

    recorded = state["gates"].get(gate)
    already = recorded.get("passed") if isinstance(recorded, dict) else recorded
    if already is True and not force:
        raise WorkflowError("%s is already recorded as passed; use --force to re-record it" % gate, 1)

    digest = protocol.sha256_text(protocol_path.read_text(encoding="utf-8"))
    detail = "protocol_sha256=%s; approved %s; evidence: %s" % (
        digest,
        today(),
        evidence or "human approval recorded through the CLI",
    )
    state["gates"][gate] = {"passed": True, "detail": detail}
    write_json(run_dir / "state.json", state)
    print("%s recorded as passed" % gate)
    print("  protocol_sha256=%s" % digest)
    print("  detail: %s" % detail)
    print("")
    print("recording an approval does not make the run valid; the enforcer still decides:")
    print("  litreview validate %s" % (run_dir / "state.json"))
    return 0


def cmd_scaffold(*, directory: str | Path, force: bool) -> int:
    target = Path(directory)
    target.mkdir(parents=True, exist_ok=True)
    destination = target / ".agents" / "skills" / SKILL_NAME
    if destination.exists() and not force:
        raise WorkflowError(
            "%s already exists; refusing to overwrite an installed skill (use --force)" % destination,
            1,
        )
    agents_skills = target / ".agents" / "skills"
    agents_skills.mkdir(parents=True, exist_ok=True)
    if destination.exists():
        shutil.rmtree(destination)
    destination.mkdir()
    shutil.copy2(DATA_DIR / "SKILL.md", destination / "SKILL.md")
    shutil.copytree(DATA_DIR / "spec", destination / "spec")
    print("installed %s (%d spec files)" % (destination, len(list((destination / "spec").glob("*.md")))))

    for agent_dir in AGENT_SYMLINK_DIRS:
        parent = target / agent_dir
        parent.mkdir(parents=True, exist_ok=True)
        link = parent / "skills"
        relative = Path("..") / ".agents" / "skills"
        if link.is_symlink():
            if link.resolve() == (parent / relative).resolve():
                print("kept %s -> %s" % (link, relative))
                continue
            if not force:
                print("warning: %s points elsewhere; left untouched (use --force)" % link, file=sys.stderr)
                continue
            link.unlink()
        elif link.exists():
            print("warning: %s exists and is not a symlink; left untouched" % link, file=sys.stderr)
            continue
        link.symlink_to(relative)
        print("linked %s -> %s" % (link, relative))
    print("")
    print("the skill is now discoverable by agents that read .agents/skills, .claude/skills,")
    print(".opencode/skills or .github/skills")
    return 0
