# User manual

Start the application with `.venv/bin/python -m streamlit run app.py`. If the default port is occupied, append `--server.port 8517`. Open the local URL printed in the terminal.

1. Select **Start New Consultation**. The expert system chooses the next question based on your current answers. Bathroom use, for example, requests wet-floor evidence before decorative preferences.
2. Choose an answer and **Save and continue**. Widgets never preselect an unanswered real value. Use **Keep unknown** when you do not know, or **Skip this question** when you prefer not to answer. Both remain unresolved and are not repeatedly asked.
3. Use **Back** to undo the last answer. In **Revise or add a detail**, select any field and **Edit selected field** to revise it or add an optional measurement. Recommendations are recomputed in a fresh CLIPS environment.
4. For retained colours, record only surfaces actually staying. HEX values are approximate digital references. Skip other surfaces; never enter a made-up reading. Verified product status and measured LRV need the appropriate provenance and an evidence reference.
5. Open **Colour Recommendations** once room use and at least one design objective are known. Up to three different parent palettes appear. Provisional concepts need outstanding checks; rejected candidates never appear as recommendations. A blank result may mean insufficient brief or conflicting essential requirements.
6. Inspect **Room Visualization** to compare alternatives, export an SVG, or calculate a digital CIEDE2000 difference between swatches. The preview is conceptual. It does not simulate light, gloss, material texture or physical accessibility.
7. In **Expert Explanation**, inspect decisions, conflicts, why a candidate was rejected, missing facts, actual rule activations and source references. In **Record physical sample evidence**, select the exact candidate and scene, record the observed result and provide an actual sample/reviewer/date/lighting reference. Saving a changed answer or undoing an answer clears reviews so they cannot approve a revised context. Export the full JSON or HTML evidence report locally.
8. **Knowledge Explorer** contains source books, family/branch records, coverage status, productions, conflict policies, all 348 palettes, all 26 source mood profiles and three regional profiles. Presence in this explorer does not mean a source rule is executable.
9. **Save consultation** downloads current answers, candidate/scene sample records and the consultation ID. Legacy answer-only files also remain readable. **Open or reset a consultation → Restore consultation** validates that JSON before replacing current answers. **Reset consultation** clears current answers and history.

## Interpretation

- Eligible means the implemented criteria have passed based on supplied evidence. It is not professional certification. Candidate-specific sample checks remain pending unless an explicit assessment and reference is recorded for each required scene. Other mandatory unknowns can still keep a candidate provisional.
- Provisional means a mandatory check is unknown. Rejected means a known essential failure. Optional preference scores cannot override either gate.
- Evidence coverage counts resolved criteria, including known failures. It does not mean probability of correctness. Assurance and suitability are separate.
- Never change a safety answer merely to obtain a palette. Revise only client-changeable goals, exclusion scope or retention decisions when appropriate; obtain actual product and professional evidence for safety questions.
- All 26 mood records are browsable, but automated mood comparison currently supports serene, earthy, mellow, dramatic and energetic (plus no mood preference). Generic associations never override explicit essential exclusions.

## Terminal workflow

`.venv/bin/python cli.py --interactive` runs the same contextual questioning. Enter `?` for why, `/skip`, `/back` or `/done`. For saved UI answers use `--answers consultation-answers.json`. Add `--report report.json --trace trace.txt` for actual inference exports. No example measurement is silently inserted.

The application stores no server-side user account or remote consultation. Saved downloads and reports can contain your inputs and evidence references; keep them in the location you choose.

## Redesigned studio controls

The eight stage chips organize the interview visually; CLIPS still chooses the order. Room, lighting, material, mood and theme cards select a draft answer; **Save and continue** commits it. All enum options remain available in the accessible selector. Shape is optional brief information, not a geometric inference model. Progress counts recorded answers and currently relevant questions, so the denominator can change. Essential input gaps come from CLIPS facts, including pending/skipped evidence.

Evidence questions distinguish documented findings, professional assessment pending, unknown, not applicable and a reported failure. Documented findings require measured/manufacturer provenance and a reference. The application cannot authenticate documents. Not applicable never waives an applicable mandatory rule.

In Room Visualization choose one of five templates and a surface to highlight/inspect. **Explore a colour change** locks known retained surfaces; **Evaluate this exploration with CLIPS** checks the changed schedule separately, with fresh sample requirements. Export its result to keep it. It does not replace the original shortlist or persist as an adopted specification.

The knowledge library supports search, category/coverage/module filters and paginated palettes. Explanation tabs distinguish the design reasoning, candidate outcomes and native CLIPS execution. Downloads include the complete trace; the on-screen phase-entry agenda and firing lists are bounded previews.

## Knowledge completion inputs — 3 December 2026

The existing Room Analysis interview and optional answer editor now include wall tone (bright/dark/pale/deep), wall/accent relationship (monochromatic/analogous/complementary/free), and a shared valuable/optional composition priority. These are digital comparison preferences. Leave the priority unknown to avoid giving an unresolved preference a satisfied vote. Grounded spatial balance now compares ceiling, wall and floor lightness, while retained colours stay fixed.

For low daylight, answer obstruction and window-layout questions when known. Courtyard/exterior reflections and fixed/changing task locations produce contextual guidance. These observations do not calculate actual illuminance or spectral colour changes. Wall sheen is separate from floor gloss. Sun-exposed textiles can trigger a lightfastness evidence question.

Reported visual difficulty and high floor traffic can trigger documented suitability checks. Humid timber now triggers floor-assembly moisture review even outside a bathroom. Use pending/unknown when no documentation is available; the app requests a reference for a verified-suitable claim. A reported failure can exclude every palette for the current specification because changing colours does not replace the failed finish or resolve a visual safety problem. Revise the actual specification and evidence when appropriate. No document is automatically authenticated.

See [KNOWLEDGE_IMPLEMENTATION_REPORT.md](KNOWLEDGE_IMPLEMENTATION_REPORT.md) for exact scope and tested examples. The earlier sections describe the preserved application workflow.

