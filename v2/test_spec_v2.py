"""Regression checks for the phase-split LitReviewE v2.1.0 corpus.

The specification is split across ``spec/*.md`` and assembled by
``tools/build_spec.py``; these tests run against the *assembled* corpus, so the
heading-numbered section extraction of the inherited suite (``section(text,
"4.2")``) keeps working unchanged.

Each test pins one rule the inherited 1.12.23 document states, one structural
invariant of the phase split, or one no-semantic-loss property of the register
conversion. Two inherited tests are version-diff constraints and were adapted:
``test_version_is_1_12_23`` became ``test_version_is_2_0_0`` (the metadata row
and the revision note now live in the index and in §"Revision history"), and
the byte-equality drift test was replaced by ``test_corpus_invariants_hold``
and ``test_no_literal_drift_from_inherited_document``: byte equality against
v1.12.22 would forbid the register rewrite by construction, so the oracle
checks that every *literal* of the inherited document survives instead.

Two details of the replacement oracle are worth stating, because the inherited
document's shape does not match the assembled corpus one-to-one:

* the inherited frontmatter and ``## Metadata`` table are inherited into the
  index (``LitReviewE_v2.0.0.md``), which carries no normative body by design,
  so a literal survives when it occurs in the delivered package, i.e. index
  plus assembled corpus. No literal is allowlisted; each collected span is
  still required to occur verbatim;
* ``I1.``…``I6.`` are counted on the statement marker ``**I<n>.`` so that a
  cross-reference such as ``… override of I2 or I5.`` does not read as a second
  statement of I5.

Standard library only. The inherited suite imported PyYAML to read the §8
example block; this suite keeps that constraint out and parses the block with a
small line-oriented parser that extracts only what the assertions need: the six
source mappings (``name``, ``reached``, ``retrieval_observability``, optional
``class`` and ``subtopics``), ``scope.contexts``, the two ``query_budget``
entries and ``bounded_limits``. The block is a flat mapping of scalars, one
sequence of flow mappings and two scalar maps, so a full YAML parser would be
an unnecessary dependency; the parser handles quoted scalars, flow sequences
and inline comments, and nothing else.

Paths are resolved from ``__file__``, so the suite runs from any working
directory.

Run: python3 test_spec_v2.py
"""

import re
import sys
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "tools"))
import build_spec

SOURCE = HERE / "_source" / "LitReviewE_v1.12.23.md"
INDEX = HERE / "LitReviewE_v2.0.0.md"
SPEC_DIR = HERE / "spec"

SPEC = build_spec.assemble()
INDEX_TEXT = INDEX.read_text(encoding="utf-8")
# What the package delivers: the index plus the assembled normative corpus.
# The inherited frontmatter and Metadata table are inherited into the index
# (they are not normative body), so literal survival is judged over both.
DELIVERED = INDEX_TEXT + "\n" + SPEC


def section(text, number):
    """Body of section `number`, up to the next heading of the same or higher rank."""
    lines = text.splitlines(True)
    head = re.compile(r"^(#{1,6}) " + re.escape(number) + r"(?:\.|\s|$)")
    for start, line in enumerate(lines):
        found = head.match(line)
        if not found:
            continue
        rank = len(found.group(1))
        body = []
        for line in lines[start + 1 :]:
            nxt = re.match(r"^(#{1,6}) ", line)
            if nxt and len(nxt.group(1)) <= rank:
                break
            body.append(line)
        return "".join(body)
    raise AssertionError("missing section %s" % number)


def final_check():
    return SPEC.split("### Final check", 1)[1]


# --- minimal parser for the informative §8 example block ---


def _split_flow(text):
    """Split a flow mapping or sequence body on top-level commas."""
    items = []
    current = ""
    quote = False
    depth = 0
    for char in text:
        if char == '"':
            quote = not quote
            current += char
            continue
        if not quote:
            if char in "[{":
                depth += 1
            elif char in "]}":
                depth -= 1
            elif char == "," and depth == 0:
                items.append(current)
                current = ""
                continue
        current += char
    if current.strip():
        items.append(current)
    return [item.strip() for item in items]


def _scalar(text):
    """Parse the scalar shapes used by the example: quoted, list, int, float."""
    value = text.strip()
    if value.startswith("[") and value.endswith("]"):
        inner = value[1:-1].strip()
        if not inner:
            return []
        return [_scalar(item) for item in _split_flow(inner)]
    if len(value) >= 2 and value.startswith('"') and value.endswith('"'):
        return value[1:-1]
    if re.fullmatch(r"-?[0-9]+", value):
        return int(value)
    if re.fullmatch(r"-?[0-9]+\.[0-9]+", value):
        return float(value)
    return value


