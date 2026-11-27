# Citation chasing - conditional round 1 (R-4.6-04, R-4.6-14, R-4.6-15)

Run `isac-wifi-sensing-2026`. Mode `conditional` (approved at G0). Both subtopics were evaluated as
`triggered` on terminology fragmentation (R-4.6-08) and now have eligible included seeds, so exactly one
round of backward + forward chasing was executed per seed (R-4.6-15), with no multi-hop expansion.

Execution date for every list below: 2026-11-18. Routes actually used: OpenAlex REST API
(`/works/<id>` for `referenced_works`, `/works?filter=cites:<id>,from_publication_date:2022-01-01,
to_publication_date:2026-12-31` for citing works). Crossref was used only for the identifier resolution of
seed records that carried no DOI on `records.tsv` and for the one bounded retry of R-4.6-20.

## Seeds and their ground

`chase/seeds.tsv` holds the machine-readable list. Grounds are title/index evidence only - no seed was
chosen by citation count, prestige, venue or agreement with a conclusion (R-4.6-14, I3):

| subtopic | seed | seed_kind | ground |
|---|---|---|---|
| Arrival direction map (DoA) | S1-071 | survey_review | records.tsv title declares a tutorial ("A Tutorial on MIMO-OFDM ISAC") |
| Arrival direction map (DoA) | S1-073 | survey_review | records.tsv title declares a survey ("... in 6G and Beyond: A Survey") |
| Arrival direction map (DoA) | S1-079 | survey_review | records.tsv title declares an overview and tutorial ("...: Overview and Tutorial"); OpenAlex work type = review |
| Arrival direction map (DoA) | S1-001 | other_included | other included study, position 1 in inclusion order (lowest-id included non-survey/review records of the subtopic) |
| Arrival direction map (DoA) | S1-002 | other_included | other included study, position 2 in inclusion order (lowest-id included non-survey/review records of the subtopic) |
| Arrival direction map (DoA) | S1-003 | other_included | other included study, position 3 in inclusion order (lowest-id included non-survey/review records of the subtopic) |
| Wi-Fi Sensing | S2-005 | survey_review | records.tsv title declares a survey ("Wi-Fi Sensing for Indoor Localization via CSI: A Survey") |
| Wi-Fi Sensing | S2-008 | survey_review | records.tsv title declares a survey ("A survey on CSI-based Wi-Fi sensing datasets and models ...") |
| Wi-Fi Sensing | S2-040 | survey_review | records.tsv title declares a survey ("... Device-Free Human Activity Recognition: A Survey") |
| Wi-Fi Sensing | S2-044 | survey_review | records.tsv title declares a tutorial-cum-survey ("A Tutorial-cum-Survey on Self-Supervised Learning for Wi-Fi Sensing") |
| Wi-Fi Sensing | S2-062 | survey_review | records.tsv title declares a review ("Machine Learning Techniques for Wi-Fi CSI-based Recognition and Sensing: A Review") |
| Wi-Fi Sensing | S2-074 | survey_review | records.tsv title declares a survey ("A Survey on Green Wireless Sensing ...") |
| Wi-Fi Sensing | S2-079 | survey_review | records.tsv title declares a review ("Review of few-shot learning application in CSI human sensing") |
| Wi-Fi Sensing | S2-098 | survey_review | records.tsv title declares a survey ("Cross-Domain WiFi Sensing with CSI: A Survey") |
| Wi-Fi Sensing | S2-102 | survey_review | records.tsv title declares a review ("A Review of Recent Advances in CSI Based Multi-User Sensing ...") |
| Wi-Fi Sensing | S2-103 | survey_review | records.tsv title declares an overview ("An Overview on IEEE 802.11bf: WLAN Sensing") |
| Wi-Fi Sensing | S2-071 | survey_review | OpenAlex work type = review; title announces "Wireless Sensing Advancements over the Past Five Years" |
| Wi-Fi Sensing | S2-001 | other_included | other included study, position 1 in inclusion order (lowest-id included non-survey/review records of the subtopic) |
| Wi-Fi Sensing | S2-002 | other_included | other included study, position 2 in inclusion order (lowest-id included non-survey/review records of the subtopic) |
| Wi-Fi Sensing | S2-004 | other_included | other included study, position 3 in inclusion order (lowest-id included non-survey/review records of the subtopic) |

