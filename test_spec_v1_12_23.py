"""Regression checks for LitReviewE_v1.12.23.md against the approved baseline v1.12.22.

Each test pins one rule the 1.12.23 revision introduces or must not break.
Run: python3 test_spec_v1_12_23.py
"""

import re
import sys
import pathlib

SPEC = pathlib.Path("LitReviewE_v1.12.23.md").read_text(encoding="utf-8")
BASE = pathlib.Path("LitReviewE_v1.12.22.md").read_text(encoding="utf-8")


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


def example_yaml():
    block = re.search(r"```yaml\n(.*?)```", SPEC, re.S)
    assert block, "missing example YAML block"
    import yaml

    return yaml.safe_load(block.group(1))


def test_version_is_1_12_23():
    assert "| Version | 1.12.23" in SPEC
    assert "This revision (1.12.23)" in SPEC
    note = section(SPEC, "Revision history")
    for numbered in ("2", "3", "3.1", "4.2", "4.6", "7"):
        assert "§" + numbered in note, "revision note omits §" + numbered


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


def test_structure_and_no_unauthorized_drift():
    assert SPEC.count("```") % 2 == 0
    headings = re.findall(r"^#{2,4} +(\d+(?:\.\d+)*)\.? ", SPEC, re.M)
    for reference in set(re.findall(r"§{1,2}\s?(\d+(?:\.\d+)*)", SPEC)):
        assert reference in headings, "unresolved cross-reference §" + reference
    for line in SPEC.split("## 2. Inputs", 1)[1].split("\n## ", 1)[0].splitlines():
        if line.startswith("|") and not set(line) <= set("|-: "):
            assert len(line.strip().strip("|").split("|")) == 3, line[:70]
    # sections the revision is not allowed to touch stay byte-identical to the baseline
    for number in ("1", "4.1", "4.3", "4.4", "4.5", "5.1", "5.1.1", "5.1.2", "5.2", "5.3", "6", "9"):
        assert section(SPEC, number) == section(BASE, number), "drift in §" + number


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
    body = section(SPEC, "3.1").split("**Persistent state.**", 1)[1].split("**")[0]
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