def _strip_comment(line):
    """Drop a trailing ``# comment`` outside quotes and flow brackets."""
    quote = False
    depth = 0
    for index, char in enumerate(line):
        if char == '"':
            quote = not quote
        elif not quote and char in "[{":
            depth += 1
        elif not quote and char in "]}":
            depth -= 1
        elif char == "#" and not quote and depth == 0:
            return line[:index]
    return line


def _flow_mapping(body):
    mapping = {}
    for item in _split_flow(body):
        key, _, value = item.partition(":")
        mapping[key.strip()] = _scalar(value)
    return mapping


def example_yaml():
    block = re.search(r"```yaml\n(.*?)```", SPEC, re.S)
    assert block, "missing example YAML block"
    data = {}
    top = None
    for raw in block.group(1).splitlines():
        line = _strip_comment(raw)
        stripped = line.strip()
        if not stripped:
            continue
        if not line.startswith(" "):
            if stripped.startswith("-"):
                continue  # sequence item of a key the assertions do not read
            key, _, value = stripped.partition(":")
            top = key.strip()
            if value.strip():
                data[top] = _scalar(value)
            elif top in ("scope", "query_budget"):
                data[top] = {}
            else:
                data[top] = []
            continue
        if top == "scope":
            key, _, value = stripped.partition(":")
            data["scope"][key.strip()] = _scalar(value)
        elif top == "sources":
            assert stripped.startswith("-") and stripped.endswith("}"), stripped
            data["sources"].append(_flow_mapping(stripped[1:].strip()[1:-1]))
        elif top == "query_budget":
            key, _, value = stripped.partition(":")
            data["query_budget"][key.strip()] = _scalar(value)
    return data


# --- version and structure ---


def test_version_is_2_1_0():
    assert "| Version | 2.1.0" in INDEX_TEXT
    assert "This revision (1.12.23)" in SPEC
    assert "This revision (2.0.0)" in SPEC
    assert "This revision (2.1.0)" in SPEC
    note = section(SPEC, "Revision history")
    for numbered in ("2", "3", "3.1", "4.2", "4.6", "7"):
        assert "§" + numbered in note, "revision note omits §" + numbered


def test_corpus_invariants_hold():
    violations = build_spec.check()
    assert violations == [], violations
    assert SPEC.count("```") % 2 == 0
    headings = re.findall(r"^#{2,4} +(\d+(?:\.\d+)*)\.? ", SPEC, re.M)
    for reference in set(re.findall(r"§{1,2}\s?(\d+(?:\.\d+)*)", SPEC)):
        assert reference in headings, "unresolved cross-reference §" + reference


def _inherited_literals():
    """Every literal of the inherited document the conversion must preserve."""
    source = SOURCE.read_text(encoding="utf-8")
    literals = list(re.findall(r"`[^`\n]{1,199}`", source))
    fence = False
    for line in source.splitlines():
        if line.lstrip().startswith("```"):
            fence = not fence
            continue
        if fence:
            literals.append(line)
    literals.extend(re.findall(r'"[^"\n]*"', source))
    ordered = []
    seen = set()
    for literal in literals:
        if literal in seen:
            continue
        seen.add(literal)
        ordered.append(literal)
    return ordered


def test_no_literal_drift_from_inherited_document():
    literals = _inherited_literals()
    missing = [literal for literal in literals if literal not in DELIVERED]
    assert not missing, "literals lost from the delivered corpus: %r" % (missing,)


# --- normative register of the phase split ---


def _index_section_map():
    block = INDEX_TEXT.split("## Section map", 1)[1]
    block = block.split("## Execution order", 1)[0]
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


def test_every_spec_file_is_indexed():
    declared = _index_section_map()
    for name in build_spec.ORDER:
        assert name in declared, "index section map omits " + name
    assert declared == list(build_spec.ORDER), declared


def test_informative_files_are_not_assembled():
    assert "informative-open-questions.md" not in build_spec.ORDER
    for name in ("08-example.md", "99-revision-history.md"):
        markers = [
            line
            for line in (SPEC_DIR / name).read_text(encoding="utf-8").splitlines()
            if line.startswith("<!-- informative:")
        ]
        assert markers, name + " carries no informative marker"
        for marker in markers:
            assert marker not in SPEC, marker
    open_questions = (SPEC_DIR / "informative-open-questions.md").read_text(encoding="utf-8")
    identifiers = set(re.findall(r"OQ-[0-9]+", open_questions))
    assert "OQ-1" in identifiers
    assert "OQ-1" not in SPEC
    leaked = identifiers & set(re.findall(r"OQ-[0-9]+", SPEC))
    assert not leaked, "open-question identifiers leaked into the corpus: %r" % (sorted(leaked),)
    for heading in re.findall(r"^#{1,6} .*$", open_questions, re.M):
        if "OQ-" in heading:
            assert heading not in SPEC, heading


