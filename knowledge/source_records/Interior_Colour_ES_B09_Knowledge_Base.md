# B09 — Color Appearance Models: Interior Colour Selection Expert System

Source: Mark D. Fairchild, *Color Appearance Models*, 2nd ed., Wiley, 2005. 409 PDF pages. References below use printed pages (PDF page = printed page + 24 for numbered main text). Targeted extraction; no professional validation. Rules are proposed architectural/software operationalizations of the cited science, not verbatim rules or architectural prescriptions from the author.

## Knowledge and representation

- Separate physical stimulus (spectral reflectance, illumination) from observer response and viewing conditions (pp. 53–82, 134–145).
- Hue, brightness, lightness, colorfulness, chroma and saturation are distinct (pp. 85–93). Brightness and colorfulness are absolute perceptual attributes; lightness and chroma are relative to a similarly illuminated white reference; saturation relates colorfulness to brightness.
- CIELAB is useful for common-reference comparisons, but has no luminance-level, background, or surround dependency (pp. 193–194).
- The book recommends a progression from CIELAB to CIELAB with CAT02, then RLAB, then CIECAM02 if data and application justify it; Hunt may be needed for rod contributions (p. 276). For this project start with CIELAB and explicit rules. Treat CIECAM02 as optional, not the latest standard or a room-rendering engine.

## Input dictionary

| Field | Type / units | Notes |
|---|---|---|
| color_origin | scan / digital / measured / manufacturer | Preserve provenance |
| rgb_encoding | sRGB / other / unknown | Do not silently reinterpret an unknown encoding |
| RGB / HEX | encoded channel values | Display approximation only |
| XYZ, XYZ_white | triplets, consistent scale | Illuminant and observer metadata required |
| Lab | L*, a*, b* | Store reference white and observer |
| spectral_reflectance | wavelength, fraction | Required for physical material relighting unless scene-specific XYZ measured |
| illuminant_SPD | wavelength, relative power | Actual lamp or labelled standard illuminant |
| adapting_luminance | cd/m² | Not illuminance in lux |
| background_Yb | relative luminance, white Y=100 | CIECAM02 |
| surround | average / dim / dark / unknown | Relative surround luminance, not a style label |
| discount_illuminant | true / false / unknown | Document assumptions |
| stimulus_geometry | area, viewing distance, orientation | Distinguish swatch from wall |
| observer_requirements | normal / reported difficulty / unknown | No diagnosis |
| sample_match_status | untested / accepted / rejected | Under specified scene |
| data_quality | measured / estimated / unknown | Keep separate from suitability score |
| scene | daylight / evening / mixed / other | Store separate data per scene |

## Candidate production rules (28)

| ID | IF | THEN | Printed page / evidence |
|---|---|---|---|
| B09-R001 | Colour is supplied only as HEX | Treat as digital preview; do not infer physical spectrum or exact paint | 53–82, 139 |
| B09-R002 | Colorimetric measurements are supplied | Record illuminant, observer and measurement geometry | 138–139 |
| B09-R003 | White wall appears dim | Assess illumination before changing nominal colour lightness | 86–87 |
| B09-R004 | User requests more vivid appearance | Distinguish chroma from colorfulness and illumination | 87–88, 120–122 |
| B09-R005 | Adjacent background changes | Re-evaluate perceived colour and contrast | 113–114 |
| B09-R006 | Same colour is used on dark and light backgrounds | Flag potential simultaneous lightness contrast | 113 |
| B09-R007 | Two similar finishes are viewed against a similar background | Flag possible crispening of their difference | 114–115 |
| B09-R008 | Fine repeated textile pattern is evaluated | Assess at intended viewing distance for spreading | 115 |
| B09-R009 | Lighting luminance differs across scenes | Flag possible hue shift; avoid assuming invariant hue | 116–117 |
| B09-R010 | Colour is lightened or diluted | Recheck hue; purity changes may shift perceived hue | 117–119 |
| B09-R011 | Equally luminous colours differ in chroma | Do not assume equal perceived brightness | 119–120 |
| B09-R012 | Bright daylight and dim scene both matter | Check colorfulness in both scenes (Hunt effect) | 120–122 |
| B09-R013 | Lighting level changes significantly | Check perceived light-dark contrast (Stevens effect) | 122–123 |
| B09-R014 | Observer moves between differently lit zones | Allow adaptation before judging samples | 134–135, 146–165 |
| B09-R015 | Paint chip approved away from installation | Require larger in-context sample under planned light | Introduction xxi, 134–139 |
| B09-R016 | Background or surround unknown | Ask for data before making quantitative appearance estimates | 134–139 |
| B09-R017 | Colours compared numerically in one viewing condition | Use common-reference CIELAB and an appropriate difference metric | 78–82 |
| B09-R018 | Delta E is used as similarity measure | Do not interpret it as harmony or accessibility compliance | 80–82; implementation distinction |
| B09-R019 | Cross-illuminant prediction requested with only scanned RGB | Block physical prediction; request spectral data or scene-specific measurements | 139, 304–306 |
| B09-R020 | Two materials match in one light but mismatch in another | Flag potential illuminant metamerism and test both materials | 304–305 |
| B09-R021 | Different observers report differing matches | Allow observer variability; request occupant validation | 3–6, 305 |
| B09-R022 | Colour differentiation is critical and illumination is very dim | Require visibility review, not standard photopic appearance modelling | 8–10, 275 |
| B09-R023 | Only basic common-reference colour ranking is required | Use CIELAB baseline | 193–194, 276 |
| B09-R024 | CIELAB inadequate and corresponding-colour transform needed | Consider CAT02 with explicit reference white assumptions | 181–182, 276 |
| B09-R025 | Full appearance modelling is justified and required inputs available | Consider CIECAM02 for its defined viewing conditions | 266–275 |
| B09-R026 | CIECAM02 inputs unavailable or rod contribution significant | Do not report precise CIECAM02 predictions; use qualitative checks | 275–276 |
| B09-R027 | Digital preview is presented as exact physical finish | Disclose device gamut, calibration and viewing-condition limitations | 316–324 |
| B09-R028 | Numerical appearance result is available | Submit it as a derived fact to the rule engine, not a final design decision | 278–298; project architecture |

