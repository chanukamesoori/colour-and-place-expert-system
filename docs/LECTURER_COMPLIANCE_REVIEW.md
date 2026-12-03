# Lecturer requirements compliance review

**Audit date:** 3 December 2026. **Scope:** existing offline prototype; application code, CLIPS rules, knowledge evidence and tests were not changed. New experiments and raw outputs are in [artifacts/deep-audit](../artifacts/deep-audit/).

**Evidence labels:** **Verified** means inspected implementation plus a reproducible check where stated; **Measured** means an observed execution on this machine; **Hypothesis** is a plausible explanation requiring further testing; **Recommendation** is proposed work, not an implemented feature; **Unverified** identifies a limit of this audit. Passing a test or matching a digital heuristic does not establish professional interior-design suitability.

## Source and assignment boundary

The actual supplied [148-page lecture PDF](lecturer_slides.pdf) was extracted locally with `pdftotext -layout`; references below use **one-based PDF page numbers**. This audit rechecked the assignment and feature/architecture pages rather than accepting historical “planned” tables as current status.

**Verified assignment wording, page 74:** investigate several expert-system shells, download/study a shell, build an expert system relevant to the local context, and demonstrate essential ES characteristics. Page 74 does not specify CLIPS, a GUI shell, a minimum rule count, all source families, cloud hosting, numerical certainty factors or both chaining directions. Pages 61–62, 68–70 and 75–86 describe the characteristics/architecture used in this review.

“Demonstrable” means there is an executed software behavior and a reproducible way to show it, not that the lecturer has approved the interpretation or that its interior-design advice is professionally validated.

## Fourteen requested characteristics

| Characteristic | Lecture basis | Actual code/execution evidence | Demonstration status and qualification |
|---|---|---|---|
| 1. Knowledge representation | pp. 75, 84, 90–91 | `clips/templates.clp`, scoped facts, authored productions; 250-test native baseline | Demonstrable in Rule Explorer and actual facts. Single-room/four-role scope; source prose is evidence rather than executable logic. |
| 2. Domain knowledge | pp. 56–58 | Geometry/lighting/material/composition productions, source/branch mappings | Demonstrable, partial coverage: 18 partial and 62 advisory families. 160 remain unimplemented. |
| 3. Problem-solving knowledge | pp. 56, 60, 85–86 | Phase orchestration, CLIPS question priority, gates, ranking and explanation | Demonstrable. Separate control strategy from design heuristics and catalogue records. |
| 4. Genuine inference | pp. 60, 75–76, 84–86 | Native `env.run`, actual matching/activation/firing facts; all 182 productions have executed witnesses | Demonstrable forward chaining. Python proposal assumptions need clearer provenance but winner decisions are CLIPS. Backward chaining is absent and must not be claimed. |
| 5. Conflict sets | pp. 68–70, 76 | Entry agendas plus optional detailed native activation watches | Demonstrable in Expert Explanation and Live Inference Trace. Ordinary entry snapshots are bounded; full detailed capture is explicit. Static graph links are not an actual conflict set. |
| 6. Conflict resolution | pp. 68–70, 85 | Salience/DEPTH, separate C01–C20 interpretations and lexicographic candidate comparison | Demonstrable. Show the three distinct meanings. Essential-width omission and evidence loss still need P0 repair. |
| 7. Dynamic questioning | pp. 61, 70, 78 | CLIPS question-request/next-question, bathroom moisture/slip path, why prompt | Demonstrable in browser. It is forward rule-driven elicitation, not backward chaining. Some questions lack useful consumers. |
| 8. Incomplete information | pp. 61, 68–70, 78, 86 | Explicit unknown/skipped, pending evidence and provisional criteria | Demonstrable; skip does not pass a check. Missing essential-goal criteria remain a defect despite otherwise sound unknown handling. |
| 9. Alternative solutions | pp. 61–62, 68–70, 86 | Complete 2,067-schedule evaluation; up to three parents/signatures; C8 legitimately has none | Demonstrable. Large ties and omitted role permutations weaken quality; do not describe alternatives as professionally optimal. |
| 10. Uncertainty | pp. 62, 68–69, 78, 86 | Ordinal CLIPS assurance, unknown outcomes, evidence coverage | Demonstrable ordinal approach. Page 62 associates assurance with probability; no calibrated numerical probability exists. Lecturer acceptance of the ordinal interpretation remains unverified; never relabel coverage as confidence to satisfy the slide. |
| 11. Heuristic reasoning | p. 62 | Explicit proposed Lab lightness/chroma/hue/role predicates; source/policy/parameter records | Demonstrable with limitations. Correct firing and colour math do not validate human perception/psychology thresholds. |
| 12. Explainability | pp. 62, 68–70, 78, 86 | Actual criteria, rule/source joins, why-question, why-not, native traces | Demonstrable. Generic empty-result page and missing tie/unsupported-goal explanations require improvement. |
| 13. Local relevance | p. 74 | C3 terracotta anchor, tropical-natural/courtyard/exterior reflection rules, actual sun/context questions | Demonstrable locally relevant prototype. No historic exact colours, local-code certification or real supplier availability is asserted. |
| 14. Shell usage | pp. 74, 86 | Installed clipspy 1.0.6/native CLIPS, `docs/SHELL_STUDY.md`, compiled/firing rules and seed | Demonstrable native shell engine integration. Comparison documentation covers CLIPS/Jess/Flex; only CLIPS via clipspy is locally executed. No standalone CLIPS GUI, Jess/Flex installation or lecturer approval claimed. |

