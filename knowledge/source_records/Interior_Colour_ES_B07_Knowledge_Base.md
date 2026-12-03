# B07 — Daylight Design of Buildings: Interior Colour Selection ES

Source: Nick Baker and Koen Steemers, *Daylight Design of Buildings*, first published 2002, Earthscan edition 2013. 567 PDF pages. References below use PDF page numbers (one-based), not printed pagination. Targeted extraction of Chapters 1–7 and 10, especially Chapter 6. All rules are candidate implementation paraphrases, pending expert validation; no rule weights or probability claims are inferred. European case studies and historical numerical guidelines are not Sri Lankan standards.

## Variables and fact schema

| Variable | Values / units | Notes |
|---|---|---|
| facade-facing | azimuth degrees or cardinal direction | distinguish facade from building axis |
| site-latitude | degrees | needed for solar geometry |
| occupancy-period | time range / day / season | evaluate relevant conditions |
| sky-condition | clear / partly cloudy / overcast / unknown | avoid constant daylight assumption |
| sun-exposure | direct / diffuse / mixed / unknown | distinguish sunpatches from diffuse daylight |
| sky-obstruction | none / partial / substantial / unknown | geometry, not merely presence |
| exterior-reflector | building / vegetation / ground / none / unknown | record surface colour and sun exposure |
| glazing-transmittance | fraction 0–1 or unknown | visible transmittance, not solar heat gain |
| glazing-colour | clear / tinted / coated / unknown | actual product spectrum if possible |
| window-head-height | m | height above floor |
| room-depth | m | perpendicular to principal daylight aperture |
| opening-arrangement | single-sided / bilateral / roof / courtyard / mixed |
| obstruction-internal | none / furnishings / partitions / fittings / unknown |
| surface-area | m² per surface | for area weighted reflectance |
| reflectance | fraction 0–1 or unknown | measured or manufacturer visible reflectance |
| finish | matte / glossy / mixed / unknown |
| hue-chroma-lightness | Munsell or CIELAB if available | separate reference conditions; CIELAB L* is not reflectance percent |
| colour-area-role | large reflector / dominant / secondary / accent |
| daylight-factor | % or unknown | diffuse sky, simultaneous indoor/outdoor measurements |
| near-far-df | % averages for defined zones | screening only |
| glare | direct / reflected / both / absent / unknown |
| shading-state | open / partially closed / closed / adjustable / unknown |
| colour-accuracy | ordinary / critical / unknown |
| validation | provisional / physical sample accepted / measured / rejected |

## Production rules (34)

