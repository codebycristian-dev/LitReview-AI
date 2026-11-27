## 1. Protocol

This section states how the evidence in this document was gathered, bounded and verified. It reproduces
the frozen protocol (`protocol.md`), the working state (`state.json`, not delivered) and the validator's own
report. It records no screening decision: record-level judgements stay in the working state (§7, R-7-12).

### 1.1 Completion status, verification mode, state medium and scope line

- **Completion status: `PROTOCOL_PARTIAL`.** Derived from the working state by the validator, whose C17 line
  reports `effort obligations=2, open bounded items=2, exceeded=0`, whose `state-derived effort facts` are
  `7 unique study/studies left unscreened` with `bounded facts: 19 unresolved study/studies within the
  operational limit`, and whose summary line reports
  `completion_status: derived=PROTOCOL_PARTIAL recorded=PROTOCOL_PARTIAL`. Two effort obligations and two
  bounded items are recorded; the obligations behind the status are listed in §1.2. `PROTOCOL_MET` is not claimed
  and `PROTOCOL_MET_BOUNDED` is not claimed.
- **Verification mode: `machine`** (R-3.1-55): the validator `enforce_state.py` 1.0.0 ran on this final state
  and reported the checks it ran, namely C01–C18 plus its summary line, reproduced in the scope line below.
- **State medium: `file`** (R-3.1-04). The working state is `v2/runs/isac-wifi-sensing-2026/state.json`; it is
  not part of this deliverable (R-3.1-03).
- **Scope line** (the state's `machine` mode scope line, quoted verbatim from
  `state.verification.scope_line`, which R-3.1-55 and R-3.1-58 make the delivered line):

> The validator (enforce_state.py, 1.0.0) checked: C01 that the state satisfies state.schema.json; C02 the
> identity retrieved_hits = duplicate_hits_merged + unique_studies_identified; C03 the identity
> unique_studies_identified = unscreened_unique_studies + stage1_screened; C04 the identity stage1_screened
> = stage1_excluded + advanced_to_stage2; C05 the identity advanced_to_stage2 = fulltext_excluded +
> unresolved + eligible_before_cap + pending_stage2_assessment; C06 the identity eligible_before_cap =
> included + cap_not_selected; C07 that the full-text exclusion clauses total fulltext_excluded; C08 that no
> study id carries two terminal dispositions and that records agree with counts; C09 the bounded_limits
> fraction without premature rounding; C10 the undefined_by_environment carve-out, reported NOT_APPLICABLE
> because reconciliation_base is observed; C11 the recorded G0 outcome; C12 the recorded G1 outcome and its
> coverage cells; C13 the recorded G2 outcome; C14 the recorded G3 outcome; C15 the recorded G4 outcome; C16
> the recorded G5 outcome and its status agreement; C17 the obligation classification and the derived
> completion status; C18 state validity. The run reported 17 pass, 0 fail and 1 not applicable. The model
> recomputed from the state the structure, gates, coverage, counts, IDs, tier constraints and
> Markdown/BibTeX integrity items that the validator did not report. No check covered retrieval, screening
> judgment, or the factual accuracy of extracted values and claims; the model made those judgments and no
> independent reviewer checked them.

R-7-16 note: neither `PROTOCOL_PARTIAL` nor a passing mechanical check implies that factual or interpretive
verification happened. The validator performs no retrieval, no screening judgment, no factual verification and
no independent review (R-3.1-66), and neither the validator nor this document's author is an independent
reviewer.

#### 1.1.1 The three assurance fields, separately (R-7-15)

| Field | Value | What it covers, and what it does not |
|---|---|---|
| `structural_verification` | `machine` | `enforce_state.py` 1.0.0 on the final `state.json`: C01–C18, 17 pass / 0 fail / 1 not applicable. It covers state schema conformance, the §7 observed-count identities, terminal-disposition exclusivity, the `bounded_limits` fraction, the recorded gate outcomes and state validity. It does not cover retrieval, screening judgement, extracted values or claims. |
| `source_claim_check` | `not_independently_checked` | No claim ID and no evidence locator was re-checked against a source by anyone other than the model that extracted it. Extraction was source-accessible and locator-grounded — every DELTA record ends in a `## Source` block with a DOI/arXiv locator and, where an abstract was read, the stored resolution record it came from — but locator-grounded is not independently rechecked. No checked claim IDs are reported because no independent check occurred. |
| `scientific_interpretation_check` | `not_independently_checked` | No reviewer or review method is recorded: one model drafted the synthesis and appraised every study. `semantic_assessment` is `not_run` (SI-01 was not used, R-7-14), so no model-assessed claim state exists to disclose. |

Single-reviewer screening is a recorded limit, not a quality claim: no dual independent screening and no
formal risk-of-bias scoring was performed or is claimed anywhere in this document (I6, R-1-07).

### 1.2 Unmet obligations (status-bearing)

The working state carries four obligations, each marked with the kind the state records for it. Two are
effort obligations (OBL-02, OBL-04) and two are bounded items (OBL-01, OBL-03); both bounded items sit inside
their limits, so the status is `PROTOCOL_PARTIAL` rather than `PROTOCOL_MET` or `PROTOCOL_MET_BOUNDED`. The
validator states the same classification in C17: `effort obligations=2, open bounded items=2, exceeded=0`.

1. **OBL-01 — `kind: bounded`, `within_limit: true` (rules R-3.1-20, R-3.1-30).** Nineteen unique studies
   remain unresolved at title/abstract stage: no retrievable abstract, and no exclusion clause applies to
   them. Every one of the 165 records that were pending at stage 2 or unresolved received a documented
   resolution attempt (arXiv `id_list` for arXiv identifiers, `api.crossref.org/works/<doi>` and
   `api.openalex.org/works/doi:<doi>` for DOIs, Crossref bibliographic title search where the record carried no
   identifier; one bounded retry per route with a three-second pause), and the residue is exactly the set with
   no retrievable abstract. On the final counts the ratio is 19 / 1,075 = 0.0177, inside the approved
   `bounded_limits.max_fraction` of 0.10 (§1.10; validator C09), so the state records this residue as the
   bounded item of a within-limit unresolved block. It is not read as a scientific shortfall either way, and
   the compliant proportion is not read as proof of trustworthy or comprehensive evidence.
