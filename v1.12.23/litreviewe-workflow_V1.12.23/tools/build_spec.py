"""Assemble and check the split LitReviewE v1.12.23 specification.

The specification body lives in ``spec/`` as one file per section. This module
concatenates them in the explicit ``ORDER`` manifest (never a lexicographic
sort: ``03-phase0-protocol.md`` would otherwise sort after
``03.1-execution-assurance.md`` because ``-`` (0x2D) sorts before ``.``
(0x2E)) and verifies the mechanical invariants of the normative register.

Usage:
    python3 tools/build_spec.py            # print the assembled corpus on stdout
    python3 tools/build_spec.py --check    # verify invariants, exit 0 when clean

Standard library only.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

SPEC_DIR = Path(__file__).resolve().parent.parent / "spec"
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

INDEX_NAME = "LitReviewE_v1.12.23.md"
SECTION_MAP_HEADING = "## Section map"

# Every numbered (and numbered-descendant) heading of the original monolith,
# in original order, as (rank, heading text). The title and ``## Metadata``
# stay in the index and are deliberately absent here.
EXPECTED_HEADINGS = [
    (2, "## 1. Purpose and invariants"),
    (2, "## 2. Inputs"),
    (2, "## 3. Phase 0: Protocol"),
    (2, "## 3.1 Execution assurance"),
    (2, "## 3.2 Proportional execution profiles"),
    (2, "## 4. Phase 1: Search and screening"),
    (3, "### 4.1 Sources"),
    (3, "### 4.2 Queries and stopping"),
    (3, "### 4.3 Retrieval and deduplication"),
    (3, "### 4.4 Screening"),
    (3, "### 4.5 Protocol changes"),
    (3, "### 4.6 Citation chasing"),
    (2, "## 5. Phase 2: Extraction and synthesis"),
    (3, "### 5.1 DELTA record (the extraction form)"),
    (3, "### 5.1.1 DELTA-derived methodological appraisal (mandatory; non-exclusionary)"),
    (3, "### 5.1.2 Optional SI-01 claim–evidence semantic assessment (source-grounded integration)"),
    (3, "### 5.2 Synthesis"),
    (3, "### 5.3 Taxonomy tree"),
    (2, "## 6. Phase 3: Drafting"),
    (2, "## 7. Output: `InputGatedEvidence.md`"),
    (3, "### Final check"),
    (2, "## 8. Example"),
    (2, "## 9. Optional executable integration and regression expectations"),
    (2, "## Revision history"),
]

RULE_RE = re.compile(r"^\*\*R-([0-9]+(?:\.[0-9]+)*)-([0-9]{2})\*\*")
RULE_ANY_RE = re.compile(r"\*\*R-([0-9]+(?:\.[0-9]+)*)-([0-9]{2})\*\*")
KEYWORD_RE = re.compile(r"\b(MUST NOT|MUST|SHOULD NOT|SHOULD|MAY)\b")
HEADING_RE = re.compile(r"^(#{1,6}) (.+)$")
NUMBERED_HEADING_RE = re.compile(r"^(#{2,6}) ([0-9]+(?:\.[0-9]+)*)\.? ")
LIST_MARKER_RE = re.compile(r"^(?:[-*+]|[0-9]+[.)])\s+")

INFORMATIVE_MARKER = "<!-- informative: no normative rules in this file -->"


def _spec_dir(spec_dir):
    return Path(spec_dir) if spec_dir is not None else SPEC_DIR


def _body(path):
    """File contents without trailing newlines and without YAML frontmatter."""
    text = path.read_text(encoding="utf-8")
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            text = text[end + 5 :]
    return text.rstrip("\n")


def assemble(spec_dir=None) -> str:
    """Concatenate the ORDER bodies, joined by exactly two newlines."""
    root = _spec_dir(spec_dir)
    return "\n\n".join(_body(root / name) for name in ORDER)


def _strip_line(line):
    """Remove optional leading whitespace, a list marker, and a table pipe."""
    stripped = line.lstrip()
    marker = LIST_MARKER_RE.match(stripped)
    if marker:
        stripped = stripped[marker.end() :].lstrip()
    if stripped.startswith("|"):
        stripped = stripped[1:].lstrip()
    return stripped


def _rules(text):
    """Yield (line_number, section_or_None, rule_id, line) for rule lines."""
    section = None
    for number, line in enumerate(text.split("\n"), 1):
        heading = HEADING_RE.match(line)
        if heading:
            numbered = NUMBERED_HEADING_RE.match(line)
            if numbered:
                section = numbered.group(2)
            continue
        match = RULE_RE.match(_strip_line(line))
        if match:
            yield number, section, "R-%s-%s" % (match.group(1), match.group(2)), line


def _section_map_files(index_text):
    lines = index_text.split("\n")
    try:
        start = lines.index(SECTION_MAP_HEADING)
    except ValueError:
        return None
    files = []
    for line in lines[start + 1 :]:
        if line.startswith("## "):
            break
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) < 2:
            continue
        file_cell = cells[1].strip("`")
        if not file_cell.endswith(".md"):
            continue
        files.append(file_cell)
    return files


def check(spec_dir=None) -> list:
    """Return a list of human-readable violations; empty means OK."""
    root = _spec_dir(spec_dir)
    violations = []

    for name in ORDER:
        if not (root / name).is_file():
            violations.append("missing assembly file: spec/%s" % name)
    if violations:
        return violations

    allowed = set(ORDER) | set(NON_ASSEMBLED)
    for path in sorted(root.glob("*.md")):
        if path.name not in allowed:
            violations.append("unexpected file outside ORDER: spec/%s" % path.name)

    corpus = assemble(root)

    index_path = root.parent / INDEX_NAME
    if not index_path.is_file():
        violations.append("missing index: %s" % INDEX_NAME)
    else:
        mapped = _section_map_files(index_path.read_text(encoding="utf-8"))
        if mapped is None:
            violations.append("index has no '%s' section" % SECTION_MAP_HEADING)
        elif mapped != ORDER:
            violations.append(
                "index section map order differs from ORDER: %r" % (mapped,)
            )

    seen = {}
    order_by_section = {}
    for name in ORDER:
        text = (root / name).read_text(encoding="utf-8")
        for number, section, rule_id, line in _rules(text):
            location = "spec/%s:%d" % (name, number)
            if rule_id in seen:
                violations.append(
                    "duplicate rule id %s at %s (first at %s)"
                    % (rule_id, location, seen[rule_id])
                )
            else:
                seen[rule_id] = location
            if section is None:
                violations.append(
                    "%s: rule %s is outside any numbered section" % (location, rule_id)
                )
            elif RULE_RE.match(_strip_line(line)).group(1) != section:
                violations.append(
                    "%s: rule %s is numbered for section %s but lives in section %s"
                    % (location, rule_id, RULE_RE.match(_strip_line(line)).group(1), section)
                )
            else:
                order_by_section.setdefault(section, []).append(
                    (int(rule_id.rsplit("-", 1)[1]), location)
                )

    for section, numbers in order_by_section.items():
        expected = 1
        for number, location in numbers:
            if number != expected:
                violations.append(
                    "section %s: rule numbering expected %02d at %s, found %02d"
                    % (section, expected, location, number)
                )
            expected = number + 1

    for name in ORDER:
        text = (root / name).read_text(encoding="utf-8")
        for number, line in enumerate(text.split("\n"), 1):
            if not line.strip() or line.lstrip().startswith(">"):
                continue
            if line.lstrip().startswith(INFORMATIVE_MARKER):
                continue
            if KEYWORD_RE.search(line) and not RULE_RE.match(_strip_line(line)):
                violations.append(
                    "spec/%s:%d: register keyword without a rule id: %s"
                    % (name, number, line.strip()[:80])
                )

    for rule_id in RULE_ANY_RE.findall(corpus):
        pass

    present = []
    for line in corpus.split("\n"):
        heading = HEADING_RE.match(line)
        if heading:
            present.append((len(heading.group(1)), line))
    cursor = 0
    for rank, heading in EXPECTED_HEADINGS:
        found = None
        for position in range(cursor, len(present)):
            if present[position][1] == heading:
                found = position
                break
        if found is None:
            violations.append("missing heading in assembled corpus: %s" % heading)
        else:
            if present[found][0] != rank:
                violations.append(
                    "heading rank %d expected for %s, found %d"
                    % (rank, heading, present[found][0])
                )
            cursor = found + 1

    return violations


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if "--check" in argv:
        violations = check()
        for violation in violations:
            print(violation)
        if violations:
            return 1
        rules = sum(1 for name in ORDER for _ in _rules((SPEC_DIR / name).read_text(encoding="utf-8")))
        print("OK: %d files, %d rules" % (len(ORDER), rules))
        return 0
    sys.stdout.write(assemble() + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
