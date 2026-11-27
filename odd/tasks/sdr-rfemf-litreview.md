# Feature: execute LitReviewE v2.0.0 for an SDR / RF-EMF spectrum-sensing review

Runs `literature-review-engine` v2.0.0 (`v2/LitReviewE_v2.0.0.md` + `v2/spec/`)
for one approved question, delivering `InputGatedEvidence.md`. Run artifacts live
in `v2/runs/sdr-rfemf-2026/`. G0 protocol gate is the first deliverable.

## Specs

S1. Requested invocation, verbatim: `Corre @LitReviewE_v2.0.0.md  topic:"SDR-based spectrum sensing, RF-EMF exposure measurement, and adaptive indoor electromagnetic field mapping in dense IoT environments." subtopics:["SDR sensing and RF-EMF metrological quantification","Cooperative sense and machine learning in dense IoT","RF-EMF interior mapping and selective sampling"]`

S2. The run MUST be governed by the corpus: read `LitReviewE_v2.0.0.md`, then only
the `spec/` files for the phase being executed (progressive disclosure). Normative
obligations are those rule IDs, not this document.

S3. No search runs before the user approves the Phase 0 protocol at G0
(R-3-01, R-3-22). The protocol MUST carry every element of §3, and its query
budget MUST be computed with the §4.2 formula and labeled an operational ceiling.

S4. Nothing may be fabricated: counts a source does not expose are recorded as
bounded items under the declared `retrieval_observability` level (R-3.12), never
invented, and a budget stop never supports a claim of adequate retrieval (R-7-24).

S5. The working state (`runs/sdr-rfemf-2026/state.json`) MUST satisfy
`v2/state.schema.json` and `python3 v2/tools/enforce_state.py state.json`; the
deliverable is one file, `InputGatedEvidence.md`, under the §7 output contract.

## Tasks

| ID | Task | Spec | Route | Commit |
|---|---|---|---|---|
| T1 | Phase 0 protocol presented with probe-backed sources and §4.2 budget | S1, S3 | inline | none |
| T2 | G0: user approval, protocol frozen, working state created and C01-valid | S3, S5 | inline | none |
| T3 | Phase 1: retrieval, dedup, screening, retraction checks per subtopic | S2, S4 | inline/worker | done — retrieval/dedup/screening (L17, L25); retraction verification stays a stage-2 item |
| T4 | Phase 2: DELTA + E–T–A extraction and taxonomy tree | S2 | pending | pending |
| T5 | Phase 3: draft `InputGatedEvidence.md` under §7 | S2, S5 | pending | pending |
| T6 | G5 verification, accounting equations green, delivery decision | S4, S5 | pending | pending |

## Log

L1. Request, verbatim: `Corre @LitReviewE_v2.0.0.md  topic:"SDR-based spectrum sensing, RF-EMF exposure measurement, and adaptive indoor electromagnetic field mapping in dense IoT environments." subtopics:["SDR sensing and RF-EMF metrological quantification","Cooperative sense and machine learning in dense IoT","RF-EMF interior mapping and selective sampling"]`

L2. Probes run before G0 (R-3-11): OpenAlex 200 JSON, Crossref 200 JSON, arXiv
https 200 Atom (http 301), Semantic Scholar API reachable (probe DOI unindexed),
IEEE Xplore 202 bot-gate, MDPI 403, Frontiers 404 record on a live site, ITU-R
200, ETSI live site but probed path 404.

L3. Decision: run dir `v2/runs/sdr-rfemf-2026/` for protocol, state and output;
feature doc at repo root `odd/tasks/`. Commit strategy deferred — the repository
`pruebas GPT-Lit_Review` is on `master` with zero commits and all run artifacts
untracked, so branching is a separate decision.

L4. Default `publication_window` 2022–2026 flagged as unsuitable for this
question (cuts SDR and cooperative-sensing foundations); 2015–2026 proposed and
left open at G0 together with method families, contexts and profile.

L5. G0 answered: profile `standard`, window **2022–2026 kept** (proposal
2015–2026 declined), four method families named and approved, no contexts →
3 coverage cells, ceiling 33 distinct queries. `v2/runs/sdr-rfemf-2026/protocol.md`
is frozen.

