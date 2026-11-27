# Input-gated evidence — run `isac-wifi-sensing-2026`

| Field | Value |
|---|---|
| Review question | How do ISAC systems estimate or map directions of arrival with array processing, and how does Wi-Fi CSI-based sensing report what it senses, in the literature published 2022–2026? |
| Level-1 branches (approved subtopics) | Arrival direction map (DoA); Wi-Fi Sensing |
| Approved method families | ISAC signal, waveform and beamforming design; Array processing and angle estimation; Wi-Fi CSI-based sensing and 802.11bf standardisation; Learning-based sensing pipelines and spatial field maps |
| Publication window | 2022–2026 inclusive |
| Execution profile | `extended`, `taxonomy_mode: landscape`, `citation_chasing: conditional` |
| Search dates | 2026-11-17 (coverage queries) and 2026-11-18 (citation-chase round) |
| Completion status | `PROTOCOL_PARTIAL` (§1.1) |
| Verification mode / state medium | `machine` / `file` (§1.1) |
| Included studies | 346 (§1.8, §5) |
| Executed distinct queries | 37: 17 coverage queries and 20 citation-chase records (§1.7) |

This is the single deliverable of the run and the whole review. It has six numbered sections, in this order:

1. **Protocol** — completion status, scope line and assurance fields; unmet obligations and recorded limits;
   profile, sources and publisher families; citation chasing; the 37-query provenance table; the aggregate
   screening summary and observed-count equations; query-budget, screening-depth and unresolved-eligibility
   disclosure; the §7 final check.
2. **Taxonomy tree** — the landscape tree drawn from the included evidence, with its tiers, design
   annotations and not-drawn note.
3. **Literature review** — context, one section per level-1 branch with one subsection per method family, then
   cross-cutting findings, open challenges and conclusion.
4. **Next-search worklist** — proposals only, awaiting approval.
5. **Paper table** — one row per included study, with its appraisal vector and access status.
6. **BibTeX** — every cited work, keyed by study ID.

How to read it: every citation is an included study, in the author–year short form its section requires —
`[Author Year]` in the tree (§2, R-5.3-13) and `[Author, Year]` in the narrative (§3, R-6-01). Each short form
is built from the authors in `bib/meta.tsv` and maps one-to-one to a DELTA record and to the BibTeX key, which
is the study ID (§2, §6); two studies with no usable author are cited by study ID, and §2's tree note says
which they are and why. The status `PROTOCOL_PARTIAL` means that one or more effort obligations of the approved
protocol remain open (§1.2); it does not mean that the search was exhaustive, and it says nothing about whether
the findings are correct. Nothing in this document certifies factual or interpretive accuracy: one model
performed retrieval, screening, extraction and synthesis, and no independent reviewer checked it (§1.1.1).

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

| Query ID | Exact query string | Subtopic | Source | Date | Route | Observed screened | Observable unscreened | Stop reason |
|---|---|---|---|---|---|---|---|---|
| Q-S1-OA | ISAC direction of arrival estimation | Arrival direction map (DoA) | OpenAlex | 2026-11-17 | `direct` | 25 | 0 | `page_depth_reached` |
| Q-S1-CR | ISAC direction of arrival estimation | Arrival direction map (DoA) | Crossref | 2026-11-17 | `direct` | 22 | 0 | `page_depth_reached` |
| Q-S1-AX | all:"integrated sensing and communication" AND all:"direction of arrival" | Arrival direction map (DoA) | arXiv | 2026-11-17 | `direct` | 22 | 0 | `page_depth_reached` |
| Q-S2-OA | Wi-Fi sensing channel state information CSI | Wi-Fi Sensing | OpenAlex | 2026-11-17 | `direct` | 25 | 0 | `page_depth_reached` |
| Q-S2-CR | Wi-Fi sensing channel state information CSI | Wi-Fi Sensing | Crossref | 2026-11-17 | `direct` | 18 | 0 | `page_depth_reached` |
| Q-S2-AX | all:"Wi-Fi sensing" AND all:"channel state information" | Wi-Fi Sensing | arXiv | 2026-11-17 | `direct` | 16 | 0 | `page_depth_reached` |
| Q-S2-ACM | Wi-Fi sensing channel state information CSI | Wi-Fi Sensing | ACM Digital Library | 2026-11-17 | `web_search` | 7 | 0 | `page_depth_reached` |
| Q-S1-IEEE | ISAC direction of arrival estimation | Arrival direction map (DoA) | IEEE Xplore | 2026-11-17 | `web_search` | 7 | 0 | `page_depth_reached` |
| Q-S2-IEEE | Wi-Fi sensing channel state information CSI | Wi-Fi Sensing | IEEE Xplore | 2026-11-17 | `web_search` | 10 | 0 | `page_depth_reached` |
| Q-S2-IEEE-SA | IEEE 802.11bf WLAN sensing amendment | Wi-Fi Sensing | IEEE-SA 802.11bf | 2026-11-17 | `web_search` | 7 | 7 | `not_observable_depth_bound` |
| Q-S1-ITU | ITU-R IMT-2030 integrated sensing and communication framework | Arrival direction map (DoA) | ITU-R (IMT-2030 / M.2160) | 2026-11-17 | `web_search` | 6 | 0 | `page_depth_reached` |
| Q-S1-MDPI | ISAC direction of arrival estimation | Arrival direction map (DoA) | MDPI (Sensors) | 2026-11-17 | `web_search` | 10 | 0 | `page_depth_reached` |
| Q-S2-MDPI | Wi-Fi sensing channel state information CSI | Wi-Fi Sensing | MDPI (Sensors) | 2026-11-17 | `web_search` | 9 | 0 | `page_depth_reached` |
| Q-S1-SPR | ISAC direction of arrival estimation | Arrival direction map (DoA) | Springer Nature | 2026-11-17 | `web_search` | 10 | 0 | `page_depth_reached` |
| Q-S2-SPR | Wi-Fi sensing channel state information CSI | Wi-Fi Sensing | Springer Nature | 2026-11-17 | `web_search` | 9 | 0 | `page_depth_reached` |
| Q-S1-WIL | ISAC direction of arrival estimation | Arrival direction map (DoA) | Wiley/IET | 2026-11-17 | `web_search` | 10 | 0 | `page_depth_reached` |
| Q-S2-WIL | Wi-Fi sensing channel state information CSI | Wi-Fi Sensing | Wiley/IET | 2026-11-17 | `web_search` | 10 | 0 | `page_depth_reached` |
| C-S1-071-01 | citation chase of seed S1-071 (survey_review): backward via OpenAlex referenced_works for work id w7118167289 and forward via OpenAlex cites:w7118167289 restricted to 2022-01-01..2026-12-31; 255 candidates returned across the two lists, 70 screened in source-returned order under per_query_stop=20, 0 duplicate hits merged, 4 new studies included, 66 new stage-1 exclusions, 185 observably returned but unscreened | Arrival direction map (DoA) | OpenAlex | 2026-11-18 | `citation_chase` | 70 | 185 | `no_yield_limit` |
| C-S1-073-01 | citation chase of seed S1-073 (survey_review): backward via OpenAlex referenced_works for work id w4411867038 and forward via OpenAlex cites:w4411867038 restricted to 2022-01-01..2026-12-31; 313 candidates returned across the two lists, 40 screened in source-returned order under per_query_stop=20, 0 duplicate hits merged, 0 new studies included, 40 new stage-1 exclusions, 273 observably returned but unscreened | Arrival direction map (DoA) | OpenAlex | 2026-11-18 | `citation_chase` | 40 | 273 | `no_yield_limit` |
| C-S1-079-01 | citation chase of seed S1-079 (survey_review): backward via OpenAlex referenced_works for work id w4402430409 and forward via OpenAlex cites:w4402430409 restricted to 2022-01-01..2026-12-31; 137 candidates returned across the two lists, 40 screened in source-returned order under per_query_stop=20, 1 duplicate hits merged, 0 new studies included, 40 new stage-1 exclusions, 96 observably returned but unscreened | Arrival direction map (DoA) | OpenAlex | 2026-11-18 | `citation_chase` | 40 | 96 | `no_yield_limit` |
| C-S1-001-01 | citation chase of seed S1-001 (other_included): backward via OpenAlex referenced_works for work id w4409295271 and forward via OpenAlex cites:w4409295271 restricted to 2022-01-01..2026-12-31; 0 candidates returned across the two lists, 0 screened in source-returned order under per_query_stop=20, 0 duplicate hits merged, 0 new studies included, 0 new stage-1 exclusions, 0 observably returned but unscreened | Arrival direction map (DoA) | OpenAlex | 2026-11-18 | `citation_chase` | 0 | 0 | `failed_bounded_retry` |
| C-S1-002-01 | citation chase of seed S1-002 (other_included): backward via OpenAlex referenced_works for work id w4405599470 and forward via OpenAlex cites:w4405599470 restricted to 2022-01-01..2026-12-31; 80 candidates returned across the two lists, 56 screened in source-returned order under per_query_stop=20, 4 duplicate hits merged, 12 new studies included, 44 new stage-1 exclusions, 20 observably returned but unscreened | Arrival direction map (DoA) | OpenAlex | 2026-11-18 | `citation_chase` | 56 | 20 | `no_yield_limit` |
| C-S1-003-01 | citation chase of seed S1-003 (other_included): backward via OpenAlex referenced_works for work id w4407458096 and forward via OpenAlex cites:w4407458096 restricted to 2022-01-01..2026-12-31; 56 candidates returned across the two lists, 33 screened in source-returned order under per_query_stop=20, 6 duplicate hits merged, 2 new studies included, 31 new stage-1 exclusions, 17 observably returned but unscreened | Arrival direction map (DoA) | OpenAlex | 2026-11-18 | `citation_chase` | 33 | 17 | `no_yield_limit` |
| C-S2-005-01 | citation chase of seed S2-005 (survey_review): backward via OpenAlex referenced_works for work id w4387881043 and forward via OpenAlex cites:w4387881043 restricted to 2022-01-01..2026-12-31; 42 candidates returned across the two lists, 25 screened in source-returned order under per_query_stop=20, 3 duplicate hits merged, 0 new studies included, 25 new stage-1 exclusions, 14 observably returned but unscreened | Wi-Fi Sensing | OpenAlex | 2026-11-18 | `citation_chase` | 25 | 14 | `no_yield_limit` |
| C-S2-008-01 | citation chase of seed S2-008 (survey_review): backward via OpenAlex referenced_works for work id w7125819197 and forward via OpenAlex cites:w7125819197 restricted to 2022-01-01..2026-12-31; 155 candidates returned across the two lists, 36 screened in source-returned order under per_query_stop=20, 4 duplicate hits merged, 13 new studies included, 23 new stage-1 exclusions, 115 observably returned but unscreened | Wi-Fi Sensing | OpenAlex | 2026-11-18 | `citation_chase` | 36 | 115 | `no_yield_limit` |
| C-S2-040-01 | citation chase of seed S2-040 (survey_review): backward via OpenAlex referenced_works for work id w7214007421 and forward via OpenAlex cites:w7214007421 restricted to 2022-01-01..2026-12-31; 118 candidates returned across the two lists, 43 screened in source-returned order under per_query_stop=20, 7 duplicate hits merged, 9 new studies included, 34 new stage-1 exclusions, 68 observably returned but unscreened | Wi-Fi Sensing | OpenAlex | 2026-11-18 | `citation_chase` | 43 | 68 | `page_depth_reached` |
| C-S2-044-01 | citation chase of seed S2-044 (survey_review): backward via OpenAlex referenced_works for work id w4412030422 and forward via OpenAlex cites:w4412030422 restricted to 2022-01-01..2026-12-31; 163 candidates returned across the two lists, 47 screened in source-returned order under per_query_stop=20, 12 duplicate hits merged, 17 new studies included, 30 new stage-1 exclusions, 104 observably returned but unscreened | Wi-Fi Sensing | OpenAlex | 2026-11-18 | `citation_chase` | 47 | 104 | `no_yield_limit` |
| C-S2-062-01 | citation chase of seed S2-062 (survey_review): backward via OpenAlex referenced_works for work id w7125581406 and forward via OpenAlex cites:w7125581406 restricted to 2022-01-01..2026-12-31; 170 candidates returned across the two lists, 36 screened in source-returned order under per_query_stop=20, 8 duplicate hits merged, 10 new studies included, 26 new stage-1 exclusions, 126 observably returned but unscreened | Wi-Fi Sensing | OpenAlex | 2026-11-18 | `citation_chase` | 36 | 126 | `no_yield_limit` |
| C-S2-074-01 | citation chase of seed S2-074 (survey_review): backward via OpenAlex referenced_works for work id w7125611696 and forward via OpenAlex cites:w7125611696 restricted to 2022-01-01..2026-12-31; 161 candidates returned across the two lists, 29 screened in source-returned order under per_query_stop=20, 7 duplicate hits merged, 6 new studies included, 23 new stage-1 exclusions, 125 observably returned but unscreened | Wi-Fi Sensing | OpenAlex | 2026-11-18 | `citation_chase` | 29 | 125 | `no_yield_limit` |
| C-S2-079-01 | citation chase of seed S2-079 (survey_review): backward via OpenAlex referenced_works for work id w4400369674 and forward via OpenAlex cites:w4400369674 restricted to 2022-01-01..2026-12-31; 120 candidates returned across the two lists, 47 screened in source-returned order under per_query_stop=20, 12 duplicate hits merged, 11 new studies included, 36 new stage-1 exclusions, 61 observably returned but unscreened | Wi-Fi Sensing | OpenAlex | 2026-11-18 | `citation_chase` | 47 | 61 | `no_yield_limit` |
| C-S2-098-01 | citation chase of seed S2-098 (survey_review): backward via OpenAlex referenced_works for work id w4307922140 and forward via OpenAlex cites:w4307922140 restricted to 2022-01-01..2026-12-31; 344 candidates returned across the two lists, 62 screened in source-returned order under per_query_stop=20, 16 duplicate hits merged, 30 new studies included, 32 new stage-1 exclusions, 266 observably returned but unscreened | Wi-Fi Sensing | OpenAlex | 2026-11-18 | `citation_chase` | 62 | 266 | `no_yield_limit` |
| C-S2-102-01 | citation chase of seed S2-102 (survey_review): backward via OpenAlex referenced_works for work id w7155017008 and forward via OpenAlex cites:w7155017008 restricted to 2022-01-01..2026-12-31; 42 candidates returned across the two lists, 37 screened in source-returned order under per_query_stop=20, 5 duplicate hits merged, 16 new studies included, 21 new stage-1 exclusions, 0 observably returned but unscreened | Wi-Fi Sensing | OpenAlex | 2026-11-18 | `citation_chase` | 37 | 0 | `source_exhausted` |
| C-S2-103-01 | citation chase of seed S2-103 (survey_review): backward via OpenAlex referenced_works for work id w4399311113 and forward via OpenAlex cites:w4399311113 restricted to 2022-01-01..2026-12-31; 270 candidates returned across the two lists, 65 screened in source-returned order under per_query_stop=20, 14 duplicate hits merged, 17 new studies included, 48 new stage-1 exclusions, 191 observably returned but unscreened | Wi-Fi Sensing | OpenAlex | 2026-11-18 | `citation_chase` | 65 | 191 | `no_yield_limit` |
| C-S2-071-01 | citation chase of seed S2-071 (survey_review): backward via OpenAlex referenced_works for work id w4404279374 and forward via OpenAlex cites:w4404279374 restricted to 2022-01-01..2026-12-31; 147 candidates returned across the two lists, 39 screened in source-returned order under per_query_stop=20, 17 duplicate hits merged, 8 new studies included, 31 new stage-1 exclusions, 91 observably returned but unscreened | Wi-Fi Sensing | OpenAlex | 2026-11-18 | `citation_chase` | 39 | 91 | `no_yield_limit` |
| C-S2-001-01 | citation chase of seed S2-001 (other_included): backward via OpenAlex referenced_works for work id w4402230073 and forward via OpenAlex cites:w4402230073 restricted to 2022-01-01..2026-12-31; 46 candidates returned across the two lists, 32 screened in source-returned order under per_query_stop=20, 14 duplicate hits merged, 9 new studies included, 23 new stage-1 exclusions, 0 observably returned but unscreened | Wi-Fi Sensing | OpenAlex | 2026-11-18 | `citation_chase` | 32 | 0 | `source_exhausted` |
| C-S2-002-01 | citation chase of seed S2-002 (other_included): backward via OpenAlex referenced_works for work id w4366251083 and forward via OpenAlex cites:w4366251083 restricted to 2022-01-01..2026-12-31; 104 candidates returned across the two lists, 55 screened in source-returned order under per_query_stop=20, 32 duplicate hits merged, 26 new studies included, 29 new stage-1 exclusions, 17 observably returned but unscreened | Wi-Fi Sensing | OpenAlex | 2026-11-18 | `citation_chase` | 55 | 17 | `page_depth_reached` |
| C-S2-004-01 | citation chase of seed S2-004 (other_included): backward via OpenAlex referenced_works for work id w4387227683 and forward via OpenAlex cites:w4387227683 restricted to 2022-01-01..2026-12-31; 165 candidates returned across the two lists, 66 screened in source-returned order under per_query_stop=20, 9 duplicate hits merged, 31 new studies included, 35 new stage-1 exclusions, 90 observably returned but unscreened | Wi-Fi Sensing | OpenAlex | 2026-11-18 | `citation_chase` | 66 | 90 | `no_yield_limit` |

Stop-reason vocabulary as recorded: `page_depth_reached` (the source's list or the accessible page ended),
`source_exhausted` (the source reported no further results), `no_yield_limit` (the `per_query_stop` counter
reached 20 consecutive screened results without yield), `failed_bounded_retry` (no list could be read after the
approved bounded retry) and `not_observable_depth_bound` (the declared `partial` level exposes no order or
total, so the depth reached is all that can be recorded). A `no_yield_limit` stop is an operational decision
only: it is not a statement of scientific adequacy, completeness, or that unscreened studies are ineligible
(R-7-19, R-4.2-34). Replaying these queries later may produce different results; this document makes no claim
of external reproducibility (R-7-13, R-1-06).

#### 1.7.1 Citation-chase routes and seeds (R-7-11)

| Chase record | Seed study | Subtopic branch | Source / route | Date | Screened | Observable unscreened | Stop reason |
|---|---|---|---|---|---|---|---|
| C-S1-071-01 | S1-071 | Arrival direction map (DoA) | OpenAlex / `citation_chase` | 2026-11-18 | 70 | 185 | `no_yield_limit` |
| C-S1-073-01 | S1-073 | Arrival direction map (DoA) | OpenAlex / `citation_chase` | 2026-11-18 | 40 | 273 | `no_yield_limit` |
| C-S1-079-01 | S1-079 | Arrival direction map (DoA) | OpenAlex / `citation_chase` | 2026-11-18 | 40 | 96 | `no_yield_limit` |
| C-S1-001-01 | S1-001 | Arrival direction map (DoA) | OpenAlex / `citation_chase` | 2026-11-18 | 0 | 0 | `failed_bounded_retry` |
| C-S1-002-01 | S1-002 | Arrival direction map (DoA) | OpenAlex / `citation_chase` | 2026-11-18 | 56 | 20 | `no_yield_limit` |
| C-S1-003-01 | S1-003 | Arrival direction map (DoA) | OpenAlex / `citation_chase` | 2026-11-18 | 33 | 17 | `no_yield_limit` |
| C-S2-005-01 | S2-005 | Wi-Fi Sensing | OpenAlex / `citation_chase` | 2026-11-18 | 25 | 14 | `no_yield_limit` |
| C-S2-008-01 | S2-008 | Wi-Fi Sensing | OpenAlex / `citation_chase` | 2026-11-18 | 36 | 115 | `no_yield_limit` |
| C-S2-040-01 | S2-040 | Wi-Fi Sensing | OpenAlex / `citation_chase` | 2026-11-18 | 43 | 68 | `page_depth_reached` |
| C-S2-044-01 | S2-044 | Wi-Fi Sensing | OpenAlex / `citation_chase` | 2026-11-18 | 47 | 104 | `no_yield_limit` |
| C-S2-062-01 | S2-062 | Wi-Fi Sensing | OpenAlex / `citation_chase` | 2026-11-18 | 36 | 126 | `no_yield_limit` |
| C-S2-074-01 | S2-074 | Wi-Fi Sensing | OpenAlex / `citation_chase` | 2026-11-18 | 29 | 125 | `no_yield_limit` |
| C-S2-079-01 | S2-079 | Wi-Fi Sensing | OpenAlex / `citation_chase` | 2026-11-18 | 47 | 61 | `no_yield_limit` |
| C-S2-098-01 | S2-098 | Wi-Fi Sensing | OpenAlex / `citation_chase` | 2026-11-18 | 62 | 266 | `no_yield_limit` |
| C-S2-102-01 | S2-102 | Wi-Fi Sensing | OpenAlex / `citation_chase` | 2026-11-18 | 37 | 0 | `source_exhausted` |
| C-S2-103-01 | S2-103 | Wi-Fi Sensing | OpenAlex / `citation_chase` | 2026-11-18 | 65 | 191 | `no_yield_limit` |
| C-S2-071-01 | S2-071 | Wi-Fi Sensing | OpenAlex / `citation_chase` | 2026-11-18 | 39 | 91 | `no_yield_limit` |
| C-S2-001-01 | S2-001 | Wi-Fi Sensing | OpenAlex / `citation_chase` | 2026-11-18 | 32 | 0 | `source_exhausted` |
| C-S2-002-01 | S2-002 | Wi-Fi Sensing | OpenAlex / `citation_chase` | 2026-11-18 | 55 | 17 | `page_depth_reached` |
| C-S2-004-01 | S2-004 | Wi-Fi Sensing | OpenAlex / `citation_chase` | 2026-11-18 | 66 | 90 | `no_yield_limit` |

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

## 2. Taxonomy tree

The tree is this review's main taxonomy view (§5.3). Level 0 is the approved question, level 1 the two
approved subtopics in the user's order, level 2 the approved method families, level 3 the techniques the
included evidence names. Every citation in it is `[E]` (included study); nothing is drawn that was not
inspected. It precedes the narrative so that it orients the reader.

```text
ISAC direction-of-arrival estimation and Wi-Fi CSI sensing, 2022-2026
├── Arrival direction map (DoA)
│   ├── ISAC signal, waveform and beamforming design
│   │   ├── Cramer-Rao-bound-driven joint sensing and communication design [Wang & Mu 2022][E]{analytic+sim}, [Fang 2023][E]{analytic}, [Song 2023][E]{analytic+sim}, [Fodor 2024][E]{analytic}, [Tian 2024][E]{analytic+sim}, [Wang & Zhai 2024][E]{analytic+sim}, [Sams 2025][E]{analytic}, [Liu & Li 2025][E]{analytic+sim}, [Jiang & Zeng 2025][E]{analytic+sim}, [Jeon 2026][E]{analytic+sim}, [Zhang & Dai 2026][E]{analytic+sim}, [Liu & Li 2026][E]{analytic+sim}, [Chen & Lee 2026][E]{analytic}, [Werf 2026][E]{analytic}
│   │   ├── Beamforming, precoding and antenna-selection design [Islam 2022][E]{sim}, [Liu 2023][E]{sim}, [Talha 2023][E]{sim}, [Liu & Li 2024][E]{sim}, [Topal 2024][E]{sim}, [Yang & Qi 2025][E]{sim}, [Junior 2025][E]{sim}, [Wang & Li & Ma 2026][E]{sim}
│   │   ├── RIS- and STARS-enabled angular sensing [Ma 2025][E]{sim+testbed}, [Luo 2025][E]{sim}, [Zhao & Wu 2026][E]{sim}
│   │   └── Waveform and subcarrier-domain design [Cheng 2026][E]{sim}
│   ├── Array processing and angle estimation
│   │   ├── Subspace spectrum estimation (MUSIC lineage) [Asif Haider 2023][E]{sim}, [Huang & Liu 2024][E]{sim}, [Equi 2025][E]{sim}, [Yu 2026][E]{analytic+sim}, [Sheremet 2026][E]{testbed}, [Cao 2026][E]{sim}, [Tharaniya 2025][E]{sim}
│   │   ├── Sparse recovery and gridless atomic-norm estimation [Chen & Chen 2023][E]{sim}, [Zhang & Li 2025][E]{analytic+sim}, [Valiulahi 2025][E]{analytic+sim}, [Duong 2025][E]{sim}, [Chatelier 2026][E]{sim}, [Liu & Chen 2026][E]{analytic+sim}, [Chen & Liu 2026][E]{analytic+sim}
│   │   ├── Sparse Bayesian learning with hierarchical priors [Byregowda 2025][E]{sim}, [Tong 2025][E]{sim}, [Huang & Liu 2026][E]{sim+testbed}, [Gu 2026][E]{sim}, [Wu 2026][E]{sim}, [Hu & Hu 2026][E]{sim}
│   │   ├── Tensor and structured-covariance array models [Jiang & Guan 2025][E]{analytic+sim}
│   │   ├── Virtual-aperture construction from motion and waveform diversity [Lin 2023][E]{sim}, [Su 2025][E]{sim}, [Ueda 2025][E]{sim}, [Zhang & Liu 2026][E]{analytic+sim}, [Zhang & Zhang 2026][E]{sim}, [Fang 2026][E]{analytic+sim}
│   │   ├── Detection-theoretic target counting and multi-source localisation [Soni 2026][E]{sim}, [He & Liu 2026][E]{sim}, [Deng 2026][E]{sim}
│   │   ├── Angular-domain channel-feature clustering [Xu & Xia 2023][E]{sim}
│   │   ├── Measurement instrumentation and phase-coherence engineering [Xhafa 2023][E]{testbed}, [Oliveira 2025][E]{testbed}, [Liu & Sardis 2026][E]{testbed}
│   │   └── Array-model and estimation-framework syntheses [Hakimi 2024][E]{sim}, [Dai & Zeng 2026][E]{analytic}
│   └── Learning-based sensing pipelines and spatial field maps
│       ├── Learned and model-driven angular estimators [Naoumi 2023][E]{sim}, [Chen 2022][E]{sim}, [Paul 2024][E]{sim}, [Chatelier 2024][E]{sim}, [Jiang & Li 2025][E]{sim}, [Azhdari 2026][E]{sim}, [S. 2026][E]{sim}
│       └── Generative models as ISAC physical-layer case studies [Wang & Du 2023][E]{mixed}
└── Wi-Fi Sensing
    ├── ISAC signal, waveform and beamforming design
    │   ├── OFDM WLAN-sensing waveform and channel-estimation design [Memişoğlu 2023][E]{analytic+sim}, [Xiong 2023][E]{sim}, [Wang & Huang 2024][E]{analytic}
    │   ├── Spectrum-agile bandwidth and channel-hopping design [Li & Wang 2024][E]{testbed}, [Wang & Li & Li 2025][E]{testbed}, [Liu & Hu 2025][E]{testbed}, [Li & Hu 2025][E]{analytic+testbed}
    │   ├── Metasurface-assisted sensing and beam control [Sun 2025][E]{testbed}, [Fan 2026][E]{testbed}, [He & Xu 2026][E]{testbed}
    │   └── Deceptive jamming of WLAN sensing [Yildirim 2024][E]{analytic+sim+testbed}
    ├── Array processing and angle estimation
    │   ├── MUSIC-style and spatial-smoothing AoA from CSI [Zhou 2023][E]{testbed}, [Han 2023][E]{testbed}, [Wang & Li & Xiong 2025][E]{testbed}, [Wang & Zhang & Wu 2026][E]{testbed}
    │   └── Multi-AP and multi-link angle fusion [Yang & Yin 2025][E]{testbed}, [Li & He 2025][E]{testbed}
    ├── Wi-Fi CSI-based sensing and 802.11bf standardisation
    │   ├── CSI acquisition tooling and firmware platforms [Hayajneh 2022][E]{testbed}, [He 2024][E]{testbed}, [Zisheng 2025][E]{testbed}, [Armenta-Garcia 2025][E]{testbed}, [Baydemir 2026][E]{testbed}, [Monteiro 2026][E]{testbed}
    │   ├── Phase/amplitude calibration, sanitisation and preprocessing [Ratnam 2024][E]{analytic+sim+testbed}, [Keerativoranan 2022][E]{testbed}, [Alsaify 2022][E]{testbed}, [Yang & Cheng 2023][E]{testbed}, [Sothyrajah 2024][E]{testbed}, [Zhu & Liu 2024][E]{testbed}, [Sanson 2025][E]{testbed}, [Dong 2025][E]{testbed}, [Tian 2025][E]{testbed}, [Suzuki 2026][E]{testbed}, [Portner 2026][E]{testbed}, [Iranmanesh 2026][E]{analytic+testbed}, [Koo & Acharige 2026][E]{testbed}, [Li & Wu 2026][E]{testbed}
    │   ├── CSI channel, noise and propagation modelling [Wei 2022][E]{testbed}, [Storrer 2022][E]{analytic+sim}, [Meneghello & Chen 2023][E]{analytic+testbed}, [Li & Hu 2024][E]{analytic+sim}, [Brunello 2025][E]{analytic+testbed}, [Sharma 2025][E]{analytic+testbed}, [Tonini 2025][E]{analytic}, [Tonini & Cigno & Gringoli 2026][E]{analytic+field}, [Chaudhari & Pise & Fukate & Gawande 2026a][E]{testbed}, [Chaudhari & Pise & Fukate & Gawande 2026b][E]{testbed}, [Chaudhari & Pise & Fukate & Gawande 2026c][E]{testbed}, [Tonini & Cigno 2026][E]{analytic+testbed}, [Kong 2026][E]{analytic+testbed}
    │   ├── Datasets, benchmarks and reproducibility audits [Hernandez 2022][E]{testbed}, [Zhuravchak 2022][E]{testbed}, [Cominelli & Gringoli & Restuccia 2023][E]{testbed}, [Ali 2023][E]{testbed}, [Meneghello & Fabbro 2023][E]{testbed}, [Cai 2023][E]{testbed}, [Yang & Chen 2023][E]{testbed}, [Di Seglio 2024][E]{testbed}, [Islam 2024][E]{testbed}, [Xu 2025][E]{testbed}, [Aman 2026][E]{testbed}, [Sanson 2026][E]{testbed}, [Donmez 2026][E]{testbed}
    │   ├── 802.11bf standardisation, BFI and WLAN-sensing protocol design [Jiang 2023][E]{analytic+sim+testbed}, [Chen & Hu 2024][E]{testbed}, [Haque 2025][E]{testbed}, [Huang 2025][E]{analytic+sim}, [Pavlenko 2026a][E]{sim+testbed}, [Keshtiarast 2026][E]{analytic+sim}
    │   ├── Environmental and non-human physical sensing [Matsuzaki 2024][E]{testbed}, [Khan 2024][E]{sim+field}, [Li & Sharma 2025][E]{field}, [Deng 2025][E]{testbed}, [Diadiuk 2026][E]{testbed}, [Mehrdad 2026][E]{field}, [Li & Mishra 2026][E]{testbed}, [Chaudhari & Pise & Fukate & Gawande 2026e][E]{testbed}
    │   └── Classical ranging and RSSI-based positioning [Waddar 2025][E]{testbed}
    └── Learning-based sensing pipelines and spatial field maps
        ├── Supervised convolutional backbones [Yu 2022][E]{testbed}, [Son 2024][E]{testbed}, [Quy 2025][E]{testbed}, [Miao 2024][E]{testbed}, [Cominelli 2024][E]{testbed}, [Wei 2025][E]{testbed}, [Sirisilla 2025][E]{testbed}, [Pham 2026][E]{testbed}, [Ranasingha 2026][E]{testbed}, [Gao 2026][E]{testbed}, [Chaudhari & Pise & Fukate & Gawande 2026d][E]{sim}, [Koo & Mishra 2026][E]{testbed}, [Hasanzadeh & Valaee 2026c][E]{testbed}, [Li & Chu 2026][E]{testbed}, [Chen & Li 2026][E]{testbed}
        ├── CNN-RNN hybrid sequence backbones [Wang & Yao 2023][E]{testbed}, [He 2023][E]{sim}, [Roopak 2024][E]{testbed}, [Shen 2024][E]{testbed}, [Tokunaga 2025][E]{testbed}, [Yang & Zhang 2025][E]{testbed}, [Xia 2025][E]{testbed}, [Fernandes 2025][E]{testbed}, [Rathi 2026][E]{testbed}, [Xiao 2026][E]{testbed}, [Koo & Park 2026][E]{testbed}, [Gayake 2026][E]{testbed}, [Fernandes 2026][E]{testbed}
        ├── Attention and transformer backbones [Gu 2022][E]{testbed}, [Zandi 2024][E]{testbed}, [Liu & Huang 2024][E]{testbed}, [Lu 2024][E]{testbed}, [Luo & Khan 2024][E]{testbed}, [Rizk & Elmogy & Rihan 2025][E]{testbed}, [Wang & Al‐qaness 2025][E]{testbed}, [Liu & Miao 2025][E]{testbed}, [Santos 2026][E]{testbed}, [Kagawa 2026][E]{testbed}, [Dang 2026][E]{testbed}
        ├── Self-supervised and contrastive representation learning [Yang & Chen & Zou & Wang & Xie 2022][E]{sim+testbed}, [Xu 2022][E]{testbed}, [Rizk & Elmogy 2025][E]{testbed}, [Cheng 2025][E]{testbed}, [Luo 2026][E]{testbed}, [Liu & Si 2026][E]{testbed}, [Liu & Hao 2026][E]{testbed}, [Kayano 2026][E]{testbed}
        ├── Foundation models, LLMs and agent pipelines [Lyons 2025][E]{testbed}, [Haopeng 2025][E]{testbed}, [Bhatia 2025][E]{testbed}, [Sun 2026][E]{testbed}, [Zhao & Liu 2026][E]{testbed}, [Bhatia 2026][E]{testbed}
        ├── Domain-adversarial and feature-alignment adaptation [Xu & Zheng 2023][E]{testbed}, [Sugimoto 2023][E]{testbed}, [Hassan 2024][E]{testbed}, [Zhao 2025][E]{testbed}, [Yan 2025][E]{testbed}, [Hassan 2025][E]{testbed}, [Yang 2026][E]{testbed}, [Elkelany 2026][E]{testbed}, [Custance 2026][E]{testbed}, [Zhai 2026][E]{testbed}, [Zhou 2026][E]{testbed}
        ├── Few-shot, open-set and prototype transfer [Bahadori 2022][E]{testbed}, [Yin 2022][E]{testbed}, [Wang & Yang 2022][E]{testbed}, [Yang & Wang 2023][E]{testbed}, [Liu & Xi 2024][E]{testbed}, [Babu 2026][E]{testbed}, [Radwan 2026][E]{testbed}, [Huang & Chen 2026][E]{testbed+field}, [Rantelinggi 2026][E]{testbed}, [S2-300 2026][E]{testbed}, [Dai & Khorov 2026][E]{testbed}
        ├── Generative models for augmentation, translation and compression [Cominelli & Gringoli & Kaplan 2023][E]{testbed}, [Cominelli & Braca 2023][E]{analytic+testbed}, [Strohmayer & Sterzinger 2024][E]{testbed}, [Cerutti 2025][E]{testbed}, [Nguyen 2026][E]{testbed}, [Hu & Lu 2026][E]{testbed}, [Cotti 2026][E]{testbed}
        ├── Imaging, radiance-field and spatial-map reconstruction [Sharma 2022][E]{testbed}, [Zhang 2023][E]{testbed}, [Jiao 2023][E]{testbed}, [Jiao 2024][E]{testbed}, [Guo 2024][E]{testbed}, [Euchner 2025][E]{testbed}, [Hasanzadeh 2025][E]{testbed}, [Jiao 2025][E]{testbed}, [Chen & Ohta 2025][E]{field}, [Hasanzadeh & Valaee 2026a][E]{testbed}, [Hasanzadeh & Valaee 2026b][E]{testbed}, [Poce 2026][E]{testbed}, [Mao 2026][E]{testbed}, [Jia 2026][E]{testbed}
        ├── Engineered-feature pipelines with shallow classifiers [Salehinejad 2022][E]{testbed}, [Meneghello 2022][E]{testbed}, [Guo 2023][E]{field}, [Boudlal 2023][E]{field}, [Tias 2024][E]{testbed}, [Almeida 2024][E]{testbed}, [Fahad 2025][E]{testbed}, [Kobir 2025][E]{testbed}, [Li & Zhang 2025][E]{testbed}, [Koo 2025][E]{testbed}, [S2-609 2025][E]{testbed}, [Lin 2025][E]{testbed}, [Tonini & Cigno & Viterbo 2026][E]{testbed}, [Schmid 2026][E]{field}, [Jain 2026][E]{testbed}
        ├── Pose, gait and vital-sign estimation [Chen & Kang 2024][E]{testbed}, [Hu & Jiang & Zheng 2024][E]{testbed}, [Song 2024][E]{testbed}, [Kocheta 2025][E]{testbed}, [Zuo 2025][E]{testbed}, [Chen & Wang & Hu 2025][E]{testbed}, [Wang & Yan 2025][E]{testbed}, [Jain 2025][E]{testbed}, [Yin & Brambilla 2026][E]{testbed}, [Yin & Morri 2026][E]{testbed}, [Manikandan 2026][E]{sim+testbed}
        ├── Localisation and positioning [Li & Yang 2025][E]{testbed}, [Zhang & Xue 2025][E]{testbed}, [Wang & Cheng 2025][E]{testbed+field}, [Wang & Yu 2026][E]{testbed}
        ├── Multi-user, counting and occupancy recognition [Liu 2022][E]{testbed}, [Hu & Zheng 2023][E]{testbed}, [Chang 2023][E]{testbed}, [Sharma 2024][E]{testbed}, [Wei & Dong 2024][E]{testbed}, [Chen & Jiang & Xiong 2024][E]{testbed}, [Torkamandi 2025][E]{testbed}, [Bayik 2026][E]{testbed}, [Zhevnenko 2026][E]{field}
        ├── Adversarial and defensive sensing security [Hu & Wang 2023][E]{testbed}, [Hu & Jiang & Chen 2024][E]{testbed}, [Luo & Cao 2024][E]{testbed}, [Chen & Jiang & Hu & Zheng 2024][E]{testbed}, [Xu 2024][E]{testbed}, [Chen & Jiang & Hu & Xiao 2024][E]{testbed}, [Krishnaa 2025][E]{testbed}, [Hu 2025][E]{testbed}, [Alghisi 2025][E]{testbed}, [Xiao 2025][E]{testbed}, [Chen & Wang & Hong 2025][E]{testbed}, [Kortz 2026][E]{testbed}
        ├── Edge, federated and on-device deployment [Yang & Chen & Zou & Wang & Xu 2022][E]{testbed}, [Singh 2025][E]{testbed}, [Lin 2026][E]{sim}, [Koo & Gosman 2026][E]{testbed}, [Malik 2026][E]{testbed}, [Li & Deng 2026][E]{testbed}
        └── Explainability of sensing models [Guarino & Nascita 2026][E]{testbed}
```

**Synonym normalisation.** DELTA **E** prose was normalised to five design tokens — `analytic`, `sim`,
`testbed`, `field`, `mixed`, joined with `+` when a record names several designs
("analytical"/"closed-form"/"theoretical"/"numerical analysis" → analytic; "numerical study"/"Monte
Carlo"/"simulated" → sim; "experiment"/"measurement"/"prototype"/"benchmark" → testbed;
"deployment"/"long-term"/"field campaign" → field; `mixed` only where the record does not separate its
designs) — while technique and task synonyms were folded into one leaf vocabulary (DoA = AoA =
angle/direction-of-arrival; BFI = beamforming feedback = compressed beamforming report; CSI = CFR = channel
frequency response; HAR/DAR = activity recognition; SBL = sparse Bayesian learning), and each record's **L**
field supplied its level-1 subtopic verbatim.

**Citation form (R-5.3-13).** In-tree citations carry the short form `[Author Year][E]{<design>}`: the first
author's family name from `bib/meta.tsv`, extended with further family names, `&`-joined, only where two
included studies would otherwise share the same surname and year, and with a lower-case letter on the year
where two studies carry an identical author list and year. Every short form is built from `bib/meta.tsv` by
`build/citation_form.py` and maps one-to-one to one included study, hence to one DELTA record and to the
BibTeX key of that study's id (§6, R-7-08). Two of the 302 drawn studies are cited by study id instead, and
only these two: **S2-609** (no author list was retrieved) and **S2-300** (its first author is recorded as the
single token `于慧潇`, with no family/given split to parse). Where two studies share an identical author list
and year, the year takes a letter in ascending study-id order:

- `[Chaudhari & Pise & Fukate & Gawande 2026a]` through `[Chaudhari & Pise & Fukate & Gawande 2026e]`
  = S2-028, S2-029, S2-034, S2-326, S2-571;
- `[Hasanzadeh & Valaee 2026a]` through `[Hasanzadeh & Valaee 2026c]` = S2-048, S2-250, S2-533.

No short form reads `n.d.`: the six records whose retrieval record carries no year are cited by the resolved
bibliographic year, the same year §5 and §6 carry.

**Not drawn (44 included studies).** The 44 included studies below are absent from the tree above and listed
here (R-5.3-11, R-5.3-14). The note groups them **by the reason a study is not drawn, not by an E-field
token**: in this run a DELTA **E** field is prose, so the first group is defined by what the prose says — a
survey, tutorial, standards overview or systematic review, which names no primary validation design to
annotate — and not by the literal token `Not applicable`, while the second and third groups are the two
record sets whose E field carries the token `Not reported` or `Not accessed`. The E wording each paper
actually carries — for example "Survey — …", "Expository discussion — …", "Systematic review (evidence
map) — …" — is quoted in that paper's own row of the paper table (§5). Their appraisal is carried at table
level in §5; they are evidence for no claim in §3.

- **No validation design in the E field (26; the E field is survey, tutorial, standards-overview or
  systematic-review prose — e.g. "Survey — …", "Expository discussion — …", "Systematic review
  (evidence map) — …" — with no primary design to annotate):** [Sai 2026] (survey), [Sh. Ahmad 2026]
  (survey), [Ruan 2022] (expository discussion), [Tan 2022] (tutorial/expository), [Suroso 2023] (survey), [Chen & Zhou 2023] (survey),
  [Duan 2023] (survey), [Zhu & Dong 2024] (survey), [Wang & Li 2024] (survey), [Ahmad 2024] (survey),
  [Mosharaf 2024] (survey), [Wei & Chen 2024] (survey), [Luong 2026] (expository literature review), [Radwan 2025]
  (tutorial and survey), [Koo & Liang 2026] (survey), [Du 2025] (standards overview), [Liu & Meng 2025] (survey),
  [Geraci 2025] (tutorial/expository), [Ratnam 2025] (survey/overview), [Guarino & Carra 2026] (survey), [Zhao & Chen 2026]
  (survey), [He & Yin 2026] (survey), [Pavlenko 2026b] (systematic review, evidence map), [Wang & Li & He 2026] (tutorial),
  [Wang & Zhang & Xi 2026] (survey), [Al-Rajab 2026] (systematic review)
- **E field `Not reported` (4; the E field carries no validation design):** [Lubina 2024], [Kindt 2024], [Zandi 2025],
  [Soeharwinto 2025]
- **E field `Not accessed` (14; every one is `METADATA_ONLY` — abstract and full text could not be retrieved, so all
  DELTA fields except L read `Not accessed`):** [Sheng 2023], [Huang & Li 2024], [Strohmayer & Kampel 2024], [Wan 2024],
  [Reyes 2024], [Wang & Jin 2025], [Zhang & Liang 2025], [Lubina 2025], [Jung 2025], [Zheng 2025], [Wang & Chen 2026],
  [Byregowda 2026], [Jin 2026], [Zhang & Zhao 2026]

These 44 studies are absent from the tree because their E field carries no design to annotate — not because
they appraised poorly: at table level 20 of them carry `E = Adequate` and 15 carry `A = Adequate`. They
include every survey, tutorial, standards overview and systematic review in the corpus (26), the four
records whose accessible text reports no validation design (4) and the fourteen records that could not be
read (14), which is why the note is grouped by those three reasons.

**Tiers, annotations and markers (§5.3 R-5.3-02 … R-5.3-15).**

- Tiers present: `[E]` only — 302 citations. No `[A]`, `[X]` or `[G]` citation appears. `landscape` mode
  admits those tiers only for *verified* works, and the run holds no verified non-included work: no chase
  candidate carries a recorded retraction result, the four full-text exclusions are off-question works with
  `unchecked` retraction status, and no included paper's reference list could be read to completion
  (OBL-03). Nothing was invented to fill a branch, and `anchors_per_leaf` (2) and `context_per_branch` (3)
  are therefore unused rather than exceeded.
- Nodes: 7 level-2 categories and 44 level-3 leaves. Every category and every leaf carries at least one `[E]`
  citation, so **no node carries a marker** — not `— eligible evidence not selected (cap)` (`max_papers` is
  null and `cap_not_selected = 0`), not `— not assessed (incomplete coverage)` (all 17 coverage cells are
  `met`), and not `— no included evidence (bounded search)` (no empty category was invented to hold one).
  No branch ends with `— included studies not drawn (see note)` either: both branches retain drawn
  categories.
- Every `[E]` citation carries its design annotation, and none carries an unknown or a not-applicable
  design token; the 44 studies in the not-drawn note are exactly the ones whose E field carries no design to
  annotate — the 26 review, tutorial, standards-overview and systematic-review records, the 4 whose E field
  reads `Not reported` and the 14 whose E field reads `Not accessed`.
- A study is drawn once, under the leaf its DELTA **T** field names as its primary contribution: architecture
  leaves take the stated primary architecture, so an attention module inside a CNN backbone stays
  convolutional. Nothing in the tree is ranked, scored or ordered by appraisal.

## 3. Literature review

Citations use the `[Author, Year]` short form (R-6-01), the same author–year form the tree uses without the
comma (R-5.3-13); every one resolves to an included DELTA record and, through the study ID that is its BibTeX
key, to the entry in §6. Two studies are cited by study ID because no author form could be built for them, and
§2's tree note names them. Numbers appear here only as the **basis** of a composition
statement — never as a measure of importance, quality or effectiveness (R-5.2-02, R-5.2-06) — and the
E–T–A appraisal is reported as a vector per node, never aggregated, scored or used to rank (R-5.1.1-09).
Workflow identifiers of studies that are *not* included (unresolved records) appear in code spans, never as
citations.

### 3.1 Context

The review asks how ISAC systems — and, within them, DoA/angle-of-arrival estimation and Wi-Fi sensing —
estimate or map directions of arrival, and how Wi-Fi CSI-based sensing reports what it senses, in the
literature published 2022–2026. Two approved subtopics define the branches: **Arrival direction map (DoA)**,
read at G0 as DoA estimation inside ISAC, and **Wi-Fi Sensing**. Four approved method families supply the
level-2 categories: ISAC signal, waveform and beamforming design; array processing and angle estimation;
Wi-Fi CSI-based sensing and 802.11bf standardisation; and learning-based sensing pipelines and spatial field
maps. Procedure, provenance and bounds are stated once in §1 and are not repeated here (R-6-02).

The corpus behind the narrative is 346 included studies, of which 302 are drawn in the tree (§2) and 44 are
not, because their E field carries no validation design to annotate. Its shape is uneven in ways that matter
for reading every statement below:

- **Branch weight.** 270 included studies sit on the Wi-Fi branch and 76 on the DoA branch; drawn, that is
  232 against 70.
- **Category weight.** The Wi-Fi learning category alone holds 154 drawn studies, while the DoA learning
  category holds 8 and the Wi-Fi array-processing category 6. A statement about "the literature" therefore
  usually describes the Wi-Fi learning corpus, and the DoA statements rest on tens of records, not hundreds.
- **Year composition.** By the retrieval record's year, drawn studies distribute as 2022: 22, 2023: 35,
  2024: 49, 2025: 82, 2026: 110, with four drawn records carrying no year in the retrieval record. The corpus
  over-represents the late window; retrieval and indexing favour recent items, so these counts describe this
  corpus, not publication volume in the field.
- **Publication type.** 187 journal articles, 97 conference papers, 62 preprints.
- **Access.** 332 included studies are `ABSTRACT_ONLY` and 14 `METADATA_ONLY`; nothing was read in full text.
  Every claim below is therefore a claim about what an abstract or metadata record reports. "Reports no
  baseline" means the accessible text shows none, not that the paper contains none.

Within that bound, the tree already shows the review's main structural observation: on the DoA branch the
evidence is analytic and simulation-led and clusters around estimator design; on the Wi-Fi branch it is
testbed-led and clusters around learning pipelines, with a thin physical-layer angle wing and a thin
standardisation wing.

### 3.2 Arrival direction map (DoA)

76 included studies, 70 drawn, 6 not drawn (2 with no validation design, 4 `METADATA_ONLY`). The branch's
evidence is overwhelmingly non-measured: of the 70 drawn studies, 57 are `{sim}` or `{analytic+sim}` and 6
carry a measured component (4 `{testbed}`, 2 `{sim+testbed}`).

#### 3.2.1 ISAC signal, waveform and beamforming design

26 drawn studies. Design annotations: `{sim}` 11, `{analytic+sim}` 9, `{analytic}` 5, `{sim+testbed}` 1.
Appraisal vector: **E** Adequate 25, Limited 1; **A** Limited 18, Adequate 5, Not accessed 3; **T** `Not
accessed` for all 26 (access, §1.3). The high E-appraisal is not a quality ranking: a bound derivation *is*
the appropriate validation design for a bound-driven design claim, and the criterion is applied relative to
each paper's own claim type (R-5.1.1-05).

Four leaves carry the family. `Cramer-Rao-bound-driven joint sensing and communication design` is the largest
(14 studies) and holds no study earlier than 2022 by construction of the window: it opens with
[Wang & Mu, 2022] and [Fang, 2023], continues through [Fodor, 2024] and [Wang & Zhai, 2024], and thickens in 2025–2026
with nine further studies including [Zhang & Dai, 2026], [Liu & Li, 2026] and [Werf, 2026]. The reported development
across the window is a move from single-bound derivations toward bound-driven *joint* designs — array
partitioning [Liu & Li, 2024], [Liu & Li, 2025], transmit-precoding choices [Tian, 2024], [Jiang & Zeng, 2025] — where the
bound is the objective rather than a post-hoc yardstick. `Beamforming, precoding and antenna-selection design`
(8 studies) is uniformly `{sim}` and framed as an optimisation problem, from [Islam, 2022] to [Wang & Li & Ma, 2026].
`RIS- and STARS-enabled angular sensing` holds three studies and is the only measured entry in the category
([Ma, 2025], `{sim+testbed}`; [Luo, 2025] and [Zhao & Wu, 2026] are `{sim}`). `Waveform and subcarrier-domain
design` rests on a single study, [Cheng, 2026].

The material qualification is the one the appraisal vector already carries: 18 of 26 studies are `A =
Limited`, almost all because the accessible text names an improvement without a comparable numeric baseline.
A reader should treat the *direction* of these results (bounds as design targets) as better supported than
their *magnitudes*. Whether any of these designs behaves as claimed on hardware is unassessed in this run:
25 of 26 carry no measured component, and the exception is a single prototype (see §3.5).

#### 3.2.2 Array processing and angle estimation

36 drawn studies — the largest DoA category. Design annotations: `{sim}` 22, `{analytic+sim}` 8, `{testbed}`
4, `{sim+testbed}` 1, `{analytic}` 1. Appraisal vector: **E** Adequate 35, Limited 1; **A** Adequate 13,
Limited 19, Not accessed 4; **T** `Not accessed` for all.

Nine leaves organise the category, and their year profiles carry the branch's clearest trend. `Sparse
Bayesian learning with hierarchical priors` ([Byregowda, 2025], [Tong, 2025], [Huang & Liu, 2026], [Gu, 2026],
[Wu, 2026], [Hu & Hu, 2026]) and `Virtual-aperture construction from motion and waveform diversity`
([Su, 2025], [Ueda, 2025], [Zhang & Liu, 2026], [Zhang & Zhang, 2026], [Fang, 2026]) contain no study dated earlier
than 2025 in this corpus, while `Subspace spectrum estimation (MUSIC lineage)` spans 2023–2026 with four of
seven in 2026 ([Asif Haider, 2023], [Huang & Liu, 2024], [Equi, 2025], [Yu, 2026], [Sheremet, 2026], [Cao, 2026],
[Tharaniya, 2025]). The reading offered here is compositional, not causal: the newer leaves appear late in the
corpus and the classical leaf keeps accumulating, so the estimator literature of this window is best described
as *adding* hierarchical-Bayesian and virtual-aperture formulations rather than replacing subspace methods.

`Sparse recovery and gridless atomic-norm estimation` (7 studies) runs from [Chen & Chen, 2023] to [Chen & Liu, 2026]
and pairs analytic bound work with simulation throughout; `Tensor and structured-covariance array models`
holds one study, [Jiang & Guan, 2025]. The four measured studies deserve separate notice because they are the only
place where measured array data meets angle estimation: three validate instrumentation and phase coherence
rather than an estimator ([Xhafa, 2023], [Oliveira, 2025], [Liu & Sardis, 2026], all `{testbed}`), and one applies a
subspace procedure to measured array samples ([Sheremet, 2026]). `Detection-theoretic target counting and
multi-source localisation` ([Soni, 2026], [He & Liu, 2026], [Deng, 2026]) and `Angular-domain channel-feature
clustering` ([Xu & Xia, 2023]) are simulation-only and single-cluster respectively; the two synthesis leaves
([Hakimi, 2024], [Dai & Zeng, 2026]) are included review-style records that carry an E design of their own.

The qualification here is appraisal-driven but not exclusionary: 19 of 36 are `A = Limited`, concentrated in
studies whose accessible text quotes RMSE improvement without an uncertainty statement or a published
baseline. Simulation against a stated bound substantiates an estimator's behaviour ([Zhang & Li, 2025],
[Liu & Chen, 2026]); it does not by itself substantiate a claim about measured arrays.

#### 3.2.3 Learning-based sensing pipelines and spatial field maps

8 drawn studies, of which 7 are `{sim}` and 1 `{mixed}`. Appraisal vector: **E** Adequate 7, Limited 1; **A**
Limited 6, Adequate 1, Not accessed 1; **T** `Not accessed`. Two leaves: `Learned and model-driven angular
estimators` (7 studies, from [Chen, 2022] through [Paul, 2024] and [Chatelier, 2024] to [S., 2026]) and
`Generative models as ISAC physical-layer case studies` ([Wang & Du, 2023], `{mixed}`).

This is the smallest drawn category in the review, and its design distribution is uniform because learned
angular estimators are evaluated on synthetic arrays. That is not read as weak evidence: for a claim about an
estimator's behaviour, simulation is the design that substantiates it. What the category cannot support is any
statement about transfer to measured arrays, which this corpus does not contain (see §3.5).

#### 3.2.4 Wi-Fi CSI-based sensing and 802.11bf standardisation — category omitted from the tree

This approved method family is absent from the DoA branch of the tree, and it is named here rather than left
silent because R-6-01 requires a subsection for a category omitted under §5.3. No study on this branch is
placed in the family: either none was included for it or those included carry no validation design to
annotate, and in either case the family has no drawn evidence on this branch and no claim in this review rests
on it. That is an unassessed branch position, not a finding that the family is irrelevant to DoA work — nothing
retrieved lets this run say either way (§5.3-15).

### 3.3 Wi-Fi Sensing

270 included studies, 232 drawn, 38 not drawn (24 with no validation design, 10 `METADATA_ONLY`, 4 with no
reported design). The branch is testbed-led: 212 of the 232 drawn studies carry a `testbed` token (196 are
`{testbed}` alone), and only 4 are simulation-only.

#### 3.3.1 ISAC signal, waveform and beamforming design

11 drawn studies. Design annotations: `{testbed}` 6, `{analytic+sim}` 1, `{analytic+sim+testbed}` 1,
`{sim}` 1, `{analytic}` 1, `{analytic+testbed}` 1. Appraisal vector: **E** Adequate 10, Limited 1; **A**
Limited 8, Adequate 2, Not reported 1; **T** `Not accessed`. Four leaves: `OFDM WLAN-sensing waveform and
channel-estimation design` ([Memişoğlu, 2023], [Xiong, 2023], [Wang & Huang, 2024]), `Spectrum-agile bandwidth and
channel-hopping design` ([Li & Wang, 2024], [Wang & Li & Li, 2025], [Liu & Hu, 2025], [Li & Hu, 2025]),
`Metasurface-assisted sensing and beam control` ([Sun, 2025], [Fan, 2026], [He & Xu, 2026]) and
`Deceptive jamming of WLAN sensing` ([Yildirim, 2024], `{analytic+sim+testbed}`).

This is the one Wi-Fi category where waveform claims meet hardware: the spectrum-agile leaf is `{testbed}`
throughout and the metasurface leaf follows it in 2025–2026. The jamming leaf and, to a lesser degree, the
metasurface leaf are thin — three studies and one study respectively — and no cross-leaf comparison of design
choices is available in this corpus.

#### 3.3.2 Array processing and angle estimation

6 drawn studies, all `{testbed}`. Appraisal vector: **E** Adequate 6; **A** Adequate 3, Limited 3; **T**
`Not accessed`. `MUSIC-style and spatial-smoothing AoA from CSI` holds [Zhou, 2023], [Han, 2023],
[Wang & Li & Xiong, 2025] and [Wang & Zhang & Wu, 2026]; `Multi-AP and multi-link angle fusion` holds [Yang & Yin, 2025] and [Li & He, 2025].
Both leaves name an angle-estimation procedure applied to measured CSI, and four of the six are dated
2025–2026, so physical-layer angle work inside Wi-Fi concentrates late in the window and only on hardware.
The category is small but homogeneous; the A-appraisal split tracks whether an error margin is quoted, not
whether the study estimates angle from measurements.

#### 3.3.3 Wi-Fi CSI-based sensing and 802.11bf standardisation

61 drawn studies. Design annotations: `{testbed}` 43, `{analytic+testbed}` 6, `{analytic+sim}` 4,
`{analytic+sim+testbed}` 2, `{field}` 2, `{sim+testbed}` 1, `{analytic}` 1, `{analytic+field}` 1,
`{sim+field}` 1. Appraisal vector: **E** Adequate 57, Limited 4; **A** Limited 31, Adequate 29, Not reported
1; **T** `Not accessed`. Seven leaves carry it: acquisition tooling and firmware platforms
([Hayajneh, 2022], [He, 2024], [Zisheng, 2025], [Armenta-Garcia, 2025], [Baydemir, 2026], [Monteiro, 2026]); phase/amplitude
calibration, sanitisation and preprocessing (the largest leaf, 14 studies, from [Keerativoranan, 2022] and
[Alsaify, 2022] to [Suzuki, 2026], [Koo & Acharige, 2026], [Li & Wu, 2026]); CSI channel, noise and propagation modelling
(13 studies, among them [Wei, 2022], [Sharma, 2025] and [Tonini & Cigno & Gringoli, 2026], the only `{field}`-tagged channel
model); datasets, benchmarks and reproducibility audits (13 studies, from [Hernandez, 2022] and [Zhuravchak, 2022] to
[Aman, 2026], [Sanson, 2026], [Donmez, 2026]); 802.11bf standardisation, BFI and WLAN-sensing protocol design
(6 studies, [Jiang, 2023] to [Pavlenko, 2026a] and [Keshtiarast, 2026]); environmental and non-human physical sensing
(8 studies, [Matsuzaki, 2024] to [Chaudhari & Pise & Fukate & Gawande, 2026e]); and classical ranging and RSSI-based positioning
([Waddar, 2025]).

Three developments are visible. First, acquisition and calibration are where the branch's empirical rigour
sits: sanitisation and channel modelling are the two leaves where an abstract routinely reports measured
stability rather than a recognition score ([Portner, 2026], [Wei, 2022], [Sharma, 2025]). Second,
environmental and non-human physical sensing is the newest cluster: it contains no study before 2024
(2024: 2, 2025: 2, 2026: 4) and covers temperature and humidity, vegetation, tunnel fire monitoring,
tomography and machinery ([Chaudhari & Pise & Fukate & Gawande, 2026b], [Chaudhari & Pise & Fukate & Gawande, 2026c], [Mehrdad, 2026], [Li & Sharma, 2025], [Chaudhari & Pise & Fukate & Gawande, 2026e],
[Matsuzaki, 2024]). Third, the standardisation leaf is the thinnest in evidence: six drawn studies with no drawn
standards document, because the corpus's dedicated standards overview [Du, 2025] has no validation design
and is therefore not drawn (§2). The leaf is deliberately not read as the state of the amendment, and seven
IEEE-SA 802.11bf records that were returned but never rendered leave it unassessed (§3.5).

Contradictions touching this family — compression versus minimum sensing rate, and phase-dominance as a
recipe versus a conditional result — are presented in §3.4 (C5, C6).

#### 3.3.4 Learning-based sensing pipelines and spatial field maps

154 drawn studies — the largest category in the review and the most uniformly empirical: `{testbed}` 141,
`{field}` 5, `{sim}` 3, `{testbed+field}` 2, `{sim+testbed}` 2, `{analytic+testbed}` 1. Appraisal vector: **E**
Adequate 136, Limited 18; **A** Limited 94, Adequate 60; **T** `Not accessed`.

Sixteen leaves make the category legible. `Supervised convolutional backbones` (15 studies, from [Yu, 2022]
to [Chen & Li, 2026]) and `CNN-RNN hybrid sequence backbones` (13 studies, [He, 2023] to [Fernandes, 2026]) are
the trunk and stay populated across the whole window. `Attention and transformer backbones` (11 studies)
starts in 2022 ([Gu, 2022]) and continues to [Dang, 2026]. The three newest clusters are
`Self-supervised and contrastive representation learning` (8 studies: 2022, an absence in 2023–2024, then
[Rizk & Elmogy, 2025], [Cheng, 2025] and four in 2026), `Foundation models, LLMs and agent pipelines`
([Lyons, 2025], [Haopeng, 2025], [Bhatia, 2025], [Sun, 2026], [Zhao & Liu, 2026], [Bhatia, 2026] — 2025–2026 only)
and `Generative models for augmentation, translation and compression` (7 studies, [Cominelli & Gringoli & Kaplan, 2023] to
[Cotti, 2026]). `Domain-adversarial and feature-alignment adaptation` (11 studies) and
`Few-shot, open-set and prototype transfer` (11 studies) run continuously across the window, with test-time
adaptation as the newest variant ([Zhou, 2026]).

The task-side leaves show where the corpus's mass sits: `Pose, gait and vital-sign estimation` (11 studies),
`Multi-user, counting and occupancy recognition` (9), `Localisation and positioning` (4),
`Imaging, radiance-field and spatial-map reconstruction` (14, the radiance-field line arriving with
[Jiao, 2025] and continuing through [Jia, 2026]), `Adversarial and defensive sensing security` (12, 2023: 1,
2024: 5, 2025: 5, 2026: 1), `Edge, federated and on-device deployment` (6), `Engineered-feature pipelines with
shallow classifiers` (15, the non-deep comparator line), and single-study `Explainability of sensing models`
([Guarino & Nascita, 2026]).

Two qualifications apply to the whole category. Its `A = Limited` mass (94 of 154) is dominated by abstracts
that name a metric improvement without a baseline value, so comparison *across* studies is weak even where
each study's own design is adequate. And the category is where the corpus's most direct disagreements sit:
near-ceiling accuracy versus leakage-aware auditing, capacity as asset versus capacity as robustness
liability, and adaptation gains versus temporal drift are all §3.4 contradictions (C1–C3) whose evidence is
drawn here.

### 3.4 Cross-cutting findings

**Contradictions, both sides presented.** Each pair below is included evidence; none is adjudicated, and in
no case is one side treated as having refuted the other.

- **C1 — Near-ceiling accuracy versus leakage-aware auditing.** [Roopak, 2024] reports 99.97 % accuracy for
  CSI-based recognition with no dataset, baseline or condition variation named in the accessible text;
  [Zhang, 2023] reports 99.5 % and [Jiao, 2023] 99.4 %/99.0 % from shallow CNNs on imaging transforms.
  Against that, [Donmez, 2026] audits a public CSI collection for duplicate and source-related records with
  grouped cross-validation and finds that reported performance can be inflated when augmented data share a
  source file. [Cominelli & Gringoli & Restuccia, 2023] and [Yang & Chen, 2023] reach a compatible caution from benchmark construction:
  per-paper evaluation hides accuracy-versus-cost and transferability trade-offs. A high reported accuracy and
  a leakage-aware audit are not reconciled here, and the auditing side is not evidence that any specific high
  figure is inflated.
- **C2 — Model capacity as asset versus capacity as robustness liability.** [Lyons, 2025] reports a
  foundation-style model at 97.4 % that surpasses CNN and Transformer baselines at lower complexity, and
  [Liu & Huang, 2024] reports a state-space model at 99.72 % with 98.9 % fewer multiply-accumulates than transformer
  baselines. [Krishnaa, 2025] tests adversarial robustness under a common protocol and finds that model capacity
  does not guarantee robustness and that simple architectures are consistently more resilient, while
  unconstrained feature-space attacks overestimate over-the-air vulnerability. The two claims concern
  different properties — accuracy and efficiency versus perturbation robustness — and each is reported for its
  own protocol.
- **C3 — Adaptation lifts cross-domain accuracy versus temporal drift as a first-order limit.** [Elkelany, 2026]
  reports a baseline F1 of 15.65 % raised to 92.67 % by domain-adversarial alignment; [Xu & Zheng, 2023] and
  [Yang & Wang, 2023] report comparable cross-domain gains, and [Babu, 2026] reports 86 % in an unseen environment
  against 94 % and 91 % in its training domains. Against that, [Brunello, 2025] finds that positioning, which
  depends on reflections from static objects, degrades over time with no physical change to the environment,
  and [Guarino & Nascita, 2026] explains a mechanism from the model side, finding the analysed model over-relies on
  context-specific CSI patterns. An adaptation result measured across environments and a drift result
  measured across time are not directly comparable, and neither side covers the other's axis.
- **C4 — Multi-person sensing from a near-field effect versus mutual-illumination ghosting.** [Hu & Zheng, 2023]
  builds on the observation that a nearby subject's channel variation dominates that of distant subjects and
  reports multi-person respiration, gesture and activity sensing without accuracy figures. [Storrer, 2022]
  models mutual illumination between bodies analytically and finds ghost targets even in simple cases, with
  the occluded person's field detectable through the blocker, which it states could hinder people counting.
  The disagreement is about whether body-to-body coupling can be treated as separable at typical bandwidths;
  [Storrer, 2022] is `{analytic+sim}` and [Hu & Zheng, 2023] is `{testbed}` without reported margins.
- **C5 — A minimum sensing rate versus aggressive compression with preserved accuracy.** [Sharma, 2025] derives
  and measures the minimum CSI data rate needed to sense an activity and uses contention to degrade sensing at
  a bandwidth cost; [Cerutti, 2025] reports PCA-based and deep compression (to 16 000:1) with minimal impact on
  sensing performance, and [Yang & Chen & Zou & Wang & Xu, 2022] compresses 1.368 Mb/s to 0.768 kb/s while activity recognition stays
  above 98 %. The tension is real but not symmetric: [Sharma, 2025] bounds the rate needed for one specific
  inference, whereas [Cerutti, 2025] and [Yang & Chen & Zou & Wang & Xu, 2022] preserve a coarser task, and no included study varies
  task difficulty against rate.
- **C6 — Phase-dominant preprocessing as a general recipe versus a conditional finding.** Phase-alignment and
  calibration pipelines report range, Doppler and activity gains from phase-domain processing ([Sanson, 2025],
  [Suzuki, 2026], [Koo & Acharige, 2026]). [Iranmanesh, 2026] states the conditional status of its own result: phase
  dominance holds for a dominant-path channel, and its spatial result is a property of a discriminability
  metric rather than of classifier error. The two positions are compatible only under [Iranmanesh, 2026]'s stated
  condition, which the pipeline papers do not test.

**A cross-branch observation on design.** The two branches validate differently by construction, and the
difference is a composition fact, not a ranking: the DoA branch substantiates claims analytically and in
simulation (65 of its 70 drawn studies carry an `analytic` and/or `sim` token, and 6 carry a measured
component), while the Wi-Fi branch substantiates them on measurements (212 of its 232 drawn studies carry a
`testbed` token). A `{sim}`
design is not a deficit where the claim is about an estimator's behaviour, and a `{testbed}` design is not a
certificate where the claim is about generalisation across environments.

**Methodological diversity (observation, not a criterion).** Across the 302 drawn studies the design
annotations span analytic-only ([Sams, 2025], [Chen & Lee, 2026]), analytic-plus-simulation ([Wang & Zhai, 2024],
[Keshtiarast, 2026]), simulation-only ([Equi, 2025], [Xiong, 2023]), testbed ([Wang & Li & Xiong, 2025], [Haque, 2025]) and
field or deployment designs ([Li & Sharma, 2025], [Zhevnenko, 2026]), with combinations such as `{sim+testbed}`
([Huang & Liu, 2026]) and `{analytic+sim+testbed}` ([Yildirim, 2024], [Jiang, 2023]). Task coverage on the Wi-Fi branch
spans activity and gesture recognition, vital signs, pose, localisation, occupancy, security and non-human
environmental sensing, on 802.11n/ac/ax and Wi-Fi 5/6-class commodity hardware and on public datasets; the DoA
branch spans estimator theory, array geometry, RIS/STARS and UAV settings. Diversity was reported as an
observation only: it is not scored, not a pass/fail criterion and not a reason to select any study.

**A missing tier, stated as a gap.** The corpus's 26 reviews, tutorials, standards overviews and systematic
reviews are included but not drawn, because their E field carries no design to annotate. This review therefore
has no review-derived secondary-comparison layer, and no `[A]` anchor was defined from their reference lists
(§2). That is an omission of a tier in this run, not a claim that no foundational work exists.

### 3.5 Open challenges

Every item below is a statement about what this run could not assess, never a claim of absence (I5, I6). Each
is bounded by the reach recorded in §1.

1. **Standardisation mechanisms are thinly evidenced.** The `802.11bf standardisation, BFI and WLAN-sensing
   protocol design` leaf rests on six drawn studies, the corpus's dedicated standards overview
   [Du, 2025] is not drawn, and seven IEEE-SA 802.11bf records remain returned-but-unscreened. Claims about
   amendment conformance and evaluation methodology are unassessed here (§1.2, OBL-02).
2. **DoA hardware and field validation is largely unassessed.** Measured components in the branch are three
   instrumentation studies ([Xhafa, 2023], [Oliveira, 2025], [Liu & Sardis, 2026]), one subspace estimator on measured
   array samples ([Sheremet, 2026]) and one RIS prototype ([Ma, 2025]). No drawn DoA study is `{field}`, and
   none of the analytic/simulation studies in the signal-and-beamforming family validates its design on
   measured arrays. Whether those designs hold in deployment is unassessed in this run.
3. **Unresolved records sit on live branches.** Nineteen records are unresolved and 16 of them carry the
   `potentially consequential` tag: seven on DoA branches (`S1-031`, `S1-035`, `S1-044`, `S1-087`, `S1-095`,
   `S1-096`, `S1-101`) and nine on Wi-Fi branches (including a Wi-Fi sensing overview, an 802.11bf standards
   page, a CSI-compression system and two activity-recognition frameworks: `S2-003`, `S2-026`, `S2-038`,
   `S2-063`, `S2-068`, `S2-069`, `S2-094`, `S2-101`, `S2-105`). Conclusions about
   `Sparse recovery and gridless atomic-norm estimation`, about `Detection-theoretic target counting and
   multi-source localisation` and about the standardisation leaf would need re-checking if those records
   resolve inwards. They are working-state identifiers of unresolved, non-included studies, not citations to
   evidence (§1.10).
4. **Secondary synthesis is missing.** With 26 reviews not drawn, the narrative has no review-derived
   comparison layer and no anchor-defined lineage. Comparison across studies therefore rests on individual
   abstracts, which is the weakest form of cross-study comparison available to this run.
5. **The early window is thin and the late window is over-represented.** 57 of 302 drawn studies are dated
   2022–2023 against 192 in 2025–2026, so every "from X toward Y" statement in §3.2 and §3.3 describes where
   the corpus sits late in the window; statements about origins in 2022 rest on few studies.
6. **Citation context is partly unread.** The chase candidates returned but never inspected carry no
   disposition, and no chase record holds a retraction result, so nothing here says how included studies are
   cited, disputed or extended by later work (§1.3).
7. **Access bounds every claim to abstracts and metadata.** With no full text read, method sections,
   appendices, dataset descriptions and results tables were never inspected. An `A = Limited` or `T = Not
   accessed` judgement records that bound; it is not an allegation about the paper.

### 3.6 Conclusion

Across 2022–2026 the included literature describes two differently built bodies of work. On the DoA branch,
angle estimation inside ISAC is a design problem: bounds are derived and used as objectives, estimators are
proposed as sparse-recovery, hierarchical-Bayesian, tensor, virtual-aperture or learned formulations, and the
evidence is analytic and simulated, with a small instrumentation wing and one measured subspace demonstration.
On the Wi-Fi branch, CSI sensing is an empirical engineering problem: acquisition, calibration and channel
modelling supply the measurement substrate, and a large learning-pipeline layer — convolutional and recurrent
backbones, then attention, then self-supervised, generative, foundation-model and adaptation lines — reports
task performance on testbed data, with a thin physical-layer angle wing and a thin standardisation wing.

Three findings are worth carrying forward, each bounded by the above. First, the two branches differ not in
ambition but in validation design: what counts as substantiation is discipline-specific, and the review does
not convert one into a quality measure for the other. Second, the Wi-Fi learning layer contains unresolved
disagreements — leakage-aware auditing against near-ceiling accuracy, capacity against robustness, adaptation
against temporal drift — that are live within the window rather than settled. Third, the standardisation
interface between the two branches is where the included corpus is thinnest: the 802.11bf-facing evidence is a
handful of drawn studies, a standards overview that carries no validation design, and seven records that were
never rendered, so no statement about amendment conformance is made here.

What this review is not: it is not an exhaustive account (§1.1, `PROTOCOL_PARTIAL`), it does not certify that
the findings above are complete or correct, and its appraisal vector describes methodological adequacy and
access, never risk of bias. Its coverage is bounded by 37 executed distinct queries over 10 sources, by
abstract-level access for the whole included corpus, by 19 unresolved records and by the chase remainder that
was never inspected; those bounds travel with every statement above.

## 4. Next-search worklist

**Open work**
- Chase seed S1-001 ("ISAC-based UAV direction-of-arrival estimation"): its reference and citing lists could not be read, so re-attempt them through another approved route (OBL-03).
- The IEEE-SA 802.11bf records that were returned but never rendered: recover and screen them before any standardisation claim is attempted (OBL-02).
- Unresolved records still lacking an abstract (`S1-031`, `S1-035`, `S1-044`, `S1-087`, `S1-096`, `S1-101`, `S2-063`, `S2-081`, `S2-101`, `S2-105`, and the rest of the unresolved set in §1.10): retry abstract retrieval (OBL-01).
- Record a qualifying stop for each subtopic: neither carries a saturation, budget or `stop_not_certifiable (unobservable)` decision, so propose the remaining narrowed or contingency queries, to be used only under §4.5 approval (OBL-04).

**Gaps**
- On the DoA branch, five leaves rest only on `{sim}` drawn citations — `Waveform and subcarrier-domain design`, `Angular-domain channel-feature clustering`, `Beamforming, precoding and antenna-selection design`, `Detection-theoretic target counting and multi-source localisation`, `Learned and model-driven angular estimators` — and the branch's Wi-Fi CSI / 802.11bf category holds included studies with no validation design to draw: all six are unassessed, and none is claimed absent.

**Terms to try**
- occupancy; gesture recognition; respiration; fall detection; pose estimation; atomic norm; federated learning.

**Where to look**
- IEEE Internet of Things Journal, IEEE Transactions on Mobile Computing, IEEE Access, IEEE Sensors Journal, ACM MobiCom — venues where the included corpus clusters and which were not planned sources.

Twelve lines: four headings, seven bullets and this closing line, against a cap of 12 (R-7-05, R-7-54), and the terms bullet carries seven terms against a cap of 8. Everything above is a proposal: nothing in it changes the protocol until it is approved under §4.5, and nothing in it claims that any evidence is absent.

## 5. Paper table

One row per included study — one per DELTA record, 346 rows — with the DELTA fields, the appraisal vector and
the access status (§5.1.1-15, R-7-07). Column semantics:

- **D, E, L, T, Key finding (A), Limitations** are the DELTA record's own values, unedited apart from
  formatting. `Not reported`, `Not accessed` and `Not applicable` are used with their §5.1 meaning, so a value
  that the access status did not let the model read reads `Not accessed`, never a guess.
- **E–T–A appraisal** carries three labels and, for each, the first sentence of the DELTA record's
  source-grounded rationale; the full rationale and its evidence locator stay in the DELTA record under
  `delta/`. Labels are `Adequate`, `Limited`, `Inadequate`, `Not reported`, `Not accessed` or `Not applicable`
  and describe methodological adequacy for each paper's own claim type — never risk of bias, never a score,
  never a reason to exclude (R-5.1.1-03, R-5.1.1-08, R-5.1.1-09). `T` reads `Not accessed` for all 346 records
  because no full text was read; that is an access fact, not a finding about the field.
- **Publication type** is the bibliographic type of the record. **Peer-review status** is a separate field
  (I4, R-7-66) derived from that type: journal and proceedings articles are recorded as refereed at their
  venue, preprints as not refereed at the accessed version. A refereed venue does not upgrade the extraction
  above abstract level.
- **Access** is the I5 access status of the record: `ABSTRACT_ONLY` (332 records) or `METADATA_ONLY` (14).
- **Identifier** is the DOI or arXiv id of the record, and it is the locator for every extracted value in that
  row. `Not retrieved` appears where no identifier was recovered.

| ID | Title | Authors | Year | Venue | Publication type | Peer-review status | D Domain | E Evidence | L Lens | T Technique | Key finding (A) | Limitations | E–T–A appraisal (label — brief grounded rationale) | Access | Identifier |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S1-001 | ISAC-based UAV direction-of-arrival estimation | Luo, Jingrong | 2025 | IET conference proceedings. | conference paper | Refereed (conference) | 6G / low-altitude-economy UAV detection and management, using a simultaneously transmitting and reflecting surface (STARS)-enabled ISAC system. | Simulation — an optimization study of a STARS-ISAC system with algorithm parameter tuning; the abstract reports 'experimental results' but names no measurement setup. | Arrival direction map (DoA) — arrival/angular estimation for UAV missions in a STARS-enabled ISAC system, treated as a convergence-and-tuning problem for the iterative estimator. | STARS-assisted arrival estimation with a penalty-based iterative rule and parameter fine-tuning, aimed at faster and more stable convergence. | Qualitative only: 'significantly improve the communication quality and perception accuracy', plus faster convergence and greater stability. No metric values, baselines or numbers appear in the abstract. | Not accessed — no author-declared limitation in the abstract; abstract-level scope note: outcomes are reported for algorithm tuning only, with no measurement or field component. | **E**: Limited — The abstract claims improvement 'in practical scenarios' and in perception accuracy, but the only design it names is simulated parameter tuning of the iterative algorithm, so the practical-scenario …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Not accessed — The abstract gives qualitative outcome language with no metric, baseline or number; the results that would carry them sit in the unreached results section. | ABSTRACT_ONLY | DOI 10.1049/icp.2025.1026 |
| S1-002 | DOA Estimation-Oriented Joint Array Partitioning and Beamforming Designs for ISAC Systems | Liu, Rang; Li, Ming; Liu, Qian; Swindlehurst, Arnold Lee | 2024 | IEEE Transactions on Wireless Communications | journal article | Refereed (journal) | Monostatic ISAC base station with a dynamically partitioned antenna array in which each element serves as either a transmit or a receive antenna. | Simulation — algorithmic optimization of array partitioning and beamforming, with results reported from simulation. | Arrival direction map (DoA) — minimizing DOA estimation error while meeting multiuser SINR and transmit-power constraints by exploiting array-partitioning degrees of freedom. | Joint partitioning and transmit-beamforming design solved by an alternating algorithm combining Dinkelbach's transform, ADMM and majorization-minimization, plus a heuristic three-step low-complexity strategy. | Simulation results 'confirm the effectiveness' of the algorithms in significantly reducing DOA estimation error; the abstract names the objective but gives no magnitudes, baseline values or uncertainty. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is an algorithmic design claim (lower DOA estimation error under constraints) and the named design is simulation-based optimization of that design, which fits the claim; no field or …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Not accessed — The metric (DOA estimation error) is named but no baseline, magnitude or uncertainty is reported in the abstract, so the size of the reported reduction cannot be assessed from the inspected text. | ABSTRACT_ONLY | DOI 10.1109/twc.2024.3516037 |
| S1-003 | Joint DOA and TOA Estimation for Moving MIMO Radar Based on OFDM-ISAC Signals | Su, Tianshu; Zhang, Zhi; Chu, Jianhong; Zhao, Ruizhe; Huang, Yuzhen | 2025 | IEEE Transactions on Vehicular Technology | journal article | Refereed (journal) | Monostatic MIMO radar mounted on a moving platform and using OFDM-ISAC waveforms in mobile ISAC scenarios. | Simulation — numerical simulation of the proposed virtual-array framework and estimator. | Arrival direction map (DoA) — jointly estimating DOA and TOA with improved aperture when the array itself moves, and decoupling the two coupled parameters. | Time-frequency dual expansion (TFDE) framework exploiting motion samples in the CSI to synthesize an expanded virtual array, two array configurations, and a two-step-decoupling reduced-complexity MUSIC estimator. | Numerical simulation 'verifies the effectiveness and superiority' of the framework and estimator in accuracy and complexity terms; the abstract reports no numeric accuracy values or uncertainty. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is about estimator accuracy and complexity gain from a proposed array framework, and the design named is numerical simulation of that framework, which can substantiate the simulation-level …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — Accuracy and complexity are named as the criteria and superiority is asserted over a stationary-array reference, but no magnitudes, SNR conditions or uncertainty appear in the abstract, restricting … | ABSTRACT_ONLY | DOI 10.1109/tvt.2025.3541834 |
| S1-004 | IRS-Based DOA Estimation in C-RAN ISAC System | Zhang, Yu; Li, Penghao; Wan, Hang; Peng, Hong; Lu, Weidang; Nallanathan, Arumugam | 2025 | IEEE Internet of Things Journal | journal article | Refereed (journal) | Cloud radio access network ISAC with multiple active intelligent reflecting surfaces covering sensing blind areas for targets outside direct coverage. | Analytical plus simulation — a derived Cramer-Rao lower bound on DOA error together with simulation evaluation. | Arrival direction map (DoA) — recovering target DOAs at multiple IRSs without IRS-to-RRH channel knowledge, using only location information. | Mixed one-dimensional and two-dimensional atomic norm minimization for DOA extraction, plus a derived CRLB used as the performance yardstick. | Simulation results 'illustrate the effectiveness' of the scheme and the CRLB is derived to evaluate performance; no numeric error values, baselines or uncertainty appear in the abstract. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is that the proposed estimator recovers DOAs under missing channel knowledge, supported by an analytically derived bound plus simulation, which is a design appropriate to that claim.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — A bound and a simulation study are named, but the abstract reports no achieved error values or comparison curves, so interpretation of the effectiveness claim rests on unreached results. | ABSTRACT_ONLY | DOI 10.1109/jiot.2025.3570553 |
| S1-005 | Two-Stage DoA Estimation for ISAC System Based on a MIMO OFDM Radar | Huang, Zhengyu; Liu, Danpu; Zhang, Zhilong | 2024 | IEEE International Workshop on Radio Frequency and Antenna Technologies (iWRF&AT) | conference paper | Refereed (conference) | ISAC built on the standard MIMO-OFDM architecture and waveform, with base-station radar sensing. | Simulation — computed RMSE comparison of the proposed estimator against two named conventional estimators at matched computational cost. | Arrival direction map (DoA) — precise multi-target DoA estimation at low computational cost. | Two-stage MUSIC: a coarse user-direction estimate followed by refinement in a second stage. | RMSE for multi-target DoA estimation reduced by two orders of magnitude relative to MUSIC and DFT-compressed sensing at the same computational cost. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is a comparative accuracy-at-fixed-cost claim and the named design is a simulation study against exactly those estimators at matched cost, which fits the claim.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Adequate — A quantified outcome (two orders of magnitude RMSE reduction) is reported against two named baselines under a stated cost constraint, which supports the stated conclusion at abstract granularity. | ABSTRACT_ONLY | DOI 10.1109/iwrfat61200.2024.10594515 |
| S1-006 | ISAC Receiver Design: Joint DoA and Data Estimation in the Presence of Incomplete Signal Observations | Valiulahi, Iman; Masouros, Christos; AlaaEldin, Mahmoud; Alsusa, Emad A. | 2025 | IEEE Open Journal of Vehicular Technology | journal article | Refereed (journal) | ISAC receiver that must estimate the DOAs of several transmitters together with the communication data from only a subset of received space-time samples. | Analytical/convex plus numerical — semidefinite relaxations and an ADMM solver, with numerical results exploring feasibility. | Arrival direction map (DoA) — off-grid DoA estimation of K transmitters jointly with data detection under incomplete spatial and temporal sampling. | Convex formulation based on the dual of atomic norm minimization, Schur-complement semidefinite relaxations, and a fast ADMM algorithm. | Numerical results explore the feasibility of joint estimation with incomplete observations and report outperformance over classical DOA estimators; no numeric values or uncertainty appear in the abstract. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is that a convex off-grid estimator is feasible and better than classical estimators under missing samples, and the named design is numerical evaluation of the derived relaxations, which …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — Classical DOA estimators are named as baselines, but no metric values, sample-support conditions or uncertainty are reported, restricting interpretation of the outperformance claim. | ABSTRACT_ONLY | DOI 10.1109/ojvt.2025.3544148 |
| S1-007 | RIS-Based Beam Nulling for Robust Direction-of-Arrival Estimation | Wang, Yue; Li, Jianing; Ma, Jitong | 2026 | Cross Strait Radio Science and Wireless Technology Conference (CSRSWTC) | conference paper | Refereed (conference) | ISAC in complex electromagnetic environments where strong direct-path interference distorts the feature space for weak target echoes. | Simulation — RMSE evaluation at a stated 40 dB interference-to-noise ratio. | Arrival direction map (DoA) — robust DOA estimation under interference leakage and power masking at high INR. | Task-driven RIS spatial coding: matrix lifting with semidefinite relaxation to jointly optimize RIS phase responses for deep nulls toward the interferer. | Simulations reported to resolve target masking and significantly reduce DOA estimation RMSE at 40 dB INR; no numeric RMSE values, baseline curves or uncertainty appear in the abstract. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is that RIS nulling restores DOA accuracy under strong interference; the named design is simulation at a specified INR regime, which matches that claim type.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — A metric (RMSE) and an operating regime (40 dB INR) are named, but no magnitudes or comparison curves are reported, so the size of the improvement cannot be checked from the abstract. | ABSTRACT_ONLY | DOI 10.1109/csrswtc71154.2026.11669568 |
| S1-008 | Joint DOA Estimation and Communication: Nonlinear-Resilient CE-OFDM for ISAC Systems | Cheng, Yijia; Li, Jianguo; Liang, Bizheng; Wang, Peng; Ding, Xuhui; Bu, Xiangyuan; Yang, Kai | 2026 | IEEE Vehicular Technology Conference | conference paper | Refereed (conference) | ISAC with constant-envelope OFDM transmission through a solid-state power amplifier, aimed at high-power wideband joint operation. | Simulation under SSPA nonlinearity, comparing CE-OFDM against conventional OFDM. | Arrival direction map (DoA) — DOA estimation that survives amplifier nonlinearity while preserving communication spectral efficiency. | CE-OFDM waveform plus IMVDR, which applies MVDR per frequency bin and fuses spatial spectra incoherently through the incoherent signal subspace method. | Simulation reports lower bit error rate and higher DOA accuracy than conventional OFDM at large modulation index; no numeric BER or angular-error values appear in the abstract. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is a waveform-level comparative advantage under amplifier nonlinearity, and the design named is simulation under that nonlinearity against conventional OFDM, which fits the claim.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — Two metrics (BER, DOA accuracy) and one named baseline (conventional OFDM) are given, but no magnitudes or uncertainty, restricting interpretation of the claimed advantage. | ABSTRACT_ONLY | DOI 10.1109/vtc2026-spring68026.2026.11757271 |
| S1-009 | Secure Beamforming for RIS-Aided ISAC System With CRB Minimization | Yang, Shuo; Qi, Chenhao; Ci, Wei; Luo, Wu | 2025 | IEEE Communications Letters | journal article | Refereed (journal) | RIS-aided ISAC in which the sensing target is also a potential eavesdropper, so sensing accuracy and secrecy are coupled. | Numerical/simulation — numerical results reported for the proposed penalty-based algorithm. | Arrival direction map (DoA) — minimizing the worst-case CRB of the eavesdropper's two-dimensional DOA estimation while meeting user and eavesdropping SINR constraints. | Joint transmit-beamforming and RIS phase-shift design solved by a penalty dual decomposition algorithm. | Numerical results 'demonstrate the effectiveness' of the algorithm; the objective (worst-case CRB) is defined but no achieved CRB values, baselines or uncertainty appear in the abstract. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is that the joint design is effective under the stated constraints, and the named design is numerical evaluation of the derived algorithm, which fits an algorithmic claim of this type.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Not accessed — The abstract reports only that effectiveness was demonstrated, naming no baseline and no value, so the assessment content that would support the conclusion lies in the unreached results section. | ABSTRACT_ONLY | DOI 10.1109/lcomm.2025.3562748 |
| S1-010 | Pathway to Coherent Phase Acquisition in Multi-Channel USRP SDRs for Direction of Arrival Estimation | Xhafa, Alda; Fabra, Fran; López-Salcedo, José A.; Seco‐Granados, Gonzalo; Lapin, Ivan | 2023 | International Conference on Software Defined Systems (SDS) | conference paper | Refereed (conference) | Multi-channel Universal Software Radio Peripheral SDR platforms used for 5G positioning and ISAC direction-of-arrival work. | Testbed/experimental — hardware measurements of inter-channel phase differences across several USRP models, reported as practical guidelines. | Arrival direction map (DoA) — achieving coherent phase reception between RF channels, the practical precondition for DoA estimation on commodity SDR hardware. | A set of practical guidelines for phase coherence and host-throughput, plus a feature and phase-difference comparison across USRP models. | Comparison of USRP models in terms of inter-channel phase differences and a guideline set; the abstract reports no numeric phase-error values, measurement conditions or uncertainty. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is a practical-hardware claim about achieving phase coherence, and the named design is measurement of inter-channel phase differences on real SDRs, which fits that claim type.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Not accessed — Only the comparison dimension (phase differences) is named; no measured values, conditions or uncertainty appear in the abstract, so the assessment sits in the unreached body. | ABSTRACT_ONLY | DOI 10.1109/sds59856.2023.10329093 |
| S1-011 | Direct Covariance-to-Beamformer Mapping for Low-Latency Hybrid ISAC Beamforming with Subsequent DoA Estimation | S., Anjali K.; Panda, Manoj Kumar; Singh, Chandramani | 2026 | arXiv (Cornell University) | preprint | Not refereed (preprint at accessed version) | Hybrid ISAC beamforming pipeline in which beam adaptation latency limits operation in dynamic environments. | Simulation/learning evaluation on a stated evaluation platform, comparing against three named pipeline baselines. | Arrival direction map (DoA) — removing the explicit DoA-estimation stage from the beamforming pipeline while keeping DoA accuracy competitive. | BFDNN, a compact regression network mapping covariance-matrix features directly to hybrid beamforming weights, with target directions then inferred from the radiation pattern. | 25-30 times lower beamforming prediction latency, comparable beam patterns, higher effective spectral efficiency than MUSIC, classification-DNN and regression-DNN pipelines, and competitive DoA accuracy. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is a latency and spectral-efficiency advantage over specified pipelines on an evaluated platform, and the named design is comparative evaluation against those pipelines, which fits it.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Adequate — Quantified latency reduction, named baselines, and an explicit statement that DoA accuracy is only indirectly inferred and competitive rather than superior, which supports the stated conclusion … | ABSTRACT_ONLY | DOI 10.48550/arxiv.2611.01694 |
| S1-012 | Joint Waveform and Beamforming Design in RIS-ISAC Systems: A Model-Driven Learning Approach | Jiang, Peng; Li, Ming; Liu, Rang; Wang, Wei; Liu, Qian | 2025 | IEEE Transactions on Communications | journal article | Refereed (journal) | RIS-ISAC system with symbol-level precoding operating in a cluttered environment, for both target detection and DoA estimation tasks. | Simulation — simulated verification of communication and sensing performance plus measured execution time. | Arrival direction map (DoA) — jointly designing SLP waveforms and RIS passive beamforming to minimize the CRB for DoA estimation (and maximize radar SINR for detection) under communication QoS. | Model-driven learning that unfolds the iterative ADMM solver, with two joint design algorithms for the detection and DoA tasks. | Simulation verifies satisfactory communication and sensing performance with substantial computational-complexity reduction reflected in average execution time; no numeric SINR, CRB or time values appear in the abstract. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is that unfolding ADMM retains performance while cutting complexity, and the named design is simulation with execution-time measurement, which fits that claim.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — Performance criteria and a complexity metric are named with an implicit solver baseline, but no reported values appear, so the size of the claimed complexity reduction cannot be checked from the … | ABSTRACT_ONLY | DOI 10.1109/tcomm.2025.3535869 |
| S1-013 | Channel Feature Projection Clustering Based Joint Channel and DoA Estimation for ISAC Massive MIMO OFDM System | Xu, Kui; Xia, Xiaochen; Li, Chunguo; Wei, Chen; Xie, Wei; Shi, Yue | 2023 | IEEE Transactions on Vehicular Technology | journal article | Refereed (journal) | ISAC massive MIMO-OFDM system performing joint channel-state-information and direction-of-arrival estimation. | Simulation — comparison against named channel-estimation and DOA-estimation baselines and their spatial-smoothing variants. | Arrival direction map (DoA) — joint CSI and DoA estimation that improves on both classical channel estimators and subspace DOA estimators. | Channel feature projection clustering: spatial-delay coarse channel estimation, angular-domain coarse DoA estimation, angular-subspace-pruning CSI refinement, and angular-domain clustering DoA refinement. | Simulation shows the scheme outperforms LS and LMMSE channel estimation and MUSIC, ESPRIT and spatial-smoothing DoA methods; no numeric error values or uncertainty appear in the abstract. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is comparative superiority over specified classical estimators, and the named design is simulation against exactly those baselines, which fits it.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — Five named baseline families are compared, but no magnitudes, SNR ranges or uncertainty are reported, so the size of the advantage cannot be judged from the abstract. | ABSTRACT_ONLY | DOI 10.1109/tvt.2023.3325332 |
| S1-014 | System Concept and Demonstration of Bistatic MIMO-OFDM-Based ISAC | Oliveira, Lucas Giroto de; Long, Xueyun; Karle, Christian; Erdem, Umut Utku; Jeong, Taewon; Bekker, Elizabeth; Li, Yueheng; Zwick, Thomas; Nuß, Benjamin | 2025 | IEEE Transactions on Radar Systems | journal article | Refereed (journal) | Bistatic MIMO-OFDM ISAC cellular deployment at 27.5 GHz with beamforming at both transmitter and receiver. | Testbed/measurement — a 4x8 MIMO measurement setup at 27.5 GHz used to validate the system concept and the distributed synchronization approach. | Arrival direction map (DoA) — enabling DoA estimation by ensuring coherence among distributed receive channels without full-duplex hardware. | System concept with Tx and Rx beamforming, a distributed synchronization concept for receive-channel coherence, an ISAC processing chain including digital pre-distortion and receiver calibration. | Measurement results from the 4x8 setup are presented to validate the system and synchronization concepts; the abstract names no error metric, baseline or numeric outcome. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is a demonstration claim about a bistatic system concept and its synchronization, and the named design is a hardware measurement campaign at 27.5 GHz, which fits that claim type.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Not accessed — The abstract says results are presented to validate the concept but names no metric, baseline or value, so assessment content lies in the unreached results section. | ABSTRACT_ONLY | DOI 10.1109/trs.2025.3645386 |
| S1-015 | On Estimation of Angles of Arrival in Monostatic ISAC Without Instantaneous Transmit CSI | Sams, Ataher; Bari, Simone Di; Smida, Besma; Devroye, Natasha; Tuninetti, Daniela; Taricco, Giorgio | 2025 | arXiv (Cornell University) | preprint | Not refereed (preprint at accessed version) | Monostatic ISAC base station that has only statistical CSI of the communication user rather than instantaneous transmit CSI. | Analytical — Bayesian Cramer-Rao bound framework with derived achievable BCRB-rate trade-off regions. | Arrival direction map (DoA) — multi-target AoA estimation while communicating with one of the targets under statistical-CSI conditions. | BCRB characterization under an MMSE criterion plus transmission strategies that share power across sensing and communication beams over a coherence time. | Derived trade-off regions and beam-allocation conclusions: principal-eigenvector allocation minimizes individual AoA errors while balanced allocation optimizes joint estimation at the cost of individual accuracy; stated qualitatively with no numeric curves in the abstract. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is an analytical statement about achievable trade-off regions, and the named design is a Bayesian bound derivation, which is the appropriate instrument for that claim type.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — The conclusions are bound-based qualitative statements; the abstract reports no computed trade-off curves, parameter settings or numeric comparison, so magnitude claims cannot be examined from the … | ABSTRACT_ONLY | DOI 10.48550/arxiv.2510.08793 |
| S1-016 | Sparse Bayesian Learning-Based Grating Lobe Suppression for DoA Estimation in Mobile ISAC Networks | Huang, Chenglin; Liu, Kaikai; Tian, Zengshan; Wang, Jiacheng; Yuan, Weijie | 2026 | IEEE Transactions on Mobile Computing | journal article | Refereed (journal) | Mobile ISAC networks such as vehicular networks, using commercial 5G picocell equipment with wider-than-half-wavelength antenna spacing. | Mixed — simulation of the differential frequency array and off-grid estimator plus prototype experiments based on 5G picocells. | Arrival direction map (DoA) — suppressing grating lobes and restoring DoA accuracy when antenna spacing is wide and the platform moves. | Differential frequency array model exploiting grating-lobe variation across OFDM subcarriers, with an off-grid DoA estimator based on sparse Bayesian learning. | Simulation shows effective grating-lobe suppression and significantly improved DoA accuracy; prototype experiments confirm feasibility in practical mobile scenarios. No numeric error values appear in the abstract. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim combines an algorithmic improvement with practical feasibility, and the named design covers both simulation and a 5G-picocell prototype, which is proportionate to a feasibility claim.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — Accuracy improvement and feasibility are asserted with metrics named but no reported values, uncertainty or prototype error figures in the abstract. | ABSTRACT_ONLY | DOI 10.1109/tmc.2025.3637536 |
| S1-017 | A Robust DOA Estimation Method of Vortex Electromagnetic Waves for ISAC Systems | Gu, Peng; Wang, Haiyang; Gong, Yanyun; Yao, Zhicheng; Liu, Haochen; Shi, Jincheng | 2026 | IEEE/CIC International Conference on Communications in China (ICCC) | conference paper | Refereed (conference) | 6G ISAC azimuth sensing with orbital-angular-momentum vortex waves generated by a uniform circular array under non-ideal array conditions. | Simulation — extensive Monte Carlo evaluation against a derived Cramer-Rao lower bound and three named estimators. | Arrival direction map (DoA) — azimuth estimation when mutual coupling and gain-phase mismatch destroy the modal orthogonality that vortex-wave DOA relies on. | Robust sparse Bayesian learning with embedded self-calibration: an equivalent modal-domain mismatch matrix, hierarchical Gaussian-inverse-Gamma priors, EM updates with gradient-ascent error refinement. | Monte Carlo results report RMSE close to the CRLB, reliable resolution of closely spaced dual targets, and clear outperformance of FFT, MUSIC and ideal SBL under impairments. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is accuracy under array impairments, and the named design is Monte Carlo simulation benchmarked against a derived bound and three named estimators, which fits that claim.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Adequate — A bound-relative quantitative claim plus three named baselines and a stated resolution case support the conclusion at abstract granularity, with the caveat that no explicit numbers are quoted. | ABSTRACT_ONLY | DOI 10.1109/iccc70295.2026.11680413 |
| S1-018 | Quantum-Enhanced DRL Optimization for DoA Estimation and Task Offloading in ISAC Systems | Paul, Anal; Singh, Keshav Kumar; Kaushik, Aryan; Li, Chih–Peng; Dobre, Octavia A.; Renzo, Marco Di; Duong, Trung Q. | 2024 | IEEE Journal on Selected Areas in Communications | journal article | Refereed (journal) | Military surveillance ISAC system that must estimate DoA and offload computational tasks under ultra-reliable low-latency requirements. | Simulation — 'comprehensive simulations' of a quantum-aided actor-critic framework against two named DRL baselines. | Arrival direction map (DoA) — improving DoA accuracy and offloading decisions when high-dimensional state spaces hamper classical DRL convergence. | Quantum-aided deep reinforcement learning with quantum circuits used for policy representation, encoding states and actions into quantum states within an actor-critic loop. | Reports 91.66% and 82.61% DoA-accuracy improvement over existing DRL algorithms and 43.09% / 32.35% lower offloading latency versus DDPG and PPO. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Limited — A quantum-advantage claim is compared only through unexplained simulations, with no stated scenario, hardware model or quantum-resource accounting, so the stated design does not visibly carry the …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — Large percentage gains against DDPG and PPO are reported without the definition of DoA accuracy used, the test conditions, or any uncertainty, so the magnitudes cannot be interpreted. | ABSTRACT_ONLY | DOI 10.1109/jsac.2024.3460061 |
| S1-019 | Parameter Estimation for Energy-Efficient 1-bit Bi-Static ISAC Network | Yu, Puxi; Ma, Dingyou; Zhang, Qixun; Feng, Zhiyong | 2026 | IEEE Transactions on Green Communications and Networking | journal article | Refereed (journal) | Low-cost, energy-efficient bi-static ISAC network with one-bit micro receiving nodes covering sensing blind spots for low-altitude-economy applications. | Analytical plus simulation — a derived CRLB and simulated validation under practical settings. | Arrival direction map (DoA) — DOA, delay, Doppler and frequency-offset estimation under one-bit quantization and clock asynchronism between transmitter and receiver. | One-bit MUSIC for DOA, spatial coherent accumulation aided by the DOA estimate, compressive-sensing delay and timing-offset estimation, then Doppler and carrier-offset extraction, with no dedicated reference path. | Reports that the optimization result reaches the CRLB and that sensing range extends from 400 m to 900 m (125% increase) in practical-setting simulation. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is attainable accuracy under one-bit quantization and asynchronism, and the named design is a bound derivation plus simulation under practical settings, which fits it.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Adequate — A bound-relative result and a quantified range extension are reported for a stated simulation setting, giving a concrete, checkable outcome at abstract granularity. | ABSTRACT_ONLY | DOI 10.1109/tgcn.2026.3650899 |
| S1-020 | Joint Transmit/Receive Antenna Selection and Beamforming Design for ISAC Systems | Liu, Rang; Li, Ming; Liu, Qian | 2023 | Globecom | conference paper | Refereed (conference) | Mono-static ISAC system choosing which antennas transmit and which receive, instead of a fixed even split. | Simulation — simulated evaluation of the alternating algorithm against the conventional fixed allocation strategy. | Arrival direction map (DoA) — minimizing DoA-estimation RMSE subject to communication SINR, power budget and antenna-selection constraints. | Joint antenna selection and transmit-beamforming design solved by an alternating ADMM plus majorization-minimization algorithm with matrix transformations. | Simulation confirms that flexible antenna allocation yields lower DoA RMSE and that the joint design algorithm is effective; no numeric RMSE values, baseline figures or uncertainty appear in the abstract. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is that flexible allocation beats fixed allocation on DOA RMSE, and the named design is simulation of both strategies, which fits it.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — RMSE is named and the fixed-allocation strategy is the comparison target, but no magnitudes or conditions are reported, restricting interpretation of the improvement. | ABSTRACT_ONLY | DOI 10.1109/globecom54140.2023.10437147 |
| S1-021 | Robust ISAC based framework for location estimation and target detection in 6G networks | Soni, Lav; Taneja, Ashu; Alqahtani, Nayef; Alqahtani, Jarallah | 2026 | PLoS ONE | journal article | Refereed (journal) | Centralized C-RAN ISAC framework for 6G networks with multiple transmit/receive access points carrying uniform linear arrays, aimed at IoT and autonomous systems. | Simulation — evaluated localization MSE and detection probability across receiver counts, sample counts and SNR values under LoS and NLoS channels. | Arrival direction map (DoA) — cooperative localization combining TOA, TDOA and DOA plus radar detection by hypothesis testing. | Hybrid LoS/NLoS signal model, TOA/TDOA/DOA cooperative localization, and hypothesis-testing detection with Swerling target models. | Reports an 8.75 dB gain at 10 dB SNR for DOA-based localization when receivers increase from 5 to 10, detection-probability gains of 15 dB (Swerling-1) and 20 dB (Swerling-2), and sensitivity to noise standard deviations. | Not accessed — no author-declared limitation in the abstract; abstract-level scope note: all reported gains come from simulation, while the closing claim covers deployable 6G IoT systems. | **E**: Limited — The quantitative claims are simulation results, yet the abstract closes with a scalability claim for 6G IoT networks and autonomous systems that the named design does not substantiate at abstract …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Adequate — Quantified gains are reported against varied receiver counts, sample counts and SNR, with the noise-sensitivity parameters stated, which is proportionate to the stated conclusion. | ABSTRACT_ONLY | DOI 10.1371/journal.pone.0337050 |
| S1-022 | Feedback-Free Jamming Cognition for ISAC | He, Zhenyao; Liu, Ying; Zhang, Yusi; Shen, Hong; Xu, Wei | 2026 | IEEE Vehicular Technology Conference | conference paper | Refereed (conference) | ISAC base station subject to power-adaptive jamming, with users at spatially separated receivers that would otherwise have to report local jamming power. | Simulation — simulation results reported for the jamming-cognition strategy. | Arrival direction map (DoA) — two-dimensional DOA estimation of the jammer plus geometric localization, so per-user jamming impact can be inferred without real-time feedback. | GLRT-based jamming-activity detectors at the base station and users, a low-complexity 2D-DOA estimator, geometric jammer localization, and a distance-based power-scaling law. | Simulation results 'validate the accuracy and effectiveness' of the strategy; no metric values, baselines or uncertainty appear in the abstract. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is that a feedback-free cognition chain is accurate and effective, and the named design is simulation of that chain, which fits an algorithmic-system claim of this type.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Not accessed — No metric, baseline or value is named beyond the qualitative phrases accuracy and effectiveness, so the assessment content lies in the unreached results section. | ABSTRACT_ONLY | DOI 10.1109/vtc2026-spring68026.2026.11756750 |
| S1-023 | Sensing-Assisted Secure Beamforming for RIS-Enabled ISAC With Leakage Suppression | Zhao, Hongbo; Wu, Menghan; Wang, Dawei; Guizani, Mohsen; Leung, Victor C. M. | 2026 | IEEE Transactions on Wireless Communications | journal article | Refereed (journal) | RIS-enabled ISAC where sensing targets inside the communication coverage can act as eavesdroppers. | Simulation — simulated verification plus convergence and complexity analysis of the proposed solver. | Arrival direction map (DoA) — target DoA estimation feeding a CRB-based sensing-accuracy evaluation, used to suppress angular-domain information leakage while trading communication rate against sensing CRB. | Closed-loop RIS cascaded CSI estimation, target DoA estimation and CRB evaluation; an angular-domain information-leakage metric; joint rate and CRB optimization by PDD-augmented alternating optimization. | Reports up to 21.3% communication-rate improvement and 5.2% CRB reduction versus conventional schemes, with convergence and complexity analysis of the accelerated solver. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is a quantitative rate and CRB advantage of a specific solver, and the named design is simulation against conventional schemes plus convergence analysis, which fits it.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Adequate — Percent-level gains against named conventional schemes plus a leakage-suppression mechanism and convergence analysis give a checkable, proportionate outcome for the stated conclusion. | ABSTRACT_ONLY | DOI 10.1109/twc.2026.3695639 |
| S1-024 | A RIS-Based Vehicle DOA Estimation Method With Integrated Sensing and Communication System | Chen, Zhimin; Chen, Peng; Guo, Ziyu; Zhang, Yudong; Wang, Xianbin | 2023 | IEEE Transactions on Intelligent Transportation Systems | journal article | Refereed (journal) | Intelligent-transportation ISAC in which a reconfigurable intelligent surface passively senses a vehicle's direction using a receiver with only one full-functional channel. | Simulation plus a derived CRLB; multiple measurements are synthesized by controlling the RIS reflection matrix. | Arrival direction map (DoA) — vehicle DOA estimation on a single-channel receiver in the presence of communication interference, with sensing-node placement compared via CRLB. | Atomic-norm-based interference removal and sparse reconstruction, measurement-matrix optimization for SINR, and a Hankel-based MUSIC estimator, with CRLB derivation. | Simulation shows better DOA estimation performance and CRLBs are shown for different sensing-node distributions; the abstract reports no numeric error values or uncertainty. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is single-channel DOA accuracy under interference, and the named design is simulation with a derived CRLB, which fits that claim type.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — A bound and comparison distributions are named, but no achieved error values or comparison magnitudes appear in the abstract, restricting interpretation of the improvement. | ABSTRACT_ONLY | DOI 10.1109/tits.2023.3330172 |
| S1-028 | On the Trade-off Between Angle of Arrival and Symbol Estimation in Bistatic ISAC Systems Using Unitary Signaling | Fodor, Sebastian; Fodor, Gábor; Telek, Miklós | 2024 | IEEE Transactions on Communications | journal article | Refereed (journal) | Uplink of a bistatic ISAC system using unitary constant-envelope signaling and pilot-based channel estimation while a sensing signal is transmitted simultaneously. | Analytical — classical CRB and Bayesian CRB derivations plus ISAC-aware MMSE receivers under deterministic and stochastic snapshot models. | Arrival direction map (DoA) — joint AoA and transmitted-symbol estimation, comparing deterministic and stochastic snapshot models that are rarely compared in ISAC. | Classical and Bayesian CRB derivations, ISAC-aware MMSE receivers for both models, and an analysis of the sensing-communication power-allocation trade-off under each waveform assumption. | Shows the fundamental sensing-communication power trade-off is expressed differently in the deterministic and stochastic models; conclusions are analytical and the abstract reports no numerical study. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is a model-comparison statement about derived bounds, and the named design is the corresponding bound and receiver derivation, which is the appropriate instrument for that claim.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — The central comparative conclusion is analytic with no reported numerical validation in the abstract, so the practical weight of the model-dependent trade-off cannot be judged from the inspected text. | ABSTRACT_ONLY | DOI 10.1109/tcomm.2024.3519520 |
| S1-029 | Learning-Based One-Bit Direction of Arrival Estimation with Mutual Coupling | Azhdari, Yasin; Farhang, Mahmoud | 2026 | Iranian Journal of Science and Technology Transactions of Electrical Engineering | journal article | Refereed (journal) | Resource-constrained hardware with one-bit quantization and mutual coupling, motivated by massive MIMO, satellite, automotive radar, sonar and biomedical uses. | Simulation — data-driven comparison of several learning architectures against established learning-based and conventional algorithms. | Arrival direction map (DoA) — DOA estimation for low-complexity, low-power hardware under mutual coupling and one-bit quantization. | Comparison of a fully connected network, a CNN, an encoder/decoder architecture, and a proposed network architecture tailored to one-bit DOA estimation. | Reports that the learned estimator shows improved performance against established learning-based and conventional algorithms; no metric, magnitude or uncertainty appears in the abstract. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is that a task-specific architecture improves one-bit DOA estimation, and the named design is comparative simulation across architectures, which fits that claim.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Not accessed — No metric, baseline value or quantitative result is stated beyond 'improved performance', so assessment content would be in the unreached results section. | ABSTRACT_ONLY | DOI 10.1007/s40998-026-01103-5 |
| S1-034 | A G-MUSIC Algorithm for Angle-of-Arrival Estimation in ISAC Networks | Equi, Julia; Fodor, Gábor | 2025 | IEEE International Mediterranean Conference on Communications and Networking (MeditCom) | conference paper | Refereed (conference) | Bistatic sensing by multi-antenna cellular base stations that simultaneously serve communication user equipment emitting inside the sensing area. | Simulation — simulated comparison against the traditional MUSIC algorithm across sample-support regimes. | Arrival direction map (DoA) — separating closely spaced sensing targets and communication UEs when the number of time samples is comparable to or smaller than the number of receive antennas. | A generalized MUSIC variant tailored to ISAC, designed to remain consistent under low sample support. | Simulation shows superior performance to traditional MUSIC, especially at low sample support, including separating targets and UEs that traditional MUSIC fails to resolve. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is a sample-support robustness advantage over MUSIC, and the named design is simulation across those regimes against that baseline, which fits it.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — A single named baseline and the operating regime are given, but no resolution probabilities, error magnitudes or uncertainty appear in the abstract. | ABSTRACT_ONLY | DOI 10.1109/meditcom64437.2025.11104486 |
| S1-042 | Direction of Arrival Estimation Through Joint Phase-Time Arrays | Ueda, Kyohei; Adachi, Koichi | 2025 | International Conference on Information Networking | conference paper | Refereed (conference) | Private 5G deployments where neighbouring operators must suppress mutual interference, using analog beamforming with joint phase-time arrays. | Simulation — computer simulation of the proposed estimator. | Arrival direction map (DoA) — estimating the DoA of an interfering signal accurately enough to support interference suppression between adjacent operators. | A DoA estimation method built on the joint phase-time array, a form of analog beamforming. | Computer simulation shows DoA estimation accuracy of 2 degrees at the 90th percentile. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is an accuracy level achievable by the proposed beamforming-based estimator, and the named design is computer simulation of that estimator, which fits it.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Adequate — A quantified accuracy statement with a stated percentile is reported, which supports the stated accuracy claim at abstract granularity, though no baseline is named. | ABSTRACT_ONLY | DOI 10.1109/icoin63865.2025.10993167 |
| S1-043 | Experimental Validation of an SDR-Based Direction of Arrival Estimation Testbed | Sheremet, Nikita; Fokin, Grigoriy A. | 2026 | Information | journal article | Refereed (journal) | Low-cost software-defined-radio testbed formed from two dual-channel USRP B210 boards with Metronome synchronization, giving a four-element antenna array. | Testbed/experiment — measured angle-of-arrival stability and two-source resolution from the assembled hardware. | Arrival direction map (DoA) — building coherent multi-channel DoA capability without expensive multichannel SDR hardware. | Hardware integration with Metronome frequency/time synchronization and UHD-based software modules for amplitude-phase processing, with MUSIC applied to the synchronized samples. | Measured AoA standard deviation not exceeding 0.4 degrees, and two-source resolution of 16.1 degrees against a 25.6 degree half-power beamwidth. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is that a low-cost SDR build supports stable DoA estimation, and the named design is measurement on the assembled testbed, which fits that practical claim.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Adequate — Reported stability and resolution figures are compared against the array half-power beamwidth, giving a concrete and proportionate outcome for the stated claim. | ABSTRACT_ONLY | DOI 10.3390/info17040313 |
| S1-049 | Integrated Sensing and Communication with Millimeter Wave Full Duplex Hybrid Beamforming | Islam, Md Atiqul; Alexandropoulos, George C.; Smida, Besma | 2022 | Not retrieved | preprint | Not refereed (preprint at accessed version) | mmWave in-band full-duplex massive MIMO base station with hybrid analog/digital beamforming serving a downlink multi-antenna user while sensing radar targets. | Simulation — simulated evaluation using 5G OFDM waveforms. | Arrival direction map (DoA) — joint DoA, range and velocity estimation with the same waveform used for communication, while managing self-interference. | A sensing algorithm for DoA, range and velocity plus a joint optimization of A/D transmit and receive beamformers and self-interference cancellation. | Simulation verifies high-precision DoA, range and velocity estimation for multiple targets while maximizing downlink rate; no numeric error values or uncertainty appear in the abstract. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is simultaneous sensing precision and rate under full duplex, and the named design is simulation with 5G OFDM waveforms, which fits that claim type.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — Three metrics and a rate objective are named, but only qualitative verification is reported, so the precision claim cannot be checked from the abstract. | ABSTRACT_ONLY | arXiv 2201.05240 |
| S1-051 | Toward Quantum-Enhanced ISAC: Active-RIS-Aided Integrated Sensing and Communication with Rydberg Atomic Receivers | Jeon, Hong-Bae; Moon, Hyung-Joo; Kim, Yonghwi | 2026 | Not retrieved | preprint | Not refereed (preprint at accessed version) | Active-RIS-aided ISAC with Rydberg atomic receivers, exploiting magnitude-only real-domain observations for quantum-enhanced sensing. | Analytical plus numerical — closed-form CRB derivation for DoA estimation and numerical evaluation of the joint design. | Arrival direction map (DoA) — minimizing the DOA CRB under RARE-specific SINR and active-RIS power constraints. | Unified ISAC model with a closed-form CRB, then alternating optimization combining semidefinite relaxation for beamforming and majorization-minimization for the active RIS. | Numerical results show significant gains over conventional RF-based designs and performance close to a radar-only benchmark; no numeric values appear in the abstract. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is that the RARE-aware design improves the CRB relative to RF designs, and the named design is bound derivation plus numerical comparison, which fits it.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — Two comparison targets (conventional RF designs, radar-only benchmark) are named without magnitudes, conditions or uncertainty, restricting interpretation of the gain. | ABSTRACT_ONLY | arXiv 2606.17641 |
| S1-053 | Multi-Target Two-way Integrated Sensing and Communications with Full Duplex MIMO Radios | Talha, Muhammad; Smida, Besma; Islam, Md Atiqul; Alexandropoulos, George C. | 2023 | Not retrieved | preprint | Not refereed (preprint at accessed version) | Full-duplex MIMO ISAC system with multiple targets, one downlink user and one uplink user. | Simulation — simulated evaluation with an OFDM waveform. | Arrival direction map (DoA) — DoA, range and velocity estimation for each target while improving both downlink and uplink SINR and limiting self-interference. | A communication-centric sensing algorithm plus joint A/D beamformer optimization and a null-space-projection approach for uplink rate improvement. | Simulation shows accurate radar parameter estimation with improved downlink and uplink rates; no numeric values, baselines or uncertainty appear in the abstract. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is simultaneous accurate estimation and improved rates, and the named design is OFDM simulation of the joint design, which fits that claim.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — Estimation accuracy and both rates are named as criteria but no magnitudes or comparison values are reported, so the improvement cannot be sized from the abstract. | ABSTRACT_ONLY | arXiv 2312.10345 |
| S1-054 | Generative AI for Integrated Sensing and Communication: Insights from the Physical Layer Perspective | Wang, Jiacheng; Du, Hongyang; Niyato, Dusit; Kang, Jiawen; Cui, Shuguang; Shen, Xuemin; Zhang, Ping | 2023 | Not retrieved | preprint | Not refereed (preprint at accessed version) | Physical layer of ISAC systems, considering generative-AI support for tasks such as channel estimation and near-field sensing. | Mixed — expository overview plus a diffusion-model case study on near-field DOA estimation with a uniform linear array and spacing beyond half a wavelength. | Arrival direction map (DoA) — whether a diffusion-model approach can estimate near-field DOA where far-field assumptions fail. | Overview of generative-AI families for ISAC physical layer tasks, with a diffusion-model-based DOA estimator as the worked case study. | The case study reports a mean square error of 1.03 degrees for near-field DOA estimation; the broader GAI-for-ISAC claims remain expository. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The article's claim is expository plus illustrative, and the named design (overview with one case study) matches an insights article rather than an empirical claim.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — A single case-study error value is reported with no baseline, SNR condition or uncertainty, so it illustrates rather than substantiates the general claims about GAI for ISAC. | ABSTRACT_ONLY | arXiv 2310.01036 |
| S1-055 | Multi-Target Integrated Sensing and Communications in Massive MIMO Systems | Topal, Ozan Alp; Demir, Özlem Tuğfe; Björnson, Emil; Cavdar, Cicek | 2024 | Not retrieved | preprint | Not refereed (preprint at accessed version) | Monostatic multi-target massive MIMO ISAC system that must meet user-equipment rate requirements while sensing several targets. | Simulation — comparison of several precoding schemes in sensing performance and complexity. | Arrival direction map (DoA) — minimizing the sum of CRLBs of multi-target DOA estimates under rate constraints, and how resource sharing should be organised. | Several precoding schemes including sensing-focused precoding with communication power allocation, plus time-sharing versus time-division analysis. | Sensing-focused precoding with power allocation achieves near-optimal performance with 20 times lower complexity than joint precoding, and time-sharing outperforms simple time division. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is a performance-complexity trade-off among precoding schemes, and the named design is simulation comparing those schemes, which fits it.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Adequate — A quantified complexity ratio and a comparative near-optimality statement against a named joint-precoding reference support the stated conclusion at abstract granularity. | ABSTRACT_ONLY | arXiv 2410.22532 |
| S1-056 | Performance Trade-off of Integrated Sensing and Communications for Multi-User Backscatter Systems | Tian, Yuanming; Wang, Dan; Huang, Chuan; Zhang, Wei | 2024 | Not retrieved | preprint | Not refereed (preprint at accessed version) | Multi-user backscatter communication system where a multi-antenna ISAC transmitter powers passive backscatter devices and the receiver senses and communicates from their backscattered signals. | Analytical plus numerical — closed-form CRB from the Fisher information matrix and numerical illustration of the resulting trade-off. | Arrival direction map (DoA) — trade-off between localization accuracy, measured by the CRB on delay and DoA of backscattered signals, and the sum backscatter rate. | Fisher-information-matrix derivation of the CRB, then CRB minimization under a rate constraint transformed into a convex problem via fractional programming and the Schur complement. | Numerical results reveal the CRB versus sum-rate trade-off achieved by the proposed method; no numeric values or uncertainty appear in the abstract. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is that a specific convex reformulation characterizes the localization-communication trade-off, and the named design is bound derivation plus numerical illustration, which fits it.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — The trade-off is reported qualitatively with no numeric frontier, operating points or uncertainty in the abstract. | ABSTRACT_ONLY | arXiv 2406.01331 |
| S1-057 | STARS Enabled Integrated Sensing and Communications | Wang, Zhaolin; Mu, Xidong; Liu, Yuanwei | 2022 | Not retrieved | preprint | Not refereed (preprint at accessed version) | Simultaneously transmitting and reflecting intelligent surface ISAC framework that divides space into a sensing space and a communication space, with sensors mounted at the surface. | Analytical plus numerical — derived CRB of two-dimensional DOA estimation and numerical evaluation of several design variants. | Arrival direction map (DoA) — minimizing the 2D-DOA CRB of the sensing target under a minimum communication requirement for both independent and coupled phase-shift models. | Sensing-at-STARS structure, transformation of CRB minimization into a modified Fisher-information-matrix optimization, a double-loop penalty-dual-decomposition algorithm (independent shifts) and a low-complexity alternating algorithm (coupled shifts). | Numerical results show STARS beats conventional RIS in CRB under communication constraints, coupled and independent models perform comparably in stated regimes, passive-element growth beats sensor growth, and a practical 2D ML estimator achieves high accuracy. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim set covers bound improvement, model comparison and estimator viability, and the named design combines an analytical bound with numerical evaluation of each claim, which fits it.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Adequate — Several discrete, checkable findings are reported against named baselines (conventional RIS, coupled versus independent models), giving a proportionate assessment base at abstract granularity. | ABSTRACT_ONLY | DOI 10.1109/TWC.2023.3245297 |
| S1-058 | Multi-IRS-Enabled Integrated Sensing and Communications | Fang, Yuan; Zhang, Siyao; Li, Xinmin; Yu, Xianghao; Xu, Jie; Cui, Shuguang | 2023 | Not retrieved | preprint | Not refereed (preprint at accessed version) | Multi-IRS ISAC deployment serving line-of-sight-blocked areas, with semi-passive uniform-linear-array surfaces that carry dedicated sensors and also serve communication users. | Analytical — closed-form CRB derivations for point and extended target models, used as optimization objectives. | Arrival direction map (DoA) — DoA estimation of each target (point case) or full target-response-matrix estimation (extended case) under max-CRB fairness across surfaces. | Closed-form CRBs for both target models, then joint transmit and reflective beamformer optimization under SINR, power and unit-modulus constraints. | Derives CRB scaling laws, including DoA CRB inversely proportional to the cubic of the per-surface sensor count for point targets and response-matrix CRB proportional to sensor count for extended targets; no numerical study is reported in the abstract. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claims are analytical scaling statements for the two target models, and the named design is closed-form CRB derivation, which is the appropriate instrument for them.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — Scaling laws are stated but the abstract reports no numerical optimization results or comparison against alternative designs, so the practical significance cannot be judged from the inspected text. | ABSTRACT_ONLY | arXiv 2307.02242 |
| S1-059 | Cramér-Rao Bound Minimization for IRS-Enabled Multiuser Integrated Sensing and Communications | Song, Xianxin; Qin, Xiaoqi; Xu, Jie; Zhang, Rui | 2023 | Not retrieved | preprint | Not refereed (preprint at accessed version) | IRS-enabled multiuser ISAC with one multi-antenna base station, several single-antenna users and one target in the non-line-of-sight region, sensed via the BS-IRS-target-IRS-BS link. | Analytical plus numerical — CRB-based optimization with numerical comparison against benchmark schemes. | Arrival direction map (DoA) — minimizing the CRB for point-target DoA estimation (and extended-target response-matrix estimation) under user SINR and power constraints, for two receiver types. | Alternating optimization with semidefinite relaxation and successive convex approximation, applied to the SINR-constrained CRB minimization for Type-I and Type-II receivers. | Numerical results show lower estimation CRB than benchmark schemes, and sensing-signal interference cancellation at Type-II receivers is beneficial when more than one user is present. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is a CRB advantage over benchmarks for a specified design, and the named design is optimization supported by numerical comparison, which fits it.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — Benchmarks are named and one conditional design conclusion is stated, but no CRB values, user counts or uncertainty appear in the abstract. | ABSTRACT_ONLY | arXiv 2306.17493 |
| S1-061 | Physically Parameterized Differentiable MUSIC for DoA Estimation with Uncalibrated Arrays | Chatelier, Baptiste; Mateos-Ramos, José Miguel; Corlay, Vincent; Häger, Christian; Crussière, Matthieu; Wymeersch, Henk; Magoarou, Luc Le | 2024 | Not retrieved | preprint | Not refereed (preprint at accessed version) | DoA estimation with uncalibrated arrays, motivated by radar, sonar, audio and wireless sensing, with emphasis on ISAC where hardware impairments degrade the estimate. | Simulation — supervised and unsupervised learning experiments on arrays with antenna-location and complex-gain inaccuracies. | Arrival direction map (DoA) — joint DoA estimation and hardware-impairment learning so that array calibration errors do not corrupt the angle estimate. | A differentiable version of MUSIC that lets impairment parameters be learned end to end in a model-based deep-learning scheme. | Simulation results indicate that significant antenna-location and complex-gain inaccuracies are learned and that the method outperforms classical MUSIC; no numeric values or uncertainty appear in the abstract. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is that impairment learning improves DoA accuracy over classical MUSIC, and the named design is simulation of both supervised and unsupervised variants, which fits that claim.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — One named baseline and a qualitative outperformance statement are given with no magnitudes, impairment levels or uncertainty, restricting interpretation. | ABSTRACT_ONLY | arXiv 2411.15144 |
| S1-062 | Model-based learning for DoA estimation and array calibration via continuous sparse recovery | Chatelier, Baptiste; Mateos-Ramos, José Miguel; Corlay, Vincent; Crussière, Matthieu; Häger, Christian; Wymeersch, Henk; Shlezinger, Nir; Magoarou, Luc Le | 2026 | Not retrieved | preprint | Not refereed (preprint at accessed version) | ISAC and classical DoA estimation with arrays suffering severe gain-phase and antenna-location impairments. | Simulation — evaluation against conventional sparse-recovery and subspace-based baselines, with and without labelled samples. | Arrival direction map (DoA) — joint array calibration and DoA estimation when impairment parameters are unknown. | Simultaneous orthogonal matching pursuit combined with projected-gradient-descent refinement, extended to continuous dictionaries, under supervised or unsupervised objectives. | Simulation shows efficient impairment compensation even without labelled samples and outperformance of conventional sparse-recovery and subspace baselines; no numeric values appear in the abstract. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is that model-based learning calms impairments and beats stated baselines, and the named design is simulation against those baselines including a no-label condition, which fits it.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — Baseline families and the unsupervised condition are named, but no error magnitudes, impairment severities or uncertainty are reported. | ABSTRACT_ONLY | arXiv 2611.09263 |
| S1-063 | SDOA-Net: An Efficient Deep Learning-Based DOA Estimation Network for Imperfect Array | Chen, Peng; Chen, Zhimin; Liu, Liang; Chen, Yun; Wang, Xianbin | 2022 | IEEE Transactions on Instrumentation and Measurement, 2024 | preprint | Not refereed (preprint at accessed version) | Low-cost radar, wireless and ISAC systems whose arrays suffer position perturbation, mutual coupling, gain-phase inconsistency and nonlinear amplifier effects. | Simulation — simulated comparison against existing DOA methods for imperfect arrays, with released code. | Arrival direction map (DoA) — DOA estimation that remains accurate when the array is imperfect, and that does not need retraining per target count. | SDOA-Net, a deep network taking sampled received signals rather than covariance matrices and producing a target-count-independent vector from which the spatial spectrum is estimated. | Simulation results show SDOA-Net outperforms existing DOA estimation methods for imperfect arrays and converges faster than existing deep-learning methods; no numeric values appear in the abstract. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is an accuracy and convergence advantage over named existing methods, and the named design is simulation against them, which fits it.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — Outperformance and faster convergence are asserted without magnitudes, impairment levels or uncertainty, so the size of the advantage cannot be judged from the abstract. | ABSTRACT_ONLY | arXiv 2203.10231 |
| S1-064 | Low-Complexity Gridless Single-Snapshot DoA Estimation via Truncated Hankel Newton-MUSIC | Cao, Ruoxiao; Yu, Wentao; Gong, Yi; Letaief, Khaled B. | 2026 | Not retrieved | preprint | Not refereed (preprint at accessed version) | Reconfigurable antenna arrays in ISAC that must estimate DoA within short coherence intervals, leaving a single snapshot. | Simulation — accuracy and runtime comparison against square Hankel Newton-MUSIC and conventional square Hankel MUSIC. | Arrival direction map (DoA) — single-snapshot DoA estimation where subspace methods are rank-deficient and Hankel smoothing is expensive. | Truncated Hankel matrix construction with fixed row dimension to recover an effective signal subspace, plus a second-order Newton refinement in the continuous angular domain. | Accuracy close to square Hankel Newton-MUSIC with substantially reduced runtime, and more than two orders of magnitude runtime reduction versus conventional square Hankel MUSIC for large arrays. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is an accuracy-preserving complexity reduction relative to named methods, and the named design is simulation measuring both accuracy and runtime against them, which fits it.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Adequate — A quantified runtime ratio against a named baseline plus an explicit accuracy-equivalence statement support the conclusion at abstract granularity. | ABSTRACT_ONLY | arXiv 2607.08108 |
| S1-065 | Dual-Function Beam Pattern Design for Multi-Target ISAC Systems: A Decoupled Approach | Junior, Wilson de Souza; Abrao, Taufik; Mezghani, Amine; Hossain, Ekram | 2025 | Not retrieved | preprint | Not refereed (preprint at accessed version) | Mono-static multi-user multi-point-target ISAC system with a dual-function MIMO base station performing downlink communication and radar sensing simultaneously. | Simulation — simulated comparison against traditional joint optimization strategies. | Arrival direction map (DoA) — preserving DoA sensing accuracy, measured by MSE and bounded by the CRLB, while the beam pattern is reshaped to serve growing communication demand. | Decomposition of the sensing-based problem into two subproblems (sensing-guided communication dual-function design), with a low-complexity variant using Riemannian manifold optimization and convex closed-set projection. | Simulation confirms improved multi-target estimation accuracy relative to joint optimization while preserving the beam pattern, and the low-complexity variant maintains accuracy with reduced computational cost; no numeric values appear. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is that the decoupled design improves sensing accuracy relative to joint formulations, and the named design is simulation against those formulations, which fits it.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — Accuracy and complexity improvements are asserted against a named reference strategy without magnitudes, SNR ranges or uncertainty in the abstract. | ABSTRACT_ONLY | arXiv 2509.23302 |
| S1-068 | Gridless Full-Space DOA Estimation for STAR-RIS-Assisted Wireless Systems | Liu, Ziming; Chen, Tao; Guo, Muran; Verde, Francesco | 2026 | Not retrieved | preprint | Not refereed (preprint at accessed version) | STAR-RIS-assisted ISAC providing 0-360 degree coverage with a single radio-frequency sensing chain. | Analytical plus numerical — a derived Ziv-Zakai bound used as benchmark across the SNR range, and numerical comparison against grid-based baselines. | Arrival direction map (DoA) — gridless full-space DoA estimation from limited measurements under the coupled reflection-transmission mechanism of STAR-RIS. | Multichannel finite-rate-of-innovation structure cast as structured low-rank recovery, solved by proximal gradient descent with alternating projections onto a block-Hankel set; separate liftings for uniform and nonuniform energy splitting. | Numerical results show consistent outperformance of grid-based baselines and sub-degree accuracy within plus or minus 60 degrees of boresight at comparable or lower computational cost. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is accuracy and robustness of a specific structured-recovery method across the full angular range, and the named design pairs a bound with numerical comparison, which fits it.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Adequate — A bound benchmark, named grid-based baselines, and a stated accuracy and angular-range result give a checkable assessment base at abstract granularity. | ABSTRACT_ONLY | arXiv 2602.02893 |
| S1-069 | Joint Array Partitioning and Beamforming Designs in ISAC Systems: A Bayesian CRB Perspective | Liu, Rang; Li, Ming; Swindlehurst, A. Lee | 2025 | Not retrieved | preprint | Not refereed (preprint at accessed version) | Monostatic ISAC system with dynamic array partitioning and reconfigurable antenna topologies. | Analytical plus simulation — Bayesian CRB derivations for point-like and extended targets, an optimization framework, and simulated evaluation of adapted MAP estimators. | Arrival direction map (DoA) — BCRB minimization for DoA estimation under prior constraints and partitioning feasibility, for two target models. | BCRB derivation under prior constraints, joint beamforming and partitioning optimization via ADMM with semidefinite relaxation, and model-specific MAP DoA estimators. | Extensive simulations show superiority of dynamic partitioning over conventional fixed-array architectures across system configurations; no numeric values appear in the abstract. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is that dynamic partitioning attains lower BCRB than fixed arrays, and the named design is bound derivation plus simulation of both architectures, which fits it.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — A named baseline architecture and the target models are given, but no numerical BCRB values, parameter ranges or uncertainty are reported in the abstract. | ABSTRACT_ONLY | arXiv 2503.13870 |
| S1-070 | Sparse Orthogonal Matching Pursuit-Based Parameter Estimation for Integrated Sensing and Communications | Duong, Ngoc-Son; Ngo, Khac-Hoang; Dinh, Thai-Mai; Nguyen, Van-Linh | 2025 | IEEE INFOCOM 2025 - IEEE Conference on Computer Communications Workshops (INFOCOM WKSHPS) | conference paper | Refereed (conference) | mmWave MIMO ISAC in which the sensing channel shares the same angle of arrival as the uplink communication channel. | Simulation plus mathematical analysis — simulations and a CRLB comparison between shared-AoA and non-shared scenarios. | Arrival direction map (DoA) — coarse-to-fine AoA estimation that improves sensing-aided communication channel estimation. | Orthogonal matching pursuit for coarse AoA estimation, refined by a modified space-alternating generalized expectation-maximization step. | Reports that shared-AoA scenarios achieve a better CRLB than non-sharing scenarios, with improved accuracy over rotational-invariance-based methods; no numeric values appear in the abstract. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is a CRLB-level and accuracy advantage of the two-step estimator, and the named design combines analysis with simulation, which fits it.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — A bound comparison and a named conventional method are given, but no magnitudes, SNR conditions or uncertainty appear in the abstract. | ABSTRACT_ONLY | DOI 10.1109/infocomwkshps65812.2025.11152749 |
| S1-071 | A Tutorial on MIMO-OFDM ISAC: From Far-Field to Near-Field | Dai, Qianglong; Zeng, Yong; Wang, Huizhi; You, Changsheng; Zhou, Chao; Cheng, Hongqiang; Xu, Xiaoli; Jin, Shi; Lee Swindlehurst, A.; Eldar, Yonina C.; Schober, Robert; Zhang, Rui; You, Xiaohu | 2026 | IEEE Communications Surveys & Tutorials | journal article | Refereed (journal) | MIMO-OFDM ISAC for 6G usage scenarios including IoE, autonomous ground and aerial vehicles, VR/AR and connected intelligence, covering far-field and near-field propagation. | Analytical/expository — a tutorial synthesis presenting a unified system model and signal-processing frameworks with performance analysis. | Arrival direction map (DoA) — parameter estimation across the spatial, delay and Doppler domains, and how far-field assumptions must change in the near field. | A unified MIMO-OFDM ISAC model with four estimation frameworks (parallel one-domain, sequential one-domain, joint two-domain, joint three-domain) under uniform plane wave and uniform spherical wave models. | Presents principles, enabling signal-processing methods and performance analysis for both regimes, and closes with open challenges; no empirical or numeric outcome is claimed. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The article claims a tutorial synthesis of models and methods, and the named design is expository exposition with performance analysis, which is the mode appropriate to that claim type rather than a …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Adequate — For a tutorial the assessment vehicle is analytical presentation of estimation frameworks plus stated open challenges, which the abstract does describe, so the claim and its support are proportionate. | ABSTRACT_ONLY | DOI 10.1109/comst.2025.3650568 |
| S1-073 | Advanced Learning Algorithms for Integrated Sensing and Communication (ISAC) Systems in 6G and Beyond: A Comprehensive Survey | Luong, Nguyen Cong; Huynh-The, Thien; Vu, Thai-Hoc; Van Le, Duc; Nguyen, Huy T.; Hai, Nguyen Duc; Nguyen, Gia-Vuong; Anh, Nguyen Duc Duy; Niyato, Dusit; Kim, Dong In; Pham, Quoc-Viet | 2026 | IEEE Communications Surveys & Tutorials | journal article | Refereed (journal) | ISAC in 6G and beyond, covering beamforming design and tracking, waveform design, spectrum, time and power allocation, AoA/AoD estimation, signal classification and security. | Expository literature review — a comprehensive survey of learning approaches applied to ISAC problems. | Arrival direction map (DoA) — where learning-based methods replace rigid mathematical models for issues including AoA and AoD estimation. | Structured survey of machine-learning approaches set against traditional model-based optimization in ISAC. | Synthesises the literature, highlights technical issues of learning algorithms and discusses future research directions; no empirical outcome is claimed. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is a comprehensive literature review, and the named design is a survey of the stated topic areas, which is proportionate to a review claim and not penalised for lacking a field trial.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Adequate — The review states its coverage areas, identifies open technical issues and directions, which is the assessment content a survey offers; no performance claim is made that would need metrics. | ABSTRACT_ONLY | DOI 10.1109/comst.2025.3584333 |
| S1-074 | Wideband Near-Field Integrated Sensing and Communication With Sparse Transceiver Design | Wang, Xiangrong; Zhai, Weitong; Wang, Xianghua; Amin, Moeness G.; Cai, Kaiquan | 2024 | IEEE Journal of Selected Topics in Signal Processing | journal article | Refereed (journal) | Future ISAC systems using extremely large-scale arrays at high frequency bands, operating in the near field over hundreds of metres with wide signal bandwidth. | Analytical plus simulation — derived CRB for DoA and distance estimation of multiple wideband sources, then convex-relaxed joint design with simulated evaluation. | Arrival direction map (DoA) — DoA and distance estimation under near-field wideband propagation while guaranteeing per-user communication quality of service. | CRB derivation for multi-source wideband near-field sensing, then joint optimization of a sparse transmit/receive array and precoding matrix, relaxed to a convex problem and solved iteratively. | Simulation shows the framework supports both communication and sensing and that the sparse transceiver improves sensing accuracy without sacrificing communication performance; no numeric values appear. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is a joint design improvement under near-field wideband conditions, and the named design combines a CRB derivation with simulation of the relaxed problem, which fits it.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — The improvement is stated against a non-sparse reference but without magnitudes, bandwidth or distance settings, and no uncertainty, so the size of the claimed gain cannot be judged. | ABSTRACT_ONLY | DOI 10.1109/jstsp.2024.3394970 |
| S1-075 | Deep Learning-Enabled Angle Estimation in Bistatic ISAC Systems | Naoumi, Salmane; Bazzi, Ahmad; Bomfin, Roberto; Chafii, Marwa | 2023 | 2023 IEEE Globecom Workshops (GC Wkshps) | conference paper | Refereed (conference) | Bistatic ISAC using OFDM signals originally designed for communication, estimating both angles of arrival and angles of departure. | Simulation — comparative evaluation of mean squared error and computational complexity against an adapted MUSIC method. | Arrival direction map (DoA) — joint AoA and AoD estimation in a bistatic geometry from communication waveforms. | A complex-valued neural network operating on the estimated channel matrix, preceded by a coarse timing-estimation preprocessing step. | Comparative analysis reports lower mean squared error with lower computational complexity than an adapted MUSIC method; no numeric values or uncertainty appear in the abstract. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is a bias-complexity comparison against an adapted baseline, and the named design is a comparative simulation, which fits it.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — MSE and complexity are named as criteria against one baseline, but no magnitudes or operating conditions are reported in the abstract. | ABSTRACT_ONLY | DOI 10.1109/gcwkshps58843.2023.10464930 |
| S1-079 | A Roadmap for NF-ISAC in 6G: A Comprehensive Overview and Tutorial | Hakimi, Azar; Galappaththige, Diluka; Tellambura, Chintha | 2024 | Entropy | journal article | Refereed (journal) | Near-field ISAC in 6G, comparing near-field and far-field systems, their applicability, and narrowband versus wideband near-field channel models. | Expository tutorial plus illustrative case studies and simulations, together with a review of the existing near-field ISAC literature. | Arrival direction map (DoA) — near-field parameter estimation and localization where the extra distance dimension changes the sensing problem. | Systematic tutorial review of near-field and far-field models, design philosophies and methods, illustrated by case studies and simulations. | Offers design insights through case studies and simulations rather than a single headline metric, and reviews existing near-field ISAC literature; no quantitative outcome is stated in the abstract. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is a tutorial and roadmap for near-field ISAC, and the named design is a structured review with illustrative case studies, which fits an expository claim and is not penalised for lacking a …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — Case studies and simulations are named as the insight vehicle but no metric, comparison or uncertainty is reported in the abstract, so their evidential weight cannot be judged from the inspected text. | ABSTRACT_ONLY | DOI 10.3390/e26090773 |
| S1-081 | Near-Field Channel Parameter Estimation and Localization for mmWave Massive MIMO-OFDM ISAC Systems via Tensor Analysis | Jiang, Lanxiang; Guan, Jingyi; Du, Jianhe; Jiang, Wei; Cheng, Yuan | 2025 | Sensors | journal article | Refereed (journal) | mmWave massive MIMO-OFDM ISAC in IoT networks, where near-field spherical-wavefront propagation invalidates far-field estimators. | Analytical plus simulation — CRB derivations for channel parameters and position, with simulated comparison against existing algorithms. | Arrival direction map (DoA) — near-field channel parameter estimation and user-terminal localization from a tensor model of the received signal. | Third-order tensor formulation of the received signal with second-order Taylor expansion, estimation exploiting the intrinsic structure of tensor factor matrices, and CRB derivation. | Simulated errors approach the derived CRBs, with a 79.8% improvement in user-terminal positioning accuracy over suboptimal methods at SNR of 5 dB. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is near-field estimation and localization accuracy approaching bounds, and the named design pairs CRB derivation with simulation against existing algorithms, which fits it.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Adequate — A bound-relative result plus a quantified percentage improvement against named suboptimal methods at a stated SNR supports the conclusion at abstract granularity. | ABSTRACT_ONLY | DOI 10.3390/s25165050 |
| S1-084 | DOA Estimation in B5G/6G: Trends and Challenges | Ruan, Ningjun; Wang, Han; Wen, Fangqing; Shi, Junpeng | 2022 | Sensors | journal article | Refereed (journal) | Beyond-5G and 6G wireless networks using massive MIMO and millimetre-wave bands, where extremely large arrays and mixed far-field and near-field sources complicate DOA estimation. | Expository discussion — a narrative review of open issues and current advances in arrays, models, sampling and algorithms. | Arrival direction map (DoA) — open issues for DOA estimation in B5G/6G, including array scale, far-field and near-field coexistence, mutual coupling and spatio-temporal sampling. | Topical review of arrays, signal models, sampling schemes and algorithms, with directions for future work. | No reported outcomes or metrics; the contribution is a structured discussion of challenges and research directions. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is a challenge-and-trends overview with no empirical assertion, and the named design is a topical discussion, which fits an expository claim and is not penalised for lacking a field trial.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Not accessed — The abstract reports no comparative or metric content from which the review's assessment could be judged; the body that would hold method comparisons was not reachable under ABSTRACT_ONLY. | ABSTRACT_ONLY | DOI 10.3390/s22145125 |
| S1-088 | Nonorthogonal waveform assisted DOA estimation for joint MIMO sensing and communication | Lin, Luning; Zheng, Hang; Zhou, Chengwei; He, Shibo; Shi, Zhiguo | 2023 | EURASIP Journal on Advances in Signal Processing | journal article | Refereed (journal) | MIMO joint sensing and communication system using nonorthogonal communication waveforms rather than dedicated orthogonal radar waveforms. | Simulation — simulated comparison of resolution, accuracy and computational efficiency against conventional methods. | Arrival direction map (DoA) — DOA estimation with high accuracy and resolution while keeping the communication rate that orthogonal-waveform designs sacrifice. | An augmented virtual array derived from nonorthogonal waveforms, MMSE channel estimation using transmitted symbols as pilots, subspace processing, and Toeplitz reconstruction to fix rank deficiency when target distances coincide. | Simulations show the nonorthogonal-waveform estimator outperforms conventional methods in resolution and accuracy while remaining computationally efficient; no numeric values appear in the abstract. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is that nonorthogonal waveforms can still yield good DOA estimates, and the named design is simulation against conventional methods including a rank-deficiency case, which fits it.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — Resolution, accuracy and efficiency are named as criteria against conventional methods, but no magnitudes or operating conditions are reported in the abstract. | ABSTRACT_ONLY | DOI 10.1186/s13634-023-00976-6 |
| S1-090 | ISAC system assisted by RIS with sparse active elements | Asif Haider, Mirza; Zhang, Yimin D.; Aboutanios, Elias | 2023 | EURASIP Journal on Advances in Signal Processing | journal article | Refereed (journal) | RIS-assisted ISAC in which a small number of sparsely placed active sensors on the surface estimate the channels used for communication and target localization. | Simulation — simulated evaluation plus comparison of different sparse array configurations. | Arrival direction map (DoA) — enabling target localization from RIS-side channel estimates and steering the passive beamformer toward the desired sensing angles. | Interpolated Hermitian and Toeplitz covariance estimation followed by MUSIC for DOA, then joint optimization of the base-station transmit beamformer and the unit-modulus RIS passive beamformer under a user SNR constraint. | Simulation verifies the effectiveness of the approach and compares sparse array configurations; no numeric values or uncertainty appear in the abstract. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is that sparse active elements suffice for localization and beamforming, and the named design is simulation across several sparse configurations, which fits it.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — Configuration comparisons are named but no metric values, SNR conditions or uncertainty are reported in the abstract. | ABSTRACT_ONLY | DOI 10.1186/s13634-023-00977-5 |
| S1-097 | Over‐the‐Air Beam‐Sweeping ISAC in the 5G‐NR FR1 Band: From Single‐Receiver Detection to Multi‐Receiver Angle Estimation | Liu, Yuyang; Sardis, Marios; Zou, Jiaqi; Ropokis, George A.; Sun, Songlin; Papadias, Constantinos B. | 2026 | Electronics Letters | journal article | Refereed (journal) | Sub-6 GHz 5G new radio frequency range 1 at 2.4 GHz with 10 MHz bandwidth, bistatic configuration with a directional multi-active/multi-passive antenna array at the transmitter. | Testbed/experimental — over-the-air experiments in a SISO setup and in a SIMO multi-receiver setup. | Arrival direction map (DoA) — angle-domain sensing with narrowband signals when the coarse range resolution precludes delay-based sensing. | A received-signal model for the bistatic setup, SNR-maximisation-based target detection, and a multi-receiver beam-sweeping scheme with spatially distributed receive antennas and directional transmission. | Over-the-air experiments report 19.06 dB sensing and 16.52 dB communication SNR gains with angle accuracy; the numeric angle-accuracy value is absent from the retrieved abstract text. | Not accessed — no author-declared limitation in the abstract; the retrieved abstract text also drops the range-resolution and angle-accuracy quantities, so those figures could not be read. | **E**: Adequate — The claim is that angle-domain beam-sweeping is viable at sub-6 GHz, and the named design is over-the-air measurement in both SISO and SIMO setups, which fits that practical claim.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — Two SNR gains are quantified but the angle-accuracy figure is missing from the retrieved abstract and the comparison is against no named baseline, so the accuracy component cannot be checked here. | ABSTRACT_ONLY | DOI 10.1049/ell2.70671 |
| S1-098 | Parameter Estimation Using Multiple Signal Classification Algorithm for Joint Sensing and Communication System | Tharaniya, R.; Ananthi, G. | 2025 | International Journal of Communication Systems | journal article | Refereed (journal) | Joint sensing and communication for autonomous driving and extended reality in future wireless systems, using OCDM pilots that also serve radar sensing. | Simulation — Python implementation compared against three named existing methods. | Arrival direction map (DoA) — radar parameter estimation and positioning from communication pilot signals using MUSIC, with a CRLB framework for evaluation. | The JSAC-MUSIC-PET-OCDM method: MUSIC applied to OCDM pilot signals for radar parameters and positioning, with a derived CRLB for range and velocity estimation. | Reports 28.96%, 33.21% and 23.89% higher SNR and 22.87%, 31.36% and 20.34% lower RMSE than PRS-FFT-JSAC-OFDM, RS-PA-OTFS and MFF-ISAC-OTFS respectively. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is a comparative improvement over specified existing methods, and the named design is a simulation comparison against exactly those three methods, which fits it.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Adequate — Quantified SNR gains and RMSE reductions are reported against three named baselines with a CRLB framework, which supports the stated conclusion at abstract granularity, although the abstract itself … | ABSTRACT_ONLY | DOI 10.1002/dac.70315 |
| S1-100 | A RIS‐Based Single‐Channel Direction‐of‐Arrival Estimation Method for Communication Signals | Ma, Keming; Li, Qinlong; Huang, Kaizhi; Yi, Ming; Jin, Liang | 2025 | IET Communications | journal article | Refereed (journal) | Single-antenna receivers assisted by a reconfigurable intelligent surface, receiving OFDM communication signals that cause spectral aliasing. | Mixed — simulation plus a developed prototype and extensive experiments. | Arrival direction map (DoA) — real-time single-channel DOA estimation under non-ideal spectral shifts from OFDM signalling. | Extending time intervals to reduce the RIS state-change rate, plus compressed sensing with the mutual incoherence property to cut estimation time. | Reports lower computation time than the CVX tool, a simulated accuracy figure, and prototype results with single-path accuracy under stated bounds within a stated duration, plus two coherent-path estimation; several numeric values are absent from the retrieved abstract text. | Not accessed — no author-declared limitation in the abstract; the retrieved abstract also drops several numeric accuracy and timing bounds, so those figures could not be read. | **E**: Adequate — The claim spans algorithmic speed, accuracy and practical robustness, and the named design combines simulation with a prototype and experiments, which is proportionate to a practicality claim.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — Computation-time comparison and prototype claims are made but the key accuracy and timing values are missing from the retrieved abstract text, so the quantified claims cannot be verified here. | ABSTRACT_ONLY | DOI 10.1049/cmu2.70012 |
| S1-138 | Ray Antenna Array Achieves Uniform Angular Resolution Cost-Effectively for Low-Altitude UAV Swarm ISAC | Jiang, Haoyu; Zeng, Yong | 2025 | IEEE Transactions on Wireless Communications | journal article | Refereed (journal) | Low-altitude UAV swarm ISAC using ray antenna arrays: many low-cost elements, no phase shifters and a few radio-frequency chains. | Analytical plus simulation — beam-pattern analysis proving uniform angular resolution, followed by extensive simulation of OFDM sensing and communication performance. | Arrival direction map (DoA) — keeping angular resolution uniform for high-mobility aerial targets that move off the boresight of conventional arrays. | An input-output model for the ray antenna array, design of the array orientation and ray selection network, and an efficient OFDM target-parameter estimation algorithm. | Simulation demonstrates significant improvement over conventional antenna arrays in sensing angular resolution and communication spectral efficiency; no numeric values appear in the abstract. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is that the ray array architecture delivers uniform resolution and better spectral efficiency, and the named design combines an analytical beam-pattern proof with extensive simulation …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — Two metrics and a named conventional-array baseline are given, but no magnitudes, UAV-motion conditions or uncertainty are reported in the abstract. | ABSTRACT_ONLY | DOI 10.1109/twc.2025.3643458 |
| S1-149 | CRLB and Parameter Estimation for OFDM-ISAC with Non-Uniform Sparse Resource Allocation | Zhang, Wenjie; Dai, Qianglong; Xu, Xiaoli; Li, Ruoguang; Zeng, Yong | 2026 | IEEE Wireless Communications and Networking Conference | conference paper | Refereed (conference) | Communication-centric OFDM-ISAC systems in which the time-frequency resources available for sensing are limited and non-uniformly distributed. | Analytical plus simulation — a closed-form CRLB as a function of resource indices, an ML-equivalence argument, and simulation for the multi-target case. | Arrival direction map (DoA) — parameter estimation when non-uniform sparse allocation destroys the thumbtack ambiguity function of the OFDM waveform. | Closed-form CRLB derivation, the result that zero-filling with the classic periodogram equals maximum likelihood, and a virtual resource built from the autocorrelation function for multiple targets. | Simulation shows the proposed approach outperforms the conventional periodogram for non-uniform sparse allocation, at the cost of a higher peak-to-sidelobe ratio; no numeric values appear in the abstract. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is an estimation-accuracy advantage under sparse allocation with an accompanying bound, and the named design combines closed-form analysis with simulation, which fits it.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — A baseline (periodogram) and a stated cost (higher peak-to-sidelobe ratio) are given, but no magnitudes or resource patterns are reported in the abstract. | ABSTRACT_ONLY | DOI 10.1109/wcnc65185.2026.11555234 |
| S1-168 | Extended Target Sensing in MIMO-OFDM ISAC Systems: Modeling, Optimization and Estimation | Liu, Rang; Li, Ming; Swindlehurst, Arnold Lee | 2026 | arXiv (Cornell University) | preprint | Not refereed (preprint at accessed version) | Wideband MIMO-OFDM ISAC systems sensing extended targets whose response is not a point scatterer. | Analytical plus simulation — a hybrid Bayesian CRB, ambiguity analysis, MAP estimators and a complexity analysis, with simulation against two extended benchmarks. | Arrival direction map (DoA) — azimuth, elevation and range estimation of extended targets, including the range ambiguity inherent to OFDM signaling. | A parametric scattering model with six geometric parameters and linear radar-cross-section coefficients, range-sidelobe suppression constraints, ambiguity-aware transmit beamforming, and derived MAP estimators. | Simulation shows improved target localization with significantly reduced runtime for beamforming optimization and estimation while meeting communication SINR requirements; no numeric values appear in the abstract. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is a modeling and estimation advantage over extended-target benchmarks, and the named design pairs bound derivation with simulation against those benchmarks, which fits it.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — Two benchmark models and a runtime claim are named without magnitudes, parameter settings or uncertainty in the abstract. | ABSTRACT_ONLY | DOI 10.48550/arxiv.2603.13580 |
| S1-177 | Fundamental Limits of MIMO ISAC: An Antenna Array Architecture Perspective | Chen, Po‐Chih; Lee, Ming-Chun; Huang, Yu-Chih | 2026 | arXiv (Cornell University) | preprint | Not refereed (preprint at accessed version) | MIMO ISAC antenna-array architecture choice, comparing sparse arrays against conventional uniform linear arrays. | Analytical — unified theoretical analysis of ergodic channel capacity and the angle-estimation CRB under a stochastic majorization framework, extended to OTFS and OFDM waveforms. | Arrival direction map (DoA) — how array geometry determines angle-estimation accuracy and how it compares with the communication-capacity side. | Majorization-based ordering of spatial eigenvalue distributions, plus an asymptotic relation between the angle CRB and the second-order central moment of antenna positions. | Proves that sparse arrays outperform uniform linear arrays in both capacity and CRB, with accuracy improving up to the square of the number of antennas, and argues the gains hold for OTFS and OFDM. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is a fundamental-limits statement about array geometry, and the named design is a unified theoretical derivation, which is the instrument appropriate to that claim type rather than a …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Adequate — The conclusions are presented as proven asymptotic relations with a stated mechanism (second-order central moment) and an explicit waveform-independence claim, which is proportionate for an … | ABSTRACT_ONLY | DOI 10.48550/arxiv.2607.20200 |
| S1-291 | Sparse Bayesian Least Squares Regression Model for Direction of Arrival Estimation in Massive MIMO Networks | Byregowda, Anne Gowda Aleri; Venkateshappa, Babu Nallur; Cheluvegowda, Puttamadappa | 2025 | Mathematical Modelling and Engineering Problems | journal article | Refereed (journal) | Massive MIMO antenna arrays in 5G and beyond-5G networks, where DOA estimation must stay accurate in dynamic and noisy environments. | Simulation — simulated RMSE comparison across SNR ranges against existing approaches. | Arrival direction map (DoA) — accuracy versus computational complexity of DOA estimation for large arrays in high-noise conditions. | A sparse Bayesian least squares regression model with an adaptive probabilistic framework that iteratively adjusts regression weights for changing noise conditions. | Simulation reports improved DOA accuracy and reduced RMSE across SNR limits compared with existing approaches, with near-CRLB accuracy at lower complexity; no numeric values appear in the abstract. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is an accuracy-complexity advantage over existing DOA estimators, and the named design is simulation across SNR ranges against them, which fits it.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — RMSE, SNR range and complexity are named as criteria but no magnitudes, baseline values or uncertainty are reported in the abstract. | ABSTRACT_ONLY | DOI 10.18280/mmep.120714 |
| S1-297 | CRB-Optimal Arrays and Waveforms in Active Sensing: Role of Redundancy and Spatial Covariance of Array Geometry | Werf, Ids van der; Rajamäki, Robin; Leus, Geert J. T. | 2026 | IEEE Transactions on Signal Processing | journal article | Refereed (journal) | Active-sensing MIMO systems using linear and planar arrays, with orthogonal or coherent transmit waveforms. | Analytical — closed-form CRB characterization and derivation of optimal sensor allocations, without a numerical study. | Arrival direction map (DoA) — establishing which array geometries and transmit/receive sensor splits minimize the angle-estimation CRB. | A spatial-variance and sum-co-array formulation of the single-target CRB, derived optimal transmit-receive allocations under a total sensor budget, and a connection between equal-CRB geometries and Diophantine equations. | Analytically establishes that CRB-optimal geometries are inherently redundant (a mean-squared-error versus identifiability trade-off) and that unequal allocation favouring the receiver is optimal, with a general condition on transmit and receive spatial covariances. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claims are analytical statements about optimal geometry, and the named design is a CRB derivation with constructive proofs, which is the appropriate instrument for that claim type.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Adequate — The findings are stated as derived characterizations and a constructive design method rather than performance assertions, which is proportionate for a theory paper, though no empirical illustration … | ABSTRACT_ONLY | DOI 10.1109/tsp.2026.3698941 |
| S1-298 | Accelerating Broadband DOA Estimation: A Real-Valued and Coherent Sparse Bayesian Approach for 5G Sensing | Tong, Xin; Hu, Yinzhe; Deng, Zhongliang; Hu, Enwen | 2025 | Electronics | journal article | Refereed (journal) | 5G broadband DOA estimation for smart-city and autonomous-driving applications, where multi-frequency propagation causes spatial incoherence. | Simulation — validation against MUSIC and rootSBL in low-SNR, limited-snapshot and multipath conditions. | Arrival direction map (DoA) — coherent broadband DOA estimation with reduced computational load. | Sparse Bayesian learning combining a MUSIC-like focusing step for a coherent sparse model, a real-valued transformation for complexity reduction, and variational Bayesian inference accelerated by root-finding. | Validation against MUSIC and rootSBL reports higher accuracy and faster convergence in low-SNR, limited-snapshot and multipath conditions; no numeric values appear in the abstract. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is an accuracy-and-convergence advantage over two named estimators under stated adverse conditions, and the named design is simulation against them, which fits it.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — Two named baselines and the stress conditions are given, but no error magnitudes or uncertainty are reported in the abstract. | ABSTRACT_ONLY | DOI 10.3390/electronics14163174 |
| S1-300 | DNN-Based Methods of Jointly Sensing Number and Directions of Targets via a Green Massive H 2 AD MIMO Receiver | Deng, Bin; Bai, Jiatong; Liu, Lingling; Zhao, Feilong; Xie, Zuming; Li, Maolin; Wang, Yan; Shu, Feng | 2026 | IEEE Internet of Things Journal | journal article | Refereed (journal) | Green heterogeneous hybrid analog-digital (H2AD) MIMO receivers proposed as a lower-energy, lower-cost alternative to fully digital massive MIMO. | Simulation plus a derived CRLB benchmark for the H2AD architecture under multiple sources. | Arrival direction map (DoA) — jointly sensing how many targets are present and in which directions through a reduced-hardware receiver. | A two-stage framework: three target-number methods (improved eigen-domain clustering, a DNN on five statistical features, a 1D-CNN on full eigenvalues) followed by online micro-clustering DOA estimation. | The three number-sensing methods reach 100% target-number sensing at moderate-to-high SNR, with the 1D-CNN strongest at extremely low SNR, and the micro-clustering DOA method outperforms existing clustering and fusion methods. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim covers detection of target number and angle accuracy in a reduced-hardware architecture, and the named design is simulation with a derived CRLB benchmark, which fits it.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Adequate — A quantified success rate for number sensing with stated SNR regimes and named DOA baselines supports the conclusion at abstract granularity. | ABSTRACT_ONLY | DOI 10.1109/jiot.2026.3661267 |
| S1-301 | Efficient Full-Space DOA Estimation for STAR-RIS via ADMM | Chen, Tao; Liu, Ziming; Guo, Muran | 2026 | IEEE Signal Processing Letters | journal article | Refereed (journal) | STAR-RIS-assisted full-space localization, where metasurface constraints and hardware architectures vary the reflection-transmission parameter mapping. | Analytical plus numerical — dual atomic-norm formulation with polynomial rooting, an ADMM solver, and numerical study of key parameters. | Arrival direction map (DoA) — gridless full-space DoA estimation that is robust to an uncertain reflection-transmission mapping. | Subspace-specific atomic sets and atomic norm minimization, the dual model with dual-polynomial rooting, and an ADMM solver for fast convergence. | Numerical simulations validate the effectiveness and robustness of the methods and examine the influence of key parameters; no metric values or named baselines appear in the abstract. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is that the generalized atomic-norm formulation works across STAR-RIS configurations, and the named design is an analytical formulation with numerical validation, which fits it.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Not accessed — The abstract reports only that simulations validate effectiveness and robustness, with no metric, baseline or value, so the assessment content lies in the unreached numerical section. | ABSTRACT_ONLY | DOI 10.1109/lsp.2026.3678166 |
| S1-302 | Sparse Parameter Estimation for MIMO ISAC Systems in Colored Noise | Wu, Wenjun; Tang, Bo; Xiao, Jiong; Chen, Yongjun | 2026 | IEEE Transactions on Signal Processing | journal article | Refereed (journal) | MIMO ISAC systems operating in unknown colored noise, estimating target angle and amplitude. | Simulation/analysis — iterative MAP algorithm derivation with reported estimation results, including a multi-snapshot extension. | Arrival direction map (DoA) — joint angle and amplitude estimation when the noise covariance is unknown and must be estimated with the parameters. | A maximum a posteriori formulation over both target parameters and the noise covariance, with hyperparameter-free iterative algorithms exploiting target spatial sparsity. | Reports lower estimation error and stronger resolvability than the competing algorithm, with performance improving as snapshots increase even under fluctuating amplitudes or low waveform coherence; no numeric values appear. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is better estimation error and resolvability under unknown colored noise, and the named design is algorithm derivation with reported results including a multi-snapshot case, which fits it.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — A competing algorithm is referenced and trends are described, but no error magnitudes, noise models or uncertainty are reported in the abstract. | ABSTRACT_ONLY | DOI 10.1109/tsp.2026.3684115 |
| S1-310 | A spatio-temporal transposition framework for DOA estimation under large-aperture arrays and limited snapshots | Wang, Fang; Chen, Yong | 2026 | Signal Processing | journal article | Refereed (journal) | Not accessed | Not accessed | Arrival direction map (DoA) — specific problem not accessed. | Not accessed | Not accessed | Not accessed — neither abstract nor full text could be retrieved, so the authors' stated limitations could not be read. | **E**: Not accessed — No text other than the title and bibliographic metadata was accessible.; **T**: Not accessed — No abstract or full text was retrievable (METADATA_ONLY); the technique could not be inspected at all, so no transparency judgment is made.; **A**: Not accessed — No text other than the title and bibliographic metadata was accessible. | METADATA_ONLY | DOI 10.1016/j.sigpro.2026.110736 |
| S1-314 | Low-Complexity Broadband DOA Estimation for 5G ISAC via Real-Valued Adaptive Sparse Bayesian Learning | Hu, Yinzhe; Hu, Enwen | 2026 | IEEE International Conference on Electronics, Communications and Intelligent Science (ECIS) | conference paper | Refereed (conference) | 5G ISAC systems needing high-precision broadband direction-of-arrival estimation within tight latency budgets. | Simulation — simulated evaluation of accuracy against the CRB and of complexity against traditional sparse Bayesian learning. | Arrival direction map (DoA) — the cost of dense angular grids in broadband sparse Bayesian learning versus the resolution it buys. | Real-valued adaptive sparse Bayesian learning with a coarse-to-fine hierarchy, uncertainty-driven local search radius, Bayesian prior transfer between stages, and ELBO-based source-number enumeration. | Simulation reports accuracy comparable to the CRB in low-SNR and snapshot-deficient scenarios while reducing computational complexity by roughly an order of magnitude versus traditional SBL. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is a bound-relative accuracy preserved at much lower complexity, and the named design is simulation against both the CRB and the conventional solver, which fits it.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Adequate — A bound-relative accuracy statement plus a quantified order-of-magnitude complexity reduction against a named baseline support the conclusion at abstract granularity. | ABSTRACT_ONLY | DOI 10.1109/ecis69634.2026.11604486 |
| S1-315 | ISAC with Co-Prime Arrays: Virtual-Aperture Sensing and uplink downlink communications | Zhang, Jing; Liu, Yuxiao; Sun, Jiayi; Ye, Junliang; Ng, Derrick Wing Kwan | 2026 | arXiv (Cornell University) | preprint | Not refereed (preprint at accessed version) | UAV-network ISAC with a shared aperture in which a sparse co-prime array is embedded in a uniform linear array grid for full-duplex sensing while remaining positions serve time-division-duplex communication. | Analytical plus simulation — an order-wise CRB analysis with simulated comparison against partitioned uniform-linear-array baselines. | Arrival direction map (DoA) — sensing gain under a fixed physical aperture when full-duplex self-interference and aperture size both constrain performance. | A co-prime virtual aperture with space-time sampling trade-off analysis, plus an alternating-optimization resource allocation across sensing covariance, downlink precoder and uplink receive beamformers. | Simulations show consistent gains over the considered baselines, and the asymptotic CRB analysis shows a stronger sensing gain than the partitioned uniform-linear-array benchmark in single- and multi-target cases. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is an asymptotic sensing-gain advantage plus system-level rate gains, and the named design pairs order-wise CRB analysis with simulation against stated baselines, which fits it.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — Baselines and a sum-rate objective are named but no magnitudes, self-interference levels or uncertainty are reported in the abstract. | ABSTRACT_ONLY | DOI 10.48550/arxiv.2609.01979 |
| S1-316 | Virtual-Array Implementation for High Performance Multi-Target Angular Sensing in UAV-ISAC Systems | Zhang, Jing; Zhang, Yongwei; Meng, Zhaozong; Kaplan, Orhan | 2026 | Sensors | journal article | Refereed (journal) | UAV-enabled ISAC with a small 4x4 ISAC transceiver array, aimed at search-and-rescue tasks where payload and aperture are limited. | Simulation — simulated comparison of multi-target detection performance between virtual-array and physical-array configurations. | Arrival direction map (DoA) — overcoming the limited aperture of UAV-mounted arrays to raise angular resolution and multi-target sensing capability. | Virtual arrays formed from transmit-receive channel pairings (Virtual-7 and Virtual-10 configurations) with a corresponding sensing model and signal-processing chain for angle estimation. | Simulation shows ISAC systems with virtual arrays perform better in multi-target detection; no numeric values or uncertainty appear in the abstract. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is that virtual arrays improve multi-target sensing within a small physical aperture, and the named design is simulated comparison across array configurations, which fits it.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — Multi-target detection improvement is asserted against the physical-array configuration without magnitudes, SNR conditions or uncertainty in the abstract. | ABSTRACT_ONLY | DOI 10.3390/s26196221 |
| S1-317 | Self-Calibration DOA Estimation for Moving Dilated Arrays with Gain and Phase Errors | Fang, Kaiyuan; Ye, Chengzhi; Zhang, Ruoyu; Wei, Shichao; Wu, Wen | 2026 | arXiv (Cornell University) | preprint | Not refereed (preprint at accessed version) | Moving dilated arrays that increase uniform degrees of freedom and reduce mutual coupling, but are sensitive to unknown gain and phase errors. | Analytical plus simulation — a derived CRB and simulated evaluation across apertures, snapshot counts, error levels and source counts. | Arrival direction map (DoA) — self-calibration of DOA estimation when gain and phase errors are unknown and the array moves. | Multi-position phase alignment into an equivalent virtual array, motion-induced calibration constraints on the gain/phase errors, a two-stage alternating optimization with closed-form error estimation and MUSIC refinement, plus a rotational-invariance-like initialization and CRB derivation. | Simulation shows reliable convergence and accurate DOA estimation under different array apertures, snapshot numbers, error levels and source counts; no numeric values appear in the abstract. | Not accessed — the abstract carries no author-declared limitation and the discussion section that would hold one was not reachable (ABSTRACT_ONLY). | **E**: Adequate — The claim is calibrated accuracy under stated error conditions, and the named design is a CRB derivation with simulation sweeping those conditions, which fits it.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — The swept conditions are named but no error magnitudes, convergence curves or uncertainty are reported in the abstract. | ABSTRACT_ONLY | DOI 10.48550/arxiv.2610.12934 |
| S1-318 | Optimized Joint Sparse Antenna and Beamforming Framework for DOA Estimation: RMSE Performance Analysis under Varying SNR Conditions | Byregowda, Anne Gowda Aleri; Venkateshappa, Babu Nallur | 2026 | Progress In Electromagnetics Research C | journal article | Refereed (journal) | Not accessed | Not accessed | Arrival direction map (DoA) — specific problem not accessed. | Not accessed | Not accessed | Not accessed — neither abstract nor full text could be retrieved, so the authors' stated limitations could not be read. | **E**: Not accessed — No text other than the title and bibliographic metadata was accessible.; **T**: Not accessed — No abstract or full text was retrievable (METADATA_ONLY); the technique could not be inspected at all, so no transparency judgment is made.; **A**: Not accessed — No text other than the title and bibliographic metadata was accessible. | METADATA_ONLY | DOI 10.2528/pierc26080402 |
| S1-344 | An unbiased DOA estimation algorithm in the phased array radar Regime | Wang, Kai; Jin, Zhiyuan; Yu, Zichuan; Zhong, Feiyang; Ma, Shangyun; Xu, Qiuyu | 2025 | Telecommunication Systems | journal article | Refereed (journal) | Not accessed | Not accessed | Arrival direction map (DoA) — specific problem not accessed. | Not accessed | Not accessed | Not accessed — neither abstract nor full text could be retrieved, so the authors' stated limitations could not be read. | **E**: Not accessed — No text other than the title and bibliographic metadata was accessible.; **T**: Not accessed — No abstract or full text was retrievable (METADATA_ONLY); the technique could not be inspected at all, so no transparency judgment is made.; **A**: Not accessed — No text other than the title and bibliographic metadata was accessible. | METADATA_ONLY | DOI 10.1007/s11235-025-01354-3 |
| S1-351 | Fractal MIMO Array Design for Improving DOA Estimation Performance in Static and Moving Scenes | Jin, Minchen; Ma, Biyun; Wang, Yide; Liu, Jiaojiao; 胡志辉 | 2026 | Circuits Systems and Signal Processing | journal article | Refereed (journal) | Not accessed | Not accessed | Arrival direction map (DoA) — specific problem not accessed. | Not accessed | Not accessed | Not accessed — neither abstract nor full text could be retrieved, so the authors' stated limitations could not be read. | **E**: Not accessed — No text other than the title and bibliographic metadata was accessible.; **T**: Not accessed — No abstract or full text was retrievable (METADATA_ONLY); the technique could not be inspected at all, so no transparency judgment is made.; **A**: Not accessed — No text other than the title and bibliographic metadata was accessible. | METADATA_ONLY | DOI 10.1007/s00034-026-03782-1 |
| S2-001 | Channel State Information (CSI) Amplitude Coloring Scheme for Enhancing Accuracy of an Indoor Occupancy Detection System Using Wi-Fi Sensing | Son, Jaeseong; Park, Jaesung | 2024 | Applied Sciences | journal article | Refereed (journal) | Indoor occupancy detection (people counting) in indoor areas monitored by commodity Wi-Fi, including a resource-constrained single-antenna CSI capture setup on the narrowest Wi-Fi channel bandwidth. | Testbed/experiment — CSI measurements collected in diverse real-world scenarios and compared against traditional preprocessing methods. | Wi-Fi Sensing — the specific problem is that CSI amplitude distributions for different occupancy levels overlap, so preprocessing must sharpen the boundary between them to raise people-counting accuracy. | Nonlinear transformation that expands CSI amplitude into a three-channel vector, transmission-period based discretisation and aggregation of consecutive measurements, and a CNN trained for the occupancy-detection task. | More accurate and more robust people counting than traditional preprocessing "in diverse real-world scenarios", including the most resource-constrained single-antenna configuration; no metric values, scenario counts or numbers appear in the abstract. | Not accessed — the abstract states no author-declared limitation and the discussion section that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is that a preprocessing step raises occupancy-detection accuracy, and the named design is measurement-based evaluation in diverse real-world scenarios against traditional preprocessing, …; **T**: Not accessed — Reproducibility-relevant detail (transformation form, aggregation interval, CNN settings, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only …; **A**: Limited — Accuracy and robustness are named as criteria with traditional methods as the comparison target, but no metric values, numbers of scenarios or uncertainty are reported in the abstract, so the size of … | ABSTRACT_ONLY | DOI 10.3390/app14177850 |
| S2-002 | Exposing the CSI: A Systematic Investigation of CSI-based Wi-Fi Sensing Capabilities and Limitations | Cominelli, Marco; Gringoli, Francesco; Restuccia, Francesco | 2023 | IEEE International Conference on Pervasive Computing and Communications | conference paper | Refereed (conference) | CSI-based Wi-Fi sensing with modern IEEE 802.11ax (Wi-Fi 6) features — 160 MHz bandwidth, MIMO transmissions and higher spectral resolution — across three individuals, three environments and twelve activities. | Testbed/experiment — an extensive CSI collection campaign with Wi-Fi 6 hardware producing an 80-GB dataset (about two hours of CSI from three collectors) with video-derived anonymised ground truth, used to dissect a state-of-the-art sensing framework. | Wi-Fi Sensing — the problem is that a decade of sensing work rests on legacy 802.11n devices in tightly controlled settings, leaving the effect of Wi-Fi 6 features and the feasibility of environment-independent sensing unexplored. | Campaign-based benchmark construction with Wi-Fi 6 collectors plus controlled dissection of one state-of-the-art sensing framework across environments and individuals. | Two stated findings: MIMO transmissions and higher spectral resolution may be more beneficial than larger bandwidth for sensing, and the path to a truly environment-independent framework remains uncertain; the released 80-GB dataset is offered as the benchmark. No accuracy figures are quoted in the abstract. | Not accessed — no author-declared limitation appears in the abstract; the notable scope point visible there is that the benchmark rests on one sensing framework, three individuals and three environments. | **E**: Adequate — The claim is a benchmark statement about how Wi-Fi 6 features affect sensing, and the named design is a multi-person, multi-environment campaign with ground truth and a released dataset, which is the …; **T**: Not accessed — Reproducibility-relevant detail (collector hardware, capture parameters, framework configuration) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — The two headline findings are stated qualitatively and no accuracy values, comparison magnitudes or uncertainty appear in the abstract, so the strength of the reported effects cannot be checked from … | ABSTRACT_ONLY | DOI 10.1109/percom56429.2023.10099368 |
| S2-004 | MUSE-Fi: Contactless MUti-person SEnsing Exploiting Near-field Wi-Fi Channel Variation | Hu, Jingzhi; Zheng, Tianyue; Chen, Zhe; Wang, H.; Luo, Jun | 2023 | ACM Annual International Conference on Mobile Computing and Networking (MobiCom) | conference paper | Refereed (conference) | Contactless multi-person Wi-Fi sensing in realistic multi-user communication scenarios, using the CSI carried by traffic in and out of a device that sits very close to each subject. | Testbed/experiment — "extensive evaluations" of an implemented system across three typical sensing applications. | Wi-Fi Sensing — the problem is that Wi-Fi bandwidth gives insufficient range resolution to physically separate multiple subjects, which existing work avoids only by moving to GHz-bandwidth radars. | A near-field principle whereby the channel variation caused by the nearby subject overwhelms that of distant subjects, operationalised as three strategies — uplink CSI, downlink CSI and downlink beamforming feedback — with signal recovery from sparse per-user traffic. | The system is reported to handle multi-person sensing successfully for respiration monitoring, gesture detection and activity recognition; no accuracy figures, subject counts or baselines appear in the abstract. | Not accessed — the abstract declares no limitation and the evaluation discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is that a near-field separation principle makes multi-person Wi-Fi sensing physically separable, and the named design is extensive evaluation of an implementation across three application …; **T**: Not accessed — Reproducibility-relevant detail (hardware, CSI extraction, recovery algorithm settings) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the method …; **A**: Limited — The success of all three applications is asserted without any metric, baseline, participant count or uncertainty in the abstract, so the reported capability cannot be sized from the inspected text. | ABSTRACT_ONLY | DOI 10.1145/3570361.3613290 |
| S2-005 | Wi-Fi Sensing for Indoor Localization via Channel State Information: A Survey | Suroso, Dwi Joko; Adiyatma, Farid Yuli Martin; Cherntanomwong, Panarat | 2023 | ELKHA | journal article | Refereed (journal) | Device-free indoor localization in which the person or object carries no device, using parameters extracted from Wi-Fi communication links. | Survey — a review of recent trends in CSI-based indoor localization with Wi-Fi, covering advantages, challenges and future directions. | Wi-Fi Sensing — the addressed problem is orienting the reader in CSI-based indoor localization: what the passive, device-free Wi-Fi approach offers and where it is blocked. | Literature organisation and synthesis of CSI-based localization approaches, their reported performance and their integrability with other intelligent systems. | The review finds "tremendous benefits" from Wi-Fi sensing in localization, supported by reported performance and integrability with activity-recognition systems; no metric values, coverage counts or comparison figures appear in the abstract. | Not accessed — the abstract declares no limitation and the critical discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is expository — that Wi-Fi sensing offers advantages for indoor localization — and the named design is a survey of recent CSI-based localization work, which is the appropriate instrument …; **T**: Not accessed — Review conduct detail (search scope, inclusion criteria, synthesis method) sits in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the survey type, so no …; **A**: Limited — The review's benefit conclusion is stated qualitatively with no coverage statement, comparative performance summary or number of reviewed systems in the abstract, so the weight of the synthesis … | ABSTRACT_ONLY | DOI 10.26418/elkha.v15i2.70830 |
| S2-006 | Wi-Fi Sensing Tool Release: Gathering 802.11ax Channel State Information from a Commercial Wi-Fi Access Point | Zisheng, Wang,; Feng, Li,; Hangbin, Zhao,; Zihuan, Mao,; Yaodong, Zhang,; Qisheng, Huang,; Bo, Cao,; Mingming, Cao,; Baolin, He,; Qilin, Hou, | 2025 | arXiv (Cornell University) | preprint | Not refereed (preprint at accessed version) | Wi-Fi 6 (802.11ax) sensing research needing high-resolution CSI from commercial access points, at bandwidths up to 160 MHz and 512 subcarriers. | Testbed/experiment at tool level — customised firmware and open-source software implemented and released for configuring, collecting and parsing CSI; the abstract describes no measurement campaign. | Wi-Fi Sensing — the problem is that CSI extraction from commercial Wi-Fi access points is scarce and out of date, blocking next-generation sensing development. | A toolkit: modified AP firmware plus software tooling with documented command protocols (band selection, STA filtering, report configuration), a described CSI report structure and a Python graphical interface for real-time visualisation. | The claimed outcome is availability of high-resolution CSI capture up to 160 MHz and 512 subcarriers together with the released firmware and open-source tools; the abstract reports no validation measurement such as capture rate, CSI correctness or a sensing result. | Not accessed — the abstract declares no limitation and the evaluation section that would hold one lies outside ABSTRACT_ONLY access; visible scope point is that the artefact's firmware targets specific commercial AP hardware. | **E**: Adequate — The claim is a tool-release claim about enabling CSI capture from 802.11ax APs, and the named design is customised firmware plus released open-source software implementing that capture path, which …; **T**: Not accessed — Implementation detail (firmware changes, patch structure, CSI report field definitions, parsing code) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only …; **A**: Limited — Bandwidth and subcarrier counts and the released artefacts are stated, but no measurement validating the reported CSI (capture reliability, correctness, latency) and no uncertainty appear in the … | ABSTRACT_ONLY | DOI 10.48550/arxiv.2506.16957 |
| S2-007 | A Comparison of Machine Learning Algorithms for Wi-Fi Sensing Using CSI Data | Ali, Muhammad; Hendriks, Paul; Popping, Nadine; Levi, Shaul; Naveed, Arjmand | 2023 | Electronics | journal article | Refereed (journal) | Wi-Fi-based motion detection for smart-home and security services (fall detection, personal identification, gesture recognition, motion tracking), organised as baseline experiments for a commercial service provider. | Testbed/experiment — benchmark classification experiments on a publicly available CSI dataset, evaluating nine machine-learning techniques with six performance metrics. | Wi-Fi Sensing — the problem is algorithm selection: identifying which machine-learning family is most suitable for CSI-based motion detection among shallow and deep learners. | An orchestrated baseline comparison of nine shallow-learning and deep-learning classifiers on CSI amplitude/feature data for the motion-detection classification task. | Nine techniques are compared under six performance metrics to rank the best approach for motion detection on router CSI; the abstract names no metric values, dataset scale or winning algorithm. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is a comparative statement about which ML algorithm suits CSI motion detection, and the named design is a controlled benchmark of nine algorithms on a public CSI dataset under six metrics, …; **T**: Not accessed — Reproducibility-relevant detail (dataset identity, preprocessing, hyperparameters, train/test splits) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only …; **A**: Limited — Six metrics and nine algorithms are named, but no metric values, dataset size or uncertainty appear in the abstract, so the comparison cannot be checked or sized from the inspected text. | ABSTRACT_ONLY | DOI 10.3390/electronics12183935 |
| S2-008 | A survey on CSI-based Wi-Fi sensing datasets and models with a focus on reproducibility | Guarino, Idio; Carra, Damiano; Cominelli, Marco; Gringoli, Francesco; Cigno, Renato Lo | 2026 | Computer Communications | journal article | Refereed (journal) | CSI-based Wi-Fi sensing research as a whole, focused on the shared resources — public datasets, sensing models, preprocessing and code — that other work builds on. | Survey — a critical literature analysis in which reproducibility is the screening lens applied to published proposals. | Wi-Fi Sensing — the problem is that only a limited share of CSI-sensing proposals are potentially reproducible, because experimental detail, datasets or analysis code are often withheld. | Structured review of publicly available datasets (collection methodology and environmental characteristics) alongside existing sensing models with their code, preprocessing steps and evaluation procedures, closing with minimum requirements and best practices. | Findings: only a limited amount of proposals are potentially reproducible, and the field lacks minimum standards for verifiable contributions; the review supplies the requirements and best practices. No counts or metric values appear in the abstract. | Not accessed — the abstract declares no limitation and the meta-discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is a reproducibility judgement over the published corpus, and the named design is a systematic inspection of datasets with their collection methodology plus models with code and evaluation …; **T**: Not accessed — Review conduct detail (search strategy, inclusion criteria, how reproducibility was operationalised) sits in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only …; **A**: Limited — The central finding is stated qualitatively, with no dataset count, no distribution of reproducibility across proposals and no metric for the verifiability requirements, so its weight cannot be … | ABSTRACT_ONLY | DOI 10.1016/j.comcom.2026.108431 |
| S2-009 | A CSI Dataset for Wireless Human Sensing on 80 MHz Wi-Fi Channels | Meneghello, Francesca; Fabbro, Nicolò Dal; Garlisi, Domenico; Tinnirello, Ilenia; Rossi, Michele | 2023 | IEEE Communications Magazine | journal article | Refereed (journal) | Human sensing over IEEE 802.11ac 80 MHz channels, with domain diversity across thirteen subjects, several environments, multiple days and different hardware, including a semi-anechoic chamber and a blocked direct path. | Testbed/experiment — a measurement-campaign dataset release; no classifier performance claim is made in the abstract. | Wi-Fi Sensing — the problem is that the public CSI datasets available are mostly obsolete 20/40 MHz collections with little domain diversity, which stalls domain-adaptive algorithm design. | A campaign protocol over 80 MHz 802.11ac channels varying subject, environment, day and hardware, with additional non-line-of-sight conditions obtained by blocking the transmitter–receiver direct path and by measuring in a semi-anechoic chamber. | Concrete reported outcomes at dataset level: more than thirteen hours of CSI readings (23.6 GB), released on IEEE DataPort, supporting activity/identity recognition and people-counting experiments; no sensing accuracy results are given with the release. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; visible scope point is that the "no multipath" chamber condition and the blocked-path set are single-site arrangements. | **E**: Adequate — The claim is a domain-diverse 80 MHz dataset for domain-adaptive sensing research, and the named design is a multi-subject, multi-environment, multi-hardware campaign that includes the harder …; **T**: Not accessed — Reproducibility-relevant detail (transmitter/receiver hardware models, sampling rate, campaign schedule, label scheme) lives in the method sections, which ABSTRACT_ONLY access does not reach; the …; **A**: Adequate — The abstract states the measurable properties of the contribution — thirteen subjects, over thirteen hours, 23.6 GB, named intended tasks and a public repository — which is proportionate to a dataset … | ABSTRACT_ONLY | DOI 10.1109/mcom.005.2200720 |
| S2-010 | RSSI–CSI Measurement and Variation Mitigation With Commodity Wi-Fi Device | Wei, Bo; Song, Hang; Katto, Jiro; Kikkawa, Takamaro | 2022 | IEEE Internet of Things Journal | journal article | Refereed (journal) | Commodity Wi-Fi sensing that relies jointly on RSSI and CSI amplitude/phase, at the level of physical measurement conditions rather than an application. | Testbed/experiment — a conducted setup with power divider and RF cables and quantitatively controlled attenuation, sweeping channel conditions. | Wi-Fi Sensing — the problem is twofold: the RSSI–CSI relationship is unexplained in the literature and measurement variation of the Wi-Fi signal is rarely characterised, which degrades sensing results. | A quantitative measurement study using wired transmission with RF attenuators, relating RSSI to CSI and characterising amplitude/phase measurement variation across attenuation levels, leading to an active control mechanism for stability. | Concrete criteria are reported: for reliable amplitude and phase measurement the channel attenuation should not exceed 60 dB, and the difference between two channels should stay below 10 dB; an active control mechanism is proposed to maintain stability. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; visible scope point is that the wired, direct-connect setup is not a propagation environment. | **E**: Adequate — The claim is a set of measurement-validity criteria for commodity RSSI/CSI, and the named design is a controlled conducted experiment with quantitative attenuation sweeps, which is the right …; **T**: Not accessed — Reproducibility-relevant detail (device models, attenuator steps, packet counts, phase calibration) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only …; **A**: Adequate — Two explicit numeric criteria (60 dB attenuation ceiling, 10 dB inter-channel difference) are reported together with the mechanism proposed to hold them, giving a checkable outcome at abstract … | ABSTRACT_ONLY | DOI 10.1109/jiot.2022.3223525 |
| S2-011 | AutoFi: Toward Automatic Wi-Fi Human Sensing via Geometric Self-Supervised Learning | Yang, Jianfei; Chen, Xinyan; Zou, Han; Wang, Dazhuo; Xie, Lihua | 2022 | IEEE Internet of Things Journal | journal article | Refereed (journal) | Smart-home Wi-Fi human sensing on a pair of Atheros access points, plus public corpora (UT-HAR, Widar) used for cross-task transfer. | Mixed — real implementation and evaluation on commodity APs for gait recognition, plus simulation of cross-task transfer on public datasets. | Wi-Fi Sensing — the problem is environmental dependency combined with the impracticality of collecting well-segmented, balanced CSI in each new environment; only random low-quality CSI is easy to obtain. | Geometric self-supervised learning on unlabelled, randomly captured low-quality CSI, with knowledge then transferred to user-defined tasks (cross-task transfer), released as code. | Transferred knowledge reaches state-of-the-art gait recognition on the Atheros pair and "satisfactory results" on activity recognition (UT-HAR) and gesture recognition (Widar) without prior training; the abstract gives no accuracy values or participant counts. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim spans annotation-efficient learning and cross-task transfer, and the named design covers both a real AP implementation with gait recognition and transfer experiments on two public datasets, …; **T**: Not accessed — Reproducibility-relevant detail (the geometric self-supervision objective, encoder settings, transfer protocol) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract …; **A**: Limited — The results are asserted as state-of-the-art and satisfactory without any metric, baseline value or uncertainty in the abstract, so the gains and the meaning of "satisfactory" on the transferred … | ABSTRACT_ONLY | DOI 10.1109/jiot.2022.3228820 |
| S2-012 | A Robust CSI-Based Wi-Fi Passive Sensing Method Using Attention Mechanism Deep Learning | He, Zhengran; Zhang, Xixi; Wang, Yu; Lin, Yun; Gui, Guan; Gacanin, Haris | 2023 | IEEE Internet of Things Journal | journal article | Refereed (journal) | Wi-Fi passive sensing for human activity recognition in advanced wireless systems, motivated by low deployment cost and wide applicability. | Simulation — the abstract states that "simulation results are provided" to confirm recognition performance, computational complexity and robustness, without naming a dataset or capture setup. | Wi-Fi Sensing — the problem is that existing CSI passive-sensing methods suffer low sensing accuracy, high computational complexity and weak model robustness at once. | A hybrid CNN with attention-based bidirectional LSTM (CNN-ABLSTM): convolutional layers for redundancy and complexity reduction, an attention mechanism for robustness, and bidirectional temporal modelling on CSI. | Reported against CNN, LSTM and other networks: recognition accuracy improved by up to 4%, computation reduced, and 97% accuracy retained across different scenes, interpreted as a certain robustness. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; visible scope point is that the evaluation is described only as simulation. | **E**: Limited — The abstract reports the evaluation as "simulation results" for what is presented as a CSI measurement task, and it names neither a dataset nor a measurement campaign, so how the CSI data and its …; **T**: Not accessed — Reproducibility-relevant detail (layer configuration, attention formulation, training regime, CSI preprocessing) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract …; **A**: Adequate — Three comparison targets are named and quantified outcomes are given (up to 4% accuracy gain, 97% accuracy retained across scenes, reduced computation), which supports the stated conclusion at … | ABSTRACT_ONLY | DOI 10.1109/jiot.2023.3275545 |
| S2-013 | Efficient Wi-Fi Sensing for IoT Forensics with Lossy Compression of CSI Data | Cerutti, Paolo; Palmese, Fabio; Cominelli, Marco; Redondi, Alessandro E. C. | 2025 | International Conference on Distributed Computing in Smart Systems and the Internet of Things (DCOSS-IoT) | conference paper | Refereed (conference) | Resource-constrained IoT deployments and IoT forensic investigations that use ambient Wi-Fi CSI, where storage, transmission and processing capacity is limited. | Testbed/experiment — an evaluation of lossy compression schemes on sensing accuracy; the abstract names neither the CSI dataset nor the capture setup. | Wi-Fi Sensing — the problem is CSI's high dimensionality against the storage and processing limits of IoT devices, and whether lossy compression can shrink it without losing sensing performance. | Traditional lossy compression, notably principal component analysis, compared with a deep-learning-based compression approach, evaluated across two sensing applications. | PCA-based compression markedly reduces CSI volume while preserving classification performance, and the deep model reaches compression ratios up to 16000:1 with minimal impact on sensing performance but needs careful tuning and more computation; both are reported as feasible in IoT forensic pipelines. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; visible scope point is that the accuracy cost of compression is reported only for two applications. | **E**: Limited — The claim is that lossy compression can be inserted into sensing pipelines without harming accuracy, but the abstract names no dataset, capture configuration or application specifics, so the …; **T**: Not accessed — Reproducibility-relevant detail (component counts, model architecture, quantisation settings, evaluation protocol) lives in the method sections, which ABSTRACT_ONLY access does not reach; the …; **A**: Adequate — The abstract reports a quantified ratio (up to 16000:1) with a stated effect on sensing performance, a separate finding for PCA, an explicit trade-off (tuning and compute cost) and two applications, … | ABSTRACT_ONLY | DOI 10.1109/dcoss-iot65416.2025.00083 |
| S2-014 | ReWiS: Reliable Wi-Fi Sensing Through Few-Shot Multi-Antenna Multi-Receiver CSI Learning | Bahadori, Niloofar; Ashdown, Jonathan; Restuccia, Francesco | 2022 | IEEE International Symposium on a World of Wireless, Mobile and Multimedia Networks (WoWMoM) | conference paper | Refereed (conference) | Environment-independent Wi-Fi sensing for remote health care, home/office security and surveillance, prototyped on off-the-shelf Wi-Fi equipment and evaluated in three different propagation environments with two human subjects. | Testbed/experiment — a prototype on commodity hardware plus an extensive data-collection campaign in three environments, comparing against an existing CNN-based approach. | Wi-Fi Sensing — the problem is that CSI classifiers need large labelled collections and heavy feature engineering yet lose accuracy in a new, untrained environment. | Few-shot learning as the inference engine, with multi-antenna, multi-receiver and fine-grained frequency diversity, and an SVD-based input normalisation that makes the few-shot input independent of the number of receive antennas. | About 40% improvement over single-antenna low-resolution approaches, 35% higher accuracy than the CNN baseline, and under 10% accuracy drop in new environments against more than 45% for the CNN; a 60 GB dataset and the code repository are pledged for release. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; visible scope point is the two-subject, three-environment evaluation base. | **E**: Adequate — The claim is environment-independent sensing with far less labelled data, and the named design pairs a commodity-hardware prototype with a three-environment collection campaign and a direct …; **T**: Not accessed — Reproducibility-relevant detail (few-shot engine configuration, diversity combination, SVD normalisation derivation) lives in the method sections, which ABSTRACT_ONLY access does not reach; the …; **A**: Adequate — Quantified relative gains (about 40%, 35%, and a cross-environment drop of under 10% versus over 45%), an analysis of each diversity component and a named baseline support the stated conclusion at … | ABSTRACT_ONLY | DOI 10.1109/wowmom54355.2022.00027 |
| S2-015 | Using Wi-Fi Signal as Sensing Medium: Passive Radar, Channel State Information and Followups | Tan, Bo; Sun, Bo | 2022 | arXiv (Cornell University) | preprint | Not refereed (preprint at accessed version) | Indoor human sensing from ambient Wi-Fi bursts, spanning the radar and computer-science traditions and their impact in security, healthcare and human–machine interaction. | Tutorial/expository — a comparative introduction of passive-radar-based and CSI-based approaches rather than an empirical study. | Wi-Fi Sensing — the problem is that two research communities exploit the same Wi-Fi bursts with different vocabularies, so the article reconciles their design principles and signal processing for practitioners and end users. | Comparative exposition of passive-radar design principles and CSI-based processing, each illustrated with representative application scenarios, closing with opportunities and challenges. | The outcome is an organised comparison of the two Wi-Fi sensing routes plus a stated set of opportunities and challenges; no performance claim needing metrics is made, and the abstract quotes no numbers. | Not accessed — the abstract declares no limitation and the closing discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is expository — that the two Wi-Fi sensing traditions can be set against each other — and the named design is a comparative introduction of both routes with application scenarios, which is …; **T**: Not accessed — Detail of how the comparison is scoped and structured (taxonomy, selection of representative systems) lies in the body, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Adequate — For a tutorial the assessment vehicle is the analytical comparison of design principles plus the stated opportunities and challenges, both of which the abstract does describe, so claim and support … | ABSTRACT_ONLY | DOI 10.48550/arxiv.2201.03005 |
| S2-016 | CSI-JEPA: Towards Foundation Representations for Ubiquitous Wi-Fi Sensing with Minimal Supervision | Luo, Xuanhao; Li, Zhizhen; Liu, Yuchen | 2026 | arXiv (Cornell University) | preprint | Not refereed (preprint at accessed version) | Ubiquitous Wi-Fi sensing across heterogeneous devices, users, environments and CSI organisations, where unlabelled CSI is abundant and labels are costly. | Testbed/experiment — offline evaluation on seven real-world Wi-Fi sensing tasks with frozen-encoder adaptation, including unseen tasks, environments and hardware platforms. | Wi-Fi Sensing — the problem is task-, device-, user- and environment-specific supervised training, which does not scale to practical deployments. | Self-supervised predictive representation learning: joint time–subcarrier tokenisation of CSI, a channel-variation-aware masking strategy that prioritises dynamics-rich regions, prediction of masked-region latent features, then a frozen encoder with lightweight task-specific adapters. | Up to 10.64 percentage points mean accuracy gain over a supervised Transformer, matched-budget label savings up to 95.0%, and up to 22.92 pp better adaptation to unseen tasks, environments, hardware and CSI organisations. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is that pretrained representations transfer across tasks, devices and environments, and the named design evaluates seven real-world tasks plus unseen-task, unseen-environment and …; **T**: Not accessed — Reproducibility-relevant detail (tokeniser, masking ratios, pretraining corpus, adapter design, training budget) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract …; **A**: Adequate — Quantified gains with stated units (percentage points), a named baseline family, an explicit label-budget measure and transfer deltas support the stated conclusion at abstract granularity. | ABSTRACT_ONLY | DOI 10.48550/arxiv.2605.14171 |
| S2-017 | Extracting Range-Doppler Information of Moving Targets from Wi-Fi Channel State Information | Sanson, Jessica B.; Shah, Rahul C.; Pinaroc, Maximilian; Frascolla, Valerio | 2025 | Globecom | conference paper | Refereed (conference) | Monostatic moving-target sensing with a commercial Intel Wi-Fi AX211 network interface card that is not designed for full-duplex operation, in realistic indoor environments. | Testbed/experiment — the method is validated on the commercial NIC with detection and tracking of moving objects in realistic environments. | Wi-Fi Sensing — the problem is that a single-transceiver setup suffers hardware asynchronisation phase errors and strong transmit–receive antenna coupling that drowns the motion signal of interest. | A phase-domain signal-processing chain with three components: time-offset cancellation, phase-alignment correction, and transmit/receive coupling mitigation, applied to Wi-Fi CSI. | Centimetre-level accuracy claimed for range and Doppler estimation of moving targets, with successful detection and tracking in realistic environments and no modification to the off-the-shelf hardware; the abstract reports no error statistics, ground-truth reference or baseline. | Not accessed — the abstract declares no limitation and the evaluation discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is a feasibility claim that off-the-shelf single-transceiver hardware can yield range and Doppler information, and the named design is validation on exactly such a commercial NIC in …; **T**: Not accessed — Reproducibility-relevant detail (offset estimation, alignment procedure, coupling-cancellation derivation, frame parameters) lives in the method sections, which ABSTRACT_ONLY access does not reach; …; **A**: Limited — A centimetre-level accuracy claim is made without any error magnitude, ground-truth reference, target-speed range or uncertainty in the abstract, so the precision claim cannot be checked from the … | ABSTRACT_ONLY | DOI 10.1109/globecom59602.2025.11431712 |
| S2-018 | WiSenseNet: A Unified Foundation Model for Diverse Wi-Fi Sensing Tasks Using Channel State Information | Lyons, Niall; Pandey, Ashutosh; Santra, Avik | 2025 | IEEE International Conference on Acoustics Speech and Signal Processing | conference paper | Refereed (conference) | Multi-task Wi-Fi sensing — gesture recognition, gait analysis, human activity recognition and occupancy/presence detection — on multiple public benchmark datasets. | Testbed/experiment in the benchmark sense — rigorous experiments and an ablation study on multiple benchmark CSI datasets, compared with CNN and Transformer baselines. | Wi-Fi Sensing — the problem is that task-specific architectures generalise poorly and need per-task data, which blocks one model serving diverse sensing applications. | A foundation model borrowing large-language-model design: hybrid self-attention and state-space (Mamba-style) layers over CSI to capture spatio-temporal dependencies, with an ablation over task-specific configurations. | 97.4% gesture-recognition accuracy at 797.70K MACs, surpassing CNN and Transformer baselines by 3.6% and 1.8% while cutting complexity by 66%; 95.4% activity recognition, 94% gait analysis, 89.7% presence detection at 462.34K MACs. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is cross-task superiority of one architecture at lower cost, and the named design is multi-dataset benchmarking against the model families it claims to beat plus an ablation, which fits an …; **T**: Not accessed — Reproducibility-relevant detail (layer counts, state-space formulation, pretraining corpus, adapter/task heads, hyperparameters) lives in the method sections, which ABSTRACT_ONLY access does not …; **A**: Adequate — Per-task accuracy values, a compute metric (MACs), named baseline families and quantified gains and reductions are reported, which supports the stated conclusion at abstract granularity. | ABSTRACT_ONLY | DOI 10.1109/icassp49660.2025.10890551 |
| S2-019 | Estimating Operating States of Numerical Control Milling Machines Using Wi-Fi Sensing and Channel State Information | Matsuzaki, Takanori; Horiuchi, Kozo; Shiratsuchi, Hiroshi | 2024 | International Journal of Software Innovation | journal article | Refereed (journal) | Industrial machine-tool monitoring: a numerical-control milling machine processing material, monitored without contact sensors, with the ultimate aim of detecting tool failures. | Testbed/experiment — a preliminary evaluation in which the NC machine tool is controlled to change its operational state during material processing while CSI is measured from a Wi-Fi module. | Wi-Fi Sensing — the problem is contact-free estimation of a machine's operating state and the material being machined from fluctuations in ambient Wi-Fi radio waves. | CSI acquisition from a Wi-Fi module during machining, with state estimation based on changes in the radio waves and comparison against the vibration-history logic used for fault prediction. | The abstract reports that CSI can estimate the operating and machining states of the milling machine; no accuracy value, number of states, number of trials or comparison baseline appears in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the authors themselves frame the study as a preliminary evaluation. | **E**: Adequate — The claim is a possibility claim — that CSI can estimate operating and machining states — and the named design is a controlled experiment on the actual machine that varies its operational state …; **T**: Not accessed — Reproducibility-relevant detail (Wi-Fi module, antenna placement, sampling, classifier, state labelling) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names …; **A**: Limited — No accuracy value, class count, repeated-trial count or comparison against the vibration-based reference is reported in the abstract, so the strength of the estimation result cannot be judged from … | ABSTRACT_ONLY | DOI 10.4018/ijsi.358456 |
| S2-020 | Pre-processing of CSI signal for Wi-Fi sensing-based motion detection | Tokunaga, Koichi; Xiang, Yang; Nagazawa, Ryuji; Kameoka, Ryohei; Nguyen, Kien Trung; Ma, Jing; Shioda, Shigeo; Sekiya, Hiroo | 2025 | Nonlinear Theory and Its Applications IEICE | journal article | Refereed (journal) | Motion detection for intrusion detection and smart environments, using CSI amplitude and phase from Wi-Fi links. | Testbed/experiment — "experimental evaluations" of the preprocessing plus classifier pipeline against existing methods; the abstract names no dataset or capture setup. | Wi-Fi Sensing — the problem is twofold CSI corruption: amplitude bias along the subcarrier direction and high-frequency noise in the temporal domain, both of which mislead classification. | DC-component removal and lowpass filtering as preprocessing, followed by a CNN–LSTM architecture that extracts spatial and temporal features from the cleaned CSI. | The system performs better than existing methods, especially for small movements, with a 17.4% improvement in true negative rate and enhanced robustness to environmental variations; the abstract names no baseline identity or uncertainty. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is that the preprocessing improves detection accuracy relative to existing methods, and the named design is an experimental comparison of the full pipeline against those methods, which fits …; **T**: Not accessed — Reproducibility-relevant detail (filter cut-offs, DC-removal formulation, CNN/LSTM configuration, dataset) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names …; **A**: Limited — One metric improvement (17.4% in true negative rate) is quantified, but the compared methods are unnamed, and no other metric, test conditions or uncertainty appear in the abstract, restricting … | ABSTRACT_ONLY | DOI 10.1587/nolta.16.506 |
| S2-021 | Inside the Channel: A Stochastic Analysis of the CSI for Wi-Fi Sensing | Tonini, Elena; Cigno, Renato Lo; Gringoli, Francesco; Cominelli, Marco | 2026 | IEEE Internet of Things Journal | journal article | Refereed (journal) | Ambient Wi-Fi CSI sensing across real-world experimental conditions, bandwidths and hardware, including resource-constrained IoT devices. | Mixed — stochastic modelling and autocorrelation analysis of measured CSI from a wide range of real-world conditions, followed by a proof-of-concept sensing method built on the characterisation. | Wi-Fi Sensing — the problem is that Wi-Fi sensing tools exploit CSI without a statistical characterisation of CSI structure and behaviour across varying environmental conditions. | Modelling short-term amplitude increments as a heavy-tailed T Location Scale process, autocorrelation analysis of amplitude and increments, then a formal uniform CSI representation with a distance-based sample-comparison metric used by a training-free static/dynamic discriminator. | The increments are accurately modelled by the T Location Scale family regardless of bandwidth, hardware and environmental dynamics; residual memory indicates non-Markovian amplitude evolution; the metric-based lightweight method accurately discriminates static from dynamic environments, claimed as suitable for IoT without complex learning. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is a distributional statement about CSI amplitude across conditions plus a derived sensing method, and the named design fits both parts: analysis of measured CSI from many real conditions, …; **T**: Not accessed — Reproducibility-relevant detail (fit procedure, estimator definitions, the distance metric's form, dataset composition) lives in the method sections, which ABSTRACT_ONLY access does not reach; the …; **A**: Limited — The claims are stated as accurate modelling and accurate discrimination, but no goodness-of-fit statistics, discrimination accuracy or condition counts appear in the abstract, so the strength of … | ABSTRACT_ONLY | DOI 10.1109/jiot.2026.3725869 |
| S2-022 | Wi-Chat: Large Language Model Powered Wi-Fi Sensing | Haopeng, Zhang,; Yili, Ren,; Yuan, Haohan; Zhang, Jingzhe; Shen, Yitong | 2025 | arXiv (Cornell University) | preprint | Not refereed (preprint at accessed version) | Wi-Fi-based human activity recognition on real-world CSI datasets, approached as an accessibility problem for non-specialist deployment. | Testbed/experiment — experiments on real-world Wi-Fi datasets evaluating zero-shot recognition; the abstract names neither the datasets nor any signal-processing baseline. | Wi-Fi Sensing — the problem is whether large language models can interpret raw CSI without conventional signal-processing pipelines, which currently gate access to Wi-Fi sensing. | Prompting an LLM with Wi-Fi sensing principles and physical-model knowledge so that the model reasons directly over raw CSI, enabling zero-shot activity recognition. | The abstract reports that LLMs exhibit strong reasoning capability and achieve zero-shot activity recognition on real-world datasets, proposing a new paradigm; no accuracy value, baseline or dataset name appears in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is that an LLM can perform zero-shot activity recognition from raw CSI, and the named design is evaluation on real-world Wi-Fi datasets, which is the design that claim requires even though …; **T**: Not accessed — Reproducibility-relevant detail (prompt construction, physical-knowledge encoding, LLM version, CSI input encoding) lives in the method sections, which ABSTRACT_ONLY access does not reach; the …; **A**: Limited — Zero-shot recognition and "strong reasoning" are asserted without any accuracy value, baseline comparison or uncertainty in the abstract, so the reported capability cannot be sized from the inspected … | ABSTRACT_ONLY | DOI 10.48550/arxiv.2502.12421 |
| S2-023 | Wi-Con: Wi-Fi Channel State Information for Sensing in Confined Environments | Sothyrajah, Prarththanan; Ravichandran, Ragavan; Gunasekaran, Dilagshan; Neminathan, Nerththiga; Días, Dileeka; Gayan, Samiru | 2024 | IEEE Region 10 Conference (TENCON) | conference paper | Refereed (conference) | Confined-space sensing inside an industrial beverage cooler, where device placement is constrained and line-of-sight obstruction and near-field effects dominate the channel. | Testbed/experiment — experiments inside the cooler reporting an accuracy figure for dynamic events. | Wi-Fi Sensing — the problem is that CSI is unstable in confined enclosures because near-field coupling and obstructed line of sight break the assumptions behind ordinary indoor CSI sensing. | Combinations of data preprocessing and input-feature definitions designed to compensate for line-of-sight obstruction and near-field effects, combined with machine-learning classification of dynamic conditions. | 89% accuracy for dynamic conditions such as door movement and item removal in the confined-environment experiments; no baseline, per-event breakdown or uncertainty appears in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is that CSI sensing works in a confined enclosure once placement effects are compensated, and the named design is experiment inside that enclosure on the dynamic events the claim covers, …; **T**: Not accessed — Reproducibility-relevant detail (preprocessing chain, feature definitions, device placement, classifier) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names …; **A**: Limited — A single aggregate accuracy (89%) is reported for a mixed set of dynamic events with no baseline, per-class breakdown or uncertainty in the abstract, restricting interpretation of what the figure … | ABSTRACT_ONLY | DOI 10.1109/tencon61640.2024.10903007 |
| S2-024 | Multi-Band Wi-Fi Sensing With Matched Feature Granularity | Yu, Jianyuan; Wang, Pu; Koike–Akino, Toshiaki; Wang, Ye; Orlik, Philip V.; Buehrer, Richard Michael | 2022 | IEEE Internet of Things Journal | journal article | Refereed (journal) | Multiband Wi-Fi sensing that combines 5 GHz CSI with 60 GHz mid-grained beam SNR (bSNR) from the millimetre-wave beam-training phase, for pose recognition, occupancy sensing and indoor localization. | Testbed/experiment — validation on three sensing applications using in-house experimental datasets, with an ablation over labelled-data amount, latent-space dimension and learning rate. | Wi-Fi Sensing — the problem is fusing features of very different granularity across bands, and doing so when labelled training data are scarce. | A multiband fusion network with granularity matching (GM) that pairs CSI and bSNR feature maps at different levels using learnable weights, pretrained unsupervised by an autoencoder and fine-tuned through separate task-specific heads. | Comparison against a list of baselines demonstrates the effectiveness of granularity matching for the three applications, supported by ablations over label amount, latent dimension and learning rate; no metric values appear in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; visible scope point is that the evaluation uses in-house datasets only. | **E**: Adequate — The claim is that cross-granularity fusion beats existing baselines across three tasks, and the named design is multi-application evaluation on in-house experimental data with baseline comparison and …; **T**: Not accessed — Reproducibility-relevant detail (fusion layer configuration, pretraining objective, granularity pairing rules, fine-tuning protocol) lives in the method sections, which ABSTRACT_ONLY access does not …; **A**: Limited — The baselines are unnamed and no metric value, gain magnitude or uncertainty appears in the abstract, so the effectiveness claim and the ablation outcomes cannot be examined from the inspected text. | ABSTRACT_ONLY | DOI 10.1109/jiot.2022.3190826 |
| S2-025 | CSI Phase Averaging for High-Sensitivity Wi-Fi Sensing in Low-Multipath Environments | Suzuki, Toshinori; Ogura, Shin-ichiro; Morishima, Yu; Matsuura, Hiroshi | 2026 | arXiv (Cornell University) | preprint | Not refereed (preprint at accessed version) | Outdoor Wi-Fi sensing in a low-multipath orchard environment, using Compressed Beamforming frames from commercial IEEE 802.11ac devices to detect birds. | Testbed/experiment — experimental evaluation with commercial 802.11ac hardware outdoors, with the theoretical basis of the method also described. | Wi-Fi Sensing — the problem is that low-multipath outdoor settings are considered unfavourable for Wi-Fi sensing, and device-originated phase offsets plus quantization and thermal noise limit sensitivity. | A model-driven, low-complexity method exploiting the structure of CSI phase components in low-multipath channels to mitigate device phase offsets, with phase averaging providing processing gain against random noise. | Birds are detected even when several metres away from the direct transmitter–receiver path, and vegetation-movement fluctuations are reported negligible below 3 m/s wind; no detection rate, false-alarm rate or range value is quantified in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is that the phase-averaging method detects small moving targets outdoors with commercial hardware, and the named design is experimental evaluation on 802.11ac beamforming frames in the …; **T**: Not accessed — Reproducibility-relevant detail (the phase model, averaging window, frame selection, calibration) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — Detection is reported qualitatively ("several meters", wind below 3 m/s) with no detection rate, false-alarm rate, distance sweep or uncertainty in the abstract, so sensitivity cannot be sized from … | ABSTRACT_ONLY | DOI 10.48550/arxiv.2606.07347 |
| S2-028 | Room-Level Occupancy Estimation via Wi-Fi Channel State Information on ESP32 Nodes: A Multi-Zone Experimental Study with Formal CSI–Occupancy Modeling | Chaudhari, Saurav; Pise, K. G.; Fukate, Dinesh; Gawande, Shantanu P. | 2026 | Preprints.org | preprint | Not refereed (preprint at accessed version) | Smart-building room-level occupancy for demand-driven HVAC control and space-utilisation analytics, using low-cost ESP32 nodes exposing 2.4 GHz CSI across three residential rooms and one small office zone, with inference on a Raspberry Pi edge node. | Testbed/experiment — a multi-zone campaign yielding more than 250 hours of labelled CSI, with room occupancy (0, 1, ≥2 persons) ground-truthed by door sensors and schedule logs, plus cross-zone transfer experiments. | Wi-Fi Sensing — the problem is replacing PIR and camera instrumentation, which needs dense placement, line of sight and frequent maintenance, with passive CSI-based room-level occupancy. | A formal CSI–occupancy model treating each link's complex CSI as a superposition of environment-dependent and occupancy-dependent components, a mathematically defined feature set (per-subcarrier amplitude statistics, Doppler-band energy, inter-subcarrier correlation), and three lightweight classifiers, together with a derived accuracy bound under label noise and a simple calibration scheme. | Gradient boosting reaches zone-averaged F1 of 0.96 for binary and 0.89 for three-class occupancy at 38 ms median inference latency on a Raspberry Pi edge node, with cross-zone transfer analysed and a label-noise accuracy bound derived. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is that commodity ESP32 CSI supports room-level occupancy sensing, and the named design is a 250-hour, four-zone campaign with door-sensor ground truth plus cross-zone transfer, which is …; **T**: Not accessed — Reproducibility-relevant detail (feature formulas, classifier hyperparameters, calibration procedure, bound derivation) lives in the method sections, which ABSTRACT_ONLY access does not reach; the …; **A**: Adequate — F1 values are reported separately for the binary and three-class tasks, together with latency, a named edge platform and a cross-zone transfer analysis, which supports the stated conclusion at … | ABSTRACT_ONLY | DOI 10.20944/preprints202601.2295.v1 |
| S2-029 | Joint Contactless Temperature, Humidity, and Occupancy Sensing via Wi-Fi Channel State Information on ESP32 Nodes | Chaudhari, Saurav; Pise, K. G.; Fukate, Dinesh; Gawande, Shantanu P. | 2026 | Research Square | preprint | Not refereed (preprint at accessed version) | Smart buildings where ambient temperature, relative humidity and occupancy must be monitored for HVAC control, using ESP32-WROOM-32 nodes in a climate chamber and three real indoor environments (laboratory, office, residential). | Testbed/experiment — chamber experiments over 15–35 °C and 30–80% RH, three real-world environments, and a 21-day field deployment. | Wi-Fi Sensing — the problem is that dense dedicated environmental and motion instrumentation carries hardware, wiring and maintenance cost, so one passive CSI pipeline must estimate several variables at once. | Refractive-index propagation modelling with the Gladstone–Dale relation extended to water-vapour density to derive temperature and humidity sensitivities, hybrid features (statistical descriptors plus discrete wavelet coefficients over 30 subcarriers), and a shared gradient-boosting backbone with three task-specific heads. | MAE 0.72 °C for temperature, 4.6% for relative humidity and 95.1% F1 for binary occupancy at 47 ms on-device latency; the multi-task model improves temperature MAE by 13% and humidity MAE by 18% over separately trained single-task baselines, with stable 21-day operation under daily calibration. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim spans three estimated quantities and their joint estimation, and the named design covers a controlled chamber spanning the claimed ranges, three real environments and a multi-week …; **T**: Not accessed — Reproducibility-relevant detail (derivation of the extended relation, feature definitions, boosting configuration, calibration protocol) lives in the method sections, which ABSTRACT_ONLY access does …; **A**: Adequate — Per-variable error metrics with units, an F1 for the classification task, an on-device latency, quantified multi-task gains against single-task baselines and a deployment duration are all reported, … | ABSTRACT_ONLY | DOI 10.21203/rs.3.rs-8690669/v1 |
| S2-030 | RF-Based Human Activity Recognition Using Wi-Fi Channel State Information (CSI) | Rathi, Snehal R.; Kumar, Ashish; Sharma, Aryaa; Khantwal, Baladitya; Jha, Aryan | 2026 | International Conference on Computing, Communication and Green Engineering (CCGE) | conference paper | Refereed (conference) | Device-free human activity recognition for patient monitoring and assisted living, using standard Wi-Fi routers instead of cameras or wearables. | Testbed/experiment — evaluation on the public WiAR CSI benchmark, compared against CNN and LSTM baselines. | Wi-Fi Sensing — the problem is that spectrogram conversion and other costly signal processing inflate computation, so activity recognition should work on raw CSI amplitude time series. | Instance normalisation and stochastic data augmentation over raw CSI amplitude, followed by a 1D-CNN for short-term motion features, a BiLSTM for long-term temporal dependencies and an attention layer selecting informative time intervals. | 94.01% accuracy on the WiAR set, outperforming baseline CNN and LSTM models on classification accuracy. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; visible scope point is the single public benchmark used for evaluation. | **E**: Adequate — The claim is an accuracy advantage over specified model families on a benchmark, and the named design is evaluation on that public dataset against CNN and LSTM baselines, which fits a comparative …; **T**: Not accessed — Reproducibility-relevant detail (augmentation schemes, layer configuration, training regime, preprocessing steps) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract …; **A**: Adequate — A named dataset, a quantified accuracy figure and named baseline families are reported, which supports the stated conclusion at abstract granularity, although no uncertainty or per-class breakdown is … | ABSTRACT_ONLY | DOI 10.1109/ccge67142.2026.11581578 |
| S2-031 | Learning Motion-Induced Channel Dynamics with Multiresolution Multiplex Graphs for Wi-Fi CSI-Based Human Activity Sensing | Xiao, Ying; Li, Lin; Zheng, Haiyong | 2026 | Sensors | journal article | Refereed (journal) | Indoor human activity recognition from Wi-Fi CSI under device, environment and user change, evaluated on the CSI-Bench protocols, with an additional controlled multipath study. | Mixed — benchmark experiments on CSI-Bench with ten locally re-evaluated baselines, plus a controlled multipath study testing the physical interpretation of signed amplitude correlations. | Wi-Fi Sensing — the problem is that device, environment and user changes perturb both the channel responses and the relations between subcarriers, degrading activity recognition. | Valid-subcarrier alignment, temporal decomposition into residual components at multiple resolutions plus a smooth component, a multiresolution graph propagating along positive and negative subcarrier relations with energy-guided cross-resolution propagation, and a gate that folds the graph representation into a response classifier. | Weighted-F1 of 95.96%, 50.16%, 44.08% and 52.19% on the four protocols, cross-domain mean 48.81%, exceeding the strongest of ten re-evaluated baselines by 4.84 points, with the cross-domain level reported openly. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; visible scope point is that cross-domain F1 stays near 50% for three of the four protocols. | **E**: Adequate — The claim is cross-domain robustness plus a physical reading of signed subcarrier correlations, and the named design covers both: benchmark evaluation across four protocols with locally re-evaluated …; **T**: Not accessed — Reproducibility-relevant detail (decomposition filters, graph construction, gating formulation, training settings) lives in the method sections, which ABSTRACT_ONLY access does not reach; the …; **A**: Adequate — Protocol-wise scores, an explicit cross-domain mean, a stated margin over the strongest of ten re-evaluated baselines and openly low cross-domain values support the conclusion at abstract granularity … | ABSTRACT_ONLY | DOI 10.3390/s26185961 |
| S2-032 | Wi-Fi CSI-based Vibration Sensing for Industrial Fault Detection | Tias, Tahsin Azad; Asaduzzaman, Asaduzzaman | 2024 | Not retrieved | conference paper | Refereed (conference) | Industrial Internet of Things settings where vibrating machinery must be monitored, covering vibration frequencies from 0 to 20 Hz and fault detection without contact sensors. | Testbed/experiment — CSI collected across the stated vibration range in a staged experimental environment, with machine-learning and deep-learning models compared. | Wi-Fi Sensing — the problem is identifying the frequency level of a vibrating object and inferring faults passively from CSI in an industrial setting. | A four-stage pipeline — environment setup, CSI collection, preprocessing, prediction — with recursive feature elimination under cross-validation (compared against other selection techniques) feeding both ML and DL models, including CatBoost and Random Forest. | CatBoost reaches 95.52% accuracy for frequency identification and Random Forest 98.77% for fault detection, evaluated with accuracy, precision, recall and F1. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; visible scope point is that the vibration range examined stops at 20 Hz. | **E**: Adequate — The claims are identification and detection accuracy for a stated vibration range, and the named design is CSI collection across that range with a model comparison, which fits a controlled …; **T**: Not accessed — Reproducibility-relevant detail (vibration rig, sampling parameters, feature set, model hyperparameters, cross-validation folds) lives in the method sections, which ABSTRACT_ONLY access does not …; **A**: Adequate — Two named models give quantified accuracies for the two tasks and four metrics are stated, which supports the stated conclusion at abstract granularity, though no baseline value or uncertainty is … | ABSTRACT_ONLY | DOI 10.1109/icict64387.2024.10839707 |
| S2-033 | Dual-Axis Transformer-GNN Framework for Touchless Finger Location Sensing by Using Wi-Fi Channel State Information | Koo, Minseok; Park, Jaesung | 2026 | Electronics | journal article | Refereed (journal) | Touchless finger-level interaction using a single link of commercial Wi-Fi devices, evaluated across multiple users and multiple days. | Testbed/experiment — CSI collected from various users and days, reported under in-domain, cross-user and cross-day settings. | Wi-Fi Sensing — the problem is that CSI-based interaction methods are highly sensitive to domain shift and degrade sharply outside their training conditions. | Preprocessing to suppress environmental noise, a multi-domain segment-combination strategy to raise training domain diversity, a dual-axis transformer learning temporal and spatial features separately, and a GNN integration module that exploits relations among segments from different domains. | 99.31% in-domain accuracy, with about 4% (cross-user) and 3% (cross-day) gains over the best baseline, achieved in the constrained single-link setting. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; visible scope point is the single-link hardware configuration. | **E**: Adequate — The claim is domain robustness under single-link hardware constraints, and the named design evaluates exactly the cross-user and cross-day conditions that claim concerns, which fits it.; **T**: Not accessed — Reproducibility-relevant detail (segment-combination rules, transformer and GNN configuration, training protocol) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract …; **A**: Adequate — Separate in-domain, cross-user and cross-day accuracies with a named baseline comparison are reported, which supports the stated conclusion at abstract granularity, though no uncertainty is given. | ABSTRACT_ONLY | DOI 10.3390/electronics15030565 |
| S2-034 | Contactless Indoor Temperature Sensing via Wi-Fi Channel State Information: A Machine Learning Approach with Real-Time ESP32 Deployment | Chaudhari, Saurav; Pise, K. G.; Fukate, Dinesh; Gawande, Shantanu P. | 2026 | Research Square | preprint | Not refereed (preprint at accessed version) | Indoor temperature monitoring for smart buildings and HVAC optimisation, using commercial Wi-Fi CSI on ESP32 microcontrollers in a climate chamber and in laboratory, office and residential settings. | Testbed/experiment — 15,000 CSI snapshots over 15–35 °C in a controlled chamber, validation in three indoor environments, and a 30-day real-time deployment. | Wi-Fi Sensing — the problem is that thermistor-based monitoring needs dense deployment and maintenance, so temperature must be inferred contactlessly from propagation effects in CSI. | An electromagnetic propagation formulation linking temperature-dependent refractive index to CSI, with derived sensitivity bounds, statistical moments plus discrete wavelet transform coefficients across 30 OFDM subcarriers, and XGBoost regression. | MAE 0.68 °C and RMSE 0.91 °C with 42 ms inference on ESP32, a 23% accuracy improvement over polynomial regression baselines, and 94.2% uptime over a 30-day deployment with periodic-calibration drift correction at under $15 per node. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is accurate contactless temperature estimation that is deployable, and the named design chains a controlled chamber sweep, three real environments and a 30-day on-device deployment, which …; **T**: Not accessed — Reproducibility-relevant detail (derivation of the sensitivity bounds, feature definitions, regressor configuration, calibration schedule) lives in the method sections, which ABSTRACT_ONLY access …; **A**: Adequate — Two error metrics with units, a named baseline comparison with a quantified improvement, a latency figure, a deployment uptime and a sensitivity bound are reported, supporting the conclusion at … | ABSTRACT_ONLY | DOI 10.21203/rs.3.rs-8690571/v1 |
| S2-035 | An Artificial Intelligence-Driven Framework for Real-Time CHPD Using Wi-Fi Channel State Information | Gayake, Samarth | 2026 | Research Square | preprint | Not refereed (preprint at accessed version) | Smart-environment occupancy monitoring and privacy-preserving presence detection with two ESP32 devices, one transmitting packets and one capturing CSI, feeding a host computer over serial. | Testbed/experiment — CSI capture on the two-node testbed with a held-out accuracy figure; the abstract states no data volume, split protocol or cross-environment condition. | Wi-Fi Sensing — the problem is contactless, low-cost real-time recognition of presence, person count and coarse activity as an alternative to vision-based monitoring. | Temporal sequences of 20 consecutive CSI frames with 384 features each, classified by a CNN + BiLSTM + attention hybrid, with a Streamlit dashboard for live CSI, count, activity, confidence, RSSI and packet statistics. | Test accuracy of 78.57% across ten conditions (empty, one to five persons, crowd, sitting, standing, walking), with precision, recall, F1 and a confusion matrix; no comparison baseline or uncertainty is reported in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is that a two-ESP32 pipeline recognises presence, count and activity classes in real time, and the named design is capture and classification on that two-node testbed, which fits a …; **T**: Not accessed — Reproducibility-relevant detail (packet rate, sequence construction, network configuration, training regime) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract …; **A**: Limited — A single aggregate accuracy over ten classes is reported with the metric family but no baseline, subject count, session count or uncertainty, so how the 78.57% was obtained and how it compares cannot … | ABSTRACT_ONLY | DOI 10.21203/rs.3.rs-11269658/v1 |
| S2-036 | Feasibility Analysis of Using Channel State Information (CSI) Acquired from Wi-Fi Routers for Construction Worker Fall Detection | Guo, Runhao; Li, Heng; Han, Dongliang; Liu, Runze | 2023 | International Journal of Environmental Research and Public Health | journal article | Refereed (journal) | Construction sites, where accidental falls are a leading cause of fatal injury and post-fall medical attention is often delayed; detection uses commercial Wi-Fi routers rather than wearables, cameras or manual observation. | Field/empirical — CSI collected for 360 activity sets from six construction workers on real construction sites. | Wi-Fi Sensing — the problem is detecting worker falls and distinguishing them from fall-like actions in a cluttered, dynamic site where vision and wearable modalities are constrained by cost, lighting, clutter and privacy. | Analysis of CSI magnitude from commercial routers paired with a fall-classification method applied to the collected activity sets. | Worker behaviour is reported as highly correlated with CSI magnitude even on real sites, and the CSI-based method attains 99% accuracy while also separating falls from fall-like actions. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; visible scope point is six workers and 360 activity sets on the sites studied. | **E**: Adequate — The claim is that commercial routers can detect worker falls on real sites, and the named design is data collection from real construction sites on the population the claim covers, which fits a …; **T**: Not accessed — Reproducibility-relevant detail (router placement, sampling, feature definition, classifier) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Adequate — A quantified accuracy is reported together with the fall-versus-fall-like discrimination the claim rests on, and the sample base (360 sets, six workers) is stated, which supports the conclusion at … | ABSTRACT_ONLY | DOI 10.3390/ijerph20064998 |
| S2-037 | Leveraging Mutual Information in Stochastic CSI Analysis for Wi-Fi Sensing | Tonini, Elena; Cigno, Renato Lo | 2026 | Annual Conference on Wireless On-demand Network Systems and Services (WONS) | conference paper | Refereed (conference) | CSI-based sensing within joint communication and sensing, evaluated on real-life measurement campaigns covering more than six hours of collection across several months and over 800,000 CSI samples. | Mixed — an analytical/quantitative method (quantised representation plus reduced-complexity matrix form) with preliminary empirical results on real-life data. | Wi-Fi Sensing — the problem is that AI-based CSI sensing reports strong but unexplained results and rarely offers interpretative models, insight into sensing capability, or bounds. | Quantised CSI amplitude representation plus a reduced-complexity matrix representation that yields a Mutual-Information-like compact indicator of similarity between two CSI sets, intended to complement or replace AI-based sensing pipelines. | The indicator is proposed as a measure of similarity between CSI collections from different environments, and results are described by the authors as "encouraging though preliminary" over the 800,000-sample corpus; no numeric values appear in the abstract. | Not accessed — the abstract declares no limitation beyond describing the results as preliminary, and the discussion that would hold a fuller one lies outside ABSTRACT_ONLY access. | **E**: Limited — The claim is that the mutual-information indicator is a usable measure of CSI similarity, but the authors describe the validation as preliminary and the abstract reports no comparison against an …; **T**: Not accessed — Reproducibility-relevant detail (quantisation levels, matrix construction, estimator of the mutual information, corpus description) lives in the method sections, which ABSTRACT_ONLY access does not …; **A**: Limited — The outcome is characterised only as encouraging and preliminary, with no indicator values, environment counts or uncertainty in the abstract, so the measure's discriminating power cannot be judged … | ABSTRACT_ONLY | DOI 10.23919/wons68803.2026.11501829 |
| S2-039 | Validation of Propagation Delay on The Development of Wi-Fi CSI Based Channel Sounder for Passive Motion Sensing | Keerativoranan, Nopphon; Saito, Kentaro; Takada, Jun‐ichi | 2022 | European Conference on Antennas and Propagation | conference paper | Refereed (conference) | Passive motion sensing with a Wi-Fi CSI-based channel sounder, including a person-falling scenario as the demonstration application. | Testbed/experiment — validation measurements on the CSI sounder, including characterisation of the delay-offset source introduced by back-to-back cable calibration. | Wi-Fi Sensing — the problem is that propagation delay is unusable for motion sensing because two Wi-Fi stations are not synchronised, unlike Doppler frequency. | CSI back-to-back (cable) calibration that supplies a form of synchronisation, followed by validation of propagation-delay performance and reliability and analysis of the remaining delay offset, then application to a fall scenario. | The abstract reports validation of propagation-delay performance and reliability and a demonstration of applicability in the person-falling scenario; no metric values, error magnitudes or conditions appear in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is that calibrated propagation delay is a usable motion-sensing observable, and the named design is validation of that observable on the sounder plus one applied scenario, which fits a …; **T**: Not accessed — Reproducibility-relevant detail (calibration procedure, sounder parameters, delay estimation method) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only …; **A**: Limited — Validation is asserted without any delay-accuracy value, reliability metric, scenario count or uncertainty in the abstract, so neither the validation nor the demonstration can be checked from the … | ABSTRACT_ONLY | DOI 10.23919/eucap53622.2022.9769508 |
| S2-040 | Physics-Informed Wi-Fi Channel State Information Sensing for Device-Free Human Activity Recognition: A Survey | Zhao, Zhihao; Chen, Y. Z.; Chen, Chao; Ahmad, Nur Syazreen | 2026 | IEEE Access | journal article | Refereed (journal) | Device-free human activity recognition on commodity Wi-Fi, where electromagnetic sensitivity resolves sub-millimetre motion but makes trained models fragile to environment, hardware and user change. | Survey — a synthesis of the Wi-Fi CSI DFHAR corpus through three lenses, interpreting reported results under matched protocol attributes. | Wi-Fi Sensing — the problem is that measurement inconsistency, information loss and distributional shift interact as coupled failure modes, which prior surveys treat in isolation. | Three-lens synthesis (physics-constrained learning, information-theoretic compression, cross-domain adaptation) supported by a structured extraction schema and a dry-run/pilot/sustain commissioning playbook as reporting templates. | A bounded, conditional finding is stated: physics-informed residuals mainly act as training-time regularisers, helping under scarce labels and when the residual is commensurate with the CSI grid, and becoming redundant or harmful when labels already fit the task or the operator is not identifiable from commodity measurements. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is a conditional synthesis statement about when physics-informed learning helps, and the named design is a corpus synthesis with results interpreted under matched protocol attributes, which …; **T**: Not accessed — Review conduct detail (search scope, inclusion criteria, protocol matching rules, extraction schema contents) sits in the method sections, which ABSTRACT_ONLY access does not reach; the abstract …; **A**: Adequate — The review states a falsifiable conditional conclusion with the conditions under which the effect reverses, plus concrete reporting artefacts (extraction schema, commissioning playbook), which is the … | ABSTRACT_ONLY | DOI 10.1109/access.2026.3736191 |
| S2-041 | CSI-GaitCov: A Wi-Fi channel state information dataset for gait-based person identification across walking-direction and backpack-carrying covariates | Aman, Nakib; Dutta, Durjoy Kumar; Wadud, Abdul Wadud; Ahmad, Al Arian | 2026 | Data in Brief | journal article | Refereed (journal) | Gait-based person identification in an indoor laboratory with 25 anonymised male participants aged 25–40, under controlled walking-direction and backpack-carrying covariates, collected with a TP-Link Archer C6 access point and an Intel AX210 Wi-Fi 6 NIC via PicoScenes. | Testbed/experiment — a data article built on a controlled collection protocol: 100 trials per participant, 2,500 recordings in total, with technical-validation summaries and benchmark results. | Wi-Fi Sensing — the problem is that gait biometrics claims cannot be compared when walking direction and carried load vary freely, so a dataset must hold those covariates fixed and balanced. | A standardised acquisition protocol (2 × 2 MIMO, 80 MHz bandwidth, 245 retained tones, 80 normal and 20 loaded trials per participant with balanced directions), packet-level CSV release plus preprocessing into 4 × 512 × 245 arrays, a trial manifest, a 46-dimensional feature table, predefined splits and a reproducible notebook. | All 2,500 raw trials were processed with a mean rejected-packet proportion of 0.0675%, and the release includes benchmark results, feature tables and validation summaries; no identification-accuracy result is claimed in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the released cohort is 25 male participants in one laboratory. | **E**: Adequate — The claim is a covariate-controlled dataset for gait identification, and the named design is a controlled protocol with balanced directions, a stated load condition and complete processing of all …; **T**: Not accessed — Reproducibility-relevant detail (per-trial timing, antenna placement, processing script parameters, split definitions) lives in the data-description body, which ABSTRACT_ONLY access does not reach; …; **A**: Adequate — Quantitative release-level outcomes (2,500 trials, 0.0675% rejected-packet proportion, specified array shapes and feature dimension) with processing success reported for every trial are proportionate … | ABSTRACT_ONLY | DOI 10.1016/j.dib.2026.113303 |
| S2-044 | A Tutorial-cum-Survey on Self-Supervised Learning for Wi-Fi Sensing: Trends, Challenges, and Outlook | Radwan, Ahmed Y.; Yildirim, Mustafa; Hasanzadeh, Navid; Tabassum, Hina; Valaee, Shahrokh | 2025 | Not retrieved | preprint | Not refereed (preprint at accessed version) | Wi-Fi sensing for proximity detection, occupancy detection, activity recognition and health monitoring on existing infrastructure, framed against Wi-Fi standardisation activities. | Tutorial and survey — a structured review of standardisation, CSI fundamentals, datasets, preprocessing and machine-learning approaches, including a quantitative comparative analysis of classification accuracy. | Wi-Fi Sensing — the problem is to establish where self-supervised learning fits among Wi-Fi sensing methods and what limitation it addresses, namely dependence on labelled CSI data. | A staged exposition: standardisation review, CSI measurement methods and mobile-object effects, simplified testbed mechanics, qualitative dataset comparison with short-comings identified, preprocessing techniques, then machine-learning review with contrastive and non-contrastive SSL mechanics. | The article delivers a qualitative dataset comparison, a quantitative comparative analysis of classification accuracy for ML/SSL approaches, and stated emerging technologies and research opportunities. | Not accessed — the abstract declares no limitation and the closing discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is a tutorial-and-survey synthesis of SSL for Wi-Fi sensing, and the named design is a staged exposition covering standards, CSI fundamentals, datasets, preprocessing and a comparative …; **T**: Not accessed — Review conduct detail (dataset selection criteria, comparison protocol behind the accuracy table, taxonomy construction) sits in the body, which ABSTRACT_ONLY access does not reach; the abstract …; **A**: Adequate — For a tutorial-survey the assessment vehicles are the dataset short-coming analysis, the quantitative accuracy comparison and the stated open problems, all of which the abstract reports, so claim and … | ABSTRACT_ONLY | DOI 10.1109/COMST.2025.3586212 |
| S2-046 | ARC-Fi: Exploiting Antenna Spatial Diversity for Label-Efficient Domain Generalization in Wi-Fi Sensing | Xu, Ke; Zheng, Zhiyong; Zhu, Hongyuan; Wang, Lei; Wang, Jiangtao | 2023 | Not retrieved | preprint | Not refereed (preprint at accessed version) | Wi-Fi sensing deployed in unseen real-world environments, in a semi-supervised domain-generalisation setting where unlabelled CSI is abundant but labels are scarce; evaluated on the Widar and CSIDA datasets. | Testbed/experiment — extensive experiments on the two CSI datasets, benchmarked against unsupervised domain adaptation, domain generalisation and semi-supervised domain generalisation methods. | Wi-Fi Sensing — the problem is domain shift under the realistic constraint that only a few labelled source samples exist, plus the shortcut learning that conventional contrastive learning triggers on CSI. | A physics-informed augmentation module (Antenna Response Consistency) that treats co-located antenna signals as semantics-preserving views to block environmental shortcuts, combined with a unified semi-supervised contrastive objective using scarce labels and reliable pseudo-labels. | Reported as a new state of the art on Widar and CSIDA with significant outperformance of existing UDA, DG and SSDG methods, code released; the abstract quotes no accuracy values or per-baseline margins. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is a label-efficient generalisation advantage over three named method families, and the named design is evaluation on two CSI datasets against exactly those families, which fits a …; **T**: Not accessed — Reproducibility-relevant detail (augmentation pairing rules, contrastive objective weights, pseudo-label thresholds, training settings) lives in the method sections, which ABSTRACT_ONLY access does …; **A**: Limited — Superiority is asserted for two datasets without any accuracy value, forgetting/cross-domain margin or uncertainty in the abstract, so the size of the claimed gain cannot be judged from the inspected … | ABSTRACT_ONLY | arXiv 2310.06328 |
| S2-047 | Collaborative Fall Detection and Response using Wi-Fi Sensing and Mobile Companion Robot | Chen, Yunwang; Kang, Yaozhong; Zhao, Ziqi; Hong, Yue; Meng, Lingxiao; Meng, Max Q. -H. | 2024 | Not retrieved | preprint | Not refereed (preprint at accessed version) | Non-intrusive indoor fall monitoring in non-line-of-sight conditions, paired with a mobile companion robot that navigates to and responds to detected incidents. | Testbed/experiment — experimental results reported for both detection and robot response; the abstract states no scenario count, environment or participant base. | Wi-Fi Sensing — the problem is detecting falls when the subject is not in line of sight and then delivering assistance rather than only raising an alarm. | CSI-disruption-based fall detection combined with a companion-robot navigation and response layer that acts autonomously on detection. | The abstract reports that the system detects falls and responds effectively; no accuracy, latency, false-alarm rate or scenario number is given. | Not accessed — the abstract declares no limitation and the evaluation discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is that a CSI-plus-robot system can detect NLOS falls and respond, and the named design is experimentation on the integrated system covering both halves of that claim, which fits a …; **T**: Not accessed — Reproducibility-relevant detail (CSI feature extraction, detection thresholding, robot platform and navigation stack) lives in the method sections, which ABSTRACT_ONLY access does not reach; the …; **A**: Limited — Effectiveness of detection and of response is asserted with no metric, scenario count, baseline or uncertainty in the abstract, so neither claim can be checked or sized from the inspected text. | ABSTRACT_ONLY | arXiv 2407.12537 |
| S2-048 | DoRF++: Spherical Representation Learning over Doppler Radiance Fields for Robust Wi-Fi Sensing | Hasanzadeh, Navid; Valaee, Shahrokh | 2026 | Not retrieved | preprint | Not refereed (preprint at accessed version) | Device-free activity and gesture recognition from Wi-Fi CSI with a single multi-antenna receiver access point, motivated by IEEE 802.11bf WLAN sensing; evaluated on a self-collected hand-gesture dataset. | Testbed/experiment — experiments on the authors' own gesture dataset with cross-user generalisation testing. | Wi-Fi Sensing — the problem is reliable generalisation of CSI-based recognition across users and unseen conditions, which blocks practical adoption. | Doppler Radiance Fields treating Doppler velocity projections as sparse virtual-camera views, recovering a regularised latent 3-D motion descriptor whose projections explain the CSI, re-projecting it onto an equiangular sphere, then classifying with quadrature-aware spherical Transformers. | Reported to noticeably outperform state-of-the-art Wi-Fi HAR methods in cross-user generalisation accuracy, especially for difficult gestures with only one multi-antenna receiver AP; no accuracy values appear in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; visible scope point is the single collected gesture dataset. | **E**: Adequate — The claim is better cross-user generalisation than state-of-the-art HAR methods, and the named design is cross-user evaluation against those methods on the collected dataset, which fits that …; **T**: Not accessed — Reproducibility-relevant detail (DoRF optimisation, spherical discretisation, Transformer configuration, dataset protocol) lives in the method sections, which ABSTRACT_ONLY access does not reach; the …; **A**: Limited — Outperformance is asserted with no accuracy figure, baseline list or uncertainty in the abstract, so the reported cross-user gain cannot be sized from the inspected text. | ABSTRACT_ONLY | arXiv 2608.08381 |
| S2-049 | Efficient Beamforming Feedback Information-Based Wi-Fi Sensing by Feature Selection | Li, Xin; Hu, Jingzhi; Luo, Jun | 2024 | Not retrieved | preprint | Not refereed (preprint at accessed version) | MIMO Wi-Fi sensing that uses plain-text beamforming feedback information (BFI) rather than CSI, with positioning as the evaluated sensing task and a 2 × 2 MIMO configuration analysed. | Mixed — analytical derivation of a BFI model and closed-form expression with Cramér–Rao-bound analysis, followed by simulation results. | Wi-Fi Sensing — the problem is that the implicit BFI–CSI relationship prevents quantifying BFI's sensing capability, which blocks the design of efficient BFI-based sensing algorithms. | A mathematical model of BFI characterising its relation to CSI explicitly, a closed-form BFI expression for 2 × 2 MIMO, a CRB-based quantification of BFI sensing capacity, and a CRB-based feature-selection algorithm. | Simulation shows BFI and CSI have comparable sensing capability, and the proposed selection halves the number of features while removing 20% more parameters than baseline methods at the cost of only slightly increased positioning error. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; visible scope point is that the closed-form analysis is for 2 × 2 MIMO and the verification is simulation-based. | **E**: Adequate — The claims are a derived BFI–CSI relation, a capability bound and an algorithm's efficiency, and the named design pairs the derivation with CRB analysis and simulation of the resulting selection, …; **T**: Not accessed — Reproducibility-relevant detail (derivation steps, CRB formulation, selection criterion, simulation parameters) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract …; **A**: Adequate — Quantified outcomes relative to stated baselines (halved feature count, 20% fewer parameters, slightly increased positioning error) plus the CRB-relative comparability statement support the … | ABSTRACT_ONLY | DOI 10.1109/LWC.2024.3410383 |
| S2-050 | WiMoT: Replay-Free Continual Wi-Fi Sensing via Moment Transport | Yang, Chunchun; Cao, Yang; Chen, Zhitang | 2026 | Not retrieved | preprint | Not refereed (preprint at accessed version) | Continual Wi-Fi sensing across new rooms and users, on the 3DO, WiMANS and Widar3.0 datasets, under the constraint that sensing nodes cannot retain CSI for privacy and storage reasons. | Testbed/experiment — benchmark evaluation on three datasets against 21 baselines, including replay-based ones, plus a memory-size ablation. | Wi-Fi Sensing — the problem is the stability–plasticity trade-off in continual learning when old CSI samples may not be stored. | Storage of per-class feature mean and covariance instead of samples, with representation change restricted to an affine map on a frozen feature basis and the same map applied to the stored statistics; supervised contrastive learning for the new domain, a closed-form loss keeping earlier classes separable, Gaussian discriminant classification without domain identity, and rank-32 covariance factorisation. | Final accuracies 94.02%, 89.61% and 95.16% with at most 0.58 pp forgetting; 3.77 and 13.11 pp ahead of the strongest of 21 baselines on 3DO and Widar3.0, matching the strongest replay baseline on WiMANS while cutting forgetting from 2.78 to 0.00 pp; rank-32 factors reduce moment memory to 6.4% at up to 0.49 pp cost. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is replay-free continual learning that matches or beats replay baselines, and the named design is three-dataset evaluation against 21 baselines including replay methods, which is exactly …; **T**: Not accessed — Reproducibility-relevant detail (feature basis choice, affine-map constraints, contrastive and closed-form loss formulations, rank selection) lives in the method sections, which ABSTRACT_ONLY access …; **A**: Adequate — Per-dataset accuracies, a forgetting measure in percentage points, named baseline counts, an explicit note that the strongest baseline uses replay and a memory-cost ablation support the conclusion at … | ABSTRACT_ONLY | arXiv 2610.32660 |
| S2-051 | FuseFi: Combining Irregularly Sampled CSI from Diverse Communication Packets and Frequency Bands for Wi-Fi Sensing | Dong, Gaofeng; Yang, Kang; Srivastava, Mani | 2025 | IEEE Internet of Things Journal, 2026 | preprint | Not refereed (preprint at accessed version) | Wi-Fi integrated sensing and communication using ordinary dual-band communication traffic instead of injected probing packets, evaluated on the new CommCSI-HAR dataset and on four public sensing tasks across three benchmark datasets. | Testbed/experiment — a real-world dual-band data collection plus evaluation on it and on public sensing benchmarks. | Wi-Fi Sensing — the problem is that sensing pipelines depend on high-rate injected probing packets, which degrades communication and discards roughly 70% of naturally available packets. | A CSI sanitisation pipeline that harmonises heterogeneous packets and removes burst-induced redundancy, with a time-aware attention model that learns from non-uniform CSI sequences without resampling. | State-of-the-art accuracy with a compact model size on the new dataset and the four public tasks, reported together with full preservation of communication throughput; no accuracy values appear in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim spans sensing accuracy and communication preservation, and the named design covers both through a real dual-band collection plus public-benchmark evaluation and a throughput statement, …; **T**: Not accessed — Reproducibility-relevant detail (sanitisation rules, attention formulation, packet sources, model size) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names …; **A**: Limited — State-of-the-art accuracy and preserved throughput are asserted without any accuracy value, throughput figure, named baseline or uncertainty in the abstract, so the trade-off claim cannot be examined … | ABSTRACT_ONLY | DOI 10.1109/JIOT.2026.3731514 |
| S2-052 | VesperCSI: A High-Performance and Extensible CSI Acquisition Framework for Edge Wi-Fi Sensing | Baydemir, Kaan; Baghaee, Sajjad; Ulusoy, Ilkay | 2026 | Not retrieved | preprint | Not refereed (preprint at accessed version) | Edge-hosted Wi-Fi sensing acquisition on Raspberry Pi CM4 receivers with Intel AX200 and AX210 interfaces, on amd64 and aarch64 Linux hosts. | Testbed/experiment — a burst-traffic software crossover evaluating VesperCSI and FeitCSI on two receivers, including an exchange of userspace programs between receivers. | Wi-Fi Sensing — the problem is that sensing applications need an acquisition system that sustains high-rate CSI streams while remaining extensible to individual experiment requirements. | An open-source GPL-3.0 redesign of FeitCSI using fixed-capacity preallocated object pools, separate capture and consumer threads, and a loadable plugin interface for monitoring, storage and processing. | At a 2500 frames/s target and a 600 MHz all-core ceiling, mean sequence retention in 10,000-frame bursts is 99.017–99.087% against 43.972–46.553% for FeitCSI, and the ordering persists after swapping userspace programs between receivers, so the authors scope the result to the tested software-and-driver packages. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the authors themselves bound the claim to the evaluated workload and platform conditions. | **E**: Adequate — The claim is that VesperCSI retains far more CSI frames than FeitCSI on edge hosts, and the named design is a controlled crossover with the same receivers, a driver-swap control and a stated rate and …; **T**: Not accessed — Reproducibility-relevant detail (pool sizing, thread model, plugin API, build configuration) lives in the implementation sections, which ABSTRACT_ONLY access does not reach; the abstract names only …; **A**: Adequate — Retention percentages are given as a range for the tested configurations, with the operating rate, clock ceiling, burst length and a control experiment described, and the authors restrict their … | ABSTRACT_ONLY | arXiv 2610.22581 |
| S2-053 | FewSense, Towards a Scalable and Cross-Domain Wi-Fi Sensing System Using Few-Shot Learning | Yin, Guolin; Zhang, Junqing; Shen, Guanxiong; Chen, Yingying | 2022 | Not retrieved | preprint | Not refereed (preprint at accessed version) | Human-activity classification from CSI in unseen domains, evaluated on three public datasets: SignFi, Widar and Wiar. | Testbed/experiment — evaluation of the system on the three public CSI datasets, with and without multi-receiver collaboration. | Wi-Fi Sensing — the problem is twofold: retraining overhead whenever new activity classes are added, and the collapse of the activity-to-CSI mapping when the environment or user changes. | A feature extractor pretrained offline on source-domain data, fine-tuned with few target-domain samples, cosine-similarity inference for novel classes, and collaborative fusion of inference across multiple receivers. | Five-shot recognition of novel classes in unseen domains reaches 90.3%, 96.5% and 82.7% on SignFi, Widar and Wiar, and collaborative sensing improves performance by an average of 30%. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; visible scope point is the five-shot setting and the three public corpora. | **E**: Adequate — The claim is few-shot recognition of novel classes in unseen domains plus a collaboration gain, and the named design evaluates exactly those conditions on three public datasets with and without …; **T**: Not accessed — Reproducibility-relevant detail (extractor architecture, fine-tuning schedule, similarity metric, fusion rule) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract …; **A**: Adequate — Per-dataset accuracies for the stated five-shot condition and a quantified collaboration gain are reported, which supports the conclusion at abstract granularity, though no uncertainty or baseline … | ABSTRACT_ONLY | arXiv 2203.02014 |
| S2-054 | TinySense+: Entropy-Aware CSI Compression for Scalable and Adaptive Wi-Fi Sensing | Nguyen, Phuc H.; Gian, Toan; Do, Cuong D.; Chatzinotas, Symeon; Nguyen, Van-Dinh | 2026 | Not retrieved | preprint | Not refereed (preprint at accessed version) | Edge–server Wi-Fi human pose estimation with a communication bottleneck when CSI is offloaded from resource-constrained devices, on the MM-Fi and WiPose datasets and a prototype of Raspberry Pi and Jetson Nano clients with an RTX 8000 server. | Testbed/experiment — dataset evaluation on MM-Fi and WiPose plus a hardware prototype of the edge–server split. | Wi-Fi Sensing — the problem is compressing high-rate CSI so that pose information survives at variable communication budgets. | A vector-quantised GAN encoding CSI into shared discrete latent indices, a causal Transformer predicting conditional index probabilities for arithmetic coding, a differentiable rate-distortion objective over code length, reconstruction and pose accuracy, and prefix-conditioned latent completion enabling test-time rate change without retraining. | Entropy coding cuts cost from 8.00 to 4.82 bits per index without changing pose accuracy; rate-aware training reaches 3.21 bits per index and lifts PCK20 from 41.21% to 44.01%; half the latent sequence retains PCK20 40.36%; the evaluated range reaches a 5840 compression ratio at PCK20 37.92%. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is a communication–accuracy trade-off for offloaded sensing, and the named design measures both sides of it on two pose datasets plus a real edge–server prototype, which fits that claim.; **T**: Not accessed — Reproducibility-relevant detail (latent dimensionality, entropy model, rate-distortion weights, prototype link parameters) lives in the method sections, which ABSTRACT_ONLY access does not reach; the …; **A**: Adequate — Bits-per-index values, PCK20 values for each operating point and a stated compression ratio are reported together with the corresponding accuracy cost, which supports the trade-off conclusion at … | ABSTRACT_ONLY | arXiv 2601.15838 |
| S2-055 | Passive Channel Charting: Locating Passive Targets using Wi-Fi Channel State Information | Euchner, Florian; Kellner, David; Stephan, Phillip; Brink, Stephan ten | 2025 | Not retrieved | preprint | Not refereed (preprint at accessed version) | Indoor passive-target localisation with static transmitters and receivers, using a distributed setup of ESPARGOS Wi-Fi sensing antenna arrays that can be read as a multi-static or passive-radar configuration. | Testbed/experiment — evaluation on a CSI dataset collected indoors with the array setup, compared against a classical triangulation baseline. | Wi-Fi Sensing — the problem is reconstructing a physically interpretable map of a passive target's positions from high-dimensional CSI similarities, without an active transmitter to chart. | Channel charting by dimensionality reduction, extended to the passive case by reusing algorithms and neural architectures developed for active mobile transmitters. | Passive channel charting outperforms a classical-triangulation baseline in localisation accuracy, and the authors discuss the results together with unsolved issues of the concept; no accuracy values appear in the abstract. | Not accessed — the abstract declares no limitation in numeric form and the discussion that would hold one lies outside ABSTRACT_ONLY access; the authors state that unsolved issues remain with the concept. | **E**: Adequate — The claim is that the passive extension works and beats triangulation, and the named design is evaluation on an indoor array-collected CSI dataset against that specific baseline, which fits a …; **T**: Not accessed — Reproducibility-relevant detail (dimensionality-reduction model, training scheme, array geometry, target trajectory) lives in the method sections, which ABSTRACT_ONLY access does not reach; the …; **A**: Limited — The comparative result is asserted without any localisation error value, dataset scale or uncertainty in the abstract, so how much passive charting improves on triangulation cannot be judged from the … | ABSTRACT_ONLY | arXiv 2504.09924 |
| S2-057 | Same Signal, Different Story: Demystifying Receiver Effects in Wi-Fi Channel State Information | Portner, Fabian; Gringoli, Francesco; Hollick, Matthias; Asadi, Arash | 2026 | in IEEE Internet of Things Journal, vol. 13, no. 10, pp. 20963-20977, 15 May, 2026 | preprint | Not refereed (preprint at accessed version) | Cross-receiver deployment of Wi-Fi CSI sensing on diverse commercial off-the-shelf platforms, covering robust tasks such as human activity recognition and high-precision tasks such as single-shot time of flight. | Testbed/experiment — a unified experimental setup that delivers precisely precoded signals simultaneously to multiple receivers, isolating receiver-specific variability, plus evaluation of a gain-alignment preprocessing step. | Wi-Fi Sensing — the problem is that sensing accuracy degrades when a model trained on one commodity receiver is deployed on another. | A systematic cross-platform CSI comparison identifying automatic gain control and consistent subcarrier nonlinearities as the dominant cross-device differences, a simple gain-alignment preprocessing step, and analyses of receiver faithfulness, sensitivity and noise. | Gain alignment recovers up to 75% of the accuracy lost in cross-device HAR deployment, without which accuracy drops sharply; receiver-induced differences are reported as not significantly affecting robust tasks but relevant for high-precision tasks such as single-shot time of flight. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is that cross-device variability is real but manageable, and the named design is a controlled multi-receiver experiment that isolates receiver effects and then tests an intervention (gain …; **T**: Not accessed — Reproducibility-relevant detail (precoding scheme, receiver models, gain model, alignment procedure) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only …; **A**: Adequate — A quantified recovery fraction (up to 75%), an explicit task-dependence finding and named affected/precision task categories support the conclusion at abstract granularity. | ABSTRACT_ONLY | DOI 10.1109/JIOT.2026.3667804 |
| S2-058 | Enhancing Robotic Arm Activity Recognition with Vision Transformers and Wavelet-Transformed Channel State Information | Zandi, Rojin; Behzad, Kian; Motamedi, Elaheh; Salehinejad, Hojjat; Siami, Milad | 2024 | Not retrieved | preprint | Not refereed (preprint at accessed version) | Indoor robotic-arm activity recognition for smart-home settings, where the arm is sometimes out of line of sight behind barriers; four collection scenarios and four arm activities. | Testbed/experiment — experiments across the four data-collection scenarios and four activities, compared with CNN and LSTM models. | Wi-Fi Sensing — the problem is recognising robotic-arm activities passively without cameras, wearables or internal sensors, including when line of sight is obstructed. | Discrete wavelet transform of CSI measurements feeding vision transformer models, benchmarked against CNN and LSTM baselines. | The wavelet–ViT combination outperforms CNN and LSTM models, particularly when line of sight is obstructed, and the wavelet transform is reported to significantly enhance ViT accuracy; no numeric values appear in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is an accuracy advantage over CNN and LSTM, especially under obstruction, and the named design evaluates four scenarios including obstructed line of sight against exactly those baselines, …; **T**: Not accessed — Reproducibility-relevant detail (wavelet choice, decomposition levels, transformer configuration, scenario protocol) lives in the method sections, which ABSTRACT_ONLY access does not reach; the …; **A**: Limited — The outperformance and the wavelet benefit are asserted with no accuracy figure, scenario-wise result or uncertainty in the abstract, so the size of either effect cannot be judged from the inspected … | ABSTRACT_ONLY | arXiv 2407.06154 |
| S2-059 | PulseFi: A Low Cost Robust Machine Learning System for Accurate Cardiopulmonary and Apnea Monitoring Using Channel State Information | Kocheta, Pranay; Bhatia, Nayan Sanjay; Obraczka, Katia | 2025 | 2025 21st International Conference on Distributed Computing in Smart Systems and the Internet of Things (DCOSS-IoT), Lucca, Italy, 2025, pp. 226-230 | preprint | Not refereed (preprint at accessed version) | Non-intrusive vital-sign monitoring in healthcare settings using low-cost commodity Wi-Fi devices, evaluated on two datasets: a locally collected ESP32 set and a 118-participant set recorded with Raspberry Pi 4B receivers. | Testbed/experiment — evaluation on two CSI datasets, one collected locally on ESP32 devices and one larger participant corpus. | Wi-Fi Sensing — the problem is continuous, low-cost estimation of heart rate and breathing rate and detection of apnea events without intrusive instrumentation. | A signal-processing pipeline over Wi-Fi CSI telemetry feeding a custom low-compute LSTM network. | The system is reported to estimate heart and breathing rate non-intrusively with accuracy comparable to or better than multi-antenna systems that are more expensive and less accessible, and to detect apnea events; no error values appear in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim spans accuracy, cost and accessibility, and the named design evaluates the pipeline on a self-collected low-cost-device set plus a 118-participant corpus, which is proportionate to a …; **T**: Not accessed — Reproducibility-relevant detail (filter chain, windowing, LSTM configuration, reference ground-truth device) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract …; **A**: Limited — The accuracy claim is comparative ("comparable or better") with no error magnitude, agreement analysis, participant breakdown or uncertainty in the abstract, so the clinical weight of the result … | ABSTRACT_ONLY | DOI 10.1109/DCOSS-IoT65416.2025.00037 |
| S2-060 | Neural Approaches to Wi-Fi CSI-Based Human Activity Recognition: Architectures and Generalization | He, Zhengran; Yin, Yue; Bouazizi, Mondher; Ohtsuki, Tomoaki; Niyato, Dusit; Gui, Guan | 2026 | IEEE Transactions on Cognitive Communications and Networking | journal article | Refereed (journal) | Wi-Fi passive sensing for human activity recognition, gesture recognition and indoor localisation, considered against the move from coarse RSSI to fine-grained CSI. | Survey — a comprehensive overview of deep-learning-based Wi-Fi sensing for HAR. | Wi-Fi Sensing — the problem is to organise a fast-moving deep-learning literature for CSI HAR and to expose where cross-domain generalisation, real-time processing, privacy and multi-modal fusion still block deployment. | A structured review: signal-propagation and CSI-acquisition background, task classification by data modality and application scenario, architecture review (CNN, RNN, attention, Transformer variants), methodological advances (domain adaptation, continual learning, self-supervised learning), then a comparative analysis. | The survey contributes a comparative analysis of strengths, limitations and practical performance across approaches and names key challenges plus research directions; no performance values appear in the abstract. | Not accessed — the abstract declares no limitation and the closing discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is an overview of deep-learning CSI HAR, and the named design is a structured review spanning acquisition, architectures, methodological advances and a comparative analysis, which is the …; **T**: Not accessed — Review conduct detail (search strategy, inclusion rules, basis of the comparative table) sits in the body, which ABSTRACT_ONLY access does not reach; the abstract names only the review structure, so …; **A**: Adequate — For a survey the assessment vehicle is the comparative analysis of strengths, limitations and performance plus the identified challenges, which the abstract does report, so claim and support are … | ABSTRACT_ONLY | DOI 10.1109/tccn.2026.3683215 |
| S2-062 | Machine Learning Techniques for Wi-Fi CSI-Based Recognition and Sensing: A Comprehensive Review | Sai, Siva; Sharma, Devansh; Shall Peelam, Mritunjay; Chamola, Vinay; Guizani, Mohsen; Niyato, Dusit | 2026 | IEEE Internet of Things Journal | journal article | Refereed (journal) | Device-free Wi-Fi CSI sensing across human activity and gesture recognition, fall detection, gait analysis, pose-related inference and indoor localisation, with attention to the system-level constraints of real deployment. | Survey — an analysis of more than 65 representative models, connecting algorithmic design choices to end-to-end system design. | Wi-Fi Sensing — the problem is that strong controlled-setting results do not survive measurement noise, environmental dynamics, multi-user interference and acquisition/real-time processing constraints, and the pipeline choices that cause this are rarely connected to modelling choices. | A hierarchical taxonomy organising the literature into classical machine learning, deep-learning architectures and hybrid strategies, plus a description of the full sensing pipeline from hardware and NIC selection through software tools and antenna configuration to signal conditioning, with design trade-offs drawn out. | The review compares methods across major application domains and summarises open challenges in generalisation to dynamic environments, multi-user separation and resource-efficient inference, closing with research directions; no performance values appear in the abstract. | Not accessed — the abstract declares no limitation and the critical discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is a synthesis over a stated corpus (more than 65 models) that links modelling to implementable system design, and the named design is a taxonomy plus full-pipeline analysis, which is the …; **T**: Not accessed — Review conduct detail (how the 65 models were selected, coding scheme, comparison basis) sits in the body, which ABSTRACT_ONLY access does not reach; the abstract names only the review structure, so …; **A**: Adequate — The review states its corpus size, declares a cross-domain comparison and summarises specific open challenges, which is the assessment content a survey can offer and is proportionate to its claim. | ABSTRACT_ONLY | DOI 10.1109/jiot.2026.3657341 |
| S2-065 | Toward Integrated Sensing and Communications in IEEE 802.11bf Wi-Fi Networks | Meneghello, Francesca; Chen, Cheng; Cordeiro, Carlos; Restuccia, Francesco | 2023 | IEEE Communications Magazine | journal article | Refereed (journal) | IEEE 802.11bf WLAN sensing standardisation for presence detection, activity recognition and object tracking with 802.11-compliant devices in public and private spaces. | Mixed — analytical overview of PHY and MAC sensing enablers with an application-layer perspective, plus an evaluation of communication-parameter impact whose dataset and code the authors release. | Wi-Fi Sensing — the problem is that the emerging standard leaves concrete sensing algorithms open to implementation, so the practical implications of embedding sensing in Wi-Fi networks must be mapped for implementers. | A structured analysis of the physical-layer and medium-access-control sensing enablers and the application-layer view, with measurement of how communication parameters affect sensing performance and an accompanying released dataset and code base. | The article reports the impact of communication parameters on sensing performance and details the main research challenges, with the supporting dataset and code released for replicability; no numeric values appear in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claims are about how standardisation choices and communication parameters affect sensing, and the named design combines PHY/MAC analysis with an experimental parameter-impact evaluation whose …; **T**: Not accessed — Reproducibility-relevant detail (measurement configuration, parameter sweep definition, dataset structure) lives in the body, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Adequate — The abstract states the specific analysis performed (communication-parameter impact), the challenges derived from it, and provides a public dataset and code repository, which is a proportionate … | ABSTRACT_ONLY | DOI 10.1109/mcom.001.2200806 |
| S2-066 | ISAC-Fi: Enabling Full-Fledged Monostatic Sensing Over Wi-Fi Communication | Chen, Zhe; Hu, Chao; Zheng, Tianyue; Cao, Hangcheng; Yang, Yanbing; Chu, Yen; Jiang, Hongbo; Luo, Jun | 2024 | IEEE Journal of Selected Areas in Sensors | journal article | Refereed (journal) | Monostatic, radar-like sensing embedded in a multistatic Wi-Fi communication infrastructure, implemented as a USRP-based redesigned device and as a plug-and-play add-on module for arbitrary Wi-Fi devices. | Testbed/experiment — design, implementation and extensive experiments on both prototype designs. | Wi-Fi Sensing — the problem is that Wi-Fi's bistatic and multistatic topology makes real-life ISAC deployment hard, so monostatic sensing must be achieved without abandoning the communication standard. | A self-interference cancellation scheme that extracts reflected RF signals during transmission, framework revisions that let monostatic sensing run under the Wi-Fi standard, and two hardware designs — a USRP emulation and a backward-compatible add-on module. | Extensive experiments validate the efficacy of ISAC-Fi and demonstrate superiority over existing Wi-Fi sensing proposals; no metric values or named baselines appear in the abstract. | Not accessed — the abstract declares no limitation and the evaluation discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is that monostatic sensing is implementable over Wi-Fi and better than prior Wi-Fi sensing proposals, and the named design is two implemented prototypes with extensive experimentation, …; **T**: Not accessed — Reproducibility-relevant detail (cancellation architecture, framework modifications, radio parameters) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only …; **A**: Limited — Superiority is asserted without naming the comparison proposals, and no metric, value or uncertainty appears in the abstract, so the claimed advantage cannot be examined from the inspected text. | ABSTRACT_ONLY | DOI 10.1109/jsas.2024.3443248 |
| S2-067 | Channel State Information based Device Free Wireless Sensing for IoT Devices Employing TinyML | Hayajneh, Ali M.; Aldalahmeh, Sami; Zaidi, Syed Ali R.; McLernon, Des; Obeidollah, Haitham; Alsakarnah, Rashed | 2022 | 2022 4th IEEE Middle East and North Africa COMMunications Conference (MENACOMM) | conference paper | Refereed (conference) | Commercial IoT devices running edge machine learning under the TinyML framework, used for device-free wireless sensing of activity signatures in the operational RF environment. | Mixed — a comprehensive overview of the design space (device, firmware and ML considerations) together with a simple case study demonstrating viability. | Wi-Fi Sensing — the problem is that CSI capture, processing and signal-processing algorithms have been too complex for commercial devices, which has confined device-free sensing to laboratories. | An overview of the device-free wireless sensing design space — device choice, firmware and machine-learning considerations — for TinyML deployment, illustrated with a case study. | Viability of the approach is demonstrated through the case study; the abstract reports no metric, comparison or quantitative result. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is that TinyML makes device-free sensing viable on commercial IoT hardware, and the named design pairs a design-space overview with a demonstration case study, which fits an …; **T**: Not accessed — Reproducibility-relevant detail (device and firmware configuration, ML model, case-study protocol) lives in the body, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — Viability is asserted through a case study whose accuracy, resource use or comparison is not reported in the abstract, so the demonstration cannot be weighed from the inspected text. | ABSTRACT_ONLY | DOI 10.1109/menacomm57252.2022.9998267 |
| S2-071 | Commodity Wi-Fi-Based Wireless Sensing Advancements over the Past Five Years | Zhu, Hai; Dong, Enlai; Xu, Mengmeng; Lv, Hongxiang; Wu, Fei | 2024 | Sensors | journal article | Refereed (journal) | Commodity off-the-shelf Wi-Fi sensing, spanning indoor localisation, target imaging, activity recognition and vital-sign monitoring, framed within integrated sensing and communication. | Survey — a retrospective of the last five years of COTS Wi-Fi sensing work. | Wi-Fi Sensing — the problem is to consolidate a fast-growing COTS literature and to name what still blocks ubiquitous practical deployment. | CSI background and sensing models first, then a two-perspective categorisation of recent studies — by application-scenario diversity and by sensing-methodology difference — followed by challenges and prioritised research directions. | The review identifies domain dependency and sensing-range limitation as the standing challenges and highlights three imperative research directions; no comparative performance values appear in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is a retrospective synthesis of COTS sensing, and the named design is a categorisation of the literature along two stated axes preceded by the modelling background, which is the mode …; **T**: Not accessed — Review conduct detail (search window, inclusion rules, categorisation criteria) sits in the body, which ABSTRACT_ONLY access does not reach; the abstract names only the review structure, so no …; **A**: Adequate — The review states its coverage window and axes, names two specific standing challenges and prioritises three research directions, which is the assessment content a review offers and is proportionate … | ABSTRACT_ONLY | DOI 10.3390/s24227195 |
| S2-073 | Tools and Methods for Achieving Wi-Fi Sensing in Embedded Devices | Armenta-Garcia, Jesus A.; Gonzalez-Navarro, Felix F.; Caro-Gutierrez, Jesus; Garcia-Reyes, Conrado I. | 2025 | Sensors | journal article | Refereed (journal) | Embedded, resource-constrained edge devices for CSI-based human activity recognition — low-cost microcontrollers, implemented on an ESP32-S3 — deliberately without GPU or cloud inference. | Testbed/experiment — an implemented acquisition tool, a newly collected HAR dataset, and measured accuracy and latency on the ESP32-S3. | Wi-Fi Sensing — the problem is that current implementations depend on firmware-modified hardware for CSI and on GPU/cloud deep-learning inference, which excludes embedded deployment. | A CSI collection tool built on low-cost microcontrollers with improved packet-rate efficiency, empirical mode decomposition based data augmentation for data scarcity, and a compact DenseNet variant for on-device classification. | Augmentation lifts model accuracy from 59.91% to 97.55%, and the compact DenseNet reaches 92.43% accuracy at 232 ms inference latency on an ESP32-S3 using as little as 127 kB of memory. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim spans collection capability and on-device accuracy, and the named design covers both through an implemented tool, a purpose-collected dataset and measured on-device results, which is …; **T**: Not accessed — Reproducibility-relevant detail (baud and packet-rate configuration, EMD parameters, DenseNet width, quantisation) lives in the method sections, which ABSTRACT_ONLY access does not reach; the …; **A**: Adequate — Two quantified accuracy levels (before and after augmentation), an on-device accuracy with latency and a memory footprint are reported, which supports the claimed embedded feasibility at abstract … | ABSTRACT_ONLY | DOI 10.3390/s25196220 |
| S2-074 | A Survey on Green Wireless Sensing: Energy-Efficient Sensing via WiFi CSI and Lightweight Learning | Koo, Rod; Liang, Xihao; Mishra, Deepak; Seneviratne, Aruna | 2026 | Energies | journal article | Refereed (journal) | Energy-constrained Wi-Fi sensing deployments from low-power microcontrollers to edge ASICs, aimed at smart-home and 6G-era applications where battery life and carbon cost matter. | Survey — a review of energy-efficiency levers in CSI-based sensing, from harvesting to lightweight learning and hardware co-design. | Wi-Fi Sensing — the problem is that reliance on deep networks trained and executed on GPUs can cancel the energy advantage that re-purposing CSI was supposed to deliver. | A review organised around two levers — ambient CSI harvesting and ISAC embedding of sensing in existing links — followed by green and lightweight learning strategies (compact hybrid architectures, pruning, knowledge distillation, quantisation, semi-supervised training) and hardware/firmware co-design. | Reports that ambient CSI harvesting cuts power use by an order of magnitude relative to radar and active IoT sensors, and identifies open challenges in domain-robust compression, multi-antenna calibration, energy-proportionate model scaling and standardised joules-per-inference metrics. | Not accessed — the abstract declares no limitation and the critical discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is an energy-focused synthesis of sensing approaches, and the named design reviews the levers, the learning techniques and the hardware constraints together, which is the mode appropriate …; **T**: Not accessed — Review conduct detail (literature scope, comparison basis for the energy claims, inclusion rules) sits in the body, which ABSTRACT_ONLY access does not reach; the abstract names only the review axes, …; **A**: Adequate — One quantified comparative claim (an order of magnitude power reduction) is stated together with named open gaps including the missing standardised joules-per-inference metric, which makes the … | ABSTRACT_ONLY | DOI 10.3390/en19020573 |
| S2-075 | High-Resolution Indoor Sensing Using Channel State Information of WiFi Networks | Zhou, Hongjian; Zhang, Yongwei; Temiz, Murat | 2023 | Electronics | journal article | Refereed (journal) | Indoor sensing for digital health care and indoor safety and security, implemented over existing Wi-Fi infrastructure without additional hardware. | Testbed/experiment — CSI measurement with a developed calibration and filtering chain, from which breathing rate, heartbeat and angle of arrival are inferred. | Wi-Fi Sensing — the problem is that redundant CSI responses caused by static objects and accidental events obscure the fine-grained behaviour the sensing is supposed to resolve. | Comprehensive calibration and filtering techniques that suppress the responses of static objects and accidental events, after which breathing rate, heartbeat and angle of arrival are estimated from the cleaned CSI. | Breathing rate, heartbeat and angle of arrival are reported as inferred from the CSI data, and the procedure is proposed as extensible to environment imaging; no accuracy values appear in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is that calibration and filtering enable fine-grained inference of vital signs and angle of arrival, and the named design is measurement on existing infrastructure with the calibration …; **T**: Not accessed — Reproducibility-relevant detail (calibration procedure, filter design, estimator settings) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the method …; **A**: Limited — The three inferred quantities are named without any error value, reference measurement, baseline or uncertainty in the abstract, so the resolution the title claims cannot be weighed from the … | ABSTRACT_ONLY | DOI 10.3390/electronics12183931 |
| S2-076 | Enhanced Human Activity Recognition Using Wi-Fi Sensing: Leveraging Phase and Amplitude with Attention Mechanisms | Quy, Thai Duy; Lin, Chih-Yang; Shih, Timothy K. | 2025 | Sensors | journal article | Refereed (journal) | Wi-Fi-based human activity recognition in dynamic, multi-environment indoor scenarios, evaluated on StanWiFi, MultiEnv and a MINE lab dataset. | Testbed/experiment — evaluation on the three named datasets, one of which targets multi-environment conditions. | Wi-Fi Sensing — the problem is weak feature extraction in dynamic multi-environment settings and the failure of existing models to integrate amplitude and phase information effectively. | A dual-feature design combining CSI amplitude and phase, with attention-enhanced fusion using multi-scale convolutional layers and Gated Residual Networks. | State-of-the-art performance is reported on three datasets: 99.9% on StanWiFi, 98.0% on MultiEnv and 99.9% on the MINE lab dataset. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is state-of-the-art accuracy including under multi-environment conditions, and the named design evaluates three datasets including a multi-environment one, which fits the claim's scope.; **T**: Not accessed — Reproducibility-relevant detail (phase sanitisation, fusion layer design, GRN configuration, split protocol) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract …; **A**: Limited — Three accuracy values are reported, but no baseline value, margin or uncertainty appears in the abstract, so the state-of-the-art claim cannot be checked from the inspected text. | ABSTRACT_ONLY | DOI 10.3390/s25041038 |
| S2-077 | Leveraging Off-the-Shelf WiFi for Contactless Activity Monitoring | Zhu, Zixuan; Liu, Wei; Zhang, Hao; Lu, Jinhu | 2024 | Electronics | journal article | Refereed (journal) | Contactless indoor monitoring of walking, falling and jumping for personal health assistance, using a low-cost commercial router as transmitter and a desktop with an Intel WiFi Link 5300 NIC as receiver. | Testbed/experiment — measurements on the described COTS testbed, reporting a mean accuracy including a long-sensing-distance condition. | Wi-Fi Sensing — the problem is that wearables, cameras and dedicated wireless hardware are not widely adopted for activity monitoring because of discomfort, privacy and overhead, while raw CSI carries outliers and ambient noise. | An integrated Hampel–wavelet–moving-average filter for outlier and noise removal, a kurtosis-and-standard-deviation metric that selects subcarriers sensitive to all target activities from the 30 candidates, time- and frequency-domain features, and a trained classifier. | Mean accuracy above 93% is reported, including for a long sensing distance. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is that COTS Wi-Fi can monitor the named activities at a mean accuracy above 93%, and the named design is measurement on exactly that COTS hardware with the full filtering and feature …; **T**: Not accessed — Reproducibility-relevant detail (filter parameters, subcarrier count selected, classifier type, distance values) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract …; **A**: Limited — A single mean accuracy figure is given with no per-activity breakdown, baseline, distance values or uncertainty in the abstract, so both the aggregate and the long-distance claim cannot be sized from … | ABSTRACT_ONLY | DOI 10.3390/electronics13173351 |
| S2-079 | Review of few-shot learning application in CSI human sensing | Wang, Zhengjie; Li, Jianhang; Wang, Wenchao; Dong, Zhaolei; Zhang, Qingwei; Guo, Yinjing | 2024 | Artificial Intelligence Review | journal article | Refereed (journal) | Wi-Fi CSI human sensing, where signal fluctuations caused by human activity are learned by neural models but transfer poorly to new environments. | Survey — a comprehensive review of Wi-Fi sensing applications that incorporate few-shot learning, organised by training strategy. | Wi-Fi Sensing — the problem is limited generalisability, which forces frequent data re-collection and retraining whenever the environment changes. | Categorisation of few-shot approaches into transfer learning, metric learning and meta-learning by neural-network training strategy, with representative systems examined from an application perspective and their implementation principles explained. | Systems are compared on learning methodology, data modality and recognition accuracy, and the review closes with challenges and future directions; no values appear in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is a review that fills a stated gap (no comprehensive review of few-shot learning in CSI sensing), and the named design is a three-way categorisation with representative systems examined …; **T**: Not accessed — Review conduct detail (search scope, inclusion criteria, how representative systems were chosen) sits in the body, which ABSTRACT_ONLY access does not reach; the abstract names only the review …; **A**: Adequate — The review declares its comparison dimensions (learning methodology, data modality, recognition accuracy) and states the categorical scheme, which is the assessment content a review offers, though … | ABSTRACT_ONLY | DOI 10.1007/s10462-024-10812-4 |
| S2-085 | CSI-based human behavior segmentation and recognition using commodity Wi-Fi | Yang, Xiaolong; Cheng, Jinglong; Tang, Xinxing; Xie, Liangbo | 2023 | EURASIP Journal on Wireless Communications and Networking | journal article | Refereed (journal) | Human behaviour recognition with commodity Wi-Fi devices in two experimental scenes, covering sequences of discontinuous behaviours. | Testbed/experiment — two scenes, with segmentation accuracy reported and recognition compared against traditional classifiers. | Wi-Fi Sensing — the problem is that existing recognition pipelines segment behaviour inaccurately, fail to extract deep-level features from raw CSI and design classifiers that do not match the proposed features. | A window-variance comparison with adaptive thresholds for segmenting multiple discontinuous behaviours, short-time Fourier time-frequency features, graph-structured data derived from the autocorrelation matrix of those features, and a graph neural network classifier. | Segmentation accuracy of 0.964 and 0.993 in the two scenes, better than existing threshold-based segmentation methods, with recognition accuracy significantly improved over traditional classification algorithms. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claims are segmentation accuracy against threshold-based methods and improved recognition against traditional classifiers, and the named design reports exactly those comparisons on two scenes, …; **T**: Not accessed — Reproducibility-relevant detail (window sizes, threshold adaptation, STFT parameters, graph construction and GNN settings) lives in the method sections, which ABSTRACT_ONLY access does not reach; the …; **A**: Adequate — Two segmentation accuracies are quantified for named scenes against a named method family, which supports the segmentation conclusion; the recognition claim rests on a qualitative "significantly … | ABSTRACT_ONLY | DOI 10.1186/s13638-023-02252-5 |
| S2-091 | Channel state information based physical layer authentication for Wi‐Fi sensing systems using deep learning in Internet of things networks | Roopak, Monika; Ran, Yachao; Chen, Xiaotian; Tian, Gui Yun; Parkinson, Simon | 2024 | IET Wireless Sensor Systems | journal article | Refereed (journal) | IoT network security, where user authentication must prevent unwanted access and support service customisation over interconnected wireless infrastructure. | Testbed/experiment — "rigorous testing" of a hybrid deep-learning authenticator on raw CSI; the abstract names no dataset, participant base or capture condition. | Wi-Fi Sensing — the problem is authentication of users as a security and service-personalisation requirement in IoT networks, addressed by treating the sensing channel itself as the credential. | A hybrid deep-learning model combining convolutional and long short-term memory networks applied to raw Wi-Fi CSI. | 99.97% accuracy is claimed, with the method presented as lightweight and portable; no dataset, comparison baseline, condition variation or uncertainty appears in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Limited — The claim is a 99.97% authentication accuracy in IoT deployments, but the abstract names no dataset, user count or capture condition behind the test, so what the figure was measured on and how it …; **T**: Not accessed — Reproducibility-relevant detail (CSI preprocessing, network configuration, spoofing threat model, training protocol) lives in the method sections, which ABSTRACT_ONLY access does not reach; the …; **A**: Limited — A single accuracy figure is given with no baseline, protocol description or uncertainty, and the lightweight/portable claim carries no cost or resource measurement in the abstract, so the assessment … | ABSTRACT_ONLY | DOI 10.1049/wss2.12093 |
| S2-095 | PLAP: CSI-Based Passive Localization with Amplitude and Phase Information Using CNN and BGRU | Wang, Qian; Yao, Qingguo; Li, Yuli; Zhang, Yansong; Xu, Cuicui | 2023 | Mobile Information Systems | journal article | Refereed (journal) | Device-free indoor localisation using Wi-Fi CSI, motivated by the degradation of RSSI-based localisation under indoor multipath. | Testbed/experiment — a real-world evaluation comparing the proposed method against other baselines. | Wi-Fi Sensing — the problem is choosing the signal characteristic that survives indoor multipath, since RSSI-based localisation degrades. | Hampel filtering of CSI amplitude, linear-transformation phase calibration, and a deep-learning regressor that combines a CNN with a bidirectional gated recurrent unit to estimate target location. | The method is reported to outperform other baselines in a real-world evaluation; no localisation error value, baseline value or uncertainty appears in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is an accuracy advantage over baselines in a real deployment setting, and the named design is a real-world comparative evaluation, which fits that claim.; **T**: Not accessed — Reproducibility-relevant detail (filter parameters, calibration transform, network configuration, ground-truth grid) lives in the method sections, which ABSTRACT_ONLY access does not reach; the …; **A**: Limited — The baselines are unnamed and no error magnitude, test area or uncertainty appears in the abstract, so the improvement claim cannot be sized from the inspected text. | ABSTRACT_ONLY | DOI 10.1155/2023/1684490 |
| S2-097 | Comparing reference‐free WiFi radar sensing approaches for monitoring people and drones | Di Seglio, Marco; Filippini, Francesca; Bongioanni, Carlo; Colone, Fabiola | 2024 | IET Radar, Sonar & Navigation | journal article | Refereed (journal) | WiFi radar sensing of people and drones with compact, easily deployed sensors, using transmissions in the 2.4 and 5 GHz bands. | Testbed/experiment — experimental tests with people and drones using WiFi transmissions in both bands. | Wi-Fi Sensing — the problem is reference-free operation, where the receiver has no clean copy of the transmitted waveform to correlate against. | A comparative study of two reference-free approaches: passive-radar processing that exploits only the known initial PHY preamble portion with an investigated synchronisation strategy for time, phase and frequency, and a forward-scatter approach that uses only the received amplitude modulation; practical remedies for the observed limitations are presented for both. | The two approaches' advantages and drawbacks are compared for the first time, with results reported for experiments involving people and drones; no metric values appear in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is a comparative characterisation of two reference-free approaches under practical constraints, and the named design is experimental testing of both with people and drones in the two bands …; **T**: Not accessed — Reproducibility-relevant detail (synchronisation procedure, processing chain parameters, experimental geometry) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract …; **A**: Limited — The comparison is reported qualitatively with no detection performance value, target-distance range or uncertainty in the abstract, so the weights of the two approaches' advantages and drawbacks … | ABSTRACT_ONLY | DOI 10.1049/rsn2.12506 |
| S2-098 | Cross-Domain WiFi Sensing with Channel State Information: A Survey | Chen, Chen; Zhou, Gang; Lin, Youfang | 2023 | ACM Computing Surveys | journal article | Refereed (journal) | Commodity WiFi CSI sensing exposed to new domains — new environments, different configurations and unseen users — without additional data collection or retraining. | Survey — a comprehensive review of cross-domain WiFi sensing research, including a performance comparison across applications. | Wi-Fi Sensing — the problem is preserving sensing performance when a pretrained system meets a domain it was not trained on. | A CSI mathematical model with an analysis of how domains affect CSI, a general cross-domain workflow (signal processing plus cross-domain sensing), and five algorithm families: domain-invariant feature extraction, virtual sample generation, transfer learning, few-shot learning and big-data solutions. | The advantages and limitations of each algorithm family are summarised and a performance comparison is made across applications, with remaining challenges discussed. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is a synthesis of cross-domain CSI sensing covering the algorithm families that define the area, and the named design pairs the CSI domain model with a five-family taxonomy and an …; **T**: Not accessed — Review conduct detail (search scope, inclusion rules, basis of the cross-application performance comparison) sits in the body, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Adequate — The review reports advantages and limitations for each algorithm family and a cross-application performance comparison, which is explicit assessment content proportionate to a survey's claim. | ABSTRACT_ONLY | DOI 10.1145/3570325 |
| S2-100 | Optimal Preprocessing of WiFi CSI for Sensing Applications | Ratnam, Vishnu V.; Chen, Hao; Chang, Hao-Hsuan; Sehgal, Abhishek; Zhang, Jianzhong | 2024 | IEEE Transactions on Wireless Communications | journal article | Refereed (journal) | Receiver-side CSI conditioning for WiFi sensing tasks, instantiated as respiration-rate monitoring on a real test bed; motivated by ubiquitous, contact-free sensing on existing infrastructure. | Mixed — analytical error modelling, simulation of the derived correction algorithms, and validation on a real-world test bed. | Wi-Fi Sensing — the problem is that CSI measured at a WiFi receiver carries gain and phase errors that significantly hinder sensing. | A mathematical model of gain and phase errors derived from analysing different receivers, several theoretically justified preprocessing algorithms that correct these errors at the receiver, and an evaluation on a respiration-monitoring sensing task. | Simulation shows noise reduction of 40% and 200% compared with baseline methods for gain and phase correction respectively without significantly impacting computational cost, and the test bed improves estimation signal-to-noise ratio by 20% over baselines. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claims span error modelling, correction performance and an end-task benefit, and the named design covers all three through derivation, simulation against baselines and a real test bed, which is …; **T**: Not accessed — Reproducibility-relevant detail (error model derivation, receiver models used, algorithm parameters, test-bed geometry) lives in the method sections, which ABSTRACT_ONLY access does not reach; the …; **A**: Adequate — Quantified improvements against named baseline categories are given for both simulation and the real test bed (40%, 200% noise reduction; 20% SNR gain), which supports the conclusion at abstract … | ABSTRACT_ONLY | DOI 10.1109/twc.2024.3376332 |
| S2-102 | A Review of Recent Advances in Channel State Information Based Multi-User Sensing Using Deep Learning | Sh. Ahmad, Omar; Younis, Sedki | 2026 | Proceedings of the 2026 2nd International Conference on Computing and Emerging Sciences | conference paper | Refereed (conference) | CSI-based wireless sensing for healthcare monitoring, security and localisation, with emphasis on multi-user and noisy environments. | Survey — a review of recent advances in deep-learning-based multi-user CSI sensing. | Wi-Fi Sensing — the problem is that multi-user and noisy conditions are the main obstacles to real-world CSI sensing, so the deep-learning methods claimed to handle them need consolidated analysis. | An analysis of state-of-the-art deep-learning approaches for multi-user sensing in activity, identity and location recognition. | The review reports analysis of the state of the art and highlights its advantages and limitations; no corpus count, performance comparison or values appear in the abstract. | Not accessed — the abstract declares no limitation and the critical discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is a review of deep-learning multi-user CSI sensing, and the named design is an analysis of state-of-the-art work covering activity, identity and location recognition, which is the mode …; **T**: Not accessed — Review conduct detail (search scope, inclusion criteria, analysis framework) sits in the body, which ABSTRACT_ONLY access does not reach; the abstract names only the review topic, so no transparency …; **A**: Limited — The abstract reports that advantages and limitations are highlighted but gives no corpus size, comparison dimension or performance statement, so the weight of the review's assessment cannot be judged … | ABSTRACT_ONLY | DOI 10.1145/3797491.3797531 |
| S2-103 | An Overview on IEEE 802.11bf: WLAN Sensing | Du, Rui; Hua, Haocheng; Xie, Hailiang; Song, Xianxin; Lyu, Zhonghao; Hu, Mengshi; Narengerile; Xin, Yan; McCann, Stephen; Montemurro, Michael; Han, Tony Xiao; Xu, Jie | 2025 | IEEE Communications Surveys & Tutorials | journal article | Refereed (journal) | WLAN sensing standardisation in IEEE 802.11bf, covering sub-7 GHz sensing and directional multi-gigabit sensing at 60 GHz, with use cases and their key performance indicator requirements. | Standards overview — a comprehensive account of the 802.11bf Task Group's work, including its evaluation methodologies and channel models; no independent empirical campaign is claimed. | Wi-Fi Sensing — the problem is that WLAN standards were built for communication and may not meet the stringent requirements of emerging sensing applications, so the amendment's scope and mechanisms must be mapped. | A structured overview: amendment definition, formation and standardisation timeline; use cases with KPIs; limitations of prior communication-oriented WLAN sensing; the measurement-acquisition framework and procedure for sub-7 GHz and 60 GHz; candidate technical features (waveform/sequence design, feedback types, quantisation and compression); and the Task Group's evaluation methodology and channel modelling. | The overview reports KPI requirements per use case, the identified limitations of prior WLAN sensing, candidate technical features and the TG's evaluation methodology; it makes no performance claim that would need measured metrics. | Not accessed — the abstract declares no limitation and the closing discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is an overview of a standardisation effort, and the named design is a document-level account of the amendment, its requirements, framework and evaluation methodology, which is the …; **T**: Not accessed — Detail of how the overview was assembled and how candidate features were compared sits in the body, which ABSTRACT_ONLY access does not reach; the abstract names only the overview structure, so no …; **A**: Adequate — The assessment content an overview can offer — KPI requirements, prior-art limitations, candidate features and the TG's own evaluation methodology — is all reported in the abstract, so claim and … | ABSTRACT_ONLY | DOI 10.1109/comst.2024.3408899 |
| S2-164 | DESIGN AND EXPERIMENTAL EVALUATION OF CSI AND RSSI-BASED INDOOR WI-FI RANGING ON ESP32-S3 | Diadiuk, M.; Pavlenko, V V | 2026 | Information and communication technologies electronic engineering | journal article | Refereed (journal) | Indoor distance estimation on two ESP32-S3-WROOM-1 microcontroller nodes in the 2.4 GHz band (IEEE 802.11n HT20, 20 MHz channel) inside a 3 × 8 m laboratory room, under line-of-sight and two obstructed conditions. | Testbed/experiment — five discrete distances from 1 to 5 m under three propagation scenarios, N = 2500 packets per measurement point over two independent runs, with a sliding median filter of window W = 11 applied to the RSSI stream and CSI amplitude regression as a parallel reference. | Wi-Fi Sensing — the problem is whether low-cost microcontroller CSI and RSSI can deliver usable indoor ranging, and how multipath in a confined room distorts the RSSI-to-distance gradient. | Log-Normal Shadowing Model with a literature-based path-loss exponent (n = 2.0) adopted because empirical PLE estimation collapsed, a sliding median filter on RSSI, and CSI amplitude regression as a diagnostic comparator. | RSSI-based range error MAE of 1.82 m (LoS), 1.95 m (NLoS with furniture) and 1.45 m (NLoS with human shadowing), RMSE 1.79–2.32 m, 90th-percentile error below 3.6 m; multipath collapsed the RSSI gradient to 3 dBm over 1–5 m; the filter reduced RMSE up to 82-fold; CSI amplitude gave median errors of 2.77, 3.90 and 3.09 m, and sub-metre accuracy is argued to require time-of-flight processing given the 15 m range-bin limit of 20 MHz bandwidth. | Not accessed — the abstract declares no limitation section content beyond its own scope caveats (a single confined room, one 20 MHz channel and a literature-based path-loss exponent); the discussion that would hold a fuller one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is that filtered low-cost RSSI/CSI ranging gives metre-scale accuracy in the tested room, and the named design sweeps three propagation scenarios at five distances with 2500 packets per …; **T**: Not accessed — Reproducibility-relevant detail (node firmware, antenna orientation, filter implementation, regression form) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract …; **A**: Adequate — Per-scenario MAE and RMSE ranges, a stated percentile, a negative finding about the RSSI gradient, the filter's effect and the CSI comparator's median errors are all reported, which supports the … | ABSTRACT_ONLY | DOI 10.23939/ictee2026.01.086 |
| S2-165 | Classroom-HAR: A Study on Generalization in Wi-Fi CSI Sensing Using Deep Learning | Monteiro, Marcos Eduardo Pivaro; Acqua, Thiago Luciano Dall; Santos, Douglas De Oliveira; Frutos, Estefani; Souza, Cleber Brantl De; Silva, Alisson Siqueira | 2026 | IEEE Access | journal article | Refereed (journal) | Human activity recognition in a multipath-rich classroom using Wi-Fi CSI, with 27 spatial-activity scenarios (9 locations × 3 activity states) across 5 subjects, on a released low-cost ESP32 acquisition platform. | Testbed/experiment — a study of generalisation across three increasing difficulty levels: a randomised baseline sanity check, strict temporal drift, and leave-one-subject-out cross-user validation. | Wi-Fi Sensing — the problem is that CSI models that look near-perfect under ideal splits degrade under the temporal and biometric constraints of real classroom deployment. | A released open-source platform (ESP32 acquisition software, training scripts, dataset) with standard and hybrid architectures compared, including a 2D-CNN with attention-enhanced BiLSTM and a standalone BiLSTM. | Standard models achieve near-perfect accuracy under ideal conditions but degrade significantly as temporal and biometric constraints tighten; the CNN + attention-BiLSTM hybrid gives the highest overall accuracy while the standalone BiLSTM is positioned as a simpler competitor with commendable resilience to noise and domain shift. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; visible scope point is five subjects and one classroom setting. | **E**: Adequate — The claim is that reported accuracy depends strongly on the evaluation protocol, and the named design nests three protocols of increasing difficulty over the same scenarios, which is exactly the …; **T**: Not accessed — Reproducibility-relevant detail (network configurations, training settings, split construction) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Adequate — The outcome is reported as a protocol-dependent pattern rather than a single headline number, with the three difficulty levels named and the relative standing of the compared architectures stated, … | ABSTRACT_ONLY | DOI 10.1109/access.2026.3693596 |
| S2-166 | Delay-Doppler Domain Feature Extraction for Explainable Wi-Fi Activity Recognition via SVM | Tonini, Elena; Cigno, Renato Lo; Viterbo, Emanuele | 2026 | Mediterranean Artificial Intelligence and Networking Conference (MAIN) | conference paper | Refereed (conference) | Joint communication and sensing activity recognition on commercial Wi-Fi hardware using standard IEEE 802.11ax beacon frames, evaluated on two independent 802.11ax indoor datasets under different line-of-sight conditions. | Testbed/experiment — validation on two independent 802.11ax datasets collected during normal indoor activities, with direct comparison against AI-based classification over the same experiments. | Wi-Fi Sensing — the problem is that neural networks operating directly on CSI time series dominate JCAS recognition while offering little physical interpretability and little computational leanness. | Symplectic Fourier Transform mapping of CSI into the delay–Doppler domain, extraction of 11 physically interpretable features (energy distribution, delay and Doppler statistics, entropy, dominant scattering components) from short blocks, classified by a linear SVM. | Delay–Doppler features with a linear SVM give consistently high recognition accuracy across frame rates and propagation conditions, yield better results than state-of-the-art AI-based classification on the same experiments, and remain computationally light with full physical interpretability. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is an accuracy advantage over deep-learning baselines plus robustness across frame rates and conditions, and the named design tests on two independent datasets in both LoS conditions and in …; **T**: Not accessed — Reproducibility-relevant detail (block sizes, the 11 feature definitions, SVM settings, frame-rate sweep) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names …; **A**: Limited — The abstract states that the approach beats state-of-the-art AI classification and is robust across conditions, but quotes no accuracy value, baseline margin or frame-rate range, so the size of both … | ABSTRACT_ONLY | DOI 10.1109/main71116.2026.11622374 |
| S2-167 | From User Recognition to Activity Counting: An Identity-Agnostic Approach to Multi-User WiFi Sensing | Bayik, Kemal; Ajayi, Olayinka; Roggen, Daniel; Birch, Philip M. | 2026 | arXiv (Cornell University) | preprint | Not refereed (preprint at accessed version) | Multi-user Wi-Fi CSI activity recognition, reformulated at the level of scene composition — how many users perform each activity — evaluated on the WiMANS dataset. | Testbed/experiment — a controlled comparison on WiMANS in which identity-dependent predictions are converted to activity counts and scored with the same integer-valued metrics, plus leave-users-out evaluation and embedding analysis. | Wi-Fi Sensing — the problem is that multi-user methods assume a fixed set of known users and degrade on unseen individuals. | An identity-agnostic activity-counting formulation sharing one pipeline with the identity-dependent baseline and differing only in output head and objective, with silhouette analysis of the learned embeddings. | Lower integer-count MAE than derived identity-dependent counts on WiMANS (0.0815 versus 0.0909 on a 0–5 scale) across all eight environment-band conditions; under leave-users-out the identity-dependent macro-F1 drops from 80.02% to 33.85% while identity-agnostic counting leads on all counting metrics, and the embeddings cluster by user identity versus activity composition respectively. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is that identity-agnostic counting is more accurate and more robust than identity-dependent recognition, and the named design holds the pipeline fixed and varies only the output …; **T**: Not accessed — Reproducibility-relevant detail (counting head, objective, count-scale definition, embedding method) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only …; **A**: Adequate — Paired MAE values, an explicit scale, condition-wise consistency, a leave-users-out degradation for the baseline and an embedding-level explanation are reported, and the abstract also states where … | ABSTRACT_ONLY | DOI 10.48550/arxiv.2604.16572 |
| S2-168 | Human Walking Sensing and Pose Estimation in the 6 GHz Band Using Amplitude and Phase CSI | Yin, Zhaorui; Brambilla, Mattia; Nicoli, Monica | 2026 | arXiv (Cornell University) | preprint | Not refereed (preprint at accessed version) | Indoor multistatic wireless network operating in the 6 GHz band, estimating the body pose of a walking person from multiple radio links. | Testbed/experiment — evaluation on an open-access dataset using adapted published architectures, with standard pose-estimation metrics (PA-MPJPE and Bone Length Loss). | Wi-Fi Sensing — the problem is whether OFDM CSI at 6 GHz, using both amplitude and phase across links, can support reliable body-pose reconstruction. | A processing pipeline exploiting amplitude and phase of CSI from multiple links, with four literature architectures (DT-Pose, MetaFi++, HPE-Li, VST-Pose) adapted to the OFDM CSI structure and extended to joint amplitude–phase input. | Reliable pose reconstruction is reported achievable from 6 GHz OFDM CSI, with DT-Pose giving the best overall accuracy; on average amplitude-only CSI performs comparably to joint amplitude–phase processing, and phase is more useful as a complementary feature than a standalone input. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; visible scope point is the single open-access dataset. | **E**: Adequate — The claim is that 6 GHz CSI supports pose estimation and that phase adds little on its own, and the named design adapts four established architectures and compares amplitude-only against joint …; **T**: Not accessed — Reproducibility-relevant detail (link geometry, adaptation of each architecture, phase sanitisation, training protocol) lives in the method sections, which ABSTRACT_ONLY access does not reach; the …; **A**: Adequate — Two standard pose-estimation metrics are named, the four-model comparison is stated with its winner and the amplitude/phase ablation is summarised, which supports the conclusion at abstract … | ABSTRACT_ONLY | DOI 10.48550/arxiv.2606.10048 |
| S2-169 | Unsupervised discriminative feature alignment for domain adaptation in WiFi-based human activity recognition | Elkelany, Amany; Ross, Robert; McKeever, Susan | 2026 | Journal of Ambient Intelligence and Smart Environments | journal article | Refereed (journal) | Wi-Fi-based human activity recognition deployed across different indoor environments, evaluated on three public datasets: GJWiFi, OPERAnet and SHARP-2. | Testbed/experiment — evaluation on the three public datasets with 5-fold cross-validation, including leave-one-subject-out cross-validation for unseen subjects and environments, plus ablation of the decoder and domain-classifier components. | Wi-Fi Sensing — the problem is the accuracy collapse of HAR models when the spatial setting, movement style or physical conditions differ from training. | Feature alignment combined with a domain adversarial neural network (FA-DANN), aligning target-domain features with source-domain distributions so no target labels are needed. | Without adaptation the CNN-ABiLSTM baseline averages an F1 of only 15.65%, while FA-DANN raises it to 92.67%; it outperforms existing DANN-based and Gaussian feature-alignment methods by 19.98% F1, with an ablation over its decoder and domain-classifier components. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is cross-environment generalisation without target labels, and the named design evaluates exactly that condition with leave-one-subject-out validation on three public datasets against the …; **T**: Not accessed — Reproducibility-relevant detail (feature-alignment loss, adversarial training schedule, encoder/decoder configuration) lives in the method sections, which ABSTRACT_ONLY access does not reach; the …; **A**: Adequate — Paired F1 values for baseline and adapted models, a stated margin over named method families, the error metric and the validation protocol are reported, which supports the conclusion at abstract … | ABSTRACT_ONLY | DOI 10.1177/18761364261470009 |
| S2-171 | Airtime- and QoS-Penalty-Aware Measurement Coordination in Multi-Router Wi-Fi Sensing Networks | Pavlenko, V V | 2026 | Research Square | preprint | Not refereed (preprint at accessed version) | Multi-router Wi-Fi sensing networks operating inside live WLANs, where sensing packets compete for airtime with client traffic; evaluated with a three-node active subset and campus-scale protected-traffic experiments. | Mixed — a three-node active-subset experiment, two protected-traffic controller experiments, and a deterministic 25,088-case stress grid evaluated with the same budget equations. | Wi-Fi Sensing — the problem is that sensing measurements consume airtime that ordinary client traffic also needs, so which nodes measure and how often must be governed explicitly. | A controller (AQ-MC) treating the active sensing subset and the measurement-rate tier as control variables under explicit sensing-airtime and load-weighted QoS-penalty limits; it scores nodes from RSSI variation, frequency-domain RSSI spread and node confidence, maps utility and trigger evidence to low/medium/high tiers, predicts airtime and QoS pressure, and admits only budget-feasible configurations. | The authors scope the outcome to controller admission feasibility rather than classifier accuracy or measured latency: 1483 accepted decisions with mean predicted airtime of 0.151% and 0.227% and QoS penalties of 0.053% and 0.125%, while in the stress grid a resource-oblivious all-high policy was feasible in only 25.29% of cases and remaining attempts were rejected rather than actuated. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the authors themselves limit the claim to admission feasibility, excluding sensing accuracy and measured latency. | **E**: Adequate — The claim is bounded to admission feasibility under stated budgets, and the named design combines two protected-traffic experiments with a large deterministic stress grid evaluated on the same …; **T**: Not accessed — Reproducibility-relevant detail (budget equations, scoring weights, tier thresholds) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the controller …; **A**: Adequate — The outcome is reported with decision counts, predicted airtime and QoS penalty percentages and a stress-grid feasibility rate, and the scope is explicitly limited to admission rather than sensing … | ABSTRACT_ONLY | DOI 10.21203/rs.3.rs-10243613/v1 |
| S2-172 | Commodity Wi-Fi Sensing for Managed Multi-Access-Point WLANs: A Scopus-Based Systematic Evidence Map and Deployment Synthesis | Pavlenko, V V | 2026 | Research Square | preprint | Not refereed (preprint at accessed version) | Managed multi-access-point WLANs operated with commodity IEEE 802.11 infrastructure, considered as a target context for Wi-Fi sensing rather than as a laboratory sensing setup. | Systematic review (evidence map) — a Scopus search run on 13 July 2026 for English articles and conference papers from 2021–2026 under a fixed April 2026 indexing boundary, with 2678 records retrieved, 472 reports verified and 416 primary reports covering 410 linked studies. | Wi-Fi Sensing — the problem is whether the sensing literature reports what would be needed to substantiate managed multi-AP operation, given the gap between capturing channel measurements and managing a live WLAN. | An eight-domain appraisal applied study by study, with deployment evidence and outcome syntheses at study level and an assessment of whether effect-level variance is reportable for pooling. | Commodity measurement access was clear in 264 of 410 studies, only four reported a complete managed-WLAN interface (three of them with clear access), none of 156 multi-node or multi-link studies jointly reported cooperation, a complete interface and measured WLAN service impact, and none of 306 extractable effects supplied complete sampling variance, so neither a cooperative benefit nor a WLAN service-cost estimate was defensible; the authors also state their own limitations (Scopus-only coverage, low retrieval, heterogeneous outcomes). | Scopus-only coverage, low retrieval rate and heterogeneous outcomes, as stated by the authors in the abstract; the fuller limitation discussion lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is an evidence-gap statement about the retrieved corpus, and the named design is a pre-specified search with verified counts, a domain-by-domain appraisal and study-level synthesis, which …; **T**: Not accessed — Reproducibility-relevant detail (search string, eight appraisal domains, extraction fields, verification procedure) lies in the method sections, which ABSTRACT_ONLY access does not reach; the …; **A**: Adequate — Counts are given for each stage (retained, verified, linked, access-clear, interface-complete, effect-extractable), the negative pooling conclusion follows from a stated variance check, and the … | ABSTRACT_ONLY | DOI 10.21203/rs.3.rs-9581516/v2 |
| S2-173 | Federated Learning Multi-sensor Data Fusion for Privacy-preserving and Wi-Fi Spoofing Detection in Sensor Networks | Lin, Xinying; Mao, Zhengji | 2026 | Sensors and Materials | journal article | Refereed (journal) | Smart-campus IoT sensor networks (simulated at 50 edge nodes and 200 IoT clients) exposed to Wi-Fi spoofing and signal-mimicry attacks, with detection required to run autonomously on resource-constrained edge nodes. | Simulation — the authors report simulation results for a high-density campus environment, with comparisons against LSTM, graph-neural-network and FedAvg baselines. | Wi-Fi Sensing — the problem is decentralised, lightweight physical-layer anomaly detection that does not rely on a heavy centralised classifier and tolerates non-IID data across heterogeneous environments. | A federated learning multi-sensor fusion system that combines received signal strength, multipath delay spread and background noise into a regional fluctuation index, with adaptive aggregation weighting local updates by material attenuation profiles and FedAvg under clipping-based differential privacy. | 96.5% detection accuracy, 0.95 F1 and 31 ms latency with gradient-leakage risk below 0.5%, accuracy gains as sensor density increases, and a stated open issue for extreme scaling and long-term drift in material attenuation parameters. | The authors name extreme scaling and long-term drift in attenuation parameters as unresolved; fuller limitations lie outside ABSTRACT_ONLY access. | **E**: Adequate — The claims are detection accuracy, privacy leakage and scalability, and the named design is a simulated multi-node campus deployment compared against three baseline families, which fits …; **T**: Not accessed — Reproducibility-relevant detail (the fluctuation-index definition, attenuation-profile weighting, clipping and privacy budget, traffic model) lives in the method sections, which ABSTRACT_ONLY access …; **A**: Adequate — Accuracy, F1 and latency are all reported against named baselines along with a leakage bound, a scaling result and explicit residual limitations, which supports the conclusion at abstract granularity. | ABSTRACT_ONLY | DOI 10.18494/sam6415 |
| S2-174 | XAI2CSI: Interpreting CSI with eXplainable AI for Human Activity Recognition | Guarino, Idio; Nascita, Alfredo; Ciuonzo, Domenico; Carra, Damiano; Pescapè, Antonio | 2026 | IEEE International Conference on Wireless and Mobile Computing, Networking and Communications (WiMob) | conference paper | Refereed (conference) | Device-free human activity recognition from IEEE 802.11ax CSI, analysed under nominal and cross-context evaluation conditions (across users, environments and device setups). | Testbed/experiment — an explanation-based analysis of a trained deep-learning CSI model using SAGE attributions on 802.11ax data under nominal and cross-context conditions. | Wi-Fi Sensing — the problem is that CSI models generalise poorly across users, environments and devices, and little attention has gone to explaining their decisions or their failures. | A model-agnostic explainability framework (SAGE) quantifying temporal, spectral and spatial contributions of CSI to HAR decisions, applied comparatively to nominal and cross-context evaluations. | The analysed model is reported to have limited robustness to unseen conditions because it over-relies on context-specific CSI patterns, misinterpreting signal dynamics when deployment conditions change; the contribution is a reference framework rather than an accuracy claim. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is an explanatory finding about why a CSI model fails out of context, and the named design applies attribution analysis under both nominal and cross-context evaluations, which is the design …; **T**: Not accessed — Reproducibility-relevant detail (model under study, SAGE configuration, context definitions, dataset) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only …; **A**: Adequate — The conclusion is stated as an attribution-based diagnosis with the evaluation conditions named, which matches the paper's explanatory claim type; no attribution magnitudes are quoted in the … | ABSTRACT_ONLY | DOI 10.1109/wimob70978.2026.11778038 |
| S2-177 | LeafSense: Leveraging Wi-Fi Signals for Monitoring Seasonal Changes | Mehrdad, Saeid; Mohammed, Alamin; Striegel, Aaron | 2026 | Sensors | journal article | Refereed (journal) | Neighbourhood-scale outdoor monitoring for municipal leaf-collection scheduling, sensing the presence or absence of leaves from RSSI of beacons broadcast by existing Wi-Fi access points, using a rig that monitors 11 channels in the 2.4 and 5 GHz bands from a moving vehicle. | Field/empirical — a commodity sensing rig driven through several neighbourhoods over multiple seasons. | Wi-Fi Sensing — the problem is that cities cannot readily plan leaf collection because the timing of leaf fall in a neighbourhood is hard to observe with available means. | RSSI-based detection premised on vegetation changing how the transmitter's signal propagates, with a multi-step filtering pipeline removing vehicle-induced artifacts and Decision Tree and Random Forest classifiers for leaf presence; later simplified to two 5 GHz channels on a single Raspberry Pi with two adapters. | Leaf presence/absence is classified at 81–94% accuracy while the same classifiers trained on two weeks of unchanged foliage perform near chance; two 5 GHz channels suffice, covering more than 90% of the surveyed area at 81–97% accuracy; results are robust to small route variations and AP density is reported sufficient. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is that RSSI from existing access points tracks seasonal leaf fall at neighbourhood scale, and the named design is a commodity rig driven over several neighbourhoods across multiple seasons …; **T**: Not accessed — Reproducibility-relevant detail (rig mounting, drive route, filter design, classifier settings) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Adequate — Accuracy ranges are given together with a near-chance control condition, a channel-reduction result with its coverage and accuracy, and route-variation robustness, which supports the stated … | ABSTRACT_ONLY | DOI 10.3390/s26216674 |
| S2-178 | 5G Sensing for Human Pose Estimation with PRS-based CSI: An Experimental Demonstration | Yin, Zhaorui; Morri, Pietro; Brambilla, Mattia; Nicoli, Monica | 2026 | arXiv (Cornell University) | preprint | Not refereed (preprint at accessed version) | Device-free 2D human pose estimation from downlink 5G Positioning Reference Signal CSI, with a next-generation node base transmitting to a user equipment carrying two receive antennas at 20 MHz bandwidth. | Testbed/experiment — an experimental demonstration on a simple radio configuration and a relatively small dataset, using standard pose-estimation metrics. | Wi-Fi Sensing — the problem is whether standardised downlink reference-signal CSI from a cellular OFDM waveform, not a bespoke sensing transmitter, carries usable pose information. | Least-squares CSI estimation followed by amplitude smoothing and phase calibration, with amplitude and phase representations feeding a deep-learning pose estimator; amplitude-only and joint amplitude–phase training are compared. | Joint amplitude–phase training outperforms the amplitude-only variant, reaching PCK of 32.2%, 72.9% and 84.2% at 10%, 30% and 50% of the left-shoulder-to-right-hip distance respectively. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the authors describe the radio configuration as simple and the dataset as relatively small. | **E**: Adequate — The claim is that standardised 5G PRS-based CSI carries usable pose information even under a simple configuration, and the named design is an experimental demonstration with the amplitude/phase …; **T**: Not accessed — Reproducibility-relevant detail (PRS configuration, smoothing and calibration parameters, network architecture, dataset protocol) lives in the method sections, which ABSTRACT_ONLY access does not …; **A**: Adequate — Three PCK thresholds with their normalisation basis are reported and the amplitude/phase comparison is stated, which supports the stated conclusion at abstract granularity. | ABSTRACT_ONLY | DOI 10.48550/arxiv.2610.37435 |
| S2-179 | Cross-Environment WiFi CSI Gesture Recognition Using a Domain-Generalized Multi-Scale Attention Residual Network with Robust Feature Learning | Babu, Jarapala Ramesh | 2026 | Research Square | preprint | Not refereed (preprint at accessed version) | Wi-Fi CSI gesture recognition across varied indoor environments, with five gesture classes trained in two domains and tested in an unseen third environment. | Testbed/experiment — training in two environments with held-out evaluation in an unseen environment, plus t-SNE embedding analysis and a component ablation. | Wi-Fi Sensing — the problem is that environmental change, multipath and signal-condition variation make gesture recognition inconsistent across indoor situations. | A domain-generalised multi-scale attention residual network: multi-scale convolution over amplitude fluctuations in time and subcarrier to capture gesture resolutions, channel and spatial attention to focus on informative features, and residual connections for stable training. | Recognition accuracy of 86% in the unseen test environment against 94% and 91% in the two training domains, with t-SNE showing class separation preserved across environments and the ablation showing each component contributes. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is cross-environment robustness, and the named design holds out an unseen environment and reports accuracy there alongside the training domains, which is exactly the condition the claim …; **T**: Not accessed — Reproducibility-relevant detail (kernel scales, attention configuration, residual depth, training settings, collection protocol) lives in the method sections, which ABSTRACT_ONLY access does not …; **A**: Adequate — Domain-wise accuracies including the unseen environment are reported alongside an embedding analysis and an ablation, which supports the stated conclusion at abstract granularity, though no baseline … | ABSTRACT_ONLY | DOI 10.21203/rs.3.rs-11571996/v1 |
| S2-197 | CentiTrack: Toward Centimeter-Level Passive Gesture Tracking With Commodity WiFi | Han, Zijun; Lu, Zhaoming; Wen, Xiangming; Zheng, Wei; Zhao, Jingbo; Guo, Lingchao | 2023 | IEEE Internet of Things Journal | journal article | Refereed (journal) | Passive hand-gesture tracking with only three commodity Wi-Fi devices, without hardware modification or wearables, evaluated in various real scenarios. | Testbed/experiment — benchmark experiments verifying that denoised CSI phase change is proportional to dynamic-path length change, plus a fully realised prototype evaluated across real scenarios. | Wi-Fi Sensing — the problem is gesture tracking that avoids custom hardware and a-priori learned signal patterns, which are privacy, availability and reliability liabilities. | Identification of physical-layer CSI measurement error sources, denoising via the complex ratio between adjacent antennas, PCA separation of reflected signals from noise, MUSIC estimation of dynamic-path angles of arrival, triangulation for initial hand position, and a static-component elimination algorithm for tracking correction. | The prototype is reported superior in tracking accuracy, sensing range and device cost relative to the state of the art, with centimetre-level tracking asserted; no numeric values appear in the abstract. | Not accessed — the abstract declares no limitation and the evaluation discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is a centimetre-level tracking capability plus advantages over prior systems, and the named design combines a physical-validity benchmark with a fully realised prototype tested across real …; **T**: Not accessed — Reproducibility-relevant detail (antenna spacing, denoising formulation, MUSIC configuration, triangulation geometry) lives in the method sections, which ABSTRACT_ONLY access does not reach; the …; **A**: Limited — Superiority in accuracy, range and cost is asserted against unnamed state-of-the-art systems with no centimetre-level error figure or uncertainty in the abstract, so none of the three claims can be … | ABSTRACT_ONLY | DOI 10.1109/jiot.2023.3256520 |
| S2-212 | EfficientFi: Toward Large-Scale Lightweight WiFi Sensing via CSI Compression | Yang, Jianfei; Chen, Xinyan; Zou, Han; Wang, Dazhuo; Xu, Qianwen; Xie, Lihua | 2022 | IEEE Internet of Things Journal | journal article | Refereed (journal) | Large-scale multi-home Wi-Fi sensing with an edge–cloud split, running edge computing at Wi-Fi access points and cloud computing at centre servers for many users. | Testbed/experiment — extensive experiments with human activity recognition and user identification as two case studies. | Wi-Fi Sensing — the problem is that most sensing methods assume a single smart-home setting, and large-scale deployment lacks the cloud connectivity and communication budget to serve many users. | An end-to-end deep network that compresses fine-grained CSI at the edge, restores it in the cloud and performs the sensing task simultaneously, using a quantized autoencoder together with a joint classifier. | CSI is compressed from 1.368 Mb/s to 0.768 kb/s with very low reconstruction error while activity recognition exceeds 98% accuracy. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim spans compression cost, reconstruction fidelity and task accuracy, and the named design measures all three on two case-study tasks, which fits the trade-off claim being made.; **T**: Not accessed — Reproducibility-relevant detail (quantisation scheme, autoencoder and classifier widths, edge/cloud split protocol) lives in the method sections, which ABSTRACT_ONLY access does not reach; the …; **A**: Adequate — A compression ratio with both bit rates, a stated reconstruction error characterisation and an accuracy figure for a named task are reported, which supports the conclusion at abstract granularity. | ABSTRACT_ONLY | DOI 10.1109/jiot.2021.3139958 |
| S2-214 | CAUTION: A Robust WiFi-Based Human Authentication System via Few-Shot Open-Set Recognition | Wang, Dazhuo; Yang, Jianfei; Cui, Wei; Xie, Lihua; Sun, Sumei | 2022 | IEEE Internet of Things Journal | journal article | Refereed (journal) | Wi-Fi CSI-based human authentication for access decisions, tested in several different places with attention to unknown-intruder detection. | Testbed/experiment — measurements at different places compared against state-of-the-art CSI-based authentication systems. | Wi-Fi Sensing — the problem is that existing CSI authentication systems need large training collections and fail to detect unknown intruders, which is the case that matters for access control. | Few-shot learning over gait features, with CSI samples projected onto low-dimensional feature-plane representations, per-user central points as CSI profiles, and an intruder threshold measurable by margin that is optimised without any intruder data. | Accurate authentication is achieved with one-fifth of the CSI training data required by the compared systems, and the system outperforms them, including on unknown-intruder detection; no numeric values appear in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is data efficiency plus open-set intruder rejection, and the named design compares against state-of-the-art authentication systems at multiple sites, which fits the comparative claim …; **T**: Not accessed — Reproducibility-relevant detail (embedding construction, threshold optimisation, few-shot protocol, site setup) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract …; **A**: Limited — A training-data ratio and an outperformance statement are given, but no authentication accuracy, false-accept or false-reject rate appears in the abstract, so the security-relevant performance cannot … | ABSTRACT_ONLY | DOI 10.1109/jiot.2022.3156099 |
| S2-215 | Impact of Inter-body Scattering on People Counting with Wi-Fi Sensing | Storrer, Laurent; Yildirim, Hasan Can; Louveaux, Jérôme; Doncker, Philippe De; Pollin, Sofie; Horlin, François | 2022 | IEEE International Symposium on Joint Communications & Sensing (JC&S) | conference paper | Refereed (conference) | Electromagnetic modelling of human bodies illuminated by a sensing-enabled Wi-Fi access point, aimed at people counting in indoor environments. | Simulation/analytical — people modelled as dielectric cylindrical shells slightly thicker than the electromagnetic skin depth, with the scattered field computed numerically and turned into channel transfer functions and a range–Doppler map. | Wi-Fi Sensing — the problem is how mutual illumination between bodies distorts the sensing signal that people counting relies on. | Two-dimensional method of moments for electromagnetic scattering, accelerated with GMRES, adaptive cross approximation and a block-Jacobi preconditioner, followed by derivation of channel transfer functions and their combination into a range–Doppler map. | Ghost targets appear even in simple cases and could hinder people counting; when two people are aligned with the first blocking the line of sight to the second, the field transmitted through the first and reflected by the second is strong enough to detect the occluded person, and the corresponding attenuation is quantified. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; visible scope point is the two-dimensional body model. | **E**: Adequate — The claim is a modelling statement about how bodies interact electromagnetically, and the named design is a numerically solved scattering model whose outputs feed the same range–Doppler …; **T**: Not accessed — Reproducibility-relevant detail (shell parameters, solver tolerances, geometry, frequency) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Adequate — The reported outcomes are specific and checkable for a modelling claim: ghost-target behaviour, the detectability of a shadowed person, and a quantified attenuation for that case. | ABSTRACT_ONLY | DOI 10.1109/jcs54387.2022.9743514 |
| S2-216 | LiteHAR: Lightweight Human Activity Recognition from WIFI Signals with Random Convolution Kernels | Salehinejad, Hojjat; Valaee, Shahrokh | 2022 | IEEE International Conference on Acoustics Speech and Signal Processing | conference paper | Refereed (conference) | Human activity recognition from Wi-Fi CSI in indoor settings, with deployment targeted at devices of limited resources such as edge devices. | Testbed/experiment in the benchmark sense — evaluation on a public dataset, with complexity compared against deep-learning models. | Wi-Fi Sensing — the problem is that existing HAR models have high computational complexity, very large parameter counts and heavy resource requirements that exclude edge deployment. | Feature extraction with randomly initialised convolution kernels that are never trained, followed by a Ridge regression classifier with linear computational complexity. | High classification performance is reported on the public benchmark with much lower computational complexity than the complex deep models it is compared against; no values appear in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is a performance-complexity trade-off against deep models, and the named design evaluates the pipeline on a public benchmark with a complexity comparison, which fits that claim.; **T**: Not accessed — Reproducibility-relevant detail (kernel count and size, input formulation, regularisation, train/test split) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract …; **A**: Limited — High performance and low complexity both appear only as qualitative claims with no accuracy value, parameter count or runtime figure in the abstract, so the trade-off cannot be examined from the … | ABSTRACT_ONLY | DOI 10.1109/icassp43922.2022.9746803 |
| S2-217 | WiGRUNT: WiFi-Enabled Gesture Recognition Using Dual-Attention Network | Gu, Yu; Zhang, Xiang; Wang, Yantong; Wang, Meng; Yan, Huan; Ji, Yusheng; Liu, Zhi; Li, Jianhua; Dong, Mianxiong | 2022 | IEEE Transactions on Human-Machine Systems | journal article | Refereed (journal) | Wi-Fi sensing enabled gesture recognition, valued for remote sensing, non-line-of-sight coverage and privacy friendliness, evaluated on the open Widar3 dataset. | Testbed/experiment — evaluation on the Widar3 dataset with in-domain and cross-domain comparisons against published rivals. | Wi-Fi Sensing — the problem is that current approaches depend on domain-specific training because they do not know where or when to look in the CSI. | A spatial-temporal dual-attention mechanism over a deep residual network backbone that learns to weight domain-independent gesture features and exploit their sequential correlations for fine-grained recognition. | Reported to significantly outperform state-of-the-art rivals and to achieve the best reported performance both in-domain and cross-domain on Widar3; no accuracy values appear in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; visible scope point is a single public dataset. | **E**: Adequate — The claim is a cross-domain accuracy advantage over existing methods, and the named design evaluates both in-domain and cross-domain on the Widar3 benchmark against published rivals, which fits that …; **T**: Not accessed — Reproducibility-relevant detail (attention formulation, ResNet configuration, cross-domain split definition) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract …; **A**: Limited — The outperformance and best-ever claims are asserted without any accuracy value, baseline margin or uncertainty in the abstract, so neither claim can be checked from the inspected text. | ABSTRACT_ONLY | DOI 10.1109/thms.2022.3163189 |
| S2-219 | SHARP: Environment and Person Independent Activity Recognition With Commodity IEEE 802.11 Access Points | Meneghello, Francesca; Garlisi, Domenico; Fabbro, Nicolò Dal; Tinnirello, Ilenia; Rossi, Michele | 2022 | IEEE Transactions on Mobile Computing | journal article | Refereed (journal) | Human activity recognition with commercial IEEE 802.11 devices, where the activity must be discerned across different persons, time spans and environments. | Testbed/experiment — training in a single environment with a person performing seven activities, then testing on different setups that vary person, day and environment, with dataset and code released. | Wi-Fi Sensing — the problem is that environment-specific static objects contaminate CSI features and make activity recognition dependent on the training setting or subject. | Cleaning and processing of the channel frequency response phase to estimate the Doppler shift at a radio monitor, which isolates moving scatterers from static ones, combined with a neural-network learning algorithm and a public CFR dataset plus code release. | In the worst-case test scenario the approach averages above 95% accuracy while changing person, day and environment relative to training, which the authors read as validation that the extracted Doppler information carries subject- and environment-independent activity information. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; visible scope point is seven activities collected in a single training environment. | **E**: Adequate — The claim is subject- and environment-independent recognition, and the named design trains in one setting and tests across changed person, day and environment with the release of the underlying …; **T**: Not accessed — Reproducibility-relevant detail (phase sanitisation, Doppler estimation, network configuration) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Adequate — A quantified worst-case average accuracy is reported for the stress condition that the claim concerns, together with the number of activities and the training-set configuration, which supports the … | ABSTRACT_ONLY | DOI 10.1109/tmc.2022.3185681 |
| S2-221 | WiFi Sensing on the Edge: Signal Processing Techniques and Challenges for Real-World Systems | Hernandez, Steven M.; Bulut, Eyuphan | 2022 | IEEE Communications Surveys & Tutorials | journal article | Refereed (journal) | Ubiquitous WiFi sensing deployed on constrained edge devices (ESP32 IoT microcontrollers), aimed at operation outside the laboratory. | Mixed — an extensive survey of existing WiFi sensing literature whose techniques are then implemented and evaluated on real ESP32 hardware in real-world experiments. | Wi-Fi Sensing — the problem is whether the signal-processing techniques reported in the literature are applicable to online edge systems, and what remains to block deployment outside laboratories. | Extraction of common signal-processing techniques from the surveyed literature, a derived topology of components needed for a low-cost sensing system, an ESP32-based implementation, Tree-structured Parzen Estimator hyperparameter optimisation per method, and on-board measurement of computation time and sample throughput. | Prediction accuracy is reported with per-method optimised hyperparameters, and on-board computation time per method and sample throughput are measured, from which the authors argue that on-device inference enables online machine learning and hence ubiquitous deployment. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is that existing techniques can be operated online on constrained hardware, and the named design implements them on ESP32 devices with real-world experiments and on-board timing, which is …; **T**: Not accessed — Reproducibility-relevant detail (the component topology, per-method settings, hyperparameter search space) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names …; **A**: Adequate — The evaluation reports accuracy under hyperparameters tuned independently per method, and resource measurements taken on the target device, which are the two quantities the feasibility conclusion … | ABSTRACT_ONLY | DOI 10.1109/comst.2022.3209144 |
| S2-222 | Dual-Stream Contrastive Learning for Channel State Information Based Human Activity Recognition | Xu, Ke Hu; Wang, Jiangtao; Zhang, Le; Zhu, Hongyuan; Zheng, Dingchang | 2022 | IEEE Journal of Biomedical and Health Informatics | journal article | Refereed (journal) | Wi-Fi-based human activity recognition for health applications such as elderly monitoring, exercise supervision and rehabilitation, where labelled CSI is expensive for privacy and interpretability reasons. | Testbed/experiment — evaluation on three publicly available CSI datasets under linear-evaluation, semi-supervised and transfer-learning settings. | Wi-Fi Sensing — the problem is that supervised CSI models are data-hungry while labelled collection is constrained, and contrastive learning models designed for computer vision do not transfer reliably to CSI. | A dual-stream (channel and temporal) contrastive learning model operating on raw CSI in a self-supervised manner under a mutual-information constraint, with an analysis of the effect of different CSI transform functions. | The model performs favourably against challenging baselines in each of the three evaluation settings, and the transform-function study is used to verify that the learned features are highly discriminative. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is that self-supervised pretraining produces useful CSI representations without labels, and the named design tests exactly that through linear probing, semi-supervised and transfer settings …; **T**: Not accessed — Reproducibility-relevant detail (augmentation/transform set, encoder configuration, mutual-information estimator, pretraining schedule) lives in the method sections, which ABSTRACT_ONLY access does …; **A**: Limited — "Favourably against challenging baselines" is stated for each setting without any accuracy value, margin or uncertainty in the abstract, and the baselines are not named, so the comparison cannot be … | ABSTRACT_ONLY | DOI 10.1109/jbhi.2022.3219640 |
| S2-244 | A Deep Learning-Enhanced CSI-Based System for High-Precision Indoor Positioning | Li, Han; Yang, Qinghua; Wang, C.; Yuan, Zhipeng; Wang, Xiaolei | 2025 | IEEE Transactions on Instrumentation and Measurement | journal article | Refereed (journal) | Indoor positioning for IoT and smart-environment applications, implemented on low-cost embedded hardware and evaluated in multiple real-world indoor environments. | Testbed/experiment — deployment on embedded hardware with evaluation across several real indoor environments. | Wi-Fi Sensing — the problem is that multipath interference and device heterogeneity degrade positioning accuracy and robustness in practical deployment. | A CSI acquisition and processing framework with parallel multi-scale temporal convolutions for hierarchical features, deep residual blocks, a dual attention mechanism refining frequency and spatial features, and a lightweight weighted moving average module smoothing predictions. | Mean absolute error of around 0.7 m across the evaluated environments, reported as improved accuracy and robustness over existing methods while retaining computational efficiency for real-time deployment. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is metre-sub-scale positioning accuracy and real-time feasibility on cheap hardware, and the named design is embedded implementation tested in multiple real environments, which covers both …; **T**: Not accessed — Reproducibility-relevant detail (kernel scales, attention design, acquisition hardware, environment descriptions) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract …; **A**: Limited — An order-of-magnitude MAE is reported, but the compared existing methods are unnamed and no per-environment breakdown, runtime figure or uncertainty appears in the abstract, so accuracy, robustness … | ABSTRACT_ONLY | DOI 10.1109/tim.2025.3636629 |
| S2-245 | A Self-Supervised Masked Autoencoder Leveraging Temporal-Frequency Representation for CSI Localization | Liu, Yinong; Si, Haonan; Boateng, Gordon Owusu; Guo, Xiansheng; Qian, Bocheng; Ansari, Nirwan | 2026 | IEEE Transactions on Network Science and Engineering | journal article | Refereed (journal) | Indoor CSI-based localisation in real deployments where large amounts of unlabelled CSI are available and labelled data are few; evaluated on a public dataset and on real-world measurements. | Testbed/experiment — evaluation on a public dataset plus own real-world measurements, compared against state-of-the-art localisation methods. | Wi-Fi Sensing — the problem is that supervised CSI localisation learns direct label mappings, underuses the inherent temporal-frequency structure and ignores unlabelled data, which constrains accuracy and feasibility. | A self-supervised framework with stochastic channel augmentation and a temporal-frequency embedding module feeding a masked autoencoder that reconstructs CSI from incomplete input, followed by rapid adaptation to the target environment with few labelled samples. | Reported to significantly outperform state-of-the-art localisation methods in both accuracy and robustness on the public dataset and the real-world measurements; no error values appear in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is better accuracy and robustness with few labels, and the named design combines a public benchmark with own measurements and includes the few-shot adaptation phase, which fits that claim.; **T**: Not accessed — Reproducibility-relevant detail (augmentation family, masking ratio, embedding and encoder configuration, adaptation protocol) lives in the method sections, which ABSTRACT_ONLY access does not reach; …; **A**: Limited — Superiority in accuracy and robustness is asserted without any localisation error value, baseline margin, label budget or uncertainty in the abstract, so the claim cannot be sized from the inspected … | ABSTRACT_ONLY | DOI 10.1109/tnse.2026.3667788 |
| S2-247 | Dorf: Doppler Radiance Fields for Robust Human Activity Recognition Using WI-FI | Hasanzadeh, Navid; Valaee, Shahrokh | 2025 | IEEE International Workshop on Computational Advances in Multi-Sensor Adaptive Processing | conference paper | Refereed (conference) | Wi-Fi CSI-based human activity recognition intended for remote sensing deployments where the system must stay robust to environmental change and generalise to new users. | Testbed/experiment — evaluation of the proposed representation against reported baselines for generalisation accuracy. | Wi-Fi Sensing — the problem is that even Doppler-based CSI features still generalise insufficiently for practical deployment. | Reconstruction of an informative 3-D latent motion representation from one-dimensional Doppler velocity projections extracted from CSI, inspired by neural radiance fields, from which a uniform Doppler radiance field of the motion is constructed. | The approach is reported to noticeably enhance generalisation accuracy of Wi-Fi-based HAR, described as highlighting the potential of Doppler radiance fields; no accuracy values appear in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is improved generalisation accuracy from a new motion representation, and the named design evaluates generalisation with the representation in place, which fits a comparative representation …; **T**: Not accessed — Reproducibility-relevant detail (Doppler projection extraction, latent-field optimisation, classifier) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only …; **A**: Limited — The improvement is described only as noticeable with no accuracy value, comparison target or uncertainty in the abstract, so the size of the generalisation gain cannot be judged from the inspected … | ABSTRACT_ONLY | DOI 10.1109/camsap66162.2025.11423973 |
| S2-248 | MU-SHOT-Fi: Self-Supervised Multiuser Wi-Fi Sensing With Source-Free Unsupervised Domain Adaptation | Radwan, Ahmed Y.; Tabassum, Hina | 2026 | IEEE Internet of Things Journal | journal article | Refereed (journal) | Multi-user and single-user Wi-Fi CSI human activity recognition in deployments where labelled source data cannot be shared for privacy reasons and only unlabelled target CSI plus a pretrained model are available. | Testbed/experiment — evaluation of a source-free unsupervised domain adaptation framework across single- and multi-user scenarios; the abstract reports the protocol rather than the datasets used. | Wi-Fi Sensing — the problem is that deep models generalise poorly across environments, and that multi-user settings worsen it because overlapping activities entangle the CSI. | Permutation-invariant set prediction with Hungarian matching during source training, frozen-classifier backbone adaptation in the target domain, occupancy-weighted information maximisation to prevent collapse, and binary rotation prediction as spatial self-supervision exploiting the CSI frequency–time structure; a single-user variant replaces occupancy weighting with standard information maximisation. | The framework is presented with its adaptation mechanisms and a single-user specialisation; the abstract reports no accuracy values, forgetting measure or baseline margins. | Not accessed — the abstract declares no limitation and the evaluation discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Limited — The claim is that source-free adaptation works for multi-user sensing, but the accessed text describes the method and the setting without naming the datasets or the evaluation design that would …; **T**: Not accessed — Reproducibility-relevant detail (matching procedure, occupancy weighting formulation, rotation self-supervision settings, adaptation schedule) lives in the method sections, which ABSTRACT_ONLY access …; **A**: Limited — No outcome metric, baseline comparison or uncertainty is reported in the abstract, so the framework's effectiveness cannot be judged from the inspected text. | ABSTRACT_ONLY | DOI 10.1109/jiot.2026.3686090 |
| S2-249 | CIG-MAE: Cross-Modal Information-Guided Masked Autoencoder for Self-Supervised Wi-Fi Sensing | Liu, Gang; Hao, Yanling; Zou, Yixuan | 2026 | IEEE Internet of Things Journal | journal article | Refereed (journal) | Wi-Fi CSI human action recognition, motivated by the cost of manual annotation and the limited scale of public CSI datasets relative to vision corpora. | Testbed/experiment — experiments on three public CSI datasets, compared against state-of-the-art self-supervised methods and a fully supervised baseline. | Wi-Fi Sensing — the problem is that contrastive self-supervision relies on augmentations that conflict with the physical semantics of radio signals and needs large batches, so it suits CSI poorly. | A symmetric dual-stream masked autoencoder reconstructing both CSI amplitude and phase at a high masking ratio, with adaptive information-guided masking that allocates attention to high-information time–frequency regions and a Barlow Twins regulariser aligning cross-modal representations without negatives. | Reported to consistently outperform state-of-the-art self-supervised methods on three public datasets and to surpass a fully supervised baseline, with data efficiency, robustness and representation generalisation claimed as the supporting properties. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is superiority over self-supervised methods and parity-or-better versus a supervised baseline, and the named design evaluates on three public datasets against both, which fits the …; **T**: Not accessed — Reproducibility-relevant detail (masking-ratio schedule, dual-stream encoder sizes, Barlow Twins weighting, training regime) lives in the method sections, which ABSTRACT_ONLY access does not reach; …; **A**: Limited — Consistent outperformance and exceeding a supervised baseline are asserted with no accuracy value, margin or uncertainty in the abstract, so the comparison cannot be sized from the inspected text. | ABSTRACT_ONLY | DOI 10.1109/jiot.2026.3696504 |
| S2-250 | Doppler Radiance Field-Guided Antenna Selection for Improved Generalization in Multi-Antenna Wi-Fi-Based Human Activity Recognition | Hasanzadeh, Navid; Valaee, Shahrokh | 2026 | IEEE International Conference on Acoustics Speech and Signal Processing | conference paper | Refereed (conference) | Multi-antenna access-point Wi-Fi sensing for human activity recognition, tested on a small-scale hand-gesture dataset collected under challenging conditions. | Testbed/experiment — experiments on a challenging small-scale gesture dataset, comparing generalisation capability with and without the proposed antenna selection. | Wi-Fi Sensing — the problem is that asynchronous AP clocks and additive environmental and hardware noise leave both CSI and the Doppler velocity projections used by Doppler radiance fields contaminated, limiting generalisation. | A multi-antenna framework that suppresses noise and identifies the most informative antennas using Doppler-radiance-field fitting errors, which capture inconsistencies among Doppler velocity projections. | The DoRF-guided approach is reported to significantly improve generalisation capability on the gesture dataset; no accuracy values appear in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; a small-scale dataset is used. | **E**: Adequate — The claim is improved generalisation from antenna selection, and the named design evaluates generalisation on a gesture dataset with the selection applied, which fits the claim, though the abstract …; **T**: Not accessed — Reproducibility-relevant detail (DoRF fitting procedure, error thresholding, antenna set size, dataset protocol) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract …; **A**: Limited — The improvement is stated qualitatively with no accuracy value, baseline or uncertainty in the abstract, and the dataset is described only as small-scale, so the effect cannot be judged from the … | ABSTRACT_ONLY | DOI 10.1109/icassp55912.2026.11462336 |
| S2-251 | Parameter-Efficient Domain Adaptation for CSI Crowd-Counting via Self-Supervised Learning With Adapter Modules | Custance, Oliver; Khan, Saad; Parkinson, Simon; Sheng, Quan Z. | 2026 | IEEE Internet of Things Journal | journal article | Refereed (journal) | Device-free crowd counting with Wi-Fi CSI for privacy-preserving IoT occupancy applications, evaluated on a WiFlow dataset and the public WiAR benchmark. | Testbed/experiment — extensive validation on the authors' WiFlow dataset in a 10-shot scenario, on the WiAR public benchmark, and through ablations of the adapter design. | Wi-Fi Sensing — the problem is domain shift: counting models trained in one environment fail to generalise to another. | A two-stage framework around a CSI-ResNet-A backbone pretrained with self-supervised contrastive learning for domain-invariant representations, lightweight adapter modules for efficient fine-tuning, and a stateful counting machine that turns the event sequence into a stable occupancy estimate; a Generalisation Index (GI) is introduced to quantify robustness. | Final MAE of 0.44 in the 10-shot unsupervised setting where supervised baselines fail, a near-perfect Generalisation Index, 98.8% accuracy on WiAR, and adapter fine-tuning within 1% of full fine-tuning (98.84% versus 99.67%) while training 97.2% fewer parameters. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claims are cross-environment counting accuracy and parameter efficiency, and the named design covers both through a 10-shot unsupervised setting, a public benchmark and an ablation comparing …; **T**: Not accessed — Reproducibility-relevant detail (pretraining objective, adapter placement and size, counting-machine state logic, GI definition) lives in the method sections, which ABSTRACT_ONLY access does not …; **A**: Adequate — An error metric with its value, benchmark accuracy, the parameter-efficiency comparison with both numbers and the labelled-shot budget are all reported, which supports the stated conclusion at … | ABSTRACT_ONLY | DOI 10.1109/jiot.2026.3728259 |
| S2-252 | WiFi-MoE: Noise-Adaptive Mixture-of-Experts for Robust WiFi-Based Human Activity Recognition | Yang, Chenglong; Zhang, Mengjie; Tian, Hongxin; Gao, Fei; Song, Bin | 2025 | International Conference on Ubiquitous Communication (Ucom) | conference paper | Refereed (conference) | Non-intrusive Wi-Fi CSI human activity recognition in noisy real-world environments, evaluated on the NTU-Fi-HAR dataset. | Testbed/experiment — experiments on NTU-Fi-HAR under controlled noise levels, compared against baseline models. | Wi-Fi Sensing — the problem is that recognition accuracy deteriorates significantly in noisy environments. | A mixture-of-experts model with heterogeneous experts (a CNN for local spatial features, a BiLSTM for long-range temporal dependencies and a Transformer for global context), a noise-adaptive gating network that routes input by estimated noise condition, and sparse activation to limit computation. | 89% accuracy at a noise standard deviation of 10, surpassing baselines by more than 40%, with an average improvement of more than 20% across noise levels. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the evaluation is confined to one dataset with synthetic noise levels. | **E**: Adequate — The claim is robustness to noise, and the named design evaluates the model across controlled noise levels against baselines, which is the design that robustness claim requires.; **T**: Not accessed — Reproducibility-relevant detail (expert sizes, gating inputs, sparsity target, noise injection model) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only …; **A**: Adequate — Accuracy is reported at a stated noise level together with quantified margins over baselines (>40% at that level, >20% averaged), which supports the robustness conclusion at abstract granularity, … | ABSTRACT_ONLY | DOI 10.1109/ucom67224.2025.11336877 |
| S2-253 | Uncertainty Aware and Scalable Wi-Fi CSI Sensing With Large Language Models | Sun, Yujie; Wang, Xuyu; Cao, Guanqun; Mao, Shiwen | 2026 | IEEE/ACM Conference on Connected Health: Applications, Systems and Engineering Technologies | conference paper | Refereed (conference) | Wi-Fi CSI-based human activity and identity recognition, targeted at robust, scalable and interpretable sensing. | Testbed/experiment — experiments on multiple public CSI-based sensing datasets, compared with representative deep-learning baselines. | Wi-Fi Sensing — the problem is achieving high performance on CSI recognition tasks while obtaining calibrated confidence rather than bare predictions. | Functional data analysis to reconstruct and extract structured features from CSI sequences, feeding a lightweight LLM backbone with an uncertainty-aware mechanism, trained with a composite loss combining generative classification, contrastive learning and uncertainty-aware objectives. | Competitive recognition accuracy and meaningful confidence calibration are reported against representative deep-learning baselines on multiple public datasets; no accuracy or calibration values appear in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claims are competitive recognition accuracy and calibrated confidence, and the named design evaluates on multiple public CSI datasets against representative deep-learning baselines, which fits a …; **T**: Not accessed — Reproducibility-relevant detail (FDA basis construction, LLM backbone and adaptation, uncertainty mechanism, loss weights) lives in the method sections, which ABSTRACT_ONLY access does not reach; the …; **A**: Limited — Both outcomes are described only as competitive and meaningful with no accuracy value, calibration metric or uncertainty figure in the abstract, so the calibration claim in particular cannot be … | ABSTRACT_ONLY | DOI 10.1109/chase69719.2026.00037 |
| S2-255 | Multi-Station WiFi CSI Sensing Framework Robust to Station-wise Feature Missingness and Limited Labeled Data | Kayano, Keita; Nishio, Takayuki; Yoda, Daiki; Hirai, Yuta; Adachi, Tomoko | 2026 | arXiv (Cornell University) | preprint | Not refereed (preprint at accessed version) | Multi-station Wi-Fi CSI sensing deployments in which individual stations become unavailable for long, structured periods while labelled data remain scarce. | Testbed/experiment — experiments comparing missingness-invariant pretraining, station-wise augmentation and their combination. | Wi-Fi Sensing — the problem is that station-wise feature missingness is handled by resampling or reconstruction and label scarcity by augmentation or self-supervision, but the two are never addressed jointly. | Cross-modal self-supervised learning (CroSSL), originally designed for time-series sensory data, adapted to multi-station CSI to learn representations invariant to station-wise missingness from unlabelled data, plus station-wise masking augmentation (SMA) during downstream training to expose the model to realistic unavailability. | The reported finding is that neither missingness-invariant pretraining nor station-wise augmentation alone is sufficient and that their combination is essential for robust performance under station unavailability with limited labels; no values appear in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is a joint requirement — that both components are needed — and the named design evaluates each component alone as well as their combination, which is the comparison that claim requires.; **T**: Not accessed — Reproducibility-relevant detail (CroSSL adaptation, augmentation patterns, downstream protocol) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — The sufficiency finding is stated qualitatively with no accuracy value, missingness pattern or uncertainty in the abstract, so the size of the effect and the strength of the joint claim cannot be … | ABSTRACT_ONLY | DOI 10.48550/arxiv.2603.11858 |
| S2-257 | Privacy-Preserving Device Counting Using Wi-Fi Channel State Information and Deep Learning | Torkamandi, Pegah; Hasanzadeh, Navid; Ott, Jörg; Valaee, Shahrokh | 2025 | ACM International Conference on Modeling, Analysis and Simulation of Wireless and Mobile Systems (MSWiM) | conference paper | Refereed (conference) | Indoor and outdoor crowd-size estimation from probe request frames that Wi-Fi-enabled devices periodically transmit, under MAC address randomisation and with no camera or persistent tracking. | Testbed/experiment — evaluation in indoor and outdoor settings with varying device probing behaviour under static conditions, using packet-level voting and device-counting strategies. | Wi-Fi Sensing — the problem is that MAC randomisation, introduced to protect privacy, breaks the unique-device counting that probe-based crowd estimation relied on. | CSI features extracted from probe frames, a Siamese neural network learning a similarity function over packet pairs to group temporally co-occurring packets likely from the same device, and CSI-interpolating data augmentation to cope with the few packets available per randomised MAC. | The approach is reported to consistently achieve high counting accuracy while preserving MAC-level privacy and avoiding persistent tracking or behavioural profiling; the abstract quotes no numeric accuracy. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the evaluations are reported for static conditions. | **E**: Adequate — The claim is accurate device counting under randomisation without tracking, and the named design evaluates both indoor and outdoor settings with varying probing behaviour and privacy-preserving …; **T**: Not accessed — Reproducibility-relevant detail (CSI features, Siamese architecture, pairing rule, augmentation scheme, counting rule) lives in the method sections, which ABSTRACT_ONLY access does not reach; the …; **A**: Limited — Counting accuracy is described as consistently high with no value, ground-truth method or uncertainty in the abstract, so the claim cannot be sized and the privacy claim carries no re-identification … | ABSTRACT_ONLY | DOI 10.1109/mswim67937.2025.11308743 |
| S2-258 | Attention-Enhanced CNN Framework for WiFi CSI-based Cross-Domain Gait Recognition | Zuo, Yiping; Jiang, Shixu; Dai, Chen; Hu, Bintao; Cao, Haotong; Fan, Weibei; Ranaweera, Pasika Sashmal | 2025 | International Conference on Computer, Big Data and Artificial Intelligence (ICCBD+AI) | conference paper | Refereed (conference) | Contact-free gait-based authentication using commodity Wi-Fi CSI, in a corridor scenario and in more cluttered indoor environments. | Testbed/experiment — corridor and cluttered-environment experiments compared against several deep-learning baselines. | Wi-Fi Sensing — the problem is severe performance degradation of CSI gait authentication when the environment changes. | A preprocessing pipeline (bandpass filtering, wavelet denoising, conjugate multiplication, reconstruction independent component analysis) that separates gait signals, a subcarrier–frequency map reducing sensitivity to walking speed and starting phase, a CNN–Transformer backbone, and an asymmetric tri-training strategy combining labelled source and unlabelled target data. | Over 90% accuracy in the corridor scenario, with consistent outperformance of several deep-learning baselines in more cluttered environments. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is cross-domain gait recognition that survives environment change, and the named design evaluates in two environment types with semi-supervised target adaptation against named baseline …; **T**: Not accessed — Reproducibility-relevant detail (filter cut-offs, decomposition levels, map construction, tri-training schedule) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract …; **A**: Limited — One accuracy figure is given for the corridor scenario while the cluttered-environment result is only described as outperforming baselines, so the cross-domain component of the claim cannot be … | ABSTRACT_ONLY | DOI 10.1109/iccbdai66607.2025.11388599 |
| S2-262 | Robust Movement Detection via Wi-Fi Channel State Information: Real-World Long-Term Validation and Cross-Dataset Generalisation | Schmid, Lasse | 2026 | IEEE International Conference on Pervasive Computing and Communications Workshops (PerCom Workshops) | conference paper | Refereed (conference) | Passive human movement detection in a real-world smart building living space, monitored over roughly ten weeks (February to mid-April 2025) with roughly 200 million CSI samples synchronised to multiple environmental sensors. | Field/empirical — a long-term deployment in a real living space, with binary movement labels from a PIR motion sensor cross-checked fortnightly against a calendar, followed by external validation on the public WiMANS dataset. | Wi-Fi Sensing — the problem is that movement-detection evidence rests on short laboratory studies, leaving long-duration and cross-dataset behaviour unknown. | Classical (logistic regression, random forest) and recurrent deep models (LSTM, GRU) trained on five-second CSI windows, with oversampling and weighted loss for class imbalance, plus feature-importance analysis of motion-sensitive subcarriers and error analysis. | On the own dataset logistic regression reaches 78.4% accuracy (F1 82.2%) while random forest, LSTM and GRU reach at least 99.9% (F1 above 99.9%); on WiMANS (11,286 samples, 30 subcarriers) logistic regression falls to 59.8% (F1 57.3%) while the ensemble and deep models keep at least 99.8% precision, with GRU leading at 99.93% accuracy. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; visible scope point is a single living space with PIR-derived labels. | **E**: Adequate — The claim is that detection holds over long duration and across datasets, and the named design supplies both: a roughly ten-week deployment with sensor ground truth and an external public-dataset …; **T**: Not accessed — Reproducibility-relevant detail (device placement, window construction, imbalance handling, model settings) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names …; **A**: Adequate — Per-model accuracy and F1 are reported separately for the own dataset and the external one, including the weak classical-model result, alongside a feature-importance and error analysis, which is … | ABSTRACT_ONLY | DOI 10.1109/percomworkshops68308.2026.11585447 |
| S2-263 | MoCoNet: Motion-Aware Convolution for Wi-Fi-Based Multi-User Activity Recognition | Pham, Minh Tuan; H., Phuoc Nguyen T. | 2026 | IEEE Communications Letters | journal article | Refereed (journal) | Multi-user Wi-Fi CSI human activity recognition on the WiMANS benchmark, including the 5 GHz leave-one-environment-out protocol. | Testbed/experiment — experiments on WiMANS under standard environment-band evaluations and the 5 GHz leave-one-environment-out setting, compared against representative baselines. | Wi-Fi Sensing — the problem is that received CSI mixes overlapping motion-induced variations from several users, which complicates per-user activity inference. | A motion-aware convolution framework with signal-guided local aggregation: compact motion cues extracted from CSI phase modulate convolution along temporal, subcarrier and joint directions so that coherent local patterns within mixed multi-user observations are emphasised. | 89.56% average accuracy under the standard environment-band evaluations, consistently outperforming representative baselines across those settings, and the highest average accuracy of 73.17% under the 5 GHz leave-one-environment-out evaluation. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is a multi-user accuracy advantage including under environment change, and the named design reports both the standard environment-band protocol and the leave-one-environment-out protocol …; **T**: Not accessed — Reproducibility-relevant detail (motion-cue extraction, modulation scheme, network configuration) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Adequate — Two protocol-wise accuracies are quantified (89.56% and 73.17%) with the comparison populations stated, and the cross-environment drop is reported openly, which supports the conclusion at abstract … | ABSTRACT_ONLY | DOI 10.1109/lcomm.2026.3715770 |
| S2-265 | WiFuse: An Attention Mechanism for Human Activity Recognition using Fused CSI Amplitude and Delay-Doppler Channel Features | Fernandes, Alison M.; Monego, Hermes Irineu Del; Chang, Bruno S.; Munaretto, Anelise; Fontes, Hélder; Campos, Rui | 2026 | arXiv (Cornell University) | preprint | Not refereed (preprint at accessed version) | Wi-Fi CSI human activity recognition in indoor environments with reflective surfaces, hardware offsets and other physical impairments, evaluated on two public datasets across four environments. | Testbed/experiment — extensive experiments on two public datasets including state-of-the-art comparisons, alternative hybrid architectures, ablations, and cross-dataset and domain-adaptation evaluations. | Wi-Fi Sensing — the problem is that environmental characteristics and hardware impairments introduce errors that markedly reduce recognition accuracy. | A dual-stream framework pairing denoised time-domain amplitude with 2D-FFT-derived delay–Doppler representations computed from sanitised channel phase, fused into a ResNet–TCN hybrid augmented with channel and spatio-temporal attention, trained with a decoupled two-stage transfer-learning strategy. | Overall accuracy up to 95.28% across the four environments, supported by comparisons against state-of-the-art methods and alternative hybrids, ablations and cross-dataset/domain-adaptation evaluations. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is accuracy and robustness gains from fusing amplitude with delay–Doppler motion representations, and the named design includes ablations plus cross-dataset and domain-adaptation …; **T**: Not accessed — Reproducibility-relevant detail (denoising parameters, 2D-FFT configuration, attention and TCN design, transfer schedule) lives in the method sections, which ABSTRACT_ONLY access does not reach; the …; **A**: Adequate — An accuracy figure across the four environments is reported together with the comparison and ablation programme that would support it, which is proportionate at abstract granularity, though … | ABSTRACT_ONLY | DOI 10.48550/arxiv.2608.00642 |
| S2-266 | Path to Diversity: A Primer on ISAC-izing Commodity Wi-Fi for Practical Deployments | Wang, H.; Li, Xin; He, Yinghui; Hu, Jingzhi; Xu, Mingming; Chen, Zhe; Xiao, Fu; Luo, Jun | 2026 | IEEE Communications Surveys & Tutorials | journal article | Refereed (journal) | Commodity Wi-Fi as an ISAC platform in next-generation networks, with the physical resources that higher bands, wider bandwidths and larger antenna arrays unlock. | Tutorial — a bottom-up exposition of physical-layer sensing gains, offered as a corrective to surveys that treat the physical layer as an opaque abstraction. | Wi-Fi Sensing — the problem is that prevailing reviews adopt a top-down application or deep-learning view and give no technical guidance on the physical barriers that constrain sensing performance. | A framework organised around four orthogonal diversity dimensions — temporal diversity for synchronisation and absolute ranging, frequency diversity for range resolution, link diversity through distributed topologies and digital feedback for ubiquitous observability, and spatial diversity through multi-antenna architectures. | The contribution is the physical-layer diversity framework and the sensing gains it attributes to each Wi-Fi advancement; as a tutorial it makes no empirical performance claim requiring measured metrics. | Not accessed — the abstract declares no limitation and the closing discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is an expository one — that physical-layer diversity organises the sensing gains of Wi-Fi evolution — and the named design is a bottom-up analysis along four definitions, which is the mode …; **T**: Not accessed — Detail of how the four dimensions are populated and compared sits in the body, which ABSTRACT_ONLY access does not reach; the abstract names only the organising framework, so no transparency judgment …; **A**: Adequate — For a tutorial the assessment vehicle is the analytical decomposition of sensing gains plus the stated technical guidance on physical barriers, both of which the abstract reports, so claim and … | ABSTRACT_ONLY | DOI 10.1109/comst.2026.3720687 |
| S2-267 | Physics-Informed WiFi Sensing for Robust 3D Human Pose Estimation in Mobile and Cross-Environment Settings | Huang, Kaixuan; Chen, Yuanbo; Pan, Guangjin; Mu, Shiyi; Yu, Tao; Zheng, Guhan; Zhang, Shunqing | 2026 | arXiv (Cornell University) | preprint | Not refereed (preprint at accessed version) | Device-free 3D human pose estimation with commodity Wi-Fi in mobile and cross-environment settings, evaluated on the Person-in-WiFi-3D and MM-Fi public benchmarks plus real deployments in diverse indoor environments. | Mixed — public-benchmark evaluation plus real-world deployments across different indoor environments. | Wi-Fi Sensing — the problem is severe degradation when a pose model trained in one environment is deployed in another, caused by multipath propagation and signal-domain shift. | Explicit modelling of wireless propagation characteristics with multipath-aware attention for environment-dependent signal variation, and a disentangled representation learning scheme that separates pose-related features from environment-specific factors to enable adaptation without extensive retraining. | The framework is reported to significantly improve robustness and generalisation over state-of-the-art methods, particularly in cross-environment scenarios; no metric values appear in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is cross-environment robustness, and the named design evaluates on two public benchmarks and on own deployments across different environments, which supplies the cross-environment condition …; **T**: Not accessed — Reproducibility-relevant detail (propagation model form, attention design, disentanglement objective, adaptation protocol) lives in the method sections, which ABSTRACT_ONLY access does not reach; the …; **A**: Limited — Improvement over state-of-the-art is asserted without any pose-error metric value, baseline margin or uncertainty in the abstract, so the size of the cross-environment gain cannot be judged from the … | ABSTRACT_ONLY | DOI 10.48550/arxiv.2608.23995 |
| S2-291 | WiRD-Gest: Gesture Recognition In The Real World Using Range-Doppler Wi-Fi Sensing on COTS Hardware | Sanson, Jessica B.; Shah, Rahul C.; Zhu, Yazhou; Rosales, Rafael; Frascolla, Valerio | 2026 | IEEE International Conference on Communications workshops | conference paper | Refereed (conference) | Gesture recognition with a single unmodified Wi-Fi transceiver on a commercial off-the-shelf laptop, evaluated in crowded unseen public spaces with dynamic interference and additional moving targets after training on controlled-environment data only. | Testbed/experiment — a monostatic full-duplex sensing pipeline benchmarked across deep-learning gesture models, with testing in unseen public spaces. | Wi-Fi Sensing — the problem is environmental sensitivity and device placement, which break prior gesture-recognition deployments outside controlled settings. | Monostatic full-duplex range–Doppler extraction from one COTS transceiver, used as the input representation for a benchmark of deep-learning gesture classifiers, with the benchmark and dataset released open source. | Excellent performance is reported in crowded unseen public spaces with interference and moving targets while trained only on controlled data, with only minor degradation where prior approaches typically fail; no accuracy values appear in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is out-of-domain robustness of a single-transceiver range–Doppler pipeline, and the named design trains only on controlled data and tests in crowded unseen public spaces, which is precisely …; **T**: Not accessed — Reproducibility-relevant detail (full-duplex pipeline stages, range–Doppler parameters, model set) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — Performance is described only as excellent with minor degradation, and no accuracy value, comparison baseline or degradation magnitude appears in the abstract, so the robustness claim cannot be sized … | ABSTRACT_ONLY | DOI 10.1109/iccworkshops63917.2026.11586719 |
| S2-293 | Hybrid-DP Diffusion for Privacy-Preserving Wi-Fi CSI Sensing and Biometric Template Generation | Hu, Bin; Lu, Chang; Kwak, Daehan; Lei, Jiaxin; Xu, Meng; You, Junyong; Feng, Yunhe | 2026 | IEEE Sensors Journal | journal article | Refereed (journal) | Sharing and training on Wi-Fi CSI for device-free activity recognition and RF sensing, where CSI can leak user- and environment-specific attributes such as identity and physical characteristics. | Testbed/experiment — evaluation on UT-HAR and Widar 3.0 with MLP and UNet backbones under matched privacy budgets, including membership-inference probing. | Wi-Fi Sensing — the problem is that prior differentially private generative models lose too much fidelity when CSI must be made shareable. | Selective differential privacy: non-private diffusion pretraining combined with DP-SGD applied only to identity-sensitive components, evaluated on two backbones at matched privacy budgets. | UNet-based diffusion gives better generative fidelity (lower FID, higher SSIM) and more stable optimisation than MLP under the same privacy constraints; compared with full-DP training, Hybrid-DP yields fewer artefacts while keeping formal differential privacy and stable convergence, and membership-inference attacks remain close to random guessing. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim spans fidelity, formal privacy and leakage resistance, and the named design evaluates all three through matched-budget comparisons and a membership-inference probe, which is what a …; **T**: Not accessed — Reproducibility-relevant detail (which components are treated as identity-sensitive, noise calibration, pretraining schedule) lives in the method sections, which ABSTRACT_ONLY access does not reach; …; **A**: Adequate — Two named fidelity metrics, a matched-budget comparison across two backbones and against full-DP training, plus a leakage probe result are reported, which supports the conclusion at abstract … | ABSTRACT_ONLY | DOI 10.1109/jsen.2026.3690368 |
| S2-294 | Physics-Guided Attention in a Lightweight TCN for Efficient WiFi CSI-Based Human Activity Recognition | Ranasingha, Chinthaka; Fernando, Tharindu; Sridharan, Sridha; Fookes, Clinton; Gammulle, Harshala | 2026 | arXiv (Cornell University) | preprint | Not refereed (preprint at accessed version) | Wi-Fi CSI human action recognition, motivated by non-contact, low-cost and privacy-preserving sensing; evaluated on multiple benchmark datasets. | Testbed/experiment — extensive experiments on multiple benchmark datasets compared against deeper baselines. | Wi-Fi Sensing — the problem is that learning-based approaches rely on deep, computationally intensive architectures to capture motion dynamics implicitly, raising complexity and cutting efficiency. | A compact temporal convolutional network with motion-aware inductive biases: a Doppler-energy-guided temporal attention mechanism emphasising motion-salient segments and a variance-driven channel attention module weighting informative subcarriers by temporal motion statistics. | Superior performance relative to deeper baselines is reported together with a significantly reduced parameter count and computational cost; no numeric values appear in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is an accuracy-versus-cost advantage over deeper architectures, and the named design compares against those baselines on multiple benchmark datasets while reporting parameter and compute …; **T**: Not accessed — Reproducibility-relevant detail (attention formulations, TCN depth and width, input preprocessing) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — Superior performance and reduced cost are both asserted without an accuracy value, parameter count or uncertainty in the abstract, so the trade-off cannot be examined from the inspected text. | ABSTRACT_ONLY | DOI 10.48550/arxiv.2606.01834 |
| S2-297 | Wi-CSNet: A Spatio-Temporal Model for CSI-Based Human Activity Recognition | Gao, Zhongjian; Zhang, Ruige; Cai, Yuwei; Zheng, Lianhui; Yang, Han; Li, Yao | 2026 | Future Internet | journal article | Refereed (journal) | Wi-Fi CSI human activity recognition in complex environments, evaluated on the HHI, UT-HAR and NTU-HAR datasets. | Testbed/experiment — extensive experiments across three benchmark datasets. | Wi-Fi Sensing — the problem is environmental noise, long-range temporal dependencies and the anisotropic structure of CSI tensors, which generic architectures handle poorly. | Discrete wavelet transform preprocessing that compresses temporal signals while preserving motion trends, asymmetric-stride convolutions that balance feature scales across heterogeneous CSI dimensions, and a cross-scanning state-space duality block derived from Mamba2 with a very small parameter overhead. | Accuracies of 97.81% on HHI, 99.92% on UT-HAR and 100% on NTU-HAR, with the CS-SSD module adding only 0.63% parameter overhead. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is accuracy plus low parameter overhead, and the named design reports results on three public datasets with the module's parameter cost stated, which fits the claim.; **T**: Not accessed — Reproducibility-relevant detail (wavelet choice and levels, stride schedule, SSM configuration) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — Three near-ceiling accuracies are reported without baseline values, margins or uncertainty in the abstract, and the robustness wording is not backed by a cross-environment protocol, so the … | ABSTRACT_ONLY | DOI 10.3390/fi18080417 |
| S2-298 | A transformer-based framework for device-free human activity recognition using Wi-Fi CSI | Santos, Allan Costa Nascimento dos; Soares, Pamella; Galdino, Iandra; Ramos, Taiane Coelho; Albuquerque, Célio V. N.; Guerra, Raphael Pereira de Oliveira; Fernandes, Natalia Castro; Muchaluat-Saade, Débora C.; Ghinea, Gheorghiță | 2026 | Annals of Telecommunications | journal article | Refereed (journal) | Device-free human activity recognition for ambient assisted living, particularly monitoring elderly people and patients with chronic conditions, where wearables and cameras fail on compliance and privacy. | Testbed/experiment — validation on a comprehensive dataset collected from 86 volunteers. | Wi-Fi Sensing — the problem is that wearable- and camera-based monitoring is rejected by users, so activity must be inferred from Wi-Fi CSI without their cooperation. | A transformer-based architecture designed to capture long-range temporal dependencies in CSI, released with a code repository. | The framework is reported to be validated on the 86-volunteer dataset, presented as supporting generalisation across diverse motion patterns; the abstract reports no accuracy value or comparison. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is generalisation across diverse human motion patterns, and the named design is validation on a dataset from 86 volunteers, whose size is the relevant property for a generalisation claim of …; **T**: Not accessed — Reproducibility-relevant detail (tokenisation, transformer depth, pretraining, protocol) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Limited — The accessible text reports validation and a cohort size but no accuracy, baseline or uncertainty, and the abstract text is partly garbled in the retrieved form, so the performance claim cannot be … | ABSTRACT_ONLY | DOI 10.1007/s12243-026-01207-3 |
| S2-299 | Low-Data Cross-Environment Transfer Learning for Wi-Fi CSI-Based Human Activity Recognition: An Inductive Bias Perspective | Rantelinggi, Parma Hadi; Bouazizi, Mondher; Ohtsuki, Tomoaki Otsuki | 2026 | IEEE Access | journal article | Refereed (journal) | Cross-environment Wi-Fi CSI human activity recognition where only limited labelled target data exist, evaluated on the MultiEnv dataset under single- and multi-source transfer and validated on Widar 3.0. | Testbed/experiment — MultiEnv transfer experiments at four target supervision ratios (5%, 10%, 20%, 40%), additional validation on Widar 3.0, and a configuration analysis of the Transformer option. | Wi-Fi Sensing — the problem is substantial degradation when a model trained in one environment is transferred to another with only a small labelled target set. | A cross-environment transfer framework combining CSI preprocessing, adaptive amplitude–phase fusion via a TinyGate module, an R(2+1)D backbone, and two temporal modelling choices (Bi-LSTM and Transformer), with a Transformer depth/warm-up/regularisation analysis. | Bi-LSTM generally achieves higher target accuracy, smaller source–target gaps and more consistent adaptation than the Transformer under the evaluated low-data settings, while the Transformer needs more careful architectural and training choices. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is a comparative statement about two temporal modelling choices under low-data transfer, and the named design sweeps four supervision ratios in two source settings plus an independent …; **T**: Not accessed — Reproducibility-relevant detail (TinyGate formulation, backbone configuration, preprocessing chain, training schedule) lives in the method sections, which ABSTRACT_ONLY access does not reach; the …; **A**: Adequate — The comparison is reported on three stated axes (target accuracy, source–target gap, adaptation consistency) across a supervision sweep and a second dataset, which is the assessment content the … | ABSTRACT_ONLY | DOI 10.1109/access.2026.3724418 |
| S2-300 | Research on Cross-Domain Gesture Recognition Method Based on WiFi CSI and Deep Learning | 于慧潇; Ma, Yunfei | 2026 | International Conference on Computer Information Science and Application Technology (CISAT) | conference paper | Refereed (conference) | Wi-Fi CSI cross-domain gesture recognition over single-transceiver links, trained in a meeting room and a corridor and tested in an office. | Testbed/experiment — cross-environment experiments in which the model is trained in two environments and tested in a different one. | Wi-Fi Sensing — the problem is feature-distribution shift, poor generalisation and overfitting of gesture models across domains, aggravated by the constraints of single-transceiver links. | Progressive time-domain preprocessing with empirical mode decomposition and kurtosis-based adaptive filtering, variance-based subcarrier selection, mapping of 1D CSI amplitude sequences into 2D recurrence plots, and an EfficientNetB0 backbone with a spatial-channel feature modulator cascaded into a domain adversarial network with gradient reversal. | The method is reported to achieve high recognition performance in the specified cross-environment experiment; the abstract gives no accuracy value or baseline margin in the accessed text. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is a cross-domain recognition advantage, and the named design trains on two environments and tests on a third with adversarial domain alignment, which is the design that claim requires.; **T**: Not accessed — Reproducibility-relevant detail (EMD parameters, kurtosis threshold, recurrence-plot construction, DANN schedule) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract …; **A**: Limited — The cross-environment outcome is asserted with no accuracy value, baseline or uncertainty in the abstract, so the size of the cross-domain gain cannot be judged from the inspected text. | ABSTRACT_ONLY | DOI 10.1109/cisat71030.2026.11682587 |
| S2-302 | Analytical Study on Raw CSI for Posture-Based Wi-Fi Sensing: Insights for Efficient Machine Learning Classifiers | Iranmanesh, Saeid; Ayub, Ayesha; Sani, Meisam Sharifi; Khanmohammadi, Fatemeh; Raad, Raad | 2026 | IEEE Access | journal article | Refereed (journal) | Device-free posture recognition (sitting versus standing) from raw Wi-Fi CSI in a controlled anechoic chamber, with two receivers over 114 subcarriers at 28 spatial coordinates for one subject. | Mixed — an analytical framework for multipath geometry, phase discriminability and preprocessing transforms, combined with a systematic empirical comparison of seven preprocessing methods across all 28 coordinates and evaluation of three feature representations. | Wi-Fi Sensing — the problem is that classifiers are optimised directly on CSI without first establishing which raw signal components and spatial factors are intrinsically discriminative. | A discriminability analysis with a defined mean-offset metric, spatial heatmaps of mean phase per posture class, and comparison of seven preprocessing methods plus three feature representations under 10-fold stratified and leave-one-out style protocols, with the assumption level of each result stated explicitly. | The paper states the conditional status of its findings — the phase-dominance result holds for a dominant-path channel, the spatial result is a property of the discriminability metric rather than classifier error, and the position/posture decomposition is a modelling interpretation — and reports the preprocessing comparison and heatmap analysis in those terms. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; visible scope point is one subject in an anechoic chamber. | **E**: Adequate — The claims are analytical and conditional-by-construction, and the named design combines a stated framework with a controlled chamber dataset across 28 coordinates and a systematic preprocessing …; **T**: Not accessed — Reproducibility-relevant detail (metric definition, transform parameters, classifier settings, evaluation protocol) lives in the method sections, which ABSTRACT_ONLY access does not reach; the …; **A**: Adequate — The authors report the assumption level of each result, distinguishing metric properties from classifier error and labelling the decomposition as interpretation, which is the disclosure a … | ABSTRACT_ONLY | DOI 10.1109/access.2026.3738941 |
| S2-304 | Human Trajectory Tracking with Wi-Fi Integrating Machine Learning and Radio Feature Extraction | Kagawa, Akira; Yomo, Hiroyuki; 近藤, 良久; Takushima, Hiroki; Kumar, Aiswariya Manoj; Yamaga, Daichi; Beppu, Fumika; Hori, Takayuki | 2026 | IEEE International Symposium on Personal, Indoor and Mobile Radio Communications (PIMRC) | conference paper | Refereed (conference) | Passive indoor human trajectory tracking from CSI of a single Wi-Fi link, with attention to behaviour in environments other than the training one. | Testbed/experiment — experiments comparing the integrated approach against the conventional ML and signal-processing approaches, including application to environments different from training. | Wi-Fi Sensing — the problem is the trade-off between ML approaches that are accurate in their training environment but generalise badly, and signal-processing approaches that extract angle of arrival, time of flight and Doppler shift but struggle to obtain them stably from weak body reflections. | An integrated approach that feeds both raw CSI and signal-processing-derived radio features into a Transformer-based model, so that geometrically grounded features offset the environment dependence of pure learning. | The Transformer-based integrated approach is reported to maintain high estimation accuracy even when applied to environments different from the training one; no error values appear in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is preserved accuracy across environments relative to the pure-ML and pure-signal-processing alternatives, and the named design compares the integrated approach in that cross-environment …; **T**: Not accessed — Reproducibility-relevant detail (feature extraction chain, Transformer configuration, link geometry) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only …; **A**: Limited — Accuracy is described as high without any error value, baseline comparison or uncertainty in the abstract, so the claimed generalisation advantage cannot be sized from the inspected text. | ABSTRACT_ONLY | DOI 10.1109/pimrc69400.2026.11711942 |
| S2-305 | Toward an Explainable Machine Learning Method for Wi-Fi CSI-Based Human Activity Recognition | Poce, Sara; Varriano, Giulia; Carissimo, Chiara; Cerro, Gianni; Mercaldo, Francesco; Santone, Antonella | 2026 | IEEE Access | journal article | Refereed (journal) | Device-free human activity recognition over six activities (walking, running, boxing, falling, arm rotation, floor cleaning) using the public NTU-Fi-HAR dataset, motivated by the intrusiveness and dedicated hardware of vision and wearable sensing. | Testbed/experiment — CSI signals converted to images and processed with machine-learning filters and classifiers, with several feature-extraction filters, models and hyperparameter configurations evaluated. | Wi-Fi Sensing — the problem is that CSI classifiers are opaque, so their decisions are hard to justify even when accuracy is acceptable. | Image-based representation of CSI with a comparison of feature-extraction filters and classifiers, an occlusion-based explainability analysis identifying image regions relevant to model decisions, and a hierarchical majority-rule post-processing algorithm refining output probabilities. | Best baseline performance is a test per-packet accuracy of 0.73 with the ColorLayout filter and Random Forest, the occlusion analysis indicates the JpegCoefficient filter gives a better performance–interpretability trade-off, and two optimisation strategies are evaluated for the post-processing rule. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claims are a baseline accuracy and an interpretability comparison, and the named design evaluates multiple filters and classifiers on a public dataset with an occlusion-based explanation …; **T**: Not accessed — Reproducibility-relevant detail (image conversion parameters, filter settings, classifier configurations, post-processing rule) lives in the method sections, which ABSTRACT_ONLY access does not …; **A**: Adequate — A concrete accuracy figure with the specific filter and classifier named is reported, and the interpretability conclusion is tied to a stated analysis method, which is proportionate at abstract … | ABSTRACT_ONLY | DOI 10.1109/access.2026.3748318 |
| S2-326 | A Multitask 1D Convolutional Neural Network for Joint Occupancy, Movement, and Heart Rate Extraction via Wi-Fi Channel State Information | Chaudhari, Saurav; Pise, K. G.; Fukate, Dinesh; Gawande, Shantanu P. | 2026 | Preprints.org | preprint | Not refereed (preprint at accessed version) | Joint indoor occupancy classification, physical-movement detection and resting heart-rate estimation from Wi-Fi CSI, using a synthetic dataset of 17.28 million samples at 200 Hz across 15 subcarriers. | Simulation — the study is conducted on a synthetic CSI dataset, with ablation studies over the preprocessing stages and the multitask architecture. | Wi-Fi Sensing — the problem is separating macroscopic body movement from micro-Doppler vital signs in the same CSI stream. | A multitask 1D CNN over CSI amplitude and phase, with linear phase detrending, PCA for spatial-diversity extraction and a third-order Butterworth bandpass isolating 0.1–10.0 Hz, trained jointly so that shared representation learning regularises the regression head. | Occupancy classification accuracy of 98.2% and resting heart-rate MAE of 1.45 BPM, with ablations confirming the preprocessing mechanisms and the multitask architecture, and the shared representation reported to help the regression head isolate micro-vital components. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; visible scope point is that the evaluation rests on a synthetic dataset. | **E**: Limited — The reported accuracy and BPM error are attributed to a synthetic dataset, so the fit between the evaluation basis and a claim about real CSI streams cannot be judged from the accessed text, and no …; **T**: Not accessed — Reproducibility-relevant detail (synthetic data generator, CNN configuration, PCA component count, ablation design) lives in the method sections, which ABSTRACT_ONLY access does not reach; the …; **A**: Adequate — Both task metrics are quantified, the preprocessing and architecture are ablated, and the sample count and sampling configuration are stated, which is proportionate at abstract granularity. | ABSTRACT_ONLY | DOI 10.20944/preprints202604.0624.v1 |
| S2-327 | Layout Robust Zero Shot Learning for Human Activity Recognition Using Wi-Fi Sensing in Unseen Environments | Koo, Rod; Mishra, Deepak; Gharakheili, Hassan Habibi; Seneviratne, Aruna | 2026 | IEEE International Conference on Acoustics Speech and Signal Processing | conference paper | Refereed (conference) | Device-free activity recognition where furniture layouts change between training and deployment, using amplitude-only CSI captured with the Nexmon toolchain on Raspberry Pi hardware and evaluated for real-time edge constraints. | Testbed/experiment — a strict five-fold leave-one-layout-out protocol with shared preprocessing and fixed budgets, compared against a named benchmark under identical conditions. | Wi-Fi Sensing — the problem is that recognition collapses when furniture layout changes, leaving zero-shot cross-layout robustness unresolved. | A compact two-path convolutional encoder with attention-based temporal pooling and no self-attention inside the sequence block, targeted at both edge efficiency and layout invariance. | 87.9% accuracy and 87.8% macro-F1 against 69.2% and 67.6% for the PACSI benchmark under identical conditions, absolute gains of +18.7 accuracy and +20.2 macro-F1, at about 1.07 M parameters and 0.0645 GFLOPs per 1 s window with ~21.5 ms inference on a Raspberry Pi 4 CPU. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is zero-shot robustness to unseen layouts at edge cost, and the named design uses leave-one-layout-out across five folds with model cost and latency measured on the target device, which …; **T**: Not accessed — Reproducibility-relevant detail (path configuration, pooling scheme, preprocessing steps, per-fold budgets) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names …; **A**: Adequate — Accuracy and macro-F1 are both given against a named benchmark under identical conditions, with the absolute deltas, parameter count, compute per window and measured inference latency stated. | ABSTRACT_ONLY | DOI 10.1109/icassp55912.2026.11464773 |
| S2-328 | Real-Time Thermal Anomaly Detection Via Commodity WiFi Sensing For Autonomous IoT Systems | Li, Junye; Mishra, Deepak; Seneviratne, Aruna | 2026 | IEEE International Conference on Acoustics Speech and Signal Processing | conference paper | Refereed (conference) | Hazard monitoring for autonomous IoT systems, where ambient temperature is sensed contact-free on low-cost power-efficient IoT devices (Raspberry Pi 4B) with alerts raised to responders when temperature is abnormal. | Testbed/experiment — a real-time online implementation using ultra-low-power Wi-Fi transmitters and pre-trained regression on edge devices, with measured online temperature-sensing performance. | Wi-Fi Sensing — the problem is that thermal probes, smoke sensors and cameras are expensive with limited coverage, and prior Wi-Fi temperature sensing was demonstrated only offline, blocking commercialisation. | A pre-trained regression model predicting ambient temperature from filtered CSI amplitudes, run as real-time edge computation on Raspberry Pi 4B devices with an alert path to a responder team. | Real-time online temperature-sensing performance with a mean absolute error of 0.878 °C, with the framework raising an alert when abnormal temperature is detected. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is a working real-time thermal-anomaly monitor on commodity IoT hardware, and the named design is an implemented online system with a measured error, which is the design such a deployment …; **T**: Not accessed — Reproducibility-relevant detail (filter design, regressor configuration, transmitter power settings, alert thresholds) lives in the method sections, which ABSTRACT_ONLY access does not reach; the …; **A**: Limited — One MAE figure is reported, with no comparison baseline, temperature range or false-alert characterisation for the anomaly-detection function that the system's purpose depends on. | ABSTRACT_ONLY | DOI 10.1109/icassp55912.2026.11462343 |
| S2-329 | Poster Abstract: Privacy-Generalisation Trade-Offs in Federated Learning for Cross-Room Wi-Fi Sensing | Koo, Rod; Gosman, Thomas; Mishra, Deepak; Batista, Gustavo; Gharakheili, Hassan Habibi; Seneviratne, Aruna | 2026 | ACM/IEEE International Conference on Embedded Artificial Intelligence and Sensing Systems - Posters and Demos (SenSys-Adjunct) | conference paper | Refereed (conference) | Cross-room device-free activity recognition in privacy-sensitive settings such as hospitals and smart buildings, where raw CSI cannot be shared and models must transfer to unseen rooms; evaluated on the multi-room SHARP benchmark. | Testbed/experiment — a federated setup on SHARP comparing aggregation strategies, with non-federated generalisation baselines for context and resource measurements incorporated into NVFLARE simulations. | Wi-Fi Sensing — the problem is that standard federated aggregation struggles with non-identical CSI distributions driven by propagation physics, so cross-room accuracy degrades sharply. | Server-side adaptive aggregation (FedOpt-Adam in place of FedAvg) without modifying client models or sensing pipelines, plus memory and communication-cost measurement on Raspberry Pi 4-class hardware. | Unseen-room accuracy improves to 71.11%, a +7.49% gain over FedAvg and within 2.34% of centralised training, while preserving data locality; the poster reports this as narrowing the cross-room generalisation gap. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; as a poster abstract the reported results are correspondingly narrow in scope. | **E**: Adequate — The claim is bounded — that server-side aggregation narrows the cross-room gap without touching clients — and the named design varies only the aggregation rule on a shared benchmark with centralised …; **T**: Not accessed — Reproducibility-relevant detail (client count, rounds, optimiser settings, simulation parameters) lives in the body, which ABSTRACT_ONLY access does not reach; the abstract names only the aggregation …; **A**: Adequate — Unseen-room accuracy, the gain over FedAvg and the gap to centralised training are all quantified, and resource cost is measured on the target hardware class, which is proportionate for the claim … | ABSTRACT_ONLY | DOI 10.1109/sensys-adjunct71932.2026.00076 |
| S2-330 | Poster Abstract: Lightweight Gain-Phase Correction for Practical Wi-Fi Sensing on Embedded Devices | Koo, Rod; Acharige, Pramudi Manumanedra; Mishra, Deepak; Seneviratne, Aruna | 2026 | ACM/IEEE International Conference on Embedded Artificial Intelligence and Sensing Systems - Posters and Demos (SenSys-Adjunct) | conference paper | Refereed (conference) | Commodity single-antenna embedded platforms (Raspberry Pi systems using Nexmon CSI), where hardware artifacts rather than motion dominate the raw CSI. | Testbed/experiment — preliminary experiments on real indoor CSI traces, evaluating macro-F1 for human activity recognition before and after the correction pipeline. | Wi-Fi Sensing — the problem is that automatic gain control steps and imperfect carrier synchronisation introduce large amplitude and phase distortions, making single-antenna embedded devices unreliable for sensing. | An on-device gain–phase stabilisation pipeline tailored to embedded constraints, with an amplitude-retention strategy and a single-antenna phase-correction method that assume no multi-antenna NIC, calibration metadata or cloud processing. | Macro-F1 for human activity recognition improves from 0.77 to 0.94 for amplitude and from 0.36 to 0.65 for phase, using only lightweight operations, described as preliminary evidence that signal-level stabilisation makes embedded sensing practical. | The authors describe the evidence as preliminary; further limitations lie outside ABSTRACT_ONLY access, and the abstract declares none. | **E**: Limited — The claim is that simple stabilization makes embedded sensing practical, but the supporting evidence is described by the authors as preliminary experiments on real traces with no measurement of the …; **T**: Not accessed — Reproducibility-relevant detail (amplitude-retention rule, phase-correction formulation, parameter choices) lives in the body, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Adequate — Before/after macro-F1 values are reported separately for amplitude and phase, which is a concrete, checkable outcome proportionate to the claim, though no baseline method or uncertainty is given. | ABSTRACT_ONLY | DOI 10.1109/sensys-adjunct71932.2026.00041 |
| S2-333 | Feasibility and Deployment Analysis of Wi-Fi-Based Human Activity Recognition on a Memory-Constrained Microcontroller | Malik, Annas Wasim; Ahmad, Muhammad; Kim, Ki‐Il | 2026 | IEEE Access | journal article | Refereed (journal) | On-device CSI human activity recognition on an Espressif ESP32-WROOM-32 module without external PSRAM, using the UT-HAR and CSI-HAR datasets, the 35-user CSI-Bench dataset and a 30-minute live test. | Testbed/experiment — models implemented and measured on the target board (accuracy, 8-bit quantised conversion, working memory, inference time, energy), with a live packet-to-window pipeline test. | Wi-Fi Sensing — the problem is twofold: it is not known which recognition models can actually run on a microcontroller with little internal memory, and accuracy on new people is uncertain. | Classical classifiers, small CNNs and larger neural networks converted to TensorFlow Lite for Microcontrollers with 8-bit integers, with the toolchain failure modes of recurrent, state-space and Kolmogorov–Arnold models recorded rather than hidden. | Convolutional and Transformer models need about 8–54 kB working memory and 9–321 ms per inference at 240 MHz, while recurrent and state-space models cannot be converted to TFLite Micro and the Kolmogorov–Arnold network fails at runtime for toolchain reasons rather than memory; leave-one-person-out testing lowers accuracy by about 25–33 percentage points against a random split, the 35-user CSI-Bench set shows a similar drop, a live test converted 180,815 packets into 2,825 windows without loss labelling each 37.6 ms after completion, and a single-participant test reached 46.9% within a session and 25.8% across sessions. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the authors state their own headline conclusion that recognising new people is a bigger problem than fitting the model in memory. | **E**: Adequate — The claims are about on-device feasibility and about cross-person accuracy, and the named design measures both on the actual board with a live pipeline test and evaluates under leave-one-person-out …; **T**: Not accessed — Reproducibility-relevant detail (per-model configurations, quantisation procedure, window construction, training settings) lives in the method sections, which ABSTRACT_ONLY access does not reach; the …; **A**: Adequate — Memory, latency, packet and window counts, per-window labelling delay and the cross-person accuracy drop are all quantified, and the negative toolchain findings are reported as findings rather than … | ABSTRACT_ONLY | DOI 10.1109/access.2026.3742666 |
| S2-355 | A Survey on Wi-Fi Sensing Generalizability: Taxonomy, Techniques, Datasets, and Future Research Prospects | Wang, Fei; Zhang, Tingting; Xi, Wei; Ding, Han; Wang, Ge; Zhang, Di; Cui, Yuanhao; Liu, Fan; Han, Jinsong; Xu, Jie; Han, Tony Xiao | 2026 | IEEE Communications Surveys & Tutorials | journal article | Refereed (journal) | Wi-Fi sensing for activity recognition, vital-sign monitoring and context-aware applications with commercial devices, where deployment targets differ from training in users, devices or environments. | Survey — a structured review of more than 200 papers published since 2015. | Wi-Fi Sensing — the problem is that performance degrades when a sensing system meets new users, devices or environments because of substantial domain shift. | Categorisation along the sensing pipeline (experimental setup, signal preprocessing, feature learning, model deployment) with an analysis of technique families: preprocessing, domain adaptation, meta-learning, metric learning, data augmentation, cross-modal alignment, federated learning and continual learning, plus a dataset summary across activity recognition, user identification, localisation and pose estimation. | The review reports insights into the domain diversity of public datasets and discusses emerging trends and future directions including large-scale pretraining and multimodal foundation models; no performance values appear in the abstract. | Not accessed — the abstract declares no limitation and the critical discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is a synthesis of generalisation techniques across a stated corpus, and the named design applies a pipeline-based taxonomy plus a dataset-diversity analysis, which is the instrument a …; **T**: Not accessed — Review conduct detail (search strategy, inclusion criteria, coding scheme for the eight technique families) sits in the body, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Adequate — The review states its corpus size and time window, its taxonomy, and a domain-diversity analysis of public datasets, and it names the emerging directions, which is proportionate assessment content … | ABSTRACT_ONLY | DOI 10.1109/comst.2026.3670854 |
| S2-356 | Evaluating Self-Supervised Learning for WiFi CSI-Based Human Activity Recognition | Xu, Ke Hu; Wang, Jiangtao; Zhu, Hongyuan; Zheng, Dingchang | 2025 | ACM Transactions on Sensor Networks | journal article | Refereed (journal) | Wi-Fi CSI-based human activity recognition under label scarcity, evaluated on publicly available datasets spanning different tasks and environmental settings. | Testbed/experiment — a comprehensive inventory and empirical evaluation of self-supervised learning algorithm categories, with experiment settings deliberately aligned to real-world requirements. | Wi-Fi Sensing — the problem is that labelled CSI is scarce because of privacy concerns and the incomprehensibility of CSI, and it is unclear which self-supervised approaches actually relieve this. | An inventory of SSL categories (previously studied and unexplored) evaluated under a common experimental protocol on public CSI datasets, with findings framed as practical guidelines. | The evaluation uncovers limitations and blind spots in existing SSL work and identifies the barriers that must be addressed before deployment; the abstract reports no accuracy values or rankings. | Not accessed — the abstract declares no limitation and the critical discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is an evaluative statement about which SSL families help and where they fail, and the named design evaluates the categories under aligned protocols on public datasets covering multiple …; **T**: Not accessed — Reproducibility-relevant detail (the SSL configurations compared, protocol details, dataset subsets) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only …; **A**: Adequate — The contribution is framed as identified limitations and blind spots plus practical guidelines from a common-protocol evaluation, which is the assessment output an evaluation study can offer, though … | ABSTRACT_ONLY | DOI 10.1145/3715130 |
| S2-359 | Optimized Identity Authentication via Channel State Information for Two-Factor User Verification in Information Systems | Tian, Chuangeng; Li, Fanjia; Liu, Xiaomeng; Li, Juanjuan | 2025 | Sensors | journal article | Refereed (journal) | User authentication in information systems, where a CSI-based factor is combined with conventional credentials to resist forgery, theft and privacy breaches. | Testbed/experiment — CSI measurement with a signal-processing and classification pipeline, benchmarked against current algorithms. | Wi-Fi Sensing — the problem is that passwords and biometrics alone remain forgeable or leak-prone, so a channel-derived behavioural factor is needed. | A pipeline of Hampel filtering, Butterworth low-pass filtering and wavelet threshold denoising, a dual-threshold moving-window segmentation, subcarrier selection, PCA retaining 90% of the information, and a kernel SVM tuned by randomised hyperparameter search over user-specific keystroke-dynamics features. | The method's user-recognition accuracy is reported as 2–3% better than current algorithms; no absolute accuracy value appears in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is a comparative recognition improvement from a defined pipeline, and the named design benchmarks it against current algorithms, which fits a comparative accuracy claim.; **T**: Not accessed — Reproducibility-relevant detail (filter parameters, segmentation thresholds, PCA components retained, SVM kernel and search space) lives in the method sections, which ABSTRACT_ONLY access does not …; **A**: Limited — Only a relative improvement of 2–3% is reported, with no absolute accuracy, no named comparison algorithm and no security metric such as false acceptance or rejection, so the security contribution … | ABSTRACT_ONLY | DOI 10.3390/s25082465 |
| S2-362 | Enhancing CSI-based gait recognition through multi-view feature extraction and few-sample adaptability | Zhang, Jie; Liang, Haoyu; Li, Yunze; He, Lang; Wang, Zhongmin; Chen, Jing | 2025 | Expert Systems with Applications | journal article | Refereed (journal) | Not accessed — no text other than the title and bibliographic metadata was retrievable, so the deployment context the paper addresses cannot be read from the record. | Not accessed — the abstract and full text were not retrievable from OpenAlex, Crossref or the publisher, so no validation design is reported in the accessible material. | Wi-Fi Sensing — the title indicates gait-recognition work improving multi-view feature extraction and adaptability with few samples, but the specific problem addressed is not readable from the accessible record. | Not accessed — no technique can be established from the accessible material. | Not accessed — no outcome or metric can be established from the accessible material. | Not accessed — nothing beyond the title and bibliographic metadata was retrievable, so neither author-declared limitations nor any recoverable detail could be read. | **E**: Not accessed — No text other than the title and bibliographic metadata was accessible, so evidence adequacy cannot be judged.; **T**: Not accessed — No abstract or full text was retrievable (METADATA_ONLY); the technique could not be inspected at all, so no transparency judgment is made.; **A**: Not accessed — No text other than the title and bibliographic metadata was accessible, so whether the reported outcomes support the conclusion cannot be judged. | METADATA_ONLY | DOI 10.1016/j.eswa.2025.130344 |
| S2-366 | Cross-domain gesture activity recognition via dual-path prototypical network using Wi-Fi signals | Wei, Mingjun; Hao, Qian; Li, Dapeng; Li, Hui; Huang, Tianyu; Liu, Jinyun | 2025 | Engineering Research Express | journal article | Refereed (journal) | Wi-Fi sensing based gesture activity recognition for human–computer interaction, in the cross-domain setting where the target domain differs in data distribution from the source. | Testbed/experiment — cross-domain recognition experiments comparing the dual-path design against single-path prototypical networks and fixed-weight fusion strategies. | Wi-Fi Sensing — the problem is that models trained in a source domain lose recognition performance in the target domain, and single-path prototypical networks lose information while fixed-weight amplitude–phase fusion cannot follow nonlinear distribution shifts. | A dual-stream heterogeneous architecture (Fusion of Amplitude and Phase Network) extracting amplitude and phase features through independent branches with a multi-scale spatiotemporal enhancement module, built as a prototypical network for cross-domain recognition. | The design is reported to significantly enhance cross-domain recognition performance relative to traditional single-path prototypical networks and fixed-weight fusion; the accessed abstract text gives no accuracy value. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is an improvement over two specifically identified design alternatives, and the named design compares against exactly those alternatives in the cross-domain condition, which fits a …; **T**: Not accessed — Reproducibility-relevant detail (branch architectures, enhancement module, prototype construction, domain-split protocol) lives in the method sections, which ABSTRACT_ONLY access does not reach; the …; **A**: Limited — The improvement is asserted as significant with no accuracy value, domain definition or uncertainty in the accessed abstract text, so the claim cannot be sized or checked here. | ABSTRACT_ONLY | DOI 10.1088/2631-8695/adcc81 |
| S2-367 | CSI-Based Location-Independent human activity recognition using spatiotemporal feature alignment | Zhang, Yong; Zhao, Changchuang; Jiang, Weiwei; Zhou, Yiqi | 2026 | Physical Communication | journal article | Refereed (journal) | Not accessed — no text other than the title and bibliographic metadata was retrievable, so the deployment context cannot be read from the record. | Not accessed — the abstract and full text were not retrievable from OpenAlex, Crossref or the publisher, so no validation design is reported in the accessible material. | Wi-Fi Sensing — the title indicates location-independent activity recognition via spatiotemporal feature alignment, but the specific problem addressed is not readable from the accessible record. | Not accessed — no technique can be established from the accessible material. | Not accessed — no outcome or metric can be established from the accessible material. | Not accessed — nothing beyond the title and bibliographic metadata was retrievable, so neither author-declared limitations nor any recoverable detail could be read. | **E**: Not accessed — No text other than the title and bibliographic metadata was accessible, so evidence adequacy cannot be judged.; **T**: Not accessed — No abstract or full text was retrievable (METADATA_ONLY); the technique could not be inspected at all, so no transparency judgment is made.; **A**: Not accessed — No text other than the title and bibliographic metadata was accessible, so whether the reported outcomes support the conclusion cannot be judged. | METADATA_ONLY | DOI 10.1016/j.phycom.2025.102991 |
| S2-369 | Leakage-Aware Benchmark Audit of Augmented Radio Frequency and Wi-Fi Channel State Information Data for Breathing Rate Classification | Donmez, Turker Berk; Mansour, Mohammed | 2026 | Acadlore Transactions on AI and Machine Learning | journal article | Refereed (journal) | Contactless respiratory monitoring with radio-frequency sensing and Wi-Fi CSI, auditing a public IEEE DataPort dataset of ESP32 CSI respiration recordings and exhaled-breath RF response curves labelled at 12, 20 and 28 breaths per minute. | Mixed — a methodological audit (leakage-aware benchmark audit) combining duplicate and provenance analysis with grouped cross-validation, explainability, robustness perturbation and reproducibility reporting on the public dataset. | Wi-Fi Sensing — the problem is that reported breathing-rate classification performance may be inflated when augmented data contain duplicated or source-related samples shared between training and test sets. | SHA-256 duplicate detection combined with unique source-file identification, similarity-family grouping, near-duplicate analysis, grouped cross-validation, feature-group explainability analysis, perturbation-based robustness assessment and fully reproducible reporting, using the strictest feasible proxy protocol because parent-recording identifiers, session metadata and acquisition provenance were unavailable. | The audit restricts the exhaled-breath subset to breaths-per-minute class discrimination because no independently verified clinical hydration reference was supplied, and reports leakage-aware benchmark results for the respiration recordings; the accessible abstract text quotes no accuracy values. | Not accessed — the abstract declares no limitation beyond the missing provenance metadata it works around; the fuller discussion lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is that leakage can inflate reported performance and that a stricter protocol is expressible, and the named design implements that protocol with duplicate detection, provenance grouping and …; **T**: Not accessed — Reproducibility-relevant detail (similarity thresholds, grouping rules, cross-validation folds, perturbation settings) lives in the method sections, which ABSTRACT_ONLY access does not reach; the …; **A**: Adequate — The audit states its dependence on missing provenance metadata, adapts the protocol accordingly and restricts one comparison because the reference label was absent, which makes its own uncertainty … | ABSTRACT_ONLY | DOI 10.56578/ataiml050301 |
| S2-373 | Towards Trustworthy Wi-Fi CSI-based Sensing: Systematic Evaluation of Adversarial Robustness | Krishnaa, Gopalakrishnan, Shreevanth; Hailes, Stephen M. V. | 2025 | arXiv (Cornell University) | preprint | Not refereed (preprint at accessed version) | Machine-learning CSI human sensing — device-free activity recognition and user identification — considered for edge deployment in modern wireless networks, where adversarial susceptibility is a security concern. | Testbed/experiment — a systematic robustness evaluation of five diverse CSI architectures across four public datasets, jointly analysing white-box, black-box transfer and universal attacks, with defences, under both unconstrained and physics-guided perturbation boundaries. | Wi-Fi Sensing — the problem is that susceptibility to adversarial perturbation must be quantified before edge deployment rather than assumed. | A common evaluation protocol spanning five architectures and four datasets, three attack families, defence strategies, and two perturbation-boundary regimes including physics-guided constraints. | Model capacity does not guarantee robustness, with simple architectures consistently more resilient than high-capacity sequence and vision models; vulnerability is task-dependent with activity recognition highly susceptible and identification inherently resistant; enforcing physical signal constraints drastically reduces attack success rates and raises attacker cost, showing unconstrained feature-space attacks overestimate over-the-air vulnerability. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claims are comparative robustness findings across architectures, attacks and tasks, and the named design spans five architectures, four datasets, three attack families and two perturbation …; **T**: Not accessed — Reproducibility-relevant detail (attack implementations, perturbation budgets, defence configurations, physics-constraint formulation) lives in the method sections, which ABSTRACT_ONLY access does …; **A**: Adequate — Three discrete, falsifiable findings are reported — capacity does not predict robustness, vulnerability is task-dependent, and physical constraints change attack economics — which is the assessment … | ABSTRACT_ONLY | DOI 10.48550/arxiv.2511.20456 |
| S2-376 | Device-Free Detection of Moving Humans Through Walls Using Commercial Wi-Fi Devices | Li, Changwei; Wu, Zhenhua | 2026 | International Symposium on Computer Applications and Information Systems (ISCAIS) | conference paper | Refereed (conference) | Through-the-wall device-free human motion detection for security, rescue and smart-home applications, using commercial ESP32 IoT devices to collect CSI amplitude. | Testbed/experiment — through-the-wall scenarios plus rigorous cross-day and cross-environment testing. | Wi-Fi Sensing — the problem is that existing through-the-wall methods suffer weak environmental generalisation and insufficient real-time performance. | Hampel filtering and wavelet transform preprocessing, extraction of principal-component features from the subcarrier time-correlation matrix using the first PCA component that is discarded in traditional approaches, and a Random Forest classifier. | Average accuracy of 98.70% in through-the-wall scenarios, remaining above 97.82% in cross-day and cross-environment tests, reported as significantly outperforming existing solutions. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is stable detection across days and environments, and the named design includes the cross-day and cross-environment tests that the claim rests on rather than a single-session evaluation.; **T**: Not accessed — Reproducibility-relevant detail (filter parameters, correlation-matrix construction, classifier settings, wall materials) lives in the method sections, which ABSTRACT_ONLY access does not reach; the …; **A**: Adequate — Accuracies are given for the nominal condition and for the harder cross-day and cross-environment conditions, with the comparison population named as existing advanced solutions, which supports the … | ABSTRACT_ONLY | DOI 10.1109/iscait69154.2026.11477250 |
| S2-378 | DUAL-Net: Joint Domain-Invariant and User-Adaptive Feature Learning for Gesture Recognition | Zhai, Shuangjiao; Yang, Bo; Dai, Zixin; Guo, Y P; Jing, Baojin; Qin, Jia; Qin, Pinle | 2026 | Sensors | journal article | Refereed (journal) | Wi-Fi-based gesture recognition for human–computer interaction and ubiquitous computing, with attention to cross-user deployment where environmental and user-specific differences degrade performance. | Testbed/experiment — evaluation of the dual-branch framework including its two-stage deployment-oriented learning setup; the abstract describes the design and training scheme rather than the measured conditions. | Wi-Fi Sensing — the problem is that existing methods learn only domain-invariant representations and therefore discard user-specific characteristics that matter for accurate recognition. | A dual-branch network jointly modelling domain-invariant and user-adaptive representations, with a contrastive fusion learning module using modality-specific encoders over Wi-Fi and vision, a spatial-matrix-difference-guided cross-modal generation module producing user-adaptive Wi-Fi features from skeletal priors, and two-stage learning for deployment efficiency. | The framework is presented as addressing cross-user degradation through joint invariant and adaptive representations; the accessible abstract text reports no accuracy value or baseline margin. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access. | **E**: Limited — The claim is improved cross-user gesture recognition, but the accessed text describes the architecture and training scheme without naming the evaluation conditions or the cross-user protocol that …; **T**: Not accessed — Reproducibility-relevant detail (encoder designs, contrastive objective, cross-modal generation, the two-stage schedule) lives in the method sections, which ABSTRACT_ONLY access does not reach; the …; **A**: Limited — No accuracy value, baseline comparison or uncertainty is reported in the accessed abstract text, so the effectiveness claim cannot be judged from the inspected material. | ABSTRACT_ONLY | DOI 10.3390/s26134182 |
| S2-379 | CSI-Agent: LLM-Assisted Few-Shot Adaptation for Cross-Domain Wi-Fi CSI Sensing | Zhao, Tianya; Liu, Chuan; Wang, Xuyu | 2026 | arXiv (Cornell University) | preprint | Not refereed (preprint at accessed version) | Cross-domain Wi-Fi CSI sensing (human activity recognition) deployed against shifts in device, user, environment and their composition, with only 1-shot labelled target data. | Testbed/experiment — evaluation on four public datasets with five cross-domain splits covering device, user, environment and compositional shift, with a Macro-F1 comparison against baselines. | Wi-Fi Sensing — the problem is that offline-designed cross-domain adaptation applies one fixed strategy to the whole target domain, while labelled target data are scarce and different classes fail differently under the same shift. | CSI-Agent, an evidence-seeking LLM agent that summarises target-domain behaviour into class-level, sensing-grounded evidence, builds a target-adaptive default from complementary CSI views, and uses an LLM planner to choose per class between that default and a specialised action, bounded by deterministic verification and limited execution. | Under 1-shot adaptation CSI-Agent achieves the best target-domain performance on all five splits and improves average Macro-F1 by about 16% over the strongest baseline. Key finding: per-class, deployment-time decisions by an LLM planner outperform one fixed adaptation strategy for cross-domain CSI sensing. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the LLM planner is only validated on the four named public datasets. | **E**: Adequate — The claim is that per-class adaptation beats a fixed strategy under 1-shot target data, and the named design tests exactly that on four datasets across four kinds of shift against named baselines, so …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the agent …; **A**: Adequate — A specific delta (about 16% average Macro-F1 over the strongest baseline) and the winning condition (best on all five splits) are stated, with the 1-shot setting fixed; uncertainty intervals and … | ABSTRACT_ONLY | DOI 10.48550/arxiv.2609.31990 |
| S2-402 | WiMANS: A Benchmark Dataset for WiFi-Based Multi-user Activity Sensing | Huang, Shuokang; Li, Kaihan; You, Di; Chen, Yichong; Lin, Arvin; Liu, Siying; Li, Xiaohui; McCann, Julie A. | 2024 | Lecture notes in computer science | conference paper | Refereed (conference) | Not accessed — no text other than the title and bibliographic metadata was retrievable, so the deployment context the paper addresses cannot be read from the record. | Not accessed — the abstract and full text were not retrievable from OpenAlex, Crossref or the publisher, so no validation design is reported in the accessible material. | Wi-Fi Sensing — the title places the work on multi-user Wi-Fi activity sensing benchmarks, but the specific problem addressed is not readable from the accessible record. | Not accessed — no technique can be established from the accessible material. | Not accessed — no outcome or metric can be established from the accessible material. | Not accessed — nothing beyond the title and bibliographic metadata was retrievable, so neither author-declared limitations nor any recoverable detail could be read. | **E**: Not accessed — No text other than the title and bibliographic metadata was accessible, so evidence adequacy cannot be judged.; **T**: Not accessed — No abstract or full text was retrievable (METADATA_ONLY); the technique could not be inspected at all, so no transparency judgment is made.; **A**: Not accessed — No text other than the title and bibliographic metadata was accessible, so whether the reported outcomes support the conclusion cannot be judged. | METADATA_ONLY | DOI 10.1007/978-3-031-72946-1_5 |
| S2-403 | Leveraging Online Learning for Domain-Adaptation in Wi-Fi-Based Device-Free Localization | Zhang, Jie; Xue, Jianqiang; Li, Yanjiao; Cotton, Simon L. | 2025 | IEEE Transactions on Mobile Computing | journal article | Refereed (journal) | Wi-Fi CSI fingerprinting-based device-free localization in smart-home and smart-healthcare settings, where fingerprints are hard to obtain and the environment changes over time. | Testbed/experiment — a comprehensive set of experiments in various environments and scenarios, compared against the authors’ own framework baseline rather than, as stated, against external systems. | Wi-Fi Sensing — the problem is that high-quality CSI fingerprints are expensive to obtain and existing device-free-localization models cannot be updated in real time to track environmental change. | An online data-driven localization framework: raw CSI augmented with hidden-layer parameters of an online deep neural network to strengthen pair-to-pair signal-to-location mappings, an updatable radio map built from augmented fingerprints, an online model that absorbs new sequential data from other domains without retraining, and a forgetting mechanism against outdated data. | The abstract reports that experiments across environments and scenarios verify robustness and responsive tracking, with no metric, no error figure and no quantitative comparison. Key finding: an augmented-fingerprint online model with a forgetting mechanism can track environmental change without retraining, but the reported support is qualitative. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the validation claim is stated without any reported error value. | **E**: Limited — The claim is robustness and responsive tracking of a localization model across changing environments, but the abstract reports only that experiments 'verify' these properties, naming no error metric, …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — No localization error, percentile or comparison value appears in the abstract, so the robustness conclusion cannot be sized or checked from the inspected text. | ABSTRACT_ONLY | DOI 10.1109/tmc.2025.3552538 |
| S2-404 | CrossFi: A Cross Domain Wi-Fi Sensing Framework Based on Siamese Network | Zhao, Zijian; Chen, Tingwei; Cai, Zhijie; Li, Xiaoyang; Li, Hang; Chen, Qimei; Zhu, Guangxu | 2025 | IEEE Internet of Things Journal | journal article | Refereed (journal) | Wi-Fi CSI gesture recognition deployed across domains, in few-shot, zero-shot and few-shot-new-class settings, using public sensing datasets and a released code base. | Testbed/experiment — benchmark experiments on gesture-recognition data with in-domain, one-shot, zero-shot and one-shot new-class evaluation, reported against prior state of the art. | Wi-Fi Sensing — the problem is domain shift plus data scarcity: models trained on limited CSI datasets overfit to irrelevant information and fail in unseen environments, and large cross-scenario datasets are impractical to collect. | CrossFi, a siamese-network framework whose core CSi-Net replaces plain distance or cosine similarity with an attention mechanism that learns sample similarity, plus a Weight-Net that generates a per-class template so one framework serves in-domain, few-shot, zero-shot and new-class scenarios. | Gesture recognition accuracy of 98.17% in-domain, 91.72% one-shot cross-domain, 64.81% zero-shot cross-domain and 84.75% one-shot new-class, reported as state of the art across scenarios. Key finding: attention-based sample similarity with class templates degrades gracefully from in-domain to zero-shot settings. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the weakest reported condition (zero-shot, 64.81%) is not analysed. | **E**: Adequate — The claim is state-of-the-art cross-domain gesture recognition across four shift regimes, and the design reports each regime separately against prior methods, which is the evidence the claim needs.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the siamese …; **A**: Adequate — Four named accuracy values cover the four claimed regimes, giving a checkable, regime-by-regime picture; dataset identities, class counts and variance are not in the abstract. | ABSTRACT_ONLY | DOI 10.1109/jiot.2025.3542850 |
| S2-406 | Wi-SFDAGR: WiFi-Based Cross-Domain Gesture Recognition via Source-Free Domain Adaptation | Yan, Huan; Zhang, Xiang; Huang, Jinyang; Feng, Yuanhao; Li, Meng; Wang, Anzhi; Ou, Weihua; Wang, Hongbing; Liu, Zhi | 2025 | IEEE Internet of Things Journal | journal article | Refereed (journal) | Wi-Fi CSI gesture recognition redeployed to new environments, orientations and locations where the labelled source data cannot be accessed at adaptation time. | Testbed/experiment — extensive experiments on the Widar 3.0 and XRF55 datasets, compared against cross-domain methods. | Wi-Fi Sensing — the problem is generalization failure under new environment, orientation or location when privacy rules forbid access to source data, so only a trained source model is available for adapting unlabeled target data. | Wi-SFDAGR, which treats cross-domain adaptation as unsupervised clustering: an attraction–dispersion network enforces prediction consistency between nearby features and inconsistency between distant ones, uncertainty estimation reweights local-neighbourhood predictions against noisy neighbour selection, and a theoretical analysis bounds the effect of neighbour prediction consistency on generalization error. | Reported as outperforming most cross-domain methods on Widar 3.0 and XRF55, with no accuracy value in the abstract. Key finding: consistency-based clustering with uncertainty reweighting gives source-free cross-domain gesture recognition competitive with methods that use source data. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that no quantitative result accompanies the comparative claim. | **E**: Adequate — The claim is that source-free adaptation is competitive with cross-domain methods, and the design is a two-dataset comparison plus a generalization-error analysis, which is proportionate to that …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — The comparison is asserted ('outperforms most cross-domain methods') with no accuracy value, margin or per-dataset figure, so the size and robustness of the improvement cannot be read from the … | ABSTRACT_ONLY | DOI 10.1109/jiot.2025.3554228 |
| S2-407 | A Survey on Secure WiFi Sensing Technology: Attacks and Defenses | Liu, Xingyu; Meng, Xin; Duan, Hancong; Hu, Ze; Wang, Min | 2025 | Sensors | journal article | Refereed (journal) | Attacks on and defences for Wi-Fi sensing across indoor localization, human activity recognition and physiological monitoring, i.e. the security of IoT sensing deployments. | Survey — a literature synthesis that first reviews prior surveys, then builds a two-axis taxonomy (active/passive attacks, active/passive defences) and groups existing works under each category. | Wi-Fi Sensing — the problem is that the same CSI that enables legitimate sensing lets attackers eavesdrop or tamper with sensing results, and the literature on both sides lacks an organised account. | A taxonomical survey: existing surveys are summarised and differentiated, the core concepts of sensing attack and defence are introduced, and works are grouped and described within the resulting active/passive classification. | The abstract reports no outcome metric because the deliverable is the taxonomy and the grouped literature review. Key finding: Wi-Fi sensing attacks and defences can be organised into active and passive families, and attacks have driven the development of the corresponding defences. | Not accessed — the abstract reports no search strategy, database list, corpus size or inclusion criteria, and the methodological sections that would hold them lie outside ABSTRACT_ONLY access. | **E**: Limited — The claim is a comprehensive, systematically summarised account of an attack/defence literature, but the abstract names no search procedure, corpus size or coverage rule, so from the inspected text …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Not reported — A survey’s assessment evidence is the completeness and transparency of its coverage; the abstract states the taxonomy exists but reports no corpus size, counts per category or mapping back to … | ABSTRACT_ONLY | DOI 10.3390/s25061913 |
| S2-408 | Data Augmentation Techniques for Cross-Domain WiFi CSI-Based Human Activity Recognition | Strohmayer, Julian; Kampel, Martin | 2024 | IFIP advances in information and communication technology | conference paper | Refereed (conference) | Not accessed — no text other than the title and bibliographic metadata was retrievable, so the deployment context the paper addresses cannot be read from the record. | Not accessed — the abstract and full text were not retrievable from OpenAlex, Crossref or the publisher, so no validation design is reported in the accessible material. | Wi-Fi Sensing — the title places the work on data augmentation for cross-domain CSI-based human activity recognition, but the specific problem addressed is not readable from the accessible record. | Not accessed — no technique can be established from the accessible material. | Not accessed — no outcome or metric can be established from the accessible material. | Not accessed — nothing beyond the title and bibliographic metadata was retrievable, so neither author-declared limitations nor any recoverable detail could be read. | **E**: Not accessed — No text other than the title and bibliographic metadata was accessible, so evidence adequacy cannot be judged.; **T**: Not accessed — No abstract or full text was retrievable (METADATA_ONLY); the technique could not be inspected at all, so no transparency judgment is made.; **A**: Not accessed — No text other than the title and bibliographic metadata was accessible, so whether the reported outcomes support the conclusion cannot be judged. | METADATA_ONLY | DOI 10.1007/978-3-031-63211-2_4 |
| S2-409 | TF-Mamba: A Lightweight State-Space Model for Wi-Fi-Based Human Activity Recognition | Liu, Junshuo; Huang, Yunlong; Shi, Xin Chun; Ren, Xiang; Mi, Tiebin; Qiu, Robert C. | 2024 | IEEE Sensors Journal | journal article | Refereed (journal) | Device-free human activity recognition with commodity Wi-Fi CSI for smart homes, healthcare and security, on resource-constrained hardware. | Testbed/experiment — extensive experiments on three public benchmarks (UT-HAR, NTU-Fi and HUST-HAR), comparing accuracy and multiply-accumulate cost against prior state-of-the-art models. | Wi-Fi Sensing — the problem is the accuracy-versus-efficiency trade-off in CSI-based activity recognition: deep models are accurate but too costly for constrained devices. | TF-Mamba, a dual-stream state-space architecture with Time-Mamba and Frequency-Mamba blocks for temporal and spectral CSI features, fed by a 2-D discrete wavelet transform for feature extraction, with publicly released code and datasets. | 99.72% accuracy on HUST-HAR while cutting multiply-accumulate operations by up to 98.9% relative to prior state-of-the-art models. Key finding: state-space sequence modelling with time–frequency streams recovers high accuracy at a small fraction of the arithmetic cost of transformer-style baselines. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that cost is reported only as MACs, not as measured latency or energy on a device. | **E**: Adequate — The claim is better accuracy at lower compute on standard benchmarks, and the design evaluates accuracy and MACs on three named public datasets against prior models, exactly the comparison the claim …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Adequate — Both sides of the trade-off are quantified (99.72% accuracy, up to 98.9% MAC reduction) on identified benchmarks, so the conclusion is checkable; per-dataset accuracies and variance are not in the … | ABSTRACT_ONLY | DOI 10.1109/jsen.2024.3520857 |
| S2-415 | DA-HAR: Dual adversarial network for environment-independent WiFi human activity recognition | Sheng, Long; Chen, Yue; Ning, Shuli; Wang, Shengpeng; Lian, Bin; Wei, Zhongcheng | 2023 | Pervasive and Mobile Computing | journal article | Refereed (journal) | Not accessed — no text other than the title and bibliographic metadata was retrievable, so the deployment context the paper addresses cannot be read from the record. | Not accessed — the abstract and full text were not retrievable from OpenAlex, Crossref or the publisher, so no validation design is reported in the accessible material. | Wi-Fi Sensing — the title places the work on environment-independent Wi-Fi human activity recognition with a dual adversarial network, but the specific problem addressed is not readable from the accessible record. | Not accessed — no technique can be established from the accessible material. | Not accessed — no outcome or metric can be established from the accessible material. | Not accessed — nothing beyond the title and bibliographic metadata was retrievable, so neither author-declared limitations nor any recoverable detail could be read. | **E**: Not accessed — No text other than the title and bibliographic metadata was accessible, so evidence adequacy cannot be judged.; **T**: Not accessed — No abstract or full text was retrievable (METADATA_ONLY); the technique could not be inspected at all, so no transparency judgment is made.; **A**: Not accessed — No text other than the title and bibliographic metadata was accessible, so whether the reported outcomes support the conclusion cannot be judged. | METADATA_ONLY | DOI 10.1016/j.pmcj.2023.101850 |
| S2-416 | Towards Energy Efficient Wireless Sensing by Leveraging Ambient Wi-Fi Traffic | Sharma, Aryan; Li, Junye; Mishra, Deepak; Jha, Sanjay Kumar; Seneviratne, Aruna Prasad | 2024 | Energies | journal article | Refereed (journal) | Device-free sensing of physical environments (intruder detection, occupancy monitoring, human-occupancy counting) using CSI from ambient Wi-Fi traffic rather than dedicated sensing transmitters. | Testbed/experiment — CSI captured from ambient transmissions on commodity hardware across traffic types and transceiver architectures, including multi-stream combination experiments. | Wi-Fi Sensing — the problem is that dedicated sensing transmitters dominate the energy budget of Wi-Fi sensing, so the question is whether ambient traffic alone can carry usable CSI. | An experimental characterisation of CSI quality against traffic type and transceiver architecture, occupancy counting from the probability mass function of CSI, and fusion of multiple spatially diverse ambient CSI streams. | CSI sensing accuracy depends on traffic type and transceiver architecture, control packets yield more robust CSI than payload packets, upload-carrying traffic suits occupancy counting, and fusing multiple spatially diverse streams reaches 99% accuracy. Key finding: ambient Wi-Fi traffic is a viable low-energy sensing substrate provided the system is trained across multiple transmission sources. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that only the fused multi-stream figure is quantified, the traffic-type comparisons being qualitative. | **E**: Adequate — The claim is that ambient traffic can substitute for dedicated sensing transmitters, and the design directly varies traffic type, transceiver architecture and stream count on real hardware, which is …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the CSI …; **A**: Limited — Only the 99% fused-stream accuracy is given as a number; the traffic-type and packet-type comparisons on which the main argument rests are reported qualitatively, with no per-condition accuracy or … | ABSTRACT_ONLY | DOI 10.3390/en17020485 |
| S2-417 | Few-Shot Cross-Domain-Based WiFi Sensing System for Online Learning in IoT | Yang, Boyu; Wang, Huibin; Hu, Liyazhou; Zhu, Han; Lam, Chan–Tong; Fang, Kai | 2023 | IEEE Sensors Journal | journal article | Refereed (journal) | Wi-Fi action sensing deployed at the IoT edge, where target-domain CSI is scarce and cloud-trained models transfer poorly to the deployment environment. | Testbed/experiment — extensive experiments on real CSI datasets, comparing sensing accuracy against current state-of-the-art Wi-Fi sensing methods and reporting online-learning cost in samples and training time. | Wi-Fi Sensing — the problem is cross-environment accuracy collapse combined with the cost of the large labelled CSI collections that existing cross-domain methods assume, plus poor cloud-to-edge transfer. | FewCS, a few-shot cross-domain system built on intra-domain prototype clustering and cross-domain prototype extraction in a shared multi-dataset embedding space, extended to the IoT edge with online fine-tuning of parameters from field-collected data. | Reported to significantly outperform state-of-the-art Wi-Fi sensing methods in accuracy and to reach satisfactory online-learning performance with fewer training samples and fewer training rounds; no numeric value appears in the abstract. Key finding: prototype-based few-shot adaptation with edge-side online fine-tuning reduces the data and retraining cost of cross-domain sensing. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the dataset identities and accuracy values are absent from the abstract. | **E**: Limited — The claim is a significant accuracy advantage with fewer samples, but the design is described only as 'extensive experimental results on real datasets', so the number of datasets, baselines and …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — The abstract asserts superiority qualitatively and gives no accuracy, sample count or training-time figure, so the reported outcomes cannot be checked. | ABSTRACT_ONLY | DOI 10.1109/jsen.2023.3326490 |
| S2-418 | WiSDA: Subdomain Adaptation Human Activity Recognition Method Using Wi-Fi Signals | Jiao, Wanguo; Zhang, Changsheng; Du, Wei; Ma, Shuai | 2024 | IEEE Transactions on Mobile Computing | journal article | Refereed (journal) | Wi-Fi CSI human activity recognition treated as part of integrated sensing and communications, with activity recognition required across different domains. | Testbed/experiment — a deep model trained and evaluated for cross-domain recognition, with an offline pre-training stage and a limited-sample enhancement stage, reported through numerical results. | Wi-Fi Sensing — the problem is that cross-domain activity recognition must be achieved without the model complexity that reduces accuracy, i.e. domain-independent feature learning at lower cost. | WiSDA, which converts CSI into recursive-plot images for image-recognition backbones and aligns feature distributions across sub-domains activated in a deep layer using weighted cosine similarity, with optional fine-tuning on limited samples. | Cross-domain recognition accuracy of 89–93% with offline pre-training, rising to 97% when the pre-trained model is enhanced with limited samples, at lower complexity than comparators. Key finding: subdomain-level distribution alignment on CSI-derived images delivers high cross-domain accuracy at reduced model cost. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the accuracy range is not attached to named datasets or domains. | **E**: Adequate — The claim is that subdomain alignment raises cross-domain accuracy at lower complexity, and the design reports both accuracy across domains and a complexity comparison, which fits the claim.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — Accuracy is given only as a 89–93% band and a 97% figure without the datasets, domain pairs or baselines they correspond to, so the reported comparison cannot be traced. | ABSTRACT_ONLY | DOI 10.1109/tmc.2024.3501299 |
| S2-421 | Last-seen time is critical: Revisiting RSSI-based WiFi indoor localization | Wan, Shixiong; Gu, Chaojie; Shu, Yuanchao; Shi, Zhiguo | 2024 | Signal Processing | journal article | Refereed (journal) | Not accessed — no text other than the title and bibliographic metadata was retrievable, so the deployment context the paper addresses cannot be read from the record. | Not accessed — the abstract and full text were not retrievable from OpenAlex, Crossref or the publisher, so no validation design is reported in the accessible material. | Wi-Fi Sensing — the title places the work on revisiting RSSI-based Wi-Fi indoor localization with last-seen time as a factor, but the specific problem addressed is not readable from the accessible record. | Not accessed — no technique can be established from the accessible material. | Not accessed — no outcome or metric can be established from the accessible material. | Not accessed — nothing beyond the title and bibliographic metadata was retrievable, so neither author-declared limitations nor any recoverable detail could be read. | **E**: Not accessed — No text other than the title and bibliographic metadata was accessible, so evidence adequacy cannot be judged.; **T**: Not accessed — No abstract or full text was retrievable (METADATA_ONLY); the technique could not be inspected at all, so no transparency judgment is made.; **A**: Not accessed — No text other than the title and bibliographic metadata was accessible, so whether the reported outcomes support the conclusion cannot be judged. | METADATA_ONLY | DOI 10.1016/j.sigpro.2024.109756 |
| S2-422 | Adversarial AI applied to cross-user inter-domain and intra-domain adaptation in human activity recognition using wireless signals | Hassan, Muhammad Abul; Kelsey, Tom; Rahman, Fahrurrozi | 2024 | PLoS ONE | journal article | Refereed (journal) | Contactless human activity recognition from Wi-Fi CSI captured at the access point, deployed in cross-user conditions where subjects differ markedly. | Testbed/experiment — an adversarial model evaluated across nine cross-user conditions and at several target-training-data percentages, compared against a non-adversarial model. | Wi-Fi Sensing — the problem is the gap between promising internal validation and poor external validation when a model trained on some subjects is applied to others, i.e. inter- versus intra-domain alignment for cross-user HAR. | An adversarial AI model that learns domain-invariant features, with a controlled comparison of inter-domain versus intra-domain alignment strategies and a sweep over the proportion of available target training data. | The adversarial architecture improves predictive performance across target-training-data proportions relative to a non-adversarial model in nine cross-user conditions with less simulation time, and inter-domain alignment is concluded to be preferable for wireless HAR. Key finding: inter-domain adversarial alignment generalizes across users better than intra-domain alignment. | The abstract itself notes that conclusions rest on one dataset, which the authors say is suitable for this class of investigation but which limits generalization across environments; no error bars are reported in the abstract. | **E**: Adequate — The claim is a directional preference between two alignment strategies for cross-user HAR, and the design compares them over nine cross-user conditions and a data-scarcity sweep, which substantiates …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — The improvement is reported as better performance across conditions with no accuracy value, effect size or uncertainty, so the magnitude of the claimed advantage cannot be read; the nine conditions … | ABSTRACT_ONLY | DOI 10.1371/journal.pone.0298888 |
| S2-423 | Time matters: Empirical insights into the limits and challenges of temporal generalization in CSI-based Wi-Fi sensing | Brunello, Andrea; Montanari, Angelo; Montoliu, Raúl; Moreira, Adriano J. C.; Saccomanno, Nicola; Sansano‐Sansano, Emilio; Torres-Sospedra, Joaquín | 2025 | Internet of Things | journal article | Refereed (journal) | CSI-based human activity recognition and indoor positioning in real deployments, where the same scenario is revisited over long time spans. | Mixed — theoretical modelling of how static and dynamic reflectors shape CSI, combined with experiments using state-of-the-art methods on new real-world datasets for CSI fingerprint positioning and CSI stability over time. | Wi-Fi Sensing — the problem is that the foundational premise of CSI sensing (similar scenarios give similar CSI) decays over time, and the literature evaluates in laboratory settings while ignoring temporal generalization. | A systematic study combining a theoretical model of reflection-driven CSI variation with longitudinal measurement campaigns for fingerprint-based positioning and activity recognition, plus the release of new real-world datasets supporting the temporal-stability analysis. | Tasks that depend on reflections from static objects (positioning) are severely degraded by disturbances accumulating over time even with no physical change to the environment, while tasks driven by dynamic-object reflections (activity recognition) suffer less; the authors release datasets and call for time to be treated as a design and test factor. Key finding: temporal drift, not only spatial domain shift, is a first-order limit on CSI sensing validity. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that no quantitative drift magnitude is stated. | **E**: Adequate — The claim is that temporal effects are a first-order limitation for CSI sensing, and the design pairs a theoretical model with longitudinal measurements on two task types, which is the combination …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Adequate — Both claims are carried by a task-type contrast grounded in new measured datasets, and the abstract states the comparison direction explicitly; absolute error values and the observation period are … | ABSTRACT_ONLY | DOI 10.1016/j.iot.2025.101634 |
| S2-424 | A Learning-Based Sequence-to-Sequence WiFi Fingerprinting Framework for Accurate Pedestrian Indoor Localization Using Unconstrained RSSI | Wang, Yingying; Cheng, Hu; Meng, Max Q.‐H. | 2025 | IEEE Internet of Things Journal | journal article | Refereed (journal) | Pedestrian indoor localization from unconstrained Wi-Fi RSSI in general environments — a dense small office and a sparse university campus — supporting location-based services without a GPS analogue. | Mixed — evaluation on open-access datasets from two sites plus further real-world experiments on the CUHK campus testing statistical consistency. | Wi-Fi Sensing — the problem is that RSSI fingerprinting research relies on few constrained devices and single-timestamp samples, which does not transfer to everyday deployments with hundreds of access points of unknown position. | A learning-based sequence-to-sequence framework that treats RSSI measured across multiple timestamps as a sequence fingerprint, discards access points sensed in only limited timestamps, and applies 1-D feature extractors to regress a location sequence, with collection code and data released. | The method outperforms state-of-the-art baselines on the two open-access datasets and campus experiments demonstrate statistical consistency. Key finding: filtering low-coverage access points and modelling RSSI as a temporal sequence yields accurate localization with unconstrained, unlabelled AP sets. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that no error value appears in the abstract. | **E**: Adequate — The claim is state-of-the-art accuracy under unconstrained AP conditions, and the design evaluates on two contrasting sites plus an additional real-world campaign, which matches the generality being …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — No localization error, percentile or baseline margin is quoted, so the superiority claim and the statistical-consistency claim cannot be sized from the inspected text. | ABSTRACT_ONLY | DOI 10.1109/jiot.2025.3583742 |
| S2-425 | Through-Wall Imaging Based On WiFi Channel State Information | Strohmayer, Julian; Sterzinger, Rafael; Stippel, Christian; Kampel, Martin | 2024 | Proceedings - International Conference on Image Processing | conference paper | Refereed (conference) | Through-wall visual monitoring of indoor spaces using commodity Wi-Fi CSI, intended to improve interpretability and enable image-based downstream tasks such as visual activity recognition. | Testbed/experiment — an ablation study on architecture configuration plus quantitative and qualitative assessment of the reconstructed images. | Wi-Fi Sensing — the problem is that CSI is hard to interpret and cannot be consumed by vision pipelines, so the work translates CSI into images in through-wall scenarios. | A multimodal variational autoencoder adapted for the CSI-to-image cross-modal translation, with an architecture ablation over configurations. | The abstract reports that the ablation and the image assessment demonstrate viability and practical potential, with no metric value or comparison. Key finding: a multimodal VAE can synthesize viewable images from through-wall CSI, but the reported support is qualitative. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that neither image-quality metrics nor reconstruction accuracy is quantified. | **E**: Adequate — The claim is viability of CSI-to-image translation in through-wall settings, and the design includes an architecture ablation plus quantitative and qualitative image assessment, which is …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — The assessment is described but no metric, value or baseline is quoted in the abstract, so the reported viability cannot be checked. | ABSTRACT_ONLY | DOI 10.1109/icip51287.2024.10647775 |
| S2-426 | A High-Efficient Wi-Fi-Based Cross-Domain Recognition Framework Using Multisource Domain Adaptation for Single-Transceiver Scenarios | Jiao, Wanguo; Du, Wei; Zhang, Changsheng; Suo, Long | 2025 | IEEE Sensors Journal | journal article | Refereed (journal) | Wi-Fi CSI action recognition in homes equipped with only a single transceiver pair, evaluated on the public Widar3.0 dataset. | Testbed/experiment — evaluation on Widar3.0 in single-link cross-location and cross-orientation settings with reported accuracy and complexity. | Wi-Fi Sensing — the problem is that cross-domain recognition methods assume multiple Wi-Fi transceivers, which is uncommon in daily life, so accuracy must be preserved in a single-transceiver setting at lower complexity. | A framework combining recursive-plot CSI sample enhancement, a lightweight convolutional network with spatial attention for initial domain-invariant features, dedicated sub-networks for fine-grained features, and multisource domain adaptation that aligns the target with each source and regularises outputs across multiple classifiers. | 92.6% accuracy for cross-location and 90.2% for cross-orientation recognition in single-link scenarios, with reduced complexity. Key finding: multisource alignment with per-source regularisation retains cross-domain accuracy when only one transceiver link is available. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that evaluation uses one dataset only. | **E**: Adequate — The claim is accuracy preservation in a single-transceiver regime, and the design evaluates the two shift types that regime must handle, reporting accuracy and complexity, which fits the claim.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Adequate — Both conditions are quantified (92.6% and 90.2%) and complexity reduction is claimed alongside, giving a checkable account; variance and baseline values are not in the abstract. | ABSTRACT_ONLY | DOI 10.1109/jsen.2025.3540664 |
| S2-427 | Poison to Cure: Privacy-preserving Wi-Fi Multi-User Sensing via Data Poisoning | Hu, Jingzhi; Li, Xin; Gan, Jin; Luo, Jun | 2025 | ACM Annual International Conference on Mobile Computing and Networking (MobiCom) | conference paper | Refereed (conference) | Wi-Fi human sensing in multi-user settings where private activities (password entry, intimate interactions) can be inferred, under the constraint that hardware and firmware may not be modified. | Testbed/experiment — extensive evaluations of the poisoning framework, including the harsh cases where the sensing model is confidential and/or preceded by data cleansing. | Wi-Fi Sensing — the problem is semantic-level privacy: existing countermeasures need hardware/firmware changes and only protect at user granularity, so private activities must be hidden while regular ones remain sensable. | Poison2Cure, which feeds poisoned training data from privacy-sensitive users into the sensing neural model so that only private-activity sensing degrades, with compatibility to any underlying hardware and no assumption of model access. | Reduces accuracy for private activities by over 76% while keeping regular-activity accuracy largely intact. Key finding: training-data poisoning can achieve activity-level rather than user-level privacy protection without touching Wi-Fi hardware. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the residual loss of regular-activity accuracy is described only as ‘largely intact’. | **E**: Adequate — The claim is selective degradation of private-activity sensing, and the design evaluates both privacy-sensitive and regular activities, including the confidential-model and data-cleansing conditions …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — The privacy side is quantified (over 76% reduction) but the utility side is only described qualitatively as largely intact, and no metric, dataset or base rate is given, so the trade-off cannot be … | ABSTRACT_ONLY | DOI 10.1145/3680207.3723459 |
| S2-429 | OpenFi: Open-Set WiFi Human Sensing via Virtual Embedding Confidence-Aware | Liu, Han; Xi, Liang; Wei, Wang; Zhang, Fengbin; Haas, Zygmunt J. | 2024 | IEEE Transactions on Network Science and Engineering | journal article | Refereed (journal) | Wi-Fi CSI human sensing — identification, activity recognition and sign-language recognition — deployed in environments not seen during training. | Testbed/experiment — extensive experiments across diverse datasets covering several sensing tasks, evaluated with open-set detection metrics (FPR95 and OSCR). | Wi-Fi Sensing — the problem is open-set deployment: systems trained in closed-known environments mis-handle unknown CSI patterns produced by unseen environments, reflection and interference. | OpenFi, which generates virtual embeddings to simulate a realistic open-set feature space and minimises empirical and open-set risk jointly so that unknown CSI patterns are recognised as unknown. | Improvements of up to 27% in FPR95 and 10.26% in OSCR over comparators, on human identification, activity recognition and sign-language tasks. Key finding: simulated open-set embeddings let closed-set CSI models reject unknown patterns reliably. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the headline gains are reported as maxima across tasks. | **E**: Adequate — The claim is open-set recognition across several sensing tasks, and the design evaluates on multiple datasets and tasks using the standard open-set metrics, which fits the claim.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Adequate — Two task-appropriate metrics are quantified (up to 27% FPR95 and 10.26% OSCR gain) with the dataset spread named; per-task values and variance are not in the abstract. | ABSTRACT_ONLY | DOI 10.1109/tnse.2024.3496496 |
| S2-430 | Wi-GR: Wi-Fi-Based Gait Recognition Using Multi-Part Velocity Profile | Chen, Hao; Wang, Penghao; Hu, Jingyang; Li, Feng; Jiang, Hongbo; Li, Minglu; Liu, Chao | 2025 | IEEE Transactions on Mobile Computing | journal article | Refereed (journal) | Privacy-preserving gait-based user recognition for indoor intrusion detection and smart homes, using a single commodity Wi-Fi link measured in a meeting room, corridor and lobby. | Testbed/experiment — numerous experiments in three named indoor environments for 30 persons and two-person recognition scenarios. | Wi-Fi Sensing — the problem is that prior gait-recognition work relies on abstract, hard-to-interpret features or on multiple Wi-Fi links, whereas a single link must yield interpretable gait features. | Wi-GR: a multi-path gait signal model relating CSI to gait motion, a gait signal separation and enhancement step against external non-target and internal multi-part reflections, and MUSIC-based (single-person) and GAN-based (multi-person) multi-part velocity profile generation. | Single-person recognition accuracies of 95.3%, 94.0% and 93.2% for 30 persons in the meeting room, corridor and lobby respectively, and 88.3% average accuracy for two-person recognition. Key finding: physically modelled, interpretable gait features from one link match multi-link abstract-feature systems and degrade only moderately in two-person settings. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the two-person result is not broken down by environment. | **E**: Adequate — The claim is interpretable single-link gait recognition, and the design measures three environments with 30 participants plus a two-person condition, which is adequate for the generality asserted.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the gait …; **A**: Adequate — Per-environment accuracies and the two-person average are given explicitly, so the main conclusion is checkable; baseline comparisons and variance are not quantified in the abstract. | ABSTRACT_ONLY | DOI 10.1109/tmc.2025.3581549 |
| S2-432 | Towards Environment-Independent Activity Recognition Using Wi-Fi CSI with an Encoder-Decoder Network | Sugimoto, Yu; Rizk, Hamada; Uchiyama, Akira; Yamaguchi, Hirozumi | 2023 | Workshop on Body-Centric Computing Systems (BodySys) | conference paper | Refereed (conference) | Device-free human activity recognition with Wi-Fi CSI for healthcare, smart-home and security use, required to work in environments not seen during training. | Testbed/experiment — CSI collected for six activities by three participants in four distinct environments, with held-out-environment evaluation. | Wi-Fi Sensing — the problem is environment dependence: CSI carries layout-specific factors, so a model trained in one or more environments must remain accurate in unseen ones. | A multi-task learning system built on an encoder–decoder network whose encoder is trained to suppress environment-dependent factors and produce an environment-invariant representation. | Average accuracy of 80% for environment-independent recognition, and a minimum margin of 6% over environment-specific models in limited-data cases. Key finding: multi-task encoder–decoder training yields cross-environment invariance that beats per-environment models when data are scarce. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the 80% average hides per-environment variation. | **E**: Adequate — The claim is invariance to unseen environments, and the design holds out four distinct environments with three participants, comparing against environment-specific models, which is the comparison …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — An average accuracy and a minimum margin are given, but per-environment values, class counts and variance are absent, so the homogeneity of the reported 80% cannot be judged from the abstract. | ABSTRACT_ONLY | DOI 10.1145/3597061.3597261 |
| S2-433 | Ensemble Learning based WiFi Sensing using Spatially Distributed TX-RX Links | Fahad, Nafeez; Touhiduzzaman, Md; Bulut, Eyuphan | 2025 | 2012 International Conference on Computing, Networking and Communications (ICNC) | conference paper | Refereed (conference) | Wi-Fi CSI activity recognition in environments instrumented with multiple transmitter–receiver pairs placed at different angles and viewpoints. | Testbed/experiment — experimental evaluation using limb-activity datasets collected from six different TX–RX pairs. | Wi-Fi Sensing — the problem is that most systems fail to exploit the complementary information available from multiple TX–RX links in one environment. | An aggregated weighted ensemble learning method that fuses CSI models trained on spatially distributed TX–RX pairs, weighting each link’s contribution by its reliability. | 90% accuracy, reported as higher than the individual base models and higher than a model trained on the combined dataset. Key finding: weighted link-level ensembling exploits angular diversity better than pooling all links into one training set. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the six-link dataset and the number of activities are not described beyond the link count. | **E**: Adequate — The claim is that weighted ensembling beats both single-link models and pooled training, and the design compares exactly those three arrangements on a six-link dataset, which fits the claim.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — Only the ensemble accuracy (90%) is quantified; the figure for the pooled-data model and the base models, which the key finding depends on, are not given in the abstract. | ABSTRACT_ONLY | DOI 10.1109/icnc64010.2025.10993928 |
| S2-434 | FallDeWideo: Vision-Aided Wireless Sensing Dataset for Fall Detection with Commodity Wi-Fi Devices | Cai, Zhijie; Chen, Ting-Wei; Zhou, Fujia; Cui, Yuanhao; Li, Hang; Li, Xiaoyang; Zhu, Guangxu; Shi, Qingjiang | 2023 | ACM MobiCom Workshop on Integrated Sensing and Communications Systems (ISACom) | conference paper | Refereed (conference) | Fall detection for elderly care in commodity Wi-Fi deployments, where an interpretable risk signal is wanted rather than a bare binary alarm. | Testbed/experiment — a multi-modal dataset of simultaneous Wi-Fi CSI recordings and videos over several event types, with a trained benchmark model. | Wi-Fi Sensing — the problem is that fall detection is treated purely as binary classification, which yields an opaque result with no pose-level interpretation. | A CSI-plus-video dataset with a benchmark pipeline in which a CSI-based human pose estimation model is trained under video supervision and its pose output drives fall decision-making, with code and data released. | The reported outcome is the dataset and a benchmark pipeline that detects falls attached to an estimated pose rather than an alarm, with no accuracy figure in the abstract. Key finding: video supervision can transfer pose structure into CSI-only inference, making fall detection explainable. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the benchmark’s fall-detection accuracy is not stated. | **E**: Adequate — The claim is that a multi-modal dataset plus video-supervised pose estimation yields interpretable fall detection, and the design provides the paired dataset and a working benchmark, which is …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — The abstract states the pipeline works but gives no detection accuracy, pose error or comparison against the binary-classification baselines it criticises, so the reported support cannot be sized. | ABSTRACT_ONLY | DOI 10.1145/3615984.3616501 |
| S2-435 | CRPF-QC: An Efficient CSI Recurrence Plot-Based Framework for Queue Counting | Guo, Yufan; Fei, Rong; Li, Junhuai; Wan, Yuxin; Yang, Chenyu; Zhao, Zhongqi; Khan, Majid Habib; Li, Mingyue | 2024 | IEEE Internet of Things Journal | journal article | Refereed (journal) | Queue counting in indoor public spaces from Wi-Fi CSI, including dynamic crowd flow at Fresnel-zone boundaries rather than only static counts. | Testbed/experiment — intensive evaluations of the framework, with a static model and a Fresnel-zone-based dynamic model reported for two scenarios. | Wi-Fi Sensing — the problem is that queue-counting methods are fragile to external factors and rely on ideal test environments, and static counts miss people entering and exiting. | CRPF-QC: a transformation module that converts CSI into recurrence plots using inter-timestamp signal variation as the feature unit, preserving amplitude and phase relations between any two times, and a recognition module combining a two-layer CNN with one LSTM layer, extended by a Fresnel-zone dynamic model that updates counts as people enter or leave. | The dynamic model attains 100% accuracy in both evaluated scenarios while outperforming traditional queue-counting methods with a deliberately small network. Key finding: recurrence-plot encoding plus a Fresnel-zone update rule handles dynamic queuing crowds. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the two scenarios and their crowd sizes are not described, and a 100% figure is reported without variance. | **E**: Adequate — The claim is robustness to dynamic environmental change in queue counting, and the design evaluates a static and a dynamic model on stated scenarios, which addresses the claimed weakness.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — A perfect 100% accuracy is reported for two unnamed scenarios with no baseline values, crowd-size range or variance, so the result cannot be scrutinised from the abstract. | ABSTRACT_ONLY | DOI 10.1109/jiot.2024.3419181 |
| S2-438 | Conservative Interference Injection to Minimize Wi-Fi Sensing Privacy Risks and Bandwidth Loss | Sharma, Aryan; Wang, Haoming; Mishra, Deepak; Seneviratne, Aruna Prasad | 2025 | Future Internet | journal article | Refereed (journal) | Counter-surveillance in commercial WLAN deployments (including 802.11bf-era and 6G sensing), where an attacker could use CSI to infer activity such as keyboard typing. | Mixed — an analytical extension of Bianchi’s CSMA/CA model relating channel contention to available CSI, empirically verified, plus over-the-air experiments with commercial off-the-shelf hardware. | Wi-Fi Sensing — the problem is that defending privacy by suppressing sensing usually costs bandwidth, so the question is how little CSI rate is needed to sense an activity and how much must be removed to stop it. | A model quantifying the minimum CSI data rate required to sense an activity, an extension of Bianchi’s model linking contention to accessible CSI, and a contention-based interference-injection defence that lowers CSI rate while preserving channel bandwidth. | Keystroke-recognition detection accuracy quantified against CSI sensing data rate, and the contention-based defence raises the chance of evading undesired keystroke recognition by around 70% while maintaining bandwidth. Key finding: conservative interference injection degrades sensing without the bandwidth penalty of jamming. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the residual accuracy of legitimate sensing under interference is not quantified. | **E**: Adequate — The claim is that a modelled link between contention and CSI rate can be exploited as a defence, and the design verifies the model empirically and validates the defence on hardware, which supports an …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the Bianchi …; **A**: Adequate — A quantified effect (about 70% higher evasion) is paired with a bandwidth constraint, both tied to a named analytical model; the exact test set-up and uncertainty are not in the abstract. | ABSTRACT_ONLY | DOI 10.3390/fi17010020 |
| S2-439 | Multi-Feature Unsupervised Domain Adaptation (M-FUDA) Applied to Cross Unaligned Domain-Specific Distributions in Device-Free Human Activity Classification | Hassan, Muhammad Abul; Kelsey, Tom | 2025 | Sensors | journal article | Refereed (journal) | Device-free human activity recognition from Wi-Fi CSI deployed onto unseen users, new environments and different atmospheric conditions (times of day). | Testbed/experiment — experiments on three public CSI datasets with a preprocessing module converting CSI to image-like inputs, compared against baselines. | Wi-Fi Sensing — the problem is that cross-domain HAR systems break on unseen users, environments and scalability, because the surroundings induce dissimilar CSI variation at different times of day. | A multi-feature unsupervised multi-source domain adaptation technique that aligns diverse source distributions with target-domain variation, reusing public datasets whose domains differ in user, environment or atmosphere. | Average micro-F1 of 81% for cross-user, 76% for cross-user plus cross-environment, and 73% for cross-atmospheric tasks, each above the baselines. Key finding: multi-source alignment across feature modalities degrades gracefully as the number of shifted factors grows. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the three public datasets are not named and the atmospheric condition is only characterised by time of day. | **E**: Adequate — The claim is that unsupervised multi-source alignment handles three distinct shift types, and the design reports each shift type separately on three public datasets against baselines, which fits the …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Adequate — Three named metrics map onto the three claimed shift conditions with baseline comparison stated, giving a checkable account; per-dataset values and variance are not in the abstract. | ABSTRACT_ONLY | DOI 10.3390/s25061876 |
| S2-440 | WiFi Sensing System Deployment in Vehicular Tunnels for Environmental Safety Monitoring | Li, Junye; Sharma, Aryan; Mishra, Deepak; Ascone, Lionel; Seneviratne, Aruna Prasad | 2025 | IEEE Internet of Things Journal | journal article | Refereed (journal) | Environmental safety monitoring of urban vehicular tunnels (temperature and fire) using low-cost embedded IoT Wi-Fi devices, as an alternative to cameras and thermal sensors. | Field/empirical — a long-term deployment in an urban underwater tunnel for temperature monitoring, plus two fire experiments with a small-scale bonfire and an actual vehicle fire. | Wi-Fi Sensing — the problem is that tunnel monitoring solutions are expensive and false-positive prone, so the work tests whether commodity Wi-Fi sensing can monitor ambient temperature and fire events in situ. | A deployed Wi-Fi sensing system that regresses tunnel temperature from signal features over a long-term deployment, fits a linear-regression fire-intensity model, and runs a low-complexity classifier on-device for fire-event detection. | Temperature monitored to an error of at most 0.4 °C over the long-term deployment; the empirical fire-intensity model reaches a coefficient of determination of 0.76 in the bonfire experiment; fire-event detection is validated with a low-complexity classifier running locally. Key finding: commodity Wi-Fi sensing can serve as a tunnel safety monitor for temperature and fire events in a real deployment. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the vehicle-fire condition is described qualitatively while the quantitative fit comes from the small-scale bonfire. | **E**: Adequate — The claim is feasibility of in-situ tunnel monitoring, and the design is a long-term field deployment plus two controlled fire experiments including a real vehicle fire, which is the strongest …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Adequate — Quantified outcomes (≤0.4 °C error, R² = 0.76) are tied to named experiments and a working local classifier; uncertainty intervals and the fire-detection accuracy are not reported in the abstract. | ABSTRACT_ONLY | DOI 10.1109/jiot.2025.3584584 |
| S2-441 | WiCAL: Accurate Wi-Fi-Based 3D Localization Enabled by Collaborative Antenna Arrays | Wang, Fuhai; Li, Zhe; Xiong, Rujing; Mi, Tiebin; Qiu, Robert C. | 2025 | IEEE Journal on Selected Areas in Communications | journal article | Refereed (journal) | 3-D localization and angle estimation in next-generation Wi-Fi networks built from commercial access points and devices with multiplexed uniform rectangular arrays. | Testbed/experiment — validation using 3 × 4 uniform rectangular arrays in the 5.2 GHz band, with intra-array and inter-array measurements. | Wi-Fi Sensing — the problem is that accurate AoA-based localization is blocked by inter-antenna phase offsets from RF-chain multiplexing and by limited aperture, so the work asks whether cooperative arrays can supply coherent gain. | WiCAL: a three-stage fine-grained phase alignment scheme across multiplexed RF chains, bidirectional spatial smoothing MUSIC for AoA estimation under correlated interference, and inter-array synchronisation that forms a virtual large-scale array for direct position determination. | Median AoA estimation errors of 1° in elevation and 1.5° in azimuth under intra-array coherent processing, and 15.6 cm median localization error using two arrays, outperforming state-of-the-art methods. Key finding: phase alignment plus cooperative arrays turn commodity multiplexed arrays into a high-resolution localization instrument. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that results are for a fixed 5.2 GHz configuration with two arrays. | **E**: Adequate — The claim is centimetre-level localization from cooperative commodity arrays, and the design measures angle and position errors on a built prototype at the wavelength scale the claim concerns, which …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Adequate — Median errors are reported for both processing modes with the hardware configuration named, so the conclusion is checkable; dispersion beyond the median and baseline values are not given. | ABSTRACT_ONLY | DOI 10.1109/jsac.2025.3584540 |
| S2-442 | Towards a Quantitative Analysis of CSI for AI/ML Based Sensing | Tonini, Elena; Gringoli, Francesco; Cigno, Renato Lo; Cominelli, Marco | 2025 | IEEE Wireless Communications and Networking Conference | conference paper | Refereed (conference) | CSI sensing as an element of ISAC operations, specifically characterizing the long-term behaviour, stability and stochastic properties of CSI across propagation scenarios. | Analytical — a framework for comparing CSI collected in different scenarios and quantifying their difference, applied to explain accuracy differences between experiments with a published CNN-based localization method. | Wi-Fi Sensing — the problem is that the literature optimises AI models on CSI while almost nobody characterises CSI itself, so the potential and limits of CSI sensing remain unquantified. | A comparison framework that quantifies the difference between CSIs measured in different scenarios and relates that difference to the behaviour of an existing CNN localization pipeline. | The abstract reports that quantitative CSI analysis is possible and that it explains accuracy differences between distinct experiments, without stating any value. Key finding: scenario-level CSI dissimilarity is measurable and accounts for observed sensing-accuracy gaps, but no quantitative result is given in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the paper positions itself as a first attempt and reports no numbers in the abstract. | **E**: Limited — The claim is that a CSI comparison framework explains accuracy differences, but the abstract names no measurement campaign size, no scenario count and no reproduction of the referenced CNN …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — No metric, value or comparison appears in the abstract, so whether the framework quantitatively explains the observed gaps cannot be assessed from the accessible text. | ABSTRACT_ONLY | DOI 10.1109/wcnc61545.2025.10978183 |
| S2-443 | Rethinking RSSI for WiFi sensing | Wang, Zhili; Zhang, J Junyi; Wu, Kai; Guo, Y. Jay | 2026 | npj Wireless Technology | journal article | Refereed (journal) | Bistatic passive tracking and motion sensing on commodity Wi-Fi network interface cards, positioned as an alternative when CSI access is unavailable or fine-grained CSI is privacy-sensitive. | Testbed/experiment — experiments on commodity NICs, benchmarking RSSI-derived tracking against a typical CSI-based method, plus an RSSI-only gesture-recognition demonstration. | Wi-Fi Sensing — the problem is that RSSI is dismissed as too coarse for sensing, so the work asks whether RSSI can be given a physical, energy-domain interpretation that preserves motion cues. | WiRSSI: a CSI-power-based formulation modelling RSSI as an energy-domain observable that retains Doppler, AoA and delay cues, with a single transmitter, one three-antenna receiver exploiting antenna diversity against the mirror symmetry of real-valued RSSI, and joint time–space spectral analysis mapping AoA and delay to regularised trajectories. | Median and 90th-percentile XY errors of 0.825 m and 1.509 m, against 0.562 m and 1.047 m from a typical CSI-based method, plus working RSSI-only gesture recognition. Key finding: RSSI supports practical passive sensing with a modest accuracy penalty relative to CSI, and loses to it on this task. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the gesture-recognition demonstration is reported without figures. | **E**: Adequate — The claim is bounded — RSSI can serve as a complementary sensing option — and the design benchmarks it directly against a CSI method on the same task, which supports exactly that bounded claim.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Adequate — Errors are given as median and 90th percentile for both the proposed method and the CSI comparator, so both central tendency and tail behaviour are checkable; the gesture condition is reported only … | ABSTRACT_ONLY | DOI 10.1038/s44459-026-00053-y |
| S2-463 | A CSI-Based Multi-Environment Human Activity Recognition Framework | Alsaify, Baha A.; Almazari, Mahmoud M.; Alazrai, Rami; Alouneh, Sahel; Daoud, Mohammad I. | 2022 | Applied Sciences | journal article | Refereed (journal) | Passive, sensor-free human activity recognition in residential rooms, with recognition required to survive a change of environment. | Testbed/experiment — measurements collected in two different environments, each with several activities performed by multiple subjects, reported as an average recognition accuracy. | Wi-Fi Sensing — the problem is that CSI activity signatures change with the room, so a recognition pipeline must be built from denoising through segmentation and feature selection to remain accurate across environments. | A five-stage pipeline: denoising of CSI, a segmentation algorithm that isolates the activity-bearing signal portion, a second denoising pass, feature extraction with feature selection, and an SVM classifier over OFDM subcarrier CSI. | An average activity recognition accuracy of 91.27% across the two environments. Key finding: careful segmentation plus feature selection lets a classical SVM pipeline retain high accuracy when the environment changes. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the average is not broken down per environment. | **E**: Adequate — The claim is multi-environment recognition, and the design collects data in two environments with multiple subjects and reports recognition accuracy, which is proportionate to that claim.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the stage …; **A**: Limited — A single average accuracy is given with no per-environment breakdown, no baseline comparison and no variance, so the cross-environment claim cannot be sized from the abstract. | ABSTRACT_ONLY | DOI 10.3390/app12020930 |
| S2-464 | Human Activity Recognition based on Wi-Fi CSI Data -A Deep Neural Network Approach | Zhuravchak, Andrii; Kapshii, Oleg; Pournaras, Evangelos | 2022 | Procedia Computer Science | conference paper | Refereed (conference) | Human activity recognition from Wi-Fi CSI for safety and security applications, reusing existing routers instead of vision hardware, with a realistic data-collection setting. | Testbed/experiment — a full acquisition-to-classification pipeline, a study of how hardware configuration affects CSI, and a comparison of two deep learning classifiers on a publicly released dataset. | Wi-Fi Sensing — the problem is that CSI HAR evaluations often use unrealistic collection protocols, so the work builds a pipeline whose collection is embedded in real life and compares classifier families under that protocol. | A complete CSI HAR pipeline comparing InceptionTime and LSTM-based classification, preceded by an analysis of hardware configuration effects on CSI and a novel data-collection process, with source code and dataset released for reproducibility. | The abstract reports the pipeline and the comparison, and states that code and data are released, without any accuracy value. Key finding: a reproducible, real-life collection protocol with two modern deep classifiers provides a fair comparison baseline, but no outcome numbers appear in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that neither classifier is reported as better and no metric value is stated. | **E**: Adequate — The claim is about pipeline realism and comparative classifier behaviour, and the design provides a documented collection protocol, hardware-configuration analysis and both models with released code, …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the two …; **A**: Not reported — The abstract describes what was compared but states no accuracy, no winner and no uncertainty, so no outcome claim can be checked from the accessible portion. | ABSTRACT_ONLY | DOI 10.1016/j.procs.2021.12.211 |
| S2-466 | SenseFi: A library and benchmark on deep-learning-empowered WiFi human sensing | Yang, Jianfei; Chen, Xinyan; Zou, Han; Lu, Chris Xiaoxuan; Wang, Dazhuo; Sun, Sumei; Xie, Lihua | 2023 | Patterns | journal article | Refereed (journal) | Deep-learning-based Wi-Fi human sensing across several hardware platforms and datasets, positioned as the reference benchmark for the field. | Mixed — a review of progress from hardware platforms to sensing algorithms, plus extensive benchmark experiments over multiple datasets and platforms. | Wi-Fi Sensing — the problem is that no comprehensive public benchmark for deep learning in Wi-Fi sensing exists, unlike in visual recognition, so methods cannot be compared on common ground. | SenseFi: an open-source library and benchmark that evaluates deep-learning models across distinct sensing tasks, WiFi platforms, recognition accuracy, model size, computational complexity and feature transferability. | Models are compared on accuracy, size, complexity and transferability, and the results are distilled into guidance on model design, learning strategy and training technique; no numeric value appears in the abstract. Key finding: a common benchmark exposes accuracy-versus-cost and transferability trade-offs that per-paper evaluations hide. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the number of datasets, platforms and models is not stated. | **E**: Adequate — The claim is a comprehensive benchmark, and the design evaluates models on the stated axes across multiple datasets and platforms with a released library, which substantiates a benchmark claim.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — The evaluation axes and the guidance are named, but no value, dataset count or model count is reported in the abstract, so the benchmark’s coverage cannot be sized from the inspected text. | ABSTRACT_ONLY | DOI 10.1016/j.patter.2023.100703 |
| S2-467 | A Comprehensive Survey on Wi-Fi Sensing for Human Identity Recognition | Duan, Pengsong; Diao, Xianguang; Cao, Yangjie; Zhang, Dalong; Zhang, Bo; Kong, Jinsheng | 2023 | Electronics | journal article | Refereed (journal) | Wi-Fi sensing for human identity recognition, spanning single-target and multi-target identification in human–computer interaction settings. | Survey — a structured review that compares Wi-Fi sensing with other identity technologies, walks through the sensing pipeline, and classifies state-of-the-art approaches by strategy. | Wi-Fi Sensing — the problem is that identity-recognition work is scattered across pattern-based, model-based and deep-learning strategies for single targets and direct versus separated strategies for multiple targets, without an organising account. | A taxonomy-driven survey: pipeline stages (acquisition, preprocessing, feature extraction, classification) plus three single-target approach families and two multi-target approach families, closing with future directions on transfer learning, multi-target recognition and unified datasets. | The deliverable is the taxonomy and the comparative positioning rather than an outcome metric. Key finding: identity recognition splits cleanly into three single-target and two multi-target strategy families whose open problems are transfer across people, multi-target robustness and dataset unification. | Not accessed — the abstract reports no search strategy, database set or corpus size, and the sections that would hold them lie outside ABSTRACT_ONLY access. | **E**: Limited — The claim is a comprehensive account of a research area, but the abstract names no search procedure, corpus size or inclusion rule, so the coverage basis cannot be shown to support comprehensiveness …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Not reported — A survey is assessed on the transparency and completeness of its coverage; the abstract names the classifications but no corpus count, no per-category mapping and no comparison criteria, so the … | ABSTRACT_ONLY | DOI 10.3390/electronics12234858 |
| S2-468 | Multi-WiIR: Multi-User Identity Legitimacy Authentication Based on WiFi Device | Wei, Zhongcheng; Dong, Yanhu | 2024 | Future Internet | journal article | Refereed (journal) | Wi-Fi-based identity-legitimacy authentication for home and office security, where untrained illegitimate users would otherwise be classified as enrolled users. | Testbed/experiment — walking-pattern CSI captured from users, with experiments on the effect of the number of legitimate individuals on accuracy. | Wi-Fi Sensing — the problem is that identity classifiers treat intruders as if they were enrolled, and existing legitimacy-authentication systems support only a single user. | Multi-WiIR: a multi-branch deep network (WiIR-Net) extracting per-user features from walking patterns, followed by one binary classifier per user whose output is compared to a predefined threshold to decide legitimacy. | Legitimacy recognition for scenarios with up to four users at 85.11% accuracy with low latency, and an experimental characterisation of how the number of legitimate users affects accuracy. Key finding: per-user binary thresholding scales legitimacy authentication beyond single-user systems but loses accuracy as the enrolled population grows. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that only the four-user condition carries a reported figure. | **E**: Adequate — The claim is multi-user legitimacy authentication, and the design varies the number of legitimate individuals and measures accuracy in each condition, which is the sensitivity the claim requires.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — One accuracy figure (85.11% at four users) is given without the values for smaller populations that the effect study measured, and no baseline or variance is reported, so the degradation pattern … | ABSTRACT_ONLY | DOI 10.3390/fi16040127 |
| S2-469 | Wi-MIR: A CSI Dataset for Wi-Fi Based Multi-Person Interaction Recognition | Islam, Md Shafiqul; Kabir, M. Humayun; Hasan, Md. Ali; Shin, Wonjae | 2024 | IEEE Access | journal article | Refereed (journal) | Wi-Fi CSI recognition of multi-person interactions (bowing, conversation, exchanging objects, helping stand up or walk, touching) in an indoor environment. | Testbed/experiment — a dataset of 3740 trials over seventeen interactions collected from eleven human pairs with three transmit and three receive antennas, plus a CNN benchmark and a comparison against an existing public dataset. | Wi-Fi Sensing — the problem is that the field is dominated by single-user activity recognition, and multi-person interaction recognition has stalled for lack of public datasets and because of signal-complexity issues. | A CSI dataset captured with 3×3 antennas and 270 subcarriers at 950 Hz, released publicly, together with CSI-IRNet, a lightweight attention-based deep model that suppresses irrelevant signal components for multi-person interaction recognition. | The dataset yields superior recognition performance to an existing public dataset, attributed to more subcarriers, higher sampling rate and more diverse interactions; the abstract gives no accuracy value. Key finding: richer CSI capture (270 subcarriers at 950 Hz) materially improves multi-person interaction recognition over prior public data. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the comparison is described qualitatively with no accuracy figure. | **E**: Adequate — The claim is that a richer dataset enables better multi-person interaction recognition, and the design provides a large labelled collection over eleven pairs plus a benchmark comparison on both …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the capture …; **A**: Limited — The superiority statement is qualitative and no accuracy, per-class result or variance is reported, so the dataset effect cannot be sized from the abstract. | ABSTRACT_ONLY | DOI 10.1109/access.2024.3395173 |
| S2-470 | WiFi-Based Human Sensing With Deep Learning: Recent Advances, Challenges, and Opportunities | Ahmad, Iftikhar; Ullah, Arif; Choi, Wooyeol | 2024 | IEEE Open Journal of the Communications Society | journal article | Refereed (journal) | Deep-learning-empowered Wi-Fi human sensing in indoor environments — healthcare, smart homes, security, industry and offices — covering both physical-layer inputs and downstream tasks. | Survey — a comprehensive literature review covering physical-layer parameters (RSSI, CSI, AoA, Doppler shift, FMCW radar), preprocessing stages, and DL-assisted tasks. | Wi-Fi Sensing — the problem is that model-based sensing has limited accuracy and high complexity, so the survey consolidates what deep learning has changed and where its open challenges lie. | A structured survey that first fixes the physical-layer vocabulary and preprocessing pipeline, then reviews DL-based activity recognition, movement tracking, fall detection, single- versus multi-task classification, crowd monitoring, localization, gait recognition and pose estimation. | The deliverable is the task-level synthesis and the challenge list rather than a metric. Key finding: deep learning has produced measurable robustness gains over model-based sensing across a wide task set, with complexity and data requirements as the standing obstacles. | Not accessed — the abstract reports no search strategy, database set or corpus size, and the sections that would hold them lie outside ABSTRACT_ONLY access. | **E**: Limited — The claim is a comprehensive literature survey, but the abstract names no search procedure or corpus, so from the inspected text the coverage cannot be shown to support the comprehensiveness claimed.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Not reported — The abstract lists the reviewed task areas but reports no corpus size, no comparison criteria between methods and no quantified trend, so a coverage-proportionality judgment is not supportable from … | ABSTRACT_ONLY | DOI 10.1109/ojcoms.2024.3411529 |
| S2-472 | WiFi-Based Human Identification with Machine Learning: A Comprehensive Survey | Mosharaf, Manal; Kwak, Jae B.; Choi, Wooyeol | 2024 | Sensors | journal article | Refereed (journal) | Wi-Fi-based human identification with machine learning for healthcare, academia and security, including poor lighting, occlusion and non-line-of-sight conditions. | Survey — a comprehensive review of recent advances and practical implementations, covering ML models, system overviews, methods, system evaluation and future trends. | Wi-Fi Sensing — the problem is that identification must work where vision fails (occlusion, poor light, NLOS), and the ML approaches that exploit CSI fluctuations are scattered and unequally evaluated. | A structured survey that organises ML models for CSI-based identification, describes system architectures and methods, and discusses evaluation practice and limitations before charting future directions. | The deliverable is the model and system synthesis plus an account of the field’s limitations. Key finding: ML on WiFi signal fluctuations has advanced identification accuracy substantially, but evaluation practice and deployment conditions remain the field’s weak points. | Not accessed — the abstract reports no search strategy, database set or corpus size, and the sections that would hold them lie outside ABSTRACT_ONLY access. | **E**: Limited — The claim is a comprehensive survey of ML-based Wi-Fi identification, but the abstract names no search procedure, corpus size or inclusion criteria, so its coverage basis is not inspectable.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Not reported — The abstract states that system evaluation is covered but reports no aggregated accuracy range, no corpus count and no comparison criteria, so the survey’s assessment cannot be appraised from the … | ABSTRACT_ONLY | DOI 10.3390/s24196413 |
| S2-473 | MultiSenseX: A Sustainable Solution for Multi-Human Activity Recognition and Localization in Smart Environments | Rizk, Hamada; Elmogy, Ahmed; Rihan, Mohamed; Yamaguchi, Hirozumi | 2025 | AI | journal article | Refereed (journal) | Multi-occupant smart homes, sustainable urban spaces and healthcare monitoring, requiring simultaneous localization and activity recognition from device-free Wi-Fi CSI. | Testbed/experiment — an empirical evaluation of the multi-label, multi-view Transformer system on localization and activity-recognition tasks. | Wi-Fi Sensing — the problem is that research addresses single-user scenarios, which limits applicability in multi-user environments where several occupants must be tracked and classified at once. | MultiSenseX: a multi-label, multi-view Transformer architecture with advanced preprocessing and self-attention over CSI, framed as an alternative to sequential models for dynamic multi-user contexts. | The abstract reports superior performance in both localization and activity recognition with claimed accuracy and scalability, but states no value. Key finding: multi-view Transformer attention over CSI can carry simultaneous multi-occupant localization and activity recognition, though the reported support is qualitative. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that no dataset, occupancy level or metric value is named. | **E**: Limited — The claim is simultaneous multi-user localization and recognition, but the design is described only as an empirical evaluation with no dataset, occupancy range or metric named, so the multi-user …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — Terms such as ‘remarkable accuracy and scalability’ appear with no value, baseline or occupancy condition, so the reported outcomes cannot be checked. | ABSTRACT_ONLY | DOI 10.3390/ai6010006 |
| S2-474 | Lightweight Regularized Multi - Label Indoor Human Activity Recognition with CSI Fingerprints | Miao, Fucheng; Huang, Youxiang; Qian, Wenjie; Lu, Zhiyi; Lin, Yun; Gui, Guan | 2024 | International Conference on Wireless Communications and Signal Processing (WCSP) | conference paper | Refereed (conference) | Smart-home and smart-city indoor monitoring, with joint activity recognition and localization in multi-user environments on resource-constrained edge devices. | Testbed/experiment — comprehensive experiments on the WiMANS dataset comparing accuracy and efficiency. | Wi-Fi Sensing — the problem is multi-label learning in multi-user settings, where attention and regularisation must be added without the cost that blocks deployment on IoT sensors. | A CNN-2D model enhanced with squeeze-and-excitation modules, adaptive attention and regularisation techniques for multi-label activity and location recognition. | Reported as achieving superior accuracy and efficiency on WiMANS, without any value in the abstract. Key finding: squeeze-and-excitation attention with regularisation gives a deployable multi-label CSI model, though the comparative claim is unquantified in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that neither accuracy nor model size is reported. | **E**: Adequate — The claim is accuracy plus efficiency for edge deployment, and the design evaluates on a named public multi-user benchmark (WiMANS) against comparators, which fits that claim.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — Superior accuracy and efficiency are asserted with no metric, no parameter count and no latency figure, so the efficiency claim central to the paper cannot be assessed from the abstract. | ABSTRACT_ONLY | DOI 10.1109/wcsp62071.2024.10827309 |
| S2-475 | WiFi-Based Multiuser Identity, Location, and Activity Recognition Using InceptionTime-Attention Networks | Wang, Jindi; Al‐qaness, Mohammed A. A.; Ni, Sike; Tang, Changbing | 2025 | IEEE Sensors Journal | journal article | Refereed (journal) | Smart-home and e-healthcare monitoring where multiple users must be identified, located and their activities recognised from commodity Wi-Fi CSI. | Testbed/experiment — experiments on the public WiMANS dataset covering multiple scenarios, with wavelet denoising and sliding-window preprocessing. | Wi-Fi Sensing — the problem is that existing work focuses on single-user recognition, which is inadequate where several users occupy the same space. | An InceptionTime-Attention deep model combining inception modules with attention to capture both short- and long-term CSI patterns, preceded by wavelet denoising and sliding-window segmentation, applied to joint identification, localization and activity recognition. | Reported as effective and generalising across scenarios on WiMANS, with no accuracy value in the abstract. Key finding: inception-style multi-scale feature extraction with attention can serve three multi-user tasks at once, but the reported support is qualitative. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that per-task results and user counts are not reported. | **E**: Adequate — The claim is effectiveness across scenarios for three tasks, and the design evaluates on one named public multi-user benchmark across scenarios, which is proportionate though narrow.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the block …; **A**: Limited — No accuracy, per-task breakdown or baseline margin is given, so the effectiveness and generalisation claims cannot be checked. | ABSTRACT_ONLY | DOI 10.1109/jsen.2025.3540882 |
| S2-476 | Lightweight Two-Stream Convolution-Augmented Transformer for Multi-Task Human Activity Recognition Using Wi-Fi Sensing | Lu, Jianfei; Miao, Fucheng; Wan, Hong; Lu, Zhiyi; Huang, Youxiang; Gui, Guan | 2024 | International Conference on Robotics, Intelligent Control and Artificial Intelligence (RICAI) | conference paper | Refereed (conference) | Smart-home, security and health-monitoring indoor activity recognition on resource-constrained edge devices and IoT sensors. | Testbed/experiment — extensive experiments on the WiMANS dataset, comparing against conventional models on accuracy and real-time behaviour. | Wi-Fi Sensing — the problem is multi-label activity recognition in multi-user settings under tight compute budgets, which standard Transformer models do not meet. | LTHAT: a simplified convolutional architecture with reduced attention heads and simplified encoder layers, an adaptive attention mechanism and a Gaussian encoding module for multi-label CSI activity recognition. | Reported as outperforming conventional models on WiMANS in accuracy with real-time performance suitable for edge deployment, without numeric values. Key finding: reducing attention heads and encoder depth preserves multi-user accuracy while making Transformer-style HAR edge-deployable. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that no accuracy, parameter count or latency figure appears. | **E**: Adequate — The claim is accuracy plus real-time edge capability, and the design evaluates on a named multi-user benchmark against conventional models, which is the relevant comparison.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — All outcome statements are qualitative, so neither the accuracy advantage nor the real-time claim can be sized from the abstract. | ABSTRACT_ONLY | DOI 10.1109/ricai64321.2024.10911416 |
| S2-477 | Motion Pattern Recognition via CNN-LSTM-Attention Model Using Array-Based Wi-Fi CSI Sensors in GNSS-Denied Areas | Xia, Ming Yi; Que, Shengmao; Liu, Nanzhu; Wang, Qu; Li, Tuan | 2025 | Electronics | journal article | Refereed (journal) | Human activity recognition and positioning in GNSS-denied indoor environments, for autonomous navigation and smart-city applications. | Testbed/experiment — a 2×2 array of Wi-Fi CSI sensors collecting synchronised multi-channel data, evaluated against single-receiver and conventional deep-learning baselines. | Wi-Fi Sensing — the problem is that CSI suffers large fluctuations and limited feature extraction, which hampers recognition of complex movements where satellite positioning is unavailable. | A 2×2 sensor array of Wi-Fi CSI receivers collecting synchronised data across all receivable channels, feeding a CNN-LSTM-attention framework that combines short- and long-term motion features. | 98.2% accuracy reported as superior to single Wi-Fi receivers and traditional deep-learning models. Key finding: synchronised multi-receiver CSI arrays with combined convolutional, recurrent and attention modelling substantially improve activity recognition in GNSS-denied spaces. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the activity set, environment and baseline values are not reported. | **E**: Adequate — The claim is that array-based sensing beats single-receiver sensing, and the design compares the array against single receivers and standard models, which is exactly that comparison.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the array …; **A**: Limited — Only the proposed system’s accuracy (98.2%) is given; the comparator values that carry the superiority claim are absent, as is any variance. | ABSTRACT_ONLY | DOI 10.3390/electronics14081594 |
| S2-478 | Self-Supervised WiFi-Based Identity Recognition in Multi-User Smart Environments | Rizk, Hamada; Elmogy, Ahmed | 2025 | Sensors | journal article | Refereed (journal) | Privacy-preserving human identification in multi-occupant smart homes, healthcare facilities and security systems driven by autonomous AI agents. | Testbed/experiment — extensive evaluations against existing methods on scalability, adaptability and privacy preservation. | Wi-Fi Sensing — the problem is accurate identification in dynamic multi-user settings without the cost and privacy exposure of vision, and without large labelled datasets. | IdentiFi, a contrastive-learning system with temporal and contextual contrasting modules that model motion and suppress multi-user interference, plus class-aware contrastive learning to reduce label demand under self- and semi-supervised training. | Reported as outperforming existing methods on scalability, adaptability and privacy preservation, with no metric value. Key finding: contrastive self-supervision can separate identities in multi-occupant CSI without extensive labelling, though the abstract quantifies nothing. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that no dataset, participant count or accuracy appears. | **E**: Limited — The claim is scalability and adaptability in multi-occupant settings, but the abstract names no dataset, occupancy level or baseline, so the design behind those claims cannot be inspected.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — The comparative claim is qualitative (‘outperforms existing methods’) with no accuracy, F1 or privacy metric, so the outcome cannot be checked. | ABSTRACT_ONLY | DOI 10.3390/s25103108 |
| S2-479 | Lightweight CSI-Based Human Activity Recognition for Multitask IoT Applications | Liu, Chenchen; Miao, Fucheng; Chen, Yi‐Ting; Wu, Jiangbo; Wan, Hong; Tang, Tiantian; Ohtsuki, Tomoaki Otsuki; Gui, Guan; Sari, Hikmet | 2025 | IEEE Internet of Things Journal | journal article | Refereed (journal) | Indoor human activity recognition on resource-constrained IoT and edge devices serving an ageing population. | Testbed/experiment — comprehensive experiments on a multi-label dataset plus ablation studies on the branch-fusion module. | Wi-Fi Sensing — the problem is that accurate CSI HAR models are too computationally heavy for constrained devices, so complexity must fall without sacrificing recognition. | BLTHAT: a branch decision lightweight two-stream convolution-augmented Transformer using depthwise separable convolutions, an improved framework structure, a branch fusion network as decision module, and refined attention and regularisation strategies. | Reported as high accuracy at minimal complexity, with ablation studies confirming the multi-branch fusion improves feature extraction without much overhead; no numeric value in the abstract. Key finding: depthwise-separable two-stream Transformers with branch fusion are the efficient operating point for IoT HAR, though the trade-off is not quantified in the accessible text. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the multi-label dataset is unnamed and no parameter or accuracy figure is stated. | **E**: Adequate — The claim is accuracy retention at lower complexity, and the design includes a multi-label evaluation plus ablations of the ablation-critical module, which is proportionate.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the block …; **A**: Limited — No accuracy, parameter count or MAC figure is given, so the efficiency claim that motivates the paper cannot be assessed from the abstract. | ABSTRACT_ONLY | DOI 10.1109/jiot.2025.3580141 |
| S2-480 | Enhancing Multi-User Activity Recognition in an Indoor Environment with Augmented Wi-Fi Channel State Information and Transformer Architectures | Kobir, MD Irteeja; Machado, Pedro; Lotfi, Ahmad; Haider, Daniyal; Ihianle, Isibor Kennedy | 2025 | Sensors | journal article | Refereed (journal) | Next-generation health monitoring and smart environments, where multi-user device-free activity recognition must work with scarce labelled data and class imbalance. | Testbed/experiment — experiments comparing the hybrid model against several baselines in single- and multi-user contexts, with real and augmented CSI. | Wi-Fi Sensing — the problem is that multi-user device-free HAR needs large annotated corpora, suffers class imbalance and generalises poorly in complex multi-user settings with limited labels. | A hybrid deep-learning approach: a random transformation technique to augment real CSI, statistical, spectral and entropy-based feature extraction, and a customised integration of CNN and Transformer models. | Reported as outperforming several baselines in single- and multi-user contexts, with combining real and augmented data improving generalisation under limited labels; no values appear in the abstract. Key finding: targeted augmentation plus hybrid CNN-Transformer modelling mitigates label scarcity for multi-user HAR, though the effect size is not reported here. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that datasets, augmentation magnitude and metric values are not stated. | **E**: Adequate — The claim is augmentation-driven generalisation gains, and the design compares real versus augmented training against several baselines in single- and multi-user conditions, which fits the claim.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — All comparisons are stated qualitatively with no accuracy, class-balance handling detail or variance, so the gain cannot be sized from the abstract. | ABSTRACT_ONLY | DOI 10.3390/s25133955 |
| S2-503 | ImgFi: A High Accuracy and Lightweight Human Activity Recognition Framework Using CSI Image | Zhang, Changsheng; Jiao, Wanguo | 2023 | IEEE Sensors Journal | journal article | Refereed (journal) | Gesture and activity recognition in smart-home and virtual-reality settings, using commodity Wi-Fi CSI converted to images. | Testbed/experiment — a laboratory-collected dataset plus tests on four datasets in different contexts, comparing accuracy and complexity. | Wi-Fi Sensing — the problem is that CSI is environment-sensitive, so high accuracy is normally bought with model complexity; the work seeks both high accuracy and low complexity. | ImgFi: five CSI imaging approaches that use signal variation across arbitrary timestamps as the feature unit rather than single points, feeding a deliberately small three-layer CNN. | 99.5% recognition accuracy with only three convolutional layers across tests on four datasets in different contexts, reported as higher accuracy at lower complexity. Key finding: recurrence-style CSI imaging lets a very shallow CNN reach near-ceiling accuracy. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the four datasets are unnamed and no baseline values are given. | **E**: Adequate — The claim is high accuracy with low complexity, and the design tests four datasets from different contexts with a minimal network, which addresses both sides of the claim.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the imaging …; **A**: Limited — A single near-ceiling accuracy is reported with no baseline comparison values and no per-dataset breakdown, so the comparative complexity-accuracy claim cannot be checked. | ABSTRACT_ONLY | DOI 10.1109/jsen.2023.3296445 |
| S2-504 | An Efficient Human Activity Recognition System Using WiFi Channel State Information | Jiao, Wanguo; Zhang, Changsheng | 2023 | IEEE Systems Journal | journal article | Refereed (journal) | Wi-Fi CSI human activity recognition where insufficient precision and high complexity are the blocking problems, tested on public CSI benchmarks. | Testbed/experiment — tests on the public WiAR, SAR and Widar3.0 CSI datasets, comparing GASF and GADF transforms and comparing complexity against three classical CNN models. | Wi-Fi Sensing — the problem is that CSI HAR must gain recognition precision without paying the parameter and compute cost of deep image models. | A Gramian-angular-field framework with two transforms (Gramian angular sum field and difference field) that convert CSI into image form while preserving and expanding the original information, feeding a four-layer CNN and compared with ResNet, VGG19 and ShufflenetV2. | GADF-based recognition reaches 99.4% and GASF 99.0% with only four convolutional layers, with fewer parameters and floating-point operations than the three classical models. Key finding: Gramian angular encodings, especially the difference field, let a shallow CNN match deep image backbones at a fraction of the cost. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that per-dataset accuracies are not reported and the three datasets differ in activity sets. | **E**: Adequate — The claim is a transform-level accuracy and cost advantage, and the design compares both transforms on three named public datasets and benchmarks complexity against three classical networks, which is …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names both …; **A**: Adequate — Accuracy for both transforms and a directional complexity comparison against named models are reported, giving a checkable account; per-dataset values and variance are not in the abstract. | ABSTRACT_ONLY | DOI 10.1109/jsyst.2023.3293482 |
| S2-505 | Wi-Fi: 25 Years and Counting | Geraci, Giovanni; Meneghello, Francesca; Wilhelmi, Francesc; López-Pérez, David; Val, Iñaki; Giordano, Lorenzo Galati; Cordeiro, Carlos; Ghosh, Monisha; Knightly, Edward W.; Bellalta, Boris | 2025 | Proceedings of the IEEE | journal article | Refereed (journal) | The whole Wi-Fi standard family from 802.11b to 802.11bn, treated as the technical and regulatory substrate on which Wi-Fi sensing (including 802.11bf) is built. | Tutorial/expository — a first-of-its-kind cross-generational tutorial that explains the key mechanisms behind eight Wi-Fi generations rather than presenting new measurements. | Wi-Fi Sensing — the problem is that sensing capabilities are entangled with PHY, MAC, spectrum, multi-user and power-saving mechanisms whose evolution is not documented in one place, so the enablers of sensing must be traced through it. | A mechanism-oriented exposition across spectrum allocation and coexistence, the 802.11 standardisation cycle, PHY data-rate enablers, MAC evolution from DCF to wideband access, multi-user access, energy saving, multi-band aggregation and multi-AP coordination, with an appendix on beyond-802.11bn work including sensing, security and AI/ML. | The deliverable is the explanatory synthesis, not a metric, and no quantitative claim about Wi-Fi sensing performance is made in the abstract. Key finding: sensing in Wi-Fi is best understood as one outcome of a long mechanism-by-mechanism evolution, not a discrete feature added at 802.11bf. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that sensing is treated in an appendix rather than as a main thread. | **E**: Adequate — The claim is expository — to explain how Wi-Fi mechanisms evolved — and a mechanism-by-mechanism tutorial following the standards is the appropriate evidence for that kind of claim.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Not applicable — The paper claims no measured outcome, so reported-outcome adequacy does not apply; the deliverable is explanation and its quality bears on completeness of coverage rather than on metrics, comparisons … | ABSTRACT_ONLY | DOI 10.1109/jproc.2026.3662513 |
| S2-510 | CSI-Based NOMA for Integrated Sensing and Communication | Memişoğlu, Ebubekir; Türkmen, Halise; Özbakış, Başak Ak; Arslan, Hüseyin | 2023 | IEEE Wireless Communications Letters | journal article | Refereed (journal) | Uplink ISAC in beyond-5G networks, where a non-communicating device needing sensing would otherwise add traffic and where spectrum is scarce. | Analytical — simulation results and a complexity analysis of the proposed estimator, with no hardware measurement reported in the abstract. | Wi-Fi Sensing — the problem is coexistence, scheduling and spectrum scarcity caused by additional sensing signals; the work lets communication signals carry the sensing instead. | ISAC with iterative channel estimation (ISAC-ICE), which estimates multiple channels jointly from received superposed non-orthogonal communication and sensing signals in uplink transmission. | Simulations and complexity analysis show NOMA operation of ISAC at linearithmic complexity while maintaining sensing and communication performance. Key finding: joint iterative estimation of superposed non-orthogonal signals makes spectral-efficient ISAC feasible at low computational order. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that no simulation parameter set or performance value appears. | **E**: Adequate — The claim is feasibility at a stated complexity order, and the design pairs simulation with a complexity analysis, which is proportionate to an algorithmic claim of that kind.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — Neither the sensing nor the communication performance is quantified in the abstract, and the simulation set-up is not described, so the ‘maintained performance’ claim cannot be checked. | ABSTRACT_ONLY | DOI 10.1109/lwc.2023.3262280 |
| S2-521 | CAFE: Towards Practical WiFi Localization via Continuous Angle Focusing Effect | Yang, Shuai; Yin, Pengfei; Wang, Guanzhong; Zhang, Tianyu; Zhang, Dongheng; Chen, Yan | 2025 | IEEE Transactions on Mobile Computing | journal article | Refereed (journal) | Large-scale indoor Wi-Fi localization on commercial access points, where inter-antenna phase offset and above-half-wavelength spacing break AoA estimation. | Testbed/experiment — extensive experiments on commercial infrastructure comparing localization error against state-of-the-art methods in simple and complex multipath scenarios. | Wi-Fi Sensing — the problem is that commercial APs need manual or unreliable automatic phase calibration and, because antenna spacing exceeds half a wavelength, suffer angle ambiguity that misleads target detection. | CAFE, which exploits the fact that angle information for one client across multiple APs converges in time and space (a continuous angle focusing effect), together with the binary nature of phase offset and the periodicity of grating lobes, to resolve both phase offset and ambiguity without manual calibration. | Improvements of 22.1% in median localization error for simple scenarios and 37.1% for complex multipath scenarios relative to state-of-the-art methods. Key finding: cross-AP angular convergence is a usable signal that removes the need for per-AP phase calibration while resolving grating-lobe ambiguity. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that absolute error values and the number of APs are not given. | **E**: Adequate — The claim is practical localization on uncalibrated commercial APs, and the design tests on commercial APs against state-of-the-art methods in both simple and multipath conditions, which matches the …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Adequate — Relative improvements are quantified for both scenario classes, so the comparison is checkable; absolute median errors and baseline identities are not in the abstract. | ABSTRACT_ONLY | DOI 10.1109/tmc.2025.3591919 |
| S2-526 | A Monitoring System for Elderly People Using WiFi Sensing with Channel State Information | Boudlal, Hicham; Serrhini, Mohammed; Tahiri, Ahmed | 2023 | International Journal of Interactive Mobile Technologies (iJIM) | journal article | Refereed (journal) | Remote non-intrusive monitoring of elderly people at home — sitting and standing activity with emergency alerting — using passive Wi-Fi CSI with no body-worn devices. | Field/empirical — experimental validation in practical situations with variable occupants, varied environmental settings and interference from other Wi-Fi devices. | Wi-Fi Sensing — the problem is detecting critical events for people living alone without instrumenting them, while remaining robust to occupancy change, environment change and co-channel interference. | A low-cost passive CSI detection pipeline that classifies monitored postures and activities and triggers alerts to emergency personnel. | The abstract reports that experimental validation in practical situations with varying occupants, settings and interference demonstrates robustness and scalability, with no metric value. Key finding: passive CSI posture detection is claimed practical for elderly alerts, but no accuracy, latency or alarm rate is reported. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that only two monitored behaviours are named and no performance value is given. | **E**: Limited — The claim is robustness and scalability in practical deployment, but the abstract reports only that validation demonstrated them, naming no participant count, environment count or accuracy, so the …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names nothing …; **A**: Limited — No accuracy, false-alarm rate or latency value appears, which is precisely what a safety-alerting claim would need, so the outcomes cannot be checked. | ABSTRACT_ONLY | DOI 10.3991/ijim.v17i12.36613 |
| S2-527 | Deceptive Jamming in WLAN Sensing | Yildirim, Hasan Can; Keskin, Musa Furkan; Wymeersch, Henk; Horlin, François | 2024 | IEEE Radar Conference (RadarConf) | conference paper | Refereed (conference) | Joint communication and sensing under IEEE 802.11bf, where standardised waveforms and sensing parameters expose the system to physical-layer attack. | Mixed — mathematical modelling of jamming-signal design and its impact, numerical analyses of the resulting distortions, and experimental validation. | Wi-Fi Sensing — the problem is that standardised WLAN sensing is vulnerable to a deceptive jammer that injects phantom targets to mislead the victim radar receiver, a threat overlooked in JCAS design. | Signal models for designing deceptive jamming against OFDM-based WLAN sensing, with analysis of how digitally generated artificial range–Doppler maps corrupt sensing, evaluated numerically and experimentally. | Numerical analyses show the various distortions deceptive jamming causes, and experiments confirm the need for careful JCAS design against such attacks. Key finding: standardised sensing parameters make phantom-target injection practical, so attack resistance must be designed into JCAS rather than assumed. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the experimental platform and the measured attack effect are not described quantitatively. | **E**: Adequate — The claim is that deceptive jamming is a real threat to WLAN sensing, and the design combines derivation, numerical analysis and an experimental demonstration, which is the appropriate evidence for a …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — The distortions are characterised and validated but no metric (target-detection rate, error displacement) is given in the abstract, so the severity of the threat cannot be sized. | ABSTRACT_ONLY | DOI 10.1109/radarconf2458775.2024.10549000 |
| S2-532 | On the Design and Performance of QRD-Based Beamforming Feedback for Wi-Fi Sensing | Jiang, Yihang; Gong, Yi; Zeng, Yuan; Lv, Yi Zhong Hong; Han, Tony Xiao; Ding, Rentian; Du, Rui Yan | 2023 | IEEE Transactions on Wireless Communications | journal article | Refereed (journal) | CSI-based Wi-Fi sensing where CSI extraction requires specific hardware, worked around by using the unencrypted beamforming matrix that commodity 802.11ac/ax devices already feed back. | Mixed — analytical treatment of sensing and communication performance, simulation of Doppler, time-of-flight, angle-of-departure and amplitude recovery, and implementation on IEEE 802.11ac/ax devices with respiration and finger-tracking experiments. | Wi-Fi Sensing — the problem is that CSI-based sensing is limited to particular Wi-Fi devices, so a compressed feedback quantity available on ordinary hardware must be made to carry enough channel information. | A QR-decomposition-based beamforming feedback scheme that preserves more recoverable channel information than SVD-based feedback, analysed for sensing metrics and spectral efficiency, and implemented on commodity 802.11ac/ax devices. | Simulations show Doppler shift, time of flight, angle of departure and amplitude are recoverable while spectral efficiency stays comparable to SVD-based feedback; experiments on human respiration and finger tracking show the scheme works in practice. Key finding: QRD feedback makes commodity beamforming feedback a usable sensing channel at no communication cost. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that neither the spectral-efficiency values nor the sensing accuracy of the experiments are given. | **E**: Adequate — The claim is recoverability of sensing parameters at comparable communication efficiency, and the design pairs simulation of each parameter with hardware experiments, which is the evidence that claim …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — The comparison to SVD-based feedback is stated as ‘comparable’ with no value, and the respiration and finger-tracking experiments carry no accuracy figure, so the outcome cannot be sized. | ABSTRACT_ONLY | DOI 10.1109/twc.2023.3325345 |
| S2-533 | MORIC: CSI Delay-Doppler Decomposition for Robust Wi-Fi-based Human Activity Recognition | Hasanzadeh, Navid; Valaee, Shahrokh | 2026 | IEEE Transactions on Pattern Analysis and Machine Intelligence | journal article | Refereed (journal) | Wi-Fi-based human activity recognition aligned with the IEEE 802.11bf amendment, where methods degrade under changes of user, environment and sensing configuration. | Testbed/experiment — experiments on a collected dataset, comparing cross-user hand-motion recognition against state-of-the-art approaches and testing calibration-sample augmentation. | Wi-Fi Sensing — the problem is poor generalization of CSI HAR caused by dependence on static, environment-specific and non-activity CSI magnitude and phase patterns. | MORIC: CSI is transformed into delay-profile space and decomposed into multiple Doppler velocity projections treated as views of a moving point from unknown directions, then classified by an order- and repetition-invariant time-series model that tolerates unordered, recurring projections from random multipath. | The method outperforms state-of-the-art approaches in cross-user hand-motion recognition, especially on challenging gestures, and improves further when a few calibration samples are added. Key finding: motion-centred delay–Doppler representations transfer across users better than magnitude/phase patterns, but no accuracy value is given in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the collected dataset is not described and no numbers appear. | **E**: Adequate — The claim is improved cross-user generalization, and the design evaluates cross-user hand-motion recognition against state-of-the-art methods with a calibration-sample condition, which fits the claim.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — No accuracy, margin or per-gesture result is reported, so the generalization advantage cannot be checked from the abstract. | ABSTRACT_ONLY | DOI 10.1109/tpami.2026.3740360 |
| S2-534 | Integrated Sensing and Communication in Wi-Fi and Cellular: An Industry and Standards Perspective | Ratnam, Vishnu V.; Chen, Hao; Zhang, Jianzhong Charlie; Qian, Chen; Zhang, Zhongfeng; Yu, Bin | 2025 | IEEE Journal of Selected Topics in Electromagnetics Antennas and Propagation | journal article | Refereed (journal) | ISAC standardisation in Wi-Fi (802.11bf) and cellular (5G and 6G), including channel modelling and transceiver hardware impairments that affect ISAC evaluation. | Survey/overview — a comprehensive account of current industrial and standardisation efforts, channel modelling practice and hardware impairment effects, closing with limitations and research directions. | Wi-Fi Sensing — the problem is that ISAC claims are being made across two standards bodies with different assumptions, and the channel models and hardware impairments underlying them are not commonly aligned. | A structured cross-domain overview of Wi-Fi and cellular ISAC activities, evaluation channel models and transceiver impairment impacts. | The deliverable is the consolidated overview and the impairment/channel-model discussion rather than a metric. Key finding: ISAC progress in both domains is now limited less by concept than by evaluation assumptions and hardware impairments that the standards work has not yet settled. | Not accessed — the abstract reports no survey method, corpus or comparison criteria, and the sections that would hold them lie outside ABSTRACT_ONLY access. | **E**: Limited — The claim is a comprehensive overview of ongoing standardisation and research, and the abstract names no document set, no versioning of the standards under discussion and no review method, so the …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Not reported — An overview is assessed on whether its synthesis supports its conclusions; the abstract states the topics but reports no comparison, no quantitative impairment result and no coverage count, so this … | ABSTRACT_ONLY | DOI 10.1109/jsteap.2025.3602748 |
| S2-538 | Efficient 6-GHz Wi-Fi-Based Occupancy Detection: Channel Model-Informed Feature Engineering and Random Forest Optimization | Li, Zeyang; Zhang, Jie; Silva, Claudio R. C. M. da; Yurduseven, Okan; Duong, Trung Q.; Fischione, Carlo; Cotton, Simon L. | 2025 | IEEE Internet of Things Journal | journal article | Refereed (journal) | Office occupancy detection for smart-building security and energy management in the newly opened 6 GHz band, with deployment intended for 802.11bf-era networks. | Testbed/experiment — experimental validation in a realistic office environment, with accuracy and complexity compared against existing methods. | Wi-Fi Sensing — the problem is that the 6 GHz band is unexplored for occupancy sensing, and detection must be both accurate and cheap enough for real-time building use. | Channel-model-informed feature engineering using physically interpretable CSI amplitude features (Rician K-factor, channel coherence time) extracted with a dual sliding window, followed by random-forest optimisation. | Average occupancy classification accuracy of 98.28% with substantially reduced computational complexity relative to existing methods. Key finding: physically interpretable channel-parameter features plus a tuned random forest deliver high-accuracy 6 GHz occupancy detection cheaply. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that a single office environment is used and no comparator values are reported. | **E**: Adequate — The claim is accurate and efficient occupancy detection in a new band, and the design validates in a realistic office setting while claiming comparison to existing methods, which fits the claim.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the feature …; **A**: Limited — Only the proposed accuracy (98.28%) is quantified; the ‘outperforming’ baselines and the complexity reduction are asserted without values, and no variance or occupancy range is given. | ABSTRACT_ONLY | DOI 10.1109/jiot.2025.3619644 |
| S2-539 | DWSen: Dual–Path Wavelet–Attention KAN for Joint Activity and Indoor Location Sensing | Li, Jiawei; Chu, Shicheng; Huang, Zhao; Cao, Xiaowen; Yao, Zongmao; Yang, Furong; Song, Chaoyun | 2026 | IEEE Transactions on Mobile Computing | journal article | Refereed (journal) | Smart healthcare and elder care at home, where activity and indoor location must be sensed together with a compact model. | Testbed/experiment — extensive experiments on ARIL, CSIDA and a newly collected ElderAL-CSI dataset (six activities, nine locations, three participants), compared against recent baselines. | Wi-Fi Sensing — the problem is that learning-centric HAR systems optimise feature extraction while ignoring physical information such as location, which is needed to interpret and disambiguate activity. | DWSen: a compact multi-task model with an attention-masked ResNet-1D encoder suppressing noisy subcarriers, a dual Laplace wavelet convolution plus Bi-GRU branch injecting physics-aware band-pass time–frequency cues, late fusion, and wavelet-kernel Kolmogorov–Arnold network heads trained with an uncertainty-based adaptive weighted loss. | Activity/location accuracy of 94.24%/98.20% on ARIL, 94.37%/99.65% on CSIDA and 99.56%/85.20% on ElderAL-CSI, competitive or superior to recent baselines across most settings. Key finding: physics-informed wavelet features with KAN heads deliver joint activity and location sensing, with the location branch the weaker half in the newly collected dataset. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the newly collected dataset is small (three participants, nine locations). | **E**: Adequate — The claim is joint activity and location accuracy across datasets, and the design evaluates on two public datasets plus a purpose-collected one with named baselines, which substantiates the claim at …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the encoder …; **A**: Adequate — Both task accuracies are reported per dataset, including the unfavourable 85.20% case, so the pattern is checkable; variance and model size are not given in the abstract. | ABSTRACT_ONLY | DOI 10.1109/tmc.2026.3668636 |
| S2-540 | Multi-person Localization and Respiration Sensing under IEEE 802.11ay Standard | Xiong, Haoqiu; Cui, Zhuangzhuang; Liu, Mingqing; Miao, Yang; Pollin, Sofie | 2023 | ACM MobiCom Workshop on Integrated Sensing and Communications Systems (ISACom) | conference paper | Refereed (conference) | 60 GHz IEEE 802.11ay WLAN sensing for simultaneous multi-person localization and respiration estimation, motivated by the difficulty of multi-person scenarios at conventional Wi-Fi bands. | Mixed — system design with channel impulse response estimation and TRN-field beam sweeping, plus theoretical and numerical study of the sampling-rate-to-sensing-capability relationship; reported results are simulation-based. | Wi-Fi Sensing — the problem is accurate person location and respiration sensing when several people are present, which existing Wi-Fi respiration work does not solve. | A scheme that estimates the channel impulse response at specific angles from the training-field codebook of a single-carrier 802.11ay frame to localize multiple targets, then extracts respiration from the CIR phase using a bistatic radar formulation, with an analysis linking sampling rate to sensing capability. | Simulation results demonstrate joint centimetre-level localization accuracy and respiration sensing for multi-person scenarios, with the sampling-rate relationship derived theoretically and checked numerically. Key finding: the 802.11ay TRN field provides enough angular and delay resolution for combined multi-person localization and respiration, subject to sampling-rate constraints. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that results are simulation-only and no measured value is given. | **E**: Adequate — The claim is feasibility within the 802.11ay standard, and a standards-grounded design with theoretical sampling analysis and numerical evaluation is proportionate to a design/feasibility claim that …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — The centimetre-level and respiration results are described qualitatively with no numeric error, and the simulation assumptions are not stated, so the outcomes cannot be sized. | ABSTRACT_ONLY | DOI 10.1145/3615984.3616506 |
| S2-542 | When Next-Gen Sensing Meets Legacy Wi-Fi: Performance Analyses of IEEE 802.11bf and IEEE 802.11ax Coexistence | Keshtiarast, Navid; Bishoyi, Pradyumna Kumar; Lumbantobing, Ido Manuel; Petrova, Marina | 2026 | IEEE Transactions on Mobile Computing | journal article | Refereed (journal) | Dense indoor WLAN deployments where IEEE 802.11bf sensing coexists with legacy 802.11ax, evaluated for sensing delay and communication throughput. | Mixed — an analytical framework plus system-level link simulation in ns-3 with a purpose-built, publicly released 802.11bf module, extended to a 3GPP TR 38.901 indoor office model. | Wi-Fi Sensing — the problem is that sensing in 802.11bf contends for the same channel as legacy traffic, so sensing delay and throughput must be traded off under different sensing parameters. | An analytical model of 802.11bf/802.11ax coexistence plus a new open-source ns-3 module, with systematic sweeps over sensing intervals, access categories, network densities and antenna configurations, and a realistic indoor office scenario. | The study reports the first such coexistence analysis and finds key trade-offs between sensing intervals and throughput, requiring balanced sensing parameters. Key finding: sensing interval is the dominant lever coupling 802.11bf sensing delay to legacy throughput, so coexistence must be parameterised rather than assumed. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that no simulation value is quoted in the abstract. | **E**: Adequate — The claim is a quantitative coexistence trade-off, and the design combines an analytical framework with a system-level simulator module and a realistic channel model, which is the appropriate …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — The trade-off direction is stated but no delay, throughput or parameter value is given in the abstract, so the quantitative findings cannot be inspected. | ABSTRACT_ONLY | DOI 10.1109/tmc.2026.3730742 |
| S2-543 | Lightweight 2D CNN Fusion for Human Activity Recognition Using Multi-Transceiver CSI Data on Edge Devices | Sirisilla, Sacharitha; Pardhasaradhi, Bethi; Zhou, Jing Lun; Jha, Ajit; Cenkeramaddi, Linga Reddy | 2025 | IEEE Applied Sensing Conference (APSCON) | conference paper | Refereed (conference) | Edge-deployable human activity recognition on ESP32-S3 devices acting as 802.11n transceiver pairs, with inference on a Raspberry Pi 5. | Testbed/experiment — a dataset of 1200 samples per activity across ten activities from four ESP32-S3 devices (166 subcarriers, 300–450 packets per sample), with accuracy, model size and inference time compared against four pre-trained CNN families. | Wi-Fi Sensing — the problem is that accurate HAR models are too heavy for low-cost microcontrollers, so a fusion of front and side sensing must stay small and fast. | A lightweight 2-D CNN fusion model operating on discrete-wavelet time–frequency heatmaps of CSI, fusing the front and side sensing systems, benchmarked against DenseNet, EfficientNet, Inception and ResNet. | 84.5% test accuracy at 1.65 MB and 72.4 ms inference on the Raspberry Pi 5, versus the best pre-trained model EfficientNetv2s at 69.28% with 78 MB and 245 ms. Key finding: task-specific wavelet heatmaps with sensor fusion beat transfer learning from large vision models on accuracy, size and latency for ESP32-based HAR. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the study uses ten scripted activities from fixed device placement. | **E**: Adequate — The claim is accuracy at deployable cost, and the design reports accuracy, model size and inference time against four standard backbones on a defined dataset and edge device, which is exactly the …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the heatmap …; **A**: Adequate — All three claimed dimensions are quantified for the proposed model and for the strongest comparator, giving a checkable trade-off; per-activity accuracy and variance are not reported. | ABSTRACT_ONLY | DOI 10.1109/apscon63569.2025.11144180 |
| S2-544 | Enabling Visual Scene Recovery From Wi-Fi CSI for Occlusion-Free Surveillance | Chen, Cheng; Ohta, Shoki; Nishio, Takayuki; Bennis, Mehdi; Park, Jihong; Wahib, Mohamed | 2025 | IEEE Internet of Things Journal | journal article | Refereed (journal) | Occlusion-free surveillance in office and industrial settings, reconstructing visually obscured scene content from CSI regardless of lighting. | Mixed — extensive empirical evaluation in office and industrial settings, with comparisons against traditional baselines and the authors’ earlier RSSI-based system. | Wi-Fi Sensing — the problem is that cameras fail behind obstacles and in poor light, so the work asks whether CSI can inpaint the parts of a visual scene an obstacle hides. | CSI-Inpainter: a CSI-driven inpainting approach that identifies and reconstructs occluded segments, using multiple CSI sensors with placement analysis and data fusion. | Reported as outperforming traditional baselines and the RSSI-based RF-Inpainter in visual quality, with sensor placement and multi-sensor fusion shown to matter for performance. Key finding: CSI carries more recoverable visual information than RSSI for occlusion removal, but the superiority is reported as visual quality without values in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the image-quality metrics and the sensor counts are not stated. | **E**: Adequate — The claim is that CSI-based inpainting beats RSSI-based inpainting, and the design evaluates in two real settings against that specific baseline, which is the right comparison.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — The comparison is described qualitatively as better visual quality with no metric (for example PSNR, SSIM) or value, so the advantage cannot be sized from the abstract. | ABSTRACT_ONLY | DOI 10.1109/jiot.2025.3529499 |
| S2-568 | KAN-Sense: Keypad Input Recognition via CSI Feature Clustering and KAN-Based Classifier | Koo, Minseok; Park, Jaesung | 2025 | Electronics | journal article | Refereed (journal) | Micro-motion Wi-Fi sensing of keypad strokes in smart-home, healthcare and security settings, with a collected CSI dataset from ESP8266 and Raspberry Pi 4 hardware. | Testbed/experiment — a purpose-collected CSI dataset from low-cost devices in a real keypad-sensing environment, compared against existing approaches on accuracy and parameter count. | Wi-Fi Sensing — the problem is that micro-motion sensing such as keypad strokes has subtle inter-class and large intra-class CSI variation, which MLP-based deep models handle poorly. | A discriminative feature extractor trained with clustering around class-specific centres to reduce intra-class variability, paired with a Kolmogorov–Arnold Network classifier that learns nonlinear spline functions and needs fewer parameters to place complex decision boundaries. | Reported as outperforming existing approaches in sensing accuracy while requiring fewer parameters, with no accuracy value in the abstract. Key finding: spline-based KAN classifiers suit fine-grained CSI discrimination better than MLP heads at lower parameter cost, though the reported advantage is not quantified in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the number of keys, participants and trials is not stated. | **E**: Adequate — The claim is accuracy at low parameter count for micro-motion recognition, and the design evaluates on a purpose-built real-environment dataset against existing approaches, which fits the claim.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — Neither the accuracy nor the parameter comparison is quantified, so the central trade-off cannot be checked from the abstract. | ABSTRACT_ONLY | DOI 10.3390/electronics14152965 |
| S2-571 | Wi-Fi CSI Thermal Tomography with ESP32 Arrays: Contactless 2D Indoor Temperature Field Mapping for Smart Buildings | Chaudhari, Saurav; Pise, K. G.; Fukate, Dinesh; Gawande, Shantanu P. | 2026 | Preprints.org | preprint | Not refereed (preprint at accessed version) | Contactless 2-D indoor temperature-field mapping for smart-building HVAC diagnostics, using boundary-mounted low-cost ESP32 nodes with no in-zone sensors. | Testbed/experiment — a prototype with 6–10 ESP32-WROOM-32 nodes around a 6 m × 4 m room under controlled heating, with ground truth from a thermistor grid and a reference infrared camera. | Wi-Fi Sensing — the problem is that point thermostats miss spatial temperature gradients from solar gain, facade leakage, stratification and uneven HVAC delivery, while dense sensing is costly. | A tomographic forward model in which each Wi-Fi link gives an approximate line integral of temperature-induced phase and amplitude variation, inverted by Tikhonov-regularised least squares over physics-guided basis functions, with the pipeline running on a Raspberry Pi 4 receiving CSI over UDP. | Mean absolute error of 0.9 °C per cell on a 12 × 8 grid with peak errors below 1.8 °C, a 27% accuracy improvement over thermistor interpolation with the same number of wired sensors, and 310 ms reconstruction time on the edge computer. Key finding: commodity Wi-Fi links can act as coarse thermal imagers of a room with error below 1 °C. | The abstract reports that reconstruction stays stable under moderate human motion, which bounds the operating condition; broader limitations are not accessed — no per-scenario breakdown beyond controlled heating is in the abstract, and the analysis sections lie outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is that CSI tomography recovers room temperature fields, and the design validates against two independent ground-truth sources in a controlled but real room, which supports a quantitative …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the forward …; **A**: Adequate — Error statistics (mean, peak), a comparative improvement against a named alternative, and a runtime are all reported, so the claim is checkable; uncertainty across repetitions is not stated. | ABSTRACT_ONLY | DOI 10.20944/preprints202601.1934.v1 |
| S2-572 | LOAR-Fi: Location- and Orientation- Adaptive Respiration Monitoring Using Low-Cost WiFi | Wang, Bingnan; Yan, Dawei; Zhu, Xiaoshan; Yan, Yubo; Yu, Lei | 2025 | IEEE International Conference on Parallel and Distributed Systems (ICPADS) | conference paper | Refereed (conference) | Low-cost non-contact respiration monitoring with a single transmitter and multiple ESP32 receivers, for home and healthcare use. | Testbed/experiment — evaluation in real-world environments with the 1T-nR architecture, reporting error distributions and presence-detection accuracy across user locations and orientations. | Wi-Fi Sensing — the problem is that respiration monitoring is sensitive to hardware noise and to the user’s location and orientation, which breaks single-link systems. | LOAR-Fi: a flexible 1-transmitter, multiple-receiver ESP32 architecture with a subcarrier-ratio method selecting the most sensitive subcarrier combinations and an optimal receiver selection method that quantifies each receiver’s sensing capability before fusing the best combination. | Mean absolute error of 0.31 bpm in respiration rate with over 90% of data errors below 0.5 bpm, and 96% detection accuracy for respiration presence across locations and orientations. Key finding: receiver-side subcarrier and link selection removes most of the location and orientation sensitivity of low-cost respiration sensing. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that participant count and distance range are not stated. | **E**: Adequate — The claim is accuracy robustness across locations and orientations, and the design evaluates in real environments with explicit variation of both factors and reports error statistics, which matches …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Adequate — Both an error metric with its distribution and a presence-detection accuracy are reported, so the outcome is checkable; participant count, distances and variance are not in the abstract. | ABSTRACT_ONLY | DOI 10.1109/icpads67057.2025.11322991 |
| S2-574 | PINsight: Systematic Threat Assessment of Cross-Domain Wi-Fi-based PIN Inference | Kortz, Johannes; Paar, Christof; Zenger, Christian; Staat, Paul | 2026 | arXiv (Cornell University) | preprint | Not refereed (preprint at accessed version) | Wi-Fi-based PIN-inference attacks against smartphone and keypad entry, assessed in systematically varied physical conditions (room, person, device placement). | Testbed/experiment — a robotic typing platform producing repeatable keystrokes over more than one million typed digits across over one thousand controlled condition combinations, yielding a released cross-domain benchmark, with a re-implementation and strengthening of the prior WiKI-Eve attack. | Wi-Fi Sensing — the problem is that reported cross-domain success of Wi-Fi keystroke inference rests on isolated cases, and no systematic method existed to attribute performance loss to specific physical changes. | A methodology separating the effects of changing physical conditions from those of PIN typing itself, using robotic repetitive typing, a large controlled-condition benchmark, and a reproducibility-hardened, strengthened variant of the state-of-the-art attack as baseline. | Attacks generalise reliably across background changes but degrade substantially once devices are repositioned; the authors conclude domain generalization is partially feasible but prior results overstate the real-world threat. Key finding: a controlled benchmark turns an unbounded threat claim into a condition-specific one, with device repositioning as the practical breaking change. | The abstract states the conclusion itself as bounded — cross-domain Wi-Fi PIN inference is partially feasible and prior work overstates the threat — while the axis of degradation identified is device repositioning; other aspects beyond the appendix-level detail are outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is an explicit correction of an over-broad threat assessment, and the design is a robotic, condition-controlled benchmark of over a million digits with a re-implemented baseline, which is …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the robotic …; **A**: Adequate — The conclusion is tied to a contrast between background change and device repositioning measured on the released benchmark, and the abstract states its own limit on generalization; exact accuracy … | ABSTRACT_ONLY | DOI 10.48550/arxiv.2605.04570 |
| S2-578 | Internal Response-Guided Test-Time Adaptation for Cross-Location CSI-Based Human Activity Recognition | Zhou, Yiqi | 2026 | International Conference on Communication, Remote Sensing and Information Technology (CRSIT) | conference paper | Refereed (conference) | CSI-based human activity recognition deployed at unseen test locations, where layout changes, multipath and position offsets shift the input distribution. | Testbed/experiment — experiments on the Widar3.0 cross-location setting, comparing adapted accuracy against the unadapted model. | Wi-Fi Sensing — the problem is cross-location distribution shift at deployment, addressed at inference time with no target labels rather than by retraining. | A test-time adaptation framework that uses inference-time internal signals (prediction distributions, temporal attention responses, dynamic gating outputs) to select reliable target samples and drive lightweight parameter updates, constrained by prediction-consistency and temporal-attention-consistency losses and by updating only a small parameter subset to limit drift. | Average recognition accuracy improves from 91.87% to 93.23% on the Widar3.0 cross-location setting. Key finding: model-internal responses are a sufficient selection signal for label-free test-time adaptation, giving a modest but stable gain without target labels. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that only one dataset and one shift type are reported. | **E**: Adequate — The claim is a label-free accuracy gain at deployment, and the design reports a like-for-like before/after comparison on a named public cross-location benchmark, which is exactly that claim.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Adequate — Both the baseline and adapted values are given (91.87% to 93.23%), making the effect size explicit; variance, per-location spread and dataset breadth are not reported. | ABSTRACT_ONLY | DOI 10.1109/crsit69981.2026.11605362 |
| S2-581 | Learning Shared Semantic Representations from WiFi CSI for Unified Multi-Task Human Activity Recognition | Mao, Jinglun; Ma, Qiyue; Han, Fengxia | 2026 | Electronics | journal article | Refereed (journal) | Unified Wi-Fi CSI activity sensing on mobile edge computing — dynamic gesture recognition, static posture classification and fall detection in one framework. | Testbed/experiment — experiments on public datasets reporting per-task accuracy alongside inference latency and edge-deployment behaviour. | Wi-Fi Sensing — the problem is weak cross-scene generalization, high model complexity and poor multi-task collaboration when separate models are trained per task. | UniSense-CSI: CSI converted into pseudo-RGB images, a customised ConvNeXt backbone for spatio-temporal features, an improved PerceiverIO module compressing features into a compact latent space, and task queries with adapters over the shared representation for parallel multi-task inference. | Accuracies of 99.64%, 99.66% and 96.09% on gesture recognition, posture classification and fall detection respectively, with low inference latency and favourable edge deployability. Key finding: one shared latent representation with task adapters serves three sensing tasks at accuracy comparable to task-specific models, with fall detection the weakest task. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the public datasets are unnamed and cross-scene transfer is claimed rather than quantified. | **E**: Adequate — The claim is multi-task accuracy plus edge efficiency, and the design evaluates all three tasks with latency reported, which fits the claim; the cross-scene generalization claim, however, is not …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — Per-task accuracies and latency are given, but no baseline comparison value, dataset identity or variance is reported, so the ‘outperforms’ framing and the generalization claim cannot be checked. | ABSTRACT_ONLY | DOI 10.3390/electronics15173845 |
| S2-584 | Research and Application of Wifi CSI for Diagnosing Emotions in Mental Healthcare | Dang, Minh Quan; Le, Van Duc; Nguyen, Quang Nhu Quynh; Nguyen, Le Hoa | 2026 | IEEE International Conference on Artificial Intelligence and Mechatronics Systems (AIMS) | conference paper | Refereed (conference) | Mental-healthcare screening in Vietnam, where depression affects 3.2 million people and non-invasive real-time emotion assessment is wanted instead of self-reports and wearables. | Testbed/experiment — a CSI capture campaign with spectrogram representations, ViT classification and knowledge distillation from a vision-based facial-expression teacher, reporting classification accuracy. | Wi-Fi Sensing — the problem is that Vision Transformer models need more labelled data than a CSI emotion dataset provides, so supervision has to be borrowed from another modality. | CSI spectrograms classified by a Vision Transformer, trained with knowledge distillation from a vision-based facial-expression model as teacher to compensate for data scarcity. | 72.87% accuracy in recognising four emotions (happiness, anger, neutrality, sadness). Key finding: cross-modal distillation makes a data-hungry ViT trainable on limited CSI, but the resulting accuracy is modest for a clinical claim. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that participant count and the emotion-labelling protocol are not described. | **E**: Limited — The claim is that CSI plus distillation can classify emotions, but the abstract names no participant count, no labelling protocol and no baseline, so the clinical relevance of the supporting evidence …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — A single accuracy (72.87%) is reported without a comparison, a chance level or a confusion breakdown across the four classes, so the result cannot be interpreted as supporting the healthcare framing. | ABSTRACT_ONLY | DOI 10.1109/aims71270.2026.11712934 |
| S2-600 | A Sensor-Free Crowd Counting Framework for Indoor Environments Based on Channel State Information | Liu, Zhixin; Yuan, Ruihe; Yuan, Yazhou; Yang, Yi; Guan, Xinping | 2022 | IEEE Sensors Journal | journal article | Refereed (journal) | Indoor crowd counting for HVAC adjustment, firefighting rescue and personnel management, using only existing Wi-Fi infrastructure without extra sensing devices. | Testbed/experiment — an experimental validation of a feature-based classification pipeline on CSI from existing infrastructure. | Wi-Fi Sensing — the problem is that people-counting methods analyse all collected data, which burdens processing and requires extra hardware, whereas different crowd sizes leave distinguishable CSI fluctuations. | A wavelet-denoised CSI pipeline that retains the best-performing receive-side data, extracts four features describing the relationship between occupant number and signal fluctuation, and treats counting as classification over several machine-learning algorithms. | The abstract reports that experimental results validate the effectiveness of the framework, with no accuracy value or count range. Key finding: a small feature set on denoised CSI can convert crowd counting into a lightweight classification problem, though the reported support is qualitative. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the people-count range and the environment are not stated. | **E**: Limited — The claim is effective counting with existing infrastructure, but the abstract names no environment, count range or comparison, so the validation scope behind ‘validate the effectiveness’ cannot be …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — No accuracy, count error or baseline appears, so the effectiveness claim is unverifiable from the accessible text. | ABSTRACT_ONLY | DOI 10.1109/jsen.2022.3144454 |
| S2-604 | Optimised CNN for Human Counting Using Spectrograms of Probabilistic WiFi CSI | Sharma, Aryan; Jiang, Wenqi; Mishra, Deepak; Jha, Sanjay Kumar; Seneviratne, Aruna Prasad | 2022 | Globecom | conference paper | Refereed (conference) | Privacy-preserving human-occupancy counting from Wi-Fi CSI, targeting occupancy-aware physical environments. | Testbed/experiment — probability-mass-function images built from CSI and validated with GoogleNet, ResNet and ShuffleNet, with filter size and training parameters varied. | Wi-Fi Sensing — the problem is that counting has relied on statistical amplitude features, and image-based learning needs inputs that actually separate occupancy levels. | Probability mass function images over Wi-Fi CSI that create spectral maps distinguishing occupancies, fed to standard CNN architectures, with filter size, training parameters and image resolution tuned as sensing-design variables. | Tuning raises ShuffleNet from 84% to 98%, and image resolution is shown to be controllable for sensing outcomes. Key finding: PMF spectrogram encoding plus parameter tuning lifts a lightweight CNN to near-ceiling occupancy-counting accuracy. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that occupancy levels, room setup and dataset size are not stated. | **E**: Adequate — The claim is that PMF-image encoding improves counting over statistical features, and the design evaluates three named architectures with controlled parameter variation, which fits the claim.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the PMF …; **A**: Limited — The improvement (84% to 98%) is given for one architecture only, with no comparison against the statistical-feature baseline it criticises, so the claimed advance cannot be fully checked. | ABSTRACT_ONLY | DOI 10.1109/globecom48099.2022.10001169 |
| S2-607 | Attention-Enhanced Deep Learning for Device-Free Through-the-Wall Presence Detection Using Indoor WiFi Systems | Shen, Li-Hsiang; Hsiao, An-Hung; Lu, Kuan-I; Feng, Kai‐Ten | 2024 | IEEE Sensors Journal | journal article | Refereed (journal) | Device-free human presence detection in indoor environments, including through-wall and multi-room cases, for energy management and security. | Testbed/experiment — a deployed pair of Wi-Fi access points collecting CSI, compared against several benchmarks, with bidirectional transmission data evaluated and multi-room activity probing. | Wi-Fi Sensing — the problem is reliable presence detection when a person is static and when interference is present, both of which defeat motion-energy heuristics. | ALPD: an attention mechanism that automatically selects informative subcarriers, a bidirectional LSTM capturing temporal CSI dependencies, and a static feature added to handle motionless presence; bidirectional transmission data are used for training. | Reported as outperforming benchmarks in accuracy, especially under interference, with bidirectional transmission improving stability and accuracy and lowering collection cost; no values in the abstract. Key finding: subcarrier attention plus a static feature addresses the static-person failure mode, and bidirectional capture makes training cheaper. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the through-wall distance and wall material are not quantified. | **E**: Adequate — The claim is superiority over benchmarks including the interference and static cases, and the design evaluates against several benchmarks with an explicit interference condition, which fits the claim.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — No accuracy, false-positive rate or comparison value is given, so the improvement cannot be sized from the abstract. | ABSTRACT_ONLY | DOI 10.1109/jsen.2023.3346482 |
| S2-609 | Gradient Boosting-Based Residual Correction Model for Occupancy Estimation Using Channel State Information Signals in Under-Actuated Zones | Not retrieved | 2025 | International journal of intelligent engineering and systems | journal article | Refereed (journal) | Occupancy estimation in under-actuated indoor zones with sparse sensing coverage and irregular airflow, plus real-world public-transit settings. | Testbed/experiment — evaluation on a controlled dataset with predefined occupancy levels and an uncontrolled dataset from real public-transit settings, with ablations. | Wi-Fi Sensing — the problem is that sparse sensor coverage in under-actuated zones defeats conventional occupancy detection, so occupancy must be regressed from noisy CSI with domain-specific features. | A two-stage framework: domain-specific feature engineering over filtered CSI amplitudes (temporal, nonlinear, spatial interaction and multipath-aware smoothing features), then a gradient boosting regressor for the primary pattern plus a histogram-based regressor modelling structured residual errors. | On the controlled dataset RMSE 0.1292, MAE 0.0952, R² 0.9918; on the uncontrolled dataset RMSE 1.3270, MAE 1.0933, R² 0.8199, retaining over 82.6% of the controlled accuracy, with removing multipath-aware smoothing features raising MAE by 426%. Key finding: residual correction plus multipath-aware features keeps occupancy estimation usable as the setting moves from controlled to uncontrolled. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that ground-truth occupancy collection for the uncontrolled setting is not described. | **E**: Adequate — The claim is degradation-bounded occupancy estimation outside controlled settings, and the design evaluates on both a controlled and a real uncontrolled dataset with ablations isolating the key …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the feature …; **A**: Adequate — Three error metrics are reported for both settings plus a quantified ablation effect, making the claim checkable; the ground-truth acquisition and uncertainty of the uncontrolled labels are not … | ABSTRACT_ONLY | DOI 10.22266/ijies2025.0831.48 |
| S2-610 | AI-Enabled Wireless Sensing for Temperature Monitoring of Cold Storage Facilities | Deng, Qizhang; Ni, Xiaotian; Zou, Butong; Li, Junye; Mishra, Deepak; Seneviratne, Aruna Prasad | 2025 | International Conference on Communications | conference paper | Refereed (conference) | Cold-storage facilities in pharmaceutical and food supply chains, monitoring temperature without dedicated IoT temperature sensors. | Testbed/experiment — a sensing framework implemented on Wi-Fi-enabled IoT hardware, evaluating classification accuracy at different locations within the facility. | Wi-Fi Sensing — the problem is that cold-storage integrity monitoring needs pervasive temperature awareness, and dedicated sensors add deployment and maintenance cost. | A framework that extracts Wi-Fi CSI from commercial IoT devices and classifies temperature ranges with a lightweight machine-learning model, with an empirical check of the CSI-to-temperature correlation across locations. | Classification of temperature ranges reaches 92% accuracy, and results empirically confirm the correlation between CSI and ambient temperature at different facility locations. Key finding: CSI tracks cold-storage temperature well enough for range classification with commodity IoT hardware. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the number of temperature ranges and the observed value spread are not stated. | **E**: Adequate — The claim is feasibility of CSI-based cold-storage temperature monitoring, and the design implements the framework on real IoT hardware and measures location-dependent accuracy, which suits a …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — One accuracy value (92%) is given for range classification, but the number of classes, the comparator (sensor baseline) and the temperature span are absent, so the practical adequacy cannot be fully … | ABSTRACT_ONLY | DOI 10.1109/icc52391.2025.11161216 |
| S2-611 | Advancing WiFi-based Imaging: An Approach for Real-Time Object Detection and Classification | Lubina, Benjamin; Sundaram, Ramakrishnan | 2025 | ASEE North Central Section Conference | conference paper | Refereed (conference) | Not accessed — no text other than the title and bibliographic metadata was retrievable, so the deployment context the paper addresses cannot be read from the record. | Not accessed — the abstract and full text were not retrievable from OpenAlex, Crossref or the publisher, so no validation design is reported in the accessible material. | Wi-Fi Sensing — the title places the work on real-time object detection and classification through Wi-Fi-based imaging, but the specific problem addressed is not readable from the accessible record. | Not accessed — no technique can be established from the accessible material. | Not accessed — no outcome or metric can be established from the accessible material. | Not accessed — nothing beyond the title and bibliographic metadata was retrievable, so neither author-declared limitations nor any recoverable detail could be read. | **E**: Not accessed — No text other than the title and bibliographic metadata was accessible, so evidence adequacy cannot be judged.; **T**: Not accessed — No abstract or full text was retrievable (METADATA_ONLY); the technique could not be inspected at all, so no transparency judgment is made.; **A**: Not accessed — No text other than the title and bibliographic metadata was accessible, so whether the reported outcomes support the conclusion cannot be judged. | METADATA_ONLY | DOI 10.18260/1-2--54648 |
| S2-613 | Robust, Real-Time Respiratory Rate Estimation using Wi-Fi Channel State Information | Manikandan, S. K.; Angeline, M. Nisha; Suganya, V.; Chandrasekaran, Gokul | 2026 | International Conference on Multi-Agent Systems for Collaborative Intelligence (ICMSCI) | conference paper | Refereed (conference) | Privacy-preserving respiratory monitoring with commodity Wi-Fi in indoor settings, including low light, as an alternative to wearables and cameras. | Mixed — comprehensive synthetic-data-based tests under varied noise, multipath interference and signal distortion, plus a small-scale real-time demonstration on an ESP32 platform compared qualitatively against a commercial patient monitor. | Wi-Fi Sensing — the problem is respiratory-rate estimation that survives noise stress and multipath rather than only clean laboratory conditions. | A multi-stage pipeline: adaptive subcarrier selection, spatial separation by principal component analysis, harmonic validation, and a confidence-weighted Kalman filter for temporal smoothing. | Mean absolute error below 0.3 BPM in baseline conditions and 0.5 BPM under severe noise, with 95% sensing accuracy within a 1.5 m range. Key finding: confidence-weighted filtering of validated harmonics keeps respiratory-rate error sub-0.5 BPM under heavy noise, but the quantitative evidence is largely synthetic. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the real-hardware comparison against the patient monitor is qualitative and limited to 1.5 m. | **E**: Limited — The claim is robustness under noise, but the quantitative evidence is mostly from synthetic data with only a small qualitative hardware comparison, so the real-environment strength of the claim is …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Adequate — Errors are reported for baseline and severe-noise conditions with a stated range limit, and the metric matches the claim; the synthetic basis of those numbers is the main interpretive caveat. | ABSTRACT_ONLY | DOI 10.1109/icmsci67830.2026.11469453 |
| S2-614 | Poster Abstract: Q-Count, Single-Link Wifi CSI People Counting in Quasi-Static Offices | Zhevnenko, Dmitry; Makarov, Ilya; Kovalenko, Aleksandr; Чернышов, Евгений; Khrushchev, Alexandr; Mkhitarian, Artem; Makarov, Mikhail; Asyaev, Timur | 2026 | ACM/IEEE International Conference on Embedded Artificial Intelligence and Sensing Systems - Posters and Demos (SenSys-Adjunct) | conference paper | Refereed (conference) | Occupancy sensing for facility control in quasi-static offices where seated work weakens motion-driven CSI cues, using one 2.4 GHz link at 0.5 s cadence over 60 days. | Field/empirical — 60 days of continuous CSI and RSSI from a single link with camera-derived weak labels used only during collection, evaluated with strict chronological splits, and extended to room-transfer and 30-day-drift shifts. | Wi-Fi Sensing — the problem is counting people in the low-motion regime precisely where occupancy sensing is most useful, and keeping accuracy under deployment drift. | A single-link counting model trained on CSI and RSSI with weak video-derived count labels, evaluated with chronological (leakage-free) splits, integer-rounded outputs, and retraining experiments under room transfer and temporal drift. | MAE 0.423 with 64.2% exact-integer accuracy and 92.5% within ± 1 for counts of two or more; room transfer and 30-day drift degrade accuracy and maintenance retraining partially restores it. Key finding: long-duration single-link counting is feasible in quasi-static offices, with temporal drift as the dominant maintenance cost. | The abstract reports drift and room transfer as the deployment limits it quantifies, and states that maintenance retraining only partially restores accuracy; beyond these the discussion lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is deployment-grade counting over months from a single link, and the design uses 60 days of field data, leakage-free chronological splits and explicit shift tests, which fits a deployment …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the model …; **A**: Limited — Errors and integer accuracies are given, but key headline figures in the retrieved abstract are garbled by formatting loss and no confidence interval is reported, so the exact margins must be read … | ABSTRACT_ONLY | DOI 10.1109/sensys-adjunct71932.2026.00034 |
| S2-616 | STEA-QGAMetaLoc: a method for indoor positioning based on dynamic network optimization and rapid environmental adaptation | Wang, Sijia; Yu, Xiaomin; Hu, Yi; M, Li | 2026 | Engineering Research Express | journal article | Refereed (journal) | Wi-Fi fingerprinting-based indoor positioning for location-based services, where fingerprint databases are unstable under environmental dynamics and calibration is labour-intensive. | Testbed/experiment — experimental validation in a local environment reporting average positioning accuracy against a meta-learning baseline. | Wi-Fi Sensing — the problem is measurement uncertainty in fingerprint databases, expensive offline calibration, and poor transferability of positioning models to new environments. | A framework combining a K-multi-scale PCA preprocessing pipeline (K-means, wavelet decomposition and PCA) to build a high-fidelity fingerprint database, a spatial–temporal external attention mechanism for CSI feature extraction, and an enhanced quantum genetic algorithm with meta-learning that jointly optimises network structure and hyperparameters as a meta-calibration step. | Average positioning accuracy of 0.930 m, a 15.16% reduction in localization error relative to conventional meta-learning, outperforming classical and state-of-the-art algorithms. Key finding: jointly optimised structure and hyperparameters act as cheap meta-calibration that removes much of the recalibration burden. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that validation is in one local environment only. | **E**: Limited — The claim includes rapid adaptation to unseen environments, but the design validates in a single local environment, so the transferability half of the claim is not tested by the described experiments.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — One accuracy value and a relative error reduction against a single baseline are given, but the environment, dataset size and variance are absent, so the comparison cannot be sized. | ABSTRACT_ONLY | DOI 10.1088/2631-8695/aeb9a8 |
| S2-636 | Vision Transformers for Human Activity Recognition Using WiFi Channel State Information | Luo, Fei; Khan, Salabat; Jiang, Bin; Wu, Kaishun | 2024 | IEEE Internet of Things Journal | journal article | Refereed (journal) | ISAC-enabled Wi-Fi activity recognition using CSI rendered as spectral images (for example Doppler spectra), on the UT-HAR and NTU-Fi HAR public datasets. | Testbed/experiment — five Vision Transformer variants (vanilla ViT, SimpleViT, DeepViT, SwinTransformer, CaiT) evaluated on two public datasets along accuracy, model size and computational efficiency. | Wi-Fi Sensing — the problem is that Transformer architectures are well suited to CSI spectra but their use in Wi-Fi HAR is nascent and unevaluated across variants. | A comparative study applying five Vision Transformer architectures to Doppler-spectrum representations of CSI, benchmarked on accuracy, parameter count and compute. | The comparison yields guidelines for ViT selection in Wi-Fi HAR, taking accuracy, model size and efficiency together; no numeric values appear in the abstract. Key finding: ViT family choice trades accuracy against cost rather than dominating, so the field needs per-budget guidance instead of one best architecture. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that neither the winning architecture nor any accuracy is stated in the abstract. | **E**: Adequate — The claim is comparative guidance across architectures, and the design evaluates five named models on two public datasets on three axes, which substantiates a benchmarking claim.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the five …; **A**: Limited — No accuracy, size or compute value is reported, so the comparative guidance cannot be checked from the accessible text. | ABSTRACT_ONLY | DOI 10.1109/jiot.2024.3375337 |
| S2-637 | Wi-Fi CSI fingerprinting-based indoor positioning using deep learning and vector embedding for temporal stability | Reyes, Josyl Mariela R.; Ho, Ivan Wang‐Hei; Mak, Man‐Wai | 2024 | Expert Systems with Applications | journal article | Refereed (journal) | Not accessed — no text other than the title and bibliographic metadata was retrievable, so the deployment context the paper addresses cannot be read from the record. | Not accessed — the abstract and full text were not retrievable from OpenAlex, Crossref or the publisher, so no validation design is reported in the accessible material. | Wi-Fi Sensing — the title places the work on CSI-fingerprint indoor positioning with deep learning and vector embedding for temporal stability, but the specific problem addressed is not readable from the accessible record. | Not accessed — no technique can be established from the accessible material. | Not accessed — no outcome or metric can be established from the accessible material. | Not accessed — nothing beyond the title and bibliographic metadata was retrievable, so neither author-declared limitations nor any recoverable detail could be read. | **E**: Not accessed — No text other than the title and bibliographic metadata was accessible, so evidence adequacy cannot be judged.; **T**: Not accessed — No abstract or full text was retrievable (METADATA_ONLY); the technique could not be inspected at all, so no transparency judgment is made.; **A**: Not accessed — No text other than the title and bibliographic metadata was accessible, so whether the reported outcomes support the conclusion cannot be judged. | METADATA_ONLY | DOI 10.1016/j.eswa.2024.125802 |
| S2-638 | Slim-Sense: A Resource Efficient WiFi Sensing Framework towards Integrated Sensing and Communication | Singh, Vijay Kumar; Walecha, Aryan; Gera, Ashutosh; Jay, Rishabh; Bhattacharya, Arani; Maity, Mukulika | 2025 | Proceedings of the ACM on Interactive Mobile Wearable and Ubiquitous Technologies | journal article | Refereed (journal) | Future ISAC Wi-Fi networks that share frequency resources between communication and sensing, where collecting full-bandwidth CSI is costly to communication. | Testbed/experiment — evaluation on four CSI datasets collected by others plus one collected in 46 different environmental settings, compared against a state-of-the-art resource-saving solution. | Wi-Fi Sensing — the problem is that CSI sensing consumes expensive spectrum and antenna resources, so accuracy must be preserved while sensing on a fraction of them. | Slim-Sense: selecting the minimal relevant bandwidth and antenna subset using a sparse group regulariser together with hierarchical reinforcement learning, giving environment- and application-specific resource configurations. | Accurate sensing with only 24.42% of the bandwidth and 25% of the antennas, saving up to 92.9% of resources with under 5% accuracy reduction, and improving on the state of the art by up to 28.75% in resource saving and 42.18% in accuracy. Key finding: learned sparse resource selection matches full-resource sensing accuracy at a small fraction of the cost. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the under-5% accuracy cost is an aggregate across tasks. | **E**: Adequate — The claim is accuracy preservation at sharply reduced resource use, and the design evaluates on five datasets spanning environments and applications against a named state-of-the-art competitor, which …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Adequate — Resource and accuracy figures are reported on both sides for a named baseline, giving a checkable trade-off; per-dataset values and variance are not in the abstract. | ABSTRACT_ONLY | DOI 10.1145/3712271 |
| S2-639 | Accurate Passive Radar via an Uncertainty-Aware Fusion of Wi-Fi Sensing Data | Cominelli, Marco; Gringoli, Francesco; Kaplan, Lance; Srivastava, Mani B.; Cerutti, Federico | 2023 | International Conference on Information Fusion (FUSION) | conference paper | Refereed (conference) | Wi-Fi-based passive radar for human activity recognition, with out-of-distribution (black-swan) events that have little or no training data. | Testbed/experiment — fusion of data processed from different antennas of the same Wi-Fi receiver, compared with recent benchmarks, with out-of-distribution behaviour and latent-variable semantics examined. | Wi-Fi Sensing — the problem is that activity classifiers fail silently on events unlike their training data, and a sensing system must both classify and signal that an event is out of distribution. | Variational auto-encoders estimating the latent distribution that generated the data, combined with evidential deep learning for out-of-distribution detection, over multi-antenna fusion. | Fusion across antennas increases activity-recognition accuracy over recent benchmarks, predictions remain informative on out-of-distribution samples, and latent variables admit semantic interpretation in terms of physical phenomena. Key finding: latent-distribution modelling plus evidential uncertainty supports both accurate recognition and a usable out-of-distribution signal. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the work is framed as a first contribution and no numeric result appears. | **E**: Adequate — The claim is accuracy plus usable uncertainty on unseen events, and the design compares fused multi-antenna sensing against recent benchmarks and probes out-of-distribution behaviour, which fits the …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the VAE and …; **A**: Limited — The accuracy gain and the out-of-distribution behaviour are reported without any value or metric (no AUROC, no accuracy figure), so the strength of the claim cannot be assessed. | ABSTRACT_ONLY | DOI 10.23919/fusion52260.2023.10224098 |
| S2-640 | Neuro-Symbolic Fusion of Wi-Fi Sensing Data for Passive Radar with Inter-Modal Knowledge Transfer | Cominelli, Marco; Gringoli, Francesco; Kaplan, Lance; Srivastava, Mani B.; Bihl, Trevor; Blasch, Erik; Iyer, Nandini; Cerutti, Federico | 2024 | International Conference on Information Fusion (FUSION) | conference paper | Refereed (conference) | Indoor passive radar from Wi-Fi where human activity must be recognised with transparency, including simple movements such as leg or arm motion. | Testbed/experiment — training with declarative domain knowledge from a camera feed and fusion of signals from several receiver antennas, with results compared against state-of-the-art activity recognition and against finely labelled movement classifiers. | Wi-Fi Sensing — the problem is that data-driven Wi-Fi sensing lacks flexibility and transparency and needs specialised labelled data to distinguish elementary movements. | DeepProbHAR, a neuro-symbolic architecture that combines neural feature extraction with declarative symbolic domain knowledge derived from a camera feed, over multi-antenna signal fusion. | Results comparable to state-of-the-art activity recognition, and as a by-product the training generates specialised classifiers for simple movements that match models trained on finely labelled data. Key finding: symbolic domain knowledge substitutes for costly fine-grained labelling while yielding an interpretable decomposition into elementary movements. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that ‘initial evidence’ framing and the absence of numbers limit how far the comparable-performance claim can be read. | **E**: Adequate — The claim is comparable recognition plus an interpretable movement decomposition, and the design trains under camera-derived symbolic supervision and compares both the activity-level and …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — ‘Comparable to the state of the art’ and ‘match the accuracy’ are stated with no values, so neither the parity claim nor the by-product claim can be checked. | ABSTRACT_ONLY | DOI 10.23919/fusion59988.2024.10706320 |
| S2-644 | Implementing Wi-Fi CSI-based room-level occupancy Estimation: an experimental study in multi-zone residential environments | Jung, Minyoung; Lee, Joosang; Kim, Dong-Hyun; Park, Dongjun; Kim, Taeyeon | 2025 | Journal of Building Engineering | journal article | Refereed (journal) | Not accessed — no text other than the title and bibliographic metadata was retrievable, so the deployment context the paper addresses cannot be read from the record. | Not accessed — the abstract and full text were not retrievable from OpenAlex, Crossref or the publisher, so no validation design is reported in the accessible material. | Wi-Fi Sensing — the title places the work on an experimental implementation of room-level occupancy estimation from CSI in multi-zone residential environments, but the specific problem addressed is not readable from the accessible record. | Not accessed — no technique can be established from the accessible material. | Not accessed — no outcome or metric can be established from the accessible material. | Not accessed — nothing beyond the title and bibliographic metadata was retrievable, so neither author-declared limitations nor any recoverable detail could be read. | **E**: Not accessed — No text other than the title and bibliographic metadata was accessible, so evidence adequacy cannot be judged.; **T**: Not accessed — No abstract or full text was retrievable (METADATA_ONLY); the technique could not be inspected at all, so no transparency judgment is made.; **A**: Not accessed — No text other than the title and bibliographic metadata was accessible, so whether the reported outcomes support the conclusion cannot be judged. | METADATA_ONLY | DOI 10.1016/j.jobe.2025.113155 |
| S2-646 | Spider-Sense: Wi-Fi CSI as a Sixth Sense for Early Detection in Network Intrusion Detection Systems | Almeida, Felipe Silveira de; Trindade, Eduardo Fabrício Gomes; Pettersson, Mats Ingemar; Machado, Renato; Pereira, Lourenço Alves | 2024 | Globecom | conference paper | Refereed (conference) | Network intrusion detection extended to the physical and link layers, detecting attackers before they associate with a target Wi-Fi network. | Testbed/experiment — 800,000 instances collected across three device environments (laptops, iPhones, Android devices) with five classical machine-learning models compared. | Wi-Fi Sensing — the problem is that intrusion detection fires only once the attacker is already inside the network, so threat signals must be taken from physical-layer CSI during brute-force attempts. | CSI amplitude variation across subcarriers during brute-force attacks, treated as a physical-layer indicator and classified by SVM, random forest, decision tree, k-NN and Naive Bayes. | A decision tree reaches 99.95% accuracy and F1-score on the comparison across 800,000 instances, with subcarrier amplitude patterns during attacks clearly distinct from benign activity. Key finding: pre-association attack activity is separable from benign traffic in CSI, enabling detection before network entry. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that attacks and benign traffic are drawn from the same three controlled device environments. | **E**: Adequate — The claim is early detection before association, and the design compares attack and benign CSI across three device environments with five classifiers, which is proportionate; the pre-association …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the feature …; **A**: Limited — Accuracy and F1 of 99.95% are reported for one classifier but per-class behaviour, the attack-type breakdown and any false-positive cost are absent, so the operational value is hard to judge. | ABSTRACT_ONLY | DOI 10.1109/globecom52923.2024.10901597 |
| S2-649 | Toward Hybrid Wi-Fi HaLow Radar CSI Coverage Estimation in Collapsed Structures | Khan, Muhammad Faizan; Wang, Guojun; Zheng, Zhigao; Liu, Xiangyong | 2024 | IEEE Transactions on Consumer Electronics | journal article | Refereed (journal) | Search-and-rescue sensing in earthquake rubble, using 902 MHz Wi-Fi HaLow because higher-frequency Wi-Fi interacts poorly with debris. | Mixed — site inspections of earthquake-affected areas, adaptation of FMCW, pulse-Doppler and UWB radar techniques to 902 MHz, fusion into a hybrid HaLow radar, and simulation-based evaluation. | Wi-Fi Sensing — the problem is that reliable sensing through rubble needs coverage as well as penetration, and CSI coverage in collapsed structures is unstudied. | A hybrid Wi-Fi HaLow radar that converts conventional FMCW, pulse-Doppler and UWB signalling to 902 MHz in line with the structural-engineering characteristics of the debris, then fuses the components for debris identification. | Simulation outcomes are reported as surpassing previous research, with no value given. Key finding: 902 MHz HaLow with multi-radar fusion is proposed as a debris-assessment route, but the reported support is simulation only. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that no rubble-penetration measurement or numeric result is stated. | **E**: Limited — The claim concerns real collapsed-structure rescue sensing, but the evaluation reported is simulation and site inspection, with no through-rubble measurement, so the design does not reach the …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the radar …; **A**: Limited — The superiority claim carries no metric, value or baseline, so the simulation outcome cannot be assessed. | ABSTRACT_ONLY | DOI 10.1109/tce.2024.3416166 |
| S2-650 | Hybrid Inception-BiLSTM and SVM for Enhanced CSI-Based Human Activity Recognition | Fernandes, Alison M.; Monego, Hermes Irineu Del; Chang, Bruno S.; Munaretto, Anelise; Fontes, Hélder; Campos, Rui | 2025 | IFIP Wireless Days | conference paper | Refereed (conference) | Device-free human activity recognition as a privacy-preserving alternative to vision, operating on Doppler traces derived from Wi-Fi CSI. | Testbed/experiment — classification experiments on Doppler traces with confusion matrices and several performance metrics reported. | Wi-Fi Sensing — the problem is extracting multi-scale local motion structure and long-range temporal dependency from CSI-derived Doppler traces at high accuracy. | A hybrid architecture in which an Inception module extracts multi-scale local features from Doppler traces, a bidirectional LSTM models long-range temporal dependency, and a non-linear SVM post-processing stage refines the decision boundaries. | Accuracy approaching 99% in identifying distinct human movements, validated with confusion matrices and additional metrics. Key finding: a non-linear SVM post-processing stage measurably sharpens deep-model decision boundaries for CSI activity classification. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the dataset, activity set and baseline comparisons are not named. | **E**: Limited — The claim is near-ceiling accuracy, but the abstract names no dataset, no activity count and no baseline, so the conditions that produced ’approaching 99%’ cannot be inspected.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — A single aggregate accuracy and confusion matrices are mentioned without values or a comparator, and no cross-environment condition is described, so the result cannot be placed. | ABSTRACT_ONLY | DOI 10.1109/wd67713.2025.11302741 |
| S2-651 | Seeing Without Alarming Thief: Passive WiFi Sensing for Indoor Security Monitoring | Chang, Shu‐Ying; Liang, Hung-Wen; Nguyen, Van-Linh; Lin, Po‐Ching | 2023 | IEEE Military Communications Conference (MILCOM) | conference paper | Refereed (conference) | Indoor security and privacy of homes equipped with current commercial Wi-Fi (IEEE 802.11ax), examined from an attacker’s perspective. | Testbed/experiment — an assessment using the latest commercial Wi-Fi generation, with the receiver placed in a sibling room or non-line-of-sight position relative to the monitored space. | Wi-Fi Sensing — the problem is that the surveillance side of Wi-Fi sensing (tracking, presence inference) is under-examined compared with authentication attacks, so a thief’s capability to determine whether a house is occupied must be characterised. | A passive sensing assessment on 802.11ax hardware that infers room entry and exit from received signal variation without transmitting dedicated sensing traffic. | The abstract reports that the system reliably detects when a person enters or exits a room even with the receiver in a sibling room or non-line-of-sight, and concludes that Wi-Fi surveillance is a genuine and significant privacy issue, with no numeric result. Key finding: passive monitoring of commercial Wi-Fi already suffices for occupancy surveillance through walls. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that no detection rate or distance is quantified. | **E**: Adequate — The claim is that passive sensing on current commercial hardware is sufficient for surveillance, and the design demonstrates exactly that capability on 802.11ax hardware including through-wall …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the passive …; **A**: Limited — The capability is asserted qualitatively with no detection rate, false-alarm rate or distance, so the strength of the threat cannot be sized from the abstract. | ABSTRACT_ONLY | DOI 10.1109/milcom58377.2023.10356277 |
| S2-652 | SandDune: Single ANtenna Device for Detecting User’s Natural Eating Habits | Jain, Shreyans; Bhisikar, Yash; Ghosh, Surjya; Pierson, Timothy J.; Sen, Sougata | 2025 | IEEE International Conference on Pervasive Computing and Communications Workshops (PerCom Workshops) | conference paper | Refereed (conference) | Continuous, unobtrusive eating-activity monitoring for health and well-being, using inexpensive single-antenna Wi-Fi IoT devices instead of the multi-antenna rigs previous CSI work assumed. | Testbed/experiment — a system tested on CSI from single-antenna infrastructure devices, reporting discrimination against other activities and gesture-level counting error. | Wi-Fi Sensing — the problem is whether low-cost single-antenna devices, which cannot observe spatial CSI features, can still detect an activity and characterise its internal gestures. | SandDune, an infrastructure-based system that continuously monitors CSI for eating, then scrutinises the signal to identify each hand-to-mouth gesture within an eating episode. | Eating is distinguished from other activities with an F1-score of 85.54%, and the number of hand-to-mouth gestures in an episode is counted to within ± 3. Key finding: single-antenna commodity devices carry enough information for episode-level eating detection and coarse gesture counting. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that participant count and meal conditions are not described. | **E**: Adequate — The claim is bounded to demonstrating that single-antenna devices can monitor eating, and the design tests both activity discrimination and gesture-level counting on such hardware, which is precisely …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Adequate — A classification F1 and a counting error bound are both reported, matching the two claimed capabilities; participant numbers and variance are not in the abstract. | ABSTRACT_ONLY | DOI 10.1109/percomworkshops65533.2025.00164 |
| S2-653 | Indoor Localization using Compact, Telemetry-Agnostic, Transfer-Learning Enabled Decoder-Only Transformer | Bhatia, Nayan Sanjay; Kocheta, Pranay; Elliott, Russell; Kuttivelil, Harikrishna; Obraczka, Katia | 2026 | IEEE International Conference on Pervasive Computing and Communications Workshops (PerCom Workshops) | conference paper | Refereed (conference) | Indoor Wi-Fi positioning in heterogeneous deployments where devices, channels and propagation conditions change, and large-scale calibration is infeasible. | Testbed/experiment — a comparison against state-of-the-art methods across several telemetry types, plus few-shot adaptation experiments with a handful of calibration points per device and robustness tests with missing access points. | Wi-Fi Sensing — the problem is that fingerprinting and model-based positioning need labour-intensive calibration and degrade quickly when devices, channels or conditions change. | Locaris, a decoder-only large language model that treats each access-point measurement as a token so raw telemetry is ingested without preprocessing, fine-tuned per dataset to regress device location directly. | Locaris matches or surpasses state-of-the-art methods across telemetry types, reaches sub-metre accuracy with a few hundred samples, survives missing access points, and adapts to unseen devices with a handful of calibration points. Key finding: token-level LLM regression removes the handcrafted calibration step from indoor positioning. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that ‘sub-metre’ is not given as a distribution or per-telemetry value. | **E**: Adequate — The claim is calibration-free accuracy across heterogeneous telemetry, and the design compares against state-of-the-art methods over multiple telemetry types with few-shot and missing-AP stress …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — The results are stated as ‘matches or surpasses’ with ‘sub-metre’ and ‘centimetre-level’ descriptors rather than values, so the accuracy comparison cannot be sized. | ABSTRACT_ONLY | DOI 10.1109/percomworkshops68308.2026.11585338 |
| S2-654 | WiZeCSi: Toward Wi-Fi-Based Single-Link Zero-Effort Cross-Domain Gesture Recognition | Dai, Tonghua; Khorov, Evgeny | 2026 | IEEE Access | journal article | Refereed (journal) | Wi-Fi gesture recognition in real deployments where only a limited number of access points are under the operator’s control, so multi-link sensing is unavailable. | Testbed/experiment — evaluation on the popular Widar3 dataset with in-domain and cross-domain accuracies reported for single-link sensing. | Wi-Fi Sensing — the problem is that high sensing accuracy is usually built on multiple simultaneous links, which is impossible when only one link is controllable. | WiZeCSi, with multi-ratio augmentation and link-mixing methods that convert CSI into single-link–single-ratio samples and expand the dataset, enabling sensing with arbitrary link combinations and cross-link operation. | 98.3% in-domain accuracy and above 96.6% cross-domain accuracy in single-link sensing, reported as state of the art, with link switching and device relocation handled by the same design. Key finding: aggressive augmentation recovers multi-link-level accuracy from a single link. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that evaluation uses the Widar3 dataset only. | **E**: Adequate — The claim is single-link state-of-the-art accuracy including under link switching, and the design evaluates in-domain and cross-domain on a named public dataset with the relabelling conditions the …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Adequate — Both the in-domain and the cross-domain accuracy are reported with a floor value (above 96.6%), so the claim is traceable; per-domain values and variance are not given. | ABSTRACT_ONLY | DOI 10.1109/access.2026.3677814 |
| S2-655 | Towards Causally Interpretable Wi-Fi CSI-Based Human Activity Recognition with Discrete Latent Compression and LTL Rule Extraction | Cotti, Luca; Lavazza, Luca; Cominelli, Marco; Han, Liying; Dong, Gaofeng; Gringoli, Francesco; Srivastava, Mani B.; Bihl, Trevor; Blasch, Erik P.; Brigham, Daniel O.; Combs, Kara; Kaplan, Lance; Cerutti, Federico | 2026 | International Conference on Information Fusion (FUSION) | conference paper | Refereed (conference) | Wi-Fi CSI human activity recognition where causal interpretability and symbolic controllability are required while operating directly on high-dimensional raw CSI. | Testbed/experiment — results are reported for the proposed pipeline on CSI activity recognition, but the abstract names no benchmark dataset or comparator. | Wi-Fi Sensing — the problem is that deep CSI models are opaque and hard to modify while purely symbolic approaches cannot consume raw CSI streams, so interpretability and performance appear mutually exclusive. | CSI magnitude windows compressed by a categorical variational autoencoder with Gumbel-Softmax latents under a capacity-controlled objective; the frozen encoder maps windows to one-hot latent trajectories, causal discovery estimates class-conditional temporal dependency graphs, and statistically supported lagged dependencies become Linear Temporal Logic rules that form a deterministic classifier without a learned discriminative head. | The pipeline is reported as competitive while preserving explicit temporal and causal structure, and antenna-specific rule sets can be combined symbolically without retraining; no value is given. Key finding: deterministic symbolic classification over discrete latents is a viable alternative to end-to-end CSI models, though the competitive claim is unquantified in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the evaluation dataset and baselines are not named. | **E**: Limited — The claim is competitive performance plus interpretability, but the abstract names no dataset, no comparator and no evaluation protocol, so the comparative half of the claim is not inspectable from …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — ‘Competitive performance’ is asserted with no accuracy, rule count, or comparison value, so the outcome cannot be checked. | ABSTRACT_ONLY | DOI 10.23919/fusion67272.2026.11726698 |
| S2-656 | PRIVAtE: Passive Radar Interpretability using Variational Auto Encoders | Cominelli, Marco; Braca, Paolo; Millefiori, Leonardo Maria; Kaplan, Lance; Srivastava, Mani B.; Gringoli, Francesco; Cerutti, Federico | 2023 | IEEE International Workshop on Technologies for Defense and Security (TechDefense) | conference paper | Refereed (conference) | Wi-Fi passive radar used for situational understanding, where human analysts need interpretable intelligence from the sensed signals. | Mixed — a theoretical performance analysis of machine-learning binary classification including error probabilities from a statistical test learned in training, demonstrated on a recent antenna-level dataset of latent distributions. | Wi-Fi Sensing — the problem is that passive-radar sensing produces compressive latent features whose informativeness for analysts is unquantified. | PRIVAtE, which estimates latent distributions per antenna of a single Wi-Fi receiver with a variational autoencoder and analyses binary-classification error probability with a statistical test grounded in the training phase. | The compressed latent data are shown to be statistically very informative for situational understanding, supported by the error-probability analysis, with no numeric value in the abstract. Key finding: VAE latents carry statistically demonstrable classification information, giving analysts a defensible interpretability argument. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the analysis is for binary classification only. | **E**: Adequate — The claim is that latent compression remains informative and this is provable, and the design pairs a theoretical error-probability analysis with a demonstration on an existing dataset, which is the …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the VAE and …; **A**: Limited — The informativeness conclusion is stated qualitatively with no error-probability value, classification accuracy or dataset scale, so the analytical result cannot be checked. | ABSTRACT_ONLY | DOI 10.1109/techdefense59795.2023.10380847 |
| S2-657 | Visualizing the Invisible: Object Detection via Wi-Fi Signal Mapping Emulation | Lubina, Benjamin; Sundaram, Ramakrishnan | 2024 | ASEE North Central Section Conference | conference paper | Refereed (conference) | Not accessed — no text beyond the title and bibliographic metadata was retrievable, so the deployment context the paper addresses cannot be read from the record. | Not reported — the only abstract text retrieved is a truncated 78-character fragment, so no validation design can be read. | Wi-Fi Sensing — the title places the work on object detection through emulated Wi-Fi signal mapping, but the specific problem addressed cannot be established because the retrieved abstract is a fragment. | Not accessed — the retrieved abstract fragment names no method and the full text was not accessed. | Not reported — the fragment carries no outcome, metric or finding, and the results sections were not accessed. | Not accessed — the abstract retrieved from the OpenAlex record is truncated to a 78-character fragment, so neither author-declared limitations nor any methodological detail could be read. | **E**: Not reported — The retrieved abstract is a truncated fragment carrying no description of any study, so the inspected portion provides no criterion information.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names nothing, so …; **A**: Not reported — The fragment states no outcome, so the inspected portion provides nothing on which to judge metric proportionality. | ABSTRACT_ONLY | DOI 10.18260/1-2--45648 |
| S2-658 | WirelessEye - Seeing over WiFi Made Accessible | Kindt, Philipp H.; Turetta, Cristian; Demrozi, Florenc; Masrur, Alejandro; Pravadelli, Graziano; Chakraborty, Samarjit | 2024 | IEEE International Conference on Pervasive Computing and Communications Workshops (PerCom Workshops) | conference paper | Refereed (conference) | Practical Wi-Fi sensing on low-cost hardware such as a Raspberry Pi, aimed at researchers and practitioners who need to bootstrap sensing systems. | Not reported — the abstract describes a software framework consolidating collection, visualisation and real-time model execution, and reports no evaluation of the framework itself. | Wi-Fi Sensing — the problem is that Wi-Fi sensing tools are scattered, each purpose-built, so even identifying the necessary processing steps or comparing models is difficult. | WirelessEye, a freely available generic framework that consolidates all necessary processing steps from data collection and visualisation to running several machine-learning models in real time for comparison on low-cost hardware. | Not reported — the abstract states the framework’s scope and intended benefit but gives no measured outcome, such as runtime, accuracy or adoption evidence. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that no usability or performance evaluation is described. | **E**: Limited — The implicit claim is that a generic framework lowers the barrier to Wi-Fi sensing, but the abstract reports no evaluation of that framework on real tasks, so from the inspected text the claim rests …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Not reported — No metric, measurement or comparison is reported for the framework, so the inspected portion provides no basis for judging assessment adequacy. | ABSTRACT_ONLY | DOI 10.1109/percomworkshops59983.2024.10503162 |
| S2-659 | For Your Eyes Only: Bridging Privacy and Sensing in Wi-Fi Networks Through CSI Obfuscation | Alghisi, Giovanni Angelo; Gringoli, Francesco; Cominelli, Marco; Raza, Shabbir; Cigno, Renato Lo | 2025 | Mediterranean Communication and Computer Networking Conference (MedComNet) | conference paper | Refereed (conference) | Secure Wi-Fi sensing deployments in which CSI is deliberately obfuscated to block unauthorised surveillance while legitimate sensing must be restored. | Testbed/experiment — a case study of device-free localization with two CSI obfuscation patterns at three distortion strengths, described as early results. | Wi-Fi Sensing — the problem is that CSI obfuscation blocks malicious sensing and legitimate sensing alike, so authorised receivers need a way to undo the pre-distortion. | CSI de-obfuscation in which an authorised receiver compensates for the transmitter’s pre-distortion, evaluated over two obfuscation patterns and three distortion strengths for device-free localization. | Stronger distortion is more effective but harder to reverse; proper de-obfuscation can almost completely restore localization accuracy, though reversal becomes difficult when the pattern introduces spectral notches. Key finding: obfuscation is reversible in the well-conditioned regime, which makes privacy-preserving sensing feasible but pattern-dependent. | The abstract states that de-obfuscation becomes challenging when the obfuscation pattern introduces notches (subcarriers near zero) and that results are early; the fuller limitation section lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is a feasibility and its boundary condition, and the design sweeps two patterns across three distortion strengths on a defined localization task, which is proportionate to an early-results …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — The restoration result is described as ‘almost completely’ with no error value, and the boundary condition is qualitative, so the quantitative extent of recovery cannot be read. | ABSTRACT_ONLY | DOI 10.1109/medcomnet65822.2025.11103523 |
| S2-661 | Transforming Decoder-Only Transformers for Accurate WiFi-Telemetry Based Indoor Localization | Bhatia, Nayan Sanjay; Obraczka, Katia | 2025 | arXiv (Cornell University) | preprint | Not refereed (preprint at accessed version) | Indoor Wi-Fi positioning for asset tracking and navigation across vendor-specific telemetry formats, where environmental change and hardware heterogeneity limit adoption. | Testbed/experiment — experiments comparing against state-of-the-art methods across multiple telemetry types (RSSI, FTM, CSI), with few-shot experiments showing ‘sub-meter accuracy’ with a few hundred samples and ‘centimetre-level’ accuracy for CSI. | Wi-Fi Sensing — the problem is that no single model handles the variation in vendor telemetry and propagation conditions, so localization needs handcrafted processing and calibration per deployment. | WiFiGPT, a generative pretrained Transformer that captures spatial patterns in noisy wireless telemetry and regresses location directly from raw signal descriptions without handcrafted signal processing or calibration. | Reported to reach sub-metre accuracy for RSSI and FTM and centimetre-level precision for CSI, matching or surpassing conventional methods across telemetry types. Key finding: LLM-scale sequence models absorb telemetry heterogeneity that conventional pipelines require bespoke engineering for. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the accuracy descriptors are not given as error distributions or per-dataset values. | **E**: Adequate — The claim is calibration-free accuracy across telemetry types, and the design compares against state-of-the-art methods on multiple telemetry types with few-shot conditions, which is the comparison …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — Accuracy appears only as verbal descriptors (sub-metre, centimetre-level) with no numeric error, baseline value or variance, so the superiority claim cannot be sized. | ABSTRACT_ONLY | DOI 10.48550/arxiv.2505.15835 |
| S2-662 | Scale What Counts, Mask What Matters: Evaluating Foundation Models for Zero-Shot Cross-Domain Wi-Fi Sensing | Cheng, Jiang,; Yihe, Yan,; Yanxiang, Wang,; Chou, Chun Tung; Wen, Hu, | 2025 | arXiv (Cornell University) | preprint | Not refereed (preprint at accessed version) | Zero-shot cross-domain Wi-Fi sensing across 14 datasets, four device types and the 2.4/5/6 GHz bands with 20–160 MHz bandwidths, for activity recognition, gesture recognition and user identification. | Testbed/experiment — masked-autoencoding pretraining and evaluation on over 1.3 million samples from 14 datasets, with large-scale cross-domain evaluation designed to disentangle data diversity from model capacity. | Wi-Fi Sensing — the problem is that domain shift across environments, hardware and users defeats models trained on modest fragmented datasets, so the field must know whether more data or bigger models is the lever. | Masked-autoencoding-style self-supervised pretraining on the largest assembled heterogeneous CSI collection, with controlled scaling comparisons over data volume and model capacity and downstream cross-domain evaluation on three task families. | Unseen-domain performance improves log-linearly with pretraining data; larger models give only marginal gains at current data volume; large-scale pretraining improves cross-domain accuracy by 2.2% to 15.7% over supervised baselines. Key finding: data scale and diversity, not model capacity, is the current bottleneck for Wi-Fi sensing generalization. | The abstract itself states the conclusion is conditional on the current data volume — larger models give only marginal gains at present scale — which bounds the scaling claim to the assembled corpus; further limitations are outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is which factor limits cross-domain generalization, and the design is a controlled large-scale study that varies data volume and capacity separately across 14 datasets, which is exactly the …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Adequate — Improvements are quantified with a range (2.2% to 15.7%), the log-linear trend is stated, and the negative result for model scale is reported alongside, giving a checkable account; variance across … | ABSTRACT_ONLY | DOI 10.48550/arxiv.2511.18792 |
| S2-664 | Human flow detection using CSI technology combined with STFT and machine learning | Lin, We-Ling; Chen, Li-Syuan; Ou, Jun-Jia | 2025 | International Journal of Applied Science and Engineering | journal article | Refereed (journal) | Pedestrian-flow monitoring in crowded public venues such as museums, exhibition centres and amusement parks, for enterprise management, healthcare and public safety. | Testbed/experiment — lightweight Wi-Fi transceivers collecting signal perturbations from passing people, with a custom labelling and balancing method, STFT features and four classification algorithms compared. | Wi-Fi Sensing — the problem is that cameras and infrared sensors raise privacy and environment-dependence issues, so pedestrian flow must be sensed from wireless signal variation instead. | STFT conversion of CSI into time–frequency representations after custom labelling and balancing, fed to random forest, SVM, XGBoost and gradient boosting classifiers. | All four models perform well, with the random forest reaching 99% accuracy when detecting zero, one or two people passing through the monitored area. Key finding: time–frequency CSI features with standard classifiers suffice for accurate low-count pedestrian flow, but the evaluated count range is narrow. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the reported accuracy covers only zero to two people. | **E**: Adequate — The claim is accurate pedestrian-flow detection, and the design compares four learners on purpose-collected CSI with a balancing procedure, which is proportionate to the narrow counting claim; the …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — Only one accuracy value is reported and only for the 0–2 person regime, with no per-class results or crowd-density conditions matching the venue application, so the claim cannot be extended to the … | ABSTRACT_ONLY | DOI 10.6703/ijase.202503_22(1).001 |
| S2-665 | CSI-Cro: A Cross-Domain Sign Language Recognition System Based on Dual-Attention Feature Decoupled Network | Zheng, Junru; Liang, Sihan; Li, Wenlin; Sun, Gaofei; Xian, Xiaobing | 2025 | Lecture notes in computer science | conference paper | Refereed (conference) | Not accessed — no text other than the title and bibliographic metadata was retrievable, so the deployment context the paper addresses cannot be read from the record. | Not accessed — the abstract and full text were not retrievable from OpenAlex, Crossref or the publisher, so no validation design is reported in the accessible material. | Wi-Fi Sensing — the title places the work on cross-domain sign-language recognition with a dual-attention feature-decoupled network, but the specific problem addressed is not readable from the accessible record. | Not accessed — no technique can be established from the accessible material. | Not accessed — no outcome or metric can be established from the accessible material. | Not accessed — nothing beyond the title and bibliographic metadata was retrievable, so neither author-declared limitations nor any recoverable detail could be read. | **E**: Not accessed — No text other than the title and bibliographic metadata was accessible, so evidence adequacy cannot be judged.; **T**: Not accessed — No abstract or full text was retrievable (METADATA_ONLY); the technique could not be inspected at all, so no transparency judgment is made.; **A**: Not accessed — No text other than the title and bibliographic metadata was accessible, so whether the reported outcomes support the conclusion cannot be judged. | METADATA_ONLY | DOI 10.1007/978-981-96-8728-2_2 |
| S2-666 | ESP32-Driven Real-Time Indoor Localization Using Wi-Fi RSSI and a Simple Path Loss Model | Waddar, Rohit; Patil, Anchal Aravind; Korimath, Gangadharayya; Kalyani, Rohit; Shirol, Suhas B.; Iyer, Nalini C. | 2025 | International Conference on Emerging Technologies in Computing and Communication (ETCC) | conference paper | Refereed (conference) | Real-time indoor localization and navigation for autonomous ground vehicles in GPS-denied spaces such as warehouses, office buildings and underground facilities. | Testbed/experiment — a system implemented on the QCar robotic platform with ESP32 microcontrollers, comparing triangular and square anchor geometries. | Wi-Fi Sensing — the problem is that RSSI-based trilateration is noisy and inaccurate on low-cost microcontrollers, so distance estimation needs smoothing and geometry matters. | Weighted averaging combined with a path-loss model for distance estimation from multiple access points, real-time RSSI smoothing, trilateration for position, and a comparative evaluation of triangular versus square anchor layouts. | Average localization accuracy of 97.6% with triangular configurations and 90.6% with square layouts. Key finding: anchor geometry is a first-order design variable for low-cost RSSI trilateration, with triangular placement markedly better. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that ‘accuracy’ is reported as a percentage without a ground-truth error in metres. | **E**: Adequate — The claim is a geometry-dependent accuracy comparison for a low-cost implementation, and the design compares both anchor layouts on a real robotic platform, which fits the claim.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — The percentages are given without a metric definition, area size or baseline, so the absolute positioning performance cannot be judged from the abstract. | ABSTRACT_ONLY | DOI 10.1109/etcc65847.2025.11108539 |
| S2-667 | Robotic Surveillance with Channel State Information for Object Tracking and Counting | Zandi, Rojin; Behzad, Kian; Mordad, Maral; Salehinejad, Hojjat; Siami, Milad | 2025 | IEEE International Symposium on Personal, Indoor and Mobile Radio Communications (PIMRC) | conference paper | Refereed (conference) | Indoor detection and enumeration of mobile robots in smart warehouses, collaborative robotics and automated logistics, in GPS-denied environments. | Not reported — the abstract describes a CSI-driven framework for estimating robot count and localizing a robot within zones in a controlled indoor setting, and reports no experimental result. | Wi-Fi Sensing — the problem is that vision-based robot localization and counting suffer occlusion, illumination variation and computational overhead, so device-free Wi-Fi sensing is proposed instead. | A CSI-driven framework using fine-grained channel measurements from existing Wi-Fi infrastructure to estimate the number of mobile robots and localize an individual robot within predefined spatial zones. | Not reported — no accuracy, count error, latency or baseline comparison appears in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the controlled indoor setting and robot count range are not described. | **E**: Limited — The claim is a working counting and localization framework, but the abstract reports no experiment, dataset, robot count or comparison, so the design behind the claim cannot be inspected at all.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Not reported — The inspected portion gives no outcome, so nothing supports a proportionality judgment. | ABSTRACT_ONLY | DOI 10.1109/pimrc62392.2025.11275155 |
| S2-669 | A Study of Spectrogram-based Convolutional Neural Network for Jamming Attack Detection in IEEE 802.11 WLANs | Soeharwinto, Soeharwinto; Efendi, Syahril; Fahmi, Fahmi; Budiman, Mohammad Andri | 2025 | International Conference on Electrical, Telecommunication and Computer Engineering (ELTICOM) | conference paper | Refereed (conference) | Physical-layer security of IEEE 802.11 wireless LANs, where jamming must be distinguished from normal operation. | Not reported — the abstract is written prospectively (‘is expected to’, ‘forthcoming experimental activities will evaluate’) and reports no completed evaluation. | Wi-Fi Sensing — the problem is that handcrafted-feature jamming detectors adapt poorly to dynamic environments, so a learned time–frequency representation is proposed. | A spectrogram-based convolutional neural network that converts raw wireless signals into time–frequency images for classification between normal and jamming conditions. | Not reported — the abstract states intended outcomes (high detection accuracy, robustness across jamming scenarios) and defers the experimental evaluation, so no reported result exists in the accessible text. | Not accessed — the abstract declares no limitation because it reports no completed study; the intended evaluation is described as forthcoming, and the fuller text was not accessed. | **E**: Limited — The claim is that a spectrogram CNN improves jamming detection, but the abstract states the evaluation is still forthcoming, so the design described cannot yet substantiate the claim it aims at.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the input …; **A**: Not reported — No result, metric or comparison is reported in the accessible portion, so there is nothing to assess against the claim. | ABSTRACT_ONLY | DOI 10.1109/elticom67568.2025.11335859 |
| S2-671 | CSIWatch: Detecting Eating Activity Using CSI Data From a Smartwatch Worn on the Non-Dominant hand | Jain, Shreyans; Robinson, Thomas; Ghosh, Surjya; Pierson, Timothy J.; Sen, Sougata | 2026 | IEEE International Conference on Pervasive Computing and Communications Workshops (PerCom Workshops) | conference paper | Refereed (conference) | Wearable Wi-Fi CSI sensing on a smartwatch worn on the non-dominant hand, for eating-behaviour monitoring in everyday use. | Testbed/experiment — a small user study in which a wrist-worn device captures CSI and an SVM with polynomial kernel classifies eating across several scenarios. | Wi-Fi Sensing — the problem is that eating-detection studies require the watch on the dominant hand, which users find unnatural, so the sensing must work from the non-dominant wrist. | CSIWatch, a wrist-worn system that captures Wi-Fi CSI and exploits movement-induced perturbations with machine-learning classification, evaluated with a support-vector machine using a polynomial kernel. | F1-scores of up to 80% for eating detection across scenarios with the watch on the non-dominant hand. Key finding: non-dominant-hand CSI sensing is viable for eating detection, at an accuracy below dominant-hand studies. | The abstract labels the evaluation a small user study, which bounds generalization; participant count and comparison with dominant-hand baselines lie outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is a feasibility demonstration for a constrained wearable placement, and the design evaluates that placement directly in a user study, which fits a feasibility claim.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — The best F1 (80%) is reported as an upper bound across scenarios with no per-scenario values, participant count or comparison against a dominant-hand system, so the gap to prior work cannot be sized. | ABSTRACT_ONLY | DOI 10.1109/percomworkshops68308.2026.11585336 |
| S2-693 | Password-Stealing without Hacking: Wi-Fi Enabled Practical Keystroke Eavesdropping | Hu, Jingyang; Wang, H.; Zheng, Tianyue; Hu, Jingzhi; Chen, Zhe; Jiang, Hongbo; Luo, Jun | 2023 | ACM SIGSAC Conference on Computer and Communications Security (CCS) | conference paper | Refereed (conference) | Privacy attack on smartphone keystroke entry, using beamforming feedback information that commodity Wi-Fi hardware transmits in clear text. | Testbed/experiment — an implemented attack with extensive evaluation covering individual keystrokes and multi-character password inference on mobile applications. | Wi-Fi Sensing — the problem is that prior Wi-Fi keystroke attacks require hardware hacking to obtain CSI, which is impractical, and their inference generalises poorly to unseen scenarios. | WiKI-Eve, which exploits BFI overheard in monitor mode as the sensing signal and adds an adversarial learning scheme to make keystroke inference generalise to unseen scenarios. | 88.9% inference accuracy for individual keystrokes and up to 65.8% top-10 accuracy for stealing passwords of mobile applications such as WeChat. Key finding: clear-text beamforming feedback removes the hardware-hacking barrier from Wi-Fi keystroke eavesdropping while retaining high single-key accuracy. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the generalisation claim is supported by the adversarial scheme but the scenario coverage is not stated. | **E**: Adequate — The claim is practical eavesdropping without hardware modification, and the design implements the attack on commodity hardware and evaluates both the atomic and the end-to-end task, which is the …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the BFI …; **A**: Adequate — Both a per-keystroke accuracy and a top-10 password accuracy are reported, giving a checkable account at two task levels; dataset size and per-app variation are not in the abstract. | ABSTRACT_ONLY | DOI 10.1145/3576915.3623088 |
| S2-694 | WiShield: Privacy Against Wi-Fi Human Tracking | Hu, Jingyang; Jiang, Hongbo; Chen, Siyu; Zhang, Qibo; Xiao, Zhu Qiang; Liu, Daibo; Liu, Jiangchuan; Li, Bo | 2024 | IEEE Journal on Selected Areas in Communications | journal article | Refereed (journal) | Legitimate Wi-Fi sensing applications (gesture recognition, respiratory monitoring, indoor positioning) that must be protected against eavesdroppers, on an SDR prototype. | Testbed/experiment — an SDR implementation with extensive experiments across common Wi-Fi sensing applications. | Wi-Fi Sensing — the problem is that the same CSI enabling legitimate sensing also leaks private information to eavesdroppers, so protection must preserve sensing and communication quality. | WiShield physically encrypts CSI to block eavesdropper inference, with a multi-objective optimisation framework that trades encryption strength against sensing accuracy and communication quality while securely delivering decryption keys to legitimate users. | Experiments are reported to verify effectiveness across common sensing applications, with no numeric value. Key finding: physical CSI encryption with a keyed optimisation can protect sensing privacy without collapsing sensing utility, though the trade-off is unquantified in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that no quantitative trade-off between encryption strength, sensing accuracy and communication quality is given. | **E**: Adequate — The claim is protection with preserved utility, and the design implements the scheme on SDR and tests it across several sensing applications, which fits the claim.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — ‘Verify its effectiveness’ is stated with no attack accuracy, sensing accuracy or throughput value, so the claimed balance cannot be checked. | ABSTRACT_ONLY | DOI 10.1109/jsac.2024.3414597 |
| S2-695 | UWB-Fi: Pushing Wi-Fi towards Ultra-wideband for Fine-Granularity Sensing | Li, Xin; Wang, H.; Chen, Zhe; Jiang, Zhiping; Luo, Jun | 2024 | International Conference on Mobile Systems, Applications, and Services | conference paper | Refereed (conference) | Fine-granularity Wi-Fi sensing, including indoor multi-person sensing, where Wi-Fi bandwidth is the limiting factor on range resolution. | Testbed/experiment — extensive evaluations on commodity Wi-Fi hardware, with continuous channel hopping over 4.7 GHz and a comparison of sensing granularity. | Wi-Fi Sensing — the problem is that limited Wi-Fi bandwidth caps sensing granularity, and spectrum stitching to ultra-wideband is impractical because channel availability and per-band channel responses vary at runtime. | UWB-Fi: a fast channel-hopping scheme that samples discretely and irregularly across 4.7 GHz (2.4 to 7.1 GHz) on commodity hardware without disrupting communication, plus a model-based deep-learning translator from discrete samples to high-dimensional spectral parameters that avoids the bias–variance trade-off and filters hardware offsets. | Reported to achieve centimetre-level resolution for indoor multi-person sensing. Key finding: irregular discrete channel sampling across a 4.7 GHz span recovers ultra-wideband-like granularity on commodity Wi-Fi, but the abstract reports no numeric error. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that ‘centimetre-level’ is not given as a measured distribution or comparison. | **E**: Adequate — The claim is granularity beyond standard Wi-Fi bandwidth, and the design implements channel hopping on real hardware and evaluates multi-person sensing, which is the evidence such a claim needs.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the hopping …; **A**: Limited — The resolution claim is qualitative (‘centimetre-level’) with no metric, baseline or dispersion, so the improvement cannot be sized. | ABSTRACT_ONLY | DOI 10.1145/3643832.3661889 |
| S2-696 | MIMOCrypt: Multi-User Privacy-Preserving Wi-Fi Sensing via MIMO Encryption | Luo, Jun; Cao, Hangcheng; Jiang, Hongbo; Yang, Yanbing; Chen, Zhe | 2024 | IEEE Symposium on Security and Privacy (S&P) | conference paper | Refereed (conference) | Multi-user Wi-Fi sensing deployments where several legitimate users need sensing while eavesdroppers must be denied, implemented on an SDR prototype. | Testbed/experiment — an SDR prototype with extensive experiments in common application scenarios, focusing on privacy-sensitive human gesture recognition. | Wi-Fi Sensing — the problem is that existing privacy measures either jam all sensing or support only a single sensing user, and none exploit Wi-Fi MIMO capability. | MIMOCrypt treats sensed human activity as physical plaintext and uses MIMO to physically encrypt the channel, with an optimisation framework balancing eavesdropping risk, sensing accuracy and communication quality while securely conveying decryption keys to legitimate users. | Reported as effective in extensive experiments on gesture recognition, with no numeric value in the abstract. Key finding: MIMO physical-layer encryption can protect multi-user sensing privacy, though the effectiveness and the trade-off balance are not quantified in the abstract. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that neither multi-user scaling nor the three-way trade-off is given numerically. | **E**: Adequate — The claim is multi-user protection with retained sensing, and the design implements a prototype and evaluates it across common scenarios including a privacy-sensitive gesture task, which fits the …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the MIMO …; **A**: Limited — Effectiveness is asserted without attack accuracy, sensing accuracy or communication quality values, so the multi-objective claim cannot be checked from the abstract. | ABSTRACT_ONLY | DOI 10.1109/sp54263.2024.00025 |
| S2-697 | A Survey on WiFi-based Human Identification: Scenarios, Challenges, and Current Solutions | Wei, Zhongcheng; Chen, Wei; Ning, Shuli; Lin, Weidong; Li, Nan; Lian, Bin; Sun, Xiang; Zhao, Jijun | 2024 | ACM Transactions on Sensor Networks | journal article | Refereed (journal) | Wi-Fi-based human identification in realistic deployments that include non-line-of-sight, coexistence, dynamic group and multi-task conditions. | Survey — a comprehensive analysis of representative research articles, organised into five challenge families with corresponding current solutions. | Wi-Fi Sensing — the problem is that most identification research operates in controlled environments and overlooks signal fading, interference, uncertainty and the diversity of application requirements. | A challenge-driven survey that derives five problem classes (NLOS sensing, coexistence sensing, dynamic-group sensing, cross-domain sensing, multi-task sensing) and maps solution families to each, including SNR improvement, adversarial and transfer learning, and modular deep architectures. | The deliverable is the challenge taxonomy and solution map rather than a metric. Key finding: identification performance in uncontrolled settings is limited by five structural problems whose fixes are largely transfer and modularity techniques rather than better single-scene models. | Not accessed — the abstract reports no search strategy, database set or corpus size, and the sections that would hold them lie outside ABSTRACT_ONLY access. | **E**: Limited — The claim is a comprehensive analysis, but the abstract names no search procedure, corpus size or selection criterion, so its coverage basis cannot be shown to support the comprehensiveness claimed.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names only the …; **A**: Not reported — The abstract names the five challenges but reports no corpus counts, no comparative accuracy across solutions and no criteria for judging solutions, so the survey’s assessment cannot be appraised. | ABSTRACT_ONLY | DOI 10.1145/3708323 |
| S2-698 | Forward-Compatible Integrated Sensing and Communication for WiFi | He, Yinghui; Liu, Jianwei; Li, Mo; Yu, Guanding; Han, Jinsong | 2024 | IEEE Journal on Selected Areas in Communications | journal article | Refereed (journal) | Forward-compatible ISAC on commodity Wi-Fi for future standardisation (IEEE 802.11bf), reusing ordinary communication packets instead of dedicated sensing traffic. | Testbed/experiment — a prototype evaluated in extensive experiments with 15 participants across a variety of sensing tasks, with communication performance measured alongside. | Wi-Fi Sensing — the problem is that CSI extracted from exclusive sensing packets demands channel resources that communication-oriented Wi-Fi systems do not have, so sensing must ride on general traffic. | SenCom: CSI extraction from general Wi-Fi packets with cross-mode calibration, a fitting-resampling scheme producing evenly sampled CSI of consistent dimensionality, and an incentive strategy guaranteeing sufficient CSI measurements over time. | Reported as competent for a variety of sensing tasks while making minimal compromise to Wi-Fi communication performance, with no numeric values in the abstract. Key finding: forward-compatible ISAC is achievable by calibrating CSI from ordinary packets, though the sensing and communication trade-off is not quantified here. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that this is the journal version of a work also present in this review as S2-692. | **E**: Adequate — The claim is that ordinary packets support ISAC with minimal communication cost, and the design builds and evaluates a prototype with 15 participants across several sensing tasks, which fits the …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — Neither sensing accuracy nor the communication penalty is quantified, so the trade-off cannot be assessed from the abstract. | ABSTRACT_ONLY | DOI 10.1109/jsac.2024.3413955 |
| S2-701 | Echoes of Fingertip: Unveiling POS Terminal Passwords Through Wi-Fi Beamforming Feedback | Chen, Siyu; Jiang, Hongbo; Hu, Jingyang; Zheng, Tianyue; Wang, Mengyuan; Xiao, Zhu Qiang; Liu, Daibo; Luo, Jun | 2024 | IEEE Transactions on Mobile Computing | journal article | Refereed (journal) | Security of Wi-Fi-connected point-of-sale terminals, where an off-the-shelf device within range attempts to recover entered passwords. | Testbed/experiment — an implementation on everyday commercial Wi-Fi devices with a series of experiments assessing the attack, including multi-digit password inference. | Wi-Fi Sensing — the problem is that CSI-based eavesdropping requires intruding into an access point or rare Wi-Fi cards, so the attack must be built on more widely obtainable feedback information. | BeamThief uses BFI instead of CSI, with an analysis model predicting finger-motion trajectories from the physical relationship between BFI and finger movement (removing the need for extensive labelled training) and maximum ratio combining to enhance the BFI series. | 79% accuracy in inferring 6-digit POS passwords within the top-100 attempts, using everyday commercial devices. Key finding: a physics-based trajectory model lets BFI-only eavesdropping reach a top-100 password rate comparable to CSI-based attacks without hardware intrusion. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the result is a top-100 rate, which bounds the practical threat. | **E**: Adequate — The claim is a practical, non-intrusive eavesdropping attack, and the design implements it on ordinary devices and reports end-task accuracy, which is exactly the evidence such a claim needs.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Adequate — A concrete end-task metric (79% within top-100 for 6-digit passwords) is given with the hardware class named; trial counts and per-scenario variation are not reported. | ABSTRACT_ONLY | DOI 10.1109/tmc.2024.3465564 |
| S2-703 | M 2 -Fi: Multi-person Respiration Monitoring via Handheld WiFi Devices | Hu, Jingyang; Jiang, Hongbo; Zheng, Tianyue; Hu, Jingzhi; Wang, H.; Cao, Hangcheng; Chen, Zhe; Luo, Jun | 2024 | IEEE Conference on Computer Communications (INFOCOM) | conference paper | Refereed (conference) | Low-cost non-invasive respiration monitoring for multiple people in one space, using a handheld Wi-Fi device rather than fixed infrastructure. | Testbed/experiment — experiments on 50 hours of collected data from 8 subjects, using BFI as the sensing signal. | Wi-Fi Sensing — the problem is that multi-person Wi-Fi sensing is hard because the signals of different subjects superpose, and handheld operation adds hand-motion interference. | M2-Fi exploits a near-field effect (when the device is very close to a subject, that subject’s channel changes cancel those of others) and processes BFI with variational mode decomposition to remove hand-motion interference, then a GAN-based network recovering fine-grained respiration waveforms. | Reported as accurately recovering respiration waveforms of multiple persons with handheld devices, over 50 hours from 8 subjects, with no error value in the abstract. Key finding: near-field cancellation plus mode decomposition makes handheld multi-person respiration sensing feasible. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that no respiration-rate error is quantified and only 8 subjects were used. | **E**: Adequate — The claim is accurate multi-person respiration recovery, and the design uses a substantial 50-hour, 8-subject collection with a near-field effect exploited explicitly, which is proportionate to the …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — The recovery is described qualitatively as accurate with no rate error, waveform correlation or baseline comparison, so the accuracy cannot be sized. | ABSTRACT_ONLY | DOI 10.1109/infocom52122.2024.10621199 |
| S2-704 | FinerSense: A Fine-Grained Respiration Sensing System Based on Precise Separation of Wi-Fi Signals | Song, Wenchao; Wang, Zhu; Guo, Yifan; Sun, Zhuo; Ren, Zhihui; Chen, Chao; Guo, Bin; Yu, Zhiwen; Zhou, Xingshe; Zhang, Daqing | 2024 | IEEE Transactions on Mobile Computing | journal article | Refereed (journal) | Home fitness monitoring, where respiration rate, depth and inhalation-to-exhalation ratio inform exercise intensity and overexertion risk. | Testbed/experiment — extensive experiments comparing the system against state-of-the-art baselines for three respiratory parameters. | Wi-Fi Sensing — the problem is that composite Wi-Fi signals mix target motion with static and interfering components, which limits robustness of fine-grained respiratory measurement. | FinerSense: an optimisation-based separation model that decomposes the composite signal into static and dynamic components using a reference signal from the dominant static component to remove time-varying phase shifts while preserving the dynamic component’s invariant amplitude. | Accuracy above 97% for respiration rate, 95% for depth and 91% for inhalation-to-exhalation ratio, outperforming state-of-the-art baselines. Key finding: explicit static–dynamic signal separation makes three fine-grained respiratory parameters measurable at high accuracy. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that participant count and posture conditions are not stated. | **E**: Adequate — The claim is fine-grained respiratory parameter accuracy, and the design evaluates all three parameters against state-of-the-art baselines, which is the comparison that claim requires.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Adequate — Each claimed parameter carries its own accuracy figure with a baseline comparison stated, making the claim traceable; participant scope and variance are not in the abstract. | ABSTRACT_ONLY | DOI 10.1109/tmc.2024.3514311 |
| S2-705 | Lend Me Your Beam: Privacy Implications of Plaintext Beamforming Feedback in WiFi | Xiao, Rui; Chen, Xiankai; He, Yinghui; Han, Jun; Han, Jinsong | 2025 | Network and Distributed System Security Symposium | conference paper | Refereed (conference) | Privacy threat in Wi-Fi deployments, where occupancy detection enables burglary and stalking scenarios, plus a lightweight defence for the same channel. | Testbed/experiment — a comprehensive real-world evaluation at 20 metres, with a defence mechanism requiring minimal hardware changes. | Wi-Fi Sensing — the problem is that BFI, unlike CSI, is unencrypted and easily captured, and it still carries victim movement information, so its privacy exposure must be characterised and closed. | LeakyBeam, an occupancy-detection attack built on BFI captured through walls, together with a BFI obfuscation defence requiring few hardware changes. | True positive rate of 82.7% and true negative rate of 96.7% at a 20-metre distance. Key finding: unencrypted beamforming feedback is a practical long-range occupancy side channel, and its obfuscation is cheap to implement. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the defence is introduced but its effect on detection rates is not quantified. | **E**: Adequate — The claim is a practical long-range occupancy side channel plus a countermeasure, and the design evaluates the attack in a real-world setting at distance, which supports the attack claim; the defence …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the BFI …; **A**: Limited — Both attack rates are quantified, but the paper’s second contribution (the defence) is asserted with no measured residual detection rate, so half the reported assessment is unquantified. | ABSTRACT_ONLY | DOI 10.14722/ndss.2025.240005 |
| S2-708 | Beamforming made Malicious: Manipulating Wi-Fi Traffic via Beamforming Feedback Forgery | Xu, Mingming; He, Yinghui; Li, Xin; Hu, Jingzhi; Chen, Zhe; Xiao, Fu; Luo, Jun | 2024 | ACM Annual International Conference on Mobile Computing and Networking (MobiCom) | conference paper | Refereed (conference) | Security of commodity Wi-Fi systems that rely on clear-text beamforming feedback to manage a large share of traffic. | Testbed/experiment — an implementation on commodity Wi-Fi devices with extensive evaluation of traffic manipulation and detection exposure. | Wi-Fi Sensing — the problem is that BFI is clear text, and while risks have been shown on emulation platforms such as USRP, no attack on commodity hardware had been demonstrated. | BeamCraft injects crafted BFI to corrupt the access point’s beamforming decisions, combining a joint location and transmit-power selection strategy (to evade victim detection) with a BFI forgery method, implemented on commodity devices. | Reported to effectively manipulate Wi-Fi traffic while maintaining a low exposure rate, with no numeric values in the abstract. Key finding: clear-text beamforming feedback is exploitable on real commodity hardware, not only in emulation, so feedback integrity is a first-order security requirement. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that neither manipulation effect nor exposure rate is given as a value. | **E**: Adequate — The claim is that a real attack works on commodity hardware, and the design implements and evaluates it on those devices, which is the evidence needed to move the claim beyond emulation.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the forgery …; **A**: Limited — Both claimed effects (traffic manipulation, low exposure) are reported qualitatively with no throughput, error-rate or detection-probability value, so the strength of the attack cannot be judged. | ABSTRACT_ONLY | DOI 10.1145/3636534.3690669 |
| S2-713 | Target-Oriented WiFi Sensing for Respiratory Healthcare: From Indiscriminate Perception to In-Area Sensing | Wang, Meng; Huang, Jinyang; Zhang, Xiang; Liu, Zhi; Li, Meng; Zhao, Peng; Yan, Huan; Sun, Xiao Na; Dong, Mianxiong | 2024 | IEEE Network | journal article | Refereed (journal) | ISAC-driven respiratory healthcare over Wi-Fi toward 6G, where only the intended subject should be sensed inside an area containing other moving people. | Analytical/system-design — a framework proposal with described components (low-level preprocessing, target-direction signal extraction, healthcare services) and no reported experimental measurement in the abstract. | Wi-Fi Sensing — the problem is indiscriminate perception of every moving object in the sensing area, which destabilises respiration sensing when other people move nearby. | An inter-user motion-interference-tolerable framework that uses CSI beamforming to steer a directional beam toward the target and adaptively place beam nulls in noisy directions, followed by target-direction signal extraction and healthcare service layers. | The deliverable is the framework and an open-challenges discussion, with target-oriented respiratory sensing enabled by beam-nulling as the claimed capability and no metric reported. Key finding: angular selectivity, rather than better classification, is the lever for inter-user interference in healthcare sensing. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the framework is presented discursively without reported measurements. | **E**: Limited — The implicit claim is that beam-nulling yields interference-tolerant target-oriented sensing, but the abstract reports framework description and open challenges rather than measurements, so the …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Not reported — No metric, experiment or comparison is reported in the accessible portion, so there is nothing against which to judge the stated conclusion. | ABSTRACT_ONLY | DOI 10.1109/mnet.2024.3518514 |
| S2-714 | BeamCount: Indoor Crowd Counting Using Wi-Fi Beamforming Feedback Information | Chen, Siyu; Jiang, Hongbo; Xiong, Jie; Hu, Jingyang; Wang, Penghao; Liu, Chao; Xiao, Zhu Qiang; Li, Bo | 2024 | ACM International Symposium on Theory, Algorithmic Foundations, and Protocol Design for Mobile Networks and Mobile Computing (MobiHoc) | conference paper | Refereed (conference) | Privacy-preserving real-time indoor crowd counting for crowd control, resource allocation and advertising, using BFI rather than CSI. | Testbed/experiment — extensive real-world experiments across different environments, with cross-domain behaviour provided by an adversarial network. | Wi-Fi Sensing — the problem is that camera-based counting raises privacy and ethics issues, while CSI is extractable only from a few commodity cards. | BeamCount maps BFI to headcount through a carefully designed adversarial network giving cross-domain capability, plus a time-series prediction model to mitigate the effect of BFI compression on sensing performance. | Average counting accuracy of 93.6% across environments, with generalisation attributed to the adversarial design. Key finding: BFI-based counting transfers across environments because adversarial training removes environment-specific structure. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that crowd-size range and number of environments are not stated. | **E**: Adequate — The claim is accurate counting that generalises across environments, and the design evaluates in several real environments with an explicit cross-domain mechanism, which fits the claim.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — One average accuracy is given, with no per-environment breakdown, crowd-size range or baseline value, so the generalisation claim cannot be checked. | ABSTRACT_ONLY | DOI 10.1145/3641512.3686361 |
| S2-717 | VR-Fi: Positioning and Recognizing Hand Gestures via VR-Embedded Wi-Fi Sensing | Wang, H.; Li, Xin; Li, Jiachun; Zhu, Haojin; Luo, Jun | 2025 | IEEE Transactions on Mobile Computing | journal article | Refereed (journal) | Virtual-reality headsets, where gesture interaction is currently vision-based and therefore compute-heavy and privacy-invasive; sensing uses the headset’s own Wi-Fi. | Testbed/experiment — extensive experiments reporting positioning, recognition and joint accuracy for hand gestures. | Wi-Fi Sensing — the problem is that Wi-Fi gesture recognisers typically classify gestures without positioning them, while VR needs both in physical space. | VR-Fi: a frequency-hopping bandwidth-expansion technique to raise spatial resolution for locating a target, plus neural models that process the expanded CSI and serve the joint positioning-and-recognition objective. | Positioning accuracy 94.47%, recognition accuracy 92.13% and joint accuracy 89.47%. Key finding: bandwidth expansion gives Wi-Fi enough spatial resolution for gesture positioning, and joint accuracy sits close to the weaker single-task figure. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that headset hardware and gesture set are not described. | **E**: Adequate — The claim is joint positioning and recognition in a headset setting, and the design reports both single-task accuracies plus the joint metric, which is what such a claim requires.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Adequate — Three accuracies covering the two tasks and their conjunction are reported, making the claim checkable; participant numbers and variance are absent from the abstract. | ABSTRACT_ONLY | DOI 10.1109/tmc.2025.3557561 |
| S2-718 | μCeiver-Fi: Exploiting Spectrum Resources of Multi-Link Receiver for Fine-Granularity Wi-Fi Sensing | Li, Xin; He, Yinghui; Luo, Jun | 2025 | ACM Annual International Conference on Mobile Computing and Networking (MobiCom) | conference paper | Refereed (conference) | Fine-granularity Wi-Fi sensing on commodity multi-link receivers, targeting tasks such as Wi-Fi pose estimation, without firmware access. | Testbed/experiment — comprehensive evaluations on a Wi-Fi pose-estimation task using only a commodity multi-link receiver. | Wi-Fi Sensing — the problem is that Wi-Fi’s limited bandwidth caps range resolution, and wideband sensing normally requires firmware access or repeated wide-spectrum sampling. | μCeiver-Fi calibrates and aligns the misaligned channel samples available across multiple links of one receiver, then uses an optimisation framework to extend effective sensing bandwidth to the GHz level from few channel samples, and defines a spectral representation bridging wideband signals to downstream applications. | Reported as promising performance in fine-granularity sensing for pose estimation, with no numeric value in the abstract. Key finding: multi-link receivers can be combined into a wide effective sensing band without firmware modification, though the gain is not quantified here. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that no pose error or bandwidth figure is given. | **E**: Adequate — The claim is enhanced granularity from a commodity receiver, and the design evaluates on a defined downstream task with a calibration procedure for the misalignment problem it names, which fits the …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — Performance is described as ‘promising’ with no metric, value or baseline, so the granularity improvement cannot be assessed. | ABSTRACT_ONLY | DOI 10.1145/3680207.3765263 |
| S2-720 | CSID: Enhancing Wi-Fi Based Gait Recognition via Adversarial Learning | Liu, Yu; Hu, Jingyang; Jiang, Hongbo; Yang, Kehua; Zhang, Wei; Qin, Zheng | 2025 | IEEE Transactions on Mobile Computing | journal article | Refereed (journal) | Wi-Fi gait recognition for person identification and disease diagnosis, under the bandwidth limits of commercial devices and with non-gait behaviours present. | Testbed/experiment — a large number of experiments in different indoor environments, reporting an average person-identification rate. | Wi-Fi Sensing — the problem is twofold: limited Wi-Fi bandwidth restricts gait granularity, and users’ non-gait behaviours (stopping, turning) contaminate gait features. | CSID generates super-resolution spectrograms of CSI with a neural network to overcome bandwidth limits, then uses cross-domain adversarial training to learn representations independent of interference behaviours. | Average person identification rate of 91.6% across multiple indoor environments. Key finding: learned spectral super-resolution plus adversarial domain separation recovers identifiable gait structure from narrowband CSI in the presence of non-gait motion. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that participant count and per-environment results are not reported. | **E**: Adequate — The claim is robust gait identification under bandwidth and interference constraints, and the design tests in several indoor environments with both problems explicitly addressed, which fits the claim.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — A single average identification rate is given with no per-environment breakdown, no baseline value and no variance, so the robustness claim cannot be sized. | ABSTRACT_ONLY | DOI 10.1109/tmc.2025.3583946 |
| S2-721 | Enabling Ultra-Wideband Wi-Fi Sensing via Sparse Channel Sampling | Li, Xin; Hu, Jingzhi; Wang, Hongbo; Chen, Zhe; Luo, Jun | 2025 | IEEE Journal on Selected Areas in Communications | journal article | Refereed (journal) | Multi-person Wi-Fi sensing where range resolution, not communication bandwidth, is the limiting factor, implemented on commodity hardware across a 4.7 GHz span. | Mixed — compressive-sensing-driven theoretical analysis supporting an explainable deep model, plus extensive hardware evaluations of multi-person sensing. | Wi-Fi Sensing — the problem is that even 160 MHz channels fail for multi-person sensing, and stitching consecutive channels cannot realistically reach ultra-wideband bandwidth. | A fast channel-hopping scheme sampling arbitrarily across 4.7 GHz without interrupting default communication, with a compressive-sensing-based theoretical analysis underpinning an explainable deep model that maps sparse samples to high-dimensional position spectra while avoiding the bias–variance dilemma. | Reported to achieve centimetre-level fine-granularity multi-person sensing, with the theoretical analysis explaining why sparse irregular sampling suffices; no numeric error is given in the abstract. Key finding: compressive sensing legitimises explainable spectrum reconstruction from sparse Wi-Fi channel samples. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that this is the journal treatment of the system also present as S2-695, without reported values in the abstract. | **E**: Adequate — The claim is that sparse sampling suffices for centimetre-level multi-person sensing, and the design pairs a theoretical argument with hardware evaluation, which is proportionate to a claim that is …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the hopping …; **A**: Limited — No metric or comparison value is reported for the multi-person result, so the performance claim cannot be checked even though the theory is present. | ABSTRACT_ONLY | DOI 10.1109/jsac.2025.3584510 |
| S2-722 | Sense with Polyface Mirror: Enhancing Wi-Fi Sensing Diversity via Programmable Metasurfaces | Fan, Long; He, Yinghui; Xie, Lei; Zhang, Serene; Luo, Jun | 2026 | Not retrieved | conference paper | Refereed (conference) | Multi-target device-free Wi-Fi sensing in deployments where firmware and hardware access is restricted and targets cannot be separated by bandwidth or antenna count. | Testbed/experiment — extensive evaluations with varying numbers of auto-configured metasurfaces, reported for multi-target sensing. | Wi-Fi Sensing — the problem is that Wi-Fi prioritises coverage and stability over sensing diversity, so multiple targets superimpose and cannot be separated within the accessible hardware. | Mirror-Fi augments beamforming with spatially distinct metasurface signatures: each metasurface is given a distinct phase-coding sequence marking link uniqueness, and a deep model exploits the prior coding sequences to decompose non-linearly superposed channel samples into independent channels, avoiding channel-matrix estimation and mitigating hardware offsets. | Reported to achieve multi-target sensing with a sufficient number of auto-configured metasurfaces, with no numeric value. Key finding: programmable metasurfaces add the sensing diversity that commodity Wi-Fi lacks, at the cost of extra hardware. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that target counts, accuracy and the required metasurface number are not quantified. | **E**: Adequate — The claim is multi-target separation without modifying Wi-Fi hardware, and the design evaluates varying metasurface counts, which is the parameter the claim depends on; the reported evidence is …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the coding …; **A**: Limited — No accuracy, target count or separator-performance value is reported, so the multi-target capability cannot be sized. | ABSTRACT_ONLY | DOI 10.1145/3774906.3800469 |
| S2-723 | Silent Thief: Password Eavesdropping Leveraging Wi-Fi Beamforming Feedback from POS Terminal | Chen, Siyu; Jiang, Hongbo; Hu, Jingyang; Xiao, Zhu Qiang; Liu, Daibo | 2024 | IEEE Conference on Computer Communications (INFOCOM) | conference paper | Refereed (conference) | Security of Wi-Fi-connected point-of-sale terminals, with an attacker capturing the clear-text beamforming feedback exchanged between terminal and access point. | Testbed/experiment — extensive testing across scenarios, with connectionist temporal classification used for keystroke inference and maximum ratio combining to enhance the BFI series. | Wi-Fi Sensing — the problem is that CSI-based eavesdropping is environmentally fragile and requires invasive hardware access, so a more practical side channel with better generalisation is needed. | SThief derives keystroke information from BFI by exploiting the channel information the terminal sends so the access point can set beamforming angles, enhancing the BFI series with maximal ratio combining and decoding with a connectionist temporal classification model for generalisation and scalability. | 81% accuracy in inferring 6-digit POS passwords within the top-100 attempts. Key finding: sequence-labelling decoders over enhanced BFI make POS password inference practically attainable from a passive capture. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the practical threat is bounded by a top-100 rate. | **E**: Adequate — The claim is a practical, generalisable POS eavesdropping attack, and the design implements it and reports an end-task accuracy benchmarked within top-100 attempts, which is the evidence such a claim …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Adequate — A concrete end-task metric is reported with the decoding method and enhancement step named; trial counts, distances and per-scenario variation are not in the abstract. | ABSTRACT_ONLY | DOI 10.1109/infocom52122.2024.10621321 |
| S2-724 | Breaking Coordinate Overfitting: Geometry-Aware WiFi Sensing for Cross-Layout 3D Pose Estimation | Jia, Songming; Lu, Yan; Liu, Bin; Zhang, Xiang; Zhao, Peng; Tang, Xinmeng; Wei, Yelin; Huang, Jinyang; Yan, Huan; Liu, Zhi | 2026 | ACM Annual International Conference on Mobile Computing and Networking (MobiCom) | conference paper | Refereed (conference) | Wi-Fi-based 3-D human pose estimation for smart interaction, where deployments must transfer across different transceiver layouts. | Testbed/experiment — construction of a cross-domain 3-D Wi-Fi pose dataset, with comparison against state-of-the-art baselines. | Wi-Fi Sensing — the problem is coordinate overfitting: models regress CSI to a camera coordinate system and memorise deployment-specific transceiver layouts instead of activity-relevant structure. | PerceptAlign aligns Wi-Fi and vision measurements in a shared 3-D space using two checkerboards and a few photos, encodes calibrated transceiver positions into high-dimensional embeddings fused with CSI features as a conditioning variable, forcing the network to disentangle motion from layout. | Cross-domain error reduced by more than 60% relative to state-of-the-art baselines, on the largest cross-domain 3-D Wi-Fi pose dataset built for the study. Key finding: conditioning on device geometry removes the layout shortcut that causes cross-layout pose-estimation failure. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the 60% figure is given as a relative reduction without absolute pose errors. | **E**: Adequate — The claim identifies a specific failure mechanism and claims to fix it, and the design builds a cross-layout dataset and compares against state-of-the-art baselines on it, which is the evidence the …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Adequate — A quantified relative error reduction is reported for a named comparison on a purpose-built dataset; absolute errors, variance and the calibration-cost trade-off are not in the abstract. | ABSTRACT_ONLY | DOI 10.1145/3795866.3796697 |
| S2-727 | Metasurface-Enabled Multi-Target WiFi Sensing | Sun, Yimiao; Zhou, Qun Yan; Chen, Yulong; Gu, Jiaming; Cheng, Qiang; He, Yuan | 2025 | IEEE Transactions on Mobile Computing | journal article | Refereed (journal) | Multi-target Wi-Fi sensing in activity recognition and respiration monitoring, where bandwidth and hardware capacity prevent separation of several people. | Testbed/experiment — a system implementation with evaluation under various settings, compared against state-of-the-art methods on activity recognition and respiration monitoring. | Wi-Fi Sensing — the problem is that Wi-Fi bandwidth and hardware cannot separate multiple targets, so the signals of several people reach the receiver superposed. | SlingShot uses a metasurface to scan across targets at high frequency so their signals separate in the time domain, cancels the interference between WiFi-initiated and metasurface-initiated signals via phase shifting, and adds a passive clock-synchronisation scheme against clock offset and drift between the distributed metasurface and Wi-Fi devices. | Up to 8 targets can be sensed, with 6.75% higher mean accuracy in activity recognition and 58.34% lower mean error in respiration monitoring than state-of-the-art methods. Key finding: time-domain target separation by metasurface scanning scales Wi-Fi sensing to eight concurrent subjects. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that the eight-target result and the comparative gains come from a metasurface-equipped set-up. | **E**: Adequate — The claim is multi-target sensing with quantified gains, and the design implements the system and compares against state-of-the-art methods on two tasks with a stated target ceiling, which fits the …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Adequate — Both comparative gains and the target ceiling are quantified, making the claim checkable; absolute accuracy, variance and the cost of the metasurface are not in the abstract. | ABSTRACT_ONLY | DOI 10.1109/tmc.2025.3620409 |
| S2-728 | Beamforming-Enabled Integrated Sensing and Communication Over Commodity Multi-User Wi-Fi | He, Yinghui; Xu, Mingming; Chen, Zhe; Xiao, Fu; Luo, Jun | 2026 | IEEE Transactions on Mobile Computing | journal article | Refereed (journal) | Integrated sensing and communication on commodity Wi-Fi where packets are reused for sensing, in deployments with multiple concurrent sensing and communication users. | Testbed/experiment — a prototype on commodity Wi-Fi devices validated through micro-benchmarking and real-world experiments across three representative sensing applications. | Wi-Fi Sensing — the problem is that CSI from reused communication packets is compromised by beamforming protocols designed for throughput, and prior mitigation was passive signal processing that only worked for a single user. | VersaBeam turns beamforming’s adverse effect into a gain: a correlation-based user-pairing algorithm ensures each sensing receiver’s reused packets are transmitted with sufficient power along the sensing direction, an ISAC-oriented beamforming strategy balances sensing and communication, and a CSI unification method removes inconsistencies across different communication users’ beamforming matrices. | Reported as effective through micro-benchmarks and three real sensing applications, with no numeric value in the abstract. Key finding: actively co-designing beamforming for both users resolves the multi-user ISAC problem that passive mitigation cannot. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that no sensing-accuracy or throughput value is given. | **E**: Adequate — The claim is simultaneous multi-user sensing and communication on commodity hardware, and the design implements a prototype and validates it with micro-benchmarks plus three applications, which fits …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — Effectiveness is asserted with no sensing accuracy, throughput or comparison value, so the balance between the two objectives cannot be assessed. | ABSTRACT_ONLY | DOI 10.1109/tmc.2026.3672117 |
| S2-731 | Si-FI: Learning the Beamforming Feedback for Simultaneous Multi-Subject Sensing | Haque, Khandaker Foysal; Zhang, Milin; Meneghello, Francesca; Restuccia, Francesco | 2025 | Computer Networks | journal article | Refereed (journal) | Simultaneous multi-subject Wi-Fi sensing for home surveillance, remote healthcare and home entertainment, using an edge server that captures BFI between access point and stations. | Testbed/experiment — an extensive collection campaign in three environments with three subjects performing twenty activities simultaneously, compared against a state-of-the-art domain-adaptation algorithm. | Wi-Fi Sensing — the problem is that most work extracts CSI manually from a NIC and senses one subject, which does not scale to several people or to new environments and people. | Si-FI treats standard-compliant BFI as a CSI proxy so no firmware modification is needed and all AP–STA channels are captured in a single capture, and adds Si-FI FREL, a few-shot learner operating on compressed beamforming feedback angles for generalisation to unseen environments and people. | Classification accuracy up to 99%, with FREL improving accuracy by up to 27% over the state-of-the-art domain-adaptation algorithm, and 50% lower system latency plus 110 KB less channel occupation per sample per sensing device. Key finding: BFI-based multi-subject sensing with few-shot adaptation removes both the hardware barrier and the per-subject capture cost. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is the small sample of three subjects in three environments. | **E**: Adequate — The claim is simultaneous multi-subject sensing that generalises, and the design collects across three environments and three subjects with the comparison against a domain-adaptation baseline, which …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the BFI …; **A**: Limited — Gains over the baseline are quantified as percentages, but the base accuracies and the ‘up to 99%’ condition are not broken down, so the practical margin is only partly visible. | ABSTRACT_ONLY | DOI 10.1016/j.comnet.2025.111907 |
| S2-732 | Artificial intelligence-enhanced CSI-based Wi-Fi sensing for non-contact vital sign monitoring: a systematic review | Al-Rajab, Murad M.; Qassem, Kamel; Seyam, Sara M.; Hamadi, Youssef Al; Al-Dubaisi, Ahmed Hadi; Mallat, Jihad; Lu, Joan; Ellahham, Samer H.; Sawsaa, Ahlam F.; Zraiqat, Shadi Al | 2026 | PeerJ Computer Science | journal article | Refereed (journal) | Non-contact vital-sign and activity monitoring in diverse healthcare environments, covering CSI-based Wi-Fi systems with and without AI integration. | Systematic review — PRISMA and Kitchenham guidelines, six databases searched, 8,573 records retrieved, 45 peer-reviewed studies from 2019 to 2024 analysed, with performance compared on precision, recall, F1, sensitivity, multi-user detection and real-time use. | Wi-Fi Sensing — the problem is that AI-enhanced Wi-Fi vital-sign research has accumulated without synthesis, so its capabilities, limits and remaining gaps are unclear. | A structured systematic review with an explicit protocol: documented database set and search, screening to 45 studies, extraction by AI technique family (CNN, LSTM, SVM) and evaluation by standard classification metrics. | AI models exceed 95% accuracy for heart-rate and respiration monitoring with good scalability, but performance degrades in multi-person settings and is limited by privacy and computational demands. Key finding: single-subject vital-sign accuracy is well established while multi-user robustness and efficiency remain the field’s open problems. | The review reports its own scope constraints in the abstract as unresolved challenges (multi-person performance, privacy, computational efficiency), and the search omitted theses and grey literature beyond the six listed databases; the fuller limitation discussion lies outside ABSTRACT_ONLY access. | **E**: Adequate — The claim is a synthesis of a defined corpus, and the design documents databases, records retrieved, screening outcome and the metric set used to compare studies, which is proportionate to a …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Adequate — Corpus size, screening funnel, metric set and the aggregated performance level are all reported, and the negative findings are stated alongside, giving a checkable assessment. | ABSTRACT_ONLY | DOI 10.7717/peerj-cs.3375 |
| S2-733 | WiDeFus: A Wi-Fi-Based Lightweight Human Activity Recognition via CSI Component Decomposition and Adaptive Feature Fusion | Chen, Xingcan; Li, Chenglin; Meng, Wei; Xiao, Wendong | 2026 | IEEE Transactions on Cognitive Communications and Networking | journal article | Refereed (journal) | Wi-Fi CSI human activity recognition under position sensitivity and environmental heterogeneity, where domain shift degrades generalization. | Testbed/experiment — experiments reported for recognition accuracy and cross-domain generalization, without naming the datasets in the abstract. | Wi-Fi Sensing — the problem is that irrelevant signal components obscure human-related features, position-sensitive representations misclassify under spatial variance, and environmental heterogeneity induces domain shift. | WiDeFus isolates human-related components by quantum-inspired sparse decomposition with Hermite–Gaussian bases under group-element sparsity, fuses three feature streams with dynamic frequency-domain selection and environment-robust calibration, and infers through a dendrite net replacing nonlinear activations with multiplicative interactions. | Reported as a lightweight model with high recognition accuracy and satisfactory cross-domain generalization, with no numeric value. Key finding: physically motivated component purification is claimed to address position sensitivity and domain shift simultaneously, though the abstract quantifies neither. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that datasets, accuracy and cross-domain settings are unnamed. | **E**: Limited — The claim spans accuracy, cross-domain generalization and lightness, but the abstract names no dataset, no held-out domain protocol and no comparator, so the design behind the generalization claim …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — All three claims are qualitative, with no accuracy, parameter count or cross-domain delta to check. | ABSTRACT_ONLY | DOI 10.1109/tccn.2026.3660764 |
| S2-734 | CIRSense: Rethinking WiFi Sensing With Channel Impulse Response | Kong, Ruiqi; Chen, He | 2026 | IEEE Transactions on Mobile Computing | journal article | Refereed (journal) | Wi-Fi sensing for vital-sign monitoring and indoor localization using a 160 MHz channel, evaluated across residential spaces, far-range and multi-target settings. | Mixed — a new motion model characterising fractional delay effects, underpinning three technical advances, with comprehensive evaluations against state-of-the-art CSI-based baselines. | Wi-Fi Sensing — the problem is that CSI-based methods estimate motion directly from CSI and overlook CIR’s advantages: motion-energy concentration and natural multipath separation in the delay domain. | CIRSense builds on a fractional-delay motion model to address hardware distortion compensation, high-resolution distance estimation and subcarrier aggregation for extended range, in a dual-mode design operating at 160 MHz. | Mean error of about 0.25 bpm in respiration monitoring and 0.09 m in distance estimation, and at a 20 m sensing distance at least 3× higher average accuracy with over 4.5× higher computational efficiency than CSI-based baselines. Key finding: the delay domain is a better sensing substrate than raw CSI, converting into both accuracy and efficiency gains at range. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is the fixed 160 MHz bandwidth requirement. | **E**: Adequate — The claim is that a delay-domain formulation beats CSI-based sensing, and the design evaluates on two tasks across several settings including far range against named baselines, which is the …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Adequate — Error values for both tasks and multiplicative gains at 20 m are reported against baselines, making the claim checkable; variance and per-environment breakdowns are not in the abstract. | ABSTRACT_ONLY | DOI 10.1109/tmc.2026.3678326 |
| S2-735 | ISAC-Oriented Beamforming Feedback Design and Optimization for WiFi Systems | Huang, Lei; He, Yinghui; Yu, Guanding; Wang, Jianfeng; Luo, Haiyan | 2025 | IEEE Internet of Things Journal | journal article | Refereed (journal) | Wi-Fi systems that reuse beamforming feedback for sensing, where existing standardised feedback is optimised only for communication. | Mixed — problem formulation and algorithm design (iterative and heuristic) with simulation-based test results for communication and sensing performance. | Wi-Fi Sensing — the problem is that SVD-based feedback adopted by current standards maximises communication performance and therefore under-serves sensing. | An ISAC-oriented beamforming feedback protocol that adapts the sensing information carried according to a sensing indicator, with per-application CSI compression methods; for angle of departure, a formulation maximising data rate while preserving complete AoD information, solved by an iterative algorithm for a suboptimal solution and a heuristic algorithm for lower complexity, extended to AoA and time-of-flight. | Test results show excellent communication and sensing performance with applicability to localization and action recognition, with no numeric value in the abstract. Key finding: feedback can be co-designed for both objectives, so sensing gains need not cost data rate, but the reported evidence is simulation-level. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that no simulation value, hardware validation or comparison figure is given. | **E**: Adequate — The claim is a joint communication-sensing feedback design with preserved information, and the design formulates the optimisation, supplies two algorithms and tests both objectives, which is …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — Neither the data rate nor the sensing performance is quantified, and no baseline value appears, so the ‘excellent performance’ conclusion cannot be checked. | ABSTRACT_ONLY | DOI 10.1109/jiot.2025.3545946 |
| S2-736 | BEyes: Unseen Eyes Snooping Pattern Lock via BFI | Chen, Hao; Wang, Penghao; Hong, Feng; Guo, Zhongwen; Liu, Chao | 2025 | IEEE International Conference on Distributed Computing Systems (ICDCS) | conference paper | Refereed (conference) | Authentication security on smartphones in public spaces, where an attacker out of the victim’s view infers drawn pattern locks from Wi-Fi feedback information. | Testbed/experiment — extensive experiments on pattern-lock inference, including generalisation from a few known patterns to unknown ones, with accuracy reported for a 3-line pattern within top-10 attempts. | Wi-Fi Sensing — the problem is that existing pattern-lock attacks require good lighting, proximity, pre-deployed devices or system intrusion, all of which constrain practicality. | BEyes captures clear-text BFI from any Wi-Fi 5-enabled device, uses a traffic-competition-based generation mechanism to keep BFI stable, applies subcarrier alignment and PCA against frequency-selective fading and noise, and introduces a motion-based joint inference model that generalises from few known patterns. | 89.2% accuracy in inferring a 3-line pattern password within the top-10 attempts. Key finding: motion-based joint inference over stabilised BFI generalises across unseen pattern locks from a few examples. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that results are for 3-line patterns only. | **E**: Adequate — The claim is a practical attack that generalises to unseen patterns, and the design implements the attack and tests generalisation plus end-task accuracy, which is exactly that claim.; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Adequate — A concrete top-10 accuracy is given with the pattern length specified; the number of patterns tested and variance are not reported in the abstract. | ABSTRACT_ONLY | DOI 10.1109/icdcs63083.2025.00021 |
| S2-737 | WECAR: An End-Edge Collaborative Inference and Training Framework for WiFi-Based Continuous Human Activity Recognition | Li, Rong; Deng, Tao; Feng, Siwei; Huang, He; Jia, Juncheng; Yuan, Di; Li, Keqin | 2026 | ACM Transactions on Sensor Networks | journal article | Refereed (journal) | Continuous WiFi-based human activity recognition in smart environments, where systems must learn new activities without forgetting old ones under edge compute constraints. | Testbed/experiment — an implementation on heterogeneous hardware (Jetson Nano as edge, ESP32 as end devices) evaluated on three public WiFi datasets against several state-of-the-art methods. | Wi-Fi Sensing — the problem is reconciling continual learning, catastrophic-forgetting avoidance and edge compute limits, which current methods cannot do because of historical data storage demands and inefficient parameter use. | WECAR splits workload so edge devices train, optimise and update while end devices infer; it adds dynamic continual learning with task-specific model expansion and stability-aware selective retraining, plus dual-phase distillation (multi-head self-attention relation distillation and prefix relation distillation) for end deployment. | Reported to outperform several state-of-the-art methods in performance and parameter efficiency, and to cut parameter count substantially after optimisation without sacrificing accuracy, with no numeric value in the abstract. Key finding: task-specific expansion with selective retraining avoids replay, making continual CSI learning fit constrained end devices. | Not accessed — the abstract declares no limitation and the discussion that would hold one lies outside ABSTRACT_ONLY access; the abstract-level scope note is that no accuracy, forgetting measure or parameter count is given. | **E**: Adequate — The claim is performance parity with efficiency under continual learning, and the design evaluates on three public datasets against several state-of-the-art methods on real heterogeneous hardware, …; **T**: Not accessed — Reproducibility-relevant detail (model assumptions, parameter settings, derivations, protocols) lives in the method sections, which ABSTRACT_ONLY access does not reach; the abstract names the …; **A**: Limited — Neither the accuracy, the forgetting metric nor the parameter reduction is quantified, so the central efficiency claim cannot be checked. | ABSTRACT_ONLY | DOI 10.1145/3799718 |

## 6. BibTeX

Every cited work, 346 entries, keyed by study ID so that each short-form citation in §2 and §3 and each ID in
§5 resolves to exactly one entry (R-7-08, R-7-55). This block is the single bibliographic source of truth: no
separate reference list is kept. Every entry carries its tier tag; all 346 are `keywords = {evidence}`,
because every cited work is an included study (`[E]`) and no anchor, adjacent or grey work was admitted (§2).
Entries are the bibliographic records of `bib/references.bib` unchanged, with that tier tag added; a record
whose authors could not be retrieved carries no `author` field rather than an invented one (§1.3).

```bibtex
@inproceedings{S1-001,
  author = {Luo, Jingrong},
  title = {ISAC-based UAV direction-of-arrival estimation},
  booktitle = {IET conference proceedings.},
  year = {2025},
  volume = {2025},
  number = {2},
  pages = {142--150},
  doi = {10.1049/icp.2025.1026},
  keywords = {evidence}
}

@article{S1-002,
  author = {Liu, Rang and Li, Ming and Liu, Qian and Swindlehurst, Arnold Lee},
  title = {DOA Estimation-Oriented Joint Array Partitioning and Beamforming Designs for ISAC Systems},
  journal = {IEEE Transactions on Wireless Communications},
  year = {2024},
  volume = {24},
  number = {3},
  pages = {2052--2066},
  doi = {10.1109/twc.2024.3516037},
  keywords = {evidence}
}

@article{S1-003,
  author = {Su, Tianshu and Zhang, Zhi and Chu, Jianhong and Zhao, Ruizhe and Huang, Yuzhen},
  title = {Joint DOA and TOA Estimation for Moving MIMO Radar Based on OFDM-ISAC Signals},
  journal = {IEEE Transactions on Vehicular Technology},
  year = {2025},
  volume = {74},
  number = {6},
  pages = {9430--9444},
  doi = {10.1109/tvt.2025.3541834},
  keywords = {evidence}
}

@article{S1-004,
  author = {Zhang, Yu and Li, Penghao and Wan, Hang and Peng, Hong and Lu, Weidang and Nallanathan, Arumugam},
  title = {IRS-Based DOA Estimation in C-RAN ISAC System},
  journal = {IEEE Internet of Things Journal},
  year = {2025},
  volume = {12},
  number = {15},
  pages = {30335--30347},
  doi = {10.1109/jiot.2025.3570553},
  keywords = {evidence}
}

@inproceedings{S1-005,
  author = {Huang, Zhengyu and Liu, Danpu and Zhang, Zhilong},
  title = {Two-Stage DoA Estimation for ISAC System Based on a MIMO OFDM Radar},
  booktitle = {IEEE International Workshop on Radio Frequency and Antenna Technologies (iWRF\&AT)},
  year = {2024},
  pages = {410--415},
  doi = {10.1109/iwrfat61200.2024.10594515},
  keywords = {evidence}
}

@article{S1-006,
  author = {Valiulahi, Iman and Masouros, Christos and AlaaEldin, Mahmoud and Alsusa, Emad A.},
  title = {ISAC Receiver Design: Joint DoA and Data Estimation in the Presence of Incomplete Signal Observations},
  journal = {IEEE Open Journal of Vehicular Technology},
  year = {2025},
  volume = {6},
  pages = {846--852},
  doi = {10.1109/ojvt.2025.3544148},
  keywords = {evidence}
}

@inproceedings{S1-007,
  author = {Wang, Yue and Li, Jianing and Ma, Jitong},
  title = {RIS-Based Beam Nulling for Robust Direction-of-Arrival Estimation},
  booktitle = {Cross Strait Radio Science and Wireless Technology Conference (CSRSWTC)},
  year = {2026},
  pages = {1--3},
  doi = {10.1109/csrswtc71154.2026.11669568},
  keywords = {evidence}
}

@inproceedings{S1-008,
  author = {Cheng, Yijia and Li, Jianguo and Liang, Bizheng and Wang, Peng and Ding, Xuhui and Bu, Xiangyuan and Yang, Kai},
  title = {Joint DOA Estimation and Communication: Nonlinear-Resilient CE-OFDM for ISAC Systems},
  booktitle = {IEEE Vehicular Technology Conference},
  year = {2026},
  pages = {1--5},
  doi = {10.1109/vtc2026-spring68026.2026.11757271},
  keywords = {evidence}
}

@article{S1-009,
  author = {Yang, Shuo and Qi, Chenhao and Ci, Wei and Luo, Wu},
  title = {Secure Beamforming for RIS-Aided ISAC System With CRB Minimization},
  journal = {IEEE Communications Letters},
  year = {2025},
  volume = {29},
  number = {6},
  pages = {1390--1394},
  doi = {10.1109/lcomm.2025.3562748},
  keywords = {evidence}
}

@inproceedings{S1-010,
  author = {Xhafa, Alda and Fabra, Fran and López-Salcedo, José A. and Seco‐Granados, Gonzalo and Lapin, Ivan},
  title = {Pathway to Coherent Phase Acquisition in Multi-Channel USRP SDRs for Direction of Arrival Estimation},
  booktitle = {International Conference on Software Defined Systems (SDS)},
  year = {2023},
  pages = {1--8},
  doi = {10.1109/sds59856.2023.10329093},
  keywords = {evidence}
}

@misc{S1-011,
  author = {S., Anjali K. and Panda, Manoj Kumar and Singh, Chandramani},
  title = {Direct Covariance-to-Beamformer Mapping for Low-Latency Hybrid ISAC Beamforming with Subsequent DoA Estimation},
  howpublished = {arXiv (Cornell University)},
  year = {2026},
  doi = {10.48550/arxiv.2611.01694},
  eprint = {2611.01694},
  eprinttype = {arXiv},
  note = {arxiv id taken from the arXiv DOI of the record; family/given split uncertain for: S., Anjali K.},
  keywords = {evidence}
}

@article{S1-012,
  author = {Jiang, Peng and Li, Ming and Liu, Rang and Wang, Wei and Liu, Qian},
  title = {Joint Waveform and Beamforming Design in RIS-ISAC Systems: A Model-Driven Learning Approach},
  journal = {IEEE Transactions on Communications},
  year = {2025},
  volume = {73},
  number = {8},
  pages = {6469--6483},
  doi = {10.1109/tcomm.2025.3535869},
  keywords = {evidence}
}

@article{S1-013,
  author = {Xu, Kui and Xia, Xiaochen and Li, Chunguo and Wei, Chen and Xie, Wei and Shi, Yue},
  title = {Channel Feature Projection Clustering Based Joint Channel and DoA Estimation for ISAC Massive MIMO OFDM System},
  journal = {IEEE Transactions on Vehicular Technology},
  year = {2023},
  volume = {73},
  number = {3},
  pages = {3678--3689},
  doi = {10.1109/tvt.2023.3325332},
  keywords = {evidence}
}

@article{S1-014,
  author = {Oliveira, Lucas Giroto de and Long, Xueyun and Karle, Christian and Erdem, Umut Utku and Jeong, Taewon and Bekker, Elizabeth and Li, Yueheng and Zwick, Thomas and Nuß, Benjamin},
  title = {System Concept and Demonstration of Bistatic MIMO-OFDM-Based ISAC},
  journal = {IEEE Transactions on Radar Systems},
  year = {2025},
  volume = {4},
  pages = {232--246},
  doi = {10.1109/trs.2025.3645386},
  keywords = {evidence}
}

@misc{S1-015,
  author = {Sams, Ataher and Bari, Simone Di and Smida, Besma and Devroye, Natasha and Tuninetti, Daniela and Taricco, Giorgio},
  title = {On Estimation of Angles of Arrival in Monostatic ISAC Without Instantaneous Transmit CSI},
  howpublished = {arXiv (Cornell University)},
  year = {2025},
  doi = {10.48550/arxiv.2510.08793},
  eprint = {2510.08793},
  eprinttype = {arXiv},
  note = {arxiv id taken from the arXiv DOI of the record},
  keywords = {evidence}
}

@article{S1-016,
  author = {Huang, Chenglin and Liu, Kaikai and Tian, Zengshan and Wang, Jiacheng and Yuan, Weijie},
  title = {Sparse Bayesian Learning-Based Grating Lobe Suppression for DoA Estimation in Mobile ISAC Networks},
  journal = {IEEE Transactions on Mobile Computing},
  year = {2026},
  volume = {25},
  number = {5},
  pages = {6580--6595},
  doi = {10.1109/tmc.2025.3637536},
  keywords = {evidence}
}

@inproceedings{S1-017,
  author = {Gu, Peng and Wang, Haiyang and Gong, Yanyun and Yao, Zhicheng and Liu, Haochen and Shi, Jincheng},
  title = {A Robust DOA Estimation Method of Vortex Electromagnetic Waves for ISAC Systems},
  booktitle = {IEEE/CIC International Conference on Communications in China (ICCC)},
  year = {2026},
  pages = {1740--1745},
  doi = {10.1109/iccc70295.2026.11680413},
  keywords = {evidence}
}

@article{S1-018,
  author = {Paul, Anal and Singh, Keshav Kumar and Kaushik, Aryan and Li, Chih–Peng and Dobre, Octavia A. and Renzo, Marco Di and Duong, Trung Q.},
  title = {Quantum-Enhanced DRL Optimization for DoA Estimation and Task Offloading in ISAC Systems},
  journal = {IEEE Journal on Selected Areas in Communications},
  year = {2024},
  volume = {43},
  number = {1},
  pages = {364--381},
  doi = {10.1109/jsac.2024.3460061},
  keywords = {evidence}
}

@article{S1-019,
  author = {Yu, Puxi and Ma, Dingyou and Zhang, Qixun and Feng, Zhiyong},
  title = {Parameter Estimation for Energy-Efficient 1-bit Bi-Static ISAC Network},
  journal = {IEEE Transactions on Green Communications and Networking},
  year = {2026},
  volume = {10},
  pages = {1705--1719},
  doi = {10.1109/tgcn.2026.3650899},
  keywords = {evidence}
}

@inproceedings{S1-020,
  author = {Liu, Rang and Li, Ming and Liu, Qian},
  title = {Joint Transmit/Receive Antenna Selection and Beamforming Design for ISAC Systems},
  booktitle = {Globecom},
  year = {2023},
  pages = {3118--3123},
  doi = {10.1109/globecom54140.2023.10437147},
  keywords = {evidence}
}

@article{S1-021,
  author = {Soni, Lav and Taneja, Ashu and Alqahtani, Nayef and Alqahtani, Jarallah},
  title = {Robust ISAC based framework for location estimation and target detection in 6G networks},
  journal = {PLoS ONE},
  year = {2026},
  volume = {21},
  number = {2},
  pages = {e0337050},
  doi = {10.1371/journal.pone.0337050},
  keywords = {evidence}
}

@inproceedings{S1-022,
  author = {He, Zhenyao and Liu, Ying and Zhang, Yusi and Shen, Hong and Xu, Wei},
  title = {Feedback-Free Jamming Cognition for ISAC},
  booktitle = {IEEE Vehicular Technology Conference},
  year = {2026},
  pages = {1--6},
  doi = {10.1109/vtc2026-spring68026.2026.11756750},
  keywords = {evidence}
}

@article{S1-023,
  author = {Zhao, Hongbo and Wu, Menghan and Wang, Dawei and Guizani, Mohsen and Leung, Victor C. M.},
  title = {Sensing-Assisted Secure Beamforming for RIS-Enabled ISAC With Leakage Suppression},
  journal = {IEEE Transactions on Wireless Communications},
  year = {2026},
  volume = {25},
  pages = {17755--17769},
  doi = {10.1109/twc.2026.3695639},
  keywords = {evidence}
}

@article{S1-024,
  author = {Chen, Zhimin and Chen, Peng and Guo, Ziyu and Zhang, Yudong and Wang, Xianbin},
  title = {A RIS-Based Vehicle DOA Estimation Method With Integrated Sensing and Communication System},
  journal = {IEEE Transactions on Intelligent Transportation Systems},
  year = {2023},
  volume = {25},
  number = {6},
  pages = {5554--5566},
  doi = {10.1109/tits.2023.3330172},
  keywords = {evidence}
}

@article{S1-028,
  author = {Fodor, Sebastian and Fodor, Gábor and Telek, Miklós},
  title = {On the Trade-off Between Angle of Arrival and Symbol Estimation in Bistatic ISAC Systems Using Unitary Signaling},
  journal = {IEEE Transactions on Communications},
  year = {2024},
  volume = {73},
  number = {7},
  pages = {5328--5343},
  doi = {10.1109/tcomm.2024.3519520},
  keywords = {evidence}
}

@article{S1-029,
  author = {Azhdari, Yasin and Farhang, Mahmoud},
  title = {Learning-Based One-Bit Direction of Arrival Estimation with Mutual Coupling},
  journal = {Iranian Journal of Science and Technology Transactions of Electrical Engineering},
  year = {2026},
  doi = {10.1007/s40998-026-01103-5},
  note = {year conflict: records.tsv 2025 vs record 2026},
  keywords = {evidence}
}

@inproceedings{S1-034,
  author = {Equi, Julia and Fodor, Gábor},
  title = {A G-MUSIC Algorithm for Angle-of-Arrival Estimation in ISAC Networks},
  booktitle = {IEEE International Mediterranean Conference on Communications and Networking (MeditCom)},
  year = {2025},
  pages = {1--6},
  doi = {10.1109/meditcom64437.2025.11104486},
  keywords = {evidence}
}

@inproceedings{S1-042,
  author = {Ueda, Kyohei and Adachi, Koichi},
  title = {Direction of Arrival Estimation Through Joint Phase-Time Arrays},
  booktitle = {International Conference on Information Networking},
  year = {2025},
  pages = {251--255},
  doi = {10.1109/icoin63865.2025.10993167},
  keywords = {evidence}
}

@article{S1-043,
  author = {Sheremet, Nikita and Fokin, Grigoriy A.},
  title = {Experimental Validation of an SDR-Based Direction of Arrival Estimation Testbed},
  journal = {Information},
  year = {2026},
  volume = {17},
  number = {4},
  pages = {313},
  doi = {10.3390/info17040313},
  keywords = {evidence}
}

@misc{S1-049,
  author = {Islam, Md Atiqul and Alexandropoulos, George C. and Smida, Besma},
  title = {Integrated Sensing and Communication with Millimeter Wave Full Duplex Hybrid Beamforming},
  year = {2022},
  eprint = {2201.05240},
  eprinttype = {arXiv},
  note = {venue not retrieved},
  keywords = {evidence}
}

@misc{S1-051,
  author = {Jeon, Hong-Bae and Moon, Hyung-Joo and Kim, Yonghwi},
  title = {Toward Quantum-Enhanced ISAC: Active-RIS-Aided Integrated Sensing and Communication with Rydberg Atomic Receivers},
  year = {2026},
  eprint = {2606.17641},
  eprinttype = {arXiv},
  note = {venue not retrieved},
  keywords = {evidence}
}

@misc{S1-053,
  author = {Talha, Muhammad and Smida, Besma and Islam, Md Atiqul and Alexandropoulos, George C.},
  title = {Multi-Target Two-way Integrated Sensing and Communications with Full Duplex MIMO Radios},
  year = {2023},
  eprint = {2312.10345},
  eprinttype = {arXiv},
  note = {venue not retrieved},
  keywords = {evidence}
}

@misc{S1-054,
  author = {Wang, Jiacheng and Du, Hongyang and Niyato, Dusit and Kang, Jiawen and Cui, Shuguang and Shen, Xuemin and Zhang, Ping},
  title = {Generative AI for Integrated Sensing and Communication: Insights from the Physical Layer Perspective},
  year = {2023},
  eprint = {2310.01036},
  eprinttype = {arXiv},
  note = {venue not retrieved},
  keywords = {evidence}
}

@misc{S1-055,
  author = {Topal, Ozan Alp and Demir, Özlem Tuğfe and Björnson, Emil and Cavdar, Cicek},
  title = {Multi-Target Integrated Sensing and Communications in Massive MIMO Systems},
  year = {2024},
  eprint = {2410.22532},
  eprinttype = {arXiv},
  note = {venue not retrieved},
  keywords = {evidence}
}

@misc{S1-056,
  author = {Tian, Yuanming and Wang, Dan and Huang, Chuan and Zhang, Wei},
  title = {Performance Trade-off of Integrated Sensing and Communications for Multi-User Backscatter Systems},
  year = {2024},
  eprint = {2406.01331},
  eprinttype = {arXiv},
  note = {venue not retrieved},
  keywords = {evidence}
}

@misc{S1-057,
  author = {Wang, Zhaolin and Mu, Xidong and Liu, Yuanwei},
  title = {STARS Enabled Integrated Sensing and Communications},
  year = {2022},
  doi = {10.1109/TWC.2023.3245297},
  eprint = {2207.10748},
  eprinttype = {arXiv},
  note = {venue not retrieved},
  keywords = {evidence}
}

@misc{S1-058,
  author = {Fang, Yuan and Zhang, Siyao and Li, Xinmin and Yu, Xianghao and Xu, Jie and Cui, Shuguang},
  title = {Multi-IRS-Enabled Integrated Sensing and Communications},
  year = {2023},
  eprint = {2307.02242},
  eprinttype = {arXiv},
  note = {venue not retrieved},
  keywords = {evidence}
}

@misc{S1-059,
  author = {Song, Xianxin and Qin, Xiaoqi and Xu, Jie and Zhang, Rui},
  title = {Cramér-Rao Bound Minimization for IRS-Enabled Multiuser Integrated Sensing and Communications},
  year = {2023},
  eprint = {2306.17493},
  eprinttype = {arXiv},
  note = {venue not retrieved},
  keywords = {evidence}
}

@misc{S1-061,
  author = {Chatelier, Baptiste and Mateos-Ramos, José Miguel and Corlay, Vincent and Häger, Christian and Crussière, Matthieu and Wymeersch, Henk and Magoarou, Luc Le},
  title = {Physically Parameterized Differentiable MUSIC for DoA Estimation with Uncalibrated Arrays},
  year = {2024},
  eprint = {2411.15144},
  eprinttype = {arXiv},
  note = {venue not retrieved},
  keywords = {evidence}
}

@misc{S1-062,
  author = {Chatelier, Baptiste and Mateos-Ramos, José Miguel and Corlay, Vincent and Crussière, Matthieu and Häger, Christian and Wymeersch, Henk and Shlezinger, Nir and Magoarou, Luc Le},
  title = {Model-based learning for DoA estimation and array calibration via continuous sparse recovery},
  year = {2026},
  eprint = {2611.09263},
  eprinttype = {arXiv},
  note = {venue not retrieved},
  keywords = {evidence}
}

@misc{S1-063,
  author = {Chen, Peng and Chen, Zhimin and Liu, Liang and Chen, Yun and Wang, Xianbin},
  title = {SDOA-Net: An Efficient Deep Learning-Based DOA Estimation Network for Imperfect Array},
  howpublished = {IEEE Transactions on Instrumentation and Measurement, 2024},
  year = {2022},
  eprint = {2203.10231},
  eprinttype = {arXiv},
  note = {venue from arXiv journal\_ref},
  keywords = {evidence}
}

@misc{S1-064,
  author = {Cao, Ruoxiao and Yu, Wentao and Gong, Yi and Letaief, Khaled B.},
  title = {Low-Complexity Gridless Single-Snapshot DoA Estimation via Truncated Hankel Newton-MUSIC},
  year = {2026},
  eprint = {2607.08108},
  eprinttype = {arXiv},
  note = {venue not retrieved},
  keywords = {evidence}
}

@misc{S1-065,
  author = {Junior, Wilson de Souza and Abrao, Taufik and Mezghani, Amine and Hossain, Ekram},
  title = {Dual-Function Beam Pattern Design for Multi-Target ISAC Systems: A Decoupled Approach},
  year = {2025},
  eprint = {2509.23302},
  eprinttype = {arXiv},
  note = {venue not retrieved},
  keywords = {evidence}
}

@misc{S1-068,
  author = {Liu, Ziming and Chen, Tao and Guo, Muran and Verde, Francesco},
  title = {Gridless Full-Space DOA Estimation for STAR-RIS-Assisted Wireless Systems},
  year = {2026},
  eprint = {2602.02893},
  eprinttype = {arXiv},
  note = {venue not retrieved},
  keywords = {evidence}
}

@misc{S1-069,
  author = {Liu, Rang and Li, Ming and Swindlehurst, A. Lee},
  title = {Joint Array Partitioning and Beamforming Designs in ISAC Systems: A Bayesian CRB Perspective},
  year = {2025},
  eprint = {2503.13870},
  eprinttype = {arXiv},
  note = {venue not retrieved},
  keywords = {evidence}
}

@inproceedings{S1-070,
  author = {Duong, Ngoc-Son and Ngo, Khac-Hoang and Dinh, Thai-Mai and Nguyen, Van-Linh},
  title = {Sparse Orthogonal Matching Pursuit-Based Parameter Estimation for Integrated Sensing and Communications},
  booktitle = {IEEE INFOCOM 2025 - IEEE Conference on Computer Communications Workshops (INFOCOM WKSHPS)},
  year = {2025},
  pages = {1--6},
  doi = {10.1109/infocomwkshps65812.2025.11152749},
  note = {title variant; records.tsv: Sparse Orthogonal Matching Pursuit-Based Parameter Estimation for ISAC; title search accepted, title agreement 0.81},
  keywords = {evidence}
}

@article{S1-071,
  author = {Dai, Qianglong and Zeng, Yong and Wang, Huizhi and You, Changsheng and Zhou, Chao and Cheng, Hongqiang and Xu, Xiaoli and Jin, Shi and Lee Swindlehurst, A. and Eldar, Yonina C. and Schober, Robert and Zhang, Rui and You, Xiaohu},
  title = {A Tutorial on MIMO-OFDM ISAC: From Far-Field to Near-Field},
  journal = {IEEE Communications Surveys \& Tutorials},
  year = {2026},
  volume = {28},
  pages = {4319--4358},
  doi = {10.1109/comst.2025.3650568},
  note = {title search accepted, title agreement 1.00},
  keywords = {evidence}
}

@article{S1-073,
  author = {Luong, Nguyen Cong and Huynh-The, Thien and Vu, Thai-Hoc and Van Le, Duc and Nguyen, Huy T. and Hai, Nguyen Duc and Nguyen, Gia-Vuong and Anh, Nguyen Duc Duy and Niyato, Dusit and Kim, Dong In and Pham, Quoc-Viet},
  title = {Advanced Learning Algorithms for Integrated Sensing and Communication (ISAC) Systems in 6G and Beyond: A Comprehensive Survey},
  journal = {IEEE Communications Surveys \& Tutorials},
  year = {2026},
  volume = {28},
  pages = {2572--2611},
  doi = {10.1109/comst.2025.3584333},
  note = {title variant; records.tsv: Advanced Learning Algorithms for ISAC Systems in 6G and Beyond: A Survey; year conflict: records.tsv 2025 vs record 2026; title search accepted, title agreement 0.72},
  keywords = {evidence}
}

@article{S1-074,
  author = {Wang, Xiangrong and Zhai, Weitong and Wang, Xianghua and Amin, Moeness G. and Cai, Kaiquan},
  title = {Wideband Near-Field Integrated Sensing and Communication With Sparse Transceiver Design},
  journal = {IEEE Journal of Selected Topics in Signal Processing},
  year = {2024},
  volume = {18},
  number = {4},
  pages = {662--677},
  doi = {10.1109/jstsp.2024.3394970},
  note = {title variant; records.tsv: Wideband Near-Field ISAC With Sparse Transceiver Design; title search accepted, title agreement 0.77},
  keywords = {evidence}
}

@inproceedings{S1-075,
  author = {Naoumi, Salmane and Bazzi, Ahmad and Bomfin, Roberto and Chafii, Marwa},
  title = {Deep Learning-Enabled Angle Estimation in Bistatic ISAC Systems},
  booktitle = {2023 IEEE Globecom Workshops (GC Wkshps)},
  year = {2023},
  pages = {854--859},
  doi = {10.1109/gcwkshps58843.2023.10464930},
  note = {title search accepted, title agreement 1.00},
  keywords = {evidence}
}

@article{S1-079,
  author = {Hakimi, Azar and Galappaththige, Diluka and Tellambura, Chintha},
  title = {A Roadmap for NF-ISAC in 6G: A Comprehensive Overview and Tutorial},
  journal = {Entropy},
  year = {2024},
  volume = {26},
  number = {9},
  pages = {773},
  doi = {10.3390/e26090773},
  note = {title variant; records.tsv: A Roadmap for NF-ISAC in 6G: Overview and Tutorial; title search accepted, title agreement 0.85},
  keywords = {evidence}
}

@article{S1-081,
  author = {Jiang, Lanxiang and Guan, Jingyi and Du, Jianhe and Jiang, Wei and Cheng, Yuan},
  title = {Near-Field Channel Parameter Estimation and Localization for mmWave Massive MIMO-OFDM ISAC Systems via Tensor Analysis},
  journal = {Sensors},
  year = {2025},
  volume = {25},
  number = {16},
  pages = {5050},
  doi = {10.3390/s25165050},
  note = {title variant; records.tsv: Near-Field Channel Parameter Estimation and Localization for mmWave MIMO-OFDM ISAC; title search accepted, title agreement 0.82},
  keywords = {evidence}
}

@article{S1-084,
  author = {Ruan, Ningjun and Wang, Han and Wen, Fangqing and Shi, Junpeng},
  title = {DOA Estimation in B5G/6G: Trends and Challenges},
  journal = {Sensors},
  year = {2022},
  volume = {22},
  number = {14},
  pages = {5125},
  doi = {10.3390/s22145125},
  note = {title search accepted, title agreement 1.00},
  keywords = {evidence}
}

@article{S1-088,
  author = {Lin, Luning and Zheng, Hang and Zhou, Chengwei and He, Shibo and Shi, Zhiguo},
  title = {Nonorthogonal waveform assisted DOA estimation for joint MIMO sensing and communication},
  journal = {EURASIP Journal on Advances in Signal Processing},
  year = {2023},
  volume = {2023},
  number = {1},
  doi = {10.1186/s13634-023-00976-6},
  note = {title search accepted, title agreement 1.00},
  keywords = {evidence}
}

@article{S1-090,
  author = {Asif Haider, Mirza and Zhang, Yimin D. and Aboutanios, Elias},
  title = {ISAC system assisted by RIS with sparse active elements},
  journal = {EURASIP Journal on Advances in Signal Processing},
  year = {2023},
  volume = {2023},
  number = {1},
  doi = {10.1186/s13634-023-00977-5},
  note = {title search accepted, title agreement 1.00},
  keywords = {evidence}
}

@article{S1-097,
  author = {Liu, Yuyang and Sardis, Marios and Zou, Jiaqi and Ropokis, George A. and Sun, Songlin and Papadias, Constantinos B.},
  title = {Over‐the‐Air Beam‐Sweeping ISAC in the 5G‐NR FR1 Band: From Single‐Receiver Detection to Multi‐Receiver Angle Estimation},
  journal = {Electronics Letters},
  year = {2026},
  volume = {62},
  number = {1},
  doi = {10.1049/ell2.70671},
  note = {title variant; records.tsv: Over-the-Air Beam-Sweeping ISAC in 5G-NR FR1: Multi-Receiver Angle Estimation; title search accepted, title agreement 0.78},
  keywords = {evidence}
}

@article{S1-098,
  author = {Tharaniya, R. and Ananthi, G.},
  title = {Parameter Estimation Using Multiple Signal Classification Algorithm for Joint Sensing and Communication System},
  journal = {International Journal of Communication Systems},
  year = {2025},
  volume = {39},
  number = {1},
  doi = {10.1002/dac.70315},
  note = {title variant; records.tsv: Parameter Estimation Using MUSIC for Joint Sensing and Communication System; year conflict: records.tsv 2026 vs record 2025; title search accepted, title agreement 0.80},
  keywords = {evidence}
}

@article{S1-100,
  author = {Ma, Keming and Li, Qinlong and Huang, Kaizhi and Yi, Ming and Jin, Liang},
  title = {A RIS‐Based Single‐Channel Direction‐of‐Arrival Estimation Method for Communication Signals},
  journal = {IET Communications},
  year = {2025},
  volume = {19},
  number = {1},
  doi = {10.1049/cmu2.70012},
  note = {title variant; records.tsv: A RIS-Based Single-Channel Direction-of-Arrival Estimation; title search accepted, title agreement 0.78},
  keywords = {evidence}
}

@article{S1-138,
  author = {Jiang, Haoyu and Zeng, Yong},
  title = {Ray Antenna Array Achieves Uniform Angular Resolution Cost-Effectively for Low-Altitude UAV Swarm ISAC},
  journal = {IEEE Transactions on Wireless Communications},
  year = {2025},
  volume = {25},
  pages = {9200--9213},
  doi = {10.1109/twc.2025.3643458},
  keywords = {evidence}
}

@inproceedings{S1-149,
  author = {Zhang, Wenjie and Dai, Qianglong and Xu, Xiaoli and Li, Ruoguang and Zeng, Yong},
  title = {CRLB and Parameter Estimation for OFDM-ISAC with Non-Uniform Sparse Resource Allocation},
  booktitle = {IEEE Wireless Communications and Networking Conference},
  year = {2026},
  pages = {1--6},
  doi = {10.1109/wcnc65185.2026.11555234},
  keywords = {evidence}
}

@misc{S1-168,
  author = {Liu, Rang and Li, Ming and Swindlehurst, Arnold Lee},
  title = {Extended Target Sensing in MIMO-OFDM ISAC Systems: Modeling, Optimization and Estimation},
  howpublished = {arXiv (Cornell University)},
  year = {2026},
  doi = {10.48550/arxiv.2603.13580},
  eprint = {2603.13580},
  eprinttype = {arXiv},
  note = {arxiv id taken from the arXiv DOI of the record},
  keywords = {evidence}
}

@misc{S1-177,
  author = {Chen, Po‐Chih and Lee, Ming-Chun and Huang, Yu-Chih},
  title = {Fundamental Limits of MIMO ISAC: An Antenna Array Architecture Perspective},
  howpublished = {arXiv (Cornell University)},
  year = {2026},
  doi = {10.48550/arxiv.2607.20200},
  eprint = {2607.20200},
  eprinttype = {arXiv},
  note = {arxiv id taken from the arXiv DOI of the record},
  keywords = {evidence}
}

@article{S1-291,
  author = {Byregowda, Anne Gowda Aleri and Venkateshappa, Babu Nallur and Cheluvegowda, Puttamadappa},
  title = {Sparse Bayesian Least Squares Regression Model for Direction of Arrival Estimation in Massive MIMO Networks},
  journal = {Mathematical Modelling and Engineering Problems},
  year = {2025},
  volume = {12},
  number = {7},
  pages = {2341--2350},
  doi = {10.18280/mmep.120714},
  keywords = {evidence}
}

@article{S1-297,
  author = {Werf, Ids van der and Rajamäki, Robin and Leus, Geert J. T.},
  title = {CRB-Optimal Arrays and Waveforms in Active Sensing: Role of Redundancy and Spatial Covariance of Array Geometry},
  journal = {IEEE Transactions on Signal Processing},
  year = {2026},
  volume = {74},
  pages = {2691--2705},
  doi = {10.1109/tsp.2026.3698941},
  keywords = {evidence}
}

@article{S1-298,
  author = {Tong, Xin and Hu, Yinzhe and Deng, Zhongliang and Hu, Enwen},
  title = {Accelerating Broadband DOA Estimation: A Real-Valued and Coherent Sparse Bayesian Approach for 5G Sensing},
  journal = {Electronics},
  year = {2025},
  volume = {14},
  number = {16},
  pages = {3174},
  doi = {10.3390/electronics14163174},
  keywords = {evidence}
}

@article{S1-300,
  author = {Deng, Bin and Bai, Jiatong and Liu, Lingling and Zhao, Feilong and Xie, Zuming and Li, Maolin and Wang, Yan and Shu, Feng},
  title = {DNN-Based Methods of Jointly Sensing Number and Directions of Targets via a Green Massive H 2 AD MIMO Receiver},
  journal = {IEEE Internet of Things Journal},
  year = {2026},
  volume = {13},
  number = {8},
  pages = {17180--17193},
  doi = {10.1109/jiot.2026.3661267},
  keywords = {evidence}
}

@article{S1-301,
  author = {Chen, Tao and Liu, Ziming and Guo, Muran},
  title = {Efficient Full-Space DOA Estimation for STAR-RIS via ADMM},
  journal = {IEEE Signal Processing Letters},
  year = {2026},
  volume = {33},
  pages = {1441--1445},
  doi = {10.1109/lsp.2026.3678166},
  keywords = {evidence}
}

@article{S1-302,
  author = {Wu, Wenjun and Tang, Bo and Xiao, Jiong and Chen, Yongjun},
  title = {Sparse Parameter Estimation for MIMO ISAC Systems in Colored Noise},
  journal = {IEEE Transactions on Signal Processing},
  year = {2026},
  volume = {74},
  pages = {1687--1703},
  doi = {10.1109/tsp.2026.3684115},
  keywords = {evidence}
}

@article{S1-310,
  author = {Wang, Fang and Chen, Yong},
  title = {A spatio-temporal transposition framework for DOA estimation under large-aperture arrays and limited snapshots},
  journal = {Signal Processing},
  year = {2026},
  volume = {249},
  pages = {110736},
  doi = {10.1016/j.sigpro.2026.110736},
  keywords = {evidence}
}

@inproceedings{S1-314,
  author = {Hu, Yinzhe and Hu, Enwen},
  title = {Low-Complexity Broadband DOA Estimation for 5G ISAC via Real-Valued Adaptive Sparse Bayesian Learning},
  booktitle = {IEEE International Conference on Electronics, Communications and Intelligent Science (ECIS)},
  year = {2026},
  pages = {1--6},
  doi = {10.1109/ecis69634.2026.11604486},
  keywords = {evidence}
}

@misc{S1-315,
  author = {Zhang, Jing and Liu, Yuxiao and Sun, Jiayi and Ye, Junliang and Ng, Derrick Wing Kwan},
  title = {ISAC with Co-Prime Arrays: Virtual-Aperture Sensing and uplink downlink communications},
  howpublished = {arXiv (Cornell University)},
  year = {2026},
  doi = {10.48550/arxiv.2609.01979},
  eprint = {2609.01979},
  eprinttype = {arXiv},
  note = {arxiv id taken from the arXiv DOI of the record},
  keywords = {evidence}
}

@article{S1-316,
  author = {Zhang, Jing and Zhang, Yongwei and Meng, Zhaozong and Kaplan, Orhan},
  title = {Virtual-Array Implementation for High Performance Multi-Target Angular Sensing in UAV-ISAC Systems},
  journal = {Sensors},
  year = {2026},
  volume = {26},
  number = {19},
  pages = {6221},
  doi = {10.3390/s26196221},
  keywords = {evidence}
}

@misc{S1-317,
  author = {Fang, Kaiyuan and Ye, Chengzhi and Zhang, Ruoyu and Wei, Shichao and Wu, Wen},
  title = {Self-Calibration DOA Estimation for Moving Dilated Arrays with Gain and Phase Errors},
  howpublished = {arXiv (Cornell University)},
  year = {2026},
  doi = {10.48550/arxiv.2610.12934},
  eprint = {2610.12934},
  eprinttype = {arXiv},
  note = {arxiv id taken from the arXiv DOI of the record},
  keywords = {evidence}
}

@article{S1-318,
  author = {Byregowda, Anne Gowda Aleri and Venkateshappa, Babu Nallur},
  title = {Optimized Joint Sparse Antenna and Beamforming Framework for DOA Estimation: RMSE Performance Analysis under Varying SNR Conditions},
  journal = {Progress In Electromagnetics Research C},
  year = {2026},
  volume = {173},
  pages = {484--497},
  doi = {10.2528/pierc26080402},
  keywords = {evidence}
}

@article{S1-344,
  author = {Wang, Kai and Jin, Zhiyuan and Yu, Zichuan and Zhong, Feiyang and Ma, Shangyun and Xu, Qiuyu},
  title = {An unbiased DOA estimation algorithm in the phased array radar Regime},
  journal = {Telecommunication Systems},
  year = {2025},
  volume = {88},
  number = {4},
  doi = {10.1007/s11235-025-01354-3},
  keywords = {evidence}
}

@article{S1-351,
  author = {Jin, Minchen and Ma, Biyun and Wang, Yide and Liu, Jiaojiao and 胡志辉},
  title = {Fractal MIMO Array Design for Improving DOA Estimation Performance in Static and Moving Scenes},
  journal = {Circuits Systems and Signal Processing},
  year = {2026},
  doi = {10.1007/s00034-026-03782-1},
  note = {author name(s) given as a single token, no given/family split in record: 胡志辉},
  keywords = {evidence}
}

@article{S2-001,
  author = {Son, Jaeseong and Park, Jaesung},
  title = {Channel State Information (CSI) Amplitude Coloring Scheme for Enhancing Accuracy of an Indoor Occupancy Detection System Using Wi-Fi Sensing},
  journal = {Applied Sciences},
  year = {2024},
  volume = {14},
  number = {17},
  pages = {7850},
  doi = {10.3390/app14177850},
  keywords = {evidence}
}

@inproceedings{S2-002,
  author = {Cominelli, Marco and Gringoli, Francesco and Restuccia, Francesco},
  title = {Exposing the CSI: A Systematic Investigation of CSI-based Wi-Fi Sensing Capabilities and Limitations},
  booktitle = {IEEE International Conference on Pervasive Computing and Communications},
  year = {2023},
  pages = {81--90},
  doi = {10.1109/percom56429.2023.10099368},
  keywords = {evidence}
}

@inproceedings{S2-004,
  author = {Hu, Jingzhi and Zheng, Tianyue and Chen, Zhe and Wang, H. and Luo, Jun},
  title = {MUSE-Fi: Contactless MUti-person SEnsing Exploiting Near-field Wi-Fi Channel Variation},
  booktitle = {ACM Annual International Conference on Mobile Computing and Networking (MobiCom)},
  year = {2023},
  pages = {1--15},
  doi = {10.1145/3570361.3613290},
  keywords = {evidence}
}

@article{S2-005,
  author = {Suroso, Dwi Joko and Adiyatma, Farid Yuli Martin and Cherntanomwong, Panarat},
  title = {Wi-Fi Sensing for Indoor Localization via Channel State Information: A Survey},
  journal = {ELKHA},
  year = {2023},
  volume = {15},
  number = {2},
  pages = {152},
  doi = {10.26418/elkha.v15i2.70830},
  keywords = {evidence}
}

@misc{S2-006,
  author = {Zisheng, Wang, and Feng, Li, and Hangbin, Zhao, and Zihuan, Mao, and Yaodong, Zhang, and Qisheng, Huang, and Bo, Cao, and Mingming, Cao, and Baolin, He, and Qilin, Hou,},
  title = {Wi-Fi Sensing Tool Release: Gathering 802.11ax Channel State Information from a Commercial Wi-Fi Access Point},
  howpublished = {arXiv (Cornell University)},
  year = {2025},
  doi = {10.48550/arxiv.2506.16957},
  eprint = {2506.16957},
  eprinttype = {arXiv},
  note = {arxiv id taken from the arXiv DOI of the record},
  keywords = {evidence}
}

@article{S2-007,
  author = {Ali, Muhammad and Hendriks, Paul and Popping, Nadine and Levi, Shaul and Naveed, Arjmand},
  title = {A Comparison of Machine Learning Algorithms for Wi-Fi Sensing Using CSI Data},
  journal = {Electronics},
  year = {2023},
  volume = {12},
  number = {18},
  pages = {3935},
  doi = {10.3390/electronics12183935},
  keywords = {evidence}
}

@article{S2-008,
  author = {Guarino, Idio and Carra, Damiano and Cominelli, Marco and Gringoli, Francesco and Cigno, Renato Lo},
  title = {A survey on CSI-based Wi-Fi sensing datasets and models with a focus on reproducibility},
  journal = {Computer Communications},
  year = {2026},
  volume = {249},
  pages = {108431},
  doi = {10.1016/j.comcom.2026.108431},
  keywords = {evidence}
}

@article{S2-009,
  author = {Meneghello, Francesca and Fabbro, Nicolò Dal and Garlisi, Domenico and Tinnirello, Ilenia and Rossi, Michele},
  title = {A CSI Dataset for Wireless Human Sensing on 80 MHz Wi-Fi Channels},
  journal = {IEEE Communications Magazine},
  year = {2023},
  volume = {61},
  number = {9},
  pages = {146--152},
  doi = {10.1109/mcom.005.2200720},
  keywords = {evidence}
}

@article{S2-010,
  author = {Wei, Bo and Song, Hang and Katto, Jiro and Kikkawa, Takamaro},
  title = {RSSI–CSI Measurement and Variation Mitigation With Commodity Wi-Fi Device},
  journal = {IEEE Internet of Things Journal},
  year = {2022},
  volume = {10},
  number = {7},
  pages = {6249--6258},
  doi = {10.1109/jiot.2022.3223525},
  keywords = {evidence}
}

@article{S2-011,
  author = {Yang, Jianfei and Chen, Xinyan and Zou, Han and Wang, Dazhuo and Xie, Lihua},
  title = {AutoFi: Toward Automatic Wi-Fi Human Sensing via Geometric Self-Supervised Learning},
  journal = {IEEE Internet of Things Journal},
  year = {2022},
  volume = {10},
  number = {8},
  pages = {7416--7425},
  doi = {10.1109/jiot.2022.3228820},
  keywords = {evidence}
}

@article{S2-012,
  author = {He, Zhengran and Zhang, Xixi and Wang, Yu and Lin, Yun and Gui, Guan and Gacanin, Haris},
  title = {A Robust CSI-Based Wi-Fi Passive Sensing Method Using Attention Mechanism Deep Learning},
  journal = {IEEE Internet of Things Journal},
  year = {2023},
  volume = {10},
  number = {19},
  pages = {17490--17499},
  doi = {10.1109/jiot.2023.3275545},
  keywords = {evidence}
}

@inproceedings{S2-013,
  author = {Cerutti, Paolo and Palmese, Fabio and Cominelli, Marco and Redondi, Alessandro E. C.},
  title = {Efficient Wi-Fi Sensing for IoT Forensics with Lossy Compression of CSI Data},
  booktitle = {International Conference on Distributed Computing in Smart Systems and the Internet of Things (DCOSS-IoT)},
  year = {2025},
  pages = {01--08},
  doi = {10.1109/dcoss-iot65416.2025.00083},
  keywords = {evidence}
}

@inproceedings{S2-014,
  author = {Bahadori, Niloofar and Ashdown, Jonathan and Restuccia, Francesco},
  title = {ReWiS: Reliable Wi-Fi Sensing Through Few-Shot Multi-Antenna Multi-Receiver CSI Learning},
  booktitle = {IEEE International Symposium on a World of Wireless, Mobile and Multimedia Networks (WoWMoM)},
  year = {2022},
  pages = {50--59},
  doi = {10.1109/wowmom54355.2022.00027},
  keywords = {evidence}
}

@misc{S2-015,
  author = {Tan, Bo and Sun, Bo},
  title = {Using Wi-Fi Signal as Sensing Medium: Passive Radar, Channel State Information and Followups},
  howpublished = {arXiv (Cornell University)},
  year = {2022},
  doi = {10.48550/arxiv.2201.03005},
  eprint = {2201.03005},
  eprinttype = {arXiv},
  note = {arxiv id taken from the arXiv DOI of the record},
  keywords = {evidence}
}

@misc{S2-016,
  author = {Luo, Xuanhao and Li, Zhizhen and Liu, Yuchen},
  title = {CSI-JEPA: Towards Foundation Representations for Ubiquitous Wi-Fi Sensing with Minimal Supervision},
  howpublished = {arXiv (Cornell University)},
  year = {2026},
  doi = {10.48550/arxiv.2605.14171},
  eprint = {2605.14171},
  eprinttype = {arXiv},
  note = {arxiv id taken from the arXiv DOI of the record},
  keywords = {evidence}
}

@inproceedings{S2-017,
  author = {Sanson, Jessica B. and Shah, Rahul C. and Pinaroc, Maximilian and Frascolla, Valerio},
  title = {Extracting Range-Doppler Information of Moving Targets from Wi-Fi Channel State Information},
  booktitle = {Globecom},
  year = {2025},
  pages = {1421--1426},
  doi = {10.1109/globecom59602.2025.11431712},
  keywords = {evidence}
}

@inproceedings{S2-018,
  author = {Lyons, Niall and Pandey, Ashutosh and Santra, Avik},
  title = {WiSenseNet: A Unified Foundation Model for Diverse Wi-Fi Sensing Tasks Using Channel State Information},
  booktitle = {IEEE International Conference on Acoustics Speech and Signal Processing},
  year = {2025},
  pages = {1--5},
  doi = {10.1109/icassp49660.2025.10890551},
  keywords = {evidence}
}

@article{S2-019,
  author = {Matsuzaki, Takanori and Horiuchi, Kozo and Shiratsuchi, Hiroshi},
  title = {Estimating Operating States of Numerical Control Milling Machines Using Wi-Fi Sensing and Channel State Information},
  journal = {International Journal of Software Innovation},
  year = {2024},
  volume = {12},
  number = {1},
  pages = {1--14},
  doi = {10.4018/ijsi.358456},
  keywords = {evidence}
}

@article{S2-020,
  author = {Tokunaga, Koichi and Xiang, Yang and Nagazawa, Ryuji and Kameoka, Ryohei and Nguyen, Kien Trung and Ma, Jing and Shioda, Shigeo and Sekiya, Hiroo},
  title = {Pre-processing of CSI signal for Wi-Fi sensing-based motion detection},
  journal = {Nonlinear Theory and Its Applications IEICE},
  year = {2025},
  volume = {16},
  number = {3},
  pages = {506--518},
  doi = {10.1587/nolta.16.506},
  keywords = {evidence}
}

@article{S2-021,
  author = {Tonini, Elena and Cigno, Renato Lo and Gringoli, Francesco and Cominelli, Marco},
  title = {Inside the Channel: A Stochastic Analysis of the CSI for Wi-Fi Sensing},
  journal = {IEEE Internet of Things Journal},
  year = {2026},
  volume = {13},
  number = {21},
  pages = {48654--48670},
  doi = {10.1109/jiot.2026.3725869},
  keywords = {evidence}
}

@misc{S2-022,
  author = {Haopeng, Zhang, and Yili, Ren, and Yuan, Haohan and Zhang, Jingzhe and Shen, Yitong},
  title = {Wi-Chat: Large Language Model Powered Wi-Fi Sensing},
  howpublished = {arXiv (Cornell University)},
  year = {2025},
  doi = {10.48550/arxiv.2502.12421},
  eprint = {2502.12421},
  eprinttype = {arXiv},
  note = {arxiv id taken from the arXiv DOI of the record},
  keywords = {evidence}
}

@inproceedings{S2-023,
  author = {Sothyrajah, Prarththanan and Ravichandran, Ragavan and Gunasekaran, Dilagshan and Neminathan, Nerththiga and Días, Dileeka and Gayan, Samiru},
  title = {Wi-Con: Wi-Fi Channel State Information for Sensing in Confined Environments},
  booktitle = {IEEE Region 10 Conference (TENCON)},
  year = {2024},
  pages = {1006--1009},
  doi = {10.1109/tencon61640.2024.10903007},
  keywords = {evidence}
}

@article{S2-024,
  author = {Yu, Jianyuan and Wang, Pu and Koike–Akino, Toshiaki and Wang, Ye and Orlik, Philip V. and Buehrer, Richard Michael},
  title = {Multi-Band Wi-Fi Sensing With Matched Feature Granularity},
  journal = {IEEE Internet of Things Journal},
  year = {2022},
  volume = {9},
  number = {23},
  pages = {23810--23825},
  doi = {10.1109/jiot.2022.3190826},
  keywords = {evidence}
}

@misc{S2-025,
  author = {Suzuki, Toshinori and Ogura, Shin-ichiro and Morishima, Yu and Matsuura, Hiroshi},
  title = {CSI Phase Averaging for High-Sensitivity Wi-Fi Sensing in Low-Multipath Environments},
  howpublished = {arXiv (Cornell University)},
  year = {2026},
  doi = {10.48550/arxiv.2606.07347},
  eprint = {2606.07347},
  eprinttype = {arXiv},
  note = {arxiv id taken from the arXiv DOI of the record},
  keywords = {evidence}
}

@misc{S2-028,
  author = {Chaudhari, Saurav and Pise, K. G. and Fukate, Dinesh and Gawande, Shantanu P.},
  title = {Room-Level Occupancy Estimation via Wi-Fi Channel State Information on ESP32 Nodes: A Multi-Zone Experimental Study with Formal CSI–Occupancy Modeling},
  howpublished = {Preprints.org},
  year = {2026},
  doi = {10.20944/preprints202601.2295.v1},
  keywords = {evidence}
}

@misc{S2-029,
  author = {Chaudhari, Saurav and Pise, K. G. and Fukate, Dinesh and Gawande, Shantanu P.},
  title = {Joint Contactless Temperature, Humidity, and Occupancy Sensing via Wi-Fi Channel State Information on ESP32 Nodes},
  howpublished = {Research Square},
  year = {2026},
  doi = {10.21203/rs.3.rs-8690669/v1},
  keywords = {evidence}
}

@inproceedings{S2-030,
  author = {Rathi, Snehal R. and Kumar, Ashish and Sharma, Aryaa and Khantwal, Baladitya and Jha, Aryan},
  title = {RF-Based Human Activity Recognition Using Wi-Fi Channel State Information (CSI)},
  booktitle = {International Conference on Computing, Communication and Green Engineering (CCGE)},
  year = {2026},
  pages = {1--5},
  doi = {10.1109/ccge67142.2026.11581578},
  keywords = {evidence}
}

@article{S2-031,
  author = {Xiao, Ying and Li, Lin and Zheng, Haiyong},
  title = {Learning Motion-Induced Channel Dynamics with Multiresolution Multiplex Graphs for Wi-Fi CSI-Based Human Activity Sensing},
  journal = {Sensors},
  year = {2026},
  volume = {26},
  number = {18},
  pages = {5961},
  doi = {10.3390/s26185961},
  keywords = {evidence}
}

@inproceedings{S2-032,
  author = {Tias, Tahsin Azad and Asaduzzaman, Asaduzzaman},
  title = {Wi-Fi CSI-based Vibration Sensing for Industrial Fault Detection},
  year = {2024},
  pages = {115--119},
  doi = {10.1109/icict64387.2024.10839707},
  note = {venue not retrieved},
  keywords = {evidence}
}

@article{S2-033,
  author = {Koo, Minseok and Park, Jaesung},
  title = {Dual-Axis Transformer-GNN Framework for Touchless Finger Location Sensing by Using Wi-Fi Channel State Information},
  journal = {Electronics},
  year = {2026},
  volume = {15},
  number = {3},
  pages = {565},
  doi = {10.3390/electronics15030565},
  keywords = {evidence}
}

@misc{S2-034,
  author = {Chaudhari, Saurav and Pise, K. G. and Fukate, Dinesh and Gawande, Shantanu P.},
  title = {Contactless Indoor Temperature Sensing via Wi-Fi Channel State Information: A Machine Learning Approach with Real-Time ESP32 Deployment},
  howpublished = {Research Square},
  year = {2026},
  doi = {10.21203/rs.3.rs-8690571/v1},
  keywords = {evidence}
}

@misc{S2-035,
  author = {Gayake, Samarth},
  title = {An Artificial Intelligence-Driven Framework for Real-Time CHPD Using Wi-Fi Channel State Information},
  howpublished = {Research Square},
  year = {2026},
  doi = {10.21203/rs.3.rs-11269658/v1},
  keywords = {evidence}
}

@article{S2-036,
  author = {Guo, Runhao and Li, Heng and Han, Dongliang and Liu, Runze},
  title = {Feasibility Analysis of Using Channel State Information (CSI) Acquired from Wi-Fi Routers for Construction Worker Fall Detection},
  journal = {International Journal of Environmental Research and Public Health},
  year = {2023},
  volume = {20},
  number = {6},
  pages = {4998},
  doi = {10.3390/ijerph20064998},
  keywords = {evidence}
}

@inproceedings{S2-037,
  author = {Tonini, Elena and Cigno, Renato Lo},
  title = {Leveraging Mutual Information in Stochastic CSI Analysis for Wi-Fi Sensing},
  booktitle = {Annual Conference on Wireless On-demand Network Systems and Services (WONS)},
  year = {2026},
  pages = {97--104},
  doi = {10.23919/wons68803.2026.11501829},
  keywords = {evidence}
}

@inproceedings{S2-039,
  author = {Keerativoranan, Nopphon and Saito, Kentaro and Takada, Jun‐ichi},
  title = {Validation of Propagation Delay on The Development of Wi-Fi CSI Based Channel Sounder for Passive Motion Sensing},
  booktitle = {European Conference on Antennas and Propagation},
  year = {2022},
  pages = {1--5},
  doi = {10.23919/eucap53622.2022.9769508},
  keywords = {evidence}
}

@article{S2-040,
  author = {Zhao, Zhihao and Chen, Y. Z. and Chen, Chao and Ahmad, Nur Syazreen},
  title = {Physics-Informed Wi-Fi Channel State Information Sensing for Device-Free Human Activity Recognition: A Survey},
  journal = {IEEE Access},
  year = {2026},
  volume = {14},
  pages = {146810--146829},
  doi = {10.1109/access.2026.3736191},
  keywords = {evidence}
}

@article{S2-041,
  author = {Aman, Nakib and Dutta, Durjoy Kumar and Wadud, Abdul Wadud and Ahmad, Al Arian},
  title = {CSI-GaitCov: A Wi-Fi channel state information dataset for gait-based person identification across walking-direction and backpack-carrying covariates},
  journal = {Data in Brief},
  year = {2026},
  volume = {69},
  pages = {113303},
  doi = {10.1016/j.dib.2026.113303},
  keywords = {evidence}
}

@misc{S2-044,
  author = {Radwan, Ahmed Y. and Yildirim, Mustafa and Hasanzadeh, Navid and Tabassum, Hina and Valaee, Shahrokh},
  title = {A Tutorial-cum-Survey on Self-Supervised Learning for Wi-Fi Sensing: Trends, Challenges, and Outlook},
  year = {2025},
  doi = {10.1109/COMST.2025.3586212},
  eprint = {2506.12052},
  eprinttype = {arXiv},
  note = {venue not retrieved},
  keywords = {evidence}
}

@misc{S2-046,
  author = {Xu, Ke and Zheng, Zhiyong and Zhu, Hongyuan and Wang, Lei and Wang, Jiangtao},
  title = {ARC-Fi: Exploiting Antenna Spatial Diversity for Label-Efficient Domain Generalization in Wi-Fi Sensing},
  year = {2023},
  eprint = {2310.06328},
  eprinttype = {arXiv},
  note = {venue not retrieved},
  keywords = {evidence}
}

@misc{S2-047,
  author = {Chen, Yunwang and Kang, Yaozhong and Zhao, Ziqi and Hong, Yue and Meng, Lingxiao and Meng, Max Q. -H.},
  title = {Collaborative Fall Detection and Response using Wi-Fi Sensing and Mobile Companion Robot},
  year = {2024},
  eprint = {2407.12537},
  eprinttype = {arXiv},
  note = {venue not retrieved},
  keywords = {evidence}
}

@misc{S2-048,
  author = {Hasanzadeh, Navid and Valaee, Shahrokh},
  title = {DoRF++: Spherical Representation Learning over Doppler Radiance Fields for Robust Wi-Fi Sensing},
  year = {2026},
  eprint = {2608.08381},
  eprinttype = {arXiv},
  note = {venue not retrieved},
  keywords = {evidence}
}

@misc{S2-049,
  author = {Li, Xin and Hu, Jingzhi and Luo, Jun},
  title = {Efficient Beamforming Feedback Information-Based Wi-Fi Sensing by Feature Selection},
  year = {2024},
  doi = {10.1109/LWC.2024.3410383},
  eprint = {2406.05671},
  eprinttype = {arXiv},
  note = {venue not retrieved},
  keywords = {evidence}
}

@misc{S2-050,
  author = {Yang, Chunchun and Cao, Yang and Chen, Zhitang},
  title = {WiMoT: Replay-Free Continual Wi-Fi Sensing via Moment Transport},
  year = {2026},
  eprint = {2610.32660},
  eprinttype = {arXiv},
  note = {venue not retrieved},
  keywords = {evidence}
}

@misc{S2-051,
  author = {Dong, Gaofeng and Yang, Kang and Srivastava, Mani},
  title = {FuseFi: Combining Irregularly Sampled CSI from Diverse Communication Packets and Frequency Bands for Wi-Fi Sensing},
  howpublished = {IEEE Internet of Things Journal, 2026},
  year = {2025},
  doi = {10.1109/JIOT.2026.3731514},
  eprint = {2512.22143},
  eprinttype = {arXiv},
  note = {venue from arXiv journal\_ref},
  keywords = {evidence}
}

@misc{S2-052,
  author = {Baydemir, Kaan and Baghaee, Sajjad and Ulusoy, Ilkay},
  title = {VesperCSI: A High-Performance and Extensible CSI Acquisition Framework for Edge Wi-Fi Sensing},
  year = {2026},
  eprint = {2610.22581},
  eprinttype = {arXiv},
  note = {venue not retrieved},
  keywords = {evidence}
}

@misc{S2-053,
  author = {Yin, Guolin and Zhang, Junqing and Shen, Guanxiong and Chen, Yingying},
  title = {FewSense, Towards a Scalable and Cross-Domain Wi-Fi Sensing System Using Few-Shot Learning},
  year = {2022},
  eprint = {2203.02014},
  eprinttype = {arXiv},
  note = {venue not retrieved},
  keywords = {evidence}
}

@misc{S2-054,
  author = {Nguyen, Phuc H. and Gian, Toan and Do, Cuong D. and Chatzinotas, Symeon and Nguyen, Van-Dinh},
  title = {TinySense+: Entropy-Aware CSI Compression for Scalable and Adaptive Wi-Fi Sensing},
  year = {2026},
  eprint = {2601.15838},
  eprinttype = {arXiv},
  note = {venue not retrieved},
  keywords = {evidence}
}

@misc{S2-055,
  author = {Euchner, Florian and Kellner, David and Stephan, Phillip and Brink, Stephan ten},
  title = {Passive Channel Charting: Locating Passive Targets using Wi-Fi Channel State Information},
  year = {2025},
  eprint = {2504.09924},
  eprinttype = {arXiv},
  note = {venue not retrieved},
  keywords = {evidence}
}

@misc{S2-057,
  author = {Portner, Fabian and Gringoli, Francesco and Hollick, Matthias and Asadi, Arash},
  title = {Same Signal, Different Story: Demystifying Receiver Effects in Wi-Fi Channel State Information},
  howpublished = {in IEEE Internet of Things Journal, vol. 13, no. 10, pp. 20963-20977, 15 May, 2026},
  year = {2026},
  doi = {10.1109/JIOT.2026.3667804},
  eprint = {2605.26836},
  eprinttype = {arXiv},
  note = {venue from arXiv journal\_ref},
  keywords = {evidence}
}

@misc{S2-058,
  author = {Zandi, Rojin and Behzad, Kian and Motamedi, Elaheh and Salehinejad, Hojjat and Siami, Milad},
  title = {Enhancing Robotic Arm Activity Recognition with Vision Transformers and Wavelet-Transformed Channel State Information},
  year = {2024},
  eprint = {2407.06154},
  eprinttype = {arXiv},
  note = {venue not retrieved},
  keywords = {evidence}
}

@misc{S2-059,
  author = {Kocheta, Pranay and Bhatia, Nayan Sanjay and Obraczka, Katia},
  title = {PulseFi: A Low Cost Robust Machine Learning System for Accurate Cardiopulmonary and Apnea Monitoring Using Channel State Information},
  howpublished = {2025 21st International Conference on Distributed Computing in Smart Systems and the Internet of Things (DCOSS-IoT), Lucca, Italy, 2025, pp. 226-230},
  year = {2025},
  doi = {10.1109/DCOSS-IoT65416.2025.00037},
  eprint = {2510.24744},
  eprinttype = {arXiv},
  note = {venue from arXiv journal\_ref},
  keywords = {evidence}
}

@article{S2-060,
  author = {He, Zhengran and Yin, Yue and Bouazizi, Mondher and Ohtsuki, Tomoaki and Niyato, Dusit and Gui, Guan},
  title = {Neural Approaches to Wi-Fi CSI-Based Human Activity Recognition: Architectures and Generalization},
  journal = {IEEE Transactions on Cognitive Communications and Networking},
  year = {2026},
  volume = {12},
  pages = {7186--7200},
  doi = {10.1109/tccn.2026.3683215},
  note = {title variant; records.tsv: Neural Approaches to Wi-Fi CSI-Based Human Activity Recognition; title search accepted, title agreement 0.78},
  keywords = {evidence}
}

@article{S2-062,
  author = {Sai, Siva and Sharma, Devansh and Shall Peelam, Mritunjay and Chamola, Vinay and Guizani, Mohsen and Niyato, Dusit},
  title = {Machine Learning Techniques for Wi-Fi CSI-Based Recognition and Sensing: A Comprehensive Review},
  journal = {IEEE Internet of Things Journal},
  year = {2026},
  volume = {13},
  number = {10},
  pages = {20190--20214},
  doi = {10.1109/jiot.2026.3657341},
  note = {title variant; records.tsv: Machine Learning Techniques for Wi-Fi CSI-based Recognition and Sensing: A Review; title search accepted, title agreement 0.91},
  keywords = {evidence}
}

@article{S2-065,
  author = {Meneghello, Francesca and Chen, Cheng and Cordeiro, Carlos and Restuccia, Francesco},
  title = {Toward Integrated Sensing and Communications in IEEE 802.11bf Wi-Fi Networks},
  journal = {IEEE Communications Magazine},
  year = {2023},
  volume = {61},
  number = {7},
  pages = {128--133},
  doi = {10.1109/mcom.001.2200806},
  note = {title search accepted, title agreement 1.00},
  keywords = {evidence}
}

@article{S2-066,
  author = {Chen, Zhe and Hu, Chao and Zheng, Tianyue and Cao, Hangcheng and Yang, Yanbing and Chu, Yen and Jiang, Hongbo and Luo, Jun},
  title = {ISAC-Fi: Enabling Full-Fledged Monostatic Sensing Over Wi-Fi Communication},
  journal = {IEEE Journal of Selected Areas in Sensors},
  year = {2024},
  volume = {1},
  pages = {139--153},
  doi = {10.1109/jsas.2024.3443248},
  note = {title variant; records.tsv: ISAC-Fi: Full-Fledged Monostatic Sensing Over Wi-Fi Communication; title search accepted, title agreement 0.93},
  keywords = {evidence}
}

@inproceedings{S2-067,
  author = {Hayajneh, Ali M. and Aldalahmeh, Sami and Zaidi, Syed Ali R. and McLernon, Des and Obeidollah, Haitham and Alsakarnah, Rashed},
  title = {Channel State Information based Device Free Wireless Sensing for IoT Devices Employing TinyML},
  booktitle = {2022 4th IEEE Middle East and North Africa COMMunications Conference (MENACOMM)},
  year = {2022},
  pages = {215--222},
  doi = {10.1109/menacomm57252.2022.9998267},
  note = {title variant; records.tsv: CSI based Device Free Wireless Sensing for IoT Devices Employing TinyML; title search accepted, title agreement 0.86},
  keywords = {evidence}
}

@article{S2-071,
  author = {Zhu, Hai and Dong, Enlai and Xu, Mengmeng and Lv, Hongxiang and Wu, Fei},
  title = {Commodity Wi-Fi-Based Wireless Sensing Advancements over the Past Five Years},
  journal = {Sensors},
  year = {2024},
  volume = {24},
  number = {22},
  pages = {7195},
  doi = {10.3390/s24227195},
  note = {title search accepted, title agreement 1.00},
  keywords = {evidence}
}

@article{S2-073,
  author = {Armenta-Garcia, Jesus A. and Gonzalez-Navarro, Felix F. and Caro-Gutierrez, Jesus and Garcia-Reyes, Conrado I.},
  title = {Tools and Methods for Achieving Wi-Fi Sensing in Embedded Devices},
  journal = {Sensors},
  year = {2025},
  volume = {25},
  number = {19},
  pages = {6220},
  doi = {10.3390/s25196220},
  note = {title search accepted, title agreement 1.00},
  keywords = {evidence}
}

@article{S2-074,
  author = {Koo, Rod and Liang, Xihao and Mishra, Deepak and Seneviratne, Aruna},
  title = {A Survey on Green Wireless Sensing: Energy-Efficient Sensing via WiFi CSI and Lightweight Learning},
  journal = {Energies},
  year = {2026},
  volume = {19},
  number = {2},
  pages = {573},
  doi = {10.3390/en19020573},
  note = {title variant; records.tsv: A Survey on Green Wireless Sensing: WiFi CSI and Lightweight Learning; year conflict: records.tsv 2025 vs record 2026; title search accepted, title agreement 0.82},
  keywords = {evidence}
}

@article{S2-075,
  author = {Zhou, Hongjian and Zhang, Yongwei and Temiz, Murat},
  title = {High-Resolution Indoor Sensing Using Channel State Information of WiFi Networks},
  journal = {Electronics},
  year = {2023},
  volume = {12},
  number = {18},
  pages = {3931},
  doi = {10.3390/electronics12183931},
  note = {title search accepted, title agreement 1.00},
  keywords = {evidence}
}

@article{S2-076,
  author = {Quy, Thai Duy and Lin, Chih-Yang and Shih, Timothy K.},
  title = {Enhanced Human Activity Recognition Using Wi-Fi Sensing: Leveraging Phase and Amplitude with Attention Mechanisms},
  journal = {Sensors},
  year = {2025},
  volume = {25},
  number = {4},
  pages = {1038},
  doi = {10.3390/s25041038},
  note = {title variant; records.tsv: Enhanced Human Activity Recognition Using Wi-Fi Sensing: Phase and Amplitude with Attention; year conflict: records.tsv 2024 vs record 2025; title search accepted, title agreement 0.89},
  keywords = {evidence}
}

@article{S2-077,
  author = {Zhu, Zixuan and Liu, Wei and Zhang, Hao and Lu, Jinhu},
  title = {Leveraging Off-the-Shelf WiFi for Contactless Activity Monitoring},
  journal = {Electronics},
  year = {2024},
  volume = {13},
  number = {17},
  pages = {3351},
  doi = {10.3390/electronics13173351},
  note = {title search accepted, title agreement 1.00},
  keywords = {evidence}
}

@article{S2-079,
  author = {Wang, Zhengjie and Li, Jianhang and Wang, Wenchao and Dong, Zhaolei and Zhang, Qingwei and Guo, Yinjing},
  title = {Review of few-shot learning application in CSI human sensing},
  journal = {Artificial Intelligence Review},
  year = {2024},
  volume = {57},
  number = {8},
  doi = {10.1007/s10462-024-10812-4},
  note = {title search accepted, title agreement 1.00},
  keywords = {evidence}
}

@article{S2-085,
  author = {Yang, Xiaolong and Cheng, Jinglong and Tang, Xinxing and Xie, Liangbo},
  title = {CSI-based human behavior segmentation and recognition using commodity Wi-Fi},
  journal = {EURASIP Journal on Wireless Communications and Networking},
  year = {2023},
  volume = {2023},
  number = {1},
  doi = {10.1186/s13638-023-02252-5},
  note = {title search accepted, title agreement 1.00},
  keywords = {evidence}
}

@article{S2-091,
  author = {Roopak, Monika and Ran, Yachao and Chen, Xiaotian and Tian, Gui Yun and Parkinson, Simon},
  title = {Channel state information based physical layer authentication for Wi‐Fi sensing systems using deep learning in Internet of things networks},
  journal = {IET Wireless Sensor Systems},
  year = {2024},
  volume = {14},
  number = {6},
  pages = {441--450},
  doi = {10.1049/wss2.12093},
  note = {title variant; records.tsv: CSI based physical layer authentication for Wi-Fi sensing systems using deep learning; title search accepted, title agreement 0.76},
  keywords = {evidence}
}

@article{S2-095,
  author = {Wang, Qian and Yao, Qingguo and Li, Yuli and Zhang, Yansong and Xu, Cuicui},
  title = {PLAP: CSI-Based Passive Localization with Amplitude and Phase Information Using CNN and BGRU},
  journal = {Mobile Information Systems},
  year = {2023},
  volume = {2023},
  pages = {1--15},
  doi = {10.1155/2023/1684490},
  note = {title variant; records.tsv: CSI-Based Passive Localization with Amplitude and Phase Information; title search accepted, title agreement 0.86},
  keywords = {evidence}
}

@article{S2-097,
  author = {Di Seglio, Marco and Filippini, Francesca and Bongioanni, Carlo and Colone, Fabiola},
  title = {Comparing reference‐free WiFi radar sensing approaches for monitoring people and drones},
  journal = {IET Radar, Sonar \& Navigation},
  year = {2024},
  volume = {18},
  number = {1},
  pages = {107--124},
  doi = {10.1049/rsn2.12506},
  note = {title search accepted, title agreement 1.00},
  keywords = {evidence}
}

@article{S2-098,
  author = {Chen, Chen and Zhou, Gang and Lin, Youfang},
  title = {Cross-Domain WiFi Sensing with Channel State Information: A Survey},
  journal = {ACM Computing Surveys},
  year = {2023},
  volume = {55},
  number = {11},
  pages = {1--37},
  doi = {10.1145/3570325},
  note = {title search accepted, title agreement 1.00},
  keywords = {evidence}
}

@article{S2-100,
  author = {Ratnam, Vishnu V. and Chen, Hao and Chang, Hao-Hsuan and Sehgal, Abhishek and Zhang, Jianzhong},
  title = {Optimal Preprocessing of WiFi CSI for Sensing Applications},
  journal = {IEEE Transactions on Wireless Communications},
  year = {2024},
  volume = {23},
  number = {9},
  pages = {10820--10833},
  doi = {10.1109/twc.2024.3376332},
  note = {title search accepted, title agreement 1.00},
  keywords = {evidence}
}

@inproceedings{S2-102,
  author = {Sh. Ahmad, Omar and Younis, Sedki},
  title = {A Review of Recent Advances in Channel State Information Based Multi-User Sensing Using Deep Learning},
  booktitle = {Proceedings of the 2026 2nd International Conference on Computing and Emerging Sciences},
  year = {2026},
  pages = {175--180},
  doi = {10.1145/3797491.3797531},
  note = {title variant; records.tsv: A Review of Recent Advances in CSI Based Multi-User Sensing Using Deep Learning; title search accepted, title agreement 0.87},
  keywords = {evidence}
}

@article{S2-103,
  author = {Du, Rui and Hua, Haocheng and Xie, Hailiang and Song, Xianxin and Lyu, Zhonghao and Hu, Mengshi and Narengerile and Xin, Yan and McCann, Stephen and Montemurro, Michael and Han, Tony Xiao and Xu, Jie},
  title = {An Overview on IEEE 802.11bf: WLAN Sensing},
  journal = {IEEE Communications Surveys \& Tutorials},
  year = {2025},
  volume = {27},
  number = {1},
  pages = {184--217},
  doi = {10.1109/comst.2024.3408899},
  note = {title search accepted, title agreement 1.00; author name(s) given as a single token, no given/family split in record: Narengerile},
  keywords = {evidence}
}

@article{S2-164,
  author = {Diadiuk, M. and Pavlenko, V V},
  title = {DESIGN AND EXPERIMENTAL EVALUATION OF CSI AND RSSI-BASED INDOOR WI-FI RANGING ON ESP32-S3},
  journal = {Information and communication technologies electronic engineering},
  year = {2026},
  volume = {6},
  number = {1},
  pages = {86--100},
  doi = {10.23939/ictee2026.01.086},
  keywords = {evidence}
}

@article{S2-165,
  author = {Monteiro, Marcos Eduardo Pivaro and Acqua, Thiago Luciano Dall and Santos, Douglas De Oliveira and Frutos, Estefani and Souza, Cleber Brantl De and Silva, Alisson Siqueira},
  title = {Classroom-HAR: A Study on Generalization in Wi-Fi CSI Sensing Using Deep Learning},
  journal = {IEEE Access},
  year = {2026},
  volume = {14},
  pages = {74736--74750},
  doi = {10.1109/access.2026.3693596},
  keywords = {evidence}
}

@inproceedings{S2-166,
  author = {Tonini, Elena and Cigno, Renato Lo and Viterbo, Emanuele},
  title = {Delay-Doppler Domain Feature Extraction for Explainable Wi-Fi Activity Recognition via SVM},
  booktitle = {Mediterranean Artificial Intelligence and Networking Conference (MAIN)},
  year = {2026},
  pages = {1--9},
  doi = {10.1109/main71116.2026.11622374},
  keywords = {evidence}
}

@misc{S2-167,
  author = {Bayik, Kemal and Ajayi, Olayinka and Roggen, Daniel and Birch, Philip M.},
  title = {From User Recognition to Activity Counting: An Identity-Agnostic Approach to Multi-User WiFi Sensing},
  howpublished = {arXiv (Cornell University)},
  year = {2026},
  doi = {10.48550/arxiv.2604.16572},
  eprint = {2604.16572},
  eprinttype = {arXiv},
  note = {arxiv id taken from the arXiv DOI of the record},
  keywords = {evidence}
}

@misc{S2-168,
  author = {Yin, Zhaorui and Brambilla, Mattia and Nicoli, Monica},
  title = {Human Walking Sensing and Pose Estimation in the 6 GHz Band Using Amplitude and Phase CSI},
  howpublished = {arXiv (Cornell University)},
  year = {2026},
  doi = {10.48550/arxiv.2606.10048},
  eprint = {2606.10048},
  eprinttype = {arXiv},
  note = {arxiv id taken from the arXiv DOI of the record},
  keywords = {evidence}
}

@article{S2-169,
  author = {Elkelany, Amany and Ross, Robert and McKeever, Susan},
  title = {Unsupervised discriminative feature alignment for domain adaptation in WiFi-based human activity recognition},
  journal = {Journal of Ambient Intelligence and Smart Environments},
  year = {2026},
  doi = {10.1177/18761364261470009},
  keywords = {evidence}
}

@misc{S2-171,
  author = {Pavlenko, V V},
  title = {Airtime- and QoS-Penalty-Aware Measurement Coordination in Multi-Router Wi-Fi Sensing Networks},
  howpublished = {Research Square},
  year = {2026},
  doi = {10.21203/rs.3.rs-10243613/v1},
  keywords = {evidence}
}

@misc{S2-172,
  author = {Pavlenko, V V},
  title = {Commodity Wi-Fi Sensing for Managed Multi-Access-Point WLANs: A Scopus-Based Systematic Evidence Map and Deployment Synthesis},
  howpublished = {Research Square},
  year = {2026},
  doi = {10.21203/rs.3.rs-9581516/v2},
  keywords = {evidence}
}

@article{S2-173,
  author = {Lin, Xinying and Mao, Zhengji},
  title = {Federated Learning Multi-sensor Data Fusion for Privacy-preserving and Wi-Fi Spoofing Detection in Sensor Networks},
  journal = {Sensors and Materials},
  year = {2026},
  volume = {38},
  number = {8},
  pages = {4621},
  doi = {10.18494/sam6415},
  keywords = {evidence}
}

@inproceedings{S2-174,
  author = {Guarino, Idio and Nascita, Alfredo and Ciuonzo, Domenico and Carra, Damiano and Pescapè, Antonio},
  title = {XAI2CSI: Interpreting CSI with eXplainable AI for Human Activity Recognition},
  booktitle = {IEEE International Conference on Wireless and Mobile Computing, Networking and Communications (WiMob)},
  year = {2026},
  pages = {1--6},
  doi = {10.1109/wimob70978.2026.11778038},
  keywords = {evidence}
}

@article{S2-177,
  author = {Mehrdad, Saeid and Mohammed, Alamin and Striegel, Aaron},
  title = {LeafSense: Leveraging Wi-Fi Signals for Monitoring Seasonal Changes},
  journal = {Sensors},
  year = {2026},
  volume = {26},
  number = {21},
  pages = {6674},
  doi = {10.3390/s26216674},
  keywords = {evidence}
}

@misc{S2-178,
  author = {Yin, Zhaorui and Morri, Pietro and Brambilla, Mattia and Nicoli, Monica},
  title = {5G Sensing for Human Pose Estimation with PRS-based CSI: An Experimental Demonstration},
  howpublished = {arXiv (Cornell University)},
  year = {2026},
  doi = {10.48550/arxiv.2610.37435},
  eprint = {2610.37435},
  eprinttype = {arXiv},
  note = {arxiv id taken from the arXiv DOI of the record},
  keywords = {evidence}
}

@misc{S2-179,
  author = {Babu, Jarapala Ramesh},
  title = {Cross-Environment WiFi CSI Gesture Recognition Using a Domain-Generalized Multi-Scale Attention Residual Network with Robust Feature Learning},
  howpublished = {Research Square},
  year = {2026},
  doi = {10.21203/rs.3.rs-11571996/v1},
  keywords = {evidence}
}

@article{S2-197,
  author = {Han, Zijun and Lu, Zhaoming and Wen, Xiangming and Zheng, Wei and Zhao, Jingbo and Guo, Lingchao},
  title = {CentiTrack: Toward Centimeter-Level Passive Gesture Tracking With Commodity WiFi},
  journal = {IEEE Internet of Things Journal},
  year = {2023},
  volume = {10},
  number = {14},
  pages = {13012--13027},
  doi = {10.1109/jiot.2023.3256520},
  keywords = {evidence}
}

@article{S2-212,
  author = {Yang, Jianfei and Chen, Xinyan and Zou, Han and Wang, Dazhuo and Xu, Qianwen and Xie, Lihua},
  title = {EfficientFi: Toward Large-Scale Lightweight WiFi Sensing via CSI Compression},
  journal = {IEEE Internet of Things Journal},
  year = {2022},
  volume = {9},
  number = {15},
  pages = {13086--13095},
  doi = {10.1109/jiot.2021.3139958},
  keywords = {evidence}
}

@article{S2-214,
  author = {Wang, Dazhuo and Yang, Jianfei and Cui, Wei and Xie, Lihua and Sun, Sumei},
  title = {CAUTION: A Robust WiFi-Based Human Authentication System via Few-Shot Open-Set Recognition},
  journal = {IEEE Internet of Things Journal},
  year = {2022},
  volume = {9},
  number = {18},
  pages = {17323--17333},
  doi = {10.1109/jiot.2022.3156099},
  keywords = {evidence}
}

@inproceedings{S2-215,
  author = {Storrer, Laurent and Yildirim, Hasan Can and Louveaux, Jérôme and Doncker, Philippe De and Pollin, Sofie and Horlin, François},
  title = {Impact of Inter-body Scattering on People Counting with Wi-Fi Sensing},
  booktitle = {IEEE International Symposium on Joint Communications \& Sensing (JC\&S)},
  year = {2022},
  pages = {1--6},
  doi = {10.1109/jcs54387.2022.9743514},
  keywords = {evidence}
}

@inproceedings{S2-216,
  author = {Salehinejad, Hojjat and Valaee, Shahrokh},
  title = {LiteHAR: Lightweight Human Activity Recognition from WIFI Signals with Random Convolution Kernels},
  booktitle = {IEEE International Conference on Acoustics Speech and Signal Processing},
  year = {2022},
  pages = {4068--4072},
  doi = {10.1109/icassp43922.2022.9746803},
  keywords = {evidence}
}

@article{S2-217,
  author = {Gu, Yu and Zhang, Xiang and Wang, Yantong and Wang, Meng and Yan, Huan and Ji, Yusheng and Liu, Zhi and Li, Jianhua and Dong, Mianxiong},
  title = {WiGRUNT: WiFi-Enabled Gesture Recognition Using Dual-Attention Network},
  journal = {IEEE Transactions on Human-Machine Systems},
  year = {2022},
  volume = {52},
  number = {4},
  pages = {736--746},
  doi = {10.1109/thms.2022.3163189},
  keywords = {evidence}
}

@article{S2-219,
  author = {Meneghello, Francesca and Garlisi, Domenico and Fabbro, Nicolò Dal and Tinnirello, Ilenia and Rossi, Michele},
  title = {SHARP: Environment and Person Independent Activity Recognition With Commodity IEEE 802.11 Access Points},
  journal = {IEEE Transactions on Mobile Computing},
  year = {2022},
  volume = {22},
  number = {10},
  pages = {6160--6175},
  doi = {10.1109/tmc.2022.3185681},
  keywords = {evidence}
}

@article{S2-221,
  author = {Hernandez, Steven M. and Bulut, Eyuphan},
  title = {WiFi Sensing on the Edge: Signal Processing Techniques and Challenges for Real-World Systems},
  journal = {IEEE Communications Surveys \& Tutorials},
  year = {2022},
  volume = {25},
  number = {1},
  pages = {46--76},
  doi = {10.1109/comst.2022.3209144},
  keywords = {evidence}
}

@article{S2-222,
  author = {Xu, Ke Hu and Wang, Jiangtao and Zhang, Le and Zhu, Hongyuan and Zheng, Dingchang},
  title = {Dual-Stream Contrastive Learning for Channel State Information Based Human Activity Recognition},
  journal = {IEEE Journal of Biomedical and Health Informatics},
  year = {2022},
  volume = {27},
  number = {1},
  pages = {329--338},
  doi = {10.1109/jbhi.2022.3219640},
  keywords = {evidence}
}

@article{S2-244,
  author = {Li, Han and Yang, Qinghua and Wang, C. and Yuan, Zhipeng and Wang, Xiaolei},
  title = {A Deep Learning-Enhanced CSI-Based System for High-Precision Indoor Positioning},
  journal = {IEEE Transactions on Instrumentation and Measurement},
  year = {2025},
  volume = {74},
  pages = {1--14},
  doi = {10.1109/tim.2025.3636629},
  keywords = {evidence}
}

@article{S2-245,
  author = {Liu, Yinong and Si, Haonan and Boateng, Gordon Owusu and Guo, Xiansheng and Qian, Bocheng and Ansari, Nirwan},
  title = {A Self-Supervised Masked Autoencoder Leveraging Temporal-Frequency Representation for CSI Localization},
  journal = {IEEE Transactions on Network Science and Engineering},
  year = {2026},
  volume = {13},
  pages = {7265--7282},
  doi = {10.1109/tnse.2026.3667788},
  keywords = {evidence}
}

@inproceedings{S2-247,
  author = {Hasanzadeh, Navid and Valaee, Shahrokh},
  title = {Dorf: Doppler Radiance Fields for Robust Human Activity Recognition Using WI-FI},
  booktitle = {IEEE International Workshop on Computational Advances in Multi-Sensor Adaptive Processing},
  year = {2025},
  pages = {156--160},
  doi = {10.1109/camsap66162.2025.11423973},
  keywords = {evidence}
}

@article{S2-248,
  author = {Radwan, Ahmed Y. and Tabassum, Hina},
  title = {MU-SHOT-Fi: Self-Supervised Multiuser Wi-Fi Sensing With Source-Free Unsupervised Domain Adaptation},
  journal = {IEEE Internet of Things Journal},
  year = {2026},
  volume = {13},
  number = {14},
  pages = {31361--31376},
  doi = {10.1109/jiot.2026.3686090},
  keywords = {evidence}
}

@article{S2-249,
  author = {Liu, Gang and Hao, Yanling and Zou, Yixuan},
  title = {CIG-MAE: Cross-Modal Information-Guided Masked Autoencoder for Self-Supervised Wi-Fi Sensing},
  journal = {IEEE Internet of Things Journal},
  year = {2026},
  volume = {13},
  number = {16},
  pages = {35614--35624},
  doi = {10.1109/jiot.2026.3696504},
  keywords = {evidence}
}

@inproceedings{S2-250,
  author = {Hasanzadeh, Navid and Valaee, Shahrokh},
  title = {Doppler Radiance Field-Guided Antenna Selection for Improved Generalization in Multi-Antenna Wi-Fi-Based Human Activity Recognition},
  booktitle = {IEEE International Conference on Acoustics Speech and Signal Processing},
  year = {2026},
  pages = {20696--20700},
  doi = {10.1109/icassp55912.2026.11462336},
  keywords = {evidence}
}

@article{S2-251,
  author = {Custance, Oliver and Khan, Saad and Parkinson, Simon and Sheng, Quan Z.},
  title = {Parameter-Efficient Domain Adaptation for CSI Crowd-Counting via Self-Supervised Learning With Adapter Modules},
  journal = {IEEE Internet of Things Journal},
  year = {2026},
  volume = {13},
  number = {22},
  pages = {53258--53280},
  doi = {10.1109/jiot.2026.3728259},
  keywords = {evidence}
}

@inproceedings{S2-252,
  author = {Yang, Chenglong and Zhang, Mengjie and Tian, Hongxin and Gao, Fei and Song, Bin},
  title = {WiFi-MoE: Noise-Adaptive Mixture-of-Experts for Robust WiFi-Based Human Activity Recognition},
  booktitle = {International Conference on Ubiquitous Communication (Ucom)},
  year = {2025},
  pages = {1--6},
  doi = {10.1109/ucom67224.2025.11336877},
  keywords = {evidence}
}

@inproceedings{S2-253,
  author = {Sun, Yujie and Wang, Xuyu and Cao, Guanqun and Mao, Shiwen},
  title = {Uncertainty Aware and Scalable Wi-Fi CSI Sensing With Large Language Models},
  booktitle = {IEEE/ACM Conference on Connected Health: Applications, Systems and Engineering Technologies},
  year = {2026},
  volume = {13},
  number = {19},
  pages = {230--234},
  doi = {10.1109/chase69719.2026.00037},
  keywords = {evidence}
}

@misc{S2-255,
  author = {Kayano, Keita and Nishio, Takayuki and Yoda, Daiki and Hirai, Yuta and Adachi, Tomoko},
  title = {Multi-Station WiFi CSI Sensing Framework Robust to Station-wise Feature Missingness and Limited Labeled Data},
  howpublished = {arXiv (Cornell University)},
  year = {2026},
  doi = {10.48550/arxiv.2603.11858},
  eprint = {2603.11858},
  eprinttype = {arXiv},
  note = {arxiv id taken from the arXiv DOI of the record},
  keywords = {evidence}
}

@inproceedings{S2-257,
  author = {Torkamandi, Pegah and Hasanzadeh, Navid and Ott, Jörg and Valaee, Shahrokh},
  title = {Privacy-Preserving Device Counting Using Wi-Fi Channel State Information and Deep Learning},
  booktitle = {ACM International Conference on Modeling, Analysis and Simulation of Wireless and Mobile Systems (MSWiM)},
  year = {2025},
  pages = {74--83},
  doi = {10.1109/mswim67937.2025.11308743},
  keywords = {evidence}
}

@inproceedings{S2-258,
  author = {Zuo, Yiping and Jiang, Shixu and Dai, Chen and Hu, Bintao and Cao, Haotong and Fan, Weibei and Ranaweera, Pasika Sashmal},
  title = {Attention-Enhanced CNN Framework for WiFi CSI-based Cross-Domain Gait Recognition},
  booktitle = {International Conference on Computer, Big Data and Artificial Intelligence (ICCBD+AI)},
  year = {2025},
  pages = {1--6},
  doi = {10.1109/iccbdai66607.2025.11388599},
  keywords = {evidence}
}

@inproceedings{S2-262,
  author = {Schmid, Lasse},
  title = {Robust Movement Detection via Wi-Fi Channel State Information: Real-World Long-Term Validation and Cross-Dataset Generalisation},
  booktitle = {IEEE International Conference on Pervasive Computing and Communications Workshops (PerCom Workshops)},
  year = {2026},
  pages = {1--6},
  doi = {10.1109/percomworkshops68308.2026.11585447},
  keywords = {evidence}
}

@article{S2-263,
  author = {Pham, Minh Tuan and H., Phuoc Nguyen T.},
  title = {MoCoNet: Motion-Aware Convolution for Wi-Fi-Based Multi-User Activity Recognition},
  journal = {IEEE Communications Letters},
  year = {2026},
  volume = {30},
  pages = {2670--2674},
  doi = {10.1109/lcomm.2026.3715770},
  note = {family/given split uncertain for: H., Phuoc Nguyen T.},
  keywords = {evidence}
}

@misc{S2-265,
  author = {Fernandes, Alison M. and Monego, Hermes Irineu Del and Chang, Bruno S. and Munaretto, Anelise and Fontes, Hélder and Campos, Rui},
  title = {WiFuse: An Attention Mechanism for Human Activity Recognition using Fused CSI Amplitude and Delay-Doppler Channel Features},
  howpublished = {arXiv (Cornell University)},
  year = {2026},
  doi = {10.48550/arxiv.2608.00642},
  eprint = {2608.00642},
  eprinttype = {arXiv},
  note = {arxiv id taken from the arXiv DOI of the record},
  keywords = {evidence}
}

@article{S2-266,
  author = {Wang, H. and Li, Xin and He, Yinghui and Hu, Jingzhi and Xu, Mingming and Chen, Zhe and Xiao, Fu and Luo, Jun},
  title = {Path to Diversity: A Primer on ISAC-izing Commodity Wi-Fi for Practical Deployments},
  journal = {IEEE Communications Surveys \& Tutorials},
  year = {2026},
  volume = {28},
  pages = {6949--6982},
  doi = {10.1109/comst.2026.3720687},
  keywords = {evidence}
}

@misc{S2-267,
  author = {Huang, Kaixuan and Chen, Yuanbo and Pan, Guangjin and Mu, Shiyi and Yu, Tao and Zheng, Guhan and Zhang, Shunqing},
  title = {Physics-Informed WiFi Sensing for Robust 3D Human Pose Estimation in Mobile and Cross-Environment Settings},
  howpublished = {arXiv (Cornell University)},
  year = {2026},
  doi = {10.48550/arxiv.2608.23995},
  eprint = {2608.23995},
  eprinttype = {arXiv},
  note = {arxiv id taken from the arXiv DOI of the record},
  keywords = {evidence}
}

@inproceedings{S2-291,
  author = {Sanson, Jessica B. and Shah, Rahul C. and Zhu, Yazhou and Rosales, Rafael and Frascolla, Valerio},
  title = {WiRD-Gest: Gesture Recognition In The Real World Using Range-Doppler Wi-Fi Sensing on COTS Hardware},
  booktitle = {IEEE International Conference on Communications workshops},
  year = {2026},
  pages = {1--6},
  doi = {10.1109/iccworkshops63917.2026.11586719},
  keywords = {evidence}
}

@article{S2-293,
  author = {Hu, Bin and Lu, Chang and Kwak, Daehan and Lei, Jiaxin and Xu, Meng and You, Junyong and Feng, Yunhe},
  title = {Hybrid-DP Diffusion for Privacy-Preserving Wi-Fi CSI Sensing and Biometric Template Generation},
  journal = {IEEE Sensors Journal},
  year = {2026},
  volume = {26},
  number = {13},
  pages = {20317--20331},
  doi = {10.1109/jsen.2026.3690368},
  keywords = {evidence}
}

@misc{S2-294,
  author = {Ranasingha, Chinthaka and Fernando, Tharindu and Sridharan, Sridha and Fookes, Clinton and Gammulle, Harshala},
  title = {Physics-Guided Attention in a Lightweight TCN for Efficient WiFi CSI-Based Human Activity Recognition},
  howpublished = {arXiv (Cornell University)},
  year = {2026},
  doi = {10.48550/arxiv.2606.01834},
  eprint = {2606.01834},
  eprinttype = {arXiv},
  note = {arxiv id taken from the arXiv DOI of the record},
  keywords = {evidence}
}

@article{S2-297,
  author = {Gao, Zhongjian and Zhang, Ruige and Cai, Yuwei and Zheng, Lianhui and Yang, Han and Li, Yao},
  title = {Wi-CSNet: A Spatio-Temporal Model for CSI-Based Human Activity Recognition},
  journal = {Future Internet},
  year = {2026},
  volume = {18},
  number = {8},
  pages = {417},
  doi = {10.3390/fi18080417},
  keywords = {evidence}
}

@article{S2-298,
  author = {Santos, Allan Costa Nascimento dos and Soares, Pamella and Galdino, Iandra and Ramos, Taiane Coelho and Albuquerque, Célio V. N. and Guerra, Raphael Pereira de Oliveira and Fernandes, Natalia Castro and Muchaluat-Saade, Débora C. and Ghinea, Gheorghiță},
  title = {A transformer-based framework for device-free human activity recognition using Wi-Fi CSI},
  journal = {Annals of Telecommunications},
  year = {2026},
  doi = {10.1007/s12243-026-01207-3},
  keywords = {evidence}
}

@article{S2-299,
  author = {Rantelinggi, Parma Hadi and Bouazizi, Mondher and Ohtsuki, Tomoaki Otsuki},
  title = {Low-Data Cross-Environment Transfer Learning for Wi-Fi CSI-Based Human Activity Recognition: An Inductive Bias Perspective},
  journal = {IEEE Access},
  year = {2026},
  volume = {14},
  pages = {127279--127295},
  doi = {10.1109/access.2026.3724418},
  keywords = {evidence}
}

@inproceedings{S2-300,
  author = {于慧潇 and Ma, Yunfei},
  title = {Research on Cross-Domain Gesture Recognition Method Based on WiFi CSI and Deep Learning},
  booktitle = {International Conference on Computer Information Science and Application Technology (CISAT)},
  year = {2026},
  pages = {571--575},
  doi = {10.1109/cisat71030.2026.11682587},
  note = {author name(s) given as a single token, no given/family split in record: 于慧潇},
  keywords = {evidence}
}

@article{S2-302,
  author = {Iranmanesh, Saeid and Ayub, Ayesha and Sani, Meisam Sharifi and Khanmohammadi, Fatemeh and Raad, Raad},
  title = {Analytical Study on Raw CSI for Posture-Based Wi-Fi Sensing: Insights for Efficient Machine Learning Classifiers},
  journal = {IEEE Access},
  year = {2026},
  volume = {14},
  pages = {152219--152238},
  doi = {10.1109/access.2026.3738941},
  keywords = {evidence}
}

@inproceedings{S2-304,
  author = {Kagawa, Akira and Yomo, Hiroyuki and 近藤, 良久 and Takushima, Hiroki and Kumar, Aiswariya Manoj and Yamaga, Daichi and Beppu, Fumika and Hori, Takayuki},
  title = {Human Trajectory Tracking with Wi-Fi Integrating Machine Learning and Radio Feature Extraction},
  booktitle = {IEEE International Symposium on Personal, Indoor and Mobile Radio Communications (PIMRC)},
  year = {2026},
  pages = {1--6},
  doi = {10.1109/pimrc69400.2026.11711942},
  keywords = {evidence}
}

@article{S2-305,
  author = {Poce, Sara and Varriano, Giulia and Carissimo, Chiara and Cerro, Gianni and Mercaldo, Francesco and Santone, Antonella},
  title = {Toward an Explainable Machine Learning Method for Wi-Fi CSI-Based Human Activity Recognition},
  journal = {IEEE Access},
  year = {2026},
  volume = {14},
  pages = {170086--170094},
  doi = {10.1109/access.2026.3748318},
  keywords = {evidence}
}

@misc{S2-326,
  author = {Chaudhari, Saurav and Pise, K. G. and Fukate, Dinesh and Gawande, Shantanu P.},
  title = {A Multitask 1D Convolutional Neural Network for Joint Occupancy, Movement, and Heart Rate Extraction via Wi-Fi Channel State Information},
  howpublished = {Preprints.org},
  year = {2026},
  doi = {10.20944/preprints202604.0624.v1},
  keywords = {evidence}
}

@inproceedings{S2-327,
  author = {Koo, Rod and Mishra, Deepak and Gharakheili, Hassan Habibi and Seneviratne, Aruna},
  title = {Layout Robust Zero Shot Learning for Human Activity Recognition Using Wi-Fi Sensing in Unseen Environments},
  booktitle = {IEEE International Conference on Acoustics Speech and Signal Processing},
  year = {2026},
  pages = {2906--2910},
  doi = {10.1109/icassp55912.2026.11464773},
  keywords = {evidence}
}

@inproceedings{S2-328,
  author = {Li, Junye and Mishra, Deepak and Seneviratne, Aruna},
  title = {Real-Time Thermal Anomaly Detection Via Commodity WiFi Sensing For Autonomous IoT Systems},
  booktitle = {IEEE International Conference on Acoustics Speech and Signal Processing},
  year = {2026},
  pages = {19982--19986},
  doi = {10.1109/icassp55912.2026.11462343},
  keywords = {evidence}
}

@inproceedings{S2-329,
  author = {Koo, Rod and Gosman, Thomas and Mishra, Deepak and Batista, Gustavo and Gharakheili, Hassan Habibi and Seneviratne, Aruna},
  title = {Poster Abstract: Privacy-Generalisation Trade-Offs in Federated Learning for Cross-Room Wi-Fi Sensing},
  booktitle = {ACM/IEEE International Conference on Embedded Artificial Intelligence and Sensing Systems - Posters and Demos (SenSys-Adjunct)},
  year = {2026},
  pages = {133--134},
  doi = {10.1109/sensys-adjunct71932.2026.00076},
  keywords = {evidence}
}

@inproceedings{S2-330,
  author = {Koo, Rod and Acharige, Pramudi Manumanedra and Mishra, Deepak and Seneviratne, Aruna},
  title = {Poster Abstract: Lightweight Gain-Phase Correction for Practical Wi-Fi Sensing on Embedded Devices},
  booktitle = {ACM/IEEE International Conference on Embedded Artificial Intelligence and Sensing Systems - Posters and Demos (SenSys-Adjunct)},
  year = {2026},
  pages = {63--64},
  doi = {10.1109/sensys-adjunct71932.2026.00041},
  keywords = {evidence}
}

@article{S2-333,
  author = {Malik, Annas Wasim and Ahmad, Muhammad and Kim, Ki‐Il},
  title = {Feasibility and Deployment Analysis of Wi-Fi-Based Human Activity Recognition on a Memory-Constrained Microcontroller},
  journal = {IEEE Access},
  year = {2026},
  volume = {14},
  pages = {159082--159097},
  doi = {10.1109/access.2026.3742666},
  keywords = {evidence}
}

@article{S2-355,
  author = {Wang, Fei and Zhang, Tingting and Xi, Wei and Ding, Han and Wang, Ge and Zhang, Di and Cui, Yuanhao and Liu, Fan and Han, Jinsong and Xu, Jie and Han, Tony Xiao},
  title = {A Survey on Wi-Fi Sensing Generalizability: Taxonomy, Techniques, Datasets, and Future Research Prospects},
  journal = {IEEE Communications Surveys \& Tutorials},
  year = {2026},
  volume = {28},
  pages = {5227--5266},
  doi = {10.1109/comst.2026.3670854},
  keywords = {evidence}
}

@article{S2-356,
  author = {Xu, Ke Hu and Wang, Jiangtao and Zhu, Hongyuan and Zheng, Dingchang},
  title = {Evaluating Self-Supervised Learning for WiFi CSI-Based Human Activity Recognition},
  journal = {ACM Transactions on Sensor Networks},
  year = {2025},
  volume = {21},
  number = {2},
  pages = {1--38},
  doi = {10.1145/3715130},
  keywords = {evidence}
}

@article{S2-359,
  author = {Tian, Chuangeng and Li, Fanjia and Liu, Xiaomeng and Li, Juanjuan},
  title = {Optimized Identity Authentication via Channel State Information for Two-Factor User Verification in Information Systems},
  journal = {Sensors},
  year = {2025},
  volume = {25},
  number = {8},
  pages = {2465},
  doi = {10.3390/s25082465},
  keywords = {evidence}
}

@article{S2-362,
  author = {Zhang, Jie and Liang, Haoyu and Li, Yunze and He, Lang and Wang, Zhongmin and Chen, Jing},
  title = {Enhancing CSI-based gait recognition through multi-view feature extraction and few-sample adaptability},
  journal = {Expert Systems with Applications},
  year = {2025},
  volume = {300},
  pages = {130344},
  doi = {10.1016/j.eswa.2025.130344},
  keywords = {evidence}
}

@article{S2-366,
  author = {Wei, Mingjun and Hao, Qian and Li, Dapeng and Li, Hui and Huang, Tianyu and Liu, Jinyun},
  title = {Cross-domain gesture activity recognition via dual-path prototypical network using Wi-Fi signals},
  journal = {Engineering Research Express},
  year = {2025},
  volume = {7},
  number = {2},
  pages = {025221},
  doi = {10.1088/2631-8695/adcc81},
  keywords = {evidence}
}

@article{S2-367,
  author = {Zhang, Yong and Zhao, Changchuang and Jiang, Weiwei and Zhou, Yiqi},
  title = {CSI-Based Location-Independent human activity recognition using spatiotemporal feature alignment},
  journal = {Physical Communication},
  year = {2026},
  volume = {74},
  pages = {102991},
  doi = {10.1016/j.phycom.2025.102991},
  keywords = {evidence}
}

@article{S2-369,
  author = {Donmez, Turker Berk and Mansour, Mohammed},
  title = {Leakage-Aware Benchmark Audit of Augmented Radio Frequency and Wi-Fi Channel State Information Data for Breathing Rate Classification},
  journal = {Acadlore Transactions on AI and Machine Learning},
  year = {2026},
  volume = {5},
  number = {3},
  pages = {195--215},
  doi = {10.56578/ataiml050301},
  keywords = {evidence}
}

@misc{S2-373,
  author = {Krishnaa, Gopalakrishnan, Shreevanth and Hailes, Stephen M. V.},
  title = {Towards Trustworthy Wi-Fi CSI-based Sensing: Systematic Evaluation of Adversarial Robustness},
  howpublished = {arXiv (Cornell University)},
  year = {2025},
  doi = {10.48550/arxiv.2511.20456},
  eprint = {2511.20456},
  eprinttype = {arXiv},
  note = {arxiv id taken from the arXiv DOI of the record},
  keywords = {evidence}
}

@inproceedings{S2-376,
  author = {Li, Changwei and Wu, Zhenhua},
  title = {Device-Free Detection of Moving Humans Through Walls Using Commercial Wi-Fi Devices},
  booktitle = {International Symposium on Computer Applications and Information Systems (ISCAIS)},
  year = {2026},
  pages = {1335--1339},
  doi = {10.1109/iscait69154.2026.11477250},
  keywords = {evidence}
}

@article{S2-378,
  author = {Zhai, Shuangjiao and Yang, Bo and Dai, Zixin and Guo, Y P and Jing, Baojin and Qin, Jia and Qin, Pinle},
  title = {DUAL-Net: Joint Domain-Invariant and User-Adaptive Feature Learning for Gesture Recognition},
  journal = {Sensors},
  year = {2026},
  volume = {26},
  number = {13},
  pages = {4182},
  doi = {10.3390/s26134182},
  keywords = {evidence}
}

@misc{S2-379,
  author = {Zhao, Tianya and Liu, Chuan and Wang, Xuyu},
  title = {CSI-Agent: LLM-Assisted Few-Shot Adaptation for Cross-Domain Wi-Fi CSI Sensing},
  howpublished = {arXiv (Cornell University)},
  year = {2026},
  doi = {10.48550/arxiv.2609.31990},
  eprint = {2609.31990},
  eprinttype = {arXiv},
  note = {arxiv id taken from the arXiv DOI of the record},
  keywords = {evidence}
}

@inproceedings{S2-402,
  author = {Huang, Shuokang and Li, Kaihan and You, Di and Chen, Yichong and Lin, Arvin and Liu, Siying and Li, Xiaohui and McCann, Julie A.},
  title = {WiMANS: A Benchmark Dataset for WiFi-Based Multi-user Activity Sensing},
  booktitle = {Lecture notes in computer science},
  year = {2024},
  pages = {72--91},
  doi = {10.1007/978-3-031-72946-1\_5},
  keywords = {evidence}
}

@article{S2-403,
  author = {Zhang, Jie and Xue, Jianqiang and Li, Yanjiao and Cotton, Simon L.},
  title = {Leveraging Online Learning for Domain-Adaptation in Wi-Fi-Based Device-Free Localization},
  journal = {IEEE Transactions on Mobile Computing},
  year = {2025},
  volume = {24},
  number = {8},
  pages = {7773--7787},
  doi = {10.1109/tmc.2025.3552538},
  keywords = {evidence}
}

@article{S2-404,
  author = {Zhao, Zijian and Chen, Tingwei and Cai, Zhijie and Li, Xiaoyang and Li, Hang and Chen, Qimei and Zhu, Guangxu},
  title = {CrossFi: A Cross Domain Wi-Fi Sensing Framework Based on Siamese Network},
  journal = {IEEE Internet of Things Journal},
  year = {2025},
  volume = {12},
  number = {12},
  pages = {20138--20155},
  doi = {10.1109/jiot.2025.3542850},
  keywords = {evidence}
}

@article{S2-406,
  author = {Yan, Huan and Zhang, Xiang and Huang, Jinyang and Feng, Yuanhao and Li, Meng and Wang, Anzhi and Ou, Weihua and Wang, Hongbing and Liu, Zhi},
  title = {Wi-SFDAGR: WiFi-Based Cross-Domain Gesture Recognition via Source-Free Domain Adaptation},
  journal = {IEEE Internet of Things Journal},
  year = {2025},
  volume = {12},
  number = {13},
  pages = {24159--24173},
  doi = {10.1109/jiot.2025.3554228},
  keywords = {evidence}
}

@article{S2-407,
  author = {Liu, Xingyu and Meng, Xin and Duan, Hancong and Hu, Ze and Wang, Min},
  title = {A Survey on Secure WiFi Sensing Technology: Attacks and Defenses},
  journal = {Sensors},
  year = {2025},
  volume = {25},
  number = {6},
  pages = {1913},
  doi = {10.3390/s25061913},
  keywords = {evidence}
}

@inproceedings{S2-408,
  author = {Strohmayer, Julian and Kampel, Martin},
  title = {Data Augmentation Techniques for Cross-Domain WiFi CSI-Based Human Activity Recognition},
  booktitle = {IFIP advances in information and communication technology},
  year = {2024},
  volume = {AICT-711},
  number = {Part I},
  pages = {42--56},
  doi = {10.1007/978-3-031-63211-2\_4},
  keywords = {evidence}
}

@article{S2-409,
  author = {Liu, Junshuo and Huang, Yunlong and Shi, Xin Chun and Ren, Xiang and Mi, Tiebin and Qiu, Robert C.},
  title = {TF-Mamba: A Lightweight State-Space Model for Wi-Fi-Based Human Activity Recognition},
  journal = {IEEE Sensors Journal},
  year = {2024},
  volume = {25},
  number = {13},
  pages = {23184--23194},
  doi = {10.1109/jsen.2024.3520857},
  keywords = {evidence}
}

@article{S2-415,
  author = {Sheng, Long and Chen, Yue and Ning, Shuli and Wang, Shengpeng and Lian, Bin and Wei, Zhongcheng},
  title = {DA-HAR: Dual adversarial network for environment-independent WiFi human activity recognition},
  journal = {Pervasive and Mobile Computing},
  year = {2023},
  volume = {96},
  pages = {101850},
  doi = {10.1016/j.pmcj.2023.101850},
  keywords = {evidence}
}

@article{S2-416,
  author = {Sharma, Aryan and Li, Junye and Mishra, Deepak and Jha, Sanjay Kumar and Seneviratne, Aruna Prasad},
  title = {Towards Energy Efficient Wireless Sensing by Leveraging Ambient Wi-Fi Traffic},
  journal = {Energies},
  year = {2024},
  volume = {17},
  number = {2},
  pages = {485},
  doi = {10.3390/en17020485},
  keywords = {evidence}
}

@article{S2-417,
  author = {Yang, Boyu and Wang, Huibin and Hu, Liyazhou and Zhu, Han and Lam, Chan–Tong and Fang, Kai},
  title = {Few-Shot Cross-Domain-Based WiFi Sensing System for Online Learning in IoT},
  journal = {IEEE Sensors Journal},
  year = {2023},
  volume = {23},
  number = {23},
  pages = {29892--29905},
  doi = {10.1109/jsen.2023.3326490},
  keywords = {evidence}
}

@article{S2-418,
  author = {Jiao, Wanguo and Zhang, Changsheng and Du, Wei and Ma, Shuai},
  title = {WiSDA: Subdomain Adaptation Human Activity Recognition Method Using Wi-Fi Signals},
  journal = {IEEE Transactions on Mobile Computing},
  year = {2024},
  volume = {24},
  number = {4},
  pages = {2876--2888},
  doi = {10.1109/tmc.2024.3501299},
  keywords = {evidence}
}

@article{S2-421,
  author = {Wan, Shixiong and Gu, Chaojie and Shu, Yuanchao and Shi, Zhiguo},
  title = {Last-seen time is critical: Revisiting RSSI-based WiFi indoor localization},
  journal = {Signal Processing},
  year = {2024},
  volume = {231},
  pages = {109756},
  doi = {10.1016/j.sigpro.2024.109756},
  keywords = {evidence}
}

@article{S2-422,
  author = {Hassan, Muhammad Abul and Kelsey, Tom and Rahman, Fahrurrozi},
  title = {Adversarial AI applied to cross-user inter-domain and intra-domain adaptation in human activity recognition using wireless signals},
  journal = {PLoS ONE},
  year = {2024},
  volume = {19},
  number = {4},
  pages = {e0298888},
  doi = {10.1371/journal.pone.0298888},
  keywords = {evidence}
}

@article{S2-423,
  author = {Brunello, Andrea and Montanari, Angelo and Montoliu, Raúl and Moreira, Adriano J. C. and Saccomanno, Nicola and Sansano‐Sansano, Emilio and Torres-Sospedra, Joaquín},
  title = {Time matters: Empirical insights into the limits and challenges of temporal generalization in CSI-based Wi-Fi sensing},
  journal = {Internet of Things},
  year = {2025},
  volume = {32},
  pages = {101634},
  doi = {10.1016/j.iot.2025.101634},
  keywords = {evidence}
}

@article{S2-424,
  author = {Wang, Yingying and Cheng, Hu and Meng, Max Q.‐H.},
  title = {A Learning-Based Sequence-to-Sequence WiFi Fingerprinting Framework for Accurate Pedestrian Indoor Localization Using Unconstrained RSSI},
  journal = {IEEE Internet of Things Journal},
  year = {2025},
  volume = {12},
  number = {17},
  pages = {36765--36777},
  doi = {10.1109/jiot.2025.3583742},
  keywords = {evidence}
}

@inproceedings{S2-425,
  author = {Strohmayer, Julian and Sterzinger, Rafael and Stippel, Christian and Kampel, Martin},
  title = {Through-Wall Imaging Based On WiFi Channel State Information},
  booktitle = {Proceedings - International Conference on Image Processing},
  year = {2024},
  pages = {4000--4006},
  doi = {10.1109/icip51287.2024.10647775},
  keywords = {evidence}
}

@article{S2-426,
  author = {Jiao, Wanguo and Du, Wei and Zhang, Changsheng and Suo, Long},
  title = {A High-Efficient Wi-Fi-Based Cross-Domain Recognition Framework Using Multisource Domain Adaptation for Single-Transceiver Scenarios},
  journal = {IEEE Sensors Journal},
  year = {2025},
  volume = {25},
  number = {8},
  pages = {14196--14208},
  doi = {10.1109/jsen.2025.3540664},
  keywords = {evidence}
}

@inproceedings{S2-427,
  author = {Hu, Jingzhi and Li, Xin and Gan, Jin and Luo, Jun},
  title = {Poison to Cure: Privacy-preserving Wi-Fi Multi-User Sensing via Data Poisoning},
  booktitle = {ACM Annual International Conference on Mobile Computing and Networking (MobiCom)},
  year = {2025},
  pages = {47--62},
  doi = {10.1145/3680207.3723459},
  keywords = {evidence}
}

@article{S2-429,
  author = {Liu, Han and Xi, Liang and Wei, Wang and Zhang, Fengbin and Haas, Zygmunt J.},
  title = {OpenFi: Open-Set WiFi Human Sensing via Virtual Embedding Confidence-Aware},
  journal = {IEEE Transactions on Network Science and Engineering},
  year = {2024},
  volume = {12},
  number = {1},
  pages = {344--355},
  doi = {10.1109/tnse.2024.3496496},
  keywords = {evidence}
}

@article{S2-430,
  author = {Chen, Hao and Wang, Penghao and Hu, Jingyang and Li, Feng and Jiang, Hongbo and Li, Minglu and Liu, Chao},
  title = {Wi-GR: Wi-Fi-Based Gait Recognition Using Multi-Part Velocity Profile},
  journal = {IEEE Transactions on Mobile Computing},
  year = {2025},
  volume = {24},
  number = {11},
  pages = {11957--11971},
  doi = {10.1109/tmc.2025.3581549},
  keywords = {evidence}
}

@inproceedings{S2-432,
  author = {Sugimoto, Yu and Rizk, Hamada and Uchiyama, Akira and Yamaguchi, Hirozumi},
  title = {Towards Environment-Independent Activity Recognition Using Wi-Fi CSI with an Encoder-Decoder Network},
  booktitle = {Workshop on Body-Centric Computing Systems (BodySys)},
  year = {2023},
  pages = {13--18},
  doi = {10.1145/3597061.3597261},
  keywords = {evidence}
}

@inproceedings{S2-433,
  author = {Fahad, Nafeez and Touhiduzzaman, Md and Bulut, Eyuphan},
  title = {Ensemble Learning based WiFi Sensing using Spatially Distributed TX-RX Links},
  booktitle = {2012 International Conference on Computing, Networking and Communications (ICNC)},
  year = {2025},
  pages = {606--611},
  doi = {10.1109/icnc64010.2025.10993928},
  keywords = {evidence}
}

@inproceedings{S2-434,
  author = {Cai, Zhijie and Chen, Ting-Wei and Zhou, Fujia and Cui, Yuanhao and Li, Hang and Li, Xiaoyang and Zhu, Guangxu and Shi, Qingjiang},
  title = {FallDeWideo: Vision-Aided Wireless Sensing Dataset for Fall Detection with Commodity Wi-Fi Devices},
  booktitle = {ACM MobiCom Workshop on Integrated Sensing and Communications Systems (ISACom)},
  year = {2023},
  pages = {7--12},
  doi = {10.1145/3615984.3616501},
  keywords = {evidence}
}

@article{S2-435,
  author = {Guo, Yufan and Fei, Rong and Li, Junhuai and Wan, Yuxin and Yang, Chenyu and Zhao, Zhongqi and Khan, Majid Habib and Li, Mingyue},
  title = {CRPF-QC: An Efficient CSI Recurrence Plot-Based Framework for Queue Counting},
  journal = {IEEE Internet of Things Journal},
  year = {2024},
  volume = {11},
  number = {19},
  pages = {31699--31714},
  doi = {10.1109/jiot.2024.3419181},
  keywords = {evidence}
}

@article{S2-438,
  author = {Sharma, Aryan and Wang, Haoming and Mishra, Deepak and Seneviratne, Aruna Prasad},
  title = {Conservative Interference Injection to Minimize Wi-Fi Sensing Privacy Risks and Bandwidth Loss},
  journal = {Future Internet},
  year = {2025},
  volume = {17},
  number = {1},
  pages = {20},
  doi = {10.3390/fi17010020},
  keywords = {evidence}
}

@article{S2-439,
  author = {Hassan, Muhammad Abul and Kelsey, Tom},
  title = {Multi-Feature Unsupervised Domain Adaptation (M-FUDA) Applied to Cross Unaligned Domain-Specific Distributions in Device-Free Human Activity Classification},
  journal = {Sensors},
  year = {2025},
  volume = {25},
  number = {6},
  pages = {1876},
  doi = {10.3390/s25061876},
  keywords = {evidence}
}

@article{S2-440,
  author = {Li, Junye and Sharma, Aryan and Mishra, Deepak and Ascone, Lionel and Seneviratne, Aruna Prasad},
  title = {WiFi Sensing System Deployment in Vehicular Tunnels for Environmental Safety Monitoring},
  journal = {IEEE Internet of Things Journal},
  year = {2025},
  volume = {12},
  number = {18},
  pages = {37132--37145},
  doi = {10.1109/jiot.2025.3584584},
  keywords = {evidence}
}

@article{S2-441,
  author = {Wang, Fuhai and Li, Zhe and Xiong, Rujing and Mi, Tiebin and Qiu, Robert C.},
  title = {WiCAL: Accurate Wi-Fi-Based 3D Localization Enabled by Collaborative Antenna Arrays},
  journal = {IEEE Journal on Selected Areas in Communications},
  year = {2025},
  volume = {43},
  number = {11},
  pages = {3752--3765},
  doi = {10.1109/jsac.2025.3584540},
  keywords = {evidence}
}

@inproceedings{S2-442,
  author = {Tonini, Elena and Gringoli, Francesco and Cigno, Renato Lo and Cominelli, Marco},
  title = {Towards a Quantitative Analysis of CSI for AI/ML Based Sensing},
  booktitle = {IEEE Wireless Communications and Networking Conference},
  year = {2025},
  pages = {1--6},
  doi = {10.1109/wcnc61545.2025.10978183},
  keywords = {evidence}
}

@article{S2-443,
  author = {Wang, Zhili and Zhang, J Junyi and Wu, Kai and Guo, Y. Jay},
  title = {Rethinking RSSI for WiFi sensing},
  journal = {npj Wireless Technology},
  year = {2026},
  volume = {2},
  number = {1},
  doi = {10.1038/s44459-026-00053-y},
  keywords = {evidence}
}

@article{S2-463,
  author = {Alsaify, Baha A. and Almazari, Mahmoud M. and Alazrai, Rami and Alouneh, Sahel and Daoud, Mohammad I.},
  title = {A CSI-Based Multi-Environment Human Activity Recognition Framework},
  journal = {Applied Sciences},
  year = {2022},
  volume = {12},
  number = {2},
  pages = {930},
  doi = {10.3390/app12020930},
  keywords = {evidence}
}

@inproceedings{S2-464,
  author = {Zhuravchak, Andrii and Kapshii, Oleg and Pournaras, Evangelos},
  title = {Human Activity Recognition based on Wi-Fi CSI Data -A Deep Neural Network Approach},
  booktitle = {Procedia Computer Science},
  year = {2022},
  volume = {198},
  pages = {59--66},
  doi = {10.1016/j.procs.2021.12.211},
  keywords = {evidence}
}

@article{S2-466,
  author = {Yang, Jianfei and Chen, Xinyan and Zou, Han and Lu, Chris Xiaoxuan and Wang, Dazhuo and Sun, Sumei and Xie, Lihua},
  title = {SenseFi: A library and benchmark on deep-learning-empowered WiFi human sensing},
  journal = {Patterns},
  year = {2023},
  volume = {4},
  number = {3},
  pages = {100703},
  doi = {10.1016/j.patter.2023.100703},
  keywords = {evidence}
}

@article{S2-467,
  author = {Duan, Pengsong and Diao, Xianguang and Cao, Yangjie and Zhang, Dalong and Zhang, Bo and Kong, Jinsheng},
  title = {A Comprehensive Survey on Wi-Fi Sensing for Human Identity Recognition},
  journal = {Electronics},
  year = {2023},
  volume = {12},
  number = {23},
  pages = {4858},
  doi = {10.3390/electronics12234858},
  keywords = {evidence}
}

@article{S2-468,
  author = {Wei, Zhongcheng and Dong, Yanhu},
  title = {Multi-WiIR: Multi-User Identity Legitimacy Authentication Based on WiFi Device},
  journal = {Future Internet},
  year = {2024},
  volume = {16},
  number = {4},
  pages = {127},
  doi = {10.3390/fi16040127},
  keywords = {evidence}
}

@article{S2-469,
  author = {Islam, Md Shafiqul and Kabir, M. Humayun and Hasan, Md. Ali and Shin, Wonjae},
  title = {Wi-MIR: A CSI Dataset for Wi-Fi Based Multi-Person Interaction Recognition},
  journal = {IEEE Access},
  year = {2024},
  volume = {12},
  pages = {67256--67272},
  doi = {10.1109/access.2024.3395173},
  keywords = {evidence}
}

@article{S2-470,
  author = {Ahmad, Iftikhar and Ullah, Arif and Choi, Wooyeol},
  title = {WiFi-Based Human Sensing With Deep Learning: Recent Advances, Challenges, and Opportunities},
  journal = {IEEE Open Journal of the Communications Society},
  year = {2024},
  volume = {5},
  pages = {3595--3623},
  doi = {10.1109/ojcoms.2024.3411529},
  keywords = {evidence}
}

@article{S2-472,
  author = {Mosharaf, Manal and Kwak, Jae B. and Choi, Wooyeol},
  title = {WiFi-Based Human Identification with Machine Learning: A Comprehensive Survey},
  journal = {Sensors},
  year = {2024},
  volume = {24},
  number = {19},
  pages = {6413},
  doi = {10.3390/s24196413},
  keywords = {evidence}
}

@article{S2-473,
  author = {Rizk, Hamada and Elmogy, Ahmed and Rihan, Mohamed and Yamaguchi, Hirozumi},
  title = {MultiSenseX: A Sustainable Solution for Multi-Human Activity Recognition and Localization in Smart Environments},
  journal = {AI},
  year = {2025},
  volume = {6},
  number = {1},
  pages = {6},
  doi = {10.3390/ai6010006},
  keywords = {evidence}
}

@inproceedings{S2-474,
  author = {Miao, Fucheng and Huang, Youxiang and Qian, Wenjie and Lu, Zhiyi and Lin, Yun and Gui, Guan},
  title = {Lightweight Regularized Multi - Label Indoor Human Activity Recognition with CSI Fingerprints},
  booktitle = {International Conference on Wireless Communications and Signal Processing (WCSP)},
  year = {2024},
  pages = {608--612},
  doi = {10.1109/wcsp62071.2024.10827309},
  keywords = {evidence}
}

@article{S2-475,
  author = {Wang, Jindi and Al‐qaness, Mohammed A. A. and Ni, Sike and Tang, Changbing},
  title = {WiFi-Based Multiuser Identity, Location, and Activity Recognition Using InceptionTime-Attention Networks},
  journal = {IEEE Sensors Journal},
  year = {2025},
  volume = {25},
  number = {7},
  pages = {12389--12398},
  doi = {10.1109/jsen.2025.3540882},
  keywords = {evidence}
}

@inproceedings{S2-476,
  author = {Lu, Jianfei and Miao, Fucheng and Wan, Hong and Lu, Zhiyi and Huang, Youxiang and Gui, Guan},
  title = {Lightweight Two-Stream Convolution-Augmented Transformer for Multi-Task Human Activity Recognition Using Wi-Fi Sensing},
  booktitle = {International Conference on Robotics, Intelligent Control and Artificial Intelligence (RICAI)},
  year = {2024},
  pages = {1314--1318},
  doi = {10.1109/ricai64321.2024.10911416},
  keywords = {evidence}
}

@article{S2-477,
  author = {Xia, Ming Yi and Que, Shengmao and Liu, Nanzhu and Wang, Qu and Li, Tuan},
  title = {Motion Pattern Recognition via CNN-LSTM-Attention Model Using Array-Based Wi-Fi CSI Sensors in GNSS-Denied Areas},
  journal = {Electronics},
  year = {2025},
  volume = {14},
  number = {8},
  pages = {1594},
  doi = {10.3390/electronics14081594},
  keywords = {evidence}
}

@article{S2-478,
  author = {Rizk, Hamada and Elmogy, Ahmed},
  title = {Self-Supervised WiFi-Based Identity Recognition in Multi-User Smart Environments},
  journal = {Sensors},
  year = {2025},
  volume = {25},
  number = {10},
  pages = {3108},
  doi = {10.3390/s25103108},
  keywords = {evidence}
}

@article{S2-479,
  author = {Liu, Chenchen and Miao, Fucheng and Chen, Yi‐Ting and Wu, Jiangbo and Wan, Hong and Tang, Tiantian and Ohtsuki, Tomoaki Otsuki and Gui, Guan and Sari, Hikmet},
  title = {Lightweight CSI-Based Human Activity Recognition for Multitask IoT Applications},
  journal = {IEEE Internet of Things Journal},
  year = {2025},
  volume = {12},
  number = {17},
  pages = {35817--35827},
  doi = {10.1109/jiot.2025.3580141},
  keywords = {evidence}
}

@article{S2-480,
  author = {Kobir, MD Irteeja and Machado, Pedro and Lotfi, Ahmad and Haider, Daniyal and Ihianle, Isibor Kennedy},
  title = {Enhancing Multi-User Activity Recognition in an Indoor Environment with Augmented Wi-Fi Channel State Information and Transformer Architectures},
  journal = {Sensors},
  year = {2025},
  volume = {25},
  number = {13},
  pages = {3955},
  doi = {10.3390/s25133955},
  keywords = {evidence}
}

@article{S2-503,
  author = {Zhang, Changsheng and Jiao, Wanguo},
  title = {ImgFi: A High Accuracy and Lightweight Human Activity Recognition Framework Using CSI Image},
  journal = {IEEE Sensors Journal},
  year = {2023},
  volume = {23},
  number = {18},
  pages = {21966--21977},
  doi = {10.1109/jsen.2023.3296445},
  keywords = {evidence}
}

@article{S2-504,
  author = {Jiao, Wanguo and Zhang, Changsheng},
  title = {An Efficient Human Activity Recognition System Using WiFi Channel State Information},
  journal = {IEEE Systems Journal},
  year = {2023},
  volume = {17},
  number = {4},
  pages = {6687--6690},
  doi = {10.1109/jsyst.2023.3293482},
  keywords = {evidence}
}

@article{S2-505,
  author = {Geraci, Giovanni and Meneghello, Francesca and Wilhelmi, Francesc and López-Pérez, David and Val, Iñaki and Giordano, Lorenzo Galati and Cordeiro, Carlos and Ghosh, Monisha and Knightly, Edward W. and Bellalta, Boris},
  title = {Wi-Fi: 25 Years and Counting},
  journal = {Proceedings of the IEEE},
  year = {2025},
  volume = {113},
  number = {11},
  pages = {1290--1336},
  doi = {10.1109/jproc.2026.3662513},
  keywords = {evidence}
}

@article{S2-510,
  author = {Memişoğlu, Ebubekir and Türkmen, Halise and Özbakış, Başak Ak and Arslan, Hüseyin},
  title = {CSI-Based NOMA for Integrated Sensing and Communication},
  journal = {IEEE Wireless Communications Letters},
  year = {2023},
  volume = {12},
  number = {6},
  pages = {1086--1090},
  doi = {10.1109/lwc.2023.3262280},
  keywords = {evidence}
}

@article{S2-521,
  author = {Yang, Shuai and Yin, Pengfei and Wang, Guanzhong and Zhang, Tianyu and Zhang, Dongheng and Chen, Yan},
  title = {CAFE: Towards Practical WiFi Localization via Continuous Angle Focusing Effect},
  journal = {IEEE Transactions on Mobile Computing},
  year = {2025},
  volume = {25},
  number = {1},
  pages = {358--371},
  doi = {10.1109/tmc.2025.3591919},
  keywords = {evidence}
}

@article{S2-526,
  author = {Boudlal, Hicham and Serrhini, Mohammed and Tahiri, Ahmed},
  title = {A Monitoring System for Elderly People Using WiFi Sensing with Channel State Information},
  journal = {International Journal of Interactive Mobile Technologies (iJIM)},
  year = {2023},
  volume = {17},
  number = {12},
  pages = {112--131},
  doi = {10.3991/ijim.v17i12.36613},
  keywords = {evidence}
}

@inproceedings{S2-527,
  author = {Yildirim, Hasan Can and Keskin, Musa Furkan and Wymeersch, Henk and Horlin, François},
  title = {Deceptive Jamming in WLAN Sensing},
  booktitle = {IEEE Radar Conference (RadarConf)},
  year = {2024},
  pages = {1--6},
  doi = {10.1109/radarconf2458775.2024.10549000},
  keywords = {evidence}
}

@article{S2-532,
  author = {Jiang, Yihang and Gong, Yi and Zeng, Yuan and Lv, Yi Zhong Hong and Han, Tony Xiao and Ding, Rentian and Du, Rui Yan},
  title = {On the Design and Performance of QRD-Based Beamforming Feedback for Wi-Fi Sensing},
  journal = {IEEE Transactions on Wireless Communications},
  year = {2023},
  volume = {23},
  number = {5},
  pages = {5261--5271},
  doi = {10.1109/twc.2023.3325345},
  keywords = {evidence}
}

@article{S2-533,
  author = {Hasanzadeh, Navid and Valaee, Shahrokh},
  title = {MORIC: CSI Delay-Doppler Decomposition for Robust Wi-Fi-based Human Activity Recognition},
  journal = {IEEE Transactions on Pattern Analysis and Machine Intelligence},
  year = {2026},
  volume = {PP},
  pages = {1--17},
  doi = {10.1109/tpami.2026.3740360},
  keywords = {evidence}
}

@article{S2-534,
  author = {Ratnam, Vishnu V. and Chen, Hao and Zhang, Jianzhong Charlie and Qian, Chen and Zhang, Zhongfeng and Yu, Bin},
  title = {Integrated Sensing and Communication in Wi-Fi and Cellular: An Industry and Standards Perspective},
  journal = {IEEE Journal of Selected Topics in Electromagnetics Antennas and Propagation},
  year = {2025},
  volume = {1},
  number = {1},
  pages = {393--405},
  doi = {10.1109/jsteap.2025.3602748},
  keywords = {evidence}
}

@article{S2-538,
  author = {Li, Zeyang and Zhang, Jie and Silva, Claudio R. C. M. da and Yurduseven, Okan and Duong, Trung Q. and Fischione, Carlo and Cotton, Simon L.},
  title = {Efficient 6-GHz Wi-Fi-Based Occupancy Detection: Channel Model-Informed Feature Engineering and Random Forest Optimization},
  journal = {IEEE Internet of Things Journal},
  year = {2025},
  volume = {12},
  number = {24},
  pages = {53800--53813},
  doi = {10.1109/jiot.2025.3619644},
  keywords = {evidence}
}

@article{S2-539,
  author = {Li, Jiawei and Chu, Shicheng and Huang, Zhao and Cao, Xiaowen and Yao, Zongmao and Yang, Furong and Song, Chaoyun},
  title = {DWSen: Dual–Path Wavelet–Attention KAN for Joint Activity and Indoor Location Sensing},
  journal = {IEEE Transactions on Mobile Computing},
  year = {2026},
  volume = {25},
  number = {8},
  pages = {11949--11964},
  doi = {10.1109/tmc.2026.3668636},
  keywords = {evidence}
}

@inproceedings{S2-540,
  author = {Xiong, Haoqiu and Cui, Zhuangzhuang and Liu, Mingqing and Miao, Yang and Pollin, Sofie},
  title = {Multi-person Localization and Respiration Sensing under IEEE 802.11ay Standard},
  booktitle = {ACM MobiCom Workshop on Integrated Sensing and Communications Systems (ISACom)},
  year = {2023},
  pages = {31--36},
  doi = {10.1145/3615984.3616506},
  keywords = {evidence}
}

@article{S2-542,
  author = {Keshtiarast, Navid and Bishoyi, Pradyumna Kumar and Lumbantobing, Ido Manuel and Petrova, Marina},
  title = {When Next-Gen Sensing Meets Legacy Wi-Fi: Performance Analyses of IEEE 802.11bf and IEEE 802.11ax Coexistence},
  journal = {IEEE Transactions on Mobile Computing},
  year = {2026},
  volume = {25},
  number = {12},
  pages = {23573--23586},
  doi = {10.1109/tmc.2026.3730742},
  keywords = {evidence}
}

@inproceedings{S2-543,
  author = {Sirisilla, Sacharitha and Pardhasaradhi, Bethi and Zhou, Jing Lun and Jha, Ajit and Cenkeramaddi, Linga Reddy},
  title = {Lightweight 2D CNN Fusion for Human Activity Recognition Using Multi-Transceiver CSI Data on Edge Devices},
  booktitle = {IEEE Applied Sensing Conference (APSCON)},
  year = {2025},
  pages = {299--302},
  doi = {10.1109/apscon63569.2025.11144180},
  keywords = {evidence}
}

@article{S2-544,
  author = {Chen, Cheng and Ohta, Shoki and Nishio, Takayuki and Bennis, Mehdi and Park, Jihong and Wahib, Mohamed},
  title = {Enabling Visual Scene Recovery From Wi-Fi CSI for Occlusion-Free Surveillance},
  journal = {IEEE Internet of Things Journal},
  year = {2025},
  volume = {12},
  number = {11},
  pages = {15040--15056},
  doi = {10.1109/jiot.2025.3529499},
  keywords = {evidence}
}

@article{S2-568,
  author = {Koo, Minseok and Park, Jaesung},
  title = {KAN-Sense: Keypad Input Recognition via CSI Feature Clustering and KAN-Based Classifier},
  journal = {Electronics},
  year = {2025},
  volume = {14},
  number = {15},
  pages = {2965},
  doi = {10.3390/electronics14152965},
  keywords = {evidence}
}

@misc{S2-571,
  author = {Chaudhari, Saurav and Pise, K. G. and Fukate, Dinesh and Gawande, Shantanu P.},
  title = {Wi-Fi CSI Thermal Tomography with ESP32 Arrays: Contactless 2D Indoor Temperature Field Mapping for Smart Buildings},
  howpublished = {Preprints.org},
  year = {2026},
  doi = {10.20944/preprints202601.1934.v1},
  keywords = {evidence}
}

@inproceedings{S2-572,
  author = {Wang, Bingnan and Yan, Dawei and Zhu, Xiaoshan and Yan, Yubo and Yu, Lei},
  title = {LOAR-Fi: Location- and Orientation- Adaptive Respiration Monitoring Using Low-Cost WiFi},
  booktitle = {IEEE International Conference on Parallel and Distributed Systems (ICPADS)},
  year = {2025},
  pages = {1--8},
  doi = {10.1109/icpads67057.2025.11322991},
  keywords = {evidence}
}

@misc{S2-574,
  author = {Kortz, Johannes and Paar, Christof and Zenger, Christian and Staat, Paul},
  title = {PINsight: Systematic Threat Assessment of Cross-Domain Wi-Fi-based PIN Inference},
  howpublished = {arXiv (Cornell University)},
  year = {2026},
  doi = {10.48550/arxiv.2605.04570},
  eprint = {2605.04570},
  eprinttype = {arXiv},
  note = {arxiv id taken from the arXiv DOI of the record},
  keywords = {evidence}
}

@inproceedings{S2-578,
  author = {Zhou, Yiqi},
  title = {Internal Response-Guided Test-Time Adaptation for Cross-Location CSI-Based Human Activity Recognition},
  booktitle = {International Conference on Communication, Remote Sensing and Information Technology (CRSIT)},
  year = {2026},
  pages = {59--63},
  doi = {10.1109/crsit69981.2026.11605362},
  keywords = {evidence}
}

@article{S2-581,
  author = {Mao, Jinglun and Ma, Qiyue and Han, Fengxia},
  title = {Learning Shared Semantic Representations from WiFi CSI for Unified Multi-Task Human Activity Recognition},
  journal = {Electronics},
  year = {2026},
  volume = {15},
  number = {17},
  pages = {3845},
  doi = {10.3390/electronics15173845},
  keywords = {evidence}
}

@inproceedings{S2-584,
  author = {Dang, Minh Quan and Le, Van Duc and Nguyen, Quang Nhu Quynh and Nguyen, Le Hoa},
  title = {Research and Application of Wifi CSI for Diagnosing Emotions in Mental Healthcare},
  booktitle = {IEEE International Conference on Artificial Intelligence and Mechatronics Systems (AIMS)},
  year = {2026},
  pages = {1--6},
  doi = {10.1109/aims71270.2026.11712934},
  keywords = {evidence}
}

@article{S2-600,
  author = {Liu, Zhixin and Yuan, Ruihe and Yuan, Yazhou and Yang, Yi and Guan, Xinping},
  title = {A Sensor-Free Crowd Counting Framework for Indoor Environments Based on Channel State Information},
  journal = {IEEE Sensors Journal},
  year = {2022},
  volume = {22},
  number = {6},
  pages = {6062--6071},
  doi = {10.1109/jsen.2022.3144454},
  keywords = {evidence}
}

@inproceedings{S2-604,
  author = {Sharma, Aryan and Jiang, Wenqi and Mishra, Deepak and Jha, Sanjay Kumar and Seneviratne, Aruna Prasad},
  title = {Optimised CNN for Human Counting Using Spectrograms of Probabilistic WiFi CSI},
  booktitle = {Globecom},
  year = {2022},
  pages = {01--06},
  doi = {10.1109/globecom48099.2022.10001169},
  keywords = {evidence}
}

@article{S2-607,
  author = {Shen, Li-Hsiang and Hsiao, An-Hung and Lu, Kuan-I and Feng, Kai‐Ten},
  title = {Attention-Enhanced Deep Learning for Device-Free Through-the-Wall Presence Detection Using Indoor WiFi Systems},
  journal = {IEEE Sensors Journal},
  year = {2024},
  volume = {24},
  number = {4},
  pages = {5288--5302},
  doi = {10.1109/jsen.2023.3346482},
  keywords = {evidence}
}

@article{S2-609,
  title = {Gradient Boosting-Based Residual Correction Model for Occupancy Estimation Using Channel State Information Signals in Under-Actuated Zones},
  journal = {International journal of intelligent engineering and systems},
  year = {2025},
  volume = {18},
  number = {7},
  pages = {757--775},
  doi = {10.22266/ijies2025.0831.48},
  note = {authors not retrieved},
  keywords = {evidence}
}

@inproceedings{S2-610,
  author = {Deng, Qizhang and Ni, Xiaotian and Zou, Butong and Li, Junye and Mishra, Deepak and Seneviratne, Aruna Prasad},
  title = {AI-Enabled Wireless Sensing for Temperature Monitoring of Cold Storage Facilities},
  booktitle = {International Conference on Communications},
  year = {2025},
  pages = {6432--6437},
  doi = {10.1109/icc52391.2025.11161216},
  keywords = {evidence}
}

@inproceedings{S2-611,
  author = {Lubina, Benjamin and Sundaram, Ramakrishnan},
  title = {Advancing WiFi-based Imaging: An Approach for Real-Time Object Detection and Classification},
  booktitle = {ASEE North Central Section Conference},
  year = {2025},
  doi = {10.18260/1-2--54648},
  keywords = {evidence}
}

@inproceedings{S2-613,
  author = {Manikandan, S. K. and Angeline, M. Nisha and Suganya, V. and Chandrasekaran, Gokul},
  title = {Robust, Real-Time Respiratory Rate Estimation using Wi-Fi Channel State Information},
  booktitle = {International Conference on Multi-Agent Systems for Collaborative Intelligence (ICMSCI)},
  year = {2026},
  pages = {1225--1232},
  doi = {10.1109/icmsci67830.2026.11469453},
  keywords = {evidence}
}

@inproceedings{S2-614,
  author = {Zhevnenko, Dmitry and Makarov, Ilya and Kovalenko, Aleksandr and Чернышов, Евгений and Khrushchev, Alexandr and Mkhitarian, Artem and Makarov, Mikhail and Asyaev, Timur},
  title = {Poster Abstract: Q-Count, Single-Link Wifi CSI People Counting in Quasi-Static Offices},
  booktitle = {ACM/IEEE International Conference on Embedded Artificial Intelligence and Sensing Systems - Posters and Demos (SenSys-Adjunct)},
  year = {2026},
  pages = {49--50},
  doi = {10.1109/sensys-adjunct71932.2026.00034},
  keywords = {evidence}
}

@article{S2-616,
  author = {Wang, Sijia and Yu, Xiaomin and Hu, Yi and M, Li},
  title = {STEA-QGAMetaLoc: a method for indoor positioning based on dynamic network optimization and rapid environmental adaptation},
  journal = {Engineering Research Express},
  year = {2026},
  volume = {8},
  number = {21},
  pages = {215226},
  doi = {10.1088/2631-8695/aeb9a8},
  keywords = {evidence}
}

@article{S2-636,
  author = {Luo, Fei and Khan, Salabat and Jiang, Bin and Wu, Kaishun},
  title = {Vision Transformers for Human Activity Recognition Using WiFi Channel State Information},
  journal = {IEEE Internet of Things Journal},
  year = {2024},
  volume = {11},
  number = {17},
  pages = {28111--28122},
  doi = {10.1109/jiot.2024.3375337},
  keywords = {evidence}
}

@article{S2-637,
  author = {Reyes, Josyl Mariela R. and Ho, Ivan Wang‐Hei and Mak, Man‐Wai},
  title = {Wi-Fi CSI fingerprinting-based indoor positioning using deep learning and vector embedding for temporal stability},
  journal = {Expert Systems with Applications},
  year = {2024},
  volume = {264},
  pages = {125802},
  doi = {10.1016/j.eswa.2024.125802},
  keywords = {evidence}
}

@article{S2-638,
  author = {Singh, Vijay Kumar and Walecha, Aryan and Gera, Ashutosh and Jay, Rishabh and Bhattacharya, Arani and Maity, Mukulika},
  title = {Slim-Sense: A Resource Efficient WiFi Sensing Framework towards Integrated Sensing and Communication},
  journal = {Proceedings of the ACM on Interactive Mobile Wearable and Ubiquitous Technologies},
  year = {2025},
  volume = {9},
  number = {1},
  pages = {1--33},
  doi = {10.1145/3712271},
  keywords = {evidence}
}

@inproceedings{S2-639,
  author = {Cominelli, Marco and Gringoli, Francesco and Kaplan, Lance and Srivastava, Mani B. and Cerutti, Federico},
  title = {Accurate Passive Radar via an Uncertainty-Aware Fusion of Wi-Fi Sensing Data},
  booktitle = {International Conference on Information Fusion (FUSION)},
  year = {2023},
  pages = {1--8},
  doi = {10.23919/fusion52260.2023.10224098},
  keywords = {evidence}
}

@inproceedings{S2-640,
  author = {Cominelli, Marco and Gringoli, Francesco and Kaplan, Lance and Srivastava, Mani B. and Bihl, Trevor and Blasch, Erik and Iyer, Nandini and Cerutti, Federico},
  title = {Neuro-Symbolic Fusion of Wi-Fi Sensing Data for Passive Radar with Inter-Modal Knowledge Transfer},
  booktitle = {International Conference on Information Fusion (FUSION)},
  year = {2024},
  pages = {1--8},
  doi = {10.23919/fusion59988.2024.10706320},
  keywords = {evidence}
}

@article{S2-644,
  author = {Jung, Minyoung and Lee, Joosang and Kim, Dong-Hyun and Park, Dongjun and Kim, Taeyeon},
  title = {Implementing Wi-Fi CSI-based room-level occupancy Estimation: an experimental study in multi-zone residential environments},
  journal = {Journal of Building Engineering},
  year = {2025},
  volume = {111},
  pages = {113155},
  doi = {10.1016/j.jobe.2025.113155},
  keywords = {evidence}
}

@inproceedings{S2-646,
  author = {Almeida, Felipe Silveira de and Trindade, Eduardo Fabrício Gomes and Pettersson, Mats Ingemar and Machado, Renato and Pereira, Lourenço Alves},
  title = {Spider-Sense: Wi-Fi CSI as a Sixth Sense for Early Detection in Network Intrusion Detection Systems},
  booktitle = {Globecom},
  year = {2024},
  pages = {2437--2442},
  doi = {10.1109/globecom52923.2024.10901597},
  keywords = {evidence}
}

@article{S2-649,
  author = {Khan, Muhammad Faizan and Wang, Guojun and Zheng, Zhigao and Liu, Xiangyong},
  title = {Toward Hybrid Wi-Fi HaLow Radar CSI Coverage Estimation in Collapsed Structures},
  journal = {IEEE Transactions on Consumer Electronics},
  year = {2024},
  volume = {70},
  number = {3},
  pages = {5201--5216},
  doi = {10.1109/tce.2024.3416166},
  keywords = {evidence}
}

@inproceedings{S2-650,
  author = {Fernandes, Alison M. and Monego, Hermes Irineu Del and Chang, Bruno S. and Munaretto, Anelise and Fontes, Hélder and Campos, Rui},
  title = {Hybrid Inception-BiLSTM and SVM for Enhanced CSI-Based Human Activity Recognition},
  booktitle = {IFIP Wireless Days},
  year = {2025},
  pages = {1--5},
  doi = {10.1109/wd67713.2025.11302741},
  keywords = {evidence}
}

@inproceedings{S2-651,
  author = {Chang, Shu‐Ying and Liang, Hung-Wen and Nguyen, Van-Linh and Lin, Po‐Ching},
  title = {Seeing Without Alarming Thief: Passive WiFi Sensing for Indoor Security Monitoring},
  booktitle = {IEEE Military Communications Conference (MILCOM)},
  year = {2023},
  pages = {239--240},
  doi = {10.1109/milcom58377.2023.10356277},
  keywords = {evidence}
}

@inproceedings{S2-652,
  author = {Jain, Shreyans and Bhisikar, Yash and Ghosh, Surjya and Pierson, Timothy J. and Sen, Sougata},
  title = {SandDune: Single ANtenna Device for Detecting User’s Natural Eating Habits},
  booktitle = {IEEE International Conference on Pervasive Computing and Communications Workshops (PerCom Workshops)},
  year = {2025},
  pages = {689--692},
  doi = {10.1109/percomworkshops65533.2025.00164},
  keywords = {evidence}
}

@inproceedings{S2-653,
  author = {Bhatia, Nayan Sanjay and Kocheta, Pranay and Elliott, Russell and Kuttivelil, Harikrishna and Obraczka, Katia},
  title = {Indoor Localization using Compact, Telemetry-Agnostic, Transfer-Learning Enabled Decoder-Only Transformer},
  booktitle = {IEEE International Conference on Pervasive Computing and Communications Workshops (PerCom Workshops)},
  year = {2026},
  pages = {600--603},
  doi = {10.1109/percomworkshops68308.2026.11585338},
  keywords = {evidence}
}

@article{S2-654,
  author = {Dai, Tonghua and Khorov, Evgeny},
  title = {WiZeCSi: Toward Wi-Fi-Based Single-Link Zero-Effort Cross-Domain Gesture Recognition},
  journal = {IEEE Access},
  year = {2026},
  volume = {14},
  pages = {63579--63594},
  doi = {10.1109/access.2026.3677814},
  keywords = {evidence}
}

@inproceedings{S2-655,
  author = {Cotti, Luca and Lavazza, Luca and Cominelli, Marco and Han, Liying and Dong, Gaofeng and Gringoli, Francesco and Srivastava, Mani B. and Bihl, Trevor and Blasch, Erik P. and Brigham, Daniel O. and Combs, Kara and Kaplan, Lance and Cerutti, Federico},
  title = {Towards Causally Interpretable Wi-Fi CSI-Based Human Activity Recognition with Discrete Latent Compression and LTL Rule Extraction},
  booktitle = {International Conference on Information Fusion (FUSION)},
  year = {2026},
  pages = {1--8},
  doi = {10.23919/fusion67272.2026.11726698},
  keywords = {evidence}
}

@inproceedings{S2-656,
  author = {Cominelli, Marco and Braca, Paolo and Millefiori, Leonardo Maria and Kaplan, Lance and Srivastava, Mani B. and Gringoli, Francesco and Cerutti, Federico},
  title = {PRIVAtE: Passive Radar Interpretability using Variational Auto Encoders},
  booktitle = {IEEE International Workshop on Technologies for Defense and Security (TechDefense)},
  year = {2023},
  pages = {444--448},
  doi = {10.1109/techdefense59795.2023.10380847},
  keywords = {evidence}
}

@inproceedings{S2-657,
  author = {Lubina, Benjamin and Sundaram, Ramakrishnan},
  title = {Visualizing the Invisible: Object Detection via Wi-Fi Signal Mapping Emulation},
  booktitle = {ASEE North Central Section Conference},
  year = {2024},
  doi = {10.18260/1-2--45648},
  keywords = {evidence}
}

@inproceedings{S2-658,
  author = {Kindt, Philipp H. and Turetta, Cristian and Demrozi, Florenc and Masrur, Alejandro and Pravadelli, Graziano and Chakraborty, Samarjit},
  title = {WirelessEye - Seeing over WiFi Made Accessible},
  booktitle = {IEEE International Conference on Pervasive Computing and Communications Workshops (PerCom Workshops)},
  year = {2024},
  pages = {562--567},
  doi = {10.1109/percomworkshops59983.2024.10503162},
  keywords = {evidence}
}

@inproceedings{S2-659,
  author = {Alghisi, Giovanni Angelo and Gringoli, Francesco and Cominelli, Marco and Raza, Shabbir and Cigno, Renato Lo},
  title = {For Your Eyes Only: Bridging Privacy and Sensing in Wi-Fi Networks Through CSI Obfuscation},
  booktitle = {Mediterranean Communication and Computer Networking Conference (MedComNet)},
  year = {2025},
  pages = {1--6},
  doi = {10.1109/medcomnet65822.2025.11103523},
  keywords = {evidence}
}

@misc{S2-661,
  author = {Bhatia, Nayan Sanjay and Obraczka, Katia},
  title = {Transforming Decoder-Only Transformers for Accurate WiFi-Telemetry Based Indoor Localization},
  howpublished = {arXiv (Cornell University)},
  year = {2025},
  doi = {10.48550/arxiv.2505.15835},
  eprint = {2505.15835},
  eprinttype = {arXiv},
  note = {arxiv id taken from the arXiv DOI of the record},
  keywords = {evidence}
}

@misc{S2-662,
  author = {Cheng, Jiang, and Yihe, Yan, and Yanxiang, Wang, and Chou, Chun Tung and Wen, Hu,},
  title = {Scale What Counts, Mask What Matters: Evaluating Foundation Models for Zero-Shot Cross-Domain Wi-Fi Sensing},
  howpublished = {arXiv (Cornell University)},
  year = {2025},
  doi = {10.48550/arxiv.2511.18792},
  eprint = {2511.18792},
  eprinttype = {arXiv},
  note = {arxiv id taken from the arXiv DOI of the record},
  keywords = {evidence}
}

@article{S2-664,
  author = {Lin, We-Ling and Chen, Li-Syuan and Ou, Jun-Jia},
  title = {Human flow detection using CSI technology combined with STFT and machine learning},
  journal = {International Journal of Applied Science and Engineering},
  year = {2025},
  volume = {22},
  number = {1},
  pages = {1--10},
  doi = {10.6703/ijase.202503\_22(1).001},
  keywords = {evidence}
}

@inproceedings{S2-665,
  author = {Zheng, Junru and Liang, Sihan and Li, Wenlin and Sun, Gaofei and Xian, Xiaobing},
  title = {CSI-Cro: A Cross-Domain Sign Language Recognition System Based on Dual-Attention Feature Decoupled Network},
  booktitle = {Lecture notes in computer science},
  year = {2025},
  pages = {13--24},
  doi = {10.1007/978-981-96-8728-2\_2},
  keywords = {evidence}
}

@inproceedings{S2-666,
  author = {Waddar, Rohit and Patil, Anchal Aravind and Korimath, Gangadharayya and Kalyani, Rohit and Shirol, Suhas B. and Iyer, Nalini C.},
  title = {ESP32-Driven Real-Time Indoor Localization Using Wi-Fi RSSI and a Simple Path Loss Model},
  booktitle = {International Conference on Emerging Technologies in Computing and Communication (ETCC)},
  year = {2025},
  pages = {1--6},
  doi = {10.1109/etcc65847.2025.11108539},
  keywords = {evidence}
}

@inproceedings{S2-667,
  author = {Zandi, Rojin and Behzad, Kian and Mordad, Maral and Salehinejad, Hojjat and Siami, Milad},
  title = {Robotic Surveillance with Channel State Information for Object Tracking and Counting},
  booktitle = {IEEE International Symposium on Personal, Indoor and Mobile Radio Communications (PIMRC)},
  year = {2025},
  pages = {1--6},
  doi = {10.1109/pimrc62392.2025.11275155},
  keywords = {evidence}
}

@inproceedings{S2-669,
  author = {Soeharwinto, Soeharwinto and Efendi, Syahril and Fahmi, Fahmi and Budiman, Mohammad Andri},
  title = {A Study of Spectrogram-based Convolutional Neural Network for Jamming Attack Detection in IEEE 802.11 WLANs},
  booktitle = {International Conference on Electrical, Telecommunication and Computer Engineering (ELTICOM)},
  year = {2025},
  pages = {33--39},
  doi = {10.1109/elticom67568.2025.11335859},
  keywords = {evidence}
}

@inproceedings{S2-671,
  author = {Jain, Shreyans and Robinson, Thomas and Ghosh, Surjya and Pierson, Timothy J. and Sen, Sougata},
  title = {CSIWatch: Detecting Eating Activity Using CSI Data From a Smartwatch Worn on the Non-Dominant hand},
  booktitle = {IEEE International Conference on Pervasive Computing and Communications Workshops (PerCom Workshops)},
  year = {2026},
  pages = {1--6},
  doi = {10.1109/percomworkshops68308.2026.11585336},
  keywords = {evidence}
}

@inproceedings{S2-693,
  author = {Hu, Jingyang and Wang, H. and Zheng, Tianyue and Hu, Jingzhi and Chen, Zhe and Jiang, Hongbo and Luo, Jun},
  title = {Password-Stealing without Hacking: Wi-Fi Enabled Practical Keystroke Eavesdropping},
  booktitle = {ACM SIGSAC Conference on Computer and Communications Security (CCS)},
  year = {2023},
  pages = {239--252},
  doi = {10.1145/3576915.3623088},
  keywords = {evidence}
}

@article{S2-694,
  author = {Hu, Jingyang and Jiang, Hongbo and Chen, Siyu and Zhang, Qibo and Xiao, Zhu Qiang and Liu, Daibo and Liu, Jiangchuan and Li, Bo},
  title = {WiShield: Privacy Against Wi-Fi Human Tracking},
  journal = {IEEE Journal on Selected Areas in Communications},
  year = {2024},
  volume = {42},
  number = {10},
  pages = {2970--2984},
  doi = {10.1109/jsac.2024.3414597},
  keywords = {evidence}
}

@inproceedings{S2-695,
  author = {Li, Xin and Wang, H. and Chen, Zhe and Jiang, Zhiping and Luo, Jun},
  title = {UWB-Fi: Pushing Wi-Fi towards Ultra-wideband for Fine-Granularity Sensing},
  booktitle = {International Conference on Mobile Systems, Applications, and Services},
  year = {2024},
  pages = {42--55},
  doi = {10.1145/3643832.3661889},
  keywords = {evidence}
}

@inproceedings{S2-696,
  author = {Luo, Jun and Cao, Hangcheng and Jiang, Hongbo and Yang, Yanbing and Chen, Zhe},
  title = {MIMOCrypt: Multi-User Privacy-Preserving Wi-Fi Sensing via MIMO Encryption},
  booktitle = {IEEE Symposium on Security and Privacy (S\&P)},
  year = {2024},
  pages = {2812--2830},
  doi = {10.1109/sp54263.2024.00025},
  keywords = {evidence}
}

@article{S2-697,
  author = {Wei, Zhongcheng and Chen, Wei and Ning, Shuli and Lin, Weidong and Li, Nan and Lian, Bin and Sun, Xiang and Zhao, Jijun},
  title = {A Survey on WiFi-based Human Identification: Scenarios, Challenges, and Current Solutions},
  journal = {ACM Transactions on Sensor Networks},
  year = {2024},
  volume = {21},
  number = {1},
  pages = {1--32},
  doi = {10.1145/3708323},
  keywords = {evidence}
}

@article{S2-698,
  author = {He, Yinghui and Liu, Jianwei and Li, Mo and Yu, Guanding and Han, Jinsong},
  title = {Forward-Compatible Integrated Sensing and Communication for WiFi},
  journal = {IEEE Journal on Selected Areas in Communications},
  year = {2024},
  volume = {42},
  number = {9},
  pages = {2440--2456},
  doi = {10.1109/jsac.2024.3413955},
  keywords = {evidence}
}

@article{S2-701,
  author = {Chen, Siyu and Jiang, Hongbo and Hu, Jingyang and Zheng, Tianyue and Wang, Mengyuan and Xiao, Zhu Qiang and Liu, Daibo and Luo, Jun},
  title = {Echoes of Fingertip: Unveiling POS Terminal Passwords Through Wi-Fi Beamforming Feedback},
  journal = {IEEE Transactions on Mobile Computing},
  year = {2024},
  volume = {24},
  number = {2},
  pages = {662--676},
  doi = {10.1109/tmc.2024.3465564},
  keywords = {evidence}
}

@inproceedings{S2-703,
  author = {Hu, Jingyang and Jiang, Hongbo and Zheng, Tianyue and Hu, Jingzhi and Wang, H. and Cao, Hangcheng and Chen, Zhe and Luo, Jun},
  title = {M 2 -Fi: Multi-person Respiration Monitoring via Handheld WiFi Devices},
  booktitle = {IEEE Conference on Computer Communications (INFOCOM)},
  year = {2024},
  pages = {1221--1230},
  doi = {10.1109/infocom52122.2024.10621199},
  keywords = {evidence}
}

@article{S2-704,
  author = {Song, Wenchao and Wang, Zhu and Guo, Yifan and Sun, Zhuo and Ren, Zhihui and Chen, Chao and Guo, Bin and Yu, Zhiwen and Zhou, Xingshe and Zhang, Daqing},
  title = {FinerSense: A Fine-Grained Respiration Sensing System Based on Precise Separation of Wi-Fi Signals},
  journal = {IEEE Transactions on Mobile Computing},
  year = {2024},
  volume = {24},
  number = {5},
  pages = {3703--3718},
  doi = {10.1109/tmc.2024.3514311},
  keywords = {evidence}
}

@inproceedings{S2-705,
  author = {Xiao, Rui and Chen, Xiankai and He, Yinghui and Han, Jun and Han, Jinsong},
  title = {Lend Me Your Beam: Privacy Implications of Plaintext Beamforming Feedback in WiFi},
  booktitle = {Network and Distributed System Security Symposium},
  year = {2025},
  doi = {10.14722/ndss.2025.240005},
  keywords = {evidence}
}

@inproceedings{S2-708,
  author = {Xu, Mingming and He, Yinghui and Li, Xin and Hu, Jingzhi and Chen, Zhe and Xiao, Fu and Luo, Jun},
  title = {Beamforming made Malicious: Manipulating Wi-Fi Traffic via Beamforming Feedback Forgery},
  booktitle = {ACM Annual International Conference on Mobile Computing and Networking (MobiCom)},
  year = {2024},
  pages = {908--922},
  doi = {10.1145/3636534.3690669},
  keywords = {evidence}
}

@article{S2-713,
  author = {Wang, Meng and Huang, Jinyang and Zhang, Xiang and Liu, Zhi and Li, Meng and Zhao, Peng and Yan, Huan and Sun, Xiao Na and Dong, Mianxiong},
  title = {Target-Oriented WiFi Sensing for Respiratory Healthcare: From Indiscriminate Perception to In-Area Sensing},
  journal = {IEEE Network},
  year = {2024},
  volume = {39},
  number = {5},
  pages = {201--208},
  doi = {10.1109/mnet.2024.3518514},
  keywords = {evidence}
}

@inproceedings{S2-714,
  author = {Chen, Siyu and Jiang, Hongbo and Xiong, Jie and Hu, Jingyang and Wang, Penghao and Liu, Chao and Xiao, Zhu Qiang and Li, Bo},
  title = {BeamCount: Indoor Crowd Counting Using Wi-Fi Beamforming Feedback Information},
  booktitle = {ACM International Symposium on Theory, Algorithmic Foundations, and Protocol Design for Mobile Networks and Mobile Computing (MobiHoc)},
  year = {2024},
  pages = {1--10},
  doi = {10.1145/3641512.3686361},
  keywords = {evidence}
}

@article{S2-717,
  author = {Wang, H. and Li, Xin and Li, Jiachun and Zhu, Haojin and Luo, Jun},
  title = {VR-Fi: Positioning and Recognizing Hand Gestures via VR-Embedded Wi-Fi Sensing},
  journal = {IEEE Transactions on Mobile Computing},
  year = {2025},
  volume = {24},
  number = {9},
  pages = {8287--8300},
  doi = {10.1109/tmc.2025.3557561},
  keywords = {evidence}
}

@inproceedings{S2-718,
  author = {Li, Xin and He, Yinghui and Luo, Jun},
  title = {μCeiver-Fi: Exploiting Spectrum Resources of Multi-Link Receiver for Fine-Granularity Wi-Fi Sensing},
  booktitle = {ACM Annual International Conference on Mobile Computing and Networking (MobiCom)},
  year = {2025},
  pages = {1045--1059},
  doi = {10.1145/3680207.3765263},
  keywords = {evidence}
}

@article{S2-720,
  author = {Liu, Yu and Hu, Jingyang and Jiang, Hongbo and Yang, Kehua and Zhang, Wei and Qin, Zheng},
  title = {CSID: Enhancing Wi-Fi Based Gait Recognition via Adversarial Learning},
  journal = {IEEE Transactions on Mobile Computing},
  year = {2025},
  volume = {24},
  number = {11},
  pages = {12076--12087},
  doi = {10.1109/tmc.2025.3583946},
  keywords = {evidence}
}

@article{S2-721,
  author = {Li, Xin and Hu, Jingzhi and Wang, Hongbo and Chen, Zhe and Luo, Jun},
  title = {Enabling Ultra-Wideband Wi-Fi Sensing via Sparse Channel Sampling},
  journal = {IEEE Journal on Selected Areas in Communications},
  year = {2025},
  volume = {43},
  number = {11},
  pages = {3782--3795},
  doi = {10.1109/jsac.2025.3584510},
  keywords = {evidence}
}

@inproceedings{S2-722,
  author = {Fan, Long and He, Yinghui and Xie, Lei and Zhang, Serene and Luo, Jun},
  title = {Sense with Polyface Mirror: Enhancing Wi-Fi Sensing Diversity via Programmable Metasurfaces},
  year = {2026},
  pages = {214--228},
  doi = {10.1145/3774906.3800469},
  note = {venue not retrieved},
  keywords = {evidence}
}

@inproceedings{S2-723,
  author = {Chen, Siyu and Jiang, Hongbo and Hu, Jingyang and Xiao, Zhu Qiang and Liu, Daibo},
  title = {Silent Thief: Password Eavesdropping Leveraging Wi-Fi Beamforming Feedback from POS Terminal},
  booktitle = {IEEE Conference on Computer Communications (INFOCOM)},
  year = {2024},
  pages = {321--330},
  doi = {10.1109/infocom52122.2024.10621321},
  keywords = {evidence}
}

@inproceedings{S2-724,
  author = {Jia, Songming and Lu, Yan and Liu, Bin and Zhang, Xiang and Zhao, Peng and Tang, Xinmeng and Wei, Yelin and Huang, Jinyang and Yan, Huan and Liu, Zhi},
  title = {Breaking Coordinate Overfitting: Geometry-Aware WiFi Sensing for Cross-Layout 3D Pose Estimation},
  booktitle = {ACM Annual International Conference on Mobile Computing and Networking (MobiCom)},
  year = {2026},
  pages = {407--424},
  doi = {10.1145/3795866.3796697},
  keywords = {evidence}
}

@article{S2-727,
  author = {Sun, Yimiao and Zhou, Qun Yan and Chen, Yulong and Gu, Jiaming and Cheng, Qiang and He, Yuan},
  title = {Metasurface-Enabled Multi-Target WiFi Sensing},
  journal = {IEEE Transactions on Mobile Computing},
  year = {2025},
  volume = {25},
  number = {3},
  pages = {3985--3997},
  doi = {10.1109/tmc.2025.3620409},
  keywords = {evidence}
}

@article{S2-728,
  author = {He, Yinghui and Xu, Mingming and Chen, Zhe and Xiao, Fu and Luo, Jun},
  title = {Beamforming-Enabled Integrated Sensing and Communication Over Commodity Multi-User Wi-Fi},
  journal = {IEEE Transactions on Mobile Computing},
  year = {2026},
  volume = {25},
  number = {8},
  pages = {12370--12384},
  doi = {10.1109/tmc.2026.3672117},
  keywords = {evidence}
}

@article{S2-731,
  author = {Haque, Khandaker Foysal and Zhang, Milin and Meneghello, Francesca and Restuccia, Francesco},
  title = {Si-FI: Learning the Beamforming Feedback for Simultaneous Multi-Subject Sensing},
  journal = {Computer Networks},
  year = {2025},
  volume = {275},
  pages = {111907},
  doi = {10.1016/j.comnet.2025.111907},
  keywords = {evidence}
}

@article{S2-732,
  author = {Al-Rajab, Murad M. and Qassem, Kamel and Seyam, Sara M. and Hamadi, Youssef Al and Al-Dubaisi, Ahmed Hadi and Mallat, Jihad and Lu, Joan and Ellahham, Samer H. and Sawsaa, Ahlam F. and Zraiqat, Shadi Al},
  title = {Artificial intelligence-enhanced CSI-based Wi-Fi sensing for non-contact vital sign monitoring: a systematic review},
  journal = {PeerJ Computer Science},
  year = {2026},
  volume = {12},
  pages = {e3375},
  doi = {10.7717/peerj-cs.3375},
  keywords = {evidence}
}

@article{S2-733,
  author = {Chen, Xingcan and Li, Chenglin and Meng, Wei and Xiao, Wendong},
  title = {WiDeFus: A Wi-Fi-Based Lightweight Human Activity Recognition via CSI Component Decomposition and Adaptive Feature Fusion},
  journal = {IEEE Transactions on Cognitive Communications and Networking},
  year = {2026},
  volume = {12},
  pages = {6237--6246},
  doi = {10.1109/tccn.2026.3660764},
  keywords = {evidence}
}

@article{S2-734,
  author = {Kong, Ruiqi and Chen, He},
  title = {CIRSense: Rethinking WiFi Sensing With Channel Impulse Response},
  journal = {IEEE Transactions on Mobile Computing},
  year = {2026},
  volume = {25},
  number = {9},
  pages = {14467--14481},
  doi = {10.1109/tmc.2026.3678326},
  keywords = {evidence}
}

@article{S2-735,
  author = {Huang, Lei and He, Yinghui and Yu, Guanding and Wang, Jianfeng and Luo, Haiyan},
  title = {ISAC-Oriented Beamforming Feedback Design and Optimization for WiFi Systems},
  journal = {IEEE Internet of Things Journal},
  year = {2025},
  volume = {12},
  number = {12},
  pages = {21068--21081},
  doi = {10.1109/jiot.2025.3545946},
  keywords = {evidence}
}

@inproceedings{S2-736,
  author = {Chen, Hao and Wang, Penghao and Hong, Feng and Guo, Zhongwen and Liu, Chao},
  title = {BEyes: Unseen Eyes Snooping Pattern Lock via BFI},
  booktitle = {IEEE International Conference on Distributed Computing Systems (ICDCS)},
  year = {2025},
  pages = {122--132},
  doi = {10.1109/icdcs63083.2025.00021},
  keywords = {evidence}
}

@article{S2-737,
  author = {Li, Rong and Deng, Tao and Feng, Siwei and Huang, He and Jia, Juncheng and Yuan, Di and Li, Keqin},
  title = {WECAR: An End-Edge Collaborative Inference and Training Framework for WiFi-Based Continuous Human Activity Recognition},
  journal = {ACM Transactions on Sensor Networks},
  year = {2026},
  volume = {22},
  number = {3},
  pages = {1--24},
  doi = {10.1145/3799718},
  keywords = {evidence}
}
```
