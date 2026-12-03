# Shell study and actual installation evidence

Development research checked 2026-12-02. These links are documentation references; the application makes no runtime web calls.

| Shell | Representation / integration | Evaluation for this project | Actual local evidence |
|---|---|---|---|
| CLIPS | Native production rules, facts and agenda; documented by its maintainers | Fits explicit forward inference, salience demonstrations and an offline Python adapter | clipspy 1.0.6 installed in Python 3.11.18 project venv. All application productions compile and fire in tests; original seed compiles separately. No standalone CLIPS GUI installation claimed. |
| Jess | Java expert-system shell and scripting language, with Java integration | Credible comparison where a JVM is wanted; would add a second runtime here | Documentation studied; not downloaded, installed or executed. The accessible Jess 6.1 manual is historical, not proof of current licensing/availability. |
| Flex | LPA expert-system toolkit combined with Prolog; vendor describes a frame-based shell | Useful shell comparison, but a separate Prolog environment is unnecessary for the chosen stack | Vendor pages studied; not installed or executed. No licence or acquisition terms verified. |

Primary documentation: [CLIPS maintainers](https://clipsrules.net/) and [advanced programming guide](https://clipsrules.net/apg631.pdf); [Jess author's manual, hosted by NTU](https://www.csie.ntu.edu.tw/~sylee/courses/jess/docs/intro.html); [LPA Flex toolkit](https://www.lpai.uk/flx.htm) and [expert-system development](https://www.lpai.uk/pro_exp.htm).

The project uses the native CLIPS engine via clipspy, not a Python imitation of rule matching. Tests inspect real `env.activations()`, capture `watch rules`, exercise conflict priorities and validate produced facts. `requirements.txt` records exact installed versions. `.venv/bin/python -m pip check` reported no broken requirements.

The initial unprivileged dependency download failed because the workspace sandbox could not resolve PyPI; installation succeeded through a reviewed download action into `.venv`. No system packages or security controls were changed. Ask the lecturer whether embedding CLIPS through clipspy satisfies their preferred demonstration format; no lecturer approval is claimed.

Colour arithmetic reference used for regression fixtures: Sharma, Wu and Dalal's CIEDE2000 implementation notes and supplementary test data, listed on [the author's publication page](https://hajim.rochester.edu/ece/sites/gsharma/papers/). The test suite includes five published comparison pairs and endpoint/symmetry checks, not a claim of physical colour validation.
