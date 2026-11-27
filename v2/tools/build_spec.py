#!/usr/bin/env python3
"""Assemble the phase-split normative specification and check its invariants.

The specification is split across ``spec/*.md`` in the order listed by ``ORDER``.
``assemble()`` reproduces the single-document corpus that earlier consumers parsed
by heading, so section extraction (``section(text, "4.2")``) keeps working.

Run ``python3 tools/build_spec.py --check`` to validate the register invariants:

* every ``ORDER`` file exists and nothing else lives in ``spec/`` except the
  allowlisted non-assembled files;
* the index section map matches ``ORDER``;
* every rule ID matches ``**R-<section>-<nn>**``, is unique, and ascends within
  its section in document order;
* every line that contains an uppercase register keyword carries a rule ID,
  except table rows, fenced blocks and rationale blockquotes, which are
  declarative or non-normative by construction;
* every heading of the original corpus is present with the same rank.

Standard library only.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC_DIR = ROOT / "spec"
INDEX = ROOT / "LitReviewE_v2.0.0.md"

ORDER = [
    "01-purpose-invariants.md",
    "02-inputs.md",
    "03-phase0-protocol.md",
    "03.1-execution-assurance.md",
    "03.2-execution-profiles.md",
    "04-phase1-search.md",
    "04.5-protocol-changes.md",
    "04.6-citation-chasing.md",
    "05-phase2-extraction.md",
    "05.2-synthesis.md",
    "05.3-taxonomy-tree.md",
    "06-phase3-drafting.md",
    "07-output-contract.md",
    "08-example.md",
    "09-integration.md",
    "99-revision-history.md",
]

NON_ASSEMBLED = ["informative-open-questions.md"]

EXPECTED_HEADINGS = [
    "## 1. Purpose and invariants",
    "## 2. Inputs",
    "## 3. Phase 0: Protocol",
    "## 3.1 Execution assurance",
    "## 3.2 Proportional execution profiles",
    "## 4. Phase 1: Search and screening",
    "### 4.1 Sources",
    "### 4.2 Queries and stopping",
    "### 4.3 Retrieval and deduplication",
    "### 4.4 Screening",
    "### 4.5 Protocol changes",
    "### 4.6 Citation chasing",
    "## 5. Phase 2: Extraction and synthesis",
    "### 5.1 DELTA record (the extraction form)",
    "### 5.1.1 DELTA-derived methodological appraisal (mandatory; non-exclusionary)",
    "### 5.1.2 Optional SI-01 claim–evidence semantic assessment (source-grounded integration)",
    "### 5.2 Synthesis",
    "### 5.3 Taxonomy tree",
    "## 6. Phase 3: Drafting",
    "## 7. Output: `InputGatedEvidence.md`",
    "### Final check",
    "## 8. Example",
    "## 9. Optional executable integration and regression expectations",
    "## Revision history",
]

INDEX_HEADINGS = [
    "## Metadata",
    "## How to read this specification",
    "## Normative register",
    "## Section map",
    "## Execution order",
]

RULE_RE = re.compile(r"^\*\*R-([0-9]+(?:\.[0-9]+)*)-([0-9]{2})\*\*")
LIST_PREFIX_RE = re.compile(r"^[ \t]*(?:[-*+][ \t]+)?")
KEYWORD_RE = re.compile(r"\b(MUST NOT|MUST|SHOULD NOT|SHOULD|MAY)\b")
INFORMATIVE_RE = re.compile(r"^<!--\s*informative:.*-->\s*$")


def _body(path: Path) -> str:
    """File text with the informative marker comment removed."""
    lines = path.read_text(encoding="utf-8").splitlines()
    return "\n".join(line for line in lines if not INFORMATIVE_RE.match(line)).strip()


def assemble(spec_dir: Path | None = None) -> str:
    """Return the assembled normative corpus, in ORDER, joined by a blank line."""
    directory = Path(spec_dir) if spec_dir is not None else SPEC_DIR
    bodies = [_body(directory / name) for name in ORDER if (directory / name).is_file()]
    return "\n\n".join(bodies) + "\n"


def _rule_ids(text: str):
    """Yield (section, number, line_number) for every rule-ID line in text."""
    for number, line in enumerate(text.splitlines(), start=1):
        match = RULE_RE.match(LIST_PREFIX_RE.sub("", line))
        if match:
            yield match.group(1), int(match.group(2)), number


def _code_and_rationale_lines(text: str):
    """Return the set of line indexes that are fenced-block or blockquote lines."""
    excluded = set()
    fence = False
    for index, line in enumerate(text.splitlines(), start=1):
        stripped = line.lstrip()
        if stripped.startswith("```"):
            fence = not fence
            excluded.add(index)
            continue
        if fence or stripped.startswith(">") or stripped.startswith("|"):
            excluded.add(index)
    return excluded


def _section_map_files(index_text: str) -> list[str]:
    if "## Section map" not in index_text:
        return []
    block = index_text.split("## Section map", 1)[1]
    for marker in ("## Execution order", "## "):
        if marker in block and marker != "## ":
            block = block.split(marker, 1)[0]
            break
    files = []
    for line in block.splitlines():
        if not line.startswith("|"):
            continue
        cells = line.strip().strip("|").split("|")
        if len(cells) < 2:
            continue
        candidate = cells[1].strip().strip("`")
        if candidate.endswith(".md"):
            files.append(candidate)
    return files


def check(spec_dir: Path | None = None, index: Path | None = None) -> list[str]:
    """Return a list of human-readable violations; empty means the corpus is valid."""
    directory = Path(spec_dir) if spec_dir is not None else SPEC_DIR
    index_path = Path(index) if index is not None else INDEX
    violations: list[str] = []

    for name in ORDER:
        if not (directory / name).is_file():
            violations.append(f"missing spec file: spec/{name}")

    if directory.is_dir():
        for path in sorted(directory.glob("*.md")):
            if path.name not in ORDER and path.name not in NON_ASSEMBLED:
                violations.append(f"unexpected file in spec/: spec/{path.name}")

    if not index_path.is_file():
        violations.append(f"missing index: {index_path.name}")
        declared: list[str] = []
    else:
        index_text = index_path.read_text(encoding="utf-8")
        for heading in INDEX_HEADINGS:
            if heading not in index_text:
                violations.append(f"index is missing heading: {heading}")
        declared = _section_map_files(index_text)
        if declared != ORDER:
            missing = [name for name in ORDER if name not in declared]
            extra = [name for name in declared if name not in ORDER]
            if missing:
                violations.append("section map omits: " + ", ".join(missing))
            if extra:
                violations.append("section map lists unknown files: " + ", ".join(extra))
            if not missing and not extra:
                violations.append("section map order does not match ORDER")

    text = assemble(directory)
    seen: dict[str, int] = {}
    last: dict[str, int] = {}
    excluded = _code_and_rationale_lines(text)

    for section, number, line_number in _rule_ids(text):
        key = f"R-{section}-{number:02d}"
        if key in seen:
            violations.append(f"duplicate rule ID {key} (lines {seen[key]} and {line_number})")
        seen[key] = line_number
        if section in last and number <= last[section]:
            violations.append(
                f"rule ID {key} does not ascend within section {section} (line {line_number})"
            )
        last[section] = max(last.get(section, 0), number)

    for line_number, line in enumerate(text.splitlines(), start=1):
        if line_number in excluded:
            continue
        if not KEYWORD_RE.search(line):
            continue
        if not RULE_RE.match(LIST_PREFIX_RE.sub("", line)):
            violations.append(
                f"line {line_number}: register keyword without a rule ID: {line[:70]}"
            )

    corpus_lines = set(text.splitlines())
    for heading in EXPECTED_HEADINGS:
        if heading not in corpus_lines:
            violations.append(f"missing or altered heading: {heading}")

    return violations


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Assemble and check the normative specification.")
    parser.add_argument("--check", action="store_true", help="validate invariants and exit 1 on violation")
    parser.add_argument("--spec-dir", type=Path, default=None)
    parser.add_argument("--index", type=Path, default=None)
    arguments = parser.parse_args(argv)

    if arguments.check:
        violations = check(arguments.spec_dir, arguments.index)
        if violations:
            for violation in violations:
                print("VIOLATION", violation)
            return 1
        directory = arguments.spec_dir or SPEC_DIR
        text = assemble(directory)
        print(f"OK: {len(ORDER)} files, {len(list(_rule_ids(text)))} rules, {len(text.splitlines())} lines")
        return 0

    sys.stdout.write(assemble(arguments.spec_dir))
    return 0


if __name__ == "__main__":
    sys.exit(main())
