#!/usr/bin/env python3
"""Mechanical validator for the LitReviewE v2.0.0 working state.

The contract is ``spec/03.1-execution-assurance.md`` (working state, gates
G0-G5, obligation kinds, statuses, validator boundary), ``spec/02-inputs.md``
(input fields and closed vocabularies) and ``spec/07-output-contract.md``
(§7 accounting schema R-7-29..R-7-32, reconciliation R-7-33..R-7-39). The
validated instance subset is declared in ``state.schema.json``.

Usage::

    python3 tools/enforce_state.py STATE.json [--json]
    python3 tools/enforce_state.py --list-checks

Exit codes: ``0`` the state is valid and every applicable check passed,
``1`` at least one check failed, ``2`` the input could not be loaded or does
not satisfy the schema.

Every check reports its own ID, the rule ID(s) it implements, one of
``pass | fail | not_applicable`` and a one-line detail. ``not_applicable`` is
never reported as ``pass``.

The validator checks mechanical properties only: it performs no retrieval, no
screening judgment, no factual verification and no independent review
(R-3.1-65/66). Checks a rule requires that this state does not carry -- SI-01
hashes, DELTA values, E-T-A rationales, the §5.3 tree and output-level
Markdown/BibTeX integrity -- remain recomputation work for the model
(R-3.1-58, R-3.1-67) and are named as such in the relevant check detail.

Standard library only; no third-party imports.
"""

from __future__ import annotations

import argparse
import datetime
import json
import re
import sys
from pathlib import Path

NAME = "enforce_state.py"
VERSION = "1.0.0"
SCHEMA_PATH = Path(__file__).resolve().parent.parent / "state.schema.json"

BOUNDARY = (
    "Mechanical checks only: this validator checks state structure, reconciliation "
    "arithmetic, accounting identities and recorded gate evidence. It performs no "
    "retrieval, no screening judgment, no factual verification and no independent "
    "review (R-3.1-65/66)."
)

STATUS_RANK = {"PROTOCOL_MET": 0, "PROTOCOL_MET_BOUNDED": 1, "PROTOCOL_PARTIAL": 2}
GATE_IDS = ("G0", "G1", "G2", "G3", "G4", "G5")
DISPOSITIONS = (
    "included",
    "stage1_excluded",
    "fulltext_excluded",
    "unresolved",
    "cap_not_selected",
    "unscreened",
    "pending_stage2",
)
EXCLUDED_DISPOSITIONS = ("stage1_excluded", "fulltext_excluded")
COUNT_FOR_DISPOSITION = {
    "included": "included",
    "stage1_excluded": "stage1_excluded",
    "fulltext_excluded": "fulltext_excluded",
    "unresolved": "unresolved",
    "cap_not_selected": "cap_not_selected",
    "unscreened": "unscreened_unique_studies",
    "pending_stage2": "pending_stage2_assessment",
}
EQUATION_CHECKS = ("C02", "C03", "C04", "C05", "C06", "C07")
CONSISTENCY_CHECK_IDS = (
    "C02",
    "C03",
    "C04",
    "C05",
    "C06",
    "C07",
    "C08",
    "C09",
)


# ---------------------------------------------------------------------------
# JSON Schema validation -- the subset state.schema.json actually emits.
# ---------------------------------------------------------------------------


def load_schema(path=SCHEMA_PATH):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def _resolve_ref(ref, root):
    if not ref.startswith("#/"):
        return None
    node = root
    for part in ref[2:].split("/"):
        part = part.replace("~1", "/").replace("~0", "~")
        if not isinstance(node, dict) or part not in node:
            return None
        node = node[part]
    return node


def _type_ok(value, expected):
    if isinstance(expected, list):
        return any(_type_ok(value, item) for item in expected)
    if expected == "object":
        return isinstance(value, dict)
    if expected == "array":
        return isinstance(value, list)
    if expected == "string":
        return isinstance(value, str)
    if expected == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if expected == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if expected == "boolean":
        return isinstance(value, bool)
    if expected == "null":
        return value is None
    return True


def _kind(value):
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "boolean"
    if isinstance(value, int):
        return "integer"
    if isinstance(value, float):
        return "number"
    if isinstance(value, str):
        return "string"
    if isinstance(value, list):
        return "array"
    if isinstance(value, dict):
        return "object"
    return type(value).__name__