## Numerical methods

For common-reference CIELAB, C*ab = sqrt(a*²+b*²), h_ab = atan2(b*,a*) mapped to [0,360) (undefined for neutral chroma), and Delta E*ab = sqrt((L1-L2)²+(a1-a2)²+(b1-b2)²). Source pp. 78–82. The source also discusses CIE94 and improved difference formulae; Euclidean Delta E is a baseline, not perfectly perceptually uniform. No universal acceptance threshold is imposed.

Reflective material XYZ: X = k ∫ S(λ)R(λ)xbar(λ)dλ, Y and Z analogously; k = 100 / ∫ S(λ)ybar(λ)dλ. S is illuminant spectrum, R material spectral reflectance and the bars are standard observer color matching functions (Chapter 3). Actual geometry and non-diffuse materials require additional treatment. A scanned RGB triplet cannot uniquely recover R.

CIECAM02 inputs: XYZ, white XYZ, adapting luminance LA (cd/m²), background relative Yb, surround F/c/Nc and illuminant-discounting assumption. Table 16.1 p.267: average F=1,c=.69,Nc=1; dim .9,.59,.9; dark .8,.525,.8. Outputs J lightness, Q brightness, C chroma, M colorfulness, s saturation, h hue angle. Table 16.4 p.276 includes worked numerical test cases for implementation verification. Do not claim it accounts for all adjacency, complex spatial effects, or dim rod vision. No model is executed in this extraction.

## Suggested CLIPS integration

The numerical helper is deterministic, not machine learning. It computes only supported quantities and passes typed facts to CLIPS. Rules retain final authority.

```clips
(deftemplate colour-data (slot material-id) (slot origin) (slot spectral-data (default unknown)))
(deftemplate request (slot material-id) (slot purpose))
(deftemplate warning (slot material-id) (slot code) (slot rule-id))
(defrule b09-r019
  (request (material-id ?id) (purpose physical-relighting))
  (colour-data (material-id ?id) (spectral-data unknown))
  =>
  (assert (warning (material-id ?id) (code spectral-data-required) (rule-id B09-R019))))
```
This illustrative rule assumes no scene-specific measurements; extend schema to accept those before blocking calculations.

## Validation scenarios

1. Same beige swatch against dark timber and white tile: issue contextual comparison advice, not a fixed predicted hue shift.
2. Daylight vs warm lamp: two matching fabrics diverge; flag potential metamerism and require scene tests.
3. Identical RGB values from two paint products: never infer identical reflectance spectra.
4. Very dim bedroom: avoid unsupported quantitative photopic predictions; check task visibility.
5. Common-reference Lab A=(70,5,10), B=(68,8,14): Delta E*ab=sqrt(29)=5.385; this does not mean one is a better palette choice.
6. Unknown background and adapting luminance: no quantitative CIECAM02 result.
7. CIECAM02 helper if implemented: verify against Table 16.4 before integration.

## Consolidation notes

B09 adds 28 candidate records, some corroborating B04/B06/B07 rather than wholly new rules. Merge duplicate concepts while preserving references. Previously completed B01–B07 total 248 candidate records; provisional aggregate with B09 = 276; B08 remains incomplete and excluded. 348 palette records and 26 mood profiles retained separately. No professional validation completed. Source is from 2005; current standards and contemporary CAM alternatives are outside this source-only extraction. Physical colour matching, lighting simulation, exact paint specification and psychological predictions are outside the prototype's guarantee.