2. **OBL-02 — `kind: effort` (rule R-4.2-30).** Seven records returned by the IEEE-SA 802.11bf query were not
   rendered by the retrieval layer. They are counted as observably returned but unscreened, carry no
   disposition (R-4.2-33), and must be recovered and screened. They are the only records counted as returned
   but unscreened, and they are the state's `unscreened_unique_studies = 7`.
3. **OBL-03 — `kind: bounded`, `within_limit: true` (rules R-4.6-20, R-3.1-31(c)).** Chase seed S1-001
   (ISAC-based UAV direction-of-arrival estimation, DOI `10.1049/icp.2025.1026`) returned no readable reference
   list or citing list: OpenAlex reported 0 referenced works and 0 citing works in 2022–2026, and the single
   approved bounded retry through Crossref reported reference-count 0 and is-referenced-by-count 0. Neither
   list could be read, so the seed is recorded as a failed bounded retry — not as zero yield and not as
   evidence that no eligible work exists. Within its limit. All other 19 required seeds executed one backward
   and one forward round.
4. **OBL-04 — `kind: effort` (rules R-4.2-26, R-7-49).** Neither subtopic records a qualifying search stop:
   no heuristic-saturation indicator (R-4.2-21), no approved-budget stop (R-4.2-23) and no
   `stop_not_certifiable (unobservable)` decision (R-4.2-24) is recorded for either. Each subtopic therefore
   ends on its per-query operational stops alone — 15 `no_yield_limit`, 2 `source_exhausted`, 2
   `page_depth_reached` and 1 `failed_bounded_retry` across the 20 chase records, and 16 `page_depth_reached`
   plus 1 `not_observable_depth_bound` across the 17 coverage queries (§1.9). The narrowed and contingency
   margin is unspent, so the stop is recoverable by further queries under §4.5 approval rather than terminal.
   This is the failed `[C]` item R-7-49 in §1.11. It is *not* described as a saturation stop, and no claim of
   scientific search adequacy rests on it.

Both subtopics met their coverage cells (17 of 17 `met`, G1 recorded passed; validator C12), so no coverage
cell is an open obligation. No executed source is declared `retrieval_observability: none`, so no per-query
counter is missing at the level a source exposes, the retrieved-hit reconciliation base is `observed`
(validator C10 `NOT_APPLICABLE`), and no count in this document is `undefined_by_environment`.

Two separate lists are required by R-7-26 and are given: the four obligations above, each marked with its kind,
and the recorded limits of §1.3, which do not change the status. `PROTOCOL_PARTIAL` follows from the two open
effort obligations, OBL-02 and OBL-04, and from nothing else; since no bounded item exceeds its limit
(validator C17 `exceeded=0`) the status is not `PROTOCOL_MET_BOUNDED`. Every gate G0–G5 is recorded passed and
the validator supports each recorded gate outcome (C11–C16); its delivery line reads
`delivery: permitted -- state valid, G5 passed and the completion status agrees`, and it adds that review
content may be delivered subject to that status (R-3.1-50). Delivery under `PROTOCOL_PARTIAL` is permitted
and is not a claim that the protocol was met.

### 1.3 Recorded limits (no status effect)

These do not change the status (R-7-26). Each is a property of what was retrieved, read or recorded.

- **Uninspected citation-chase remainder.** 1,859 candidate records were observably returned by the chase
  round and never inspected. They carry no disposition (R-4.2-33) and are never counted as exclusions. This is
  an operational depth bound, not evidence of absence.
- **Unrendered standards records.** 7 IEEE-SA 802.11bf records were returned by the standards query and not
  rendered by the retrieval layer (also OBL-02 in §1.2, where it is status-bearing as an effort obligation).
- **Access level of the included corpus.** 332 of 346 included studies are `ABSTRACT_ONLY` and 14 are
  `METADATA_ONLY`; none was read in full text. The consequence is visible in the paper table: `T — Technique
  transparency` is `Not accessed` for all 346 records, because the method sections were never reached. That is
  an access fact of this run, not a finding about technique transparency in the field.
- **Retraction status.** 312 included studies are recorded `clear` and 34 `unchecked` (no resolvable DOI
  record at the bounded retry); none is recorded `retracted`, and no work recorded `retracted` appears in any
  tier. `unchecked` is a recorded result under R-4.3-08 and is never treated as retracted (R-4.3-10).
- **Merged duplicates.** Five duplicate pairs were merged under §4.3; no duplicate is recorded as an
  exclusion:
  S1-052 (arXiv 2204.11626, 2022) into **S1-024** (DOI 10.1109/tits.2023.3330172, version of record), on
  identical normalised title, identical stored abstract and the preprint-to-published relation recorded in both
  DELTA files; S2-569 into **S2-177** (identical author list, the conference abstract naming the journal
  system), S2-523 into **S2-542**, S2-716 into **S2-728** (both: identical four-author lists, the same study
  object and claims, conference 2025 to journal 2026, journal taken as version of record), and S2-692 into
  **S2-698** (identical four authors and a near-identical opening claim, ACM 2023 to IEEE JSAC 2024). The
  evidence and the four ambiguous pairs that were *not* merged are recorded in `duplicates.md`.
- **Authors not retrieved.** One included study carries no retrieved author list (S2-609); its BibTeX entry has
  no `author` field rather than an invented one. Twenty-eight included records carry no retrieved venue and
  appear as `Not retrieved` in the paper table.
- **Year provenance.** Six included records carry no year in the retrieval record (S1-075, S1-100, S2-062,
  S2-095, S2-100, S2-102). Their citation year is the resolved bibliographic year held in `bib/meta.tsv` — the
  same value the paper table and the BibTeX entry carry — so no citation reads `n.d.` and the tree, the table
  and the bibliography cannot disagree.
- **Year conflicts.** Five included records carry a year that differs between `records.tsv` and the resolved
  record: S1-029 (2025 vs 2026), S1-073 (2025 vs 2026), S1-098 (2026 vs 2025), S2-074 (2025 vs 2026) and
  S2-076 (2024 vs 2025). The paper table and BibTeX carry the resolved year; both values stay in
  `bib/meta.tsv`.
