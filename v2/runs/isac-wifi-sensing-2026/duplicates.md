# §4.3 duplicate audit of the `included` set

Run: `isac-wifi-sensing-2026`. Scope: the 351 studies with disposition `included` (S1 77, S2 274) at G2.
Rules applied: §4.3, in particular R-4.3-02 (deduplicate by DOI or repository ID, else by normalised title,
authors and year), R-4.3-03 (link preprint and published versions as one study and cite the version of
record) and R-4.3-05 (duplicates are merged, never recorded as exclusions).

## Method

1. Candidate keys were built for every included study from `records.tsv`
   (`id`, `source`, `year`, `doi_or_arxiv_id`, `title`), then enriched with the resolved identifiers printed
   in the `## Source` line of `delta/S1-*.md` (S1 extraction is complete; S2 has no delta files yet).
   Keys: DOI lowercased with the resolver prefix stripped; arXiv id with the `vN` suffix dropped; title
   lowercased, Unicode-folded, stripped of punctuation and diacritics, whitespace collapsed, and a trailing
   version marker removed.
2. Identifier keys were grouped first. **No two of the 351 included studies share a DOI or an arXiv id**
   (checked over `records.tsv` and over the delta-resolved identifiers), which is consistent with the
   duplicate hits already merged at retrieval (`duplicate_hits_merged` was 202 before this audit).
3. Title keys were then grouped (exact normalised equality, order-insensitive token equality, and
   containment with the leading article dropped), and every candidate pair was checked against the stored
   abstracts in `resolution/*.txt` where they exist (130 of the 351 included studies have a resolution
   record: 59 S1, 71 S2).
4. Near-title candidates below exact equality were reviewed as well (token Jaccard ≥ 0.70 or
   `difflib` ratio ≥ 0.70 among the 351 included studies). These are the pairs that share a topic phrasing
   rather than a title; they are listed below with a verdict so that "not a duplicate" is a recorded
   decision, not an omission.

Clusters found: 8. Merged: 1. Kept separate: 7, of which 4 are flagged for the parent to decide.

## Clusters