def validate(instance, schema, path="$", root=None):
    """Return a list of human-readable schema errors (empty when valid)."""
    if root is None:
        root = schema
    if not isinstance(schema, dict):
        return []
    if "$ref" in schema:
        target = _resolve_ref(schema["$ref"], root)
        if target is None:
            return ["%s: cannot resolve %s" % (path, schema["$ref"])]
        return validate(instance, target, path, root)
    if "anyOf" in schema:
        branches = [validate(instance, option, path, root) for option in schema["anyOf"]]
        if all(branch for branch in branches):
            return ["%s: value %r matches none of the allowed shapes" % (path, instance)]
        return []
    errors = []
    expected = schema.get("type")
    if expected is not None and not _type_ok(instance, expected):
        return ["%s: expected %s, got %s" % (path, expected, _kind(instance))]
    if "enum" in schema and instance not in schema["enum"]:
        errors.append("%s: %r is not one of %r" % (path, instance, schema["enum"]))
    if isinstance(instance, str):
        if "minLength" in schema and len(instance) < schema["minLength"]:
            errors.append("%s: shorter than minLength %d" % (path, schema["minLength"]))
    if isinstance(instance, (int, float)) and not isinstance(instance, bool):
        if "minimum" in schema and instance < schema["minimum"]:
            errors.append("%s: %r is below minimum %r" % (path, instance, schema["minimum"]))
        if "maximum" in schema and instance > schema["maximum"]:
            errors.append("%s: %r is above maximum %r" % (path, instance, schema["maximum"]))
    if isinstance(instance, list):
        if "minItems" in schema and len(instance) < schema["minItems"]:
            errors.append("%s: fewer than minItems %d" % (path, schema["minItems"]))
        if "maxItems" in schema and len(instance) > schema["maxItems"]:
            errors.append("%s: more than maxItems %d" % (path, schema["maxItems"]))
        items = schema.get("items")
        if isinstance(items, dict):
            for index, item in enumerate(instance):
                errors.extend(validate(item, items, "%s[%d]" % (path, index), root))
    if isinstance(instance, dict):
        properties = schema.get("properties", {})
        for required in schema.get("required", []):
            if required not in instance:
                errors.append("%s: missing required field %r" % (path, required))
        additional = schema.get("additionalProperties", True)
        for key, value in instance.items():
            child = "%s.%s" % (path, key)
            if key in properties:
                errors.extend(validate(value, properties[key], child, root))
            elif additional is False:
                errors.append("%s: unexpected field %r" % (path, key))
            elif isinstance(additional, dict):
                errors.extend(validate(value, additional, child, root))
    return errors


# ---------------------------------------------------------------------------
# Shared evaluation context and small helpers
# ---------------------------------------------------------------------------


class Context:
    def __init__(self, state, schema):
        self.state = state
        self.schema = schema
        self.counts = state["counts"]
        self.queries = state["queries"]
        self.protocol = state["run"]["protocol"]
        self.sources = {source["name"]: source for source in state["sources"]}
        self.base = state["reconciliation_base"]
        self.subtopics = list(self.protocol["scope"]["subtopics"])
        self.max_fraction = float(self.protocol["bounded_limits"]["max_fraction"])
        self.status = {}
        self.gate_recorded = {}
        self.gate_computed = {}
        self.gate_effective = {}
        self.coverage_missing = []
        self.ratio = None
        self.denominator = None
        self.derived_status = None
        self.state_valid_recorded = bool(state["gates"]["state_valid"])
        self.state_valid_derived = None

    def recorded_gate(self, gate_id):
        value = self.state["gates"].get(gate_id)
        if isinstance(value, dict):
            return bool(value.get("passed"))
        return bool(value)

    def waived_classes(self):
        """Classes recorded as waived at protocol level (R-4.1-07), plus per-source substitutes."""
        protocol = self.state["run"]["protocol"]
        waived = {
            entry["class"]
            for entry in (protocol.get("waived_classes") or [])
            if isinstance(entry, dict) and entry.get("approved")
        }
        for source in self.state.get("sources") or []:
            waiver = source.get("waiver")
            if isinstance(waiver, dict) and waiver.get("approved"):
                waived.add(source["class"])
        return waived


def _join(problems):
    return "; ".join(sorted(problems)) if problems else "no problem observed"


def _iso_date(text):
    try:
        return datetime.date.fromisoformat(text)
    except (TypeError, ValueError):
        return None


def _gate_outcome(context, gate_id, problems, note=""):
    """Compare the recorded gate outcome with what the state mechanically supports."""
    recorded = context.recorded_gate(gate_id)
    computed = not problems
    context.gate_computed[gate_id] = computed
    context.gate_effective[gate_id] = recorded and computed
    reasons = _join(problems)
    tail = " (%s)" % note if note else ""
    if recorded and not computed:
        return "fail", "%s recorded as passed but state does not support it: %s%s" % (
            gate_id,
            reasons,
            tail,
        )
    if recorded:
        return "pass", "%s recorded passed and supported by state%s" % (gate_id, tail)
    if computed:
        return "pass", (
            "%s recorded NOT passed although state supports it; effective outcome "
            "not passed%s" % (gate_id, tail)
        )
    return "pass", "%s recorded and computed not passed: %s%s" % (gate_id, reasons, tail)


def _equation(rule, left_name, left_value, parts, branch=""):
    right_value = sum(value for _, value in parts)
    expression = " + ".join("%s=%d" % part for part in parts)
    ok = left_value == right_value
    detail = "%s: %s=%d, expected %s = %d%s" % (
        rule,
        left_name,
        left_value,
        expression,
        right_value,
        "" if ok else " (mismatch)",
    )
    if branch:
        detail = "%s; branch: %s" % (branch, detail)
    return ("pass" if ok else "fail"), detail