L6. Working state created: `v2/runs/sdr-rfemf-2026/state.json`, 9 retrieval
sources, 21 coverage cells, `gates.G0.passed=true`. Confronted with the validator:
C18 first failed twice (recorded `state_valid:false` while derived true, and a
scope line naming no check IDs), then passed. Crossref was removed from `sources`:
the schema models retrieval sources, and the enforcer demanded coverage for every
planned source, while the frozen protocol gives Crossref no coverage queries
(R-4.3-07 routes served by OpenAlex `is_retracted` and publisher pages).
Evidence: `runs/sdr-rfemf-2026/report-g0.txt` — 17 pass, 0 fail, `state_valid=true`.

L7. First Phase 1 query executed, index-first (R-4.1-09): `Q-S1-01` on OpenAlex,
subtopic 1, direct API, `ordered_counts`. 50 hits screened (2 pages of 25) in
source order: 31 stage-1 exclusions (8 `publication_type`, 23 `not_question`),
19 advanced to stage 2, 0 duplicates. Observable unscreened: 3365 of 3415.
`per_query_stop` did **not** fire (longest consecutive no-yield run: 5), so the
query's screening depth is open — recorded as effort obligation `O-Q-S1-01-DEPTH`,
not as a saturation stop. Coverage cell OpenAlex/SDR-metrology met.
After the update the validator reads 18 pass, 0 fail, `state_valid=true`,
`completion_status=PROTOCOL_PARTIAL` (expected: gates G1–G5 not passed).
Evidence: `runs/sdr-rfemf-2026/studies-index.tsv` (50 rows with DOI, year, type,
retraction flag, disposition).

L8. Strongest stage-1 survivors so far (all core, all ≥2022): Measuring 5G electric
fields with SDRs (IEEE OJ-COMS 2022), SDR-based portable ambient EMF exposure system
and SDR multichannel in-situ EMF measurement (MDPI Electronics 2022/2023), SDR/LTE
spectrum monitoring with a portable sensor (2022), EMF area-monitor calibration
(MDPI Sensors 2025), 4G human-exposure measurement experimental issues (2022),
UHF-RFID reader EMF characterisation in healthcare centres, 5G active antenna system
safe-radiation demonstration (arXiv 2024), ML ground-level EMF estimation (2025).

L9. `Q-S1-01` extended to 4 pages: 100 retrieved hits, 1 duplicate merged, 99
unique screened, 70 stage-1 exclusions, 29 advanced. `per_query_stop` still not
fired (max 5 consecutive no-yield), so depth remains the open effort obligation
`O-Q-S1-01-DEPTH`. Observation: OpenAlex `search=` is full-text and dominated by
biological noise for this topic (plants, bees, cell cultures, SAR in rats).

L10. First class-P/G instrument tried: publisher-restricted web search (route
`web_search`, observability `partial`). `Q-S1-02` IEEE Xplore, `Q-S1-03` MDPI,
`Q-S1-04` Frontiers, 8 visible results each = 24 hits, 3 duplicates of OpenAlex
records, 8 exclusions, 13 advances. Signal quality is far higher than OpenAlex.
State after: 124 retrieved, 4 duplicates, 120 unique, 78 stage-1 excluded, 42
advanced, 4 of 21 coverage cells met (S1 on OpenAlex/IEEE/MDPI/Frontiers),
17 outstanding. Validator: 17 pass, 0 fail, exit 0.

L11. **Window evidence.** 7 of the 24 class-P hits fall outside 2022–2026 and are
exactly the SDR-for-exposure foundation: *Low Cost Solution Based on SDR for the
RF Exposure Assessment* (2019), *Isotropic near field measurement system with USRP
calibration* (2021), *RF-EMF Exposure Measurement for 5G mm-Wave BS with MIMO*
(2021), *Personal distributed exposimeter* (2015), *ANN uplink power prediction
from multi-floor indoor campaigns* (2021), *RF-EMF measurement protocols review*
context (2021–22 boundary), *5G EMF exposure open questions* (2021). The window is
the single largest driver of yield loss so far. A window change is a frozen-protocol
field and needs §4.5 approval: proposed 2015–2026, which would also require
re-screening the 7 window-excluded records.

L12. §4.5 amendment **A1 applied**: `publication_window` 2019–2026, after the
requester's explicit answer. Five records re-screened from `window` exclusion to
stage 2 (S0101 USRP near-field 2021, S0102 low-cost SDR RF exposure 2019, S0117 ANN
uplink indoor 2021, S0120 5G/B5G exposure assessment limits 2021, S0121 5G EMF open
questions 2021); S0116 (2015) and S0119 (2017) stay out. `stage1_excluded` 78→73,
`advanced_to_stage2` 42→47. Obligation `O-Q-S1-01-WINDOW-DELTA`: `Q-S1-01` ran with
the 2022 filter, so 2019–2021 is not retrieved on OpenAlex.