def test_register_keywords_are_uppercase_only():
    fence = False
    for number, line in enumerate(SPEC.splitlines(), start=1):
        stripped = line.lstrip()
        if stripped.startswith("```"):
            fence = not fence
            continue
        if fence or stripped.startswith(">") or stripped.startswith("|"):
            continue
        if not re.search(r"\b(MUST NOT|MUST|SHOULD NOT|SHOULD|MAY)\b", line):
            continue
        assert re.match(
            r"^(?:[-*+][ \t]+)?\*\*R-[0-9]+(?:\.[0-9]+)*-[0-9]{2}\*\*", stripped
        ), "line %d: register keyword without a rule ID: %s" % (number, line[:70])


def test_invariants_are_stated_once():
    body = section(SPEC, "1")
    for name in ("I1", "I2", "I3", "I4", "I5", "I6"):
        marker = "**" + name + "."
        assert marker in body, name + " is not stated in §1"
        assert SPEC.count(marker) == 1, name + " is stated more than once"


# --- inherited rule tests: observability declaration and its carve-outs ---


def test_observability_declared_and_frozen():
    inputs = section(SPEC, "2")
    assert "`retrieval_observability`" in inputs
    for value in ("`ordered_counts`", "`partial`", "`none`"):
        assert value in inputs, value
    assert "frozen at G0" in inputs
    protocol = section(SPEC, "3")
    assert "`retrieval_observability`" in protocol
    assert "changing it requires §4.5 approval" in protocol


def test_none_authorizes_no_claim():
    for number in ("2", "3.1", "4.2"):
        body = section(SPEC, number)
        assert re.search(
            r"`none`.{0,240}(fabricat|authorizes no)", body, re.S | re.I
        ), "no anti-fabrication clause in §" + number


def test_unobservable_counter_is_bounded_item_not_state_obligation():
    obligation = section(SPEC, "3.1")
    assert "(d) a counter that the source's declared `retrieval_observability` level does not expose" in obligation
    # the bounded item must have a real limit, otherwise "within its limits" is vacuous
    assert "probe-supported" in obligation
    assert "assessed as not applicable" in obligation
    assert "neither compliance nor exclusion" in obligation
    # every gate that consumes counts must carry the same carve-out
    assert "`undefined_by_environment`" in obligation.split("**G2 Screening:**")[1]
    assert "`undefined_by_environment`" in obligation.split("**G5 Delivery:**")[1]
    assert "`undefined_by_environment`" in final_check()
    # and the working-state/provenance requirements must not reimpose counters unconditionally
    assert "at the granularity the declared `retrieval_observability` level exposes" in obligation


def test_bounded_items_are_not_recorded_limits():
    # §7 defines Recorded limits as items that do NOT change the status, so a bounded item never lives there
    assert "do not change the status" in section(SPEC, "7")
    for number in ("3", "3.1", "7"):
        assert "Recorded limit and a bounded item" not in section(SPEC, number)
        assert "bounded item disclosed in Recorded limits" not in section(SPEC, number)


def test_budget_formula_covers_context_cells():
    budget = section(SPEC, "4.2")
    assert "mandatory coverage queries for that subtopic" in budget
    assert "plus one per required subtopic × context cell" in budget
    assert "never exhaust the ceiling by construction" in budget
    assert "does not consume query budget" in budget  # retry rule
    # a context-pair query must have a budget slot of its own, not silently spend a margin
    assert "context cells, included, must never exhaust" in budget or "context cells included, must never" in budget


def test_unobservable_stop_is_narrow_and_bounded():
    budget = section(SPEC, "4.2")
    marker = "`stop_not_certifiable (unobservable)`"
    assert marker in budget
    windows = [
        budget.split(marker)[0][-400:]
        if index == 0
        else budget[: index + len(marker)][-400:]
        for index in [m.start() for m in re.finditer(re.escape(marker), budget)]
    ]
    assert windows, "the unobservable stop is never defined in §4.2"
    guarded = [
        window
        for window in windows
        if "narrowed queries" in window and "contingency queries" in window
    ]
    assert guarded, (
        "the unobservable stop must still require the narrowed and contingency effort first"
    )
    assert any("yield category" in window for window in guarded), (
        "the stop requires an unobservable yield category"
    )