def _counter_problems(context, level, field, value, query_id):
    problems = []
    if isinstance(value, int) and not isinstance(value, bool):
        if value < 0:
            problems.append("query %s: %s=%d is negative" % (query_id, field, value))
        elif level == "none":
            problems.append(
                "query %s: %s=%d on a source declared 'none' (R-4.2-07 forbids derived counts)"
                % (query_id, field, value)
            )
        return problems
    if value == "unknown":
        problems.append(
            "query %s: %s='unknown' means the declared level exposes the counter and the "
            "run did not recover it (R-3.1-40, R-7-10)" % (query_id, field)
        )
    elif value == "not observable":
        if level == "ordered_counts":
            problems.append(
                "query %s: %s='not observable' but the source is declared 'ordered_counts' "
                "(R-3.1-40/44)" % (query_id, field)
            )
    elif value == "undefined_by_environment":
        if context.base != "undefined_by_environment":
            problems.append(
                "query %s: %s='undefined_by_environment' without a recorded "
                "undefined_by_environment reconciliation base (R-3.1-38)" % (query_id, field)
            )
    return problems


# ---------------------------------------------------------------------------
# The checks, C01..C18
# ---------------------------------------------------------------------------


def check_c01(context):
    errors = validate(context.state, context.schema)
    if errors:
        return "fail", "R-3.1-02: " + _join(errors)
    return "pass", (
        "state satisfies state.schema.json (validated subset: type, required, enum, "
        "properties, items, additionalProperties, anyOf, minimum/minItems)"
    )


def check_c02(context):
    if context.base == "undefined_by_environment":
        return "not_applicable", (
            "R-7-33 not applicable: reconciliation_base is undefined_by_environment "
            "(R-3.1-38, R-7-39); retrieved_hits=%s is preserved, the missing equality is "
            "the bounded item of rule (d), not a failed equation"
            % context.counts["retrieved_hits"]
        )
    counts = context.counts
    return _equation(
        "R-7-33",
        "retrieved_hits",
        counts["retrieved_hits"],
        (
            ("duplicate_hits_merged", counts["duplicate_hits_merged"]),
            ("unique_studies_identified", counts["unique_studies_identified"]),
        ),
    )


def check_c03(context):
    counts = context.counts
    return _equation(
        "R-7-34",
        "unique_studies_identified",
        counts["unique_studies_identified"],
        (
            ("unscreened_unique_studies", counts["unscreened_unique_studies"]),
            ("stage1_screened", counts["stage1_screened"]),
        ),
    )


def check_c04(context):
    counts = context.counts
    return _equation(
        "R-7-35",
        "stage1_screened",
        counts["stage1_screened"],
        (
            ("stage1_excluded", counts["stage1_excluded"]),
            ("advanced_to_stage2", counts["advanced_to_stage2"]),
        ),
    )


def check_c05(context):
    counts = context.counts
    advanced = counts["advanced_to_stage2"]
    pending = counts["pending_stage2_assessment"]
    base_sum = (
        counts["fulltext_excluded"] + counts["unresolved"] + counts["eligible_before_cap"]
    )
    if pending:
        expected = base_sum + pending
        branch = "R-7-36 with pending_stage2_assessment=%d" % pending
        expression = (
            "fulltext_excluded=%d + unresolved=%d + eligible_before_cap=%d + "
            "pending_stage2_assessment=%d"
            % (
                counts["fulltext_excluded"],
                counts["unresolved"],
                counts["eligible_before_cap"],
                pending,
            )
        )
    else:
        expected = base_sum
        branch = "R-7-36 without pending_stage2_assessment"
        expression = (
            "fulltext_excluded=%d + unresolved=%d + eligible_before_cap=%d"
            % (
                counts["fulltext_excluded"],
                counts["unresolved"],
                counts["eligible_before_cap"],
            )
        )
    ok = advanced == expected
    return ("pass" if ok else "fail"), "%s: advanced_to_stage2=%d, expected %s = %d%s" % (
        branch,
        advanced,
        expression,
        expected,
        "" if ok else " (mismatch)",
    )


def check_c06(context):
    counts = context.counts
    return _equation(
        "R-7-37",
        "eligible_before_cap",
        counts["eligible_before_cap"],
        (
            ("included", counts["included"]),
            ("cap_not_selected", counts["cap_not_selected"]),
        ),
    )


def check_c07(context):
    clauses = context.counts["fulltext_exclusions_by_clause"]
    total = sum(clauses.values())
    expected = context.counts["fulltext_excluded"]
    if total != expected:
        return "fail", (
            "R-7-30: fulltext_exclusions_by_clause totals %d (%s) but fulltext_excluded=%d"
            % (total, ", ".join("%s=%d" % item for item in sorted(clauses.items())) or "none", expected)
        )
    return "pass", "R-7-30: fulltext_exclusions_by_clause totals %d = fulltext_excluded" % total


def check_c08(context):
    counts = context.counts
    derived = {name: 0 for name in DISPOSITIONS}
    seen = {}
    problems = set()
    for study in context.state["studies"]:
        disposition = study["disposition"]
        derived[disposition] += 1
        study_id = study["id"]
        if study_id in seen:
            if seen[study_id] != disposition:
                problems.add(
                    "%s carries two terminal dispositions (%s and %s)"
                    % (study_id, seen[study_id], disposition)
                )
            else:
                problems.add("duplicate study ID %s" % study_id)
        seen[study_id] = disposition
        clause = study["exclusion_clause"]
        if disposition in EXCLUDED_DISPOSITIONS and not clause:
            problems.add("%s is %s without an exclusion clause" % (study_id, disposition))
        if disposition not in EXCLUDED_DISPOSITIONS and clause:
            problems.add(
                "%s carries exclusion clause %r on a %s study (a second terminal disposition)"
                % (study_id, clause, disposition)
            )
    for disposition, field in COUNT_FOR_DISPOSITION.items():
        if derived[disposition] != counts[field]:
            problems.add(
                "%s=%d in counts but %d %s study record(s)"
                % (field, counts[field], derived[disposition], disposition)
            )
    if problems:
        return "fail", "R-7-38: " + _join(problems)
    summary = ", ".join("%s=%d" % (name, derived[name]) for name in DISPOSITIONS)
    return "pass", (
        "R-7-38: no study ID carries two terminal dispositions and records agree with "
        "counts (%s)" % summary
    )


