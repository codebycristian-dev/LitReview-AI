## 2. Taxonomy tree

The tree is this review's main taxonomy view (§5.3). Level 0 is the approved question, level 1 the two
approved subtopics in the user's order, level 2 the approved method families, level 3 the techniques the
included evidence names. Every citation in it is `[E]` (included study); nothing is drawn that was not
inspected. It precedes the narrative so that it orients the reader.

```text
{{TREE}}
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
