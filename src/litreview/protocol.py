"""Protocol defaults and the initial working state.

Every default here is transcribe from ``spec/02-inputs.md`` (the ``Default`` column) and from the enumerations in
``state.schema.json``. Nothing in this module invents a value: where the specification says "none" or "required", the
field is left empty and the caller has to supply it, or :func:`build_initial_state` refuses to run.

The state produced by :func:`build_initial_state` is deliberately *empty and honest*: no gate passed, no counter above
zero, no study recorded, no completion status. It satisfies ``state.schema.json`` (check C01) so that the run starts
inside the contract it will be judged by, and it fails every other check for the only reason that is true at that
moment — nothing has been searched yet.
"""

from __future__ import annotations

import hashlib
from typing import Any

# spec/02-inputs.md, "Default" column.
DEFAULT_PUBLICATION_WINDOW = [2022, 2026]
DEFAULT_PUBLICATION_TYPES = [
    "journal article",
    "conference paper",
    "preprint",
    "survey/review",
    "technical report",
]
DEFAULT_LANGUAGE = "English"
DEFAULT_TAXONOMY_MODE = "landscape"
DEFAULT_ANCHORS_PER_LEAF = 2
DEFAULT_CONTEXT_PER_BRANCH = 3
DEFAULT_PER_QUERY_STOP = 20
DEFAULT_CITATION_CHASING = "conditional"
DEFAULT_MAX_FRACTION = 0.10
# Declaring "none" fabricates nothing and authorizes no absence-of-evidence claim
# (spec/02-inputs.md), which is exactly the honest value before a connectivity probe.
DEFAULT_RETRIEVAL_OBSERVABILITY = "none"

DEFAULT_SOURCE_DIVERSITY = {
    "min_publisher_families": 3,
    "max_family_share": 0.6,
    "binding": True,
}
EXECUTION_PROFILES = ("standard", "extended")

# spec/04.2: the ceiling is mandatory coverage + 2 narrowed + 2 contingency.
NARROWED_QUERIES = 2
CONTINGENCY_QUERIES = 2

EMPTY_COUNTS = {
    "retrieved_hits": 0,
    "duplicate_hits_merged": 0,
    "unique_studies_identified": 0,
    "unscreened_unique_studies": 0,
    "stage1_screened": 0,
    "stage1_excluded": 0,
    "advanced_to_stage2": 0,
    "pending_stage2_assessment": 0,
    "fulltext_excluded": 0,
    "unresolved": 0,
    "eligible_before_cap": 0,
    "cap_not_selected": 0,
    "included": 0,
    "fulltext_exclusions_by_clause": {},
}

GATES = ("G0", "G1", "G2", "G3", "G4", "G5")


def _clean(values: list[str]) -> list[str]:
    return [value.strip() for value in values if value and value.strip()]


def query_budget(subtopics: list[str], contexts: list[str]) -> dict[str, int]:
    """Per-subtopic ceiling from the spec/04.2 formula, with no sources known yet.

    Mandatory coverage is one query per subtopic x context cell (at least one), plus
    the fixed narrowed and contingency margins.
    """
    cells = max(1, len(contexts))
    return {topic: cells + NARROWED_QUERIES + CONTINGENCY_QUERIES for topic in subtopics}


def scope_line(state: dict[str, Any]) -> str:
    protocol = state["run"]["protocol"]
    subtopics = len(protocol["scope"]["subtopics"])
    contexts = len(protocol["scope"]["contexts"])
    return (
        "Bounded systematic search with mapping synthesis: %d subtopic(s) x %d context(s); "
        "no search executed yet; protocol draft dated %s"
        % (subtopics, contexts, state["run"]["date"])
    )


