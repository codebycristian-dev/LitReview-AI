# InputGatedEvidence.md — SDR-based spectrum sensing, RF-EMF exposure measurement, and adaptive indoor electromagnetic field mapping in dense IoT environments

Run `sdr-rfemf-2026` · skill `literature-review-engine` v2.0.0 · deliverable under §7 of the
same document. One file, six numbered sections.

---

## 1. Protocol

### 1.1 Completion status, verification mode, state medium and scope

| Field | Value |
|---|---|
| `completion_status` | **`PROTOCOL_PARTIAL`** |
| Why not `PROTOCOL_MET` | **91 of the 124 records advanced to stage 2 remain `unresolved`** because no full text could be obtained for them. That is **25.8 % of the 353 unique title/abstract-screened studies** against an approved `bounded_limits` operational tolerance of 10 % (35 records), an overage of **56 records**. An exceeded operational tolerance is an unmet effort obligation even though every acquisition route available in this environment was tried and exhausted (R-3.1-19). The run therefore cannot be labelled `PROTOCOL_MET`, and no statement in this document may be read as a description of the field. |
| Why not `PROTOCOL_MET_BOUNDED` | Bounded items exist, but one of them (the unresolved-eligibility fraction) exceeds its limit, and effort obligations remain open (depth, retraction checks, retrieval delta after amendment A1). |
| `verification_mode` (`structural_verification`) | `machine` |
| `source_claim_check` | `not_independently_checked` |
| `scientific_interpretation_check` | `not_independently_checked` |
| `semantic_assessment` (SI-01) | Not integrated: SI-01 is optional (§5.1.2) and was not requested. No model-assessed claim appears in this document; model assessment is never independent checking. |
| State medium | `file` — working state in `v2/runs/sdr-rfemf-2026/state.json`; the state is not part of this deliverable (R-3.1-03, R-7-40). |
| Scope line (`machine`) | `C01 C02 C03 C04 C05 C06 C07 C08 C09 C10 C11 C12 C13 C14 C15 C16 C17 C18` — machine validation of the working state with `v2/tools/enforce_state.py` 1.0.0, latest run reporting **17 pass, 0 fail, 1 not applicable (C10)**, `state_valid` true, derived `completion_status` `PROTOCOL_PARTIAL`. Scope: SDR-based spectrum sensing, RF-EMF exposure measurement, and adaptive indoor electromagnetic field mapping in dense IoT environments; subtopics *SDR sensing and RF-EMF metrological quantification*; *Machine-learning-assisted RF-EMF and spectrum sensing in dense IoT deployments*; *RF-EMF interior mapping and selective sampling*; window 2019–2026, English, `standard` profile, no contexts. |

The validator performs mechanical checks only: state structure, reconciliation arithmetic,
accounting identities and recorded gate evidence. It performs no retrieval, no screening
judgment, no factual verification and no independent review (R-3.1-65/66).

**Gate outcomes.** G0 passed; G1 passed (all 21 mandatory coverage cells met from executed
queries); G2 passed (every one of the 124 advanced records carries a terminal disposition);
G3 passed (one DELTA record per included paper, structurally verified); G4 passed (tree and
synthesis §5.3 conditions); **G5 not passed** — it is the delivery gate this document is
submitted for, and no output was deliverable before it. `state_valid` and
`completion_status` are independent results (R-3.1-22): the state is internally consistent
and the protocol is still only partially executed.

### 1.2 Unmet obligations

Thirteen obligations are recorded in the working state: twelve effort obligations and one
bounded item. The bounded item is within its limit; **the exceeded tolerance is listed
first** and is what determines the status.

**Effort obligations** (each can be met by more work with the same tools):

1. **`O-UNRESOLVED-TOLERANCE` (R-3.1-19) — exceeded limit.** `bounded_limits` is exceeded:
   91 unresolved of 353 unique screened studies = 25.78 % (0.2578 before any rounding), against
   an approved `max_fraction` of 0.10 = 35 permitted records. The overage is 56 records. Every
   one of the 91 carries `unresolved_impact = indeterminate`, which is a missingness label, not
   a judgement about the study. Per-record routes are preserved in `access-audit.tsv` and
   per-attempt outcomes in `fulltext/fetch-log.tsv`.
2. **`O-FULLTEXT-ACCESS` (R-3.1-61).** 33 of the 124 advanced records are held as full text and
   text-extractable; 91 are not: 26 publisher bot gates (HTTP 403 on IEEE Xplore and MDPI),
   9 with no derivable URL from a title search, 4 HTTP 404, 20 with no open copy recorded by the
   index, 30 with no index record and therefore unchecked. Phase 2 was bound to code fields for
   these records as `Not accessed` rather than infer them, and to use the missingness label
   rather than `Inadequate` in the appraisal.
3. **`O-Q-S1-01-DEPTH` (R-4.2-27).** The subtopic-1 OpenAlex coverage query screened 99 of 3 415
   observable hits; the `per_query_stop` counter of 20 consecutive no-yield hits did not fire,
   so its screening depth is open effort, not a saturation stop.
4. **`O-Q-S1-01-WINDOW-DELTA` (R-4.2-19).** Amendment A1 widened the window to 2019–2026 after
   that query had run with the 2022 filter, so 2019–2021 is not retrieved on that source for
   branch 1. Re-running the coverage query with the widened filter is outstanding.
5. **`O-Q-S2-AMENDMENT-DELTA` (R-4.2-19).** The five subtopic-2 coverage queries ran under the
   wording superseded by amendment A3, and the 65 stage-1 exclusions on that branch were decided
   against that wording and were not re-screened. Two narrowed queries (`Q-S2-06`, `Q-S2-07`)
   subsequently ran under the amended wording; two contingency slots remain unspent.
6. **`O-Q-S3-02-DEPTH` (R-4.2-22).** The subtopic-3 Crossref coverage query screened the 20-row
   relevance-ordered window it requested and stopped there (peak 10 consecutive no-yield
   records): neither a `no_yield_limit` stop nor a saturation finding, so deeper ordered coverage
   is open effort.
7. **`O-Q-S3-03-DEPTH` (R-4.2-22).** The subtopic-3 arXiv coverage query screened the 20 entries
   it requested (peak 7 consecutive no-yield entries); 319 ordered entries remained observable,
   so the window size, not saturation, ended screening.
8. **`O-ELIGIBILITY-RULE` (R-3-19).** The eligibility clause "directly addresses the question
   within the scope" was made explicit during retrieval (eligible work measures or monitors the
   RF environment — field/EMF measurement, calibration, uncertainty, spectrum monitoring as
   measurement — or builds exposure maps and sampling for them). Dispositions taken before that
   note used a looser reading and have not all been given the consistency pass.
9. **`O-RETRACTION-UNCHECKED` (R-4.3-10).** **Twelve of the 29 included studies carry
   `retraction: unchecked`**, because their identifiers came from publisher-round web search with
   no index record to query the retraction flag: **S0118, S0122, S0124, S0139, S0145, S0150,
   S0297, S0306, S0308, S0323, S0324, S0367.** `unchecked` is not `retracted`, so they remain
   included and the check stays open for them.
10. **`O-PENDING-COVERAGE` (R-4.2-19).** All 21 mandatory coverage cells are met (branch 1: 8,
    branch 2: 5, branch 3: 8). Remaining retrieval debt is depth, not coverage; see items 3–7.