| ID | IF | THEN | Reason / source PDF pages |
|---|---|---|---|
| B07-R001 | Daylight assessed | distinguish direct sun from diffuse sky | Different brightness and shadow characteristics; pp. 77–87,100 |
| B07-R002 | Orientation known but time or latitude unknown | ask for site and occupancy period before predicting solar exposure | Sun path depends on location and time; pp. 78–80,100 |
| B07-R003 | Nearby buildings or trees obscure sky | assess local obstruction by affected room/window | Microclimate varies over site; pp. 90–93 |
| B07-R004 | Bright exterior wall is visible | assess reflected daylight contribution and potential glare | Obstruction can also reflect useful light; pp. 93,204 |
| B07-R005 | Vegetation or coloured exterior surface reflects into room | flag possible spectral colour bias and inspect samples in situ | Natural surfaces alter reflected spectrum; pp. 235–236 |
| B07-R006 | Window faces east or west and receives low-angle sun | investigate suitable shading and glare before palette approval | Low-angle sunlight is difficult to shade; pp. 111–113 |
| B07-R007 | Tropical site | do not apply European seasonal north/south assumptions; use local sun-path evidence | Regional solar geometry matters; pp. 23–24,78–80; local adaptation |
| B07-R008 | Single-sided room depth exceeds 2 × window-head height | flag potential deep-zone daylight deficit | Preliminary heuristic, not compliance; pp. 105–106,188 |
| B07-R009 | Deep-plan zone has limited sky access | assess internally reflected light and supplementary illumination | IRC important away from windows; pp. 143–146,235 |
| B07-R010 | Daylight varies sharply between near and far zones | assess window arrangement and reflectance pathways | Uniformity improved through distributed openings and reflective finishes; p. 188 |
| B07-R011 | Sidelit brightest-half / darkest-half average DF ratio >=3 | flag uneven distribution for review | Historical good-target ratio below 3; p. 188; do not reject on this alone |
| B07-R012 | Daylight factor is requested | require matched indoor/outdoor horizontal illuminance under diffuse sky | DF = 100 Ei/Eo; p. 148 |
| B07-R013 | Outdoor light is direct sun or electric lighting is on | do not label simple illuminance ratio a standard diffuse DF | Measurement context; pp. 143,148; implementation safeguard |
| B07-R014 | Courtyard/lightwell supplies daylight | assess width/height, wall reflectance and obstructions | Geometry and reflected paths govern performance; pp. 118–125,128 |
| B07-R015 | Cloister shades adjoining openings | investigate ground-reflected daylight and clerestory opportunities | pp. 123–125 |
| B07-R016 | Existing dark side walls in cellular sidelit office | consider higher-reflectance matte finishes, with glare check | Refurbishment reflection pathways; section 5.1.4 |
| B07-R017 | Wide or open-plan room depends on ceiling reflection | assess ceiling reflectance and overhead obstructions | section 5.1.4 |
| B07-R018 | Internal furniture intercepts useful daylight | consider rearrangement before changing palette | pp. 128, section 5.1.4 |
| B07-R019 | Large reflecting surface has strong chroma | flag possible colour cast; consider less saturated dominant finish | pp. 235–240,247–248 |
| B07-R020 | Colour is selected from small swatch for large wall | require larger sample in intended location | Area changes perceived strength; pp. 240,244–246 |
| B07-R021 | Saturated colour is essential to brief | consider restricted accent area or alternative allocation | Adaptation of pp. 240,247–248; not a mandatory area ratio |
| B07-R022 | Dark glossy finish chosen to reduce glare | do not assume low diffuse reflectance eliminates specular glare | Figure 6.4, p. 216 |
| B07-R023 | Bright glossy surface in task reflection path | consider matte surface and reposition task/light | pp. 410–413 |
| B07-R024 | Highly contrasting window edges cause discomfort | consider light matte reveals and contrast grading; assess secondary glare | p. 423 |
| B07-R025 | Glazing is tinted or coated | test colour under actual transmitted daylight; request product data | Table 6.2, p. 241 |
| B07-R026 | Daylight supplemented by electric lighting | assess light distribution and colour compatibility | pp. 240–242 |
| B07-R027 | Same room used during day and after dark | consider separate adjustable scenes and test palette in both | p. 240; design adaptation |
| B07-R028 | Colour rendering critical | test material samples under intended illuminants | pp. 236–242 |
| B07-R029 | Blinds are usually closed while lights are on | investigate glare/solar gain and alternative shading strategies | pp. 205, section 7.2 |
| B07-R030 | Screen/task exhibits veiling reflections | change viewing geometry or shading and re-evaluate finishes | pp. 410–415 |
| B07-R031 | Colour appearance varies strongly across visual field | assess adjacent colours and adaptation before matching | pp. 225–226,244–248 |
| B07-R032 | User requests warm colour to increase actual room temperature | explain perceived colour association is not a physical thermal solution | p. 244; distinguish solar absorption from subjective warmth |
| B07-R033 | Colour preferences conflict with generic mood rules | prioritize verified individual/cultural needs subject to functional constraints | pp. 243–244,423 |
| B07-R034 | Daylight/reflectance data incomplete or palette untested | report provisional result and request measurements or sample check | pp. 148,188,240–242; implementation safeguard |

## Quantitative facts and caveats