Subtopic 1 uses 3 survey/tutorial records (S1-071, S1-073, S1-079) plus the three lowest-id other included
studies S1-001, S1-002, S1-003. S1-084 ("DOA Estimation in B5G/6G: Trends and Challenges") was inspected
and **not** used as a seed: its title declares neither survey, review, tutorial nor overview and OpenAlex
types it `article`, so the title/index ground does not establish it as a survey or review.

Subtopic 2 uses 11 survey/review/overview records (S2-005, S2-008, S2-040, S2-044, S2-062, S2-071, S2-074,
S2-079, S2-098, S2-102, S2-103) plus the three lowest-id other included studies S2-001, S2-002, S2-004.
S2-071 is used as a survey because OpenAlex types the work `review` even though the title only announces
"Advancements over the Past Five Years"; that ground is recorded in `seeds.tsv`.

## Screening rule applied to chase candidates

Stage 1 (title, plus the OpenAlex abstract where the title alone did not establish a clause), the same frozen
protocol clauses used by the initial keyword pass:

1. publication window 2022-2026 (clause `window`);
2. English language (clause `language`);
3. included publication types - journal article, conference paper, preprint, survey/review; OpenAlex
   `dissertation`, `editorial`, `data-paper`, `book-chapter`, `paratext` etc. fail (`publication_type`);
4. directly addresses the chased subtopic (clause `not_question`): for subtopic 1 the candidate must estimate
   direction/angle or array-domain spatial parameters in a wireless ISAC/DFRC/array-processing context,
   which excludes ISAC design, beamforming, waveform, resource-allocation, security and trajectory papers and
   angle estimation outside wireless array processing (acoustic, optical, underwater, antenna metrology); for
   subtopic 2 the candidate must be Wi-Fi/WLAN/802.11/CSI-based sensing, which excludes non-Wi-Fi modalities
   (mmWave, UWB, RFID, LoRa, radar-only, cellular), Wi-Fi communication/networking papers and modality-silent
   wireless-sensing papers whose title and abstract do not establish Wi-Fi.
No declared protocol exclusions exist to apply.

Yield (R-4.2-11): a candidate adds yield when it passes stage 1. The §4.2 `per_query_stop` counter (approved
value 20) was applied **independently to each seed-direction list in source-returned order**: it starts at 0,
increments for every screened candidate that adds no yield and resets on every yield; screening of that list
stops when it reaches 20 (`no_yield_limit`). Duplicate hits are deduplicated before screening (§4.3-04) and
therefore neither add yield nor advance the counter. Candidates beyond the stop keep **no disposition** and
are reported as observably unscreened (R-4.2-30, R-4.2-33, R-4.6-17).

## Deduplication (§4.3)

Order applied to every candidate: DOI (normalised), then arXiv identifier, then normalised title, then
normalised title + year. A candidate already in the study set is a **duplicate hit** - not a new study and
not an exclusion - and is recorded in the per-seed TSV with `dup_of=<study id>`. Eight candidates matched an
existing record whose `records.tsv` title is an abbreviated web-record title; each was verified as the same
work (identical title after the abbreviation, same venue/year, or the resolved DOI) and recorded as a
duplicate rather than a new study:

