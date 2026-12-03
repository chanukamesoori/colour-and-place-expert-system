# Authoritative prototype conflict decisions

These decisions supersede conflicting implementation advice, never the original source records. C01 and C17 are global. Policies are expert-informed design judgments, not professional certification.

## C01 — Hard constraints versus preferences

Families: MR-021, MR-001, MR-087, MR-088, MR-056, MR-054, MR-229

Reject known mandatory safety/functional or essential client violations; unknown mandatory status is provisional, not pass. If two hard constraints conflict, report no confirmed feasible option and ask user to revise only client-changeable constraints. Safety cannot be waived. No weighted score rescues a rejection.

## C02 — Opposite spatial goals

Families: MR-009, MR-045, MR-046, MR-047, MR-048, MR-049, MR-050, MR-051

Apply only to the explicitly desired direction, room, and surface. Ask when opposing goals target the same surface; if both are essential and infeasible report conflict; if preferences differ follow stated priority. Keep neutral alternative. Light/cool and dark/warm are perceptual heuristics, not guaranteed or physical dimension changes.

## C03 — Brightness versus dramatic or intimate design

Families: MR-026, MR-027, MR-044, MR-043, MR-064, MR-072, MR-127, MR-142, MR-146, MR-147, MR-149, MR-150, MR-152, MR-153, MR-160, MR-161, MR-181

If dimness or visual task risk exists, review lighting distribution first; prefer sufficient usable light and selectively light surfaces. Preserve drama with limited dark accents and focal lighting if allowed. Do not automatically lighten every surface or equate warm light with low brightness.

## C04 — Glare versus reflectance and sheen

Families: MR-012, MR-013, MR-032, MR-052, MR-069, MR-095, MR-157, MR-166, MR-171, MR-181, MR-222, MR-223, MR-224

Treat diffuse reflectance, specular gloss, light/view geometry and slip as independent. Review direct glare with shading, reflected glare with source/view geometry and finish. High-LRV matte may support daylight but still require brightness review. Never infer glare-free or slip-safe from matte alone.

## C05 — Visibility versus tonal continuity

Families: MR-016, MR-055, MR-056, MR-068, MR-070, MR-092, MR-093, MR-094, MR-096, MR-097, MR-115, MR-117, MR-118, MR-121, MR-122, MR-125, MR-127

Preserve functional boundary visibility, signs and safe transitions before aesthetic blending. Use luminance/lightness and non-colour cues, not hue alone. Verify in actual lighting; no universal digital contrast threshold for physical accessibility.

## C06 — Calm versus stimulation

Families: MR-005, MR-007, MR-034, MR-035, MR-039, MR-040, MR-041, MR-042, MR-043, MR-057, MR-058, MR-059, MR-060, MR-066, MR-071, MR-072, MR-074, MR-075, MR-082, MR-084, MR-085, MR-086, MR-124, MR-125, MR-126, MR-127, MR-144

Scope by zone, activity and duration. Concentration takes precedence in task field; use controlled variation in other zones or small accents. User preference overrides generic mood associations unless safety/function conflict. No fixed 60/30/10 rule.

## C07 — Generic psychology versus real users

Families: MR-001, MR-002, MR-008, MR-037, MR-038, MR-077, MR-078, MR-080, MR-081, MR-083, MR-099, MR-100, MR-126, MR-128, MR-132, MR-133, MR-134, MR-135, MR-136, MR-137, MR-138, MR-139, MR-140, MR-141, MR-143, MR-196, MR-207, MR-208, MR-217

Treat mood and theme associations as soft candidate suggestions; never infer preferences from demographic group or claim emotional outcomes. Elicit explicit likes/dislikes, cultural meaning and priorities; essential exclusions constrain changeable surfaces. Report conflicts with retained elements, not silently recolour.

## C08 — Palette versus existing material

Families: MR-004, MR-006, MR-017, MR-053, MR-106, MR-107, MR-108, MR-129, MR-130, MR-203, MR-208, MR-209, MR-210, MR-211, MR-212, MR-213, MR-214, MR-215, MR-216, MR-218, MR-219, MR-221, MR-239

Retained colours/materials are immutable anchors. Assign catalogue colours by surface roles, not book order. Match actual sampled finishes when available; adapt palette only with tracked original ID and edits. Generated neutral alternatives are not Wada entries. Bawa profiles are illustrative precedents, not historical specifications.

## C09 — Numerical colour difference versus harmony

Families: MR-029, MR-030, MR-031, MR-109, MR-113, MR-114, MR-131, MR-187, MR-188, MR-189, MR-190, MR-191, MR-192, MR-193, MR-194, MR-195, MR-198, MR-199, MR-200, MR-201, MR-202, MR-205, MR-206, MR-207

Use same-reference Lab for digital matching; CIEDE2000 for similarity only, not harmony, accessibility, mood or measured LRV. Never infer physical paint mix or relighting from HEX. Advanced appearance calculations only with required measured inputs and documented model validity; otherwise qualitative flag.