def test_example_matches_normative_fields():
    data = example_yaml()
    sources = data["sources"]
    assert len(sources) == 6
    for source in sources:
        assert "retrieval_observability" in source, source
        assert source["retrieval_observability"] in {"ordered_counts", "partial", "none"}
    # routes are baseline facts, not part of this revision
    routes = {s["name"]: s["reached"] for s in sources}
    assert routes["arXiv"] == "direct"
    assert routes["Semantic Scholar"] == "web search"
    assert routes["ITU-R and ETSI reports"] == "web search"
    # per-subtopic ceiling = mandatory coverage queries (sources + context cells) + 2 narrowed + 2 contingency
    contexts = len(data["scope"]["contexts"])
    for subtopic, ceiling in data["query_budget"].items():
        applicable = len(
            [
                s
                for s in sources
                if "subtopics" not in s or subtopic in s["subtopics"]
            ]
        )
        assert ceiling == applicable + contexts + 2 + 2, (subtopic, ceiling, applicable)


# --- second verification round: gaps reported against the first corrected draft ---


def test_unobservable_stop_is_not_an_effort_obligation():
    obligation = section(SPEC, "3.1")
    effort = obligation.split("A bounded item is a recorded shortfall", 1)[0]
    assert "`stop_not_certifiable" in obligation, "§3.1 never names the unobservable stop kind"
    assert "neither the saturation rule nor its budget" not in effort, (
        "§3.1 still makes every non-saturation, non-budget stop an effort obligation"
    )


def test_undeclared_level_is_not_defaulted_without_probe():
    row = [
        line
        for line in section(SPEC, "2").splitlines()
        if line.startswith("| `retrieval_observability`")
    ][0]
    assert "is not declared is treated as `none`" not in row
    assert "effort obligation" in row


def test_partial_source_counters_defer_to_exposed_granularity():
    chase = section(SPEC, "4.6")
    assert "declared `none` or `partial` records `not observable` for those counters" not in chase
    assert "does not expose" in chase


def test_budget_composition_identical_in_inputs_and_query_section():
    row = [
        line
        for line in section(SPEC, "2").splitlines()
        if line.startswith("| `query_budget`")
    ][0]
    assert "that those queries do not already carry" in row


def test_accounting_schema_counters_carry_the_carveout():
    schema = section(SPEC, "7").split("**Accounting schema", 1)[1].split(
        "**Accounting reconciliation", 1
    )[0]
    assert "retrieval_observability" in schema


def test_unobservable_yield_category_reaches_the_bounded_item():
    facts = section(SPEC, "3.1").split("**Unobservable environment facts.**", 1)[1]
    assert "stop_not_certifiable (unobservable)" in facts


def test_protocol_lists_the_third_contingency_rule():
    assert "third contingency query" in section(SPEC, "3")


def test_none_sources_have_an_allowed_stop_reason_vocabulary():
    provenance = section(SPEC, "7").split("**Search provenance", 1)[1].split(
        "**Factual and interpretive", 1
    )[0]
    assert "`not observable`" in provenance


# --- third verification round: residuals reported against the second corrected draft ---


def test_persistent_state_counters_defer_to_declaration():
    body = section(SPEC, "3.1").split("**Persistent state.**", 1)[1].split("\n**")[0]
    assert "yield category where the source layer makes it establishable" in body
    assert (
        "counters only at the granularity the declared `retrieval_observability` level exposes"
        in body
    ), "the persistent-state query field list re-imposes unobservable counters"


def test_yield_category_is_conditional_on_observability():
    paragraph = [
        text
        for text in section(SPEC, "4.2").splitlines()
        if "never conditional on observability" in text
    ][0]
    identity, _, rest = paragraph.partition("never conditional on observability")
    assert "yield category" not in identity, (
        "the yield category cannot be an unconditional identity field while "
        "stop_not_certifiable (unobservable) exists"
    )
    assert "wherever the source layer makes it establishable" in paragraph


def test_example_prose_source_count_matches_yaml():
    data = example_yaml()
    class_pi = [s for s in data["sources"] if s.get("class", "P") in ("P", "I")]
    prose = SPEC.split(
        "With this scope, coverage requires each subtopic in the", 1
    )[1][:60]
    assert "five class-P and class-I sources" in prose, (len(class_pi), prose)


# --- fourth verification round: coverage-clause contradiction and identity-field alignment ---