L13. Class-G instrument opened. `Q-S1-05` ITU-R and `Q-S1-06` ETSI, 6 visible
results each (partial observability): 12 hits, 4 advanced — ITU-R Report SM.2452-1
(2022), ITU-R Report SM.2452 (2019), ETSI EG 202 373 (RF field measurement methods,
year unresolved), ETSI TR 101 870 (year unresolved) — 8 excluded (index pages, EMC
harmonised standards, workshop deck). The ETSI query failed to surface EN 50492 /
EN 62232: weaker instrument, recorded in the query's stop reason.

L14. **Two data-integrity defects found and fixed.** The Q-S1-02/03/04 update marked
every subtopic-1 coverage cell `met`, including sources never queried; the validator
does not catch a wrongly-met cell (it only flags `missing`), so the error passed a
green run. Corrected: Semantic Scholar/S1 and arXiv/S1 set back to `missing`.
Cells met: 6 of 21. Lesson: cell status must be set per source actually queried,
never by subtopic-wide assignment.

L15. Semantic Scholar blocked: HTTP 429 on the coverage query and on one bounded
retry (R-4.1-02, R-4.1-08). Cell incomplete, obligation `O-S2-ACCESS`, no approved
substitute. §4.5 proposal pending: Crossref (already probed, ordered counts) as the
class-I substitute, or waive Semantic Scholar.

L16. State after this batch: 136 retrieved hits, 4 duplicates merged, 132 unique,
81 stage-1 exclusions, 51 advanced, 6/21 coverage cells, validator 17 pass / 0 fail /
exit 0. arXiv for subtopic 1 is the next unqueried source (direct API, ordered counts).

L17. **Phase 1 retrieval complete: 21/21 mandatory coverage cells met** (subtopic 1:
8, subtopic 2: 5, subtopic 3: 8). Totals: 339 retrieved hits, 20 duplicates merged,
319 unique, 215 stage-1 exclusions, 104 advanced to stage 2, 0 included yet.
31 queries executed of the 33-query ceiling. Validator: 17 pass, 0 fail, exit 0.

L18. Subtopic 2 (cooperative sensing + ML in dense IoT) yielded **zero eligible
studies across 65 screened hits on five sources**: the literature is cognitive-radio
detection and classification, which `O-ELIGIBILITY-RULE` excludes. Recorded as
`O-SUBTOPIC-2-ZERO`: a scope decision under §4.5, not a retrieval gap.

L19. Subtopic 3 (indoor RF-EMF mapping + selective sampling) is the strongest branch:
27 advanced. Highlights: EME-Net U-net indoor exposure map reconstruction (2022),
geostatistical/ANN interpolation and exposure-map extrapolation (2022-2023), Kriging
over IoT-embedded sensors (2024, already indexed), ITU-T K.156 time/spatial averaging
(2024), ITU-T K.61 measurement + numerical prediction (2025), ITU-R SM.2093 indoor
radio-environment measurement methods (2016 — out of window).

L20. **G1 defect found and fixed.** The validator refused G1 because three Crossref
queries recorded `observable_unscreened_hits: "not observable"` while Crossref is
declared `ordered_counts` (R-3.1-40/44). Re-observed the real totals and recorded the
observed counters: Q-S1-08 1,220,413 unscreened of 1,220,433; Q-S2-02 1,987,462 of
1,987,482; Q-S3-02 26,713 of 26,733. They are corpus-scale relevance totals, so a
separate obligation notes they are observable but operationally meaningless for depth.
G1 then recorded passed (the state supported it and C12 reported "recorded NOT passed
although state supports it" — the same class of defect as C18 earlier: the validator
computes the gate, the state must then record it).

L21. Open at Phase 2 start: (a) subtopic-2 rule decision; (b) every advanced record is
`ABSTRACT_ONLY` or `METADATA_ONLY` — the DELTA-derived E-T-A extraction of §5.1 needs
full texts, and most IEEE/Elsevier records are paywalled. An abstract-based map with a
declared limitation is the reachable path unless full-text access is authorized.