def check_c09(context):
    counts = context.counts
    numerator = counts["unresolved"]
    denominator = counts["stage1_screened"]
    context.denominator = denominator
    if context.base == "undefined_by_environment":
        return "not_applicable", (
            "R-3.1-41/46: bounded_limits ratio assessed not applicable with disclosure; "
            "unresolved=%d, screened denominator=%d; neither compliance nor exclusion"
            % (numerator, denominator)
        )
    if denominator == 0:
        if numerator:
            return "fail", (
                "R-3.1-14: state is inconsistent -- unresolved=%d with a zero screened "
                "denominator" % numerator
            )
        context.ratio = None
        return "pass", (
            "R-3.1-14: ratio undefined -- denominator (unique studies screened at "
            "title/abstract) is zero"
        )
    ratio = numerator / denominator
    context.ratio = ratio
    within = ratio <= context.max_fraction
    return "pass", (
        "R-3.1-13/14: ratio %d/%d = %.4f %s max_fraction %s (operational ceiling only, "
        "no rounding before comparison)"
        % (
            numerator,
            denominator,
            ratio,
            "within" if within else "exceeds",
            context.max_fraction,
        )
    )


def check_c10(context):
    if context.base != "undefined_by_environment":
        return "not_applicable", (
            "R-3.1-38/46: reconciliation_base is observed, so no unobservable-pool "
            "carve-out applies"
        )
    missing = [
        check_id
        for check_id in ("C02", "C09")
        if context.status.get(check_id) != "not_applicable"
    ]
    if missing:
        return "fail", (
            "R-3.1-38/46: undefined_by_environment requires C02 and C09 as "
            "not_applicable; got %s"
            % ", ".join("%s=%s" % (check_id, context.status.get(check_id)) for check_id in missing)
        )
    return "pass", (
        "R-3.1-38/46 disclosure: retrieved-hit pool undefined_by_environment; C02 (R-7-33) "
        "and C09 (bounded ratio) reported not_applicable; every observed count preserved; "
        "recorded as the bounded item of rule (d), neither compliance nor exclusion"
    )


def check_c11(context):
    problems = set()
    protocol = context.protocol
    if not protocol["review_question"].strip():
        problems.add("review_question is empty (R-3-02)")
    if not context.subtopics:
        problems.add("scope lists no subtopics (R-3-02)")
    budget = protocol["query_budget"]
    for subtopic in context.subtopics:
        if subtopic not in budget:
            problems.add(
                "query_budget has no entry for subtopic %r (R-3-14, R-4.2-14)" % subtopic
            )
    if not (0 < context.max_fraction <= 1):
        problems.add(
            "bounded_limits.max_fraction must be in (0, 1] (R-3.1-13)"
        )
    run_date = _iso_date(context.state["run"]["date"])
    if run_date is not None:
        for query in context.queries:
            query_date = _iso_date(query["date"])
            if query_date is not None and query_date < run_date:
                problems.add(
                    "query %s dated %s precedes the run/protocol date %s; no search before "
                    "G0 (R-3.1-42)"
                    % (query["id"], query["date"], context.state["run"]["date"])
                )
    return _gate_outcome(context, "G0", problems)


