"""Tests for the mechanical state enforcer (S3: schema + five equations + G0-G5).

The contract under test is ``v2/spec/07-output-contract.md`` (§7 accounting
schema R-7-29..R-7-32, equations R-7-33..R-7-39) and
``v2/spec/03.1-execution-assurance.md`` (working state, gates G0-G5,
statuses, validator boundary). ``v2/state.schema.json`` declares the validated
subset; ``v2/tools/enforce_state.py`` is the only implementation under test.

Every test builds a plain Python dict, writes it to a fresh
``tempfile.TemporaryDirectory()`` and runs the tool as a subprocess, so the
tests exercise the public CLI: exit codes, the ``--json`` report, the
``--list-checks`` contract and each check's reported status. Paths are
resolved from ``__file__``.

The base fixture is a fully consistent, fully observed state: the same shape
the §8 example describes (two subtopics, one context, three sources, one
class-G source declared ``none``), six screened unique studies and no open
obligation. Every other test mutates one fact of that fixture, which keeps
each failing check attributable to the single rule it pins.

Run: python3 test_enforce_state.py
"""

import json
import pathlib
import re
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
TOOL = HERE / "tools" / "enforce_state.py"
SCHEMA = HERE / "state.schema.json"

# The enforcer must report exactly these checks, in this order. The list is
# reproduced here (not imported from the tool) so the stable-ID test is a real
# contract check rather than a tautology.
ALL_CHECK_IDS = ["C%02d" % number for number in range(1, 19)]

SUBTOPIC_A = "Stochastic Resonance"
SUBTOPIC_B = "POMDP-based methods"
CONTEXT = "IoT systems"


def scope_line():
    """The R-3.1-58 machine scope line, naming every check the validator reports."""
    return (
        "The validator (enforce_state.py, 1.0.0) checked: "
        + ", ".join(ALL_CHECK_IDS)
        + ". The model recomputed from the state the structure, gates, coverage, "
        "counts, IDs and tier constraints the validator did not report. No check "
        "covered retrieval, screening judgment, or the factual accuracy of "
        "extracted values and claims; the model made those judgments and no "
        "independent reviewer checked them."
    )