L22. Full-text reachability audited before Phase 2 (evidence: `runs/sdr-rfemf-2026/
access-audit.tsv`, one row per advanced record). Of the 104 `pending_stage2`
records: **40** carry an OpenAlex `best_oa_location.pdf_url` (oa_pdf), **30** come
from publisher rounds on OA hosts (MDPI, Frontiers, arXiv, ITU-R/ITU-T, ETSI) and
are directly fetchable, **8** resolve open access by DOI prefix, **21** are
paywalled (IEEE/Elsevier/Wiley/Springer and one AP-S/URSI DOI), **5** need a manual
lookup. Net: **78 of 104 full texts are reachable without credentials; 26 are not.**
The 18 records from class P/G publisher rounds carry synthetic ids (`ieee:...`) and
have no OpenAlex id at all: 44 advanced records are OpenAlex-indexed, 60 are not.
First classification pass left every row `no_oa_copy` from a branch bug; the file
was rewritten with deterministic rules and re-read, not patched by hand.
Still open and requested from the requester: (a) the exact new wording for
subtopic 2 under the §4.5 reformulation decision, (b) the access route for the 26
records that have no open copy.

L23. Two requester decisions recorded. (a) Subtopic 2 reworded to
**"Machine-learning-assisted RF-EMF and spectrum sensing in dense IoT deployments"**
(the questionnaire label was an abbreviation of this string; the previewed sentence
is the approved wording). (b) Full text: the requester will drop the 26 records
without an open copy into `runs/sdr-rfemf-2026/fulltext/`, one file per record named
`<study_id>.pdf` as listed in `fulltext/manifest.tsv` (11 IEEE ids plus IEEE/Elsevier/
Wiley/Springer DOIs and 5 manual lookups).

L24. **§4.5 amendment A3 applied** (numbering: A2 was already the Semantic Scholar →
Crossref substitution). `protocol.md`: subtopic list, the subtopic-2 budget-table row
(also corrected for A2, which still listed Semantic Scholar) and the amendment block.
`state.json`: the label was remapped in `run.protocol.scope.subtopics`,
`query_budget`, the 5 recorded queries, the 5 coverage cells and
`chase.per_subtopic`; obligation `O-Q-S2-AMENDMENT-DELTA` (effort, R-4.2-19) records
that the 5 coverage queries ran under the superseded wording and that the 65
`not_question` exclusions are not re-screened; `O-SUBTOPIC-2-ZERO` and
`O-SUBTOPIC-2-YIELD` are marked superseded. Coverage cells were kept `met` on
purpose: the sources were queried for this branch, and the delta belongs to the
obligation, not to a false reset — the same trap as L14 in the opposite direction.
The first validator run after the remap **FAILED C12**: the §4.6 trigger decision is
keyed by the subtopic label, so renaming orphaned it (G1 lost support). Remapped the
chase entry and re-ran: **17 pass, 0 fail, exit 0**, `state_valid=true`,
`completion_status=PROTOCOL_PARTIAL`.

L25. **Subtopic-2 recovery under A3.** (a) Re-screen of the 65 stage-1 exclusions
(62 `not_question`, 2 `window`, 1 `publication_type`): only 18 of 65 have an
abstract, since 45 have no OpenAlex record at all; a keyword pass flagged 4
candidates and all 4 were substring false positives (`sar` inside unrelated text,
`human` in IoT-security abstracts). **0 exclusions flip to eligible** — the branch
cannot be recovered by reinterpreting the old hits, which is exactly what the
re-screen had to establish. (b) Two of the branch's four margin slots spent on
narrowed queries under the amended wording: `Q-S2-06` OpenAlex
(`machine learning electromagnetic field exposure`, title+abstract, 2019–2026):
96 observable, 25 screened, **14 advanced**, 1 duplicate, 10 excluded — precision
is high, the page is all ML-on-EMF work. `Q-S2-07` Crossref (same wording):
2,838,647 observable, 20 screened, 6 advanced, 10 duplicates, 4 excluded — its
relevance ordering collapsed onto generic RF-EMF exposure with no ML component,
recorded as the weaker instrument for this wording and not repeated. Net state:
**384 retrieved, 31 duplicates, 353 unique, 229 stage-1 excluded, 124 advanced**,
2 contingency slots unspent. Validator 17 pass / 0 fail / exit 0.