def build_initial_state(
    *,
    run_id: str,
    question: str,
    subtopics: list[str],
    contexts: list[str],
    method_families: list[str],
    profile: str,
    date: str,
    skill_version: str,
    sources: list[dict[str, Any]],
    publication_window: list[int] | None = None,
    language: str = DEFAULT_LANGUAGE,
) -> dict[str, Any]:
    """Build the schema-valid state of a run that has approved nothing and searched nothing.

    ``sources`` is required and must not be empty: the working state declares at least one
    source (``state.schema.json``), and the specification forbids resting a coverage claim on
    a source that was never named. Each source is recorded with
    ``retrieval_observability: none`` until its connectivity probe replaces it, because
    declaring ``none`` is the only level that asserts nothing.
    """
    cleaned_subtopics = _clean(subtopics)
    cleaned_contexts = _clean(contexts)
    protocol = {
        "review_question": question.strip(),
        "scope": {
            "subtopics": cleaned_subtopics,
            "contexts": cleaned_contexts,
            "method_families": _clean(method_families),
        },
        "exclusions": [],
        "publication_window": list(publication_window or DEFAULT_PUBLICATION_WINDOW),
        "execution_profile": profile,
        "citation_chasing": DEFAULT_CITATION_CHASING,
        "taxonomy_mode": DEFAULT_TAXONOMY_MODE,
        "bounded_limits": {"max_fraction": DEFAULT_MAX_FRACTION},
        "per_query_stop": DEFAULT_PER_QUERY_STOP,
        "query_budget": query_budget(cleaned_subtopics, cleaned_contexts),
        "max_papers": None,
        "publication_types": list(DEFAULT_PUBLICATION_TYPES),
        "language": language,
        "anchors_per_leaf": DEFAULT_ANCHORS_PER_LEAF,
        "context_per_branch": DEFAULT_CONTEXT_PER_BRANCH,
        "section_char_cap": None,
        "source_diversity": dict(DEFAULT_SOURCE_DIVERSITY),
        "waived_classes": [],
        "reuse_list": [],
        "citation_data_source": None,
    }
    state: dict[str, Any] = {
        "run": {
            "run_id": run_id,
            "date": date,
            "skill_version": skill_version,
            "protocol": protocol,
        },
        "sources": [
            {
                "name": source["name"],
                "class": source["class"],
                "route": source["route"],
                "retrieval_observability": source.get(
                    "retrieval_observability", DEFAULT_RETRIEVAL_OBSERVABILITY
                ),
                "waiver": source.get("waiver"),
                "subtopics": cleaned_subtopics,
            }
            for source in sources
        ],
        "queries": [],
        "coverage_cells": [],
        "chase": {"mode": DEFAULT_CITATION_CHASING, "per_subtopic": [], "rounds": 0},
        "counts": dict(EMPTY_COUNTS, fulltext_exclusions_by_clause={}),
        "studies": [],
        "obligations": [],
        "gates": {gate: False for gate in GATES} | {"state_valid": False},
        "verification": {
            "structural_verification": "machine",
            "source_claim_check": "not_independently_checked",
            "scientific_interpretation_check": "not_independently_checked",
            "semantic_assessment": "not performed: no record has been extracted yet",
            "state_medium": "file",
            "scope_line": "",
        },
        "reconciliation_base": "observed",
    }
    state["verification"]["scope_line"] = scope_line(state)
    return state


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def render_protocol_md(state: dict[str, Any], question: str) -> str:
    """Render the Phase 0 protocol draft that gate G0 freezes.

    It is a projection of ``state.json``, not a second source of truth: every number
    below is read from the protocol block, and the file exists so a human can approve
    the same values the enforcer will later check.
    """
    protocol = state["run"]["protocol"]
    scope = protocol["scope"]
    budgets = "\n".join(
        "| %s | %d |" % (topic, budget) for topic, budget in protocol["query_budget"].items()
    )
    lines = [
        "# Phase 0 protocol — %s" % state["run"]["run_id"],
        "",
        "Status: **draft, not approved**. Gate G0 opens when the requester approves this document.",
        "",
        "## 1. Review question",
        "",
        question.strip(),
        "",
        "## 2. Scope",
        "",
        "| Field | Value |",
        "| --- | --- |",
        "| Subtopics | %s |" % ", ".join(scope["subtopics"]),
        "| Contexts / populations | %s |" % (", ".join(scope["contexts"]) or "none declared"),
        "| Method families (approved) | %s |" % (", ".join(scope["method_families"]) or "none declared"),
        "| Exclusions | %s |" % ("none declared" if not protocol["exclusions"] else ""),
        "",
        "## 3. Frozen operational choices",
        "",
        "| Field | Value |",
        "| --- | --- |",
        "| Execution profile | %s |" % protocol["execution_profile"],
        "| Publication window | %d–%d |" % tuple(protocol["publication_window"]),
        "| Publication types | %s |" % ", ".join(protocol["publication_types"]),
        "| Language | %s |" % protocol["language"],
        "| Citation chasing | %s |" % protocol["citation_chasing"],
        "| Taxonomy mode | %s |" % protocol["taxonomy_mode"],
        "| Anchors per leaf | %d |" % protocol["anchors_per_leaf"],
        "| Contexts per branch | %d |" % protocol["context_per_branch"],
        "| Per-query stop | %d consecutive screened no-yield results |" % protocol["per_query_stop"],
        "| Bounded limit | unresolved fraction ≤ %.2f |" % protocol["bounded_limits"]["max_fraction"],
        "| Source diversity | ≥ %d publisher families, no family above %.0f%%, binding |"
        % (
            protocol["source_diversity"]["min_publisher_families"],
            protocol["source_diversity"]["max_family_share"] * 100,
        ),
        "",
        "## 4. Query budget",
        "",
        "Operational ceiling per subtopic, from the spec/04.2 formula:",
        "mandatory coverage (one query per subtopic × context cell) + 2 narrowed + 2 contingency.",
        "",
        "| Subtopic | Ceiling |",
        "| --- | --- |",
        budgets,
        "",
        "## 5. Sources and observability",
        "",
        "| Source | Class | Route | Retrieval observability |",
        "| --- | --- | --- | --- |",
    ]
    for source in state["sources"]:
        lines.append(
            "| %s | %s | %s | %s |"
            % (
                source["name"],
                source["class"],
                source["route"],
                source["retrieval_observability"],
            )
        )
    lines.extend(
        [
            "",
            "`none` means no connectivity probe has run yet: it asserts nothing and authorizes",
            "no zero-yield or absence-of-evidence claim. Each source's level must be replaced",
            "with the probe result before any search that a coverage claim rests on.",
            "",
            "## 6. What approval means",
            "",
            "Approving G0 freezes every field above. Changing any of them afterwards requires the",
            "protocol-change route of spec/04.5, with its own approval. No search begins before approval.",
            "",
            "## 7. Gate state at creation",
            "",
            "| Gate | Passed |",
            "| --- | --- |",
        ]
    )
    for gate in GATES:
        passed = state["gates"][gate]
        lines.append("| %s | %s |" % (gate, "yes" if passed is True else "no"))
    lines.append("")
    return "\n".join(lines)