| cluster | ids | evidence | verdict | reason |
|---|---|---|---|---|
| C1 | S1-024, S1-052 | identical normalised title "a ris based vehicle doa estimation method with integrated sensing and communication system"; stored abstracts identical apart from line wrapping (token Jaccard 0.98); `delta/S1-024.md` states "An arXiv version with the same title and abstract exists as S1-052 (2204.11626)"; `delta/S1-052.md` states the arXiv record's title and abstract duplicate S1-024 (10.1109/tits.2023.3330172); S1-024 carries the publisher DOI 10.1109/tits.2023.3330172 (IEEE Transactions on Intelligent Transportation Systems, 2023), S1-052 carries arXiv 2204.11626 (2022) | merge | One work with two versions: preprint arXiv 2204.11626 (2022) and its version of record, IEEE T-ITS 2023. R-4.3-03 requires linking them as one study and citing the version of record, so S1-052 is merged away and S1-024 survives; the merged count is added to `duplicate_hits_merged`, not to any exclusion clause. |
| C2 | S1-002, S1-069 | shared generic title stem "joint array partitioning and beamforming designs ... ISAC systems", but different identifiers (DOI 10.1109/twc.2024.3516037 vs arXiv 2503.13870, title "Joint Array Partitioning and Beamforming Designs in ISAC Systems: A Bayesian CRB Perspective"); the two stored abstracts describe different bounds and algorithms (deterministic CRLB with Dinkelbach + ADMM + majorisation-minimisation and a heuristic three-step strategy vs Bayesian CRB under prior constraints with ADMM + semidefinite relaxation and MAP DOA estimators); the arXiv record is dated 2025, after the journal record | keep-separate | Two different papers that happen to share a generic title stem. The arXiv posting postdates the published TWC article, so it cannot be that article's preprint, and the contributions, bound and estimator differ; no version relationship is recorded anywhere in the run. |
| C3 | S2-692, S2-698 | "SenCom: Integrated Sensing and Communication with Practical WiFi" (ACM, 10.1145/3570361.3613274) vs "Forward-Compatible Integrated Sensing and Communication for WiFi" (IEEE JSAC, 10.1109/jsac.2024.3413955); both published, different venues, different identifiers, different normalised titles; the similarity comes only from the common phrase "integrated sensing and communication for WiFi" | keep-separate | Separate works by different groups on a shared subject; no shared identifier, no containment of one title in the other, and no recorded preprint-to-published relation. Merging on a subject phrase alone would delete a distinct study. |
| C4 | S2-048, S2-247 | "DoRF++: Spherical Representation Learning over Doppler Radiance Fields for Robust Wi-Fi Sensing" (arXiv 2608.08381, 2026) vs "DoRF: Doppler Radiance Fields for Robust Human Activity Recognition Using Wi-Fi" (IEEE CAMSAP, 10.1109/camsap66162.2025.11423973, 2025); the DoRF++ abstract says it "build[s] on Doppler Radiance Fields (DoRF)" and "introduces DoRF++", i.e. it is a forward extension, not a republication | keep-separate | The `++` record is a new paper that reuses the earlier method as a base; it is not a preprint or a version of the CAMSAP paper (it postdates it and adds a new model). Distinct studies, distinct contributions. |
| C5 | S2-177, S2-569 | "LeafSense: Leveraging Wi-Fi Signals for Monitoring Seasonal Changes" (MDPI Sensors, 10.3390/s26216674, 2026) vs "Leveraging Wi-Fi Signals for Monitoring Seasonal Changes" (IEEE ICCCN, 10.1109/icccn69946.2026.11662657, 2026); the second title is the first title with the system name "LeafSense:" dropped, same year, two different published venues, no resolution record stored for either | keep-separate | Ambiguous, not merged: no shared identifier and no exact title match, and both records are already published, so §4.3 gives no way to tell a conference version of one work from two independent works without the abstracts. Question Q1 below. |
| C6 | S2-523, S2-542 | "When Sensing Meets Communication: Coexistence Analysis of IEEE 802.11bf and IEEE 802.11ax" (IEEE ICC, 10.1109/icc52391.2025.11161858, 2025) vs "When Next-Gen Sensing Meets Legacy Wi-Fi: Performance Analyses of IEEE 802.11bf and IEEE 802.11ax Coexistence" (IEEE TMC, 10.1109/tmc.2026.3730742, 2026); same study object and same standard pair, one conference and one journal venue, titles not equal | keep-separate | Ambiguous, not merged: this is the classic conference-then-journal pattern, but §4.3-03 covers preprint-to-published versions and both records are published, so the merge needs the author and content evidence that the run does not hold. Question Q2 below. |
| C7 | S2-716, S2-728 | "Beam-Fi: Integrated Sensing and Communication via MU-MIMO upon Commodity Wi-Fi" (ACM, 10.1145/3749477, 2025) vs "Beamforming-Enabled Integrated Sensing and Communication Over Commodity Multi-User Wi-Fi" (IEEE TMC, 10.1109/tmc.2026.3672117, 2026); same system description, one year apart, one ACM and one IEEE venue, titles not equal | keep-separate | Ambiguous, not merged: plausibly a journal version of the ACM paper, but no identifier is shared, neither title contains the other, and no abstract is stored to compare content. Question Q3 below. |
| C8 | S2-653, S2-661 | "Indoor Localization using Compact, Telemetry-Agnostic, Transfer-Learning Enabled Decoder-Only Transformer" (IEEE PerCom Workshops, 10.1109/percomworkshops68308.2026.11585338, 2026) vs "Transforming Decoder-Only Transformers for Accurate WiFi-Telemetry Based Indoor Localization" (arXiv 2505.15835, 2025); the arXiv record predates the workshop paper and both turn on decoder-only transformers for WiFi-telemetry localisation, but the titles differ and no resolution record is stored for either | keep-separate | Ambiguous, not merged: the only preprint-versus-published candidate left in S2 that could not be confirmed, because the run holds no abstract and no identifier link for either record. Question Q4 below. |

## Clusters left for the parent to decide

These are reported, not merged (§4.3 and the audit instruction: ambiguous pairs are never merged). Each is a
preprint/version question the parent must answer, because merging on a guess would either lose a study or
double-count one.

- **Q1 (C5, S2-177 vs S2-569).** Is the IEEE ICCCN 2026 paper "Leveraging Wi-Fi Signals for Monitoring
  Seasonal Changes" the same work as the MDPI Sensors 2026 paper "LeafSense: Leveraging Wi-Fi Signals for
  Monitoring Seasonal Changes" — same authors and same study, published in two venues — or two independent
  works? If the same, which record is the version of record (MDPI Sensors journal or IEEE ICCCN conference)?
  Evidence needed: the author list and abstract of `10.1109/icccn69946.2026.11662657`, which the run did not
  retrieve.
- **Q2 (C6, S2-523 vs S2-542).** Does §4.3-03 cover a published conference paper and its extended journal
  version, so that IEEE ICC 2025 "When Sensing Meets Communication ..." and IEEE TMC 2026 "When Next-Gen
  Sensing Meets Legacy Wi-Fi ..." must be linked as one study (with TMC as the version of record), or are they
  to be kept as two studies? Evidence needed: the TMC abstract, to see whether it is an extension of the ICC
  paper or a different analysis.
- **Q3 (C7, S2-716 vs S2-728).** Is IEEE TMC 2026 "Beamforming-Enabled Integrated Sensing and Communication
  Over Commodity Multi-User Wi-Fi" the journal version of the ACM 2025 paper "Beam-Fi: Integrated Sensing and
  Communication via MU-MIMO upon Commodity Wi-Fi"? If yes, keep the TMC record as the version of record and
  merge; if not, both stay.