L26. **Access audit corrected to evidence-based routes — an earlier claim was
withdrawn.** The first classification labelled 21 records "paywalled" on DOI-prefix
guesses for records whose open-access status had never been checked, which is a
fabricated fact in an audit whose whole purpose is to avoid exactly that. Routes
are now: `oa_pdf` (OpenAlex `best_oa_location.pdf_url`), `direct_publisher` (host
is MDPI/Frontiers/arXiv/ITU/ETSI), `no_oa_copy_found` (OpenAlex indexed, no OA
copy recorded), `not_indexed_unchecked` (no OpenAlex record by id or DOI). Six of
the unchecked ids were then resolved by DOI lookup, which moved them to a real
route. Of the 124 advanced: **74 fetchable now** (44 + 30), 20 with no OA copy,
30 unchecked. The drop-folder manifest therefore grew from 26 to **50** files —
20 new advanced records plus the honest reclassification — and `fulltext/manifest.tsv`
is now the authoritative list.

L27. **Full-text acquisition run.** `fulltext/fetch_fulltexts.py` attempted the 74
records whose route was `oa_pdf` or `direct_publisher`. First launch failed 74/74 on
a signature bug of my own (`download()` declared an unused `dest` argument); fixed
and re-run. Result: **33 fetched, 41 failed** — 26 publisher bot gates (HTTP 403 on
IEEE Xplore and MDPI), 9 without a derivable URL from a title search, 4 HTTP 404,
plus 2 transport errors. All 33 are real PDFs (`%PDF` magic, nonzero size) and
**all 33 convert with `pdftotext -layout`, no file under 2,000 bytes**, median
69,510 bytes, 2.52 MB of text in `fulltext/txt/`. State: `access_status` set to
`FULL_TEXT` for exactly those 33 (85 `ABSTRACT_ONLY`, 235 `METADATA_ONLY`).
Obligation `O-FULLTEXT-ACCESS` (effort, R-3.1-61) records the 91 without full text
and binds Phase 2 to code `Not accessed` instead of inferring from titles or
abstracts (R-5.1-06, R-5.1.1-08) and to use the missingness label, never
`Inadequate`. `fulltext/manifest.tsv` is now the authoritative 91-row request list.
Validator after the update: **17 pass, 0 fail, exit 0**.