def check_c12(context):
    problems = set()
    coverage_missing = []
    subtopics = context.subtopics
    queries = context.queries
    queries_by_id = {}
    for query in queries:
        if query["id"] in queries_by_id:
            problems.add("duplicate query ID %s (R-3.1-69)" % query["id"])
        queries_by_id[query["id"]] = query
        if query["source"] not in context.sources:
            problems.add(
                "query %s references unknown source %r" % (query["id"], query["source"])
            )
        if query["subtopic"] not in subtopics:
            problems.add(
                "query %s uses subtopic %r outside the approved scope"
                % (query["id"], query["subtopic"])
            )
    cells = context.state["coverage_cells"]
    for cell in cells:
        label = "/".join([cell["source"], cell["subtopic"], cell["context"] or "no context"])
        if cell["status"] != "met":
            coverage_missing.append("coverage cell recorded missing: " + label)
            continue
        query = queries_by_id.get(cell["query_id"]) if cell["query_id"] else None
        if query is None:
            problems.add(
                "coverage cell %s is met but query_id %r does not resolve"
                % (label, cell["query_id"])
            )
        elif query["source"] != cell["source"] or query["subtopic"] != cell["subtopic"]:
            problems.add(
                "coverage cell %s is met by query %s, which ran on %s for %s"
                % (label, query["id"], query["source"], query["subtopic"])
            )
    for source in context.state["sources"]:
        applicable = source["subtopics"] or subtopics
        for subtopic in applicable:
            if subtopic not in subtopics:
                continue
            if not any(
                cell["source"] == source["name"]
                and cell["subtopic"] == subtopic
                and cell["context"] is None
                and cell["status"] == "met"
                for cell in cells
            ):
                coverage_missing.append(
                    "required coverage cell not met: %s / %s (R-4.2-09)"
                    % (source["name"], subtopic)
                )
    for subtopic in subtopics:
        for name in context.protocol["scope"]["contexts"]:
            if not any(
                cell["subtopic"] == subtopic
                and cell["context"] == name
                and cell["status"] == "met"
                for cell in cells
            ):
                coverage_missing.append(
                    "required subtopic x context coverage not met: %s / %s (R-4.2-10)"
                    % (subtopic, name)
                )
    problems |= set(coverage_missing)
    context.coverage_missing = sorted(set(coverage_missing))

    executed = {query["source"] for query in queries}
    waived = set(context.waived_classes())
    for source in context.state["sources"]:
        waiver = source["waiver"]
        if isinstance(waiver, dict) and waiver.get("approved"):
            waived.add(source["class"])
    by_class = {"P": 0, "I": 0, "G": 0}
    for source in context.state["sources"]:
        by_class[source["class"]] += 1
    for klass in ("P", "I", "G"):
        executed_klass = any(
            source["class"] == klass and source["name"] in executed
            for source in context.state["sources"]
        )
        if not executed_klass and klass not in waived:
            problems.add(
                "source class %s has no executed source and no approved waiver "
                "(R-4.1-03..08, R-3.1-43)" % klass
            )
    if by_class["I"] < 1:
        problems.add("at least one class-I scholarly index is required (R-4.1-05, R-3.2-01)")
    profile = context.protocol["execution_profile"]
    if profile == "extended":
        if by_class["P"] < 3:
            problems.add(
                "extended profile requires at least three class-P sources (R-3.2-05)"
            )
        if by_class["G"] < 1 and "G" not in waived:
            problems.add(
                "extended profile requires a relevant class-G source or an explicit waiver "
                "(R-3.2-05)"
            )
    else:
        if by_class["P"] < 1:
            problems.add("standard profile requires at least one class-P source (R-3.2-04)")

    chase = context.state["chase"]
    mode = context.protocol["citation_chasing"]
    if chase["mode"] != mode:
        problems.add(
            "chase.mode %r disagrees with the approved citation_chasing %r"
            % (chase["mode"], mode)
        )
    if chase["rounds"] > 1:
        problems.add(
            "chase rounds=%d exceeds the one-round limit (R-4.6-15)" % chase["rounds"]
        )
    decisions = {entry["subtopic"]: entry for entry in chase["per_subtopic"]}
    for subtopic in subtopics:
        if subtopic not in decisions:
            problems.add(
                "no citation-chasing trigger decision recorded for subtopic %r "
                "(R-4.6-04, R-3.1-43)" % subtopic
            )
    for subtopic, entry in decisions.items():
        if entry["decision"] == "triggered":
            if mode == "off":
                problems.add(
                    "subtopic %r records triggered chasing under mode 'off' (R-4.6-02)"
                    % subtopic
                )
            if entry["seeds"] and chase["rounds"] < 1:
                problems.add(
                    "subtopic %r has a required chase with seeds %s but no round was "
                    "executed (R-4.6-21, R-3.1-43)" % (subtopic, entry["seeds"])
                )
        elif mode == "on" and entry["seeds"]:
            problems.add(
                "mode 'on' identifies seeds %s for %r but records decision %r (R-4.6-03)"
                % (entry["seeds"], subtopic, entry["decision"])
            )

    for query in queries:
        source = context.sources.get(query["source"])
        if source is None:
            continue
        level = source["retrieval_observability"]
        for field in ("screened_hits", "observable_unscreened_hits"):
            problems |= set(
                _counter_problems(context, level, field, query[field], query["id"])
            )
        if level == "none":
            if query["yield_category"] != "not observable":
                problems.add(
                    "query %s: a source declared 'none' cannot establish yield_category %r "
                    "(R-4.2-05/07)" % (query["id"], query["yield_category"])
                )
            stop = query["stop_reason"]
            if stop != "not observable" and not stop.startswith("stop_not_certifiable"):
                problems.add(
                    "query %s: stop_reason %r for a 'none' source must be 'not observable' "
                    "or 'stop_not_certifiable (unobservable)' (R-7-10)" % (query["id"], stop)
                )
    note = ""
    if context.base == "undefined_by_environment":
        note = (
            "unobservable retrieved pool disclosed as the bounded item of rule (d) "
            "(R-3.1-46)"
        )
    return _gate_outcome(context, "G1", problems, note)


