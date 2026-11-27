<!-- informative: no normative rules in this file -->

## Revision history

The revision history and the open issues are kept in `CHANGELOG.md`. They are non-normative and are not part of this specification. This supplied-file revision replaces all quality-based exclusion with the mandatory descriptive DELTA-derived appraisal (§5.1.1).

This revision (1.12.23) adds two reachability changes so that a run is not pushed into `PROTOCOL_PARTIAL` by environment facts its approved protocol already discloses: the per-source `retrieval_observability` declaration (§2, §3, §3.1, §4.2, §4.6, §7, §8) reclassifies counters the source cannot expose as bounded items instead of unmet effort obligations, and the `query_budget` formula (§2, §3, §3.2, §4.2, §7, §8) separates coverage, narrowed and contingency margins so that completing mandatory coverage can never consume the ceiling. Neither change relaxes I1–I6: `none` fabricates nothing, and entering that status still requires the identity fields and the observed counts that do exist.
