# Knowledge coverage — 3 December 2026

Coverage is computed from explicit executable mappings and tests, not from how many boxes a graph displays.

| Inventory | Verified count |
|---|---:|
| Original knowledge families | 240 |
| Original source records | 346 |
| Source palettes / swatches | 348 / 1,032 |
| Mood profiles / regional profiles | 26 / 3 |
| Authoritative conflict policies | 20 |
| Application productions | 219 |
| Additional isolated seed productions | 6 |
| Partial families | 30 |
| Advisory-only families | 52 |
| Unimplemented families | 158 |
| Fully implemented families | 0 |
| Partially executable source branches | 33 |
| Executable advisory branches | 60 |
| Deferred source branches | 253 |

82/240 families (34.17%) have some scoped mapping; 93/346 branches (26.88%) have an explicit executable link. These are linkage measures, not percentages of expert capability. The baseline was 18 partial/62 advisory/160 unimplemented families and 86 linked branches. This increment mainly deepens existing branches rather than claiming broad completion.

A–G implementation dispositions, with the mission's meanings: A 15 explicit-reasoning families; B 60 retained/merged-rule families; C 16 questionnaire-workflow families; D 27 calculation-assisted families; E 62 verification-workflow families; F 48 background families; G 12 insufficient-evidence/representation families. A disposition is a decision about how knowledge belongs in the system; C/D/E entries can remain deferred and earn no implementation credit. Use `current_coverage`, linked/deferred branches and tests to determine actual implementation.

- [All-family rationale and source references](KNOWLEDGE_FAMILY_IMPLEMENTATION_AUDIT.md)
- [Machine-readable family audit](../knowledge/family_implementation_audit.json)
- [Family coverage register](../knowledge/coverage_register.json)
- [Branch coverage register](../knowledge/branch_coverage_register.json)
- [Executable rule map](../knowledge/executable_rule_map.json)
- [Policy mappings](../knowledge/policy_implementation.json)
- [Full visual coverage report](knowledge_visualization/KNOWLEDGE_COVERAGE_REPORT.md)

Every current application production is compiled and exercised by native witness tests, including synthetic control states for integrity rules that normal application paths prevent. That establishes executable behavior for those conditions, not all-condition correctness or professional suitability. The source registry, original family/source crosswalk and source records remain read-only evidence. No generic advisory statement is counted as fully implemented domain reasoning.
