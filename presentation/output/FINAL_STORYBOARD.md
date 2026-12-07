# Final storyboard — Colour & Place

Original narration retained at its supplied speed. Edit duration: 4:29.13. Scene boundaries use local word timestamps aligned to the exact user-supplied script. Timing is automated and approximate; no human listening/word-level verification is claimed.

All application footage is genuine Chromium screen capture. Fictional briefs demonstrate software behaviour; no physical measurements or professional approval are fabricated.

| Time | Visual / source asset | Narration alignment | Transition / callout |
|---|---|---|---|
| 00:00.00–00:19.40 | `slides/01_title.png` | Hello everyone. This is Colour and Place, a classical Expert System developed to assist interior designers in selecting suitable colour combinations for architectural spaces. The system is designed with particular attention to Sri Lankan interiors, tropical conditions, and practical design requirements. | Short ivory fade.  |
| 00:19.40–00:36.20 | `slides/02_problem.png` | Choosing interior colours involves much more than personal preference. Designers must consider natural and artificial lighting, room dimensions, ceiling height, existing materials, furniture, room function, and the atmosphere expected by the client. | Short ivory fade.  |
| 00:36.20–00:50.30 | `slides/03_conflict_problem.png` | These factors can conflict with one another. For example, a client may prefer dark luxury colours in a small room with limited daylight. A simple colour-matching application cannot adequately reason about all these requirements. | Short ivory fade.  |
| 00:50.30–01:04.80 | `slides/04_expert_system.png` | This is why we selected an Expert System approach. Our application uses expert knowledge, production rules, and an inference engine to analyze design conditions, resolve conflicts, and recommend alternative solutions. | Short ivory fade.  |
| 01:04.80–01:16.50 | `slides/05_clips.png` | We selected CLIPS as our Expert System shell because it supports knowledge representation, forward chaining, rule-based reasoning, agenda management, and conflict resolution. | Short ivory fade.  |
| 01:16.50–01:26.10 | `slides/06_architecture.png` | The application consists of three main components: a Streamlit user interface, a Python application layer, and the CLIPS inference engine. | Short ivory fade.  |
| 01:26.10–01:34.20 | `slides/07_knowledge.png` | The knowledge base was developed using twelve architectural, colour theory, lighting, and material reference sources. | Short ivory fade.  |
| 01:34.20–01:44.50 | `recordings/source_provenance_final.mp4` | It includes knowledge about colour harmony, spatial perception, materials, lighting, accessibility, and Sri Lankan architectural characteristics. | Clean cut. TRACEABLE KNOWLEDGE  |  Sources remain evidence; coverage is partial |
| 01:44.50–01:48.00 | `recordings/dashboard.mp4` | Now, let's demonstrate the application. The consultation begins by identifying the room type and relevant design requirements. | Short ivory fade. ACTUAL APPLICATION  |  Local Streamlit + native CLIPS |
| 01:48.00–02:01.00 | `recordings/consultation.mp4` | The consultation begins by identifying the room type and relevant design requirements. Unlike a fixed questionnaire, the Expert System dynamically selects questions based on the available information and its reasoning requirements. | Clean cut. DYNAMIC QUESTIONING  |  The next question follows the current facts |
| 02:01.00–02:11.00 | `recordings/consultation.mp4` | For this demonstration, we are designing a living room with limited natural daylight, existing timber finishes, and a preference for a relaxing tropical atmosphere. | Clean cut. LIVING ROOM  |  Limited daylight · serene atmosphere · tropical natural |
| 02:11.00–02:18.00 | `slides/11_chain.png` | As information is provided, CLIPS evaluates the relevant facts and activates applicable production rules. | Short ivory fade.  |
| 02:18.00–02:24.30 | `recordings/unknown_information.mp4` | When information is missing, the system can ask additional questions or explicitly retain uncertainty. | Clean cut. INCOMPLETE INFORMATION  |  Skip now; revise the answer later |
| 02:24.30–02:31.00 | `recordings/recommendations.mp4` | The system then generates alternative colour arrangements and evaluates them against the client's requirements. | Clean cut. ALTERNATIVE SOLUTIONS  |  Three actual CLIPS selections · provisional |
| 02:31.00–02:39.00 | `recordings/palette_comparison_final.mp4` | Here, we can compare recommended palettes, inspect their colour combinations, and view conceptual room visualizations. | Clean cut. COLOUR COMPOSITION + SURFACE ASSIGNMENT  |  Conceptual SVG previews |
| 02:39.00–02:42.00 | `slides/09_palettes.png` | These recommendations are not selected randomly. | Short ivory fade.  |
| 02:42.00–02:53.00 | `slides/10_gates.png` | The inference engine considers relevant design requirements, evaluates competing alternatives, and prevents essential constraints from being overridden by aesthetic preferences. | Short ivory fade.  |
| 02:53.00–02:57.00 | `recordings/conflict_resolution.mp4` | One important characteristic is conflict resolution. | Clean cut. ESSENTIAL CONFLICT DEMO  |  Opposite essential spatial goals → no selection |
| 02:57.00–03:08.50 | `recordings/dark_lighting_tradeoff.mp4` | For example, when a desired dark palette conflicts with a room's lighting or spatial objectives, the system can evaluate alternative arrangements while preserving important client requirements. | Clean cut. LIGHTING + DRAMA  |  Fictional brief · compare alternatives; verify samples |
| 03:08.50–03:16.00 | `recordings/expert_explanation.mp4` | Another characteristic is explainability. The system provides reasons for its recommendations, identifies applicable rules, and distinguishes supported conclusions from information requiring further verification. | Short ivory fade. EXPLANATION FACILITY  |  Reasons, unresolved evidence and source links |
| 03:16.00–03:22.30 | `slides/12_trace_terms.png` | The system provides reasons for its recommendations, identifies applicable rules, and distinguishes supported conclusions from information requiring further verification. | Clean cut.  |
| 03:22.30–03:27.00 | `recordings/inference_trace.mp4` | We can also inspect the reasoning trace to observe how facts lead to intermediate conclusions, candidate evaluations, and final recommendations. | Clean cut. NATIVE CLIPS TRACE  |  Phase agenda and actual fired productions |
| 03:27.00–03:32.00 | `recordings/live_trace.mp4` | We can also inspect the reasoning trace to observe how facts lead to intermediate conclusions, candidate evaluations, and final recommendations. | Clean cut. OBSERVED INFERENCE  |  Current-consultation fact and firing evidence |
| 03:32.00–03:36.00 | `recordings/knowledge_network.mp4` | The Knowledge Base Visualizer provides another important feature. | Short ivory fade. KNOWLEDGE BASE VISUALIZER  |  Sources, rules and explicit coverage |
| 03:36.00–03:41.00 | `recordings/knowledge_focus_final.mp4` | It displays the relationships between knowledge sources, rule families, executable production rules, and derived conclusions. | Clean cut. RULE NEIGHBOURHOOD  |  Focused inspection of real knowledge relationships |
| 03:41.00–03:45.00 | `recordings/rule_details.mp4` | It displays the relationships between knowledge sources, rule families, executable production rules, and derived conclusions. This helps demonstrate the separation between domain knowledge and problem-solving knowledge. | Clean cut. EXECUTABLE PRODUCTION  |  Actual IF conditions and THEN conclusion |
| 03:45.00–03:50.00 | `slides/13_graphs.png` | This helps demonstrate the separation between domain knowledge and problem-solving knowledge. | Clean cut.  |
| 03:50.00–04:02.00 | `slides/14_tests.png` | The system was tested using automated regression tests and thirty-four original acceptance scenarios. Its CLIPS inference rules were also exercised through native execution tests. | Short ivory fade.  |
| 04:02.00–04:10.00 | `slides/14_tests.png` | These tests verify software behaviour, although professional validation of aesthetic recommendations remains a separate requirement. | Clean cut.  |
| 04:10.00–04:29.13 | `slides/15_end.png` | In conclusion, Colour and Place demonstrates how a classical Expert System can support interior design decisions through specialized knowledge, forward chaining, dynamic questioning, conflict resolution, alternative solutions, and explainable recommendations. Thank you. | Short ivory fade.  |

## Editorial and academic choices

- Introduction uses original architectural linework and moving palette swatches. No student identity was inferred.
- Conceptual room illustration comes from the actual application and is labelled; no physical relighting or predictive simulation is claimed.
- CLIPS selects questions, derives requirements/strategies, evaluates and ranks. Python orchestrates and calculates; Streamlit presents.
- Actual selected alternatives are Wada 003, 007 and 008, all provisional. No known physical checks were invented to obtain eligibility.
- The low-daylight chain uses recorded native events 26, 27 and 28. Candidate evaluation continues in the evaluate phase.
- The additional contradictory-goal case has no selected concept. It is explicitly distinguished from the soft low-light/luxury trade-off.
- Potential dependency edges differ from observed fact-version links. Source records and family counts do not imply complete executable coverage.
- Fresh software verification: 278 tests, 34 original scenarios, 219 native application productions. Coverage: 30 partial / 52 advisory-only / 158 unimplemented / zero fully implemented families.
- No reference video was supplied at the requested path; unrelated downloaded videos were not used.
- The final version includes the exact narration, no added music, and a clean version without burned-in captions.
- Browser waiting time is trimmed. Selected capture segments are retimed for pacing; original timestamped captures remain available.