## Mandatory deliverables versus useful enhancements

**Explicit assignment deliverables:** shell comparison/study and actual chosen-shell use; local application; live demonstration of essential characteristics. The native engine and current UI provide concrete evidence for those. Existing shell-study documentation is available, but its historical external download/license claims for alternative shells were not revalidated in this audit. There is no need to install another shell to increase the count.

**Feature demonstrations inferred from the lecture content:** dynamic questions, incomplete information, alternatives, uncertainty, actual conflict-set/resolution behavior, heuristics and explanations. These are the appropriate acceptance demonstrations, with defects/limitations disclosed. The lecture's probability examples do not justify invented numeric confidence. Record any later lecturer clarification about assurance format or preferred shell presentation as an actual decision.

**Optional enhancements:** backward chaining, full KADS modeling, professional photometric simulation, all 346 source records executable, more graphs, multi-room architecture, cloud services, neural models and animated rendering. None is a substitute for repairing the confirmed correctness gaps. A maintainable forward-chaining system is a valid architecture to demonstrate unless the lecturer separately adds a requirement.

## What exists in code but is difficult to demonstrate through the normal interface

- `tone_goal`, many material attributes and numeric lighting fields are available through optional editing, but the default dynamic sequence does not naturally lead to every useful rule. Prepare a clearly labelled fictional saved brief for an applicable branch; do not pretend it was asked automatically.
- Native witnesses fire every production, but most real consultations exercise a subset. A coverage count is not a live explanation of a specific decision.
- Detailed activation/fact history is captured only on request; ordinary phase snapshots are bounded. Use the “Current consultation” trace explicitly. “Recorded demonstration” is a stored example and must remain labelled as such.
- A zero-choice case has useful native conflict facts, but the recommendation page's generic early return hides them. Navigate to Expert Explanation during the current demonstration; A09 should make the primary flow direct.
- Generic anchor copying exists for timber/stone/terracotta, but full material compatibility and source-specific workflows do not. Do not claim those families implemented just because the colour remains unchanged.
- Shape/dimensions, shading, CRI, measured LRV and life-cycle cost can be entered, but have no downstream reasoning consumer in the current implementation. Do not use them as evidence of geometric, rendering, reflectance or cost optimization.
- Review save/restore is present, but an unrelated answer edit clears reviews and interactive CLI resume with reviews crashes. Disclose these as audited defects until fixed; do not script around them and claim revision safety.

## Suggested final presentation, with evidence

1. **Architecture and source distinction:** show one source branch, its explicitly mapped CLIPS production and scope/uncertainty contract. Display honest family/branch counts. Explain that the catalogue is data, not inferred expertise.
2. **Expert-led interview:** begin with a bathroom; show CLIPS asking moisture/slip, the why prompt, pending evidence and skip/back. No measurements or safety pass should be fabricated for the demonstration.
3. **Actual inference:** show a small phase agenda with multiple activations, salience and the chosen firing. Switch to a current native trace to demonstrate facts → rule → criterion → tally → choice. Do not call a static graph a firing trace.
4. **Alternatives and local relevance:** use the fictional tropical/terracotta brief, show retained floor and courtyard advice, compare two actual selected schedules and their limitations. Explain what was not checked.
5. **Conflict and uncertainty:** demonstrate known unsuitable slip rejecting candidates, then the opposing essential height goal with no result. Show that aesthetic satisfaction cannot rescue the failure. Do not record synthetic evidence as a real professional review.
6. **Explainability and evidence:** open why/why-not/source/policy views, distinguish evidence coverage from assurance, show a local export. Finish with the two P0 audit defects, improvement priorities and unimplemented families rather than a full-professional-system claim.

Use ordinary cached pages for presentation responsiveness and capture detailed traces deliberately before discussing them. A prerecorded trace is an honest fallback only when labelled. The fresh browser audit verifies all eight visualizer tabs and playback, but it does not make every design conclusion correct.

## Compliance conclusion

**Verified:** the prototype provides substantial demonstrable evidence for the lecture's essential expert-system characteristics and chosen-shell use. **Qualified:** numerical assurance interpretation and lecturer acceptance remain unconfirmed; rule/source coverage and recommendation quality are partial. **Required engineering action before stronger reliability claims:** fix evidence persistence and unrepresented essential objectives, improve role/task/material decisions, and validate them independently. No grade, professional validation or regulatory compliance is claimed.