- **Unresolved studies and their impact tags.** 19 unique studies remain unresolved — 16 tagged
  `potentially consequential`, 2 `not_shown consequential`, 1 `indeterminate` — and are disclosed by ID in
  §1.10. They are neither included nor excluded (I2).
- **Reconciliation unit.** `retrieved_hits = 1,289` counts rendered, deduplicated records; the 1,859
  observably returned but uninspected chase candidates are reported separately and are not folded into any
  unique-study equation (§1.8, R-7-31).
- **Denominator provenance in the obligation text.** `obligations[OBL-01]` narrates the unresolved ratio over
  a pre-audit denominator of 1,079; the final state counts give `stage1_screened = 1,075`, and every ratio in
  this document is recomputed from the final counts (§1.10). The comparison is inside the tolerance either
  way.
- **Reviewer and verification mode.** One model performed retrieval, screening, extraction and synthesis; no
  independent reviewer checked the review. `state.json` carries `structural_verification: machine` and a
  fifteen-entry `manual_recomputation_log`; the delivered mode is therefore `machine` (R-3.1-55), and the
  scope line quoted in §1.1 is the state's `machine` line. The recomputation log records the model's own
  interim recomputations of the gates, the §7 equations, the chase round, the duplicate audits and the gate
  recording; it is not an independent check and it supports no claim in this document (§1.11, R-7-70 and
  R-7-71).

### 1.4 Approved execution profile, waivers and source minima

Approved at G0 (2026-11-17) and frozen: profile **`extended`**; `taxonomy_mode: landscape`;
`citation_chasing: conditional` with one round maximum; `per_query_stop: 20`; `bounded_limits.max_fraction:
0.10`; `anchors_per_leaf: 2`; `context_per_branch: 3`; `max_papers: null`; `section_char_cap: null`;
publication window 2022–2026 inclusive; language English; publication types journal article, conference
paper, preprint, survey, technical report; `source_diversity` ≥ 3 publisher families and no family above 60 %
**binding**; `waived_classes: []`; `reuse_list: []`.

Source minima of the `extended` profile, as satisfied by the executed set: at least three class-P sources
from at least two publisher families — **six** class-P sources (arXiv, IEEE Xplore, MDPI/Sensors, Springer
Nature, Wiley/IET, ACM Digital Library) spanning those families; at least one class-I source — **two**
executed (OpenAlex, Crossref); at least one fitting class-G source — **two** executed (ITU-R for the DoA
branch, IEEE-SA 802.11bf for the Wi-Fi branch). No source class is waived.

**Amendment record.** No §4.5 amendment was made to this run. Every frozen field in `state.json` equals its
approved value in `protocol.md` §3 and §7 (profile `extended`, `per_query_stop` 20, `bounded_limits` 0.10,
`citation_chasing` `conditional` and one round, `taxonomy_mode` `landscape`, `anchors_per_leaf` 2,
`context_per_branch` 3, `max_papers` null, `section_char_cap` null, `query_budget` 13 + 14 = 27,
`source_diversity` ≥ 3 families / ≤ 60 % binding, `waived_classes` empty, `reuse_list` empty). One
*operational* deviation is recorded and pre-authorized by the protocol itself rather than by an amendment:
Semantic Scholar was unreachable (HTTP 429 on the query and on its one bounded retry), so its two coverage
cells ran on the substitute the G0 protocol declares for it, Crossref. That reduces the executed set to
**10 sources and 17 source × subtopic coverage cells** (planned: 11 and 19), keeps every applicable source
class represented, and changes neither scope, eligibility, evidence access nor any frozen field.

### 1.5 Sources by class, route, observability and waiver

Ten sources were executed; none is waived. Route and observability are the G0 probe declarations, frozen.

| Source | Class | Route used | `retrieval_observability` | Waived | Applies to |
|---|---|---|---|---|---|
| OpenAlex | I | direct API (`api.openalex.org`) | `ordered_counts` | no | both subtopics |
| Crossref | I | direct API (`api.crossref.org`) | `ordered_counts` | no | both subtopics; also the §4.3-07 retraction route and the approved substitute for Semantic Scholar |
| Semantic Scholar | I | *not executed* — direct API answered HTTP 429 on the query and on its one bounded retry | `ordered_counts` (declared, unused) | no (cells covered by the approved substitute Crossref) | planned for both subtopics |
| arXiv | P | direct API (`export.arxiv.org`) | `ordered_counts` | no | both subtopics |
| IEEE Xplore | P | web search restricted to `ieeexplore.ieee.org` | `partial` | no | both subtopics |
| MDPI (Sensors) | P | web search restricted to `mdpi.com` | `partial` | no | both subtopics |
| Springer Nature | P | web search restricted to `link.springer.com` | `partial` | no | both subtopics |
| Wiley/IET | P | web search restricted to `onlinelibrary.wiley.com`, `ietresearch.onlinelibrary.wiley.com` | `partial` | no | both subtopics |
| ACM Digital Library | P | web search restricted to `dl.acm.org` | `partial` | no | Wi-Fi Sensing |
| ITU-R (IMT-2030 / M.2160) | G | web search restricted to `itu.int` | `partial` | no | Arrival direction map (DoA) |
| IEEE-SA 802.11bf | G | web search restricted to `standards.ieee.org` | `partial` | no | Wi-Fi Sensing |

Every class of §4.1 is covered by an executed source: class I by OpenAlex and Crossref, class P by six
publishers, class G by two standards bodies. Three sources expose ordered counts; seven expose records but no
ordered result list or total, which is why their query counters are recorded at page depth reached (§1.9).