def check_c13(context):
    problems = set()
    for check_id in EQUATION_CHECKS:
        if context.status.get(check_id) == "fail":
            problems.add("%s reconciliation equation fails" % check_id)
    for check_id in ("C08", "C09"):
        if context.status.get(check_id) == "fail":
            problems.add("%s consistency check fails" % check_id)
    pending = context.counts["pending_stage2_assessment"]
    if pending:
        problems.add(
            "pending stage-2 assessments=%d: advanced records have no final disposition "
            "(R-7-36)" % pending
        )
    for study in context.state["studies"]:
        disposition = study["disposition"]
        study_id = study["id"]
        clause = study["exclusion_clause"]
        if disposition in EXCLUDED_DISPOSITIONS and not clause:
            problems.add(
                "%s is %s without an applicable exclusion clause (R-3.1-45)"
                % (study_id, disposition)
            )
        if disposition not in EXCLUDED_DISPOSITIONS and clause:
            problems.add(
                "%s carries clause %r but disposition %s (R-3.1-45)"
                % (study_id, clause, disposition)
            )
        if disposition == "unresolved" and study["unresolved_impact"] is None:
            problems.add(
                "unresolved study %s has no potential-impact tag (R-3.1-17, R-3.1-45)"
                % study_id
            )
        if (
            disposition in ("included", "cap_not_selected", "pending_stage2")
            and study["retraction"] == "retracted"
        ):
            problems.add(
                "study %s is retracted yet carries disposition %s (R-4.3-09)"
                % (study_id, disposition)
            )
    note = ""
    if context.base == "undefined_by_environment":
        note = (
            "the disclosure satisfies the unobservable part of G2 (R-3.1-46)"
        )
    return _gate_outcome(context, "G2", problems, note)


def check_c14(context):
    problems = set()
    for study in context.state["studies"]:
        if study["disposition"] != "included":
            continue
        if not study["id"].strip():
            problems.add("included study without a stable ID")
        if study["retraction"] == "retracted":
            problems.add("included study %s is retracted (R-7-63)" % study["id"])
    note = (
        "SI-01 hashes, DELTA values and E-T-A rationales are not carried by "
        "state.schema.json; the recorded gate outcome is accepted and R-3.1-67 leaves "
        "that recomputation to the model"
    )
    return _gate_outcome(context, "G3", problems, note)


def check_c15(context):
    note = (
        "the section 5.3 tree, [E]/[X] placements and claim assessments are not carried "
        "by state.schema.json; mechanical scope is the recorded gate outcome (R-3.1-67)"
    )
    return _gate_outcome(context, "G4", set(), note)


def check_c16(context):
    problems = set()
    for gate_id in ("G0", "G1", "G2", "G3", "G4"):
        if not context.gate_effective.get(gate_id, False):
            problems.add("%s has not passed" % gate_id)
    for check_id in CONSISTENCY_CHECK_IDS:
        if context.status.get(check_id) == "fail":
            problems.add("%s fails on the working state (R-3.1-49)" % check_id)
    note = (
        "output-level items (required sections, citations, bibliography, publisher-family "
        "distribution) are not carried by state.schema.json"
    )
    return _gate_outcome(context, "G5", problems, note)


def check_c17(context):
    obligations = context.state["obligations"]
    effort = [item for item in obligations if item["kind"] == "effort"]
    bounded = [item for item in obligations if item["kind"] == "bounded"]
    exceeded = [item for item in bounded if not item["within_limit"]]
    if effort or exceeded:
        status_from_obligations = "PROTOCOL_PARTIAL"
    elif bounded:
        status_from_obligations = "PROTOCOL_MET_BOUNDED"
    else:
        status_from_obligations = "PROTOCOL_MET"

    facts = []
    for gate_id in GATE_IDS:
        if not context.gate_effective.get(gate_id, False):
            facts.append("%s not passed" % gate_id)
    if context.coverage_missing:
        facts.append("%d coverage cell(s) incomplete" % len(context.coverage_missing))
    if context.counts["pending_stage2_assessment"]:
        facts.append(
            "%d advanced record(s) pending stage-2 assessment"
            % context.counts["pending_stage2_assessment"]
        )
    if context.counts["unscreened_unique_studies"]:
        facts.append(
            "%d unique study/studies left unscreened"
            % context.counts["unscreened_unique_studies"]
        )
    if context.ratio is not None and context.ratio > context.max_fraction:
        facts.append(
            "bounded_limits ratio %.4f exceeds max_fraction %s"
            % (context.ratio, context.max_fraction)
        )
    bounded_facts = []
    if context.base == "undefined_by_environment":
        bounded_facts.append("retrieved-hit pool undefined_by_environment (rule d)")
    if context.counts["unresolved"]:
        bounded_facts.append(
            "%d unresolved study/studies within the operational limit"
            % context.counts["unresolved"]
        )
    if facts:
        status_from_state = "PROTOCOL_PARTIAL"
    elif bounded_facts:
        status_from_state = "PROTOCOL_MET_BOUNDED"
    else:
        status_from_state = "PROTOCOL_MET"
    derived = max(
        (status_from_obligations, status_from_state), key=lambda value: STATUS_RANK[value]
    )
    context.derived_status = derived

    problems = set()
    recorded = context.state.get("completion_status")
    if recorded is not None and recorded != derived:
        problems.add(
            "derived %s disagrees with the recorded completion_status %s (R-7-28)"
            % (derived, recorded)
        )
    scope_tokens = set(
        re.findall(
            r"\bPROTOCOL_(?:MET_BOUNDED|MET|PARTIAL)\b",
            context.state["verification"]["scope_line"],
        )
    )
    if scope_tokens and scope_tokens != {derived}:
        problems.add(
            "the scope line states %s but the state derives %s (R-7-25, R-7-28)"
            % (", ".join(sorted(scope_tokens)), derived)
        )
    detail = (
        "R-3.1-27..35: derived %s (effort obligations=%d, open bounded items=%d, "
        "exceeded=%d; recorded=%s)"
        % (derived, len(effort), len(bounded), len(exceeded), recorded or "none")
    )
    if facts:
        detail += "; state-derived effort facts: " + ", ".join(facts)
    if bounded_facts:
        detail += "; bounded facts: " + ", ".join(bounded_facts)
    if problems:
        return "fail", detail + "; " + _join(problems)
    return "pass", detail