def base_state():
    """A consistent, fully observed state with no open obligation."""
    return {
        "run": {
            "run_id": "RUN-2025-03-01",
            "date": "2025-03-01",
            "skill_version": "2.0.0",
            "protocol": {
                "review_question": (
                    "How are stochastic methods used in spectrum sensing?"
                ),
                "scope": {
                    "subtopics": [SUBTOPIC_A, SUBTOPIC_B],
                    "contexts": [CONTEXT],
                    "method_families": ["Stochastic-resonance detectors"],
                },
                "exclusions": [{"topic": "Shadowing models", "visibility": "hide"}],
                "publication_window": [2022, 2026],
                "execution_profile": "standard",
                "citation_chasing": "off",
                "taxonomy_mode": "landscape",
                "bounded_limits": {"max_fraction": 0.10},
                "per_query_stop": 20,
                "query_budget": {SUBTOPIC_A: 7, SUBTOPIC_B: 7},
                "max_papers": None,
                "publication_types": ["journal", "conference", "preprint"],
                "language": "English",
                "anchors_per_leaf": 2,
                "context_per_branch": 3,
                "section_char_cap": None,
                "source_diversity": {
                    "min_publisher_families": 3,
                    "max_family_share": 0.60,
                    "binding": False,
                },
                "waived_classes": [],
                "reuse_list": [],
                "citation_data_source": None,
            },
        },
        "sources": [
            {
                "name": "arXiv",
                "class": "P",
                "route": "direct",
                "retrieval_observability": "ordered_counts",
                "waiver": None,
                "subtopics": [SUBTOPIC_A, SUBTOPIC_B],
            },
            {
                "name": "Semantic Scholar",
                "class": "I",
                "route": "web_search",
                "retrieval_observability": "ordered_counts",
                "waiver": None,
                "subtopics": [SUBTOPIC_A, SUBTOPIC_B],
            },
            {
                "name": "ITU-R and ETSI reports",
                "class": "G",
                "route": "web_search",
                "retrieval_observability": "none",
                "waiver": None,
                "subtopics": [SUBTOPIC_B],
            },
        ],
        "queries": [
            {
                "id": "Q1",
                "kind": "coverage",
                "string": "stochastic resonance spectrum sensing",
                "subtopic": SUBTOPIC_A,
                "source": "arXiv",
                "date": "2025-03-02",
                "route": "direct",
                "stop_reason": "source_exhausted",
                "screened_hits": 10,
                "observable_unscreened_hits": 0,
                "yield_category": "yield",
            },
            {
                "id": "Q2",
                "kind": "coverage",
                "string": "stochastic resonance spectrum sensing",
                "subtopic": SUBTOPIC_A,
                "source": "Semantic Scholar",
                "date": "2025-03-02",
                "route": "direct",
                "stop_reason": "source_exhausted",
                "screened_hits": 8,
                "observable_unscreened_hits": 0,
                "yield_category": "yield",
            },
            {
                "id": "Q3",
                "kind": "coverage",
                "string": "POMDP belief-state spectrum sensing",
                "subtopic": SUBTOPIC_B,
                "source": "ITU-R and ETSI reports",
                "date": "2025-03-02",
                "route": "web_search",
                "stop_reason": "not observable",
                "screened_hits": "not observable",
                "observable_unscreened_hits": "not observable",
                "yield_category": "not observable",
            },
            {
                "id": "Q4",
                "kind": "coverage",
                "string": "POMDP belief-state spectrum sensing",
                "subtopic": SUBTOPIC_B,
                "source": "arXiv",
                "date": "2025-03-03",
                "route": "direct",
                "stop_reason": "source_exhausted",
                "screened_hits": 12,
                "observable_unscreened_hits": 0,
                "yield_category": "yield",
            },
            {
                "id": "Q5",
                "kind": "coverage",
                "string": "POMDP belief-state spectrum sensing",
                "subtopic": SUBTOPIC_B,
                "source": "Semantic Scholar",
                "date": "2025-03-03",
                "route": "direct",
                "stop_reason": "source_exhausted",
                "screened_hits": 9,
                "observable_unscreened_hits": 0,
                "yield_category": "yield",
            },
            {
                "id": "Q6",
                "kind": "coverage",
                "string": "stochastic resonance IoT systems spectrum sensing",
                "subtopic": SUBTOPIC_A,
                "source": "arXiv",
                "date": "2025-03-04",
                "route": "direct",
                "stop_reason": "no_yield_limit",
                "screened_hits": 20,
                "observable_unscreened_hits": 3,
                "yield_category": "no_yield",
            },
            {
                "id": "Q7",
                "kind": "coverage",
                "string": "POMDP IoT systems spectrum sensing",
                "subtopic": SUBTOPIC_B,
                "source": "arXiv",
                "date": "2025-03-04",
                "route": "direct",
                "stop_reason": "source_exhausted",
                "screened_hits": 6,
                "observable_unscreened_hits": 0,
                "yield_category": "no_yield",
            },
        ],
        "coverage_cells": [
            {"source": "arXiv", "subtopic": SUBTOPIC_A, "context": None, "status": "met", "query_id": "Q1"},
            {"source": "arXiv", "subtopic": SUBTOPIC_B, "context": None, "status": "met", "query_id": "Q4"},
            {"source": "Semantic Scholar", "subtopic": SUBTOPIC_A, "context": None, "status": "met", "query_id": "Q2"},
            {"source": "Semantic Scholar", "subtopic": SUBTOPIC_B, "context": None, "status": "met", "query_id": "Q5"},
            {"source": "ITU-R and ETSI reports", "subtopic": SUBTOPIC_B, "context": None, "status": "met", "query_id": "Q3"},
            {"source": "arXiv", "subtopic": SUBTOPIC_A, "context": CONTEXT, "status": "met", "query_id": "Q6"},
            {"source": "arXiv", "subtopic": SUBTOPIC_B, "context": CONTEXT, "status": "met", "query_id": "Q7"},
        ],
        "chase": {
            "mode": "off",
            "per_subtopic": [
                {"subtopic": SUBTOPIC_A, "trigger": "not required (off)", "decision": "not_triggered", "seeds": []},
                {"subtopic": SUBTOPIC_B, "trigger": "not required (off)", "decision": "not_triggered", "seeds": []},
            ],
            "rounds": 0,
        },
        "counts": {
            "retrieved_hits": 8,
            "duplicate_hits_merged": 2,
            "unique_studies_identified": 6,
            "unscreened_unique_studies": 0,
            "stage1_screened": 6,
            "stage1_excluded": 2,
            "advanced_to_stage2": 4,
            "pending_stage2_assessment": 0,
            "fulltext_excluded": 1,
            "unresolved": 0,
            "eligible_before_cap": 3,
            "cap_not_selected": 1,
            "included": 2,
            "fulltext_exclusions_by_clause": {"population": 1},
        },
        "studies": [
            {"id": "S1", "disposition": "included", "exclusion_clause": None, "retraction": "clear", "access_status": "FULL_TEXT", "unresolved_impact": None},
            {"id": "S2", "disposition": "included", "exclusion_clause": None, "retraction": "clear", "access_status": "FULL_TEXT", "unresolved_impact": None},
            {"id": "S3", "disposition": "cap_not_selected", "exclusion_clause": None, "retraction": "clear", "access_status": "ABSTRACT_ONLY", "unresolved_impact": None},
            {"id": "S4", "disposition": "fulltext_excluded", "exclusion_clause": "population", "retraction": "clear", "access_status": "FULL_TEXT", "unresolved_impact": None},
            {"id": "S5", "disposition": "stage1_excluded", "exclusion_clause": "publication_type", "retraction": "clear", "access_status": "METADATA_ONLY", "unresolved_impact": None},
            {"id": "S6", "disposition": "stage1_excluded", "exclusion_clause": "language", "retraction": "clear", "access_status": "METADATA_ONLY", "unresolved_impact": None},
        ],
        "obligations": [],
        "gates": {
            "G0": True,
            "G1": True,
            "G2": True,
            "G3": True,
            "G4": True,
            "G5": True,
            "state_valid": True,
        },
        "verification": {
            "structural_verification": "machine",
            "source_claim_check": "not_independently_checked",
            "scientific_interpretation_check": "not_independently_checked",
            "semantic_assessment": "not used",
            "state_medium": "file",
            "scope_line": scope_line(),
        },
        "reconciliation_base": "observed",
        "completion_status": "PROTOCOL_MET",
    }


