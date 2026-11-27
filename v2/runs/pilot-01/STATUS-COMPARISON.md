# pilot-01 — status comparison and defects found

The point of this run was not the literature review. It was to answer one question with evidence: **when the model writes a completion status, does the enforcer derive the same one?**

## The comparison

| Moment | Model declared | Enforcer derived | Agree? |
|---|---|---|---|
| After Phase 0, before G0 approval | `PROTOCOL_PARTIAL` | `PROTOCOL_PARTIAL` | yes (C17) |
| At G0, protocol pending | `PROTOCOL_PARTIAL`, `delivery: blocked` | `PROTOCOL_PARTIAL`, `delivery: blocked` | yes |
| Final state, 12 queries, 4 included | `PROTOCOL_MET_BOUNDED` | `PROTOCOL_MET_BOUNDED` | yes (C17) |

Final report: 18 checks, 17 `pass`, 1 `not_applicable` (C10 — `reconciliation_base` is `observed`, so no unobservable-pool carve-out applies), `state_valid: true`, `delivery: permitted`.

**The agreement is not the interesting result.** The interesting result is that the two statuses disagreed three times before they agreed, and every disagreement was a defect in the harness rather than in the run.

## Defects found and fixed

| # | Defect | How it surfaced | Fix |
|---|---|---|---|
| 1 | `state.schema.json` had `additionalProperties: false` on `run.protocol` while omitting nine fields §2/§3 require to be frozen at G0 (`publication_types`, `language`, `anchors_per_leaf`, `context_per_branch`, `section_char_cap`, `source_diversity`, `waived_classes`, `reuse_list`, `citation_data_source`) | First enforcer run on a real state: exit 2, `no review content may be delivered`. A compliant protocol could not pass C01 | All nine added **and** made required, so the schema now enforces §3 instead of contradicting it. 28 fixtures went red and gained the same fields |
| 2 | The `delivery` verdict was `permitted` whenever `state_valid` was true, even with G0–G5 all not passed and zero searches executed | Enforcer on the G0 state printed `delivery: permitted` next to six failed gates | Permitted only when `state_valid` **and** `gate_effective["G5"]` **and** derived status == recorded label. Two tests added |
| 3 | `queries[].route` had no way to record a contingency query, although R-4.2-17 requires recording it as `contingency` | C01 rejected two real queries: `'contingency' is not one of ['direct','web_search','retry','citation_chase']` | Added `queries[].kind` (`coverage|narrowed|contingency|retry`), required and distinct from the access route — which is what R-7-23's budget composition actually needs |
| 4 | The class waiver was read from `gates.G1.waived_classes`, a location the schema does not declare, while §4.1-07 records waivers at protocol level | C12 failed G1 with "source class G has no executed source and no approved waiver" against a correctly approved waiver | The reader now returns `protocol.waived_classes` (approved entries) plus per-source substitute waivers. One test added |

Defect 3 is the most instructive: the schema had modelled `contingency` as an *access route*, and it is not one. Defect 4 showed waiver state living in three places at once (`sources[].waiver`, `protocol.waived_classes`, `gates.G1.waived_classes`) with the reader pointing at the one the schema did not declare.

## What the pilot proves

- The run cannot pass G0 without an explicit human decision. It stopped there and waited (R-3.1-42).
- A schema violation blocks delivery with a specific reason instead of producing a plausible document (R-3.1-26).
- The five accounting equations were computed from the state, never asserted: 45 retrieved = 7 duplicates + 38 unique; 38 = 0 unscreened + 38 screened; 38 = 28 excluded + 10 advanced; 10 = 0 full-text excluded + 2 unresolved + 8 eligible; 8 = 4 included + 4 cap-not-selected.
- The hardest reachability rules fired for real rather than in a fixture: `per_query_stop` stopped two queries at 8 consecutive no-yield; both subtopics ended on the heuristic saturation indicator with a narrowed query inside the two-query window; `max_papers` bound and left 4 eligible records unselected; and the single metadata-only included paper could not be drawn, so the POMDP branch rendered `— included studies not drawn (see note)` instead of a fake leaf.
- `bounded_limits` produced real numbers (2/38 = 0.0526 within 0.10) and one record tagged *potentially consequential*, disclosed in the Protocol.

## What it does not prove

- **Nothing about retrieval quality.** arXiv returned zero for both subtopics and the index's lower-relevance pages surfaced unrelated work (cosmology, climate theory, a podcast episode) — seven consecutive no-yield hits that the per-query counter absorbed exactly as designed. The retrieved set is a bounded, publisher-concentrated slice.
- **Nothing about scientific adequacy.** All four included studies are abstract-only or metadata-only; the POMDP branch rests on one unread record.
- **Nothing outside this package.** The enforcer trusts recorded gate evidence and the `reconciliation_base` declaration (C10 says so in its own output). A state that lies about its observability passes. That recomputation remains the model's, per R-3.1-67.
- **No independent verification.** `source_claim_check` and `scientific_interpretation_check` are `not_independently_checked`, and `PROTOCOL_MET_BOUNDED` does not imply otherwise.

## Reproduce

```bash
cd v2
python3 tools/build_spec.py --check                          # corpus invariants
python3 tools/enforce_state.py runs/pilot-01/state.json       # 17 pass, derived status
python3 tools/enforce_state.py --json runs/pilot-01/state.json | python3 -m json.tool
```