| candidate title (index) | existing study | basis |
|---|---|---|
| A Survey on Green Wireless Sensing: Energy-Efficient Sensing via WiFi CSI and Lightweight Learning | S2-074 | same work, abbreviated record title |
| Neural Approaches to Wi-Fi CSI-Based Human Activity Recognition: Architectures and Generalization | S2-060 | same work, abbreviated record title |
| Machine Learning Techniques for Wi-Fi CSI-Based Recognition and Sensing: A Comprehensive Review | S2-062 | same work, abbreviated record title |
| Channel state information-based object detection: Techniques, performance trade-offs, and open challenges | S2-101 | same work, abbreviated record title |
| A Review of Recent Advances in Channel State Information Based Multi-User Sensing Using Deep Learning | S2-102 | same work, abbreviated record title |
| Enhanced Human Activity Recognition Using Wi-Fi Sensing: Leveraging Phase and Amplitude with Attention Mechanisms | S2-076 | same work, abbreviated record title |
| Wi-Fi Sensing Based on IEEE 802.11bf | S2-065 | same work, abbreviated record title |
| Near-Field Channel Parameter Estimation and Localization for mmWave Massive MIMO-OFDM ISAC Systems via Tensor Analysis | S1-081 | same work, abbreviated record title |

## Outcome per seed

Columns: `total` = records the source reported for that list; `screened` = candidates screened before the
stop; `dup` = duplicate hits merged; `unscreened` = observably returned but unscreened (no disposition);
`new inc` / `new exc` = new studies added by that list.

| seed | kind | direction | total | screened | dup | unscreened | stop | new inc | new exc |
|---|---|---|---|---|---|---|---|---|---|
| S1-071 | survey | backward | 185 | 20 | 0 | 165 | no_yield_limit | 0 | 20 |
| S1-071 | survey | forward | 70 | 50 | 0 | 20 | page_depth_reached | 4 | 46 |
| S1-073 | survey | backward | 241 | 20 | 0 | 221 | no_yield_limit | 0 | 20 |
| S1-073 | survey | forward | 72 | 20 | 0 | 52 | no_yield_limit | 0 | 20 |
| S1-079 | survey | backward | 107 | 20 | 0 | 87 | no_yield_limit | 0 | 20 |
| S1-079 | survey | forward | 30 | 20 | 1 | 9 | no_yield_limit | 0 | 20 |
| S1-001 | other | backward | 0 | 0 | 0 | 0 | failed_bounded_retry | 0 | 0 |
| S1-001 | other | forward | 0 | 0 | 0 | 0 | failed_bounded_retry | 0 | 0 |
| S1-002 | other | backward | 41 | 20 | 1 | 20 | no_yield_limit | 0 | 20 |
| S1-002 | other | forward | 39 | 36 | 3 | 0 | source_exhausted | 12 | 24 |
| S1-003 | other | backward | 38 | 20 | 1 | 17 | no_yield_limit | 0 | 20 |
| S1-003 | other | forward | 18 | 13 | 5 | 0 | source_exhausted | 2 | 11 |
| S2-005 | survey | backward | 37 | 20 | 3 | 14 | no_yield_limit | 0 | 20 |
| S2-005 | survey | forward | 5 | 5 | 0 | 0 | source_exhausted | 0 | 5 |
| S2-008 | survey | backward | 137 | 20 | 2 | 115 | no_yield_limit | 0 | 20 |
| S2-008 | survey | forward | 18 | 16 | 2 | 0 | source_exhausted | 13 | 3 |
| S2-040 | survey | backward | 118 | 43 | 7 | 68 | page_depth_reached | 9 | 34 |
| S2-040 | survey | forward | 0 | 0 | 0 | 0 | source_exhausted | 0 | 0 |
| S2-044 | survey | backward | 129 | 20 | 5 | 104 | no_yield_limit | 0 | 20 |
| S2-044 | survey | forward | 34 | 27 | 7 | 0 | source_exhausted | 17 | 10 |
| S2-062 | survey | backward | 152 | 20 | 6 | 126 | no_yield_limit | 0 | 20 |
| S2-062 | survey | forward | 18 | 16 | 2 | 0 | source_exhausted | 10 | 6 |
| S2-074 | survey | backward | 150 | 20 | 5 | 125 | no_yield_limit | 0 | 20 |
| S2-074 | survey | forward | 11 | 9 | 2 | 0 | source_exhausted | 6 | 3 |
| S2-079 | survey | backward | 88 | 20 | 7 | 61 | no_yield_limit | 0 | 20 |
| S2-079 | survey | forward | 32 | 27 | 5 | 0 | source_exhausted | 11 | 16 |
| S2-098 | survey | backward | 153 | 20 | 8 | 125 | no_yield_limit | 0 | 20 |
| S2-098 | survey | forward | 191 | 42 | 8 | 141 | page_depth_reached | 30 | 12 |
| S2-102 | survey | backward | 42 | 37 | 5 | 0 | source_exhausted | 16 | 21 |
| S2-102 | survey | forward | 0 | 0 | 0 | 0 | source_exhausted | 0 | 0 |
| S2-103 | survey | backward | 112 | 20 | 9 | 83 | no_yield_limit | 0 | 20 |
| S2-103 | survey | forward | 158 | 45 | 5 | 108 | page_depth_reached | 17 | 28 |
| S2-071 | survey | backward | 124 | 20 | 13 | 91 | no_yield_limit | 0 | 20 |
| S2-071 | survey | forward | 23 | 19 | 4 | 0 | source_exhausted | 8 | 11 |
| S2-001 | other | backward | 34 | 23 | 11 | 0 | source_exhausted | 3 | 20 |
| S2-001 | other | forward | 12 | 9 | 3 | 0 | source_exhausted | 6 | 3 |
| S2-002 | other | backward | 38 | 19 | 18 | 1 | page_depth_reached | 0 | 19 |
| S2-002 | other | forward | 66 | 36 | 14 | 16 | page_depth_reached | 26 | 10 |
| S2-004 | other | backward | 60 | 20 | 5 | 35 | no_yield_limit | 0 | 20 |
| S2-004 | other | forward | 105 | 46 | 4 | 55 | page_depth_reached | 31 | 15 |
| **all** | 20 seeds | both | 2888 | 858 | 171 | 1859 | - | 221 | 637 |

