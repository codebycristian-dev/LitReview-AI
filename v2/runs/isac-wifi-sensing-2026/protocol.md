# Phase 0 protocol — run `isac-wifi-sensing-2026`

Skill: `literature-review-engine` v2.1.0 (`LitReviewE_v2.0.0.md`, the stable index path).
Status: **FROZEN AT G0** (2026-11-17). Approved by the requester: profile `extended`,
window 2022–2026, subtopic 1 read as DoA estimation inside ISAC, four method families
named, no contexts, citation chasing `conditional`, ceiling 27 distinct queries.
R-3-22 satisfied; retrieval may run. Every field below is frozen and a later change
requires §4.5 approval plus a recorded protocol revision.

Probe date: 2026-11-17. Working directory for this run: `v2/runs/isac-wifi-sensing-2026/`.

## 1. Question and scope, in the requester's words (R-3-02)

Verbatim request:

> topic: "ISAC systems (Integrated Sensing and Communications) "
> subtopics: ["Arrival direction map (DoA)", "Wi-Fi Sensing"]

Subtopics, verbatim: **"Arrival direction map (DoA)"** and **"Wi-Fi Sensing"**. They
define the two level-1 taxonomy branches and, with no contexts declared (§6), the two
coverage cells of §4.2.

The request names a topic and two subtopics but no review question, so the engine
proposes this one for approval at G0 (I1: it is not inferred beyond the scope above):

> How do ISAC systems — and, within them, DoA/angle-of-arrival estimation and Wi-Fi
> sensing — estimate or map directions of arrival, and how does Wi-Fi CSI-based sensing
> report what it senses, according to the literature published in the approved window?

**Approved at G0.** Boundary, as approved: the review is about **wireless sensing as
reported in the open literature**, not about product certification, not about radar
signal processing with no communication component, and not about a single vendor stack.

Subtopic 1 was resolved as **DoA estimation inside ISAC**: array processing, subspace and
super-resolution angle estimation, learning-based angle estimation, RIS-assisted and
near-field angle estimation, as reported for joint sensing-and-communication systems.
Excluded by that reading: DoA work with no communication component, and mapping products
that report no angle-estimation method. This fixes eligibility condition 4 and is frozen.

## 2. Execution profile (R-3-03)

**`extended`**, approved at G0 (the `standard` default was declined). Effort
differences, precisely and as satisfied here (R-3.2-05): at least three class-P sources
from at least two publisher families — this protocol plans six P sources spanning the
IEEE, MDPI, Springer Nature, Wiley/IET, ACM and arXiv-repository families; at least one
class-I source — three are planned; at least one fitting class-G source unless waived —
two are planned (ITU-R for subtopic 1, IEEE-SA 802.11bf for subtopic 2); citation
chasing `conditional` with the same one-round limit as `standard`; required coverage and
`query_budget` computed with the §4.2 formula over the approved applicable sources; and
the §4.1 publisher-diversity gate **binding** once five studies are included, since the
protocol does not waive it (R-4.1-13, R-4.1-14). `standard` would have required only one
class-I and one class-P source, a class-G waiver option, and would have kept the
diversity gate as a diagnostic (R-3.2-04).

A profile adjusts effort only. It never changes I1–I6, eligibility, uncertainty or
source grounding, and it is not a level of scientific validation (R-3.2-07). Switching
profile after G0 requires §4.5 approval (R-3.2-06).

## 3. Applied defaults (R-3-04)