**Included studies per publisher family** (R-4.1-13, R-7-02) — a *derived* tabulation, because the working
state retains no publisher-family record. Each included study is grouped from its publisher DOI prefix in
`bib/meta.tsv` by `build/gen.py` (`fam()`), and `build/stats.json` reproduces the figures below from that file.
The grouping rule, applied in this order: `10.1109` → IEEE; `10.48550`, or no publisher DOI but a recorded
arXiv identifier → arXiv; `10.3390` → MDPI; `10.1145` → ACM; `10.1016` → Elsevier; `10.1007` and `10.1038` →
Springer Nature; `10.1049`, `10.1155`, `10.1002`, `10.1177` → Wiley / IET / Hindawi; `10.21203` → Research
Square; `10.20944` → Preprints.org; any other DOI → other publishers; no DOI and no arXiv identifier → no
publisher identifier retrieved. Grouping the 346 included studies this way gives: IEEE 180 (52.0 %), arXiv 47
(13.6 %), MDPI 35 (10.1 %), other publishers 27 (7.8 %), ACM 18 (5.2 %), Elsevier 13 (3.8 %), Springer
Nature 9 (2.6 %), Wiley / IET / Hindawi 8 (2.3 %), Research Square 6 (1.7 %), Preprints.org 3 (0.9 %) — 10
families over 346 included studies, with no study in the no-identifier bucket. The diversity gate is binding for
this profile and it passes: more than three families are spanned and the largest family is 52.0 %, below the
60 % maximum share. The gate measures the retrieved set, not the literature, and no concentration of the
included corpus is read as evidence about what other publishers publish.

Publication types of the included set: 187 journal articles, 97 conference papers, 62 preprints. Peer-review
status is a separate column in the paper table (§5) and is derived from that type, so it must be read with
the access column: a refereed venue does not make an abstract-level extraction full text.

### 1.6 Citation chasing: mode, trigger decisions, execution and limits

Approved mode: **`conditional`**, one round maximum, evaluated once per subtopic after initial retrieval and
screening (R-4.6-11, R-4.6-15). Both subtopics triggered, on the **terminology fragmentation** criterion, and
the single pre-authorized round was executed:

| Subtopic | Trigger | Decision | Seeds | Round |
|---|---|---|---|---|
| Arrival direction map (DoA) | terminology fragmentation: "direction of arrival" vs "angle of arrival"/AoA in inspected titles and abstracts, not both represented in the executed query strings | triggered | S1-071, S1-073, S1-079, S1-001, S1-002, S1-003 (three included survey/tutorial records plus the three lowest-id other included studies) | 1 backward + 1 forward list per seed |
| Wi-Fi Sensing | terminology fragmentation: "Wi-Fi sensing" vs "WLAN sensing" vs "CSI-based sensing" | triggered | S2-005, S2-008, S2-040, S2-044, S2-062, S2-074, S2-079, S2-098, S2-102, S2-103, S2-071, S2-001, S2-002, S2-004 (eleven included survey/review/overview records plus the three lowest-id other included studies) | 1 backward + 1 forward list per seed |

Seeds were taken from included surveys/reviews plus the lowest-id other included studies, in inclusion
order — never by citation count, prestige or agreement with a conclusion (R-4.6-14). Required chasing
therefore ran; its outcome and its two limitations are:

- 2,888 candidate records were returned across the 40 seed-direction lists; 171 were deduplicated against the
  study set and 858 were screened in source-returned order under `per_query_stop = 20`.
- 1,859 returned candidates stayed observably unscreened with no disposition (§1.3).
- One seed (S1-001) returned no readable list and is the bounded item OBL-03 (§1.2).
- The round's seeding and screening are complete; the round did not read every returned page. No further
  round was run, because the approved limit is one.

Every chase record carries its seed ID and is listed with its own string and counters in §1.7 and §1.7.1
(`C-<seed>-01`). Route for all of them: `citation_chase` through OpenAlex backward/forward links, with
Crossref as the declared cross-check.

### 1.7 Search provenance — 37 executed distinct queries

One row per executed distinct query, 17 coverage queries and 20 chase records, exactly as recorded in
`state.json`. This is query-level provenance, not a record-level screening log (R-7-40). The only
`retrieval_observability` levels in play are `ordered_counts` (OpenAlex, Crossref, arXiv) and `partial` (the
seven web-search sources); no source declared `none`, so no cell reads `not observable (declared none)` and no
counter is `unknown`.

{{PROVENANCE}}

Stop-reason vocabulary as recorded: `page_depth_reached` (the source's list or the accessible page ended),
`source_exhausted` (the source reported no further results), `no_yield_limit` (the `per_query_stop` counter
reached 20 consecutive screened results without yield), `failed_bounded_retry` (no list could be read after the
approved bounded retry) and `not_observable_depth_bound` (the declared `partial` level exposes no order or
total, so the depth reached is all that can be recorded). A `no_yield_limit` stop is an operational decision
only: it is not a statement of scientific adequacy, completeness, or that unscreened studies are ineligible
(R-7-19, R-4.2-34). Replaying these queries later may produce different results; this document makes no claim
of external reproducibility (R-7-13, R-1-06).

#### 1.7.1 Citation-chase routes and seeds (R-7-11)

{{CHASE_TABLE}}

Chase aggregate as recorded: 40 seed-direction lists over 20 seeds; 2,888 candidates returned; 171 duplicate
hits merged against the study set; 858 candidates screened; 1,859 observably returned but unscreened; 221
inclusions and 637 stage-1 exclusions among the screened candidates. The recorded per-seed stop reasons are in
the table above; the state's gate narrative additionally counts stops per seed-direction list (17
`no_yield_limit`, 7 `page_depth_reached`, 14 `source_exhausted`, 1 failed seed). The two are different units —
one row per seed here, two lists per seed there — and this document republishes both rather than reconciling
them into a single figure.

### 1.8 Aggregate screening summary and observed-count accounting

All counts below are read from `state.json` and recomputed by the validator (C02–C09). No count in this
document is `undefined_by_environment`: every applicable source exposes a countable pool, so the
reconciliation base is `observed` (§3.1 R-3.1-38; validator C10 `NOT_APPLICABLE`).

| # | Quantity (§7 R-7-29) | Observed value |
|---|---|---|
| 1 | Retrieved hits (rendered, deduplicated records) | 1,289 |
| 2 | Duplicate hits merged | 207 |
| 3 | Unique studies identified | 1,082 |
| 4 | Unique studies left unscreened at stage 1 | 7 |
| 5 | Unique studies screened at title/abstract | 1,075 |
| 6 | Stage-1 exclusions | 706 |
| 7 | Studies advanced to stage 2 | 369 |
| 8 | Pending stage-2 assessment | 0 |
| 9 | Full-text exclusions | 4 |
| 10 | Unresolved eligibility | 19 |
| 11 | Eligible studies before any cap | 346 |
| 12 | Eligible but not selected under `max_papers` | 0 (`max_papers` is null) |
| 13 | Included studies | 346 |

