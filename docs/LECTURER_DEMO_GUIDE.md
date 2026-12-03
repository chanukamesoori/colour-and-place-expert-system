# Colour & Place: eight-minute lecturer demonstration

Use the local app and the actual [compliance audit](LECTURER_COMPLIANCE_AUDIT.md). The briefs below are fictional design demonstrations. No measured values, material certification or professional sample approvals are supplied. The prototype uses forward chaining only; ordinal assurance is not probability.

## Preparation

```bash
.venv/bin/python -m streamlit run app.py --server.port 8517
# In another terminal, to reproduce the three briefs/results and local save files:
.venv/bin/python scripts/run_demo.py
```

Open `http://127.0.0.1:8517`. Keep `artifacts/demo-results.json`, the compliance audit and the final test report available. Demo save files are `artifacts/demo-courtyard-consultation.json`, `demo-dim-office-consultation.json`, and `demo-wet-floor-failure-consultation.json`. These contain only fictional brief inputs and no sample approvals. Regeneration changes their consultation IDs, not the expected design outcomes.

## Timed demonstration

| Time | Action | Explain and verify |
|---|---|---|
| 0:00–0:45 | Show Dashboard and **Start New Consultation**. | Local problem: selecting room colours around strong/uneven daylight, retained timber/clay and client goals while keeping material evidence separate. A finite, explicit rule system suits explainable constraints and alternatives. No model or runtime cloud call. |
| 0:45–1:35 | Choose **Bathroom** card, then **Save and continue**. | CLIPS prioritizes moisture assembly suitability, then slip suitability, before aesthetic questions. Open **Why is the system asking?** for the actual question rule and policy/source mapping. Cards are drafts until submitted. |
| 1:35–2:05 | For assembly choose **Professional assessment pending**, save; skip the slip question. Inspect the essential-input gaps and room brief. | Pending and skipped are unresolved. They suppress repeated questions without becoming suitable or false. No document or test result has been invented. **Back** reverses the last answer. |
| 2:05–2:50 | In the sidebar's **Open or reset a consultation**, upload `demo-courtyard-consultation.json` and **Restore consultation**. Show **Knowledge Explorer → Source books**, then **Rule families & coverage**. | Original acquisition records preserve book/page conventions. There are 346 records in 240 families; no full-family completion claim. Show partial/advisory/deferred distinctions. `material-led-theme` is policy-based, so do not invent a source citation for it. |
| 2:50–3:35 | Open **Colour Recommendations**. Expand **Why this palette?**, **Finish, materials and lighting**, and **What still needs verification?** | Three alternatives use the fixed timber floor. All are provisional because evidence remains missing. Show actual satisfied criteria, missing checks, parent IDs and source/policy traces. A percentage, when opened under evidence, measures known criteria, not suitability or probability. |
| 3:35–4:15 | Click **View this room**. Compare two alternatives and select Bedroom/Kitchen/Bathroom templates. Inspect floor HEX. | Preview template changes do not change the recorded room type or CLIPS recommendations. All walls share one wall role; furniture/door use the accent. These are conceptual SVGs, not a physical lighting model. A retained floor remains locked in the exploration editor. |
| 4:15–5:20 | Open **Expert Explanation → CLIPS agenda & trace**. Choose `infer`; inspect a firing. | Show real phase-entry activations with salience, actual firing order, production text, referenced initial facts and trace download. Only the first 100 entry activations are displayed; later matches/facts are not reconstructed. Native agenda selection is separate from palette ranking. |
| 5:20–6:10 | In Room Analysis, use **Revise or add a detail** to set `spatial_goal` to **Both higher and lower**, then `spatial_priority` to **Essential**. | Rebuilding the CLIPS environment retracts obsolete advice. Under Explanation's `infer` phase, `opposite-goals` has salience 100 and fires ahead of lower-salience guidance. Both essential objectives cannot be satisfied; no palette is selected. Change to **A higher ceiling** and **Valuable** to restore alternatives. This is goal conflict resolution, not the agenda strategy. |
| 6:10–6:55 | Restore `demo-wet-floor-failure-consultation.json`; inspect Recommendations and **Why not the others?**. | Known unsuitable wet-slip evidence rejects all 2,067 arrangements. No colour fit can compensate. Gloss by itself would not prove failure or success. A new product assessment/assembly is needed, not a fabricated “verified” selection. |
| 6:55–7:40 | Restore the courtyard brief. Show explanation summary, export JSON, save consultation, and knowledge coverage. | Separate recorded facts, matched rules, fired rules, candidate conclusions, rejections and selected alternatives. Show ordinal assurance and actual source references. Raw exports permit inspection beyond the UI. |
| 7:40–8:00 | Show compliance audit and final test report. | Demonstrated features have behavioural evidence. Backward chaining, calibrated probabilities, broader product catalogues, complete source implementation and professional review remain absent or pending. |

For a five-minute version, omit template cycling and use the wet-floor brief as the goal-conflict example. For ten minutes, evaluate a custom wall colour under **Explore a colour change**, inspect the separate CLIPS outcome/export, and show the physical sample form without submitting invented evidence.

## Reproducible briefs and observed results

The executed `scripts/run_demo.py` writes actual outputs into `artifacts/demo-results.json` and `demo-output.txt`.

| Brief | Exact inputs | Observed outcome |
|---|---|---|
| Courtyard | `room_type=living_room`, `theme=tropical_courtyard`, `daylight_level=moderate`, `mood=earthy`, `mood_priority=valuable`, `courtyard_visible=yes`, `retained_material=timber`, `retained_floor=#604A34` | Three provisional choices: `B03-P003-V1-0008`, `B03-P004-V2-0014`, `B03-P005-V1-0016`; next question `activity`. All 2,067 arrangements provisional, not certified. |
| Dim office | `room_type=office`, `activity=computer_work`, `theme=luxury`, `daylight_level=low`, `glare=reflected`, `spatial_goal=higher`, `spatial_priority=valuable` | Three provisional choices: `B03-P003-V1-0009`, `B03-P007-V1-0025`, `B03-P008-V2-0031`; lighting, glare and luxury guidance fire together. |
| Wet-floor failure | `room_type=bathroom`, `theme=tropical_natural`, `moisture_exposure=wet`, `slip_suitability=unsuitable` | No choice; 2,067 rejected. Missing assembly evidence remains visible and cannot cancel the known slip failure. |

The ten requested realistic consultation cases are additionally executed in `tests/test_realistic_consultations.py`. In the restful-bedroom case, “warm daylight” remains an observation: strong daylight/direct sun are used without fabricating a measured daylight CCT. Synthetic verification references appear only in isolated automated tests, never these demonstrations.

## Useful answers during questions

- **Why CLIPS?** Native explicit production matching, agenda/salience, fact assertions and forward inference. Python imports data, computes colour arithmetic, orchestrates phases and presents results. See SHELL_STUDY.md.
- **Are all sources implemented?** No: 7 partial families, 49 advisory, 184 unimplemented; 59 linked branches and 287 deferred. 151 productions include engineering/control rules, not just source knowledge.
- **Is this backward chaining?** No. Questions are conclusions of forward rules over missing input facts.
- **How is safety handled?** Known essential failures reject; unknown essential evidence yields provisional; valuable/optional satisfaction ranks only survivors.
- **Does a reference prove compliance?** No. It records provenance supplied by a user. Document authentication and professional validation are outside the prototype.
- **What happens after an edit?** Fresh CLIPS reasoning; physical sample records are invalidated when the brief changes. A visual experiment is evaluated separately, with no inherited sample approvals or automatic shortlist replacement.