| Input | Value | Note |
|---|---|---|
| `taxonomy_mode` | `landscape` | also admits anchor and adjacent `[X]` references (§5.3); `anchors_per_leaf` ≤ 2, `context_per_branch` ≤ 3 |
| `per_query_stop` | `20` | **operational screening-depth limit**, not a completeness claim: 20 consecutive screened results without yield per query or chase seed, counter reset on new yield, stop reason recorded as `no_yield_limit`, with screened hits and observably returned unscreened hits recorded; raising it requires §4.5 approval (R-4.2-27..R-4.2-36) |
| `bounded_limits` | `0.10` | **operational unresolved-eligibility tolerance** over unique title/abstract-screened studies — not a guarantee of evidence quality. Per-study provenance, resolution-attempt history and a qualitative potential-impact tag are mandatory; changing it requires §4.5 approval (R-3.1-13..R-3.1-21) |
| `citation_chasing` | `conditional` | §4.6 trigger rules evaluated once per subtopic after initial keyword retrieval and screening; **one round maximum** |
| `publication_window` | **2022–2026 inclusive**, approved | the §2 default, partial coverage for the current year. The pre-2022 foundations that this cut removes stay out of scope by decision: they may appear only as `[A]`/`[X]` anchor and adjacent references under `landscape` mode, never as included evidence about the window (I5) |
| `publication_types` | journal articles, conference papers, preprints, surveys/reviews, technical reports | as §2 |
| `language` | English | as §2 |
| `max_papers` | no cap | if a cap is set later, §4.4 selection applies and §7 must state the set may be incomplete |
| `section_char_cap` | none | as §2 |
| `source_diversity` | ≥ 3 publisher families and no family above 60 %, once ≥ 5 studies are included | diagnostic unless the approved profile makes diversity binding; the distribution is reported either way |
| `query_budget` | see §7 | operational resource ceiling, not a measure of evidentiary completeness |
| `retrieval_observability` | see §7 | declared per source from that source's connectivity probe; frozen at G0 |

## 4. Exclusions (R-3-05)

None declared by the requester. In `landscape` mode any exclusion added later carries a
`visibility` of `hide` (default) or `context`, and this section states which.

## 5. Approved method families (R-3-06)

The scope listed no method families, so they were asked for at G0 (R-3-06). The four
below are **approved** and are the approved method families, i.e. the level-2 categories
the tree starts from; a level-3 layer may still be derived from the evidence.

1. ISAC signal, waveform and beamforming design (joint communication–sensing trade-off,
   dual-function waveforms, integrated beam management)
2. Array processing and angle estimation (subspace and super-resolution DoA,
   learning-based DoA, RIS-assisted and near-field angle estimation)
3. Wi-Fi CSI-based sensing and 802.11bf standardisation (presence, activity, pose,
   respiration; WLAN sensing amendments and their evaluation frameworks)
4. Learning-based sensing pipelines and spatial field maps (deep models over CSI or
   radar returns, mapping and localisation from sensing data)

## 6. Contexts and coverage cells (R-3-07)

No contexts or populations were declared, so coverage is **two cells**, one per subtopic,
and `query_budget` carries no subtopic × context term. Declaring contexts (for example
indoor vs. vehicular, or sub-6 GHz vs. mmWave) would add one required query per
subtopic × context pair and raise the ceiling in §7; that remains open at this gate.

## 7. Planned sources by class, probes and query budget (R-3.11..R-3.14)

One connectivity probe per source ran on 2026-11-17 before this protocol: a lookup of
**one known record unrelated to the review question** (`DOI:10.1038/nature14539` on the
indexes, one known arXiv id, one known record page per publisher and standards body).
No candidate retrieval was performed; a probe is not a search.

| Source | Class | Route | Substitute if unreachable | `retrieval_observability` | Probe result |
|---|---|---|---|---|---|
| OpenAlex | I | direct API (`api.openalex.org`) | Crossref | `ordered_counts` | 200, JSON work record, 22 kB — ordered, countable |
| Crossref | I | direct API (`api.crossref.org`) | OpenAlex | `ordered_counts` | 200, JSON work record, 40 kB; also the §4.3-07 retraction route |
| Semantic Scholar | I | direct API (`api.semanticscholar.org/graph/v1`) | Crossref | `ordered_counts` | API answered (404 on the probed DOI: the record is not indexed there, the source is reachable). First real query confirms list ordering and `total` |
| arXiv | P | direct API (`export.arxiv.org`) | — | `ordered_counts` | 200, Atom feed with an ordered entry list |
| IEEE Xplore | P | web search restricted to `ieeexplore.ieee.org` | arXiv preprint of the same work | `partial` | 202 with an empty body: bot-gated, no order or counts by direct fetch |
| Springer Nature | P | web search restricted to `link.springer.com` | OpenAlex record | `partial` | 200 on a valid article page (343 kB), so records and abstracts are directly reachable; no open result-list API without a key, so counts are not |
| Wiley/IET | P | web search restricted to `onlinelibrary.wiley.com`, `ietresearch.onlinelibrary.wiley.com` | OpenAlex record | `partial` | 403 on both the journal landing and an article path: bot-gated, no order or counts by direct fetch |
| MDPI (Sensors) | P | web search restricted to `mdpi.com` | OpenAlex record | `partial` | 403 on direct fetch |
| ACM Digital Library | P | web search restricted to `dl.acm.org` | Semantic Scholar record, then arXiv | `partial` | 403 on direct fetch |
| IEEE-SA 802.11bf | G | web search restricted to `standards.ieee.org` | IEEE 802.11 working-group page | `partial` | 200, standards page returned. Applies to subtopic 2 (Wi-Fi Sensing), the WLAN sensing amendment |
| ITU-R (IMT-2030 / M.2160) | G | web search restricted to `itu.int` | ITU-R M.2083 framework recommendation | `partial` | 200, recommendation page returned. Applies to subtopic 1 (ISAC), where integrated sensing is a 6G usage scenario |