def zero_counts():
    """Every §7 counter at zero, with an empty exclusion-clause summary."""
    counts = {key: 0 for key in base_state()["counts"]}
    counts["fulltext_exclusions_by_clause"] = {}
    return counts


def run_tool(state, *flags):
    """Write `state` to a fresh temp dir and run the CLI on it."""
    with tempfile.TemporaryDirectory() as directory:
        path = pathlib.Path(directory) / "state.json"
        path.write_text(json.dumps(state), encoding="utf-8")
        return subprocess.run(
            [sys.executable, str(TOOL), str(path), *flags],
            capture_output=True,
            text=True,
        )


def parse_report(proc):
    try:
        return json.loads(proc.stdout)
    except json.JSONDecodeError:
        raise AssertionError(
            "no JSON report from the tool (exit %s): %s"
            % (proc.returncode, proc.stderr.strip()[:300])
        )


def json_report(state):
    proc = run_tool(state, "--json")
    return proc, parse_report(proc)


def by_id(report):
    return {check["id"]: check for check in report["checks"]}


def status(report, check_id):
    return by_id(report)[check_id]["status"]


def detail(report, check_id):
    return by_id(report)[check_id]["detail"]


# --- the whole suite: base state and schema conformance -------------------


def test_base_state_is_valid_and_protocol_met():
    proc, report = json_report(base_state())
    assert proc.returncode == 0, proc.stdout
    assert [check["id"] for check in report["checks"]] == ALL_CHECK_IDS
    assert [check["status"] for check in report["checks"] if check["status"] == "fail"] == []
    assert report["completion_status"]["derived"] == "PROTOCOL_MET"
    assert report["state_valid"] == {"recorded": True, "derived": True}
    assert report["delivery"]["permitted"] is True
    assert report["exit_code"] == 0