def check_c18(context):
    derived = all(
        context.status.get(check_id) != "fail" for check_id in CONSISTENCY_CHECK_IDS
    )
    context.state_valid_derived = derived
    recorded = bool(context.state["gates"]["state_valid"])
    context.state_valid_recorded = recorded
    problems = set()
    if derived != recorded:
        problems.add(
            "gates.state_valid is %s but the consistency checks imply %s (R-3.1-22)"
            % (recorded, derived)
        )
    verification = context.state["verification"]
    if verification["structural_verification"] == "machine":
        named = set(re.findall(r"\bC\d{2}\b", verification["scope_line"]))
        if named != set(CHECK_IDS):
            problems.add(
                "the machine scope line names %d check ID(s) but the validator reported "
                "%d (%s..%s) (R-3.1-58, R-7-42)"
                % (len(named), len(CHECK_IDS), CHECK_IDS[0], CHECK_IDS[-1])
            )
    detail = "R-3.1-22/26: state_valid recorded=%s derived=%s from %s" % (
        recorded,
        derived,
        ",".join(CONSISTENCY_CHECK_IDS),
    )
    if not derived:
        detail += "; state invalid: no review content may be delivered (R-3.1-26)"
    if problems:
        return "fail", detail + "; " + _join(problems)
    return "pass", detail


CHECK_TABLE = [
    ("C01", "R-3.1-02, R-3.1-65", "schema conformance of the working state", check_c01),
    ("C02", "R-7-33", "retrieved hits = duplicate hits merged + unique studies identified", check_c02),
    ("C03", "R-7-34", "unique studies = unscreened + title/abstract screened", check_c03),
    ("C04", "R-7-35", "title/abstract screened = stage-1 excluded + advanced to stage 2", check_c04),
    ("C05", "R-7-36", "advanced to stage 2 = full-text excluded + unresolved + eligible before cap (+ pending)", check_c05),
    ("C06", "R-7-37", "eligible before cap = included + cap not selected", check_c06),
    ("C07", "R-7-30", "full-text exclusion clauses total the full-text exclusion count", check_c07),
    ("C08", "R-7-38, R-4.4-14", "each study has one terminal disposition and records agree with counts", check_c08),
    ("C09", "R-3.1-13, R-3.1-14", "bounded_limits ratio from state-derived numerator and denominator", check_c09),
    ("C10", "R-3.1-38, R-3.1-41, R-7-39", "undefined_by_environment equations reported not applicable with disclosure", check_c10),
    ("C11", "R-3.1-42", "G0 protocol approved and its required scope, sources and eligibility fixed", check_c11),
    ("C12", "R-3.1-43, R-3.1-44", "G1 retrieval coverage, source classes, chasing, counter granularity", check_c12),
    ("C13", "R-3.1-45, R-3.1-46", "G2 screening dispositions, counters and unresolved verification", check_c13),
    ("C14", "R-3.1-47", "G3 extraction evidence on included studies", check_c14),
    ("C15", "R-3.1-48", "G4 synthesis placements and tier restrictions", check_c15),
    ("C16", "R-3.1-49, R-3.1-50", "G5 delivery: gates, equations and the status label", check_c16),
    ("C17", "R-3.1-27..R-3.1-35", "completion status derived from obligation kinds and limits", check_c17),
    ("C18", "R-3.1-22, R-3.1-26, R-7-42", "state_valid as the conjunction of the consistency checks", check_c18),
]

CHECK_IDS = [row[0] for row in CHECK_TABLE]


# ---------------------------------------------------------------------------
# Report assembly and CLI
# ---------------------------------------------------------------------------


def _row(check_id, status, detail):
    rule, title = next(
        (row[1], row[2]) for row in CHECK_TABLE if row[0] == check_id
    )
    return {"id": check_id, "rule": rule, "title": title, "status": status, "detail": detail}


def _summary(rows):
    return {
        name: sum(1 for row in rows if row["status"] == name)
        for name in ("pass", "fail", "not_applicable")
    }


def _schema_failure_report(state, errors):
    detail = "R-3.1-02: " + "; ".join(errors[:5])
    if len(errors) > 5:
        detail += " (+%d more violation(s))" % (len(errors) - 5)
    rows = [_row("C01", "fail", detail)]
    for check_id, _, _, _ in CHECK_TABLE[1:]:
        rows.append(
            _row(
                check_id,
                "not_applicable",
                "not evaluated: the input does not satisfy the state schema (C01)",
            )
        )
    return {
        "tool": {"name": NAME, "version": VERSION},
        "boundary": BOUNDARY,
        "checks": rows,
        "summary": _summary(rows),
        "state_valid": {"recorded": None, "derived": None},
        "completion_status": {
            "recorded": state.get("completion_status"),
            "derived": None,
        },
        "delivery": {
            "permitted": False,
            "note": (
                "input rejected: it does not satisfy state.schema.json, so no review "
                "content may be delivered (R-3.1-26)"
            ),
        },
        "exit_code": 2,
        "scope_line_checks": ", ".join(CHECK_IDS),
    }