No source is declared `none`. At the declared levels, a counter a source does not expose
is listed under Unmet obligations as a bounded item (§3.1(d)), never as an unmet effort
obligation. Where a level is `partial`, the identity fields of every query are still
recorded (R-4.2-05), `not observable` is recorded for the counters that level does not
expose, and no zero-yield, `source_exhausted` or absence-of-evidence claim may be derived
from them (R-4.2-07). Levels are frozen at G0; changing one requires §4.5 approval
(R-3.12).

Applicability and ceiling, computed with the §4.2 formula
`query_budget = mandatory coverage queries + 2 narrowed + 2 contingency`, where mandatory
coverage is one query per applicable source plus one per subtopic × context cell that
those queries do not already carry (R-4.2-15); no contexts, so the second term is zero:

| Subtopic | Applicable sources | Mandatory | Narrowed | Contingency | `query_budget` |
|---|---|---:|---:|---:|---:|
| 1. Arrival direction map (DoA) | OpenAlex, Crossref, Semantic Scholar, arXiv, IEEE Xplore, MDPI, Springer Nature, Wiley/IET, ITU-R | 9 | 2 | 2 | **13** |
| 2. Wi-Fi Sensing | OpenAlex, Crossref, Semantic Scholar, arXiv, IEEE Xplore, MDPI, Springer Nature, Wiley/IET, ACM DL, IEEE-SA 802.11bf | 10 | 2 | 2 | **14** |
| **Total ceiling** | | | | | **27 distinct queries** |

This ceiling is an operational resource limit, not a measure of evidentiary
completeness (R-4.2-14). Source and context coverage is a separate obligation: coverage
queries and recorded `retry` submissions never draw on the narrowed or contingency
margin, so completing mandatory coverage cannot exhaust the ceiling by construction
(R-4.2-19). An early stop is available on the heuristic saturation indicator (R-4.2-21).
The two contingency queries per subtopic are pre-authorized (R-4.2-17); a third, or
exceeding 27 distinct queries, requires §4.5 approval (R-4.2-18). Index-first order per
subtopic: a class-I query first, then class-P and class-G (R-4.1-09).

## 8. Citation chasing (R-3.13)

Mode `conditional`, one round maximum (R-4.6-15). Triggers are evaluated once per
subtopic, after the initial keyword retrieval and screening and before any chasing
(R-4.6-11); any one of these activates one round for that subtopic:

- **Low yield** — no study passed title/abstract screening for the subtopic after its
  planned keyword queries and stopping decision; the observed count is recorded.
- **Uncovered approved method family** — one of the four families of §5 has no included
  study for that subtopic although it is inside the scope.
- **Terminology fragmentation** — two or more distinct in-scope terms for the same
  phenomenon appear in inspected titles or abstracts and are not both represented in the
  executed query strings; the terms and record IDs are recorded.
- **Historical lineage required** — the approved question or protocol explicitly calls
  for methodological lineage for that subtopic. This protocol does not call for it
  unless the requester says so at G0.

Each trigger is recorded true, false or undetermined with observed support; an
undetermined trigger alone activates nothing (R-4.6-12). Seeds are included surveys and
reviews plus up to three other included studies in inclusion order, never chosen by
citation count, prestige or agreement with a conclusion (R-4.6-14); a triggered subtopic
with no included seed is recorded `triggered without seed` as a recorded limit, not as an
executed chase (R-4.6-21). `not triggered` and provider absence downgrade nothing
(R-4.6-22).

## 9. Eligibility rule and appraisal (R-3-08, R-3-16..R-3-20)

A record is eligible if and only if it satisfies all five conditions:

1. inside the approved publication window;
2. in the approved language;
3. of an included publication type;
4. directly addresses the approved question within the approved scope;
5. is not covered by a stated exclusion.