def test_schema_conformance_passes_and_rejects_violations():
    proc, report = json_report(base_state())
    assert status(report, "C01") == "pass"
    assert "schema" in detail(report, "C01").lower()

    bad_route = base_state()
    bad_route["queries"][0]["route"] = "api"
    proc = run_tool(bad_route, "--json")
    assert proc.returncode == 2, proc.stdout
    report = parse_report(proc)
    assert status(report, "C01") == "fail"
    assert "route" in detail(report, "C01")
    assert status(report, "C02") == "not_applicable"

    extra_field = base_state()
    extra_field["surprise"] = 1
    proc = run_tool(extra_field)
    assert proc.returncode == 2

    missing_field = base_state()
    del missing_field["counts"]["included"]
    proc = run_tool(missing_field)
    assert proc.returncode == 2


def test_manual_recomputation_log_is_optional_and_structurally_validated():
    """R-3.1-73: the retained log is optional, and validated when present.

    A state written under 2.0.0 carries no log and must stay schema-valid, so
    the field is added without being required; a present log must carry the
    fact each entry rests on, never a bare verdict.
    """
    proc, report = json_report(base_state())
    assert status(report, "C01") == "pass"

    with_log = base_state()
    with_log["verification"]["manual_recomputation_log"] = [
        {
            "target": "G2",
            "fields": ["counts.title_abstract_screened", "studies"],
            "values": {"title_abstract_screened": 6, "excluded": 5},
            "result": "pass",
        }
    ]
    proc, report = json_report(with_log)
    assert status(report, "C01") == "pass", detail(report, "C01")

    bad_result = base_state()
    bad_result["verification"]["manual_recomputation_log"] = [
        {"target": "G2", "fields": ["studies"], "values": {"a": 1}, "result": "checked"}
    ]
    proc = run_tool(bad_result)
    assert proc.returncode == 2, proc.stdout

    bare_verdict = base_state()
    bare_verdict["verification"]["manual_recomputation_log"] = [
        {"target": "G2", "fields": ["studies"], "result": "pass"}
    ]
    proc = run_tool(bare_verdict)
    assert proc.returncode == 2, proc.stdout


def test_citation_chase_query_is_representable():
    """R-4.6-16/R-4.6-23: a chase round is a query record the state must be able to hold.

    The corpus requires the chase seed's identity, route and outcome in the working
    state, and `route: citation_chase` exists for it; `kind` must therefore admit the
    chase record instead of forcing a mislabelled coverage or narrowed query.
    """
    chased = base_state()
    chased["queries"][0] = dict(chased["queries"][0])
    chased["queries"][0]["id"] = "C-SR-001-01"
    chased["queries"][0]["kind"] = "chase"
    chased["queries"][0]["route"] = "citation_chase"
    proc, report = json_report(chased)
    assert status(report, "C01") == "pass", detail(report, "C01")


def test_unloadable_input_exits_2():
    with tempfile.TemporaryDirectory() as directory:
        missing = pathlib.Path(directory) / "nope.json"
        proc = subprocess.run(
            [sys.executable, str(TOOL), str(missing)], capture_output=True, text=True
        )
        assert proc.returncode == 2
        assert "cannot read state file" in proc.stderr

        broken = pathlib.Path(directory) / "state.json"
        broken.write_text("{not json", encoding="utf-8")
        proc = subprocess.run(
            [sys.executable, str(TOOL), str(broken)], capture_output=True, text=True
        )
        assert proc.returncode == 2
        assert "not valid JSON" in proc.stderr