def evaluate(state, schema):
    errors = validate(state, schema)
    if errors:
        return _schema_failure_report(state, errors)
    context = Context(state, schema)
    rows = []
    for check_id, rule, title, function in CHECK_TABLE:
        status, detail = function(context)
        context.status[check_id] = status
        rows.append(
            {
                "id": check_id,
                "rule": rule,
                "title": title,
                "status": status,
                "detail": detail,
            }
        )
    exit_code = 1 if any(row["status"] == "fail" for row in rows) else 0
    derived_valid = context.state_valid_derived
    if derived_valid is None:
        derived_valid = True
    if derived_valid:
        g5_effective = context.gate_effective.get("G5", False)
        status_agrees = (
            context.derived_status is None
            or state.get("completion_status") is None
            or context.derived_status == state.get("completion_status")
        )
        if not g5_effective:
            delivery = {
                "permitted": False,
                "note": (
                    "G5 delivery has not passed on the recorded state: the gates do not "
                    "support delivering an output document (R-3.1-49, R-3.1-50)"
                ),
            }
        elif not status_agrees:
            delivery = {
                "permitted": False,
                "note": (
                    "the derived completion status disagrees with the recorded label: "
                    "the output cannot be delivered under an unsupported status "
                    "(R-3.1-50)"
                ),
            }
        else:
            delivery = {
                "permitted": True,
                "note": (
                    "state valid, G5 passed and the completion status agrees: review "
                    "content may be delivered, subject to that status (R-3.1-50)"
                ),
            }
    else:
        delivery = {
            "permitted": False,
            "note": (
                "state invalid: no review content may be delivered; the violated "
                "invariants must be reported (R-3.1-26)"
            ),
        }
    return {
        "tool": {"name": NAME, "version": VERSION},
        "boundary": BOUNDARY,
        "checks": rows,
        "summary": _summary(rows),
        "state_valid": {
            "recorded": context.state_valid_recorded,
            "derived": derived_valid,
        },
        "completion_status": {
            "recorded": state.get("completion_status"),
            "derived": context.derived_status,
        },
        "delivery": delivery,
        "exit_code": exit_code,
        "scope_line_checks": ", ".join(CHECK_IDS),
    }


def render(report):
    lines = [
        "%s %s" % (NAME, VERSION),
        "boundary: " + report["boundary"],
        "",
    ]
    for row in report["checks"]:
        lines.append(
            "%s  %-24s %-15s %s"
            % (row["id"], row["rule"], row["status"].upper(), row["detail"])
        )
    summary = report["summary"]
    lines.extend(
        [
            "",
            "summary: %d pass, %d fail, %d not_applicable"
            % (summary["pass"], summary["fail"], summary["not_applicable"]),
            "state_valid: recorded=%s derived=%s"
            % (
                report["state_valid"]["recorded"],
                report["state_valid"]["derived"],
            ),
            "completion_status: derived=%s recorded=%s"
            % (
                report["completion_status"]["derived"],
                report["completion_status"]["recorded"] or "none",
            ),
            "delivery: %s -- %s"
            % (
                "permitted" if report["delivery"]["permitted"] else "blocked",
                report["delivery"]["note"],
            ),
            "exit: %d" % report["exit_code"],
        ]
    )
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description=(
            "Mechanical validator for the LitReviewE v2 working state: schema "
            "conformance, the section 7 accounting equations, the G0-G5 gates and "
            "the completion status. It performs no retrieval, screening judgment or "
            "independent review (R-3.1-65/66)."
        )
    )
    parser.add_argument("state", nargs="?", help="path to the working-state JSON file")
    parser.add_argument(
        "--json", action="store_true", help="emit the machine-readable report"
    )
    parser.add_argument(
        "--list-checks",
        action="store_true",
        help="print every check ID with its governing rule and exit 0",
    )
    args = parser.parse_args(argv)

    if args.list_checks:
        for check_id, rule, title, _ in CHECK_TABLE:
            print("%s\t%s\t%s" % (check_id, rule, title))
        return 0

    if not args.state:
        parser.error("a state file is required unless --list-checks is used")

    path = Path(args.state)
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as error:
        print("error: cannot read state file: %s" % error, file=sys.stderr)
        return 2
    try:
        state = json.loads(text)
    except json.JSONDecodeError as error:
        print("error: state file is not valid JSON: %s" % error, file=sys.stderr)
        return 2
    if not isinstance(state, dict):
        print("error: state file must contain a JSON object", file=sys.stderr)
        return 2
    try:
        schema = load_schema()
    except (OSError, json.JSONDecodeError) as error:
        print("error: cannot load state.schema.json: %s" % error, file=sys.stderr)
        return 2

    report = evaluate(state, schema)
    if args.json:
        sys.stdout.write(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
    else:
        print(render(report))
    return report["exit_code"]


if __name__ == "__main__":
    sys.exit(main())