Ambiguity here is settled before retrieval (R-3-21); the §13 questions exist for that.
Eligibility is decided before appraisal and never by citation count, venue prestige,
relevance score or agreement with a conclusion (I3). Every eligible study stays eligible
regardless of appraisal: the §4.4 evidence-sufficiency test and the mandatory
DELTA-derived descriptive E–T–A appraisal (§5.1.1) qualify interpretation and never
exclude (R-1-11, R-1-08). Uncertain is not excluded (I2): an uncertain record stays
unresolved in the working state and is reported, never counted as included.

## 10. Unresolved-eligibility tolerance (R-3-09)

`bounded_limits.max_fraction = 0.10` of unique title/abstract-screened studies, over a
state-derived numerator and denominator with no premature rounding; a zero denominator
makes the ratio `undefined`, not zero (R-3.1-13, R-3.1-14). This is operational tolerance
only: it certifies neither evidence quality nor scientific reliability, and no conclusion
of absence of consequential uncertainty may be drawn from a ratio inside the limit
(R-3.1-18). Meeting it never justifies treating an unresolved study as excluded or
included (R-3.1-16).

## 11. Citation data source (R-3-10, R-5.2-07)

Claims about influential works are possible in `landscape` mode, so a citation data
source is declared: **OpenAlex** for backward and forward links, **Crossref** as the
cross-check and as the retraction route. If the final synthesis makes no claim about
influential works, this declaration simply goes unused.

## 12. Reuse from an earlier run (R-3-15)

None. No persistent state exists for this question: `runs/pilot-01` and
`runs/sdr-rfemf-2026` cover different questions, so this is a fresh run starting from
empty (R-3.1-12).

## 13. Material ambiguities, as resolved at this gate (R-3-21)

1. **"Arrival direction map (DoA)"** — asked and answered: **DoA estimation inside
   ISAC**, per §1. The mapping reading (b) is out of scope; estimation work with no
   communication component is out of scope. Frozen with eligibility condition 4.
2. **Review question** — none was supplied by the requester; the question in §1,
   including its boundary, was approved as drafted and is frozen.
3. **Method families** — asked under R-3-06 and approved: the four of §5.
4. **Publication window** — asked and kept at the default **2022–2026**; the pre-2022
   foundation of both branches is out of scope by decision, not by accident, and the
   disclosure that it may appear only as `[A]`/`[X]` context is approved.
5. **Profile and contexts** — `extended` was chosen over the `standard` default, and no
   contexts were declared, so coverage is nineteen source × subtopic cells and the
   ceiling in §7 is 27. Profiles and contexts change effort and reach, never evidentiary
   standards.

## 14. Working state and validator

The §3.1 working state will be created at
`v2/runs/isac-wifi-sensing-2026/state.json` once this protocol is frozen at G0, and
validated with `python3 tools/enforce_state.py state.json` against `state.schema.json`
(§7 accounting equations and gates G0–G5). The validator is optional (§3.1); it performs
no retrieval, no screening judgment and no independent review (R-3.1-65, R-3.1-66).

If the validator is absent or cannot report its checks, the run records
`verification: manual`, performs the closed check set of R-3.1-75 by recomputation, and
retains the `verification.manual_recomputation_log` required by R-3.1-73, disclosed in
the Protocol section per R-7-70.

## 15. G0 decision record (R-3-21, R-3-22)

| Question | Answer |
|---|---|
| Profile | `extended` (the `standard` default was declined) |
| Question and scope | Approved as in §1; subtopic 1 read as DoA estimation inside ISAC |
| Method families | The four of §5, approved |
| Publication window | 2022–2026 inclusive (default kept) |
| Contexts | None declared: two subtopics, nineteen source × subtopic coverage cells |
| Sources and lines | 11 sources (3 I, 6 P, 2 G), all probed; no class waived |
| Citation chasing | `conditional`, one round maximum |
| Ceilings | 13 (subtopic 1) + 14 (subtopic 2) = 27 distinct queries |
| Protocol | **Approved and frozen at G0** (2026-11-17) |

G0 is passed and the §3.1 working state was created at `state.json` and validated with
`tools/enforce_state.py` (C01 pass, G0 recorded passed, G1–G5 not yet evaluated).
Retrieval proceeds under this frozen protocol. Any later change to a frozen field goes
through §4.5 approval.