## C10 — Lighting temperature versus rendering

Families: MR-010, MR-023, MR-028, MR-145, MR-158, MR-159, MR-160, MR-161, MR-162

CCT, CRI, SPD and illuminance are independent. Warm/neutral/cool are alternatives subject to task and actual finish checks; no guarantee from CCT. If materials match under one light but not another flag possible metamerism; compare actual samples day and night.

## C11 — Tropical daylight versus temperate assumptions

Families: MR-012, MR-024, MR-025, MR-089, MR-091, MR-168, MR-169, MR-170, MR-171, MR-172, MR-173, MR-174, MR-175, MR-176, MR-177, MR-178, MR-179, MR-180, MR-184, MR-185, MR-220

Use actual sun exposure, shading, local latitude, glazing, occupancy and obstructions. East/west are inquiry triggers, not guaranteed exposure; no blanket north/south rule. DF calculation only with matched diffuse-sky, no electric light, simultaneous horizontal values. Depth >2× window head and DF ratio >=3 are screening heuristics with stated assumptions, not compliance.

## C12 — Conflicting reflectance reference ranges

Families: MR-061, MR-166, MR-026, MR-027

Keep B01 computer-workspace ranges separate from B06 broader task-oriented ranges; for computer work show B01 as context-specific guidance and B06 as contextual secondary reference, never average/intersect or hard reject. Use measured/product LRV only; missing measurements trigger review. Historical luminance ratios likewise review-only (MR-036).

## C13 — Finish washability versus low sheen

Families: MR-013, MR-222, MR-223, MR-224, MR-227

For frequent cleaning, prioritize verified washability and abrasion resistance; matte is a candidate only if product documentation supports it. Satin/semi-gloss for trim is a conditional option, not required. In glare-prone locations compare washable lower-sheen products; unknown means request product data.

## C14 — Wet flooring and moisture versus style

Families: MR-069, MR-097, MR-228, MR-229, MR-230, MR-231, MR-232, MR-233, MR-236, MR-240

Check wet-use product, substrate and assembly suitability independently of appearance. Verified unsuitable wet slip or mandatory safety rejects; unknown is provisional and requests verification. No approval from honed, matte, textured or glazed labels. Avoid wet-area leather options; timber only if assembly documented suitable. Wet-wall guidance does not imply floor safety.

## C15 — Substrate and colour stability

Families: MR-017, MR-053, MR-225, MR-226, MR-228, MR-234, MR-235

Degraded substrate blocks final coating specification until repaired/verified; preserve concept recommendation as provisional. Require compatible preparation and actual coated sample. Check lightfastness or yellowing with product evidence; do not infer from generic fibre or timber species.

## C16 — Cost and sustainability versus performance

Families: MR-054, MR-216, MR-227, MR-237, MR-238, MR-239

Consider reuse before replacement when safe and feasible; compare documented life-cycle cost, not invented prices. Budget cannot override hard performance. Acoustic requirement is independent of reflectance; emissions and product evidence remain separate. Local availability is unknown until checked.

## C17 — Uncertainty and evidence duplication

Families: MR-003, MR-011, MR-018, MR-019, MR-020, MR-021, MR-022, MR-029, MR-030, MR-078, MR-079, MR-087, MR-088, MR-098, MR-110, MR-131, MR-167, MR-182, MR-183, MR-184, MR-185, MR-186

One decision outcome per consultation/candidate/surface/scene/criterion; preserve all source branches in evidence, do not add votes. Unknown != false; ask relevant questions, allow skip, defer dependent rules; assumptions only noncritical and explicit. Separate candidate fit from evidence completeness and expert-validation status. All physical samples remain provisional until verified.

## C18 — Physical versus perceived environmental effects

Families: MR-033, MR-059, MR-062, MR-063

Colour may influence perceived warmth or atmosphere but cannot be recommended as a substitute for thermal, ventilation or medical intervention. No health or temperature claims from colour alone.

## C19 — Clinical and public contexts

Families: MR-064, MR-065, MR-066, MR-067, MR-068, MR-070, MR-097, MR-229

Healthcare, care facilities, complex public egress and high-risk accessibility are outside initial recommendation scope. Offer concept-level advisory with professional review only; no code or clinical claims. Applicable Sri Lankan rules/product documentation require independent verification.

## C20 — Model validation and visual appearance

Families: MR-011, MR-018, MR-019, MR-020, MR-031, MR-032, MR-106, MR-111, MR-112, MR-115, MR-116, MR-117, MR-118, MR-119, MR-120, MR-154, MR-155, MR-156, MR-182, MR-183, MR-184, MR-185, MR-186, MR-197, MR-199, MR-200, MR-204, MR-206, MR-221

Use representative size, material, texture, adjacency, illumination and viewing distance; distinguish real transparency from apparent overlap. No precise physical model without data; mock-up with light leaks or mismatched glazing cannot validate. Screen previews are conceptual, not rendering proof.