# --- C02..C06: the five reconciliation equations, one failing at a time ----


def test_equation_retrieved_hits_fails():
    state = base_state()
    state["counts"]["retrieved_hits"] = 9
    proc, report = json_report(state)
    assert proc.returncode == 1
    assert status(report, "C02") == "fail"
    assert "retrieved_hits" in detail(report, "C02")
    assert status(report, "C03") == "pass"


def test_equation_unique_split_fails():
    state = base_state()
    # keep R-7-33 satisfied so the failure is attributable to R-7-34 alone
    state["counts"]["retrieved_hits"] = 9
    state["counts"]["unique_studies_identified"] = 7
    proc, report = json_report(state)
    assert proc.returncode == 1
    assert status(report, "C03") == "fail"
    assert "unique_studies_identified" in detail(report, "C03")
    assert status(report, "C02") == "pass"


def test_equation_stage1_split_fails():
    state = base_state()
    state["counts"]["stage1_excluded"] = 3
    proc, report = json_report(state)
    assert proc.returncode == 1
    assert status(report, "C04") == "fail"
    assert "stage1_screened" in detail(report, "C04")
    assert status(report, "C03") == "pass"
    assert status(report, "C05") == "pass"


def test_equation_stage2_split_without_pending():
    proc, report = json_report(base_state())
    assert status(report, "C05") == "pass"
    assert "without pending" in detail(report, "C05")


def test_equation_stage2_split_fails_without_pending():
    state = base_state()
    state["counts"]["advanced_to_stage2"] = 5
    proc, report = json_report(state)
    assert proc.returncode == 1
    assert status(report, "C05") == "fail"
    assert "mismatch" in detail(report, "C05")
    assert status(report, "C02") == "pass"
    assert status(report, "C03") == "pass"


def test_equation_stage2_split_fails_with_pending():
    state = base_state()
    state["counts"]["pending_stage2_assessment"] = 2
    proc, report = json_report(state)
    assert proc.returncode == 1
    assert status(report, "C05") == "fail"
    assert "with pending" in detail(report, "C05")
    assert "mismatch" in detail(report, "C05")


def test_equation_stage2_split_with_pending():
    state = base_state()
    state["counts"].update(
        {
            "retrieved_hits": 10,
            "unique_studies_identified": 8,
            "stage1_screened": 8,
            "advanced_to_stage2": 6,
            "pending_stage2_assessment": 2,
        }
    )
    for study_id in ("S7", "S8"):
        state["studies"].append(
            {
                "id": study_id,
                "disposition": "pending_stage2",
                "exclusion_clause": None,
                "retraction": "clear",
                "access_status": "ABSTRACT_ONLY",
                "unresolved_impact": None,
            }
        )
    state["gates"]["G2"] = False
    state["gates"]["G5"] = False
    state["obligations"] = [
        {
            "id": "O-1",
            "kind": "effort",
            "rule": "R-3.1-27",
            "description": "two advanced records still await stage-2 assessment",
            "within_limit": False,
        }
    ]
    state["completion_status"] = "PROTOCOL_PARTIAL"
    proc, report = json_report(state)
    assert proc.returncode == 0, [c for c in report["checks"] if c["status"] == "fail"]
    assert status(report, "C05") == "pass"
    assert "with pending" in detail(report, "C05")
    assert report["completion_status"]["derived"] == "PROTOCOL_PARTIAL"


def test_equation_eligible_split_fails():
    state = base_state()
    # count one included study more than R-7-37 permits; the other equations hold
    state["counts"]["included"] = 3
    proc, report = json_report(state)
    assert proc.returncode == 1
    assert status(report, "C06") == "fail"
    assert "eligible_before_cap" in detail(report, "C06")
    assert status(report, "C05") == "pass"
    assert status(report, "C04") == "pass"


# --- C07..C09: clause totals, terminal dispositions, bounded ratio ----------