Stop reasons by seed-direction list: 17 `no_yield_limit`, 7 `page_depth_reached`, 14 `source_exhausted`;
1 seed (`S1-001`, both lists) `failed_bounded_retry`.

`page_depth_reached` is used where the accessible page of the list (50 of up to 241 references / up to 191
citing works) was screened completely without the counter firing, so further returned results exist and were
not inspected. That is an operational depth bound, not evidence of absence (R-4.2-30, R-4.2-34).

## Bounded items (R-4.6-18, R-4.6-20, R-3.1-31(c))

* **S1-001** (`ISAC-based UAV direction-of-arrival estimation`, DOI 10.1049/icp.2025.1026): OpenAlex returned
  0 `referenced_works` and 0 citing works in 2022-2026. The single approved bounded retry through Crossref
  reported `reference-count` 0 and `is-referenced-by-count` 0. Neither list could be read, so the seed is
  recorded as a failed bounded retry - never as zero yield and never as evidence that no eligible work exists.
  Recorded as obligation OBL-03.

## Observations and recorded limits

* **Year discrepancies in the seed records.** Seven seed records carry a `records.tsv` year that differs from
  the index metadata of the same work (e.g. S2-098 records 2023 / OpenAlex 2022; S2-071 2024/2024; S2-074 2025
  vs 2026; S2-102 blank vs 2026; S2-103 2025 vs 2024). The chase used the index work id, not the recorded year,
  and the discrepancy is recorded here rather than silently corrected in `records.tsv`.

* **S2-454** ("A Framework for Human Activity Recognition Based on WiFi CSI Signal Enhancement", 2021) is a
  candidate whose title contains the whole title of unresolved record S2-094 ("A Framework for Human Activity
  Recognition Based on WiFi CSI", no year, no identifier). Deduplication did not establish identity (the titles
  differ by a suffix and S2-094 has no year), so S2-454 is kept as its own record, excluded on `window` (2021).
  It is flagged here for review and not merged.

* **Four candidates** (OpenAlex ids W3015956999-style backward references) could not be retrieved from the
  index after the lookup retry; they are recorded in their per-seed TSV as `not_observable` /
  `metadata_unavailable_after_retry` and counted as unscreened, never as exclusions.

