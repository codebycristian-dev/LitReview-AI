<!-- informative: no normative rules in this file -->

## 8. Example

> Run a literature review on how stochastic methods are used in spectrum sensing. Scope: Stochastic Resonance and POMDP-based methods in IoT and UAV systems. Exclude deep-learning optimization and shadowing models. Search arXiv, IEEE Xplore, and ScienceDirect.

```yaml
review_question: "How are stochastic methods used in spectrum sensing?"
scope:
  subtopics: ["Stochastic Resonance", "POMDP-based methods"]
  contexts: ["IoT systems", "UAV systems"]
  method_families: ["Stochastic-resonance detectors", "POMDP / belief-state sensing policies"]
exclusions:
  - {topic: "Deep-learning optimization", visibility: context}
  - {topic: "Shadowing models", visibility: hide}
publication_window: [2022, 2026]
publication_types: [journal, conference, preprint, survey, technical_report]
language: English
sources:
  - {name: arXiv, reached: direct, retrieval_observability: ordered_counts}
  - {name: IEEE Xplore, reached: web search, retrieval_observability: partial}
  - {name: ScienceDirect, reached: web search, retrieval_observability: partial}
  # added in Phase 0 and approved: one class-I and one class-G source, and a fourth class-P source
  - {name: MDPI, class: P, reached: web search, retrieval_observability: partial}
  - {name: Semantic Scholar, class: I, reached: web search, retrieval_observability: ordered_counts}
  - {name: ITU-R and ETSI reports, class: G, reached: web search, retrieval_observability: none, subtopics: ["POMDP-based methods"]}
bounded_limits: 0.10  # operational unresolved-eligibility tolerance; not a reliability criterion
citation_chasing: conditional
execution_profile: standard
query_budget:  # §4.2 formula per subtopic: mandatory coverage queries (sources + context cells) + 2 narrowed + 2 contingency
  Stochastic Resonance: 11   # 5 sources + 2 context cells + 2 narrowed + 2 contingency
  POMDP-based methods: 12    # 6 sources (incl. class-G) + 2 context cells + 2 narrowed + 2 contingency
per_query_stop: 20  # consecutive screened no-yield hits; operational depth limit only
taxonomy_mode: landscape
output: InputGatedEvidence.md
```

With this scope, coverage requires each subtopic in the five class-P and class-I sources, the class-G source for its listed subtopic, and each of the four subtopic × context pairs at least once. Because the user named three sources, the engine kept them and proposed the additions in Phase 0 for approval. The class-G source is declared `none` because it is reached only through an aggregated web-search answer: its queries record their identity fields, the yield category where establishable, and `not observable` counters; where the yield category cannot be established the subtopic stop is `stop_not_certifiable (unobservable)` — the bounded item of §3.1(d), not an unmet effort obligation and not a claim that the agency published nothing.