Full-text exclusions by named clause (R-7-30): `not_question` 4. Total 4 = full-text exclusion count 4; no
retraction exclusion occurred. Stage-1 exclusion clauses, for completeness of the same accounting: `window`
404, `not_question` 275, `publication_type` 22, `language` 5 — total 706.

Observed-count equations, each recomputed from the state (R-7-33 … R-7-37; validator C02–C07):

- `retrieved hits = duplicate hits merged + unique studies identified` → **1,289 = 207 + 1,082** ✓
- `unique studies identified = unscreened unique studies + title/abstract screened` → **1,082 = 7 + 1,075** ✓
- `title/abstract screened = title/abstract excluded + advanced to stage 2` → **1,075 = 706 + 369** ✓
- `advanced to stage 2 = full-text excluded + unresolved + eligible before cap (+ pending)` → **369 = 4 + 19 + 346 + 0** ✓
- `eligible before cap = included + cap-not-selected` → **346 = 346 + 0** ✓
- terminal dispositions are exclusive: 346 included + 706 stage-1 excluded + 4 full-text excluded + 19
  unresolved + 0 cap-not-selected + 7 unscreened + 0 pending = 1,082 unique studies, and no study ID appears
  in two of them (R-7-38, validator C08) ✓

**Unit limitation, stated rather than reconciled away (R-7-31, R-7-39).** The chase round returned 2,888
candidates of which 1,859 were never rendered; those 1,859 carry no disposition and, because unique-study
deduplication of uninspected candidates is not available, they are *not* folded into any equation above. Every
equation therefore holds over the rendered, deduplicated set, and the uninspected remainder is reported
separately as the recorded limit it is (§1.3). No count hidden by an API, an inaccessible page, a result cap or
unavailable pagination is estimated anywhere in this document (R-7-32).

### 1.9 Query budget and screening-depth disclosure

**Distinct-query ceiling** (§4.2 `query_budget`, operational resource limit only — never a measure of
evidentiary completeness):

| Subtopic | Ceiling | Composition | Executed distinct coverage queries | Narrowed used | Contingency used | Coverage cells `met` (of cells executed) |
|---|---:|---|---:|---:|---:|---|
| Arrival direction map (DoA) | 13 | 9 mandatory (one per applicable source) + 2 narrowed + 2 contingency | 8 | 0 | 0 | 8 of 8 `met` |
| Wi-Fi Sensing | 14 | 10 mandatory (one per applicable source) + 2 narrowed + 2 contingency | 9 | 0 | 0 | 9 of 9 `met` |
| **Total** | **27** | | **17** | **0** | **0** | **17 of 17 `met`** |

Each subtopic's mandatory coverage was met with one fewer executed query than planned because Semantic
Scholar's cell ran on the declared substitute Crossref (§1.4); no mandatory coverage cell was left
unexecuted, no narrowed query and no contingency query was used (both pre-authorized narrowed queries and
both pre-authorized contingency queries of each subtopic went unused), and no extension of the ceiling was
proposed or approved. The 20 chase records in §1.7 are §4.6 citation-chase records and are not
distinct scope queries, so they consume no part of this ceiling.

**`per_query_stop`** (R-7-17): approved value **20**, applied with reset-on-yield to every query and every
required chase seed, unraised (raising it would need §4.5 approval; it was not raised).

- Coverage queries stopped with `no_yield_limit`: **0 of 17**. Recorded coverage stops: 16
  `page_depth_reached`, 1 `not_observable_depth_bound`.
- Chase records stopped with `no_yield_limit`: **15 of 20**; the remaining five are 2 `page_depth_reached`,
  2 `source_exhausted` and 1 `failed_bounded_retry`. At the finer granularity of seed-direction lists, the
  state's gate narrative records 17 `no_yield_limit` stops over the 40 lists.
- Observed screened hits: **223** across the 17 coverage queries and **858** across the 20 chase records.
  Observably returned but unscreened hits: **7** for coverage (all from the IEEE-SA 802.11bf query) and
  **1,859** for the chase.

**Unobservable counters** (R-7-18): no source was declared `none`, so no source "carries no counter" by
declaration. The seven sources declared `partial` (IEEE Xplore, MDPI, Springer Nature, Wiley/IET, ACM DL,
ITU-R, IEEE-SA 802.11bf) expose records but no ordered result list and no total; for those queries the
screened count is the number of results the returned page exposed, the observable unscreened count is what the
page showed beyond the screened set, and the stop is `page_depth_reached` (or `not_observable_depth_bound`
for the standards page). They are not estimated, and no `source_exhausted`, zero-yield or absence-of-evidence
claim is derived from them (R-4.2-07, R-7-32). Where a `partial` source did expose further returned records,
those are the observably unscreened counts above; where it did not, the cell is left as recorded rather than
filled. No approved extension was requested for any source, and none is claimed.

**Stop basis for each subtopic** (R-7-23): both subtopics met their coverage; neither reached its ceiling and
neither exhausted it. The state records no heuristic-saturation stop and no `stop_not_certifiable
(unobservable)` decision for either subtopic, which is the missing record carried as the effort obligation
OBL-04 in §1.2. No budget stop is claimed, and no stop of any kind in this run supports a claim of exhaustive or
scientifically adequate retrieval (R-7-24).

### 1.10 Unresolved-eligibility disclosure

Approved tolerance `bounded_limits.max_fraction = 0.10`, an **operational** ceiling (not an evidentiary one):
exceeding it is a protocol-execution fact, and meeting it certifies neither evidence quality nor scientific
reliability (R-7-20, R-3.1-18).

- Observed numerator: **19** unique unresolved studies.
- Denominator: **1,075** unique studies screened at title/abstract (state-derived).
- Ratio: **19 / 1,075 = 0.017674** (0.0177 displayed), computed with no rounding before comparison.
- Compared with 0.10: **inside the bound**; the bound was not exceeded and the tolerance was not amended.
- The denominator is not `undefined` (it is 1,075) and the ratio is not `undefined_by_environment` (every
  applicable source exposes a countable pool; §1.8).