L28. **DELTA calibration on three full-text papers** (S0021 metrology, S0253 ML
prediction, S0367 analytical dosimetry), delegated to a read-only explorer because
the parent context hit its backstop. Output: `v2/runs/sdr-rfemf-2026/delta/
calibration-3.md`, with D/E/L/T/A, stated limitations, `access_status: FULL_TEXT`
and the three E–T–A dimensions labelled from the permitted set with section-level
locators. Two of the three came out `Adequate/ Adequate/ Adequate`; S0367 is
`A — Limited` because its results are relative (N, d) and never normalized to
reference levels. **The numbers in those records are the explorer's reading and are
not yet re-verified by the parent** — the file says so; they are a format
calibration, not finished extraction.
The pass also caught three metadata defects. (1) **Fixed**: the 45 rows appended
during A3 carried the subtopic *name* in `studies-index.tsv` while the other 339
carry `1`/`2`/`3`; the column is the join key, so this was a real inconsistency I
introduced. Normalized (176 / 112 / 96) and the validator re-run: unchanged,
17 pass / 0 fail. (2) S0253 is outdoor street-level but sits in the "interior
mapping" branch. (3) S0367 has no machine learning and no spectrum sensing but sits
in the amended subtopic-2 branch. (2) and (3) are not per-paper problems: the
frozen eligibility rule is question-level ("directly addresses the question within
the scope", `O-ELIGIBILITY-RULE`), so a branch label is a **retrieval lens**, not an
eligibility constraint. Recorded once here rather than re-decided per paper; stage-2
eligibility is judged against the question only.

L29. **DELTA extraction complete for the 33 held full texts** — 33 files under
`v2/runs/sdr-rfemf-2026/delta/records/`, one per paper, in four batches delegated to
workers. Structural verification: all 33 present, one `FULL_TEXT` marker each, five
DELTA fields, three appraisal labels per record from the permitted set, every record
≤250 words. Label distribution across 99 judgements: 45 `Adequate`, 51 `Limited`,
3 `Inadequate` (S0032 never evaluates its own SAR equations; S0247 contradicts its
own tables; S0323 reports an impossible "26.55 % more than wired" with wired = 0).
The batches also surfaced a large amount of internal inconsistency, version drift
(several arXiv/preprint copies read instead of the version of record) and
figure-borne results lost in PDF extraction. Cross-record divergences worth knowing:
the calibration record for S0021 cites "t = 0.14 … p < 0.01", which cannot both be
true.
**Ordering defect, mine:** R-5.1-01 gives one DELTA record per *included* paper, and
stage-2 eligibility has not been decided for any of these 124 yet. The 33 records are
therefore **provisional**: they are evidence for the synthesis, not a completed gate.
They must be reconciled against the stage-2 dispositions — kept for included papers,
dropped for full-text exclusions — and G3 must not be recorded as passed until then.
No appraisal value was used to decide eligibility, so R-5.1.1-02 is not violated.

L30. **The arithmetic that decides the deliverable.** 91 of the 124 advanced records
(73.4 %) have no full text: 33 held, 37 abstract-only, 54 metadata-only. The frozen
`bounded_limits.max_fraction` is 0.10 of the 353 unique screened studies = 35 records
of unresolved eligibility permitted; the gap is 91, i.e. **56 records beyond the
tolerance** if every one of them is carried to `unresolved`. Per R-3.1-19 an exceeded
bounded limit is an unmet effort obligation even when resolution routes are
exhausted, so on the current access state this review **cannot reach
`PROTOCOL_MET`**: it ends `PROTOCOL_PARTIAL` with the exceeded limit declared, unless
the 91 arrive. This is a projection and is deliberately not written into `state.json`:
no record has been assessed as `unresolved` yet, and writing the exceedance before the
dispositions exist would put a claim in the state that the state cannot support.

L31. **Stage-2 dispositions applied, blind to the appraisals.** A separate worker
judged full-text eligibility for the 33 held papers without opening a single DELTA
record, so appraisal could not contaminate eligibility (R-5.1.1-02). Result:
**29 included, 4 `fulltext_excluded`** — S0005 (FPGA SDR front-end, metrics are
latency/accuracy/energy, no field quantity), S0120 (risk-assessment synthesis whose
"measurement" mentions are all quoted background), S0121 (qualitative EMF-aware
architecture proposals plus a misinformation review), S0123 (localisation method
whose evaluation is simulated). All four under `not_question`; no exclusion needed
window, language, publication_type or retraction. Evidence:
`v2/runs/sdr-rfemf-2026/delta/stage2-dispositions.tsv`, and every locator snippet
was verified as a literal substring of that study's text file — 33 rows, 0 misses.
Applied to state: `included=29`, `fulltext_excluded=4`,
`pending_stage2_assessment=91`, `fulltext_exclusions_by_clause={"not_question":4}`.
**L29 reconciled**: the 4 DELTA records of the excluded studies were deleted, leaving
29 records, one per included paper (R-5.1-01). New obligation
`O-RETRACTION-UNCHECKED` (effort, R-4.3-10): 12 of the 29 included studies have
`retraction: unchecked` because they came from publisher rounds with no OpenAlex
record to query `is_retracted`; unchecked is not retracted, so they stay in and the
check stays open. Validator: **17 pass, 0 fail, exit 0**, `PROTOCOL_PARTIAL`, and G2
correctly still not passed on 91 pending assessments.
The worker also flagged one substantive scope hole: S0324 measures 220 Hz–14 kHz
magnetic flux density, i.e. intermediate frequency, not RF — and the frozen protocol
declares no frequency bound and no exclusions, so no clause excludes it. That is a
protocol gap to close in any successor protocol, not a defect in this decision.

L32. **Content-level verification of the extraction, after delivery.** I had claimed
only structural verification, so the parent re-checked every citation and numeric value
in the 29 DELTA records against the acquired texts. Method: squash-normalise both sides
(lowercase, strip accents, punctuation and whitespace — the PDF extractions lose
inter-word spaces), split quoted fragments on ellipses, strip bracketed editorial
inserts, and require every fragment and every numeric value to occur in its source.
First pass: 126/126 numeric values present, **4 fabricated quotations** — S0006 ("cannot
not replicate true exposure maps"), S0095 ("the dual-U-Net structure is computationally
heavy…"), S0247 ("remained far below the corresponding ICNIRP reference limits") and
S0346 ("75 % at 30 dBm/m²"). Each was replaced with what the paper actually says
("well below international reference limits"; "75% of the ICNIRP's limit") or with an
explicit non-quotation; appraisal labels were left untouched, because the corrections
changed wording, not judgement. Second pass: 48/48 quoted fragments and 125/125 numeric
values verified. Two of the fabricated quotes had propagated into
`InputGatedEvidence.md` and were corrected there; two phrases the review itself had put
in quotation marks were de-quoted so they cannot be mistaken for paper citations. G3's
detail records this pass rather than claiming content re-reading in general. Validator
after: 17 pass, 0 fail, `PROTOCOL_PARTIAL`, delivery still permitted.