* **Not a completeness claim.** This round screened at most one accessible page per list and stopped early on
  17 of 40 lists under `no_yield_limit`; the conditional mode is an operational response to documented
  retrieval signals (R-4.6-25), not evidence of exhaustive coverage.

* **Volume.** The round added 858 unique screened records (221 included, 637 stage1_excluded); the seed set
  required by R-4.6-14 is survey-heavy (11 included survey/review records in subtopic 2), so the forward lists
  of those surveys return a large in-scope Wi-Fi sensing volume. The additions are the mechanical result of the
  rule, not a relaxation of the eligibility clauses.


## Query records for the executed seeds (§4.2 / R-3.1-09)

One chase query record per executed seed, `id` = `C-S1-<seed number>-01` / `C-S2-<seed number>-01`, `route` =
`citation_chase`, `source` = `OpenAlex`, `date` = `2026-11-18`, `kind` = `chase`. All 20 records below were
appended to `state.json` `queries[]` (17 coverage records + 20 chase records = 37 entries) after
`state.schema.json` was extended to admit `chase` in the `queries[].kind` vocabulary (§4.6, R-4.6-16, R-4.6-23,
working state v2.1.0). The values are the observed ones.

| query id | subtopic | screened_hits | observable_unscreened_hits | yield_category | stop_reason |
|---|---|---|---|---|---|
| C-S1-071-01 | Arrival direction map (DoA) | 70 | 185 | yield | no_yield_limit |
| C-S1-073-01 | Arrival direction map (DoA) | 40 | 273 | no_yield | no_yield_limit |
| C-S1-079-01 | Arrival direction map (DoA) | 40 | 96 | no_yield | no_yield_limit |
| C-S1-001-01 | Arrival direction map (DoA) | 0 | 0 | not observable (list unavailable at both approved routes) | failed_bounded_retry |
| C-S1-002-01 | Arrival direction map (DoA) | 56 | 20 | yield | no_yield_limit |
| C-S1-003-01 | Arrival direction map (DoA) | 33 | 17 | yield | no_yield_limit |
| C-S2-005-01 | Wi-Fi Sensing | 25 | 14 | no_yield | no_yield_limit |
| C-S2-008-01 | Wi-Fi Sensing | 36 | 115 | yield | no_yield_limit |
| C-S2-040-01 | Wi-Fi Sensing | 43 | 68 | yield | page_depth_reached |
| C-S2-044-01 | Wi-Fi Sensing | 47 | 104 | yield | no_yield_limit |
| C-S2-062-01 | Wi-Fi Sensing | 36 | 126 | yield | no_yield_limit |
| C-S2-074-01 | Wi-Fi Sensing | 29 | 125 | yield | no_yield_limit |
| C-S2-079-01 | Wi-Fi Sensing | 47 | 61 | yield | no_yield_limit |
| C-S2-098-01 | Wi-Fi Sensing | 62 | 266 | yield | no_yield_limit |
| C-S2-102-01 | Wi-Fi Sensing | 37 | 0 | yield | source_exhausted |
| C-S2-103-01 | Wi-Fi Sensing | 65 | 191 | yield | no_yield_limit |
| C-S2-071-01 | Wi-Fi Sensing | 39 | 91 | yield | no_yield_limit |
| C-S2-001-01 | Wi-Fi Sensing | 32 | 0 | yield | source_exhausted |
| C-S2-002-01 | Wi-Fi Sensing | 55 | 17 | yield | page_depth_reached |
| C-S2-004-01 | Wi-Fi Sensing | 66 | 90 | yield | no_yield_limit |

Per-seed string (factual description used when the records are appended): "citation chase of seed <id>:
<backward route> + <forward route>, N candidates returned, N screened in returned order under per_query_stop=20,
N duplicate hits merged, N new studies included, N new stage-1 exclusions".

The per-seed `chase/<subtopic>-<seed_id>.tsv` files carry the candidate rows behind these counters, including
the direction of each candidate.