def test_exclusion_clause_sum_fails():
    state = base_state()
    state["counts"]["fulltext_exclusions_by_clause"]["window"] = 1
    proc, report = json_report(state)
    assert proc.returncode == 1
    assert status(report, "C07") == "fail"
    assert "fulltext_exclusions_by_clause" in detail(report, "C07")


def test_study_in_two_terminal_dispositions_fails():
    state = base_state()
    state["studies"].append(
        {
            "id": "S1",
            "disposition": "stage1_excluded",
            "exclusion_clause": "language",
            "retraction": "clear",
            "access_status": "METADATA_ONLY",
            "unresolved_impact": None,
        }
    )
    proc, report = json_report(state)
    assert proc.returncode == 1
    assert status(report, "C08") == "fail"
    assert "two terminal dispositions" in detail(report, "C08")


def test_zero_denominator_reports_undefined():
    state = base_state()
    state["studies"] = []
    state["counts"] = zero_counts()
    proc, report = json_report(state)
    assert proc.returncode == 0, [c for c in report["checks"] if c["status"] == "fail"]
    assert status(report, "C09") == "pass"
    assert "undefined" in detail(report, "C09")


def test_unresolved_with_zero_denominator_is_inconsistent():
    state = base_state()
    state["studies"] = []
    state["counts"] = zero_counts()
    state["counts"]["unresolved"] = 1
    state["gates"]["state_valid"] = False
    proc, report = json_report(state)
    assert proc.returncode == 1
    assert status(report, "C09") == "fail"
    assert "inconsistent" in detail(report, "C09")


def test_undefined_by_environment_is_not_applicable_not_failure():
    state = base_state()
    state["reconciliation_base"] = "undefined_by_environment"
    state["counts"]["retrieved_hits"] = 11  # deliberately not reconcilable
    state["obligations"] = [
        {
            "id": "O-UNDEF",
            "kind": "bounded",
            "rule": "R-3.1-38",
            "description": "retrieved-hit pool undefined_by_environment; no applicable source exposes a countable pool",
            "within_limit": True,
        }
    ]
    state["completion_status"] = "PROTOCOL_MET_BOUNDED"
    proc, report = json_report(state)
    assert proc.returncode == 0, [c for c in report["checks"] if c["status"] == "fail"]
    assert status(report, "C02") == "not_applicable"
    assert status(report, "C09") == "not_applicable"
    assert status(report, "C10") == "pass"
    assert "undefined_by_environment" in detail(report, "C10")
    assert report["completion_status"]["derived"] == "PROTOCOL_MET_BOUNDED"

    proc = run_tool(state)
    assert "NOT_APPLICABLE" in proc.stdout
    assert "PASS  C02" not in proc.stdout


def test_c10_is_not_applicable_for_an_observed_base():
    proc, report = json_report(base_state())
    assert status(report, "C10") == "not_applicable"
    assert "observed" in detail(report, "C10")


# --- C11..C16: the observable phase gates ---------------------------------


def test_missing_coverage_gate_blocks_met_status():
    state = base_state()
    state["coverage_cells"][0]["status"] = "missing"
    state["coverage_cells"][0]["query_id"] = None
    proc, report = json_report(state)
    assert proc.returncode == 1
    assert status(report, "C12") == "fail"
    assert status(report, "C17") == "fail"
    assert "G1" in detail(report, "C17")


def test_honest_partial_state_is_accepted():
    state = base_state()
    state["coverage_cells"][0]["status"] = "missing"
    state["coverage_cells"][0]["query_id"] = None
    state["gates"]["G1"] = False
    state["gates"]["G5"] = False
    state["obligations"] = [
        {
            "id": "O-G1",
            "kind": "effort",
            "rule": "R-3.1-27",
            "description": "coverage cell arXiv / Stochastic Resonance was never queried",
            "within_limit": False,
        }
    ]
    state["completion_status"] = "PROTOCOL_PARTIAL"
    proc, report = json_report(state)
    assert proc.returncode == 0, [c for c in report["checks"] if c["status"] == "fail"]
    assert status(report, "C12") == "pass"
    assert status(report, "C17") == "pass"
    assert report["completion_status"]["derived"] == "PROTOCOL_PARTIAL"


