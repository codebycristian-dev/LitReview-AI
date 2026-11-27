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
