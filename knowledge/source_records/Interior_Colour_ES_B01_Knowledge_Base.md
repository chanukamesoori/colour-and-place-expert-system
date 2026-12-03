# Interior Colour Selection Expert System — Source B01
## Source and status
Gerhard Meerwein, Bettina Rodeck and Frank H. Mahnke, *Color – Communication in Architectural Space*, Birkhäuser, 2007, first English edition, ISBN 978-3-7643-7596-6. Uploaded PDF: 152 pages. Page references below are printed book pages (matching PDF page positions in the cited sections).
This is a working knowledge-acquisition record, not an expert-validated or exhaustive transcription. All rules are paraphrased and operationalized; conditional formulations and priorities are proposed implementation decisions. Historical recommendations are not current compliance standards. Do not assign invented certainty probabilities.
## Core facts and variables
- Occupant: individual/group, age range, visual needs, preferred/disliked colours, personal and cultural associations, exposure duration, activity, desired mood, shared needs.
- Geometry: length, width, height, proportions, perceived spatial issue, desired correction, location of surface, shape complexity, surface area, figure/ground relationship.
- Lighting: daylight availability/direction/variation, artificial illuminant, CCT (K), Ra/CRI, illuminance (lux), luminance (cd/m²), glare, shadows, controls, actual sample observation.
- Colour: hue, nuance, lightness, chroma/saturation, relative warmth, contrast, proportion, dominant/subdominant/accent, perceived weight and distance.
- Materials: substrate, existing colour, texture, absorbency, finish/gloss, measured reflectance, natural character, safety, fixed/changeable.
- Function: residential, classroom, staffroom, office, workstation, sports, spa, restaurant, healthcare, residential care, circulation; visual task and orientation needs.
- Context: temperature, humidity, noise, stress, outside conditions, cultural/brand character, budget and constraints (budget is a project extension).
- Outputs: surface-specific recommendations, alternative palettes, warnings, source pages, conflict trace, unanswered questions, sample-testing plan.
## Candidate rule registry
| ID | Module | IF | THEN | Source pages | Type |
|---|---|---|---|---|---|
| B01-R001 | People | Client associations or preferences conflict with a generic hue association | Prioritize elicited preferences and review alternatives | 19–21, 28–29 | Contextual |
| B01-R002 | People | Cultural symbolism matters | Ask users about locally meaningful or unacceptable colours | 21, 28 | Contextual |
| B01-R003 | People | Users occupy a shared home | Identify common preferences and allow personal zones | 145–146 | Contextual |
| B01-R004 | People | Public building serves diverse users | Analyse shared user requirements rather than designer taste | 70–71 | Method |
| B01-R005 | People | Long exposure to a colour scheme | Prefer subtle stimulation over intense large-area colour | 21, 72–73 | Heuristic |
| B01-R006 | People | Colour claimed to produce lasting medical effect | Do not make physiological treatment claims | 24 | Constraint |
| B01-R007 | Stimulation | Large intense colours plus chaotic patterns | Reduce pattern complexity or saturation | 22–23, 71 | Heuristic |
| B01-R008 | Stimulation | Monotone achromatic scheme with low visual variety | Introduce controlled variation or texture | 23, 71–72 | Heuristic |
| B01-R009 | Stimulation | Large surface or varied architectural form | Use more restrained colour treatment | 72 | Heuristic |
| B01-R010 | Stimulation | Short-duration space and desire for strong stimulation | Consider stronger contrasts subject to visual comfort | 73 | Heuristic |
| B01-R011 | Palette | Selecting predominant surface colour | Choose a dominant colour that establishes atmosphere without excessive stimulation | 72 | Heuristic |
| B01-R012 | Palette | Dominant colour chosen | Choose harmonious contrasting secondary colour | 72 | Heuristic |
| B01-R013 | Palette | Highly saturated accent proposed | Keep its area small | 72 | Heuristic |
| B01-R014 | Palette | Important feature needs attention | Use distinct accent contrast | 72, 75 | Heuristic |
| B01-R015 | Palette | Same hues in different surface proportions | Reassess atmosphere rather than treating palettes as equivalent | 72 | Method |
| B01-R016 | Palette | Insufficient spatial legibility | Introduce controlled hue, saturation or brightness contrast | 72, 75 | Heuristic |
| B01-R017 | Geometry | Low ceiling and desired higher appearance | Prefer ceiling lighter than adjacent walls | 68, 73 | Heuristic |
| B01-R018 | Geometry | Ceiling should appear lower | Consider a darker ceiling relative to walls | 67, 73 | Heuristic |
| B01-R019 | Geometry | Room should appear wider | Consider pale cool side walls; assess all surfaces together | 67–68 | Heuristic |
| B01-R020 | Geometry | Room should appear narrower | Consider warmer advancing side walls | 67–68 | Heuristic |
| B01-R021 | Geometry | End wall should appear closer | Consider warm bright advancing colour on end wall | 67–68 | Heuristic |
| B01-R022 | Geometry | End wall should appear farther away | Consider light cool receding colour | 67–68 | Heuristic |
| B01-R023 | Geometry | General residential scheme seeks grounded natural brightness order | Consider ceiling lighter than walls and floor darker than walls | 73 | Heuristic |
| B01-R024 | Geometry | Floor lighter than walls and grounded impression desired | Reconsider floor brightness and material | 73 | Heuristic |
| B01-R025 | Geometry | Perceived visual weight should be reduced | Consider higher relative lightness; compare surrounding surfaces | 68 | Heuristic |
| B01-R026 | Geometry | Wall intended to feel close or enclosing | Consider warm nuances | 73 | Heuristic |
| B01-R027 | Geometry | Wall intended to feel distant | Consider cool nuances | 73 | Heuristic |
| B01-R028 | Lighting | Artificial lighting selected | Record CCT and colour rendering separately | 43–44 | Method |
| B01-R029 | Lighting | Colour or material proposed | Test physical samples under intended illumination | 43 | Method |
| B01-R030 | Lighting | Direct glare present | Review luminaire position and glare protection | 46–47 | Constraint |
| B01-R031 | Lighting | Reflected glare from shiny finish | Consider lower-gloss finish and revise light positioning | 46–47 | Heuristic |
| B01-R032 | Lighting | Daylight glare present | Consider adjustable shading | 47 | Heuristic |
| B01-R033 | Lighting | Extreme light-dark contrast within direct field of vision | Reduce excessive luminance differences | 47, 71 | Heuristic |
| B01-R034 | Lighting | Older users need visual comfort | Assess adequate illumination, glare and contrast | 71, 132 | Heuristic |
| B01-R035 | Materials | Surface substrate or texture changes | Reassess same colour on the actual substrate and finish | 50, 55 | Method |
| B01-R036 | Materials | Natural material texture is valued | Consider finish that preserves its visible character | 75 | Heuristic |
| B01-R037 | Materials | Material and palette contribute competing impressions | Assess material and colour as a combined visual and sensory system | 50, 55 | Method |
| B01-R038 | Materials | Material or coating selection | Review safety and environmental suitability | 75 | Constraint |
| B01-R039 | Orientation | Multiple functional zones are hard to distinguish | Differentiate zones using consistent visual cues | 75, 93 | Heuristic |
| B01-R040 | Orientation | Safety signs present | Preserve visibility and do not dilute safety-colour meaning; verify applicable current standards | 111, 113 | Constraint |
| B01-R041 | Education | Classroom for sustained study | Balance warm bright nuances and cooler contrasts, avoid distracting patterns | 93 | Heuristic |
| B01-R042 | Education | Teaching board in direct visual field | Avoid excessive brightness contrast between board and surroundings | 93 | Heuristic |
| B01-R043 | Education | Staffroom for recovery | Aim for calming and refreshing impression distinct from classrooms | 94 | Heuristic |
| B01-R044 | Sports | Indoor sports space | Aim for dynamic activity and perceived ease, balance thermal impressions | 95 | Heuristic |
| B01-R045 | Spa | Space for restorative sensory experiences | Coordinate varied lighting and tactile materials without excessive visual disturbance | 97 | Heuristic |
| B01-R046 | Office | Long-duration office work | Keep large surfaces in direct field of view similar in brightness, allow stronger contrast outside it | 105 | Heuristic |
| B01-R047 | Office | Computer workstation | Assess historical reflectance reference ranges: ceiling 70–85%, walls 50–65%, floor 20–40%, work surfaces 20–50%; matt to silk matt | 105 | Historical reference |
| B01-R048 | Workplace | Repetitive monotonous work | Consider lively controlled colour variation | 107–108 | Heuristic |
| B01-R049 | Workplace | Hot work environment | Consider cool blue/blue-green nuances for perceived compensation; correct heat physically | 107–108 | Heuristic |
| B01-R050 | Workplace | Cold work environment | Consider warm orange-red or brown nuances for perceived compensation; correct cold physically | 107–108 | Heuristic |
| B01-R051 | Workplace | Exhausting rapidly changing tasks | Consider quieter colours and avoid harsh contrasts | 108 | Heuristic |
| B01-R052 | Healthcare | Patient spends prolonged time in bed | Consider a visually engaging ceiling lighter than walls | 119 | Heuristic |
| B01-R053 | Healthcare | Visual diagnosis depends on skin appearance | Avoid saturated reflecting surfaces and assess colour rendering | 119, 121 | Constraint |
| B01-R054 | Healthcare | Long-term residential care | Use balanced warm/cool nuances; avoid dominant pure saturated signal hues and clinical monotony | 127–128 | Heuristic |
| B01-R055 | Healthcare | Hospice atmosphere needs intimacy and comfort | Consider subtle sensory stimulation, natural materials and connection to nature | 137 | Heuristic |
| B01-R056 | Accessibility | Older occupants use stairs | Avoid large distracting stair patterns and distinguish step boundaries | 132 | Constraint |
| B01-R057 | Accessibility | Older occupants and polished flooring | Prefer matt glare-free appearance; independently assess slip resistance | 132 | Heuristic |
| B01-R058 | Accessibility | Older occupants need to recognize objects and routes | Increase meaningful figure-ground distinction and differentiate functional areas | 132–133 | Heuristic |
| B01-R059 | Restaurants | Desired sociable restaurant atmosphere | Consider moderately stronger colour accents | 142 | Heuristic |
| B01-R060 | Restaurants | Desired elegant and quiet atmosphere | Choose restrained colour nuances and materials | 142 | Heuristic |
| B01-R061 | Restaurants | Seafood concept and desired freshness | Consider sea-associated cool nuances, based on client preference | 142 | Heuristic |
| B01-R062 | Restaurants | Dining palette intended to support food presentation | Consider warm red/orange/yellow or fresh greens; test food and skin appearance | 143 | Heuristic |
| B01-R063 | Restaurants | Food display needs contrasting background | Consider blue-green accents and complementary contrasts | 143 | Heuristic |
| B01-R064 | Restaurants | Flat lighting or lack of intimacy | Consider differentiated lighting around tables and accent lighting | 143 | Heuristic |
| B01-R065 | Residential | Living space colour concept requested | Assess occupant wishes, room use and relationships between rooms rather than generic style prescription | 145–146 | Method |
| B01-R066 | Method | Existing room assessment or target atmosphere requested | Use seven-point semantic differential to record existing and desired impressions | 77–81 | Method |
| B01-R067 | Method | Critical input unknown | Ask targeted follow-up before making dependent recommendation | 77–81 | Implementation inference |
| B01-R068 | Method | Concept palette selected | Prepare surface/material schedule and seek user acceptance before finalization | 78–81 | Method |