def test_bounded_item_within_limit_yields_met_bounded():
    state = base_state()
    state["obligations"] = [
        {
            "id": "O-B1",
            "kind": "bounded",
            "rule": "R-3.1-29",
            "description": "Stochastic Resonance reached its approved query_budget without saturation",
            "within_limit": True,
        }
    ]
    state["completion_status"] = "PROTOCOL_MET_BOUNDED"
    proc, report = json_report(state)
    assert proc.returncode == 0, [c for c in report["checks"] if c["status"] == "fail"]
    assert report["completion_status"]["derived"] == "PROTOCOL_MET_BOUNDED"
    assert status(report, "C17") == "pass"


def test_bounded_item_beyond_its_limit_requires_partial():
    state = base_state()
    state["obligations"] = [
        {
            "id": "O-B2",
            "kind": "bounded",
            "rule": "R-3.1-32",
            "description": "counter not exposed by the declared level but the limit was exceeded",
            "within_limit": False,
        }
    ]
    state["completion_status"] = "PROTOCOL_MET"
    proc, report = json_report(state)
    assert proc.returncode == 1
    assert status(report, "C17") == "fail"
    assert "PROTOCOL_PARTIAL" in detail(report, "C17")

    state["completion_status"] = "PROTOCOL_PARTIAL"
    proc, report = json_report(state)
    assert proc.returncode == 0, [c for c in report["checks"] if c["status"] == "fail"]
    assert report["completion_status"]["derived"] == "PROTOCOL_PARTIAL"


def test_counter_granularity_fails_g1():
    hidden = base_state()
    hidden["queries"][0]["screened_hits"] = "not observable"  # ordered_counts source
    proc, report = json_report(hidden)
    assert proc.returncode == 1
    assert status(report, "C12") == "fail"
    assert "ordered_counts" in detail(report, "C12")

    fabricated = base_state()
    fabricated["queries"][2]["screened_hits"] = 5  # source declared none
    proc, report = json_report(fabricated)
    assert proc.returncode == 1
    assert status(report, "C12") == "fail"
    assert "none" in detail(report, "C12")


def test_chase_triggered_without_execution_fails_g1():
    state = base_state()
    state["run"]["protocol"]["citation_chasing"] = "conditional"
    state["chase"]["mode"] = "conditional"
    state["chase"]["per_subtopic"][0] = {
        "subtopic": SUBTOPIC_A,
        "trigger": "low yield",
        "decision": "triggered",
        "seeds": ["S1"],
    }
    proc, report = json_report(state)
    assert proc.returncode == 1
    assert status(report, "C12") == "fail"
    assert "chase" in detail(report, "C12").lower()


def test_query_before_g0_date_fails_g0():
    state = base_state()
    state["queries"][0]["date"] = "2025-02-01"
    proc, report = json_report(state)
    assert proc.returncode == 1
    assert status(report, "C11") == "fail"
    assert "before" in detail(report, "C11")


def test_gate_recorded_passed_without_state_support_fails():
    state = base_state()
    state["coverage_cells"][0]["status"] = "missing"
    state["coverage_cells"][0]["query_id"] = None
    state["completion_status"] = "PROTOCOL_PARTIAL"
    state["obligations"] = [
        {
            "id": "O-G1",
            "kind": "effort",
            "rule": "R-3.1-27",
            "description": "missing coverage cell",
            "within_limit": False,
        }
    ]
    proc, report = json_report(state)
    assert proc.returncode == 1
    assert status(report, "C12") == "fail"
    assert status(report, "C17") == "pass"


# --- C17..C18: status derivation, state validity, delivery boundary -------


def test_state_valid_conjunction_and_delivery_block():
    inconsistent = base_state()
    inconsistent["counts"]["retrieved_hits"] = 9
    inconsistent["gates"]["state_valid"] = True
    proc, report = json_report(inconsistent)
    assert proc.returncode == 1
    assert status(report, "C18") == "fail"
    assert report["state_valid"]["derived"] is False

    inconsistent["gates"]["state_valid"] = False
    proc, report = json_report(inconsistent)
    assert status(report, "C18") == "pass"
    assert report["delivery"]["permitted"] is False
    assert "no review content" in report["delivery"]["note"].lower()