- Diffuse daylight factor DF (%) = 100 × E_indoor / E_outdoor, horizontal illuminance, simultaneous under unobstructed diffuse sky, excluding electric light and direct sun. DF = SC + ERC + IRC when each term is expressed as a percentage of external illuminance (pp. 143–148).
- Single-sided daylight reach heuristic ≈ 2 × floor-to-window-head height, with unobstructed access assumed (pp. 105–106,188). It is not a prediction of lux or annual daylight sufficiency.
- Table 6.1 (p. 217) illustrates an example room: mean reflectance 0.1 → 52 lux IRC; 0.3 → 200; 0.5 → 466; 0.7 → 1087. These are illustrative internally reflected illuminances for fixed incoming flux and geometry, not general room predictions. The formula R F / [S (1 − R)] has illuminance units (lm/m²) for F in lumens and S in m², despite the source's preceding wording.
- Area-weighted mean reflectance R = sum(A_i rho_i)/sum(A_i); use measured or specified values, with consistent inclusion of windows. Source §11.6.2.
- Visible reflectance + transmittance + absorptance = 1 for consistent spectral/directional definitions; opaque surface transmittance ≈ 0 (p. 213). Do not equate visible reflectance with total solar reflectance.
- Table 6.2 (p. 241) reports example glazing CCT shifts: green tinted +400 K; bronze −740 K; grey +300 K; silver coated −450 K; low-e grey −1100 K; low-e blue +2300 K; triple polycarbonate −580 K. Product-specific historical examples only; never apply as universal shifts.
- Munsell hue, value, chroma and CIELAB are discussed pp. 227–234. Use correct modern definitions when implementing; CIELAB L* is perceptual lightness, not percentage reflectance; no conversion from scan HEX to actual paint LRV.

## Integration and inference

Collect room facts → infer daylight risks and reflection pathway → retrieve B03 candidates using B01/B02/B05 criteria → allocate colours → evaluate B04 adjacency and B06/B07 lighting effects → revise allocation → show ranked alternatives and evidence. B07 rules are advisory; group duplicates with B06 before scoring. No numerical confidence without validation. Unknown is distinct from absent. Preserve actual finish/glazing measurements separately from digital swatch estimates.

Example CLIPS pattern (illustrative, not yet executed):
```clips
(deftemplate room (slot id) (slot opening) (slot depth-m (type NUMBER)) (slot window-head-m (type NUMBER)))
(deftemplate finding (slot room) (slot code) (slot source))
(defrule b07-r008
  (room (id ?id) (opening single-sided) (depth-m ?d) (window-head-m ?h&:(> ?h 0)))
  (test (> ?d (* 2 ?h)))
  (not (finding (room ?id) (code possible-deep-zone-deficit)))
  =>
  (assert (finding (room ?id) (code possible-deep-zone-deficit) (source B07-R008))))
```

## Validation cases

1. Room depth 6 m, window head 2.4 m, single sided: flag preliminary depth risk, not guaranteed darkness.
2. Bright green courtyard and pale walls: flag potential colour bias and compare physical samples at multiple times.
3. Glossy black worktop with window reflection: do not assume darkness eliminates glare; recommend reviewing geometry/finish.
4. Tinted glazing with unknown spectral data: do not assign universal Kelvin shift; mark pending.
5. Indoor diffuse daylight 180 lux, simultaneous outdoor 12,000 lux: DF 1.5%; report context, no compliance conclusion.
6. High-chroma luxury wall in deep dim room: test restrained accent alternative and reflectance, preserving user's preference where possible.
7. Sri Lankan north-facing room: no blanket no-direct-sun assumption; assess actual local solar position.

## Cumulative tracker

Previous candidate rules: 214. B07 candidate records: 34. Total: 248 before deduplication, not professionally validated. B03 palette records: 348; B05 mood profiles: 26. This file is a targeted extraction rather than an exhaustive book transcription. Local climate data, updated standards, spectral colour modelling and expert validation remain outstanding.
