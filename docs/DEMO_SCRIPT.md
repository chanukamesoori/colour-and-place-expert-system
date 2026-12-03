# Lecturer demonstration guide

Run `.venv/bin/python -m streamlit run app.py` and `.venv/bin/python scripts/run_demo.py` before presenting. The script writes actual results to `artifacts/demo-results.json`. Its briefs are fictional design inputs; no measured values, product approvals or expert signatures are invented.

## 1. Show the classical expert system (2 minutes)

Open Dashboard. Explain the three distinct parts: knowledge files and explicit productions; the native CLIPS inference engine; Streamlit/CLI interfaces. Show one production in Knowledge Explorer and its actual source/policy link. Do not describe all 346 source records as implemented. Show the coverage register.

## 2. Let CLIPS lead the consultation (3 minutes)

Start Consultation; select bathroom. Before mood or style, CLIPS requests wet-floor suitability. Expand **Why is the system asking?** and show the actual question-request rule and C17 mapping. Skip a question and show it is not repeated or treated as a pass. Use Back and then revise the room to living room; explain fresh environment reconstruction.

## 3. Demonstrate local context and alternatives (3 minutes)

Use the optional-field editor to record theme `tropical_courtyard`, courtyard visible `yes`, retained material `timber`, and a retained floor's digital reference. State explicitly that any demonstration HEX is a fictional screen reference, not a measured sample. Record moderate daylight and earthy mood with valuable priority.

Open Colour Recommendations and Room Visualization. Show retained floor colour unchanged across alternatives, parent palette IDs, adapted/generated labels and actual HEX schedules. Explain that the schematic is not a lighting simulation. All pending product/sample checks stay visible.

The reproducible `courtyard` demo in `scripts/run_demo.py` supplies these fictional inputs and writes actual chosen IDs and status counts. Read those outputs instead of promising particular IDs from an unexecuted example.

## 4. Separate two kinds of conflict (3 minutes)

For a dim office, record computer work, luxury theme, low daylight, reflected glare, higher spatial goal and valuable priority. Show the actual light-base and ceiling criteria, historical LRV references and retained luxury guidance.

In **CLIPS agenda & trace**, find phase `infer`. Show that multiple rules are initially applicable and their saliences differ. The actual trace shows the higher-priority activation firing first. Explain that agenda scheduling differs from resolving design requirements and ranking palette candidates.

Then show the fictional wet-floor-failure demo, or record bathroom and unsuitable slip evidence. All candidate schedules using that known unsuitable product are rejected even when styling fits. Unknown slip instead yields provisional concepts. Safety is never waived by preference scores.

## 5. Explain and revise (2 minutes)

In Why not, select a rejected candidate and inspect its actual criterion, surface, rule and source references. Show Physical sample records and explain that an actual assessment requires the exact candidate, scene and evidence reference. Leave it empty unless actual evidence exists. Changing the brief invalidates old sample records. In a different consultation, change daylight from low to high and show obsolete low-daylight advice disappears. Demonstrate that unknown optional criteria add no satisfaction and coverage is not confidence.

## 6. Evidence and honest limits (2 minutes)

Show `artifacts/final-tests.xml`, `artifacts/production-coverage.json`, the test report and actual browser screenshots. Distinguish tests of implementation from validation by a domain professional. Show the shell comparison and blank review form. Ask the lecturer whether ordinal assurance meets the expected certainty presentation and whether native CLIPS via clipspy meets their shell demonstration preference. No lecturer approval is presumed.

## If the browser is unavailable

Use `.venv/bin/python cli.py --interactive` and the deterministic demo script. The CLI uses the same CLIPS engine. Present actual trace files and test results; do not invent screenshots or claim an unexecuted browser test.