def test_machine_scope_line_must_name_reported_checks():
    state = base_state()
    state["verification"]["scope_line"] = (
        "The validator (enforce_state.py, 1.0.0) checked: C01."
    )
    proc, report = json_report(state)
    assert proc.returncode == 1
    assert status(report, "C18") == "fail"
    assert "scope line" in detail(report, "C18")


# --- CLI contract and validator boundary ----------------------------------


def test_list_checks_reports_stable_unique_ids():
    first = subprocess.run(
        [sys.executable, str(TOOL), "--list-checks"], capture_output=True, text=True
    )
    assert first.returncode == 0, first.stderr
    second = subprocess.run(
        [sys.executable, str(TOOL), "--list-checks"], capture_output=True, text=True
    )
    assert second.stdout == first.stdout
    ids = re.findall(r"^(C\d{2})\b", first.stdout, re.MULTILINE)
    assert ids == ALL_CHECK_IDS
    assert len(set(ids)) == len(ids) == 18
    for line in first.stdout.splitlines():
        if re.match(r"^C\d{2}\b", line):
            assert re.search(r"R-\d", line), line


def test_output_states_the_mechanical_boundary():
    proc = run_tool(base_state())
    assert proc.returncode == 0, proc.stderr
    lowered = proc.stdout.lower()
    for phrase in ("no retrieval", "screening judgment", "independent review"):
        assert phrase in lowered, phrase

    proc, report = json_report(base_state())
    boundary = report["boundary"].lower()
    for phrase in ("no retrieval", "screening judgment", "independent review"):
        assert phrase in boundary, phrase


def test_json_report_shapes_are_consistent():
    proc, report = json_report(base_state())
    assert report["tool"]["name"] == "enforce_state.py"
    assert re.match(r"^\d+\.\d+\.\d+$", report["tool"]["version"])
    for check in report["checks"]:
        assert set(check) >= {"id", "rule", "status", "detail"}
        assert check["status"] in {"pass", "fail", "not_applicable"}
        assert "\n" not in check["detail"]
        assert re.search(r"R-\d", check["rule"])
    summary = report["summary"]
    assert summary["pass"] + summary["fail"] + summary["not_applicable"] == len(ALL_CHECK_IDS)
    assert summary["fail"] == 0


def test_delivery_is_blocked_when_g5_has_not_passed():
    """R-3.1-49/R-3.1-50: a deliverable output requires G5, even when the label is partial."""
    state = base_state()
    state["gates"]["G5"] = {"passed": False}
    report = json_report(state)[1]
    assert report["delivery"]["permitted"] is False, report["delivery"]["note"]
    assert "G5" in report["delivery"]["note"]


def test_delivery_is_blocked_when_the_status_label_disagrees():
    """R-3.1-50: the derived status and the recorded label must agree before delivery."""
    state = base_state()
    state["completion_status"] = "PROTOCOL_PARTIAL"
    report = json_report(state)[1]
    assert report["completion_status"]["derived"] == "PROTOCOL_MET"
    assert report["delivery"]["permitted"] is False, report["delivery"]["note"]


def test_protocol_level_class_waiver_satisfies_class_coverage():
    """R-4.1-07: a class waiver lives in the protocol, not in a gate payload."""
    state = base_state()
    state["sources"] = [s for s in state["sources"] if s["class"] != "G"]
    state["coverage_cells"] = [
        c for c in state["coverage_cells"] if c["source"] != "ITU-R and ETSI reports"
    ]
    state["run"]["protocol"]["waived_classes"] = [
        {"class": "G", "reason": "no grey source planned", "approved": True}
    ]
    report = json_report(state)[1]
    assert "source class G has no executed" not in detail(report, "C12"), detail(report, "C12")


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