def test_saturation_stop_is_not_a_bounded_item():
    clause = [
        line
        for line in final_check().splitlines()
        if "every coverage requirement of §4.2 was met" in line
    ][0]
    assert "`stop_not_certifiable (unobservable)`" in clause
    assert "each a bounded item" not in clause, (
        "the bounded-item parenthetical must not swallow the heuristic-saturation branch"
    )
    assert "without satisfying the heuristic saturation condition" in section(SPEC, "3.1")


def test_coverage_clause_pins_the_unobservable_stop_precondition():
    clause = [
        line
        for line in final_check().splitlines()
        if "every coverage requirement of §4.2 was met" in line
    ][0]
    assert "two narrowed and two contingency queries" in clause, (
        "the checklist never verifies that the narrowed and contingency effort came first"
    )


def test_identity_field_set_is_consistent():
    provenance = [
        line
        for line in final_check().splitlines()
        if "every actually executed/reused distinct query appears" in line
    ][0]
    for field in ("query ID", "subtopic", "string", "date", "source", "route"):
        assert field in provenance, field


def test_example_does_not_assert_an_unestablishable_yield_category():
    prose = SPEC.split("The class-G source is declared `none`", 1)[1][:220]
    assert "and yield category" not in prose
    assert "where establishable" in prose


# --- field-set and composition enumerations must match the normative definition ---


def test_provenance_table_identity_fields_include_subtopic():
    paragraph = section(SPEC, "7").split("the table's identity fields", 1)[1][:60]
    assert "subtopic" in paragraph, paragraph


def test_budget_disclosure_composition_includes_context_cells():
    line = [
        text
        for text in section(SPEC, "7").splitlines()
        if "composition (" in text
    ][0]
    assert "subtopic × context cells" in line, line




# --- 2.1.0: the manual verification record (G0-G5 recomputation is retained, not asserted)


def _manual_record_block():
    """The manual verification block appended to §3.1."""
    obligation = section(SPEC, "3.1")
    parts = obligation.split("**Manual verification record.**", 1)
    assert len(parts) == 2, "§3.1 carries no manual verification record block"
    return parts[1]


def test_manual_verification_leaves_a_recomputable_log():
    body = _manual_record_block()
    assert "R-3.1-73" in body
    assert "recomputation log" in body
    assert "MUST NOT enter the review output" in body
    assert "one entry per applicable gate G0\u2013G5" in body, "the log does not cover the whole gate range"
    for gate in ("G0", "G5"):
        assert gate in body, "the recomputation log does not cover gate " + gate
    for recorded in ("the check performed", "the state fields read", "the values used"):
        assert recorded in body, "the log entry omits " + recorded
    assert "`pass`, `fail` or `undefined_by_environment`" in body
    # A missing or partial log is not a disclosure defect: it withholds the label.
    assert "R-3.1-74" in body
    assert "MUST NOT claim `PROTOCOL_MET`" in body
    assert "R-7-71" in body


def test_manual_check_set_is_closed_and_by_reference():
    body = _manual_record_block()
    assert "R-3.1-75" in body
    assert "no threshold is restated" in body
    for case in ("(a)", "(b)", "(c)", "(d)", "(e)"):
        assert case in body, "the closed manual check set omits case " + case
    for reference in ("R-3.1-06", "R-3.1-42", "R-3.1-50", "R-3.1-13", "R-3.1-18"):
        assert reference in body, "the check set does not cite " + reference
    # The set must not silently grow to cover judgment or retrieval.
    assert "R-3.1-66" in body
    assert "stay outside the set" in body


def test_manual_verification_is_disclosed_and_checked_in_the_output():
    contract = section(SPEC, "7")
    assert "R-7-70" in contract
    assert "Manual recomputation log:" in contract
    assert "R-3.1-59" in contract, "the manual line is not protected from being merged"
    assert "R-3.1-73" in contract
    check = final_check()
    assert "R-7-71" in check
    item = check.split("**R-7-71**", 1)[1]
    assert "R-3.1-73" in item or "R-7-70" in item
    assert "state_valid = false" in item
    assert "R-7-41" in item


def test_manual_self_audit_residual_is_recorded_as_a_tension():
    open_questions = (SPEC_DIR / "informative-open-questions.md").read_text(encoding="utf-8")
    assert "OQ-6" in open_questions
    assert "verification: manual" in open_questions
    assert "R-3.1-75" in open_questions
    assert "OQ-6" not in SPEC

if __name__ == "__main__":
    failures = 0
    for name, test in sorted(globals().items()):
        if name.startswith("test_") and callable(test):
            try:
                test()

                print("PASS", name)
            except AssertionError as error:
                failures += 1
                print("FAIL", name, "->", error)
    sys.exit(1 if failures else 0)
