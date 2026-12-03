# Knowledge implementation report — 3 December 2026

The upgrade adds tested context-sensitive reasoning while retaining the original evidence and offline CLIPS architecture. It adds 37 productions to the 182-production baseline; all 219 application productions have explicit mappings and native firing witnesses. Six isolated seed productions remain separate. Rule counts describe software, not validated expertise.

## Implemented decision paths

| Area | Actual path / downstream effect | Provenance and limit |
|---|---|---|
| Limited daylight | Observation → brightness requirement → light-surface strategy → wall and ceiling criteria | MR-026 branches B11-R008, B12-R008, B06-R014 support qualitative context. Ceiling L* cutoff is a separately labelled engineering proposal, not measured illumination |
| Room function | Concentration/fine-detail work → task-restraint requirement → restrained-base strategy → functional criterion ahead of decorative preferences | MR-034 / B06-R005; task is elicited rather than prescribing one palette by room name |
| Retained materials | Exact role identity → mandatory retained-anchor requirement → CLIPS comparison; failed external/custom proposals reject | MR-110 / B04-R006 plus C08/C01 identity guards; preservation is not physical compatibility |
| Material surroundings | Retained-material strategy → specific adjacency/sample-review action; evidence context includes material/finish/light | MR-017/B03-R007 and MR-019/B04-R005; no fictitious timber or stone optical properties |
| Spatial direction | Explicit width/depth objective → scoped strategy → main-wall or accent/end-wall proxy comparison | MR-009/B05-R012, MR-047/B01-R019, MR-048/B01-R020; neutral/intermediate/boundary hue remains unknown; no geometry or perception guarantee |
| Supporting/accent roles | Energetic brief → accent-allocation requirement → strategy → relative chroma comparison | MR-004/B05-R017 and MR-006/B03-R013; no invented universal 60/30/10 or area rule |
| Calm complementary composition | Explicit calm + complementary brief → softened/deeper accent strategy → accent criterion | MR-125/B05-R005; independent of the hue-relation criterion, not duplicated source votes |
| Shading and direct sun | Reported direct sun/shading → strategy → context-specific sample-review action | Policy-only C11/C20 interpretation; no unsupported book branch link |
| Exterior reflection | Vegetation/coloured surroundings → actual-opening sample review | MR-172/B07-R005; no predicted colour cast |
| Rendering information | Actual supplied CCT/CRI values → explanation of separate rendering/temperature and sample limits | MR-010/B01-R028; no fabricated threshold or sample pass |
| Preference uncertainty | Supplied mood with unknown priority yields an unknown criterion | MR-087/B02-R012 and C17; missing priority is not silently satisfied |
| Early recovery | Opposite essential goals cause a high-priority revision question | MR-088/B02-R013 and C01/C02; no safety waiver |

Existing preference, exclusion, tone, harmony, grounded-balance, visual-needs, finish, wet-floor, cleaning, lighting and local-evidence rules remain in use. Their scope is recorded in the executable map and conservative coverage registers. Sri Lankan timber/terracotta/courtyard and tropical precedents are conditional context, not universal cultural prescriptions.

## Candidate proposals and alternatives

The original cyclic assignments omitted useful permutations. Canonical sorted swatches now enumerate bounded role assignments independent of source ordering, plus explicitly labelled ivory-ceiling proposals and three existing neutral alternatives. Four-colour palettes contribute at most 36 schedules before retained-surface deduplication. The default pool is 6,531 schedules. Parent/source identity, generated edits and exact role colours remain available.

Stable schedule hashes replace source-position IDs, with a legacy migration path for saved reviews. CLIPS determines all suitability and ranking. A native regression reproduces a previously omitted grounded arrangement and proves it can now be selected. Permuting source swatch order preserves the new proposal set and identities. Selection excludes duplicate exact schedules and repeated parents; semantic/perceptual diversity remains a limitation.

## Traceability and coverage

`knowledge/executable_rule_map.json` identifies each production, explicit family/source branches, policy references, engineering ID and tests. `executable_source_crosswalk.csv` contains only real mapped branches; it does not imply all branches in a family are implemented. `reasoning_upgrade_changes.json` identifies the 37 additions. The all-family audit preserves all 240 original families and every deferred branch, including precise input/output expressions and potential downstream consumers.

Current coverage is **30 partial / 52 advisory-only / 158 unimplemented families**, and **33 partially executable / 60 executable-advisory / 253 deferred source branches**. Zero families are fully implemented. Some families move from advisory to partial through tested derived facts; that classification does not claim complete recommendation influence for every branch. Advice-only branches do not receive evaluation credit.

## Validation

Actual new-rule witnesses, omission/counterfactual tests, boundary/unknown cases, opposite spatial sensitivity, task-priority ranking, review persistence, CLI resume, all original acceptance cases and the full regression suite are detailed in [TEST_REPORT.md](TEST_REPORT.md). Sixteen recorded [before/after briefs](BEFORE_AFTER_RECOMMENDATIONS.md) show actual outcomes. The isolated [tally optimization](PERFORMANCE_COMPARISON.md) was checked for semantic parity before changing rules and candidate pools.

No source record or original palette was rewritten. No LLM, network runtime dependency, new installed package, empirical confidence or professional sign-off was introduced. Source-page verification, physical evidence and independent design assessments remain outstanding.