11. **`O-SUBTOPIC-2-YIELD` (R-4.2-21) — superseded.** The three original subtopic-2 coverage
    queries added no yield and the §4.2 heuristic saturation indicator was never satisfied (it
    also requires a narrowed query adding an approved method family to the subtopic's own terms).
    Superseded by amendment A3; the wording delta is carried by item 5.
12. **`O-SUBTOPIC-2-ZERO` (R-3.19) — superseded and partly resolved.** Under the superseded
    wording the branch produced zero eligible studies across 65 screened hits; amendment A3
    reworded the branch, and two narrowed queries now advance 20 records, of which 2 are
    included and 18 unresolved.

**Bounded item** (a shortfall the approved protocol or the environment limits; listed because
every bounded item must stay visible, R-3.1-35):

- **`O-CROSSREF-VERIFY` (R-4.3-07) — within limit.** Crossref carries the retraction check and,
  after amendment A2, also class-I retrieval. It exposes a corpus-scale total-results counter
  only. The three Crossref queries therefore record the observed corpus-scale totals
  (`Q-S1-08` 1 220 413 unscreened of 1 220 433; `Q-S2-02` 1 987 462 of 1 987 482; `Q-S3-02`
  26 713 of 26 733): the counters are observable because the source is declared `ordered_counts`,
  and they are operationally meaningless as a screening-depth remainder. The obligation's own
  text, written before those totals were re-observed, still describes the field as
  `not observable`; the recorded counters in §1.8 are the authoritative observation.

**Two further items are reported here because they carry no obligation ID in the working state
and must not be silently omitted:**

- **`G5` is not passed.** It is the delivery gate, it can only pass on a validated output, and
  this document is the object of that validation.
- **The §4.6 citation-chasing trigger evaluation was never recorded.** `chase.per_subtopic`
  holds `undetermined` for all three branches with no evaluation reason, `chase.rounds = 0` and
  no seeds. No chasing round is therefore claimed as "not triggered" — the trigger decision
  itself is the open item, and it is an effort item of the same kind as item 3.

### 1.3 Recorded limits (items that do not change the status, R-7-26)

- **Access level:** all 29 included papers are `FULL_TEXT`. Of the 353 screened records, 85 are
  `ABSTRACT_ONLY` and 235 `METADATA_ONLY`; those access levels bound what any value in this review
  could have been read from (I5).
- **Years** are taken from the indexing record or the version read; they are identifier-derived
  in the sense that no publisher page was opened to confirm them. Where an identifier's own year
  differs from the index year the index year is reported.
- **Authors:** full author lists were not retrieved. The table gives the first author's family
  name as recorded in the version read (the short form used in the tree), followed by `et al.`
- **Venues:** recorded at publisher-host granularity where the index did not carry a journal
  title (`Frontiers`), and at journal granularity where it did. No venue was reconstructed from
  memory.
- **Titles** are reproduced exactly as the indexing record carries them, including seven
  all-lower-case titles; none was re-cased, expanded or reconstructed.
- **Publication types** are the indexing record's type; **peer-review status** is reported as a
  separate field derived from type and version read, never merged with it (I4).
- **Reviewer and verification mode:** machine structural validation plus model judgement only.
  No independent reviewer, no dual screening, no formal risk-of-bias scoring and no effect-size
  pooling were performed, and none is claimed (R-1-07).
- **No content re-reading is claimed.** The DELTA records were produced from the acquired full
  texts and were structurally verified (one file per included study, five DELTA fields, three
  appraisal labels from the permitted set, section-level locators inside the 250-word cap, and
  every locator in the stage-2 disposition file checked as a literal substring of its source
  text). Re-reading the papers against those records was **not** performed by the parent.
- **State scope line:** the state's own `verification.scope_line` string quotes the G0 validator
  run (`report-g0.txt`) while the latest run is `report-g4.txt`; the check set is identical
  (`C01`–`C18`), and the counts reported in §1.1 are those of the latest run.
- **Crossref counters** are corpus-scale relevance totals (§1.2); they support no statement about
  how much of a corpus was screened.
- **Depth windows:** every ordered-source query screened a page-sized window by design; window
  boundaries are listed per query in §1.8 and are not saturation findings.
- **Tree tiers:** no `[A]` anchors and no `[G]` grey-literature entries are placed. No backward
  citation chasing or targeted lookup of a named foundational work was performed, and the
  class-G retrievals (ITU-R, ETSI) sit among the 91 unresolved records.
- **No citation-data source is declared**, so no statement about influential works is made
  (R-5.2-07).
- **Branch labels are retrieval lenses, not eligibility conditions.** S0253 (street-level
  outdoor data) sits in the interior-mapping branch and S0367 (no learning component) in the
  machine-learning branch, because the frozen eligibility rule is question-level.
- **No frequency bound is declared** in the frozen protocol. S0324 measures 220 Hz–14 kHz
  magnetic flux density, i.e. intermediate frequency rather than radio frequency; no clause
  excludes it, so it is included and this gap is recorded rather than repaired here.
- **One internal contradiction is carried, not resolved:** the S0021 record cites
  "t = 0.14 … p < 0.01", a pair that cannot both hold; the t value still supports the paper's
  non-difference conclusion.
- **Section character cap:** none set; no section was condensed for length.

### 1.4 Approved scope, and the three amendments

The question is the requester's, verbatim: *"SDR-based spectrum sensing, RF-EMF exposure
measurement, and adaptive indoor electromagnetic field mapping in dense IoT environments."*
Three subtopics define the three level-1 branches, in the requester's order: **S1** *SDR sensing
and RF-EMF metrological quantification*; **S2** *Machine-learning-assisted RF-EMF and spectrum
sensing in dense IoT deployments*; **S3** *RF-EMF interior mapping and selective sampling*. No
contexts and no exclusions were declared, so coverage is three cells, one per subtopic.

Amendments under §4.5, each approved by the requester:

| # | What changed | Why, and what it cost |
|---|---|---|
| **A1** | `publication_window` 2022–2026 → **2019–2026** | Five of 24 class-P hits excluded only by the window were the SDR-for-exposure foundation. Five records were re-screened from `window` to stage 2 (S0101, S0102, S0117, S0120, S0121); two (2015, 2017) stay out. Cost: `Q-S1-01` had already run with the 2022 filter, so **2019–2021 is not retrieved on OpenAlex for branch 1** (`O-Q-S1-01-WINDOW-DELTA`). |
| **A2** | Class-I source **Semantic Scholar → Crossref** | Semantic Scholar answered HTTP 429 on its branch-1 coverage query and on one bounded retry. The substitution is one-for-one, so the §4.2 ceilings are unchanged (12/9/12 = 33). Crossref also carries the retraction check. |
| **A3** | Subtopic 2 reworded: *"Cooperative sense and machine learning in dense IoT"* → **"Machine-learning-assisted RF-EMF and spectrum sensing in dense IoT deployments"** | Under the old wording the branch produced zero eligible studies: the 65 screened hits were cognitive-radio detection and classification, which the explicit eligibility rule excludes. The new wording keeps machine learning and spectrum sensing but binds them to RF-EMF measurement, exposure estimation or field characterisation. Cost: the five branch-2 coverage queries ran under the superseded wording, the 65 exclusions were not re-screened, and two narrowed queries under the new wording are the only retrieval that exercised it. |

No other frozen field changed; no amendment relaxed an invariant, the eligibility rule, the
uncertainty rule or the source-grounding rule.

### 1.5 Execution profile, waivers and sources by class

Profile **`standard`** (default): at least one class-I and one class-P source, a class-G source
when demonstrably relevant, citation chasing `conditional`, coverage and `query_budget` computed
with the §4.2 formula, publisher-family distribution disclosed as a diagnostic (not binding).
`source_diversity` is `≥ 3` publisher families with no family above 60 % with ≥ 5 included
studies — diagnostic under this profile and satisfied (§1.7). `max_papers`: **no cap**, so no
eligible record was dropped by a cap. `per_query_stop` 20; `bounded_limits` 0.10;
`taxonomy_mode` `landscape`; `anchors_per_leaf` ≤ 2; `context_per_branch` ≤ 3.

| Source | Class | Route | `retrieval_observability` | Status |
|---|---|---|---|---|
| OpenAlex | I | direct API | `ordered_counts` | Used, 11 queries |
| Crossref | I | direct API | `ordered_counts` | Used, 4 queries (class-I retrieval after A2; also the retraction route) |
| arXiv | P | direct API | `ordered_counts` | Used, 3 queries |
| IEEE Xplore | P | web search restricted to domain | `partial` | Used, 3 queries |
| MDPI | P | web search restricted to domain | `partial` | Used, 3 queries |
| Frontiers | P | web search restricted to domain | `partial` | Used, 2 queries |
| ITU-R (SM series) | G | web search restricted to domain | `partial` | Used, 2 queries |
| ETSI (EMF exposure standards) | G | web search restricted to domain | `partial` | Used, 2 queries |
| Semantic Scholar | I | direct API | `ordered_counts` | **Left the planned set under A2** (HTTP 429 on the coverage query and one bounded retry); not a waivered class |

**Waived classes: none.** Every class of §4.1 has at least one executed source, and both planned
class-G sources (ITU-R, ETSI) were queried for the two branches they apply to. No class was
waived, and no source declared `retrieval_observability: none`. Declared levels are frozen at G0.
A counter a `partial` source does not expose is a bounded item; no such counter is estimated
anywhere in this document (R-7-32).

### 1.6 Citation chasing

Approved mode: **`conditional`**, one round maximum. Trigger decisions by subtopic:

| Subtopic | Recorded trigger decision | Seeds | Chasing run |
|---|---|---|---|
| S1 | `undetermined` — pending a §4.6 evaluation | none | no |
| S2 | `undetermined` — pending a §4.6 evaluation; no evaluation ran for either wording | none | no |
| S3 | `undetermined` — pending a §4.6 evaluation | none | no |

**Limitation, stated plainly:** no §4.6 trigger evaluation was recorded, so the review cannot
report "not triggered" for any branch. `chase.rounds = 0`, no seeds were defined, and therefore
no required chase seed is outstanding — but the trigger decision is an open item (§1.2). Because
chasing did not run, no `[A]` anchor or `[X]` adjacent work was obtained by backward citation
from included papers, and the single `[X]` in the tree comes from a record excluded at full text.

### 1.7 Publisher-family distribution of the included studies

One line, as required (R-7-02): **IEEE 8, arXiv (preprint only) 7, Frontiers 5, Springer 3,
IAES/IJECE 2, ACM 1, Research Square 1, Computer Design Systems (Lviv Polytechnic) 1, URSI 1 —
29 included studies.** The largest family is 8/29 = 27.6 %, below the 60 % diagnostic ceiling;
the binding rule does not apply under the `standard` profile. Family is assigned to the
registrant of the DOI where one exists (so S0092 counts as IEEE, S0264 as IEEE, S0047 and S0253
as preprint servers) and to the host of the version read otherwise.

### 1.8 Search provenance and per-query summary

One row per executed distinct query; no query was reused from an earlier run
(`reuse_list` empty, `R-7-51` n/a). Dates are 2026; routes are `direct` (API) or `web_search`
(restricted-domain). "Screened" is the observed count of results screened in source order;
"observable unscreened" is what the declared level exposes and the run did not screen. Where the
declared level exposes no counter, the cell reads `not observable (partial)`.

| ID | Exact query string | Sub. | Source | Date | Route | Screened | Observable unscreened | Stop reason |
|---|---|---|---|---|---:|---|---:|---|
| Q-S1-01 | software defined radio spectrum sensing electromagnetic field exposure measurement | S1 | OpenAlex | 2026-11-14 | direct | 99 | 3 315 | in progress: `no_yield_limit` not reached (peak 5 consecutive no-yield) |
| Q-S1-02 | site:ieeexplore.ieee.org software defined radio electromagnetic field exposure measurement spectrum sensing 2023 | S1 | IEEE Xplore | 2026-11-14 | web_search | 8 | not observable (partial) | 8 visible results screened; no ordered list or count exposed |
| Q-S1-03 | site:mdpi.com SDR based electromagnetic field exposure measurement indoor sensor | S1 | MDPI | 2026-11-14 | web_search | 8 | not observable (partial) | 8 visible results screened; no ordered list or count exposed |
| Q-S1-04 | site:frontiersin.org radiofrequency electromagnetic field exposure measurement indoor mapping 5G | S1 | Frontiers | 2026-11-14 | web_search | 8 | not observable (partial) | 8 visible results screened; no ordered list or count exposed |
| Q-S1-05 | site:itu.int spectrum monitoring electromagnetic field exposure measurement recommendation SM series | S1 | ITU-R | 2026-11-14 | web_search | 6 | not observable (partial) | 6 visible results screened; no ordered list or count exposed |
| Q-S1-06 | site:etsi.org electromagnetic field exposure measurement standard indoor 5G EN 50492 | S1 | ETSI | 2026-11-14 | web_search | 6 | not observable (partial) | 6 visible results screened; the query did not surface EN 50492 / EN 62232, a weaker instrument |
| Q-S1-07 | (all:"software defined radio" OR all:SDR) AND (all:"electromagnetic field" OR all:exposure OR all:"spectrum sensing") | S1 | arXiv | 2026-11-14 | direct | 20 | 11 | 20 of 31 ordered entries screened; `no_yield_limit` not reached |
| Q-S1-08 | software defined radio electromagnetic field exposure measurement spectrum monitoring | S1 | Crossref | 2026-11-14 | direct | 20 | 1 220 413 | 20 relevance-ordered records screened; corpus-scale total only |
| Q-S2-01 | cooperative spectrum sensing machine learning dense IoT networks | S2 | OpenAlex | 2026-11-15 | direct | 20 | 5 724 | **`no_yield_limit`** at hit 20 (counter reached 20) |
| Q-S2-02 | cooperative spectrum sensing machine learning dense IoT networks | S2 | Crossref | 2026-11-15 | direct | 20 | 1 987 462 | **`no_yield_limit`** at the 20th relevance-ordered record, which is also the window end |
| Q-S2-03 | (all:"cooperative spectrum sensing" OR all:"cooperative sensing") AND (all:"machine learning" OR all:"deep learning") | S2 | arXiv | 2026-11-15 | direct | 15 | 0 | `source_exhausted` (15 returned, 15 screened) |
| Q-S2-04 | site:ieeexplore.ieee.org cooperative spectrum sensing machine learning dense IoT networks measurement | S2 | IEEE Xplore | 2026-11-15 | web_search | 6 | not observable (partial) | 6 visible results screened, none yielded |
| Q-S2-05 | site:mdpi.com cooperative spectrum sensing machine learning dense IoT sensor networks | S2 | MDPI | 2026-11-15 | web_search | 6 | not observable (partial) | 6 visible results screened, none yielded |
| Q-S3-01 | radiofrequency electromagnetic field indoor exposure mapping spatial interpolation selective sampling | S3 | OpenAlex | 2026-11-15 | direct | 31 | 0 | `source_exhausted` (31 returned over two pages, all screened; peak 10 no-yield, reset by yield) |
| Q-S3-02 | radiofrequency electromagnetic field indoor exposure mapping spatial interpolation selective sampling | S3 | Crossref | 2026-11-15 | direct | 20 | 26 713 | requested 20-row window screened in full; peak 10 no-yield; window, not saturation |
| Q-S3-03 | (all:"electromagnetic field" OR all:"RF-EMF" OR all:"EMF exposure") AND (all:indoor OR all:mapping OR all:interpolation OR all:"spatial sampling") | S3 | arXiv | 2026-11-15 | direct | 20 | 319 | the 20 requested entries screened; peak 7 no-yield; window, not saturation |
| Q-S3-04 | site:ieeexplore.ieee.org RF-EMF indoor exposure mapping spatial interpolation measurement points | S3 | IEEE Xplore | 2026-11-15 | web_search | 5 | not observable (partial) | 5 visible results screened; no ordered list or count exposed |
| Q-S3-05 | site:mdpi.com indoor radiofrequency electromagnetic field exposure mapping kriging interpolation sensor network | S3 | MDPI | 2026-11-15 | web_search | 5 | not observable (partial) | 5 visible results screened; no ordered list or count exposed |
| Q-S3-06 | site:frontiersin.org indoor RF-EMF exposure spatial mapping selective sampling measurement | S3 | Frontiers | 2026-11-15 | web_search | 5 | not observable (partial) | 5 visible results screened; no ordered list or count exposed |
| Q-S3-07 | site:itu.int electromagnetic field measurement indoor assessment spatial averaging exposure mapping | S3 | ITU-R | 2026-11-15 | web_search | 5 | not observable (partial) | 5 visible results screened; no ordered list or count exposed |
| Q-S3-08 | site:etsi.org measurement methods electromagnetic fields indoor assessment EN 50492 EN 62232 | S3 | ETSI | 2026-11-15 | web_search | 5 | not observable (partial) | 5 visible results screened; the instrument again did not surface EN 50492 / EN 62232 |
| Q-S2-06 | machine learning electromagnetic field exposure | S2 | OpenAlex | 2026-11-16 | direct | 25 | 71 | one relevance-ordered page; page limit, not the §4.2 stop (14 of 24 unique advanced) |
| Q-S2-07 | machine learning radiofrequency electromagnetic field indoor | S2 | Crossref | 2026-11-16 | direct | 20 | 2 838 627 | one relevance-ordered page; relevance ordering collapsed onto generic RF-EMF exposure, none of the 6 advances carries a learning component |

Q-S2-06 and Q-S2-07 are the two **narrowed** queries under amendment A3; they were counted
against the narrowed margin, and no contingency query was executed. `retry` submissions are
bound to their original query IDs; none consumed the narrowed or contingency margin.

**Citation-chase routes and seeds (R-7-11):** none performed — no seed was defined (§1.6), so
this table has no rows. `chase.rounds = 0`.

**Aggregate screening summary.** Observed counts only; no invented reconciliation.

| Count | Observed |
|---|---:|
| Retrieved hits | 384 |
| Duplicate hits merged | 31 |
| Unique studies identified | 353 |
| Unique studies left unscreened at stage 1 | 0 |
| Unique studies screened at title/abstract | 353 |
| Stage-1 exclusions | 229 |
| Advanced to stage 2 | 124 |
| Full-text exclusions | 4 (all `not_question`) |
| Unresolved eligibility | 91 |
| Eligible before any cap | 29 |
| Eligible but not selected under `max_papers` | 0 (no cap) |
| Included studies | 29 |
| Sum of per-query observed screened hits | 383 |

Reconciliation, checked on the working state and confirmed by the validator (C02–C08):

- retrieved hits 384 = duplicate hits merged 31 + unique studies identified 353 ✓ (R-7-33)
- unique studies 353 = unscreened 0 + title/abstract screened 353 ✓ (R-7-34)
- title/abstract screened 353 = stage-1 excluded 229 + advanced to stage 2 124 ✓ (R-7-35)
- advanced to stage 2 124 = full-text excluded 4 + unresolved 91 + eligible before cap 29 ✓
  (R-7-36; every advanced record received a final disposition, so no
  `pending stage-2 assessment` count is needed)
- eligible before cap 29 = included 29 + cap-not-selected 0 ✓ (R-7-37)
- full-text exclusion reasons total the full-text exclusion count: `not_question` 4 = 4 ✓
  (R-7-30)
- no study carries two terminal dispositions (R-7-38), and every work is `clear` or
  `unchecked` for retraction — no work is recorded `retracted` ✓ (R-7-63)

**One unit caveat, stated rather than reconciled away (R-7-39).** The sum of per-query screened
hits is 383 while the deduplicated retrieved-hit count is 384; the two are different units
(per-query result observations versus deduplicated retrieved records, with duplicate merges
applied across queries), and the difference is not adjusted, estimated or distributed. Per R-7-31
the raw per-query hit counts are never folded into the unique-study equations above.

### 1.9 Per-query screening-depth disclosure

- Approved `per_query_stop`: **20** consecutive screened results without yield, counter reset on
  new yield, recorded stop reason `no_yield_limit`.
- Queries stopped with `no_yield_limit`: **2 of 23** (`Q-S2-01`, `Q-S2-02`). Required
  citation-chase seeds stopped with `no_yield_limit`: **0** (no seed was defined).
- Queries ended by an observable source boundary: 2 (`Q-S2-03`, `Q-S3-01`, `source_exhausted`).
- Queries ended by their own requested window: the remaining 17 (11 ordered-window queries and 6
  `partial` web-search queries whose visible page is all the source exposes), plus the 2
  `no_yield_limit` stops which coincided with their window.
- Observed screened total: 383 result screenings; observable unscreened totals: as tabulated in
  §1.8. No unscreened figure is estimated, and no figure is inferred for a source that exposes
  none.
- Sources declared unobservable for counting purposes (`partial`): IEEE Xplore, MDPI, Frontiers,
  ITU-R, ETSI. They expose a visible result page and no ordered list or per-query count; their
  stop reasons are recorded as `not observable` for that counter. Where a `partial` source
  returned everything it exposes, that is recorded as the observed visible count only, never as
  a corpus total.
- No approved extension of `per_query_stop` was requested and none was granted.

**A `no_yield_limit` stop is an operational decision only** (R-7-19). It records that the
screening counter reached its frozen limit; it is not a statement of scientific adequacy,
completeness or saturation, and it does not license excluding unscreened hits. The same holds
for every window-ended query above.

### 1.10 Unresolved-eligibility disclosure

- Approved `bounded_limits`: **0.10** of unique title/abstract-screened studies. Its role is
  **operational**: it bounds how much unresolved eligibility the protocol tolerates before the
  run must be reported as partial. It is not an evidentiary threshold and compliance with it
  would not have certified evidence quality.
- Observed numerator **91**, denominator **353**, ratio **0.2578** (25.78 %, computed without
  premature rounding). The bound is **exceeded**; permitted records at 0.10 were 35, the overage
  is 56. The reconciliation base is `observed`, not `undefined_by_environment`, because the
  applicable sources do expose countable screened pools.
- Composition: 37 of the 91 are `ABSTRACT_ONLY` and 54 `METADATA_ONLY`. By branch: S1 45, S2 18,
  S3 28. **Identification:** every one of the 91 is named by its stable study ID in section 4
  (Open work, grouped by branch), so no unresolved record is identified only in aggregate.
- **Impact tags: every one of the 91 is `indeterminate`.** None is tagged `potentially
  consequential`, and none `not shown consequential`, because no impact on a taxonomy branch, a
  technique placement, a material contradiction or a principal conclusion can be established
  without the paper's text. `indeterminate` is a missingness label, not a judgement about the
  study, and it is disclosed prominently here because it means the affected conclusions are
  qualified, not merely uncertain in degree (R-3.1-21, R-3.1-51).
- **Affected subtopics and conclusions.** Branch 2 is the most exposed: 18 of its 20 advanced
  records are unresolved and only 2 are included, so every branch-2 statement in §3.3 rests on
  two simulation/analytical papers. Branch 1 carries 45 unresolved records against 16 included,
  which qualifies every statement about SDR metrology chains, 5G/mMIMO measurement and
  system-specific modelling in §3.2. Branch 3 carries 28 against 11 included, which qualifies the
  campaign, interpolation and forecasting statements in §3.4 — in particular the claim that
  measurement-rich campaigns and simulator-trained estimators rest on different references. The
  specific conclusions that would change first if any of the 91 arrived: the branch-2 RIS/
  dosimetry readings, the below-the-limits versus exposure-as-a-random-variable contrast, and
  the simulated-versus-measured accuracy gap.
- **Attempted resolution, at a high level.** The access audit classified every advanced record by
  route: 44 with an open-access PDF link from the index, 30 on directly fetchable open hosts,
  20 with no open copy recorded, 30 with no index record to check. Fetching was then attempted
  for the 74 whose route permitted it: **33 succeeded** (verified `%PDF`, text-extractable, no
  file under 2,000 bytes), **41 failed** — 26 publisher bot gates (HTTP 403 on IEEE Xplore and
  MDPI), 9 with no derivable URL from a title search, 4 HTTP 404, 2 responses that returned HTML
  rather than a PDF. A drop-folder route for the records without any open copy was offered to the
  requester and no files arrived, so it is not counted as an attempt. Per-record routes and
  outcomes remain in the working state (`access-audit.tsv`, `fulltext/fetch-log.tsv`,
  `fulltext/manifest.tsv`); the record-level decision history is not published here.
- **Unresolved is not excluded and not included** (R-7-22, I2). The 91 are a third category: they
  carry no evidence in §2–§3, they are not counted as included, and their absence from a
  statement is never evidence that the corresponding work does not exist (I5). A tolerant ratio
  would likewise not have proven the evidence trustworthy or comprehensive.

### 1.11 Query-budget disclosure

| Subtopic | Applicable sources | + subtopic × context cells | Narrowed | Contingency | Ceiling | Consumed | Unspent |
|---|---|---:|---:|---:|---:|---:|---:|
| S1 | OpenAlex, Crossref, arXiv, IEEE Xplore, MDPI, Frontiers, ITU-R, ETSI (8) | 0 (no contexts; 1 cell already carried) | 2 | 2 | **12** | 8 | 4 |
| S2 | OpenAlex, Crossref, arXiv, IEEE Xplore, MDPI (5) | 0 | 2 | 2 | **9** | 7 (5 coverage + 2 narrowed) | 2 |
| S3 | OpenAlex, Crossref, arXiv, IEEE Xplore, MDPI, Frontiers, ITU-R, ETSI (8) | 0 | 2 | 2 | **12** | 8 | 4 |
| **Total** | | | | | **33** | **23** | **10** |

Composition is the §4.2 formula: mandatory coverage (one query per applicable source plus one per
subtopic × context cell not already carried) + 2 narrowed + 2 contingency.

- **How each subtopic stopped.** *S1*: mandatory coverage met; the §4.2 heuristic saturation
  indicator was **not** satisfied (the `per_query_stop` counter never fired on the OpenAlex
  query and the other sources ended at their observable boundary or their page); the budget was
  **not** exhausted. *S2*: coverage met under the superseded wording, two narrowed queries run
  under the amended wording, two contingency slots unspent, saturation indicator **not**
  satisfied. *S3*: coverage met; every ordered query ended at its requested window; saturation
  indicator **not** satisfied; budget not exhausted. **No subtopic was recorded as
  `stop_not_certifiable (unobservable)`**, because each source class exposed either ordered counts
  or a visible result page from which a stop could be recorded, and no subtopic exhausted its
  approved ceiling.
- **Contingency queries used: 0 of 4** (2 per subtopic); no third contingency query was run and
  the total ceiling was not exceeded, so no §4.5 approval was needed for budget.
- **Mandatory coverage:** 21 of 21 cells executed and met; none unexecuted.
- **Proposed extension:** none requested. The ten unspent slots are the margin a forward-looking
  proposal may draw on (section 4).

No budget stop in this run supports a claim of exhaustive or scientifically adequate retrieval
(R-7-24), and none is made.

### 1.12 Factual and interpretive assurance disclosure

Three independent fields, reported separately (R-7-15, R-3.1-52):

| Field | Value | What it does and does not cover |
|---|---|---|
| `structural_verification` | **`machine`** | `v2/tools/enforce_state.py` 1.0.0 on the working state: C01–C18, latest run 17 pass / 0 fail / 1 not applicable, exit 0, `state_valid` true. Separately, structural verification of the extraction: 29 DELTA files, one per included study; five DELTA fields present; three appraisal labels per record drawn from the permitted set (99 judgements: 45 `Adequate`, 51 `Limited`, 3 `Inadequate`); every record inside the 250-word cap; every stage-2 disposition locator (33 rows) checked as a literal substring of its study's text file, 0 misses; every included study carrying `access_status: FULL_TEXT`. A machine validator and a substring check are structural, not factual. |
| `source_claim_check` | **`not_independently_checked`** | Source-accessible and locator-grounded: each DELTA record cites section-level, table-level or figure-level locators, and those locators were checked to be literal substrings of the acquired text (structural). **Independently rechecked: no claim.** No quoted number was re-read against its source by a second reader. The one cross-check that exists (the three-record DELTA calibration) was performed by the same model, and its agreement is a format check, not independent verification — it also caught one impossible value in S0021, which is reported in §1.3. |
| `scientific_interpretation_check` | **`not_independently_checked`** | The appraisal vectors, the contradictory-findings reporting and the synthesis are model judgements made from the DELTA records. No independent reviewer read this document or the papers. |

`PROTOCOL_PARTIAL` and any gate outcome state what the process did; neither implies that factual
or interpretive verification happened (R-7-16). The model's own re-reading of a source is not an
independent review. If SI-01 had been used, its assessments would have been model-assessed
evidence and would have been disclosed as such; it was not used.

### 1.13 Full-text exclusions and retraction status

| Clause | Count | Studies |
|---|---:|---|
| `not_question` | 4 | S0005 (FPGA SDR modulation classification and jamming mitigation; reports latency, accuracy and energy, no field quantity), S0120 (risk-assessment synthesis whose measurement mentions are quoted background), S0121 (qualitative EMF-aware architecture proposals plus a misinformation review), S0123 (localisation method evaluated only in simulation) |
| `window` / `language` / `publication_type` / `retraction` | 0 | — |
| **Total full-text exclusions** | **4** | |

No record was excluded for retraction. Retraction results: of the 353 screened studies, 171 are
`clear` and 182 `unchecked` (the latter are stage-1 exclusions decided on eligibility, not on
retraction); **no work is recorded `retracted`**, so no work is excluded or hidden on that basis
and no work appears in any tree tier with a retracted status (R-5.3-04, R-7-63). Twelve of the
29 included studies remain `unchecked` (§1.2, item 9) and are retained, because `unchecked` is
not `retracted` (R-4.3-10).

### 1.14 Reproducibility statement

This review does **not** claim external reproducibility. The queries above are recorded exactly,
with source, date, route and the counts each source exposed, so that the observable search
strategy can be replayed; replaying them later may produce different results, because the
indexes change, relevance ordering changes, and publisher gates and access policies change.
Nothing here guarantees that a later run retrieves the same records, and no claim of exhaustive
or database-complete coverage is made (R-7-13, R-1-03, R-1-06). This section is the review's only
account of its own procedure (R-6-02): no record-level screening log and no separate methods
record is delivered, and this file is the only deliverable (R-7-40).

---

## 2. Taxonomy tree

Rendered under §5.3 at `taxonomy_mode: landscape` (protocol §3). Level 1 is the three approved
subtopics in the requester's order (I1); level 2 categories are functional families derived from
the evidence and the four approved method families; level 3 leaves are techniques from the 29
included DELTA records. Only DELTA records were used for placement. Citations use the short form
`[Author Year]` followed by the tier tag; every short form maps to a BibTeX key in §6, and every
`[E]` citation carries its evidence-design annotation.

```text
SDR-based spectrum sensing, RF-EMF exposure measurement, and adaptive indoor electromagnetic field mapping in dense IoT environments
├── SDR sensing and RF-EMF metrological quantification
│   ├── Exposure metrology procedures and calibration chains
│   │   ├── Band-wise dosimeter body-shadowing correction (quadratic-mean reference comparison) [Ben Chikha 2024][E]{field+testbed}
│   │   ├── Traffic-channel maximum-power extrapolation for 5G NR [Adda 2022][E]{testbed+field}
│   │   ├── Hourly extrapolation factor from short-time measurements [Adda 2023][E]{field}
│   │   └── Non-redundant spherical near-field sampling for incident power density [Zheng 2026][E]{sim}
│   ├── 5G and massive-MIMO exposure measurement
│   │   ├── Beamformed active-antenna-system measurement with emulated beam [Kumar 2024][E]{testbed}
│   │   ├── Handset-versus-base-station exposure separation (5G-EA framework) [Chiaraviglio 2023][E]{field}
│   │   ├── Massive-MIMO testbed exposure across beamforming scenarios [Loh 2020][E]{testbed}
│   │   └── Stochastic exposure characterisation over beams, loading and position [Loh 2021][E]{testbed}
│   ├── System-specific exposure modelling and compliance assessment
│   │   ├── UHF-RFID reader field mapping with 3D ray launching [Ramos 2022][E]{field+testbed+sim}
│   │   ├── RIS placement rule from closed-form peak field [Cui 2024][E]{analytic+sim}
│   │   ├── Monte Carlo power-reduction factors for mmWave arrays [Xu 2022][E]{sim}
│   │   └── Cylindrical-monopole SAR model with spectrum-analyser testbed [Andriychuk 2023][E]{analytic+testbed}
│   ├── SDR-based spectrum-measurement platforms
│   │   └── Crowd-sourced SDR measurement node (Sitara) [Smith 2019][E]{testbed+field}
│   ├── Sparse-observation field-map reconstruction
│   │   ├── Convolutional neural tangent kernel imputation [Mallik 2024a][E]{sim}
│   │   └── Physics-informed diffusion reconstruction with Helmholtz loss [Jia 2025][E]{sim}
│   └── SDR classification and jamming front-ends (adjacent: outside the approved method families)  — no included evidence (bounded search)
│       └── FPGA SDR modulation classification and jamming mitigation [Inam ul Haq 2026][X]  — no included evidence (bounded search)
├── Machine-learning-assisted RF-EMF and spectrum sensing in dense IoT deployments
│   ├── Exposure-aware RIS deployment assessment
│   │   └── Multi-active-RIS placement optimisation with power-density check [Salem 2024][E]{sim}
│   └── Focused-beam downlink dosimetry
│       └── Multi-layer skin dosimetry of MRT-focused 26 GHz exposure [Herssens 2024][E]{analytic+sim}
└── RF-EMF interior mapping and selective sampling
    ├── In-situ exposure measurement campaigns
    │   ├── Seven-year band-resolved monitoring with kriging maps [Kiouvrekis 2026][E]{field}
    │   ├── Urban pollution mapping by mesh campaign and Delaunay triangulation [Henao 2020][E]{field}
    │   └── Bystander microenvironment survey with exposimeter bands [Delidimitriou 2026][E]{field}
    ├── Learning-based spatial exposure reconstruction
    │   ├── Untrained generative map completion from under 1 % of pixels [Mallik 2024b][E]{sim}
    │   ├── Bayesian neural exposure map with kriging benchmark [Liu 2026][E]{field}
    │   └── Layout- and antenna-conditioned transformer map prediction [Kim 2026][E]{sim}
    ├── Data-driven exposure-level prediction and forecasting
    │   ├── Multi-regressor frequency-selective prediction with spatial cross-validation [Berisha 2026][E]{field}
    │   └── Patch-based forecaster with conformal intervals [Mootoo 2025][E]{sim}
    └── Indoor room-level field quantification and dosimetry
        ├── CST room simulation of wired, hybrid and wireless IoT [Raveendran 2022][E]{sim}
        └── EAS-gate magnetic-field mapping with impedance-method dosimetry [Ikuyo 2022][E]{field+sim}
```

**Synonym and value mapping (R-5.1-05).** Evidence values are normalised from each record's own E
wording: "field/empirical", "in-situ", "campaign", "deployment" → `field`; "bench", "bench
reference", "testbed/experiment" → `testbed`; "simulation", "numerical", "ray tracing",
"computational benchmark" → `sim`; "analytical" → `analytic`; several designs named separately
are joined with `+`, and `{mixed}` is used nowhere because every record separates its designs.
Technique synonyms used throughout §3: kriging = Gaussian-process/universal-kriging interpolation;
mMIMO = massive MIMO; RIS = reconfigurable intelligent surface (RO/BO = reflective-only /
beamforming-only); IPD = incident power density; psSab = peak spatial absorbed power density;
MRT = maximum-ratio transmission; EMF = RF-EMF; SDR = software-defined radio.

**Not-drawn note (R-5.3-11, R-5.3-14).** Two included papers are not drawn, grouped by reason.
*Not applicable*: [López 2022] (S0118, opinion article whose E field is a narrative,
citation-based argument with no validation design) and [Bhatt 2022] (S0244, invited narrative
review whose E field is a database-search synthesis, not a validation design). *Not reported or
not accessed*: none — all 29 included studies carry `access_status: FULL_TEXT`. Both not-drawn
papers keep their DELTA record and their E–T–A vector (S0118 `Limited / Adequate / Limited`;
S0244 `Limited / Limited / Limited`) and are appraised at table level in §3, not treated as weak.
Following R-5.3-15, S0244's would-be category (instrument and protocol review) is omitted because
all of its included papers are not drawn, and S0118's leaf is omitted from the exposure-metrology
category; no branch was left without a drawn category.

**Tier accounting.** All 29 included studies are `[E]` by tier precedence, and 27 of them are
drawn; tier precedence leaves no included paper eligible for `[A]`, `[X]` or `[G]`. One `[X]` is
placed: [Inam ul Haq 2026] (S0005), a record excluded at full text (`not_question`) whose
verification is complete (`retraction: clear`) and whose category name states the adjacency — it
is adjacent context only and supports no claim about the window. The other three records excluded
at full text (S0120, S0121, S0123) are not placed: their retraction status is `unchecked`, so
§4.3 verification is incomplete and the `[X]` admission condition is unmet. No `[A]` anchors and
no `[G]` grey-literature entries are placed (§1.6, §1.3). The 4 full-text-excluded and 91
unresolved studies are placed in no tier; the markers on the adjacent category claim only that
nothing was included there, never that nothing exists (R-5.3-09, I5). Per branch: S1 15 `[E]`
drawn plus 1 `[X]` (16 included, 1 not drawn); S2 2 `[E]`; S3 10 `[E]` (11 included, 1 not
drawn).

---

## 3. Literature review

### 3.1 Context

The reviewed field concerns how the radio-frequency electromagnetic environment is measured,
quantified and mapped: how software-defined radios (SDR) are used as measurement instruments,
how exposure quantities are calibrated and made traceable, and how spatial field distributions
are reconstructed from sparse observations in dense deployments. Three retrieval lenses structure
the evidence: SDR sensing and RF-EMF metrological quantification; machine-learning-assisted RF-EMF
and spectrum sensing in dense IoT deployments; and RF-EMF interior mapping with selective
sampling. The included evidence spans 2019–2026.

Two features of the included set frame everything that follows. First, the included work is
methodologically heterogeneous by construction: analytical derivations [Andriychuk 2023;
Herssens 2024; Cui 2024], ray-traced simulation [Ramos 2022; Xu 2022; Salem 2024; Mallik 2024a;
Jia 2025; Kim 2026; Raveendran 2022], testbed measurement [Adda 2022; Kumar 2024; Loh 2020; Loh
2021], field campaigns [Ben Chikha 2024; Chiaraviglio 2023; Adda 2023; Kiouvrekis 2026; Henao
2020; Delidimitriou 2026; Liu 2026; Berisha 2026; Ikuyo 2022; Ramos 2022; Smith 2019] and
literature synthesis [López 2022; Bhatt 2022]. Diversity of this kind is an observation about the
set, not a quality ranking [R-5.2-08]. Second, the objects of measurement differ from paper to
paper — incident field, power density, SAR-type quantities, magnetic flux density, spectrum
occupancy — so comparisons across studies are comparisons of reported quantities, not of a single
measurand.

The 91 records that could not be obtained full text are a limit on what this review can see, and
nothing in this section should be read as a claim about what does or does not exist in the
literature (§1.10, I5).

### 3.2 SDR sensing and RF-EMF metrological quantification

#### 3.2.1 Exposure metrology procedures and calibration chains

The metrological strand asks how a body-worn or fixed instrument's reading becomes a defensible
exposure value. [Ben Chikha 2024] is the clearest procedural treatment in the included set: a
body-worn dosimeter carried in a backpack across 70 French micro-environments, with per-band
correction factors derived by having seven experimenters walk around a reference real-time
spectrum analyser with a tripod probe, then averaging quadratic means per band. Its corrected
downlink values stay well below reference levels in every microenvironment, with the highest in
the dense urban case, and it states its own two limits — a non-user scenario and band-wide
corrections whose spreads are wide (1800 MHz: 0.44 ± 0.40).

[Adda 2022] attacks the opposite problem, the maximum-power reference for a 5G NR cell whose
traffic beams may exceed broadcast-channel power. Its contribution is a measurement route rather
than a survey: a vector route on resource elements and a scalar route using zero-span detection,
each compared against an in-circuit reference with a 95 % (k = 2) uncertainty budget, and its
conclusion is that a traffic beam forced at the probe makes resource-element power a valid
maximum-power reference needing no correction. [Adda 2023] then asks whether short-time
measurements may stand in for the 24-hour average, using 6-minute samples over 23–61 days at four
Italian sites plus three independent validation series, and reports that working-hour samples
overestimate the daily average by 5–30 % and that one hourly factor brings estimates within about
±10 %.

[Zheng 2026] belongs to the same cluster by function — reducing the effort of a metrological
procedure — but its object is incident power density above 6 GHz: equal-angle spherical
near-field sampling is compared with non-redundant spiral and particle schemes in simulation,
with sub-0.2 dB deviation and roughly 40 % fewer points. Its evidence-design annotation is
`{sim}`, and the review treats that as a statement about the reference used, not about the
usefulness of the sampling scheme.

Read together, the procedures in this category converge on a common structure: a reference
instrument or a traceable calibration chain, an explicit averaging or extrapolation rule, and —
where the paper is strongest — a stated uncertainty. The appraisal of the four records is
uniformly high on evidence design and technique and mixed on analysis: [Ben Chikha 2024] does not
propagate its tabulated band uncertainty into its exposure tables, and [Zheng 2026]'s efficiency
claim rests on a point count rather than a measured acquisition time.

#### 3.2.2 5G and massive-MIMO exposure measurement

The second category holds the works that measure exposure produced by beamforming itself, and it
is where the included set's central disagreement sits (§3.5).

[Chiaraviglio 2023] is the most complete measurement framework: a commercial 5G deployment
measured at 26 outdoor points at 124–1134 m plus paired line-of-sight and non-line-of-sight indoor
rooms, with a band-by-band narrowband chain and synthetic uplink and downlink traffic driven by a
handset. Its finding inverts the usual emphasis — the handset, not the base station, dominates
exposure (5G at most 38 % of the handset total, base-station traffic contribution "almost
imperceptible"), and line-of-sight sits about an order of magnitude below non-line-of-sight.

[Kumar 2024] takes the opposite route: instead of measuring a live network it emulates the beam,
comparing a low-directivity and a high-directivity antenna at 3.775 GHz and reporting downlink
field falling from 1.58 to 0.81 V/m between 10 and 400 cm, while uplink values under weak
reference-signal conditions reached 19–21 V/m at 10 cm. The paper's own limitation is decisive for
interpretation: the horn "is not an accurate representation" of an active antenna system.

[Loh 2020] and [Loh 2021] measure an actual 128-channel SDR massive-MIMO testbed and are best read
as a pair. The first sweeps eight single- and multi-user beamforming scenarios over a 56-position
grid with per-user error rate as a control and reports the maximum staying at the antenna plane,
between 1.37 and 3.09 V/m, whatever the beam profile. The second accumulates 228,872 field
measurements over beam number, direction, data rate and distance, and concludes that exposure is
a random variable: more simultaneous beams raise the probability of higher values, and resource
allocation from 54 to more than 756 blocks moves the share of measurements above the noise floor
from about 6 % to above 87 %.

The developmental pattern in this category is visible: from static worst-case reasoning, to
single-configuration testbed sweeps, to distributional characterisation over the variables that
a scheduler actually controls. All four records share the same analytical weakness — comparisons
are tabulated without uncertainty intervals, except [Chiaraviglio 2023], whose stacked breakdown
carries confidence intervals and a sensitivity analysis.

#### 3.2.3 System-specific exposure modelling and compliance assessment

Where the measurement categories ask what exposure is, this category asks what a system's
exposure will be before anything is built, and how a compliance boundary is drawn.

[Ramos 2022] combines both: a UHF-RFID fixed reader characterised in a semi-anechoic chamber and
in two healthcare rooms, with measured contour maps compared against in-house 3D ray launching
including uniform theory of diffraction and Fresnel coefficients, everything below ICNIRP-2020 and
the device-immunity level. Its weakness is the one this category repeats — the simulated maps are
validated by visual radial comparison and "good agreement", without an uncertainty budget.
[Andriychuk 2023] is the limiting case of that weakness: it develops a cylindrical-monopole SAR
formalism for a grounded human and then evaluates spectra with a spectrum analyser and a
four-microstrip array, concluding that the antennas' gain prevents extracting real signal
strength, so no SAR or field value is ever compared against the model.

The two RIS papers belong here by function. [Cui 2024] derives a closed-form peak-field
expression and turns it into a placement rule — minimum base-station-to-RIS distance and RIS
height — distinguishing reflective-only operation, which it finds exposure-negligible, from
beamforming operation, which requires the rule. Its verification covers reflective-only mode only
and its limit comparison uses 10 V/m "for illustration purposes", so the beamforming rule that
carries the compliance conclusion is analytically derived and not verified. [Xu 2022] addresses
the mmWave case where the compliance boundary lies in the radiating near field: full-wave
near-field data with a 1000-draw Monte Carlo of beam scheduling yield 95th-percentile power
reduction factors of 0.15 and 0.12 against the 0.32 used below 6 GHz, which keeps far-field-derived
assessment conservative close to the array. It is the strongest-carrying record in the category
and its own limitation — a single array and a reused user distribution — bounds the
generalisation.

#### 3.2.4 SDR-based spectrum-measurement platforms

[Smith 2019] is the only included record whose object is the SDR *as a measurement platform*: a
credit-card-sized node at 902–928 MHz with Bluetooth backhaul, 64 or 104 kS/s sampling, 18–180 mW,
37 hours on a 180 mAh cell, a $38 bill of materials, and a twelve-device passive deployment with
localisation about 9 m from truth. Its claim is feasibility at population scale; its limitation is
that the metrics rest on one or two devices without repetition or dispersion, and the sample of
devices was too small to support a deployment-scale statement.

The same SDR platform appears elsewhere in a different role — as the instrument inside a
massive-MIMO testbed [Loh 2020; Loh 2021] — which is why this review keeps the two roles
separate rather than treating them as one line of work.

#### 3.2.5 Sparse-observation field-map reconstruction

Two included records reconstruct a field map from few observations, and both validate against
simulated ground truth only. [Mallik 2024a] uses a convolutional neural tangent kernel as an
imputation kernel, needs no training set, and reports root-mean-square error falling from
7.47 × 10⁻³ to 4.35 × 10⁻³ V/m as sensor density rises from 20 to 100 per km², ahead of a
Gaussian-process baseline and near a generative baseline. [Jia 2025] adds a physics-informed loss
— a discretised Helmholtz residual with boundary and source terms — to a dual U-Net with a
diffusion refinement stage, reaching normalised error 0.0031 against 0.0049 for a diffusion
baseline, with an ablation showing the physical loss carries part of the gain.

Both records were read as simulation. That annotation is a statement about the reference used, not
a downgrade of the methods: [Mallik 2024a] reaches `Adequate` on two of its three appraisal
dimensions on simulator output alone. The specific reporting weakness in [Jia 2025] is worth
naming because it recurs in this literature: the abstract's "37.2 % accuracy enhancement" matches
no table entry, and two baselines named in the method section are absent from the results table.

#### 3.2.6 Category omitted from the tree: SDR classification and jamming front-ends

One record in this branch is adjacent rather than included: [Inam ul Haq 2026], an FPGA SDR
pipeline for modulation classification and adaptive jamming mitigation that reports latency,
accuracy and energy and quantifies no field quantity. It is drawn in §2 as `[X]` context only, in
a category whose name states the adjacency, and it supports no claim about the window. The
category carries the bounded-search marker because nothing was included there — a statement about
this review's inclusion, not about the field.

### 3.3 Machine-learning-assisted RF-EMF and spectrum sensing in dense IoT deployments

This branch contributes two included studies, both of which place learning in a design or
analysis role rather than in a detection role, and both of which are simulation or analytical.
That composition is a property of the included set under the amended subtopic wording; the
branch's retrieval base is the narrowest in the run (§1.2, item 5).

#### 3.3.1 Exposure-aware RIS deployment assessment

[Salem 2024] optimises the placement of multiple RISs in a dense-urban 28 GHz small-cell
deployment with ray tracing, maximum-ratio-transmission precoding and k-nearest-neighbour
clustering over candidate facade points, then checks the resulting power density against
guideline levels. It reports coverage at 52.4 % with three of eight RISs activated, and a maximum
power density of 24.92 dBm/m² for passive against 33.65 dBm/m² for active RIS, described as
"about 7.5 times higher". The direction of that finding — passive RIS leaves exposure unchanged,
active RIS raises it — is the paper's contribution. Its quantitative factor is not usable as
stated: its own percentages imply three different guideline limits (62 %, 84 % and "75% of the ICNIRP's
limit" resolve to 0.50, 2.76 and 1.33 W/m²), and 84 %/62 % = 1.35 contradicts the 7.5×
factor. The record is appraised `Limited` on analysis for that reason, and this review reports the
values without choosing among them.

#### 3.3.2 Focused-beam downlink dosimetry

[Herssens 2024] asks the complementary question at 26 GHz: whether maximum-ratio transmission of
N plane waves focused on a body-worn device creates a peak spatial absorbed-power-density hotspot
at the skin. Using a multi-layer slab with multiple reflections and 100 random draws, it reports a
maximum power density 7, 13 and 15 dB above the single-wave value for N = 10, 40 and 70, and a
rise in peak spatial absorbed power density from 0.77 to 2.44 mW/m² at a 30 mm separation. Its
finding — more than about ten plane waves are needed before a hotspot forms, after which the peak
rises with N and falls with distance — is a mechanistic statement that no included measurement
tests. Its own limitation is the relevant one here: the results stay relative in N and distance
and are never normalised to reference levels, so no compliance verdict can be derived from it.

#### 3.3.3 Category omitted from the tree: cooperative sensing and learning-based detection

The approved method family "cooperative sensing and learning-based detection in dense IoT
deployments" carries no drawn category. No included record's T field is a detection or
classification method: one branch-2 record puts learning in a placement-clustering role [Salem
2024] and the other in precoding analysis [Herssens 2024]. A category must be derived from the
evidence and is never invented to fill space (§5.3), so the tree records the omission by leaving
it out, and this review states the omission so that it is not silent. It is recorded here as
**unassessed under this review's inclusion and retrieval base**, which is not a statement that the
topic is unstudied (I5).

### 3.4 RF-EMF interior mapping and selective sampling

#### 3.4.1 In-situ exposure measurement campaigns

The campaign strand is measurement-rich and reporting-poor, and the pattern is consistent enough
to be a finding in itself. [Kiouvrekis 2026] is the longest series: eleven bands at fixed
positions around all base stations in Cyprus across twelve half-yearly campaigns from 2017 to
2023, kriging with a Voronoi fallback, and non-parametric trend tests on semester means. It reports
increasing trends at 800 MHz (p = 1.56 × 10⁻⁵), 1800, 2100, 2600 MHz, VHF and UHF-TV, with none at
900 MHz, FM, 700 MHz or 3600 MHz — a band-selective pattern in which mobile bands trend upward
while broadcast bands stay flat. Two reporting defects qualify it: the claim that all values
"well below international reference limits" sits against its own outliers of
25–60 V/m in the same tables and the 28 V/m level it cites for 10–400 MHz, and eleven trend tests
carry no multiplicity adjustment.

[Henao 2020] maps a Colombian city by mesh campaign and Delaunay triangulation and concludes that
pollution concentrates in the base-station-dense centre; its map is a colour classification, and
its per-band energy and intensity pairs in the results table are internally inconsistent
(33.06 W/m² against 87 V/m). [Delidimitriou 2026] is the strongest campaign in the category: 16,990
band-resolved points over 76 microenvironments in three Greek areas, with a body-shadowing
experiment and traffic stratification, reporting a downlink/uplink field ratio of about 1.3 and a
mean of 0.42 mW/m², with downlink contributing about 72 % outdoors and 58 % indoors and the
3.6 GHz band averaging about 2 % but peaking to 82 %. Its limitation is analytical: expanded
uncertainty of 153–175 % in the uncertainty analysis exceeds most of the contrasts it draws, and
no inferential test accompanies them.

The developmental direction is from single-purpose maps to band-resolved, stratification-aware
campaigns with explicit uncertainty — but the uncertainty is where the category is weakest, not
where it is strongest.

#### 3.4.2 Learning-based spatial exposure reconstruction

Three included records reconstruct maps with learned models, and the split between them follows
their reference data exactly. [Mallik 2024b] uses an untrained generator with a local image prior
to complete a 1 km² map from under 1 % of sampled pixels, reaching a mean squared error of
2.679 × 10⁻⁵ against 1.736 × 10⁻⁴ for a random-input prior at 100 sensors, and failing to
represent the reference map at 20 sensors. [Kim 2026] conditions a transformer on antenna
parameters and radiation patterns rather than concatenating them, reporting test MAE 0.0461
against 0.0616 for a U-Net baseline and a hotspot intersection-over-union of 0.406 against
0.300–0.326, with ablations supporting the claim that conditioning, not backbone scale, carries
the gain. Both are trained on simulator output.

[Liu 2026] is benchmarked on measured drive-test data from three French cities, with a
partly-Bayesian head replacing the convolutional head, and reports root-mean-square error 0.357
against 0.670 V/m for universal kriging, mean absolute percentage error 28.19 % against 80.01 %,
and a continuous ranked probability score of 0.1979 against 0.3902 — while its nominal 95 %
intervals achieve 79.17 % empirical coverage. That last number is the most transferable finding
in the category: the estimator that beats geostatistics on point accuracy is under-covering
exactly where an exposure map's uncertainty statement matters.

#### 3.4.3 Data-driven exposure-level prediction and forecasting

[Berisha 2026] is the most carefully validated estimator in the included set: 39,333 band-level
street-level observations across seven bands and 15 dates, twelve regressors, and three
leakage-controlled validation lenses (random hold-out, five-fold buffered spatial
cross-validation on about 100 m cells, and leave-one-date-out). Its result is a warning about
validation design rather than a leaderboard: best R² falls from 0.765 on the random hold-out to
0.529 under spatial folds, leave-one-date-out normalised error stays between 0.82 and 0.96, and
downlink-specific R² is 0.048 and −0.005. Geographic and temporal generalisation are separate
problems, and no single model wins on both.

[Mootoo 2025] treats the time axis: a patch-based backbone with reversible instance normalisation
and split-conformal prediction, benchmarked against eight baselines over six Italian monitoring
series and 17 short Turkish series, with mean squared error 0.3019 against 0.3488 for a linear
baseline and 0.7744 for a transformer at a 96-step horizon. The conformal machinery is the
contribution; the reporting is the weakness — only mean squared error is tabulated, no dispersion
is given, and two of its baseline columns are identical in 12 of 20 rows.

#### 3.4.4 Indoor room-level field quantification and dosimetry

The indoor strand is small and split by quantity. [Raveendran 2022] models one 7 × 5 × 3 m
all-wood apartment with twelve 2.45 GHz IoT devices in wired, hybrid and wireless configurations
using a time-domain solver, and reports that radiation rises with device count but not
proportionally, with position and walls dominating. Its headline comparison is not usable as
stated: the abstract's "26.55 % more radiation than wired" is impossible against a table whose
wired baseline is zero, and the text's 26.5 % compares two different wireless configurations.
[Ikuyo 2022] measures a different quantity in a different band — magnetic flux density from five
electronic article surveillance gates at 220 Hz–14 kHz in a Japanese library, with dense grids,
an impedance-method dosimetry model and guideline ratios — and reports reference-level ratios of
34–411 % while the induced field stays at 4.3 % and 47 % of the basic restriction, with an
R² = 0.976 distance law. It is the only included record that separates a reference-level ratio
from a basic-restriction ratio, and that separation is the substantive point: the two can move in
opposite directions, so a compliance statement depends on which quantity is compared.

#### 3.4.5 Category omitted from the tree: instrument and protocol review

[Bhatt 2022] is an invited narrative review of instruments for environmental and personal
exposure assessment from 100 kHz to 6 GHz, covering seven phone-based tools and the standalone
exposimeter and monitor families, and concluding that phone-based tools enable population-scale
data while remaining constrained by platform access, transmit-power inference, per-handset
calibration, body shadowing and absent mmWave capability. It carries a stated window and three
databases but does not report its screening yield, so its selection cannot be audited; it is
`[E]` by inclusion and is not drawn as a leaf because its evidence design is a synthesis rather
than a validation design. Its category is omitted from §2 because all of its included papers are
not drawn, and it is appraised at table level here: neither weak evidence for a measurement claim
nor able to carry one, because it measures nothing.

### 3.5 Cross-cutting findings

**Simulated accuracy and measured generalisation are not interchangeable.** On simulator ground
truth the reported errors are small: 4.35 × 10⁻³ V/m [Mallik 2024a], 2.679 × 10⁻⁵ [Mallik
2024b], MAE 0.0461 [Kim 2026], normalised error 0.0031 [Jia 2025]. On measured ground truth the
picture changes: 0.357 V/m with 79.17 % empirical coverage at a nominal 95 % [Liu 2026], and R²
falling from 0.765 to 0.529 when validation moves from a random hold-out to buffered spatial
folds [Berisha 2026]. The included set does not show that the two references are interchangeable,
and no included record tests a simulator-trained model on measured fields.

**The reported quantity determines the conclusion.** Comparisons against reference levels
diverge partly because the papers compare different quantities: field strength [Kiouvrekis 2026;
Delidimitriou 2026], power density [Salem 2024], incident power density [Zheng 2026], SAR-type
absorptions [Andriychuk 2023], peak spatial absorbed power density [Herssens 2024], and a
reference-level ratio alongside a basic-restriction ratio [Ikuyo 2022]. [Ikuyo 2022] is the clear
case: reference-level ratios of 34–411 % coexist with induced-field ratios of 4.3 % and 47 %.

**Calibration and uncertainty discipline separates the measurement records from the estimator
records.** The metrology records state uncertainty budgets or traceable calibration chains [Adda
2022; Adda 2023; Zheng 2026; Loh 2020; Loh 2021], while the estimator records mostly report point
errors [Mootoo 2025; Mallik 2024b; Kim 2026; Mallik 2024a; Jia 2025]. The two 2025–2026 records
that add a calibration statement do so as a finding rather than a guarantee: split-conformal
intervals [Mootoo 2025] and an empirical coverage of 79.17 % against a nominal 95 % [Liu 2026].

**Exposure conclusions move from a below-the-limits reading to an exposure-as-a-random-variable one.** The
earlier assessment records conclude compliance [Ramos 2022; Chiaraviglio 2023; Kumar 2024],
whereas [Loh 2021] concludes that exposure is governed by concurrent beams, loading and user
position and that a single-configuration worst case is inadequate, with [Loh 2020] supporting the
spatial half of that claim. The included records do not settle the question; they measure
different objects, and none states an uncertainty interval wide enough to explain the whole gap.

**Contradictory findings, both sides reported.** (i) *Is one short-term measurement enough?*
[Adda 2023] finds that a single hourly factor brings 6-minute estimates within about ±10 % on
three independent series; [López 2022] argues from the protocol literature that extrapolation
factors "not enough to compensate the overestimation of the power density" and that protocols
should record per-band peak, modulation and frequency instead. The conflict is not resolved by
appraisal level. (ii) *Does beamforming lower or raise local exposure?* [Kumar 2024] reports
downlink field falling from 1.58 to 0.81 V/m over distance with a directive beam while uplink
values under weak reference-signal conditions reach 19–21 V/m; [Loh 2021] reports that more
simultaneous beams raise the probability of higher values; [Chiaraviglio 2023] finds the handset
dominant and base-station traffic exposure nearly imperceptible with line-of-sight an order of
magnitude below non-line-of-sight; [Loh 2020] finds the maximum staying at the antenna plane at
1.37–3.09 V/m whatever the beam profile. (iii) *Does a RIS change exposure?* [Cui 2024] derives
that a reflective-only RIS is exposure-negligible and that beamforming operation needs a
distance/height rule verified in reflective-only mode; [Salem 2024] reports passive RIS leaving
exposure unchanged and active RIS raising maximum power density, with a factor its own tables do
not reconcile. (iv) *Are reference levels approached or not?* [Kiouvrekis 2026] concludes that all
values stayed far below the limits while its own outliers reach 25–60 V/m against the 28 V/m level
it cites; [Delidimitriou 2026] reports a mean of 0.42 mW/m² with band peaks to 82 % at 3.6 GHz;
[Ikuyo 2022] adds a third position through the reference-level/basic-restriction distinction.

### 3.6 Open challenges

**Instrument-level reference data.** The included set contains no record that validates an
estimator trained on simulator output against measured fields, and the one estimator benchmarked
on measured data under-covers its own stated intervals [Liu 2026]. A calibrated, openly documented
measured reference map would change the evidential status of this whole strand; the included
records do not provide one.

**Uncertainty propagation from calibration to conclusion.** [Ben Chikha 2024] tabulates band
uncertainty and does not propagate it; [Ramos 2022] reports "good agreement" without a budget;
[Delidimitriou 2026]'s expanded uncertainty exceeds the contrasts it draws. The included records
show that the components of a calibration chain are known in this field, and that joining them to
a stated uncertainty on the final exposure statement is not yet routine in the reporting.

**Above 6 GHz.** [Xu 2022], [Salem 2024] and [Herssens 2024] compute; only [Xu 2022] carries a
near-field/far-field comparison and its own limitation names the missing element — experimental
data from live networks. Within the included set, 26–28 GHz statements are modelling statements,
and [Herssens 2024]'s results are never normalised to reference levels.

**Indoor versus outdoor.** The records whose deployment is explicitly indoor or single-room are
[Ramos 2022], [Loh 2020], [Loh 2021], [Raveendran 2022] and [Ikuyo 2022]; the large campaigns are
street-level or national outdoor series [Kiouvrekis 2026; Henao 2020; Delidimitriou 2026; Liu
2026; Berisha 2026; Mallik 2024a; Mallik 2024b]. The adaptive-indoor half of the question
therefore rests on five records, two of them room simulations or room dosimetry.

**Temporal resolution.** [Adda 2023] and [Mootoo 2025] treat time as the object of analysis;
[Kiouvrekis 2026]'s trend tests use semester means with n = 12 (6 for 700 and 3600 MHz) and no
multiplicity adjustment. Long-term claims rest on these three records.

**Validation design in learned mapping.** [Berisha 2026] shows that the choice between a random
hold-out and buffered spatial folds moves R² by more than a fifth, and [Liu 2026] shows that point
accuracy and interval coverage can move in opposite directions. The included records contain no
shared benchmark, shared data or shared metric set that would let a reader compare reconstructions
across studies.

**Retraction verification.** Twelve included studies carry `retraction: unchecked` (§1.2, item 9).
Unchecked is not retracted, and they remain in this review; but their retraction status is an open
verification item rather than a settled fact.

**Scope of the evidence relative to the question.** The included set addresses measurement,
calibration, exposure assessment and map reconstruction. It contains two records whose placement
follows the retrieval lens rather than the paper's own topic — an outdoor street-level prediction
study in the interior-mapping branch [Berisha 2026] and an analytical dosimetry study with no
learning component in the machine-learning branch [Herssens 2024]. Branch labels are retrieval
lenses, not eligibility conditions, and this review does not re-decide them per paper.

### 3.7 Conclusion

Within the included evidence, the reviewed field is best described as three loosely coupled
practices rather than one line of work. The metrological practice is the most mature: it has
traceable calibration chains, explicit extrapolation and averaging rules, and uncertainty budgets,
and its remaining weakness is joining those budgets to final exposure statements. The
beamforming-measurement practice is in transition: it has established that exposure from
massive-MIMO and 5G systems is a distribution governed by concurrent beams, loading and user
position, and it has not yet converged on a common reporting scheme or resolved whether the
handset or the network dominates. The mapping practice is the most rapidly changing: between 2024
and 2026 it moved from sparse-observation interpolation to learned reconstruction and forecasting,
and its binding constraint is now validation rather than model capacity — measured reference
data, calibrated intervals and spatial cross-validation separate the records that carry claims
from those that only report accuracy on simulator output.

Two conclusions this review deliberately does not draw. It makes no aggregate quality statement
and no ranking: appraisal vectors qualify individual claims and never select or exclude a study
(I3). And it makes no statement about the field's coverage: 91 advanced records remained
unresolved because no full text could be obtained, 12 included records have an unchecked
retraction status, and amendment A1 left a 2019–2021 retrieval gap on one source for branch 1.
These are limits on what this review could see, and the review ends `PROTOCOL_PARTIAL` because of
them, not because the literature was found wanting (I5, R-3.1-27).

---

## 4. Next-search worklist

Forward-looking proposals only. Nothing here changes the frozen protocol until it is approved
under §4.5; no past query string, count, exclusion or screening decision appears in this list, and
every entry is a proposal (R-7-05, R-7-06).

**Open work**

- Branch 1: complete full-text retrieval for the unresolved advanced records — S0002, S0007, S0008, S0009, S0010, S0011, S0025, S0029, S0031, S0034, S0039, S0048, S0059, S0071, S0074, S0083, S0087, S0090, S0101, S0102, S0103, S0104, S0105, S0106, S0107, S0110, S0113, S0114, S0115, S0117, S0125, S0126, S0131, S0133, S0157, S0159, S0160, S0161, S0163, S0165, S0166, S0167, S0168, S0174, S0175 — and re-classify each once its text is in hand.
- Branch 2: complete full-text retrieval for S0333, S0335, S0336, S0337, S0338, S0340, S0343, S0344, S0345, S0347, S0348, S0349, S0353, S0361, S0363, S0365, S0371, S0375, then decide their eligibility against the amended subtopic wording.
- Branch 3: complete full-text retrieval for S0245, S0248, S0250, S0251, S0252, S0254, S0256, S0260, S0261, S0275, S0277, S0278, S0279, S0280, S0281, S0282, S0293, S0296, S0316, S0317, S0318, S0319, S0320, S0321, S0322, S0325, S0326, S0327.
- Subtopic 2: recover abstracts or landing records for the candidates still awaiting one — S0192, S0196, S0197, S0198, S0200, S0201, S0202, S0203, S0204, S0205, S0206, S0207, S0208, S0209, S0210, S0211, S0212, S0213, S0214, S0215, S0217, S0218, S0219, S0220, S0221, S0222, S0223, S0224, S0225, S0226, S0227, S0228, S0229, S0230, S0231, S0232, S0233, S0234, S0235, S0236, S0237, S0238, S0239, S0240, S0241, S0242, S0243 — then screen them against the amended wording.
- Chasing: run the §4.6 trigger evaluation for each of the three branches before any chase round, then define seeds where a trigger is met. Proposed seeds for that evaluation: [Bhatt 2022] and [López 2022] reference lists, [Loh 2021] and [Adda 2023] reference lists (the two most procedure-rich records), and [Ikuyo 2022] for its guideline lineage.
- Retraction: re-check the included studies whose status is `unchecked` — S0118, S0122, S0124, S0139, S0145, S0150, S0297, S0306, S0308, S0323, S0324, S0367.

**Gaps**

- Branch 2's approved method family "cooperative sensing and learning-based detection in dense IoT deployments" has no drawn category and no included study whose technique is a detection or classification method: unassessed under this retrieval base, not absent from the field.
- The adjacent category "SDR classification and jamming front-ends" in branch 1 is filled by one context-only `[X]` and no `[E]` citation: unassessed.
- Categories whose only drawn citations are simulation-design: "Sparse-observation field-map reconstruction" ([Mallik 2024a], [Jia 2025]), "Exposure-aware RIS deployment assessment" ([Salem 2024]) and, on its `{sim}` leaf alone, "Non-redundant spherical near-field sampling" ([Zheng 2026]) — unassessed against measured reference data.
- Category omitted because its only included paper is not drawn: "instrument and protocol review" ([Bhatt 2022]) — unassessed.

**Terms to try** (each occurs in an included paper's title, abstract or table rows and is neither
an approved scope term nor an approved method family)

- exposimeter · incident power density · power reduction factor · compliance boundary ·
  body-shadowing correction · microenvironment · kriging · conformal prediction

**Where to look** (sources or venues in which included papers cluster that were not planned
sources)

- Springer journals (Annals of Telecommunications; Environmental Monitoring and Assessment;
  Physical and Engineering Sciences in Medicine), IAES International Journal of Electrical and
  Computer Engineering, URSI AT-RASC proceedings, ACM proceedings (DOI prefix 10.1145),
  Research Square preprints.

---

## 5. Paper table

One row per DELTA record. Column notes: **Authors** gives the first author's family name as
recorded in the version read, followed by `et al.` (full lists not retrieved); **Venue** is at
publisher-host granularity where the index carried no journal title; **Type** is the indexing
record's type; **Peer review** is reported separately from type (I4) and distinguishes the
version read; **Access** is the access status of the record (all included records are
`FULL_TEXT`); **E–T–A** gives the three appraisal labels with a grounded rationale and is a
description of methodological adequacy, not a risk-of-bias score or a certificate. `D` = domain,
`E` = evidence design, `L` = lens/problem, `T` = technique.

| ID | Title | Authors | Year | Venue | Type | Peer review | D | E | L | T | Key finding | Limitations | E–T–A | Access | Identifier |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S0003 | Assessment of Radio Frequency Electromagnetic Field Exposure Induced by Base Stations in Several Micro-Environments in France | Ben Chikha et al. | 2024 | IEEE Access | article | peer reviewed | Public downlink exposure in 70 French micro-environments (Paris, Massy, three villages) | Field campaign plus bench reference: ExpoM-RF4 dosimeter, per-band correction against a Tektronix RTSA with tripod probe | Metrological quantification; body-loaded dosimeter readings must be corrected before cross-band comparison | Quadratic mean/std/median E per band 700–3500 MHz; correction factor per band; K-Means over 9-D data | Corrected downlink exposure stays well below ICNIRP in every microenvironment, highest in Paris | Non-user scenario only; uplink deferred; band-wide corrections with wide spread (1800 MHz 0.44 ± 0.40) | E Adequate (three areas plus external-reference comparison); T Adequate (protocol, devices, counts given); A Limited (band uncertainty not propagated into exposure tables) | FULL_TEXT | doi:10.1109/access.2024.3363914 |
| S0006 | Infinite Limits of Convolutional Neural Network for Urban Electromagnetic Field Exposure Reconstruction | Mallik et al. | 2024 | IEEE Access | article | peer reviewed | 1 km² Lille city-centre map at 5.89 GHz, 120 W, 20–100 sensors/km² | Simulation only: reference and samples from a 3D ray tracer; baselines EME-Net, EMGAN, Gaussian process | Map reconstruction from few fixed sensors without a complete reference map | Convolutional neural tangent kernel as imputation kernel; 32×32 and 64×64 grids; two channel priors | RMSE falls from 7.47 × 10⁻³ to 4.35 × 10⁻³ V/m as density rises 20→100; ahead of EME-Net and near EMGAN, with no training set | Degrades at low density; simulator cannot replicate true maps; single band | E Limited (observations and reference are simulated); T Adequate (kernel, priors, grids, baselines stated); A Adequate (error distributions across densities, resolutions and transmitter counts) | FULL_TEXT | doi:10.1109/access.2024.3380835 |
| S0021 | Methodology Based on Vector and Scalar Measurement of Traffic Channel Power Levels to Assess Maximum Exposure to Electromagnetic Radiation Generated by 5G NR Systems | Adda et al. | 2022 | IEEE Access | article | peer reviewed | 5G NR gNB maximum exposure: bench plus three line-of-sight sites | Mixed: vector signal generator to analyser bench on QPSK/256QAM; on-site analyser with a UE forcing a full-loaded frame; reference probe | Maximum-power extrapolation when traffic beams exceed broadcast-channel power | Maximum power on the traffic channel from per-resource-element power; vector and scalar (zero-span) routes | A traffic beam forced at the probe makes resource-element power a valid maximum-power reference needing no correction | Zero span needs a full loaded frame; three line-of-sight sites; extraction lost some tables; the printed t/p pair is impossible | E Adequate (bench plus three sites against an in-situ reference); T Adequate (equations, settings, step-by-step appendix); A Adequate (uncertainty-qualified per-site comparison plus a vector/scalar test) | FULL_TEXT | doi:10.1109/access.2022.3145674 |
| S0032 | EVALUATION OF THE EM FIELD EXPOSURE IN THE RANGE OF 4G FREQUENCIES IN THE LABORATORY ENVIRONMENT | Andriychuk et al. | 2023 | Computer Design Systems Theory and Practice | article | peer reviewed | Laboratory, 4G bands (0.9, 1.8, 2.45 GHz) plus a 466 MHz reference; grounded human as cylindrical monopole | Analytical plus testbed, unjoined: SAR formulas never evaluated numerically; spectra from a USB analyser and four-microstrip array; no phantom | Whether a 1–150 MHz cylindrical-antenna SAR model carries to 4G and can be checked affordably | Cylindrical-monopole theory (induced current, dissipated power, whole-body SAR); sweeps at −30 dBm, 100 kHz RBW | The setup resolves spectra but cannot yield an absolute exposure value; the stated aim to compare computation and experiment is unmet | Antenna gain prevents extracting real signal strength; model verification deferred; no SAR or field outcome | E Limited (model carries the claim, experiment cannot supply the field); T Limited (coefficients deferred, error budget qualitative); A Inadequate (no SAR or field outcome and no model–experiment comparison) | FULL_TEXT | doi:10.23939/cds2023.01.082 |
| S0045 | Electromagnetic Characterization of UHF-RFID Fixed Reader in Healthcare Centers Related to the Personal and Labor Health | Ramos et al. | 2022 | IEEE Access | article | peer reviewed | UHF-RFID fixed reader in a hospital ward and a care room; workers, patients, implant wearers | Mixed: in-situ campaign with radial scans at two heights; semi-anechoic chamber pattern and ERP; deterministic 3D ray launching | Whether localised reader fields stay under worker/public and device-immunity levels in a care room | 2D contour mapping of measured field; in-house 3D ray launching with diffraction, Fresnel coefficients and material tables | A fixed UHF-RFID reader stays far below ICNIRP-2020 and the immunity level; contour maps plus ray launching give a workable compliance workflow | Simulation agreement only "good"; exposure treated as infrequent; device interference untested | E Limited (maps validated only by visual radial comparison); T Adequate (equipment, geometry, parameters reported); A Limited (maxima tabulated without an uncertainty budget; "no risk" rests on qualitative agreement) | FULL_TEXT | doi:10.1109/access.2022.3156477 |
| S0047 | Demonstration of Safe Electromagnetic Radiation Emitted by 5G Active Antenna Systems | Kumar et al. | 2024 | arXiv (preprint) | preprint | not peer reviewed (preprint) | Outdoor 5G NR exposure near a UE at 3.775 GHz; probe at 10/150/400 cm | Testbed, emulated: generator-fed low/high-directivity antennas as beam proxy; handset with drive-test tool for uplink level; field meter at 6-min averaging | Whether broadcast-channel extrapolation misestimates exposure from dynamic beams, especially uplink | Downlink runs over four bandwidths with low versus high-directivity antennas; uplink runs at two reference-signal levels during audio/video traffic | Beamforming lowers near-UE downlink exposure (1.58→0.81 V/m over distance), but weak-reference uplink reaches 19–21 V/m at 10 cm | The horn is not an accurate representation of an active antenna system; single frequency and handset; 6-min averaging | E Limited (no real active antenna system measured); T Adequate (equipment, bandwidths, error vector magnitude reported); A Limited (no uncertainty intervals; exceedance stated only as "many orders") | FULL_TEXT | doi:10.48550/arxiv.2406.07910 (preprint) |
| S0058 | Dominance of Smartphone Exposure in 5G Mobile Networks | Chiaraviglio et al. | 2023 | IEEE Transactions on Mobile Computing | article | peer reviewed | Commercial 5G deployment: 26 outdoor points 124–1134 m plus paired line-of-sight/non-line-of-sight indoor rooms | Field campaign with a purpose-built framework: narrowband analyser with directive antenna, handset with synthetic traffic, exposure-per-Mbps fitting | Separating handset from base-station exposure where dual connectivity and carrier aggregation complicate measurement | Band-by-band sweeps with automatic reference-level tuning, directive orientation to isolate sources, double-exponential exposure-per-Mbps model | The handset dominates 5G exposure (5G at most 38 % of the handset total; base-station traffic contribution "almost imperceptible"); line-of-sight about an order of magnitude below non-line-of-sight | One handset model and one base station; synthetic traffic; fitted coefficients may be metric-dependent | E Adequate (26 points spanning distance, sight condition and two indoor rooms); T Adequate (instrument chain, algorithm and parameter tables); A Adequate (stacked breakdown with confidence intervals, sensitivity analysis, limits disclosed) | FULL_TEXT | doi:10.1109/tmc.2023.3252662 |
| S0062 | High Noon for Mobile Networks: Short-Time EMF Measurements to Capture Daily Exposure | Adda et al. | 2023 | IEEE Transactions on Instrumentation and Measurement | article | peer reviewed | Four Italian long-term monitoring sites with homogeneous user distribution | Field campaign: 6-min samples over 23–61 days per site, ANOVA on site and day type, independent validation on three further series | Whether working-hour 6-/30-min measurements can stand in for the 24-hour average | Remote monitoring stations, resampling to 6 min, root-sum-square combination, daily-average estimation equation | Working-hour samples overestimate the daily average by 5–30 %; one hourly factor brings estimates within about ±10 % on three independent series | Assumed location-independent factor; suspected clock flaw at one station; four sites only | E Adequate (four long-term series plus three independent validation series); T Adequate (instruments, band set, resampling and equations); A Adequate (error distributions, ANOVA, independent validation, positive bias stated) | FULL_TEXT | doi:10.1109/tim.2023.3324354 |
| S0092 | Electric Field Evaluation of Reconfigurable Intelligent Surface in Wireless Networks | Cui et al. | 2024 | arXiv (version read); IEEE DySPAN 2024 by identifier | conference-paper | peer reviewed (version read is the arXiv copy) | RIS-assisted 5G/6G: passive RIS as secondary transmitter, 10 × 10 m area, user at 1.5 m | Analytical model checked against ray tracing in reflective-only mode; regulatory review; measurement method proposed only | Where to place a RIS so that peak field stays within limits in reflective-only and beamforming modes | Closed-form field with element pattern and phase shift, peak search over the area, derived minimum distance and height | Reflective-only RIS is exposure-negligible; beamforming operation needs the derived distance/height rule | Verification covers reflective-only mode only; 10 V/m used "for illustration purposes"; no measurement | E Limited (the beamforming rule carrying the conclusion is unverified); T Adequate (equations, pattern, sizes, frequencies, settings); A Limited (results relative, judged against an illustrative level not tied to a cited regulation) | FULL_TEXT | doi:10.1109/dyspan60163.2024.10632800 |
| S0095 | Physics-Informed Representation Alignment for Sparse Radio-Map Reconstruction | Jia et al. | 2025 | ACM proceedings (series not retrieved) | conference-paper | peer reviewed | Urban macro-cell path-loss maps at 5.9 GHz, 1 m pixels, 23 dBm at 1.5 m | Simulation benchmark only: 700 maps with no terrain overlap, ray-traced ground truth, four baselines, three sampling setups | Reconstructing radio maps from sparse, uneven observations when learned features are not physically aligned | Dual U-Net: physics-informed losses from a discretised Helmholtz residual, then diffusion refinement with anchor conditioning | Normalised error 0.0031 against 0.0049 for the strongest diffusion baseline; an ablation without the physical loss degrades to 0.0046 | Computationally heavy and hyperparameter-sensitive; one dataset | E Limited (ground truth is simulated on a single dataset); T Limited (diffusion steps and network widths not reported); A Limited (headline "37.2 %" matches no table entry; two named baselines absent from the results table) | FULL_TEXT | doi:10.1145/3746027.3758161 |
| S0118 | It is mandatory to review environmental radiofrequency electromagnetic field measurement protocols and exposure regulations | López et al. | 2022 | Frontiers | journal article | peer reviewed | General-population environmental monitoring across 3G–5G bands | Narrative, citation-based argument: no measurements, no search protocol; cited standards and in-vitro/in-vivo studies | Exposimeter and broadband protocols cannot resolve co-band sources or retain peak/temporal behaviour | Argument from measurement-technology limits: band count, resolution bandwidth, maximum-hold trace, averaging windows | Protocols and limits should record per-band peak, modulation and frequency rather than averaged intensity alone | No limitations section; illustrative examples; an opinion piece | E Limited (recommendations rest on selected citations, no systematic appraisal); T Adequate (each assertion anchored to a named standard, so the reasoning is auditable); A Limited (no quantified error, no comparative protocol evaluation) | FULL_TEXT | doi:10.3389/fpubh.2022.992645 |
| S0122 | A Monte Carlo Analysis of Actual Maximum Exposure From a 5G Millimeter-Wave Base Station Antenna for EMF Compliance Assessments | Xu et al. | 2022 | Frontiers | journal article | peer reviewed | 28 GHz base station (8 × 24 patch array) and the public compliance boundary in its radiating near field | Simulation: full-wave near fields at 5 mm sampling with a 1000-draw Monte Carlo of beam scheduling; no measurement | Whether far-field power reduction factors stay conservative for mmWave arrays whose compliance boundary is in the near field | Codebook of 34 beams, user distribution, multinomial assignment, 95th-percentile power reduction factors, compliance distances | 95th-percentile factors of 0.15 and 0.12 against 0.32 below 6 GHz keep near-field assessment conservative; compliance distances shrink accordingly | One array; reused user distribution and full-buffer load; live-network experiments named as needed; sample-count inconsistency in text | E Adequate (full-wave fields with a 1000-draw Monte Carlo substantiate the comparison); T Adequate (model, codebook, sampling and equations reported); A Adequate (compliance distances tabulated on a percentile basis with sensitivity and disclosed limits) | FULL_TEXT | doi:10.3389/fpubh.2021.777759 |
| S0124 | Non-redundant spherical near-field sampling for efficient incident power density assessment for Electromagnetic Safety | Zheng et al. | 2026 | Frontiers | journal article | peer reviewed | Incident power density above 6 GHz: simulated 18 GHz horn, 300 mm sphere | Numerical: simulated near-field data under three sampling schemes, transformed to far field and compared against full-wave simulation, with a noise sweep | Equal-angle spherical sampling oversamples the poles and inflates compliance-measurement effort | Equal-angle grid against non-redundant spiral and particle schemes; spherical wave expansion; 4 cm² averaging | Non-redundant sampling removes about 40 % of the points at a sub-0.2 dB accuracy cost (0.13–0.17 dB deviation) | One simulated horn at one frequency; efficiency shown only by point count | E Limited (accuracy substantiated numerically, no measured data, so the acquisition-time benefit stays a point-count argument); T Adequate (geometry, mode count, point generators, transformation chain and noise design); A Adequate (deviations quantified in dB against two references plus a noise sweep) | FULL_TEXT | doi:10.3389/fanpr.2025.1738329 |
| S0139 | An Assessment of the Radio Frequency Electromagnetic Field Exposure from a Massive MIMO testbed | Loh et al. | 2020 | arXiv (preprint) | preprint | not peer reviewed (preprint) | 2.63 GHz massive-MIMO testbed, 64 of 128 antennas active, 15 × 7.5 × 3 m room, eight scenarios | Testbed: zero-forcing precoded OFDM after channel feedback, 56 grid positions per scenario, calibrated triaxial probe, per-user error rate as control | Exclusion-zone assessment assumes maximum power in every direction, which beam focusing makes unrealistic | SDR massive-MIMO array with distributed transceivers and synchronisation; channel-power heat maps converted to field maps | Maximum exposure stays at the antenna plane, varying only between 1.37 and 3.09 V/m across beam profiles and user counts | No limitations section; traffic variation, obstacles, user density and interference deferred | E Adequate (eight measured scenarios with error-rate verification); T Adequate (instruments, traceable calibration, waveform and precoding); A Limited (heat maps and prose only, no per-scenario values or uncertainty) | FULL_TEXT | arXiv:2008.04345 (preprint) |
| S0145 | A Study of Experiment-based Radio Frequency Electromagnetic Field Exposure Evidence | Loh et al. | 2021 | arXiv (preprint) | preprint | not peer reviewed (preprint) | Indoor testbed room, 96 active antennas; nine probe/user configurations, up to four beams from 19 azimuthal directions | Testbed: 228,872 field measurements with traceable calibration; CDFs over beam number, direction, data rate and distance; handset versus probe cross-check | Massive-MIMO exposure is stochastic and must be characterised against beams, rates and positions rather than one worst case | 128-channel SDR array with defined waveforms; statistics of measured field versus distance and load | More simultaneous beams raise the probability of higher fields; allocation from 54 to more than 756 blocks moves the share above the noise floor from about 6 % to above 87 % | No limitations section; user position only named; hardware described elsewhere | E Adequate (very large measured dataset, traceable calibration, second receiver chain); T Adequate (calibration chain, waveform, modulation and allocation reported); A Limited (qualitative CDF and trend statements without tabulated statistics or uncertainty) | FULL_TEXT | arXiv:2112.09637 (preprint) |
| S0150 | Sitara: Spectrum Measurement Goes Mobile Through Crowd-sourcing | Smith et al. | 2019 | arXiv (preprint) | preprint | not peer reviewed (preprint) | Crowd-sourced spectrum measurement in the 902–928 MHz band: volunteers, a ~28,000 m² site, a twelve-device passive deployment | Testbed: throughput, power and battery runs, interferer link tests, an outdoor localisation trial, a twelve-node campaign, one demodulation | No SDR is portable, cheap and autonomous enough for hundreds of volunteers, so distributed real-mobility measurement is hard to collect | Credit-card transceiver with Bluetooth backhaul, buffer rotation, compression, phone app and server | A $38 node with 64/104 kS/s sampling, 18–180 mW and up to a week on a large cell makes hundreds-of-node crowd-sourced measurement practical; localisation about 9 m from truth | Sample of devices too small; narrowband below 1 GHz only; oscillator temperature dependence; no duty-cycle quantification | E Adequate (bench metrics plus real multi-device deployments); T Adequate (hardware, firmware, commands, server stack, open repository); A Limited (metrics rest on one or two devices with no dispersion) | FULL_TEXT | arXiv:1905.13172v1 (preprint) |
| S0244 | instruments to measure environmental and personal radiofrequency electromagnetic field exposures an update | Bhatt et al. | 2022 | Physical and Engineering Sciences in Medicine | review | peer reviewed | Instruments for environmental and personal exposure assessment, 100 kHz–6 GHz; mmWave largely unmeasurable by the reviewed tools | Narrative review: three databases, a stated window, professional and agency material; seven phone-based and the standalone families described | Proxy exposure measures misclassify, so which tools give objective band-resolved data for epidemiology | Descriptive comparison of parameters, band coverage, detection limits, size, battery, vendor uncertainty and validation findings | Phone-based tools enable population-scale data but remain constrained by platform access, power inference, per-handset calibration, body shadowing and absent mmWave capability | No dedicated limitations section; previously reviewed devices cited rather than re-reviewed; screening yield unreported | E Limited (three databases and a stated window, but narrative selection with unreported yield); T Limited (keywords and window given, screening and counts not); A Limited (validation figures quoted per tool without harmonised metrics or uncertainty) | FULL_TEXT | doi:10.1007/s13246-022-01146-y |
| S0247 | geospatial mapping and 7 year temporal trends of electromagnetic field bands in cyprus | Kiouvrekis et al. | 2026 | Environmental Monitoring and Assessment | article | peer reviewed | Cyprus national monitoring 2017–2023: eleven bands from FM/VHF/UHF-TV to 700–3600 MHz at fixed positions | Field campaign: frequency-selective spot measurements in twelve half-yearly campaigns; kriging with a Voronoi fallback; non-parametric trend tests on semester means | Whether band-resolved exposure shows national hotspots and monotonic trends during 5G deployment | Protocol keeping the maximum of three axes rather than the 6-min average; semivariogram fitted by leave-one-out | Mobile bands trend upward (800 MHz p = 1.56 × 10⁻⁵, plus 1800, 2100, 2600, VHF, UHF-TV) while broadcast bands stay flat | Outdoor ambient only; no indoor or pulsing 5G; instrument settings and timing uncontrolled; sample growth after 2020/21 | E Limited (coherent seven-year series but instrument models, resolution bandwidth and per-band cross-validation missing); T Limited (protocol and tests named, acquisition settings and kriging diagnostics absent); A Inadequate (the "far below" claim contradicts the paper's own 25–60 V/m outliers against its cited 28 V/m level; eleven tests without multiplicity adjustment) | FULL_TEXT | doi:10.1007/s10661-026-15361-7 |
| S0253 | machine learning based frequency selective rf emf exposure prediction in mobile communication systems using spatial and temporal features | Berisha et al. | 2026 | Research Square (preprint) | preprint | not peer reviewed (preprint) | Street-level frequency-selective exposure, Prishtina; seven bands; 15 dates, 2023–2024 | Field campaign: 39,333 band-level observations under random hold-out, five-fold buffered spatial folds and leave-one-date-out | Whether frequency-selective predictions transfer to unseen locations and dates, and how validation strategy matters | Twelve regressors on twelve predictors, re-tuned in each of 21 folds with a fixed seed | Best R² 0.765 on random hold-out but 0.529 under spatial folds; leave-one-date-out normalised error 0.82–0.96; downlink R² 0.048 and −0.005 | No transmit-power, antenna, sight or traffic predictors; not forecast-style; residual autocorrelation; 20-station inventory | E Adequate (39k in-situ observations under three leakage-controlled lenses plus an ablation); T Adequate (features, search spaces, folds, seed, hardware, metrics; analyser settings absent); A Adequate (normalised error, per-band breakdown, non-parametric tests, self-critical treatment of an R² artefact) | FULL_TEXT | doi:10.21203/rs.3.rs-11202257/v1 |
| S0257 | electromagnetic pollution maps as a resource for assessing the risk of emissions from mobile communications antennas | Henao et al. | 2020 | International Journal of Electrical and Computer Engineering | article | peer reviewed | Urban centre and main roads of Manizales, Colombia; 850 and 1900 MHz bands, LPWAN and Wi-Fi | Field campaign: one city mesh campaign per band, then Delaunay triangulation into a map; no reference instrument | Colombia has no explicit measurement norm, so composite pollution sums band-specific sources | Broadband isotropic probe with positioning; source and intensity vectors, mesh averaging, total contribution | Pollution concentrates in the base-station-dense centre of the city | No dedicated limitations section; sampling unreported; broadband probe cannot resolve per-band sources | E Limited (city campaign supports a spatial-pattern claim but sampling is unreported); T Limited (flow chart and equations given, mesh size, height and settings not); A Limited (colour map plus qualitative claim, no numeric levels, inconsistent energy/intensity pairs) | FULL_TEXT | doi:10.11591/ijece.v10i4.pp4244-4251 |
| S0258 | rf emf bystander exposure in the 5g era measured across various microenvironments in greece | Delidimitriou et al. | 2026 | Annals of Telecommunications | article | peer reviewed | Bystander exposure in 76 microenvironments across three Greek areas, 2023–2025 | Field campaign: 16,990 band-resolved points, traffic strata, repeated microenvironments, body-shadowing experiment | Non-user exposure is not reported separately, so its uplink/downlink and indoor/outdoor split is unknown | Band-resolved exposimeter with 17 bands including 3.6 GHz TDD and Wi-Fi; band contributions and peak-to-mean ratios | Downlink/uplink field ratio about 1.3; mean 0.42 mW/m²; downlink 72 % outdoors vs 58 % indoors; 3.6 GHz about 2 % mean but peaking to 82 % | Single exposimeter and body shadowing; not a 24-h traffic design; outdoor data from one city; cited ceiling | E Adequate (large stratified campaign with repeated microenvironments and a shadowing experiment); T Adequate (bands, sampling, protocol and uncertainty equations, though one table is not reproducible); A Limited (expanded uncertainty of 153–175 % exceeds most contrasts and no inferential test accompanies them) | FULL_TEXT | doi:10.1007/s12243-026-01143-2 |
| S0264 | emforecaster a deep learning framework for time series forecasting in wireless networks with distribution free uncertainty quantification | Mootoo et al. | 2025 | IEEE Transactions on Network Science and Engineering (version read: arXiv preprint) | article | peer reviewed (version read is a preprint) | EMF series from six Italian monitoring sites plus 17 short 24-hour series in Ordu | Computational benchmark: point-forecast error for horizons 96–512 against eight baselines, five seeds, plus split-conformal prediction | Forecasting needs distribution-free uncertainty, while prior work is short-horizon without coverage guarantees | Patch-based backbone with reversible instance normalisation and temporal/patch mixing; conformal interval reporting | Mean squared error 0.3019 against 0.3488 and 0.7744 for the strongest and weakest baselines at a 96-step horizon, with intervals kept sharp | No limitations section; conformal validity assumes stationarity; only error reported, no dispersion | E Adequate (multi-site, multi-horizon benchmarking with five seeds and modern baselines); T Adequate (architecture, hyperparameters, seeds, conformal parameters; per-seed spread absent); A Limited (only one error metric, and two baseline columns identical in most rows) | FULL_TEXT | doi:10.1109/tnse.2025.3592574 |
| S0297 | glip electromagnetic field exposure map completion by deep generative networks | Mallik et al. | 2024 | arXiv (preprint; accepted at IEEE PIMRC 2024) | preprint | peer reviewed (accepted); version read is a preprint | 1 km² of central Lille at 5.89 GHz, 20–100 random fixed sensors | Simulation: reference maps and sensor values from a ray tracer; compared with a random-input prior at four densities | Generative map reconstruction needs large simulated maps; can a generator-only prior work from under 1 % observed pixels | U-Net-derived generator with masked reconstruction loss, fixed optimiser and epoch budget | Mean squared error 2.679 × 10⁻⁵ at 100 sensors against 1.736 × 10⁻⁴ for a random-input prior; at 20 sensors the map is not represented | No limitations section; 20-sensor case fails; sensor placement limited to specific fixtures | E Limited (accuracy tested only against ray-tracer output and an ablation); T Limited (architecture and optimiser given, grid and dataset sizes not); A Limited (no kriging baseline, no repeated runs, non-monotonic baseline error) | FULL_TEXT | arXiv:2405.03384v1 (preprint) |
| S0306 | b exposnet bayesian deep learning for emf exposure mapping with uncertainty quantification | Liu et al. | 2026 | arXiv (preprint) | preprint | not peer reviewed (preprint) | Urban outdoor downlink exposure on drive-test routes in three French cities; 700–3500 MHz antenna maps | Field campaign: three measured sample sets aggregated to 50 m centres, contiguous split, universal kriging benchmark | Deterministic maps hide exposure variability, so an uncertainty-aware estimator is needed | Convolutional trunk with a Bayesian output head, variational training and Monte Carlo passes | Root-mean-square error 0.357 against 0.670 V/m and better ranked probability score than kriging, but nominal 95 % intervals achieve 79.17 % coverage | Empirical coverage of the nominal 95 % interval is 79.17 %, disclosing substantial under-coverage; recalibration deferred; one test region | E Adequate (three-city measured data with a held-out region and kriging benchmark); T Adequate (features, architecture, prior, variational objective, splits); A Limited (one test region, no seed spread, "better uncertainty" claimed on an under-covering calibration) | FULL_TEXT | arXiv:2610.41913v1 (preprint) |
| S0308 | multi modal conditioned high resolution transformer for urban electromagnetic field map prediction | Kim et al. | 2026 | arXiv (preprint) | preprint | not peer reviewed (preprint) | Urban macro-cell maps at 3.5 GHz; one city topology, 256 layouts, simulated ground truth | Simulation: 768 maps from a commercial simulator, one random split, layouts recurring across splits, four ablations | Antenna parameters and radiation patterns are concatenated as channels rather than used to condition features | Transformer with feature-wise modulation of antenna parameters and cross-attention over pattern tokens; combined reconstruction loss | Test MAE 0.0461 against 0.0616 for a U-Net baseline; hotspot intersection-over-union 0.406 against 0.300–0.326; conditioning, not scale, carries the gain | One topology and simulated ground truth, so within-topology generalisation only; single seed; simulator settings absent; a test-time-augmentation row contradicts the reported gain | E Limited (ablations support the architecture comparison but every map comes from one simulator and topology); T Adequate (architecture, losses, optimiser, epochs, seed, augmentation steps); A Limited (four metrics and ablations, but single-seed estimates and a self-contradictory augmentation row) | FULL_TEXT | arXiv:2606.27671v1 (preprint) |
| S0323 | An Appraisal Among Wired, Hybrid and Wireless Smart Homes to Mitigate Electromagnetic Radiation | Raveendran et al. | 2022 | Frontiers | journal article | peer reviewed | One 7 × 5 × 3 m all-wood apartment, twelve IoT devices at 2.45 GHz, wired/hybrid/wireless | Simulation (time-domain solver) with one validation point against a measurement in a different-material room; wired baseline assumed silent | Whether wireless IoT raises indoor radiation at 2.45 GHz, and by how much | Building and network tools feeding a patch antenna model; field and domain maxima across twelve configurations | Radiation rises with device count but not proportionally, with position and walls dominating; the headline percentage is not supported | One frequency, one room, wood only, simultaneous excitation; the abstract's percentage is impossible against a zero wired baseline | E Limited (one simulated room plus a single-point check in a different-material room); T Limited (solver, materials, devices, power given; mesh, permittivity, convergence and coupling omitted); A Inadequate (the headline comparison rests on a zero-by-assumption baseline its own table contradicts; no uncertainty, no limit) | FULL_TEXT | doi:10.3389/fbuil.2021.764295 |
| S0324 | Measurement and Exposure Assessment of Intermediate Frequency Magnetic Fields From Electronic Article Surveillance Gates in Libraries | Ikuyo et al. | 2022 | Frontiers | journal article | peer reviewed | Intermediate-frequency magnetic fields of five article-surveillance gates in Japan (220 Hz–14 kHz); worker passage and desk exposure | Mixed field and numerical: dense zone grids, the standard 45-point grid per gate, a room grid, and impedance-method dosimetry in a voxel model | Comparing passage and whole-shift desk exposure across gates | Three-axis meter with phase reference; phasors and ellipticity; reference-level ratio and impedance-method induced field; fitted distance law | Reference-level ratios of 34–411 % coexist with induced-field ratios of 4.3 % and 47 % of the basic restriction; distance law R² = 0.976 | Detail and dosimetry for two gates; one posture per zone; distance law from a limited sample | E Adequate (dense grids over five models with dosimetry and guideline ratios); T Adequate (instruments, grids, equations, voxel model, tissue data; dosimetric mesh not); A Adequate (reference-level and basic-restriction ratios, percentiles, an R²-quantified distance law) | FULL_TEXT | doi:10.3389/fpubh.2022.871134 |
| S0346 | Assessing electromagnetic field exposure levels in multi-active reconfigurable intelligent surface assisted 5G network | Salem et al. | 2024 | International Journal of Electrical and Computer Engineering | article | peer reviewed | Dense-urban 28 GHz small cell; 8 × 8 array, three 10 × 10 RISs, 93 outdoor users; passive versus active multi-RIS | Simulation: 3D ray tracing with up to six reflections, maximum-ratio-transmission precoding, clustering; no measurement | Whether active RISs, which amplify as well as reflect, raise downlink power density relative to passive RISs | Placement optimisation over visible facade points, clustering of candidate positions, power-density post-processing against guideline levels | Passive RIS leaves exposure unchanged while active RIS raises maximum power density (24.92 to 33.65 dBm/m², "about 7.5 times higher") | No limitations section; single site, one user draw, no sensitivity analysis; guideline normalisation irreconcilable and the 7.5× factor contradicted by its own percentages | E Limited (one ray-traced site supports a direction, not a factor); T Limited (frequency, powers, arrays, ray-tracing settings given; active-RIS gain and power-density equations not); A Limited (values reported but guideline normalisation cannot be reconciled) | FULL_TEXT | doi:10.11591/ijece.v14i4.pp4110-4119 |
| S0367 | Focused Downlink Radiofrequency Electromagnetic Field Exposure at 26 GHz Using an Analytical Model | Herssens et al. | 2024 | URSI AT-RASC 2024 (proceedings) | proceedings-article | peer reviewed | 26 GHz auto-induced downlink exposure at the skin of a watch-worn device, far-field base station | Analytical: multi-layer slab dosimetry with multiple reflections, transverse-electric/magnetic decomposition, maximum-ratio transmission, 100 random draws; no measurement | Whether maximum-ratio focusing of N plane waves creates a peak absorbed-power-density hotspot, and its dependence on N and distance | Multi-layer model with multiple reflections and published dielectric data; normalised weighting; peak spatial absorbed power density over a 2 cm line | Above about ten plane waves a hotspot forms: maximum power density 7, 13 and 15 dB above the single-wave value for N = 10, 40, 70, after which the peak rises with N and falls with distance | Results never normalised to reference levels, so no guideline comparison; two-dimensional; one polarisation; slab-versus-anatomical equivalence asserted | E Adequate (analytical model with a 100-sample draw substantiates the focusing claim); T Adequate (geometry, thicknesses, dielectric source, equations, normalisation); A Limited (results stay relative in N and distance, never normalised or cross-checked full-wave) | FULL_TEXT | doi:10.46620/ursiatrasc24/semy1438 |

Not-drawn included papers are rows S0118 and S0244 above; their reason is stated in §2's
not-drawn note. S0005 ([Inam ul Haq 2026], excluded at full text) has no DELTA record and
therefore no row: it appears only as `[X]` context in §2 and in the bibliography.

---

## 6. BibTeX

Single bibliographic source of truth: the keys below map one-to-one to the inline citations of
§2–§3, and no separate reference list is kept. `keywords` carries the tier (`evidence` or
`adjacent`). Author fields give the first author's family name as recorded in the version read,
because full author lists were not retrieved. **Where the version read was a preprint or an
author copy, the entry says so in `note` and in `eprint`/`archiveprefix`, so the preprint is not
silently presented as the version of record** — this applies to `kumar2024`, `loh2020`, `loh2021`,
`smith2019`, `berisha2026`, `mootoo2025`, `mallik2024b`, `liu2026`, `kim2026` (and the arXiv copy
`cui2024`).

```bibtex
@article{benChikha2024,
  author       = {{Ben Chikha} and others},
  title        = {Assessment of Radio Frequency Electromagnetic Field Exposure Induced by Base Stations in Several Micro-Environments in France},
  journal      = {IEEE Access},
  year         = {2024},
  doi          = {10.1109/access.2024.3363914},
  keywords     = {evidence}
}

@article{mallik2024a,
  author       = {Mallik and others},
  title        = {Infinite Limits of Convolutional Neural Network for Urban Electromagnetic Field Exposure Reconstruction},
  journal      = {IEEE Access},
  year         = {2024},
  doi          = {10.1109/access.2024.3380835},
  keywords     = {evidence}
}

@article{adda2022,
  author       = {Adda and others},
  title        = {Methodology Based on Vector and Scalar Measurement of Traffic Channel Power Levels to Assess Maximum Exposure to Electromagnetic Radiation Generated by 5G NR Systems},
  journal      = {IEEE Access},
  year         = {2022},
  doi          = {10.1109/access.2022.3145674},
  keywords     = {evidence}
}

@article{andriychuk2023,
  author       = {Andriychuk and others},
  title        = {Evaluation of the {EM} Field Exposure in the Range of {4G} Frequencies in the Laboratory Environment},
  journal      = {Computer Design Systems: Theory and Practice},
  year         = {2023},
  doi          = {10.23939/cds2023.01.082},
  keywords     = {evidence}
}

@article{ramos2022,
  author       = {Ramos and others},
  title        = {Electromagnetic Characterization of {UHF-RFID} Fixed Reader in Healthcare Centers Related to the Personal and Labor Health},
  journal      = {IEEE Access},
  year         = {2022},
  doi          = {10.1109/access.2022.3156477},
  keywords     = {evidence}
}

@misc{kumar2024,
  author       = {Kumar and others},
  title        = {Demonstration of Safe Electromagnetic Radiation Emitted by {5G} Active Antenna Systems},
  year         = {2024},
  eprint       = {2406.07910},
  archiveprefix = {arXiv},
  note         = {Version read: arXiv preprint (preprint); no published version of record accessed},
  keywords     = {evidence}
}

@article{chiaraviglio2023,
  author       = {Chiaraviglio and others},
  title        = {Dominance of Smartphone Exposure in {5G} Mobile Networks},
  journal      = {IEEE Transactions on Mobile Computing},
  year         = {2023},
  doi          = {10.1109/tmc.2023.3252662},
  keywords     = {evidence}
}

@article{adda2023,
  author       = {Adda and others},
  title        = {High Noon for Mobile Networks: Short-Time {EMF} Measurements to Capture Daily Exposure},
  journal      = {IEEE Transactions on Instrumentation and Measurement},
  year         = {2023},
  doi          = {10.1109/tim.2023.3324354},
  keywords     = {evidence}
}

@inproceedings{cui2024,
  author       = {Cui and others},
  title        = {Electric Field Evaluation of Reconfigurable Intelligent Surface in Wireless Networks},
  booktitle    = {IEEE International Symposium on Dynamic Spectrum Access Networks (DySPAN)},
  year         = {2024},
  doi          = {10.1109/dyspan60163.2024.10632800},
  note         = {Version read: arXiv author copy; published version of record not accessed},
  keywords     = {evidence}
}

@inproceedings{jia2025,
  author       = {Jia and others},
  title        = {Physics-Informed Representation Alignment for Sparse Radio-Map Reconstruction},
  booktitle    = {ACM proceedings (series not retrieved)},
  year         = {2025},
  doi          = {10.1145/3746027.3758161},
  keywords     = {evidence}
}

@article{lopez2022,
  author       = {L{\'o}pez and others},
  title        = {It is mandatory to review environmental radiofrequency electromagnetic field measurement protocols and exposure regulations},
  journal      = {Frontiers},
  year         = {2022},
  doi          = {10.3389/fpubh.2022.992645},
  keywords     = {evidence}
}

@article{xu2022,
  author       = {Xu and others},
  title        = {A {Monte Carlo} Analysis of Actual Maximum Exposure From a {5G} Millimeter-Wave Base Station Antenna for {EMF} Compliance Assessments},
  journal      = {Frontiers},
  year         = {2022},
  doi          = {10.3389/fpubh.2021.777759},
  keywords     = {evidence}
}

@article{zheng2026,
  author       = {Zheng and others},
  title        = {Non-redundant spherical near-field sampling for efficient incident power density assessment for Electromagnetic Safety},
  journal      = {Frontiers},
  year         = {2026},
  doi          = {10.3389/fanpr.2025.1738329},
  keywords     = {evidence}
}

@misc{loh2020,
  author       = {Loh and others},
  title        = {An Assessment of the Radio Frequency Electromagnetic Field Exposure from a Massive {MIMO} testbed},
  year         = {2020},
  eprint       = {2008.04345},
  archiveprefix = {arXiv},
  note         = {Version read: arXiv preprint (preprint); no published version of record accessed},
  keywords     = {evidence}
}

@misc{loh2021,
  author       = {Loh and others},
  title        = {A Study of Experiment-based Radio Frequency Electromagnetic Field Exposure Evidence},
  year         = {2021},
  eprint       = {2112.09637},
  archiveprefix = {arXiv},
  note         = {Version read: arXiv preprint (preprint); no published version of record accessed},
  keywords     = {evidence}
}

@misc{smith2019,
  author       = {Smith and others},
  title        = {Sitara: Spectrum Measurement Goes Mobile Through Crowd-sourcing},
  year         = {2019},
  eprint       = {1905.13172v1},
  archiveprefix = {arXiv},
  note         = {Version read: arXiv preprint (preprint); no published version of record accessed},
  keywords     = {evidence}
}

@article{bhatt2022,
  author       = {Bhatt and others},
  title        = {Instruments to measure environmental and personal radiofrequency electromagnetic field exposures: an update},
  journal      = {Physical and Engineering Sciences in Medicine},
  year         = {2022},
  doi          = {10.1007/s13246-022-01146-y},
  keywords     = {evidence}
}

@article{kiouvrekis2026,
  author       = {Kiouvrekis and others},
  title        = {Geospatial mapping and 7 year temporal trends of electromagnetic field bands in {Cyprus}},
  journal      = {Environmental Monitoring and Assessment},
  year         = {2026},
  doi          = {10.1007/s10661-026-15361-7},
  keywords     = {evidence}
}

@misc{berisha2026,
  author       = {Berisha and others},
  title        = {Machine learning based frequency selective {RF-EMF} exposure prediction in mobile communication systems using spatial and temporal features},
  year         = {2026},
  doi          = {10.21203/rs.3.rs-11202257/v1},
  note         = {Version read: Research Square preprint v1 (preprint); no peer-reviewed version of record accessed},
  keywords     = {evidence}
}

@article{henao2020,
  author       = {Henao and others},
  title        = {Electromagnetic pollution maps as a resource for assessing the risk of emissions from mobile communications antennas},
  journal      = {International Journal of Electrical and Computer Engineering},
  year         = {2020},
  doi          = {10.11591/ijece.v10i4.pp4244-4251},
  keywords     = {evidence}
}

@article{delidimitriou2026,
  author       = {Delidimitriou and others},
  title        = {{RF-EMF} bystander exposure in the {5G} era measured across various microenvironments in {Greece}},
  journal      = {Annals of Telecommunications},
  year         = {2026},
  doi          = {10.1007/s12243-026-01143-2},
  keywords     = {evidence}
}

@article{mootoo2025,
  author       = {Mootoo and others},
  title        = {{EMForecaster}: a deep learning framework for time series forecasting in wireless networks with distribution free uncertainty quantification},
  journal      = {IEEE Transactions on Network Science and Engineering},
  year         = {2025},
  doi          = {10.1109/tnse.2025.3592574},
  eprint       = {2504.00120v1},
  archiveprefix = {arXiv},
  note         = {Version read: arXiv preprint (preprint); published version of record not accessed},
  keywords     = {evidence}
}

@misc{mallik2024b,
  author       = {Mallik and others},
  title        = {{GLIP}: electromagnetic field exposure map completion by deep generative networks},
  year         = {2024},
  eprint       = {2405.03384v1},
  archiveprefix = {arXiv},
  note         = {Version read: arXiv preprint (preprint), stated as accepted at IEEE PIMRC 2024; published version of record not accessed},
  keywords     = {evidence}
}

@misc{liu2026,
  author       = {Liu and others},
  title        = {{B-ExpoSNet}: {Bayesian} deep learning for {EMF} exposure mapping with uncertainty quantification},
  year         = {2026},
  eprint       = {2610.41913v1},
  archiveprefix = {arXiv},
  note         = {Version read: arXiv preprint (preprint); no published version of record accessed},
  keywords     = {evidence}
}

@misc{kim2026,
  author       = {Kim and others},
  title        = {Multi modal conditioned high resolution transformer for urban electromagnetic field map prediction},
  year         = {2026},
  eprint       = {2606.27671v1},
  archiveprefix = {arXiv},
  note         = {Version read: arXiv preprint (preprint); no published version of record accessed},
  keywords     = {evidence}
}

@article{raveendran2022,
  author       = {Raveendran and others},
  title        = {An Appraisal Among Wired, Hybrid and Wireless Smart Homes to Mitigate Electromagnetic Radiation},
  journal      = {Frontiers},
  year         = {2022},
  doi          = {10.3389/fbuil.2021.764295},
  keywords     = {evidence}
}

@article{ikuyo2022,
  author       = {Ikuyo and others},
  title        = {Measurement and Exposure Assessment of Intermediate Frequency Magnetic Fields From Electronic Article Surveillance Gates in Libraries},
  journal      = {Frontiers},
  year         = {2022},
  doi          = {10.3389/fpubh.2022.871134},
  keywords     = {evidence}
}

@article{salem2024,
  author       = {Salem and others},
  title        = {Assessing electromagnetic field exposure levels in multi-active reconfigurable intelligent surface assisted {5G} network},
  journal      = {International Journal of Electrical and Computer Engineering},
  year         = {2024},
  doi          = {10.11591/ijece.v14i4.pp4110-4119},
  keywords     = {evidence}
}

@inproceedings{herssens2024,
  author       = {Herssens and others},
  title        = {Focused Downlink Radiofrequency Electromagnetic Field Exposure at 26 {GHz} Using an Analytical Model},
  booktitle    = {URSI Atlantic Radio Science Conference (AT-RASC)},
  year         = {2024},
  doi          = {10.46620/ursiatrasc24/semy1438},
  keywords     = {evidence}
}

@article{inamulHaq2026,
  author       = {{Inam ul Haq} and others},
  title        = {{AI}-Enhanced {FPGA}-Based Software Defined Radio for Real-Time Spectrum Sensing and Adaptive Jamming Mitigation},
  journal      = {Journal of Signal Processing Systems},
  year         = {2026},
  doi          = {10.1007/s11265-026-02026-4},
  keywords     = {adjacent}
}
```

Entries: 30 — 29 `evidence` (all included studies) and 1 `adjacent` (S0005, excluded at full text,
placed only as `[X]` context in §2). No entry carries `anchor` or `grey`, because no `[A]` or `[G]`
work was verified and placed (§1.6, §1.3). No work arrived at by a `hide` exclusion appears in
this bibliography, since no exclusion was declared.