- **Q4 (C8, S2-653 vs S2-661).** Is the IEEE PerCom Workshops 2026 paper "Indoor Localization using Compact,
  Telemetry-Agnostic, Transfer-Learning Enabled Decoder-Only Transformer" the published version of arXiv
  2505.15835 "Transforming Decoder-Only Transformers for Accurate WiFi-Telemetry Based Indoor Localization"?
  Their titles differ enough that only the authors and abstract can settle it; if they match, R-4.3-03 makes
  the workshop paper the version of record and S2-661 the merged-away preprint.

## What was merged

| removed | survivor | survivor identifier | merged file deleted | provenance row |
|---|---|---|---|---|
| S1-052 (arXiv 2204.11626, 2022) | S1-024 | DOI 10.1109/tits.2023.3330172 (IEEE T-ITS, version of record) | `delta/S1-052.md` | `records.tsv` S1-052 note `dup_of=S1-024`, row kept |

Survivor rule applied: published journal record over preprint, tie-broken on the lower id. No case arose
where two published records carried the same DOI, so no publisher-resolution tie-break was needed.

## Counts before → after

| count | before | after |
|---|---|---|
| `retrieved_hits` | 1289 | 1289 (unchanged) |
| `duplicate_hits_merged` | 202 | 203 |
| `unique_studies_identified` | 1087 | 1086 |
| `unscreened_unique_studies` | 7 | 7 (unchanged) |
| `stage1_screened` | 1080 | 1079 |
| `stage1_excluded` | 706 | 706 (unchanged) |
| `advanced_to_stage2` | 374 | 373 |
| `fulltext_excluded` | 4 | 4 (unchanged) |
| `unresolved` | 19 | 19 (unchanged) |
| `eligible_before_cap` | 351 | 350 |
| `included` | 351 | 350 |

Equations after the merge: `1289 = 203 + 1086`; `1086 = 7 + 1079`; `1079 = 706 + 373`;
`373 = 4 + 19 + 350 + 0`; `350 = 350 + 0`; unresolved fraction `19/1079 = 0.0176 ≤ 0.10`.
The one merged study was screened and included, so `stage1_screened`, `advanced_to_stage2`,
`eligible_before_cap` and `included` each fall by one while `stage1_excluded`, `unresolved`,
`fulltext_excluded`, `unscreened_unique_studies` and `retrieved_hits` keep their values.

## Parent rulings on Q1–Q4 (evidence: OpenAlex `authorships` + `abstract_inverted_index` for both sides)

| Q | ids | evidence | ruling |
|---|---|---|---|
| Q1 | S2-177, S2-569 | Identical author list (Saeid Mehrdad, Alamin Mohammed, Aaron Striegel). The ICCCN abstract says "we introduce LeafSense"; the MDPI paper is titled "LeafSense: …". Same study, journal and conference venue, 2026 | **merged**, survivor S2-177 (journal, MDPI Sensors) |
| Q2 | S2-523, S2-542 | Identical four authors (Keshtiarast, Bishoyi, Lumbantobing, Petrova); same object (802.11bf coexisting with 802.11ax) and near-identical abstract wording; conference 2025 → journal 2026 | **merged**, survivor S2-542 (IEEE TMC) |
| Q3 | S2-716, S2-728 | Identical four authors (He, Xu, Chen, Xiao); same system (Beam-Fi, MU-MIMO ISAC on commodity Wi-Fi); ACM 2025 → IEEE TMC 2026 | **merged**, survivor S2-728 (IEEE TMC) |
| Q4 | S2-653, S2-661 | Author lists differ (Bhatia, Kocheta, Elliott, Kuttivelil vs Bhatia, Obraczka) and the titles describe different scopes; the shared decoder-only-transformer topic is not enough to establish one work | **kept separate** (no merge on a guess) |

Record-level provenance is kept in `records.tsv` (`dup_of=<survivor>` on S2-569, S2-523, S2-716). Both sides of Q2 and Q3
are published records, and the merges rest on identical authorship plus the same study object and claims; if full text ever
shows a materially extended analysis, the ruling is revisitable and the counts shift back by one per split.

### Second pass — conference/journal pair surfaced during extraction

| ids | evidence | ruling |
|---|---|---|
| S2-692, S2-698 | Identical four authors (Yinghui He, Jianwei Liu, Mo Li, Guanding Yu) and a near-identical opening claim ("Given the fact that WiFi-based sensing can be realized by reusing/through the reuse of WiFi communication facilities…"); "SenCom: Integrated Sensing and Communication with Practical WiFi" (ACM, 2023) and "Forward-Compatible Integrated Sensing and Communication for WiFi" (IEEE JSAC, 2024) | **merged**, survivor S2-698 (journal, IEEE JSAC) |

Applied the same standard as Q1–Q3 so the run does not treat equal evidence unequally: identical authorship plus the same
study object and claim, with the journal record as version of record. `records.tsv` carries `dup_of=S2-698` on S2-692.