## Semantic differential (pp. 78–81)
Record existing and target impressions separately, using a seven-point scale (-3 to +3 is our signed encoding of the source's two-sided 3–2–1–0–1–2–3 scale). Example axes: warm/cold, bright/dark, expansive/enclosing, stimulating/relaxing, simple/fancy, natural/artificial, innovative/traditional, ordered/haphazard, cozy/prestigious. Select axes relevant to the actual project. The signed coding is not a certainty score.
## Proposed inference workflow
1. Ask room function, users, activity, goals, existing fixed finishes, geometry and light conditions.
2. Assert facts and derive perceived spatial and visual-comfort needs.
3. Fire safety, visual-comfort and missing-information rules before aesthetic rules.
4. Generate candidate surface treatments using dominant/subdominant/accent relations; reject violations of hard constraints; rank alternatives by transparent goal agreement.
5. Return reason trace, source page, trade-offs and unknown information. Test samples under actual light and obtain occupant and designer review.
## Source limitations and follow-up knowledge needed
This book explicitly does not offer universal home colour formulas or fashion prescriptions (pp. 9, 145–146). It does not establish calibrated certainty values, exact hue-to-HEX translations, numeric room-size cutoffs, a universal 60/30/10 rule, current LED selection requirements, Sri Lankan cultural rules or local standards. Obtain these from further sources and local practitioners. Colour can affect perceived warmth and space, not actual temperature or dimensions. Special-purpose healthcare and safety applications require current standards and qualified review. The historical reflectance targets in the rule registry are only references, not regulatory requirements.