What the 19 are, and what they are not. Each is a unique study whose eligibility condition 4 ("directly
addresses the approved question within the approved scope") could not be established, because no abstract was
retrievable and no exclusion clause applies to it; each keeps a stable ID, a resolution record under
`resolution/`, and a grounded potential-impact tag. They are neither included nor excluded, contribute to no
count of included evidence, and appear in no tree leaf (I2, R-7-22).

| Impact tag | IDs (short titles in the resolution records) | Affected subtopic |
|---|---|---|
| `potentially consequential` (16) | S1-031 (real-valued 2-D DoA via sparse representation), S1-035 (modified PUMA/EPUMA for coherent sources), S1-044 (DoA of coherent sources with leaky-wave antennas), S1-087 (robust DoA tracking for ISAC massive MIMO-OFDM), S1-095 (intelligent ISAC survey), S1-096 (resolution-aware beam scanning), S1-101 (subspace-leakage-reduced sparse Fibonacci-like planar array), S2-003 (Wi-Fi CSI sensing applications), S2-026 (physical activity monitoring with Wi-Fi), S2-038 (EnSta-Fi ensemble HAR), S2-063 (Wi-Fi sensing concepts, principles, deployment), S2-068 (EfficientFi CSI compression and sensing), S2-069 (ViT CSI-HAR), S2-094 (CSI HAR framework), S2-101 (CSI-based object detection), S2-105 (IEEE 802.11bf standards page) | seven on the DoA branch, nine on the Wi-Fi branch |
| `not_shown consequential` (2) | S1-036 (small-footprint neural networks for acoustic DoA), S1-039 (DoA by asymmetric amplitude interpolation) | DoA branch |
| `indeterminate` (1) | S2-081 (survey of Wi-Fi and acoustic sensing) | Wi-Fi branch |

Attempted resolution, at a high level (full histories stay in the working state, R-7-21): for every record
still unresolved, the arXiv API `id_list`, `api.crossref.org/works/<doi>` and
`api.openalex.org/works/doi:<doi>` were tried according to the identifier the record carried, with Crossref
bibliographic title search where it carried none, one bounded retry per route with a three-second pause. The
outcome is recorded per record; the residue is the set for which no route returned an abstract.

Affected claims are qualified rather than repaired. Conclusions about `Sparse recovery and gridless
atomic-norm estimation`, `Detection-theoretic target counting and multi-source localisation`, the
`802.11bf standardisation, BFI and WLAN-sensing protocol design` leaf and cross-domain Wi-Fi adaptation would
need re-checking if the potentially consequential records resolve inwards; §3 states the qualification at each
affected node. Neither the ratio nor any threshold in this section is presented as proof of trustworthy,
comprehensive or complete evidence.

### 1.11 Final check (§7 R-7-41 … R-7-71)

Each item is stated with its outcome and the evidence used. `[V]` items are consistency/validity items; a
failed `[V]` item would mean `state_valid = false`. `[C]` items are coverage/effort items; a failed `[C]`
item that is an effort obligation means `PROTOCOL_PARTIAL` and must appear in §1.2.

| Item | Kind | Outcome | Evidence |
|---|---|---|---|
| R-7-42 status, mode, medium and scope line match gates, coverage and validator report; bounded retries did not silently change sources or access | `[V]` | **pass** | §1.1; validator C13, C14, C15, C16, C17 and C18 (`derived=PROTOCOL_PARTIAL recorded=PROTOCOL_PARTIAL`, `state_valid recorded=True derived=True`, `delivery: permitted -- state valid, G5 passed and the completion status agrees`) — C13/C14 for G2 and G3, C15 for G4, C16 for G5, C17 for the status and C18 for state validity; 17 of 17 coverage cells `met`; the validator ran on this final state and reported C01–C18, which is the `machine` mode of R-3.1-55, and §1.1 quotes the state's own `machine` scope line verbatim. The Semantic Scholar substitution is disclosed in §1.4 and needed no §4.5 approval because the substitute is declared in the approved protocol. |
| R-7-43 invariants I1–I6 hold | `[V]` | **pass** | I1: scope, subtopics, method families, window and ceilings are the frozen G0 values (§1.4), no amendment; I2: 19 unresolved records are neither included nor excluded (§1.10); I3: 346 inclusions rest on eligibility clauses, appraisal was derived afterwards and 44 not-drawn studies are excluded from the tree for a missing E design, never for a weak appraisal (§2); I4: publication type and peer-review status are separate columns (§5); I5: every substantive claim cites an included study and every paper carries an access status; I6: status, unmet obligations and recorded limits say how the evidence was gathered (§1.2, §1.3). |
| R-7-44 profile, source minima, waivers and binding diversity rule agree with G0; no profile change bypassed §4.5 | `[V]` | **pass** | §1.4 (profile `extended`, minima met: 2 class-I, 6 class-P across ≥2 families, 2 class-G, `waived_classes: []`); §1.5 (diversity: 10 families, IEEE 52.0 % < 60 %); no §4.5 amendment exists. |
| R-7-45 every inclusion has all eligibility clauses positively established; unresolved clauses leave records uncertain; appraisal never modified a disposition | `[V]` | **pass on recorded evidence** | Every one of the 346 included records holds a stage-2 disposition with no pending clause (validator C05/C08: `advanced_to_stage2 = 4 + 19 + 346 + 0`); the 19 records whose condition 4 was not established stay unresolved, not included. The per-clause ledger is working state, not carried by `state.schema.json`; the recorded gate G2 pass and the clause-tagged full-text exclusions (`not_question` 4) are the observable evidence. Appraisal labels live in `delta/` and post-date every disposition; no `Inadequate` label exists, so no appraisal label could have produced an exclusion. |
| R-7-46 every executed/reused distinct query appears with ID, exact string, subtopic, date, source, route; per-query counters follow declared observability | `[C]` | **pass** | §1.7 table: 37 rows, every identity field populated, strings verbatim from `state.json`; no `retry` submission is recorded, so the retry-binding condition is vacuous; counters present for all 37 rows at the declared level (3 `ordered_counts`, 7 `partial`), and the `partial` rows record page depth reached rather than an invented total. |
| R-7-47 assurance declarations distinguish actual checking from model judgement and never equate a status with factual certification | `[V]` | **pass** | §1.1.1: `structural_verification: machine` (validator, C01–C18) separate from `source_claim_check: not_independently_checked` and `scientific_interpretation_check: not_independently_checked`; §1.1 states that `PROTOCOL_PARTIAL` implies no factual certification and that the validator and the model are not independent reviewers. |
| R-7-48 planned sources cover each §4.1 class or record a waiver; publisher-family distribution tabulated; every chase record carries its seed ID and recorded trigger decisions | `[V]` | **pass** | §1.5 (10 executed sources: I 2, P 6, G 2; no waiver; Semantic Scholar's absent cell disclosed), §1.5 publisher-family tabulation with its derivation stated (DOI-prefix grouping over `bib/meta.tsv`, the rule and the count per family, reproduced by `build/stats.json`), §1.6 trigger decisions per subtopic, §1.7.1 chase routes with seed IDs. |
| R-7-49 every coverage requirement met and every subtopic met coverage **and** a qualifying stop; budget/unobservable stops are bounded items; no contingency beyond two; uncovered cells remain effort obligations | `[C]` | **fail — effort obligation OBL-04** | Coverage: 17 of 17 cells `met`, G1 recorded passed. Stop: neither subtopic carries a recorded saturation stop, a budget stop, or a `stop_not_certifiable (unobservable)` decision (§1.9). The missing stop record is the effort obligation **OBL-04** in §1.2 (state `kind: effort`, rules R-4.2-26 and R-7-49), and `PROTOCOL_PARTIAL` follows. Zero contingency queries were used, so no unapproved contingency exists. |
| R-7-50 query list matches actual strings, sources, dates, routes and order; `per_query_stop` applied with reset-on-yield; counters recorded where observable and `not observable` where not; true stop reasons; no completeness inferred from a limit; no unscreened hits excluded | `[V]` | **pass on recorded evidence** | §1.7 (37 rows in state order), §1.9 (per_query_stop 20, reset-on-yield, 0 coverage and 15 chase `no_yield_limit` stops, 858 screened / 1,859 obs. unscreened on chase), §1.8 unit limitation; the 1,859 unscreened carry no disposition and are never counted as exclusions. No increase of `per_query_stop` is recorded. |
| R-7-51 reused queries carry original string/source/date/route and are listed | `[V]` | **pass (not applicable in substance)** | `reuse_list: []` and protocol.md §12: this run started from empty, so no query is reused and no reuse can be mislabelled. |
| R-7-52 Protocol separates Unmet obligations from Recorded limits and the status agrees with the kinds listed | `[V]` | **pass** | §1.2 (four obligations — OBL-01 and OBL-03 `kind: bounded`, OBL-02 and OBL-04 `kind: effort`) and §1.3 (limits, no status effect) are separate lists; §1.2 concludes that `PROTOCOL_PARTIAL` follows from the two open effort obligations, not from a bounded item, and validator C17 classifies exactly that (`effort obligations=2, open bounded items=2, exceeded=0`). |
| R-7-53 unresolved studies have ID, pending clause, missing/conflicting evidence, documented attempts and grounded impact tag; ratio recalculated without premature rounding; consequential cases disclosed and claims qualified | `[V]` | **pass**, one denominator disclosure | §1.10: 19 IDs, condition 4 as the undecided clause, no retrievable abstract as the missing evidence, the three-route plus bounded-retry attempt history, 16/2/1 impact tags, ratio `19/1,075 = 0.017674` recomputed from final state counts, tolerance unamended, and the affected leaves named. `obligations[OBL-01]` still narrates a pre-audit denominator of 1,079 (§1.3); no rounding is applied before comparison and the comparison is inside the bound at either denominator. |
| R-7-54 worklist ≤ 12 lines; every term occurs in an included paper's title, abstract or table row; no past query string, count or exclusion; proposals left to §4.5 approval | `[V]` | **pass** | §4: 12 lines, and the section states the count itself (four headings, seven bullets and the closing proposal line; the terms bullet carries seven terms, against a cap of 8); each "term to try" occurs in included titles or DELTA table rows (verified by exact substring match over `bib/meta.tsv` titles and `delta/` D/E/L/T/A/limitations text); no digit, count, query string or exclusion appears in the worklist; the section opens with the proposal-only statement. |
| R-7-55 every citation resolves to a BibTeX entry | `[V]` | **pass** | §6 holds 346 entries keyed by study ID. Every tree citation is the short form `[Author Year][E]{<design>}` (R-5.3-13) and every narrative citation is `[Author, Year]` (R-6-01); both are built from `bib/meta.tsv` by `build/citation_form.py`, so each short form maps to exactly one study ID and therefore to exactly one BibTeX key, and the keys stay the study ids (R-7-08). Two studies are cited by study ID instead — S2-609 (no retrieved author list) and S2-300 (a single unparseable author token) — and §2's tree note says so. Mechanical check `build/check.py`: every citation resolves to exactly one key, 0 unresolved. |
| R-7-56 SI-01 input assertions, hashes, evaluator provenance, nonempty rationales; qualified claims stay qualified | `[V]` | **pass (not applicable)** | `semantic_assessment: not_run`; SI-01 was not used (§1.1.1), so no claim assessment exists that could be silently used, and no model assessment can overwrite a human attestation. |
| R-7-57 every DELTA field of every included paper has a value or an explicit `Not reported`/`Not accessed`/`Not applicable`; three non-exclusionary E–T–A judgements with grounded rationales | `[V]` | **pass** | §5: 346 rows × (D, E, L, T, A, limitations) all populated from `delta/`; 3 × 346 = 1,038 appraisal judgements, labels Adequate 424, Limited 217, Not accessed 383, Not reported 13, Not applicable 1, `Inadequate` 0. Rationales are the DELTA record's own grounded rationale, shortened to its first sentence; the full rationale and locator stay in `delta/`. |
| R-7-58 every included paper appears in ≥1 leaf or in the not-drawn note, tagged `[E]` by tier precedence | `[V]` | **pass** | §2 draws 302 `[E]` citations over 44 leaves and lists the other 44 in the not-drawn note; 302 + 44 = 346. |
| R-7-59 every category and leaf without an `[E]` citation carries exactly one marker | `[V]` | **pass (vacuously)** | 7 level-2 categories and 44 leaves all carry `[E]`; `build/check.py` counts 0 nodes without `[E]` and 0 markers in the tree block, so no marker choice arises. |
| R-7-60 if `max_papers` bounds, no placement or unselected eligible record appears in the output | `[V]` | **pass (not binding)** | `max_papers: null`; `cap_not_selected = 0`; no placement record is reproduced anywhere in this document — the tree is a rendering only. |
| R-7-61 every `[E]` citation carries an evidence-design annotation, none carries an unknown or not-applicable token, and the not-drawn note holds exactly the papers whose E field is `Not reported`, `Not accessed` or `Not applicable` | `[V]` | **pass**, with the note's grouping stated | §2: 302 `[E]` citations, each with one annotation from {analytic, sim, testbed, field, mixed} or a `+` join (200 testbed, 44 sim, 22 analytic+sim, 8 analytic, 8 analytic+testbed, 7 field, 5 sim+testbed, 3 analytic+sim+testbed, 2 testbed+field, 1 analytic+field, 1 sim+field, 1 mixed); no unknown and no not-applicable design token. The not-drawn note holds exactly the 44 studies carrying no annotatable design, and it groups them by the *reason* a study is not drawn rather than by an E-field token, which §2 states plainly: 26 whose E field is survey, tutorial, standards-overview or systematic-review prose with no design to annotate, 4 whose E field is `Not reported`, 14 whose E field is `Not accessed` — 26 + 4 + 14 = 44, matching `tree/placements.tsv`. |
| R-7-62 every `[X]` citation comes from a permitted source and each branch is within `context_per_branch` | `[V]` | **pass (vacuously)** | No `[X]`, `[A]` or `[G]` citation is drawn (302 `[E]` and nothing else), and §2 states why: no verified non-included work exists in state to admit. `context_per_branch` 3 is therefore unused, not exceeded. |
| R-7-63 every work in any tier has a recorded retraction result and no `retracted` work appears | `[V]` | **pass**, with disclosure | All 302 drawn works are included studies with a recorded retraction status: 312 of the 346 included studies are `clear` and 34 are `unchecked`. The drawn 302 include 33 of those 34; the exception is S2-015, which is `unchecked` and is not drawn because its E field carries no design to annotate (§2). `unchecked` is a recorded result under R-4.3-08; none is `retracted`, and no work recorded `retracted` appears in any tier. |
| R-7-64 no work covered by a `hide` exclusion appears anywhere in the output | `[V]` | **pass** | The protocol declares no exclusions (§4 of `protocol.md`: "None declared"), so no `hide` exclusion covers any work; the four full-text exclusions are off-question works and appear nowhere in this document. |
| R-7-65 the level-1 nodes match the approved subtopics exactly | `[V]` | **pass** | §2 level-1 nodes: "Arrival direction map (DoA)" and "Wi-Fi Sensing", verbatim from `run.protocol.scope.subtopics`, in the user's order; the tree is rooted at the review topic. |
| R-7-66 publication type and peer-review status are separate columns in the paper table | `[V]` | **pass** | §5 column set: `Publication type` (journal article / conference paper / preprint) and `Peer-review status` (Refereed (journal) / Refereed (conference) / Not refereed (preprint at accessed version)). |
| R-7-67 chasing modes, per-subtopic trigger evidence, seed feasibility and required execution outcomes follow §4.6; `not triggered`/`off` generate no obligation; incomplete required chasing is classified | `[V]` | **pass** | §1.6: mode `conditional`; both subtopics triggered on recorded terminology fragmentation with the seed lists; 19 seeds feasible and executed with one backward and one forward list each; the twentieth (S1-001) has an unreadable list and is classified as the bounded item OBL-03 (§3.1(c)), not as zero yield. |
| R-7-68 working-state counts cover the §7 minimum schema and satisfy every applicable equation, except `undefined_by_environment` counts | `[V]` | **pass** | §1.8: all thirteen §7 minimum quantities present, five equations plus the exclusivity check all hold, validator C02–C09 pass, C10 not applicable; no count is `undefined_by_environment` and none is `unknown`. |
| R-7-69 screening followed §4.4: calibration preceded yield-counting, exclusions are clause-grounded, uncertain records were not forced into exclusions, no appraisal decided a disposition, amendments were approved | `[V]` | **pass on recorded evidence**, one clause unverifiable from state | Every one of the 706 stage-1 exclusions and 4 full-text exclusions carries a named clause (§1.8); the 19 uncertain records stayed unresolved rather than being excluded (§1.10); appraisal follows disposition and produced no exclusion (§1.2, §5); no rule amendment exists (§1.4). The state carries no separate calibration entry and the validator does not check that condition (R-3.1-67 leaves it to recomputation); the recorded G1/G2 passes are the available evidence, and this document does not claim a calibration log it cannot show. |
| R-7-70 when the mode is `manual`, a one-line recomputation-log statement in the required form | `[V]` | **not applicable** | Mode is `machine` (R-3.1-55), so no manual recomputation line is required or offered; the state's `machine` mode and its fifteen-entry `manual_recomputation_log` are disclosed in §1.3, and no manual check is claimed for this delivery. |
| R-7-71 when the mode is `manual`, the named log exists, covers G0–G5 and every §7 equation, and agrees with the status | `[V]` | **not applicable** | Same reason: mode is `machine`. The retained log covers G0, G1, G2, the §7 equations at interim states, the chase round, the duplicate audits and the gate recording, and it agrees with the delivered status; it is a model recomputation rather than an independent check, and it is not used to support any claim here. |

Net result over the 30 items: **27 pass** — five of them (R-7-42, R-7-45, R-7-50, R-7-63, R-7-69) on recorded
evidence with the caveat each row states, four (R-7-51, R-7-59, R-7-60, R-7-62) vacuously or as not
applicable in substance, and R-7-53 with a denominator disclosure — **2 are not applicable** (R-7-70,
R-7-71, because the mode is `machine`), and **1 `[C]` item fails: R-7-49**, because neither subtopic carries a
recorded saturation, budget or unobservable stop. That failure is the effort obligation **OBL-04** in §1.2, it
makes the status `PROTOCOL_PARTIAL`, and it does not by itself make the state inconsistent
(validator C18 `state_valid: True`). No `[V]` item failed.
