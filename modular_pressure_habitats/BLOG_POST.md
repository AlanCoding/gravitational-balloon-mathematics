# Growing a Space Habitat One Sphere at a Time

*Publication draft for Gravitational Space Balloons. Supporting derivations and numerical assumptions are linked throughout; publication checks are kept separately in [publication_notes.md](publication_notes.md).*

A large space habitat needs a way to grow without replacing everything that made its first stage useful. One possibility is to construct a larger shell around an existing habitat. But there is another approach: build the next habitat beside the first, connect their atmospheres, and let both remain useful parts of the settlement.

The [Bare Metal Sphere Habitat](https://gravitationalballoon.blogspot.com/2026/02/bare-metal-sphere-habitat.html) provides the starting point. A stationary spherical shell contains an atmosphere. Smaller cylinders rotate inside it to provide artificial gravity. Nested sleeves around those cylinders—the flow dividers—divide the change in speed between the rotating habitat and the surrounding air into stages, with the aim of reducing aerodynamic drag. Their detailed support and stability remain part of the wider research behind this concept.

The outer sphere does not rotate. Its common atmosphere is a microgravity environment. The metal shell carries the pressure mechanically; despite this blog's name, the design discussed here does not rely on self-gravity to hold the atmosphere in.

Heat must ultimately leave through surfaces exposed to space. The simplest version conducts it through the shell and radiates it from the exterior. For the design considered here, heat pipes are the more likely route to explore beyond that direct-conduction baseline, delivering heat to suitable emitting surfaces. Other fluid circuits may also have a role in collecting and transporting heat. That distinction matters, but it does not change the basic growth idea.

## Add another sphere

Start with one sphere. When the settlement needs more space, construct a second, perhaps larger sphere beside it. Join them through a reinforced opening. Later, add a third and then a fourth.

![Successively larger spheres joining the settlement](illustrations/modular_growth.svg)

*The existing spheres do not expand. Each new sphere is a separate addition. The relative radii shown here are 1 : 1.4 : 1.9 : 2.5, an illustration rather than an optimized growth schedule. Orange marks indicate reinforced rims and direct connections; green curves are pressure caps over reserved future openings. Ports and caps are exaggerated; there is no long transfer tube.*

This gives the settlement two levels of modularity. The rotating cylinders inside a sphere can be rearranged or replaced. At the larger scale, complete pressure volumes can be added and eventually retired. Different generations of equipment and construction methods can coexist.

The spheres are nearly touching, with local shaping around their shared opening. Permanent connection here means a construction joint intended to last for decades or longer, rather than a docking mechanism that regularly opens and closes.

## Preparing and making the next connection

A useful reference design is to build D with a reinforced rim at its future connection site, closed by an outward-bulging pressure cap. This is a fabricated dome carrying pressure, distinct from the small elastic bowing of the surrounding spherical wall discussed below. The rim provides a prepared attachment and space for completing the eventual structural collar. Its final section must suit both spheres; a rim designed for a closed D is not automatically a strain-matched collar for D joined to E.

![Four construction stages for connecting the next sphere](illustrations/connection_sequence.svg)

Build E in place beside D, around the existing cap. D remains pressurized behind that cap while E's shell, pressure seal, and structural collar are completed. Then bring E to operating pressure, transfer and verify the intended structural loads, and remove D's cap in restrained sections to open the passage. Equal pressure removes the pressure difference across the cap, but does not by itself prove that its attachment is mechanically unloaded. E receives its own prepared, capped rim for a later addition.

This is a proposed construction sequence. The rim must accommodate both its initial capped state and the final joint, and the intermediate load states need their own structural calculation.

## Does connecting the spheres spoil their cooling?

Building one sphere around another would place the old exterior inside the new structure. Building beside it preserves most of both exteriors' view of space. The qualification is that neighboring spheres intercept some of each other's outgoing radiation.

That loss is not just the area occupied by the opening. A much larger region of one sphere can see the other sphere in its sky.

A geometric ray calculation for the illustrated growing chain gives the following results:

| Growth stage | Reduction in total radiation reaching space |
|---|---:|
| Two spheres | About 7.0% |
| Three spheres | About 9.1% |
| Four spheres | About 10.2% |

These numbers compare each group with the same spheres isolated at the same temperature. They assume black, diffusely emitting surfaces, cold surroundings, and complete spheres without the small connection details. They are a geometric baseline, not a complete thermal design. [The calculation for this exact illustration is here.](growth_view_factors.md)

The arrangement matters. In a separate calculation, four equal spheres in a straight chain lose about 11% of their combined radiation capacity, whereas a compact tetrahedral group loses about 22%. A loose arrangement preserves more exposed sky. Also, an acceptable average can conceal a more constrained individual module: the middle spheres in the illustrated four-sphere chain lose about 15% each, while the newest, largest sphere loses about 6%. [Other arrangements and assumptions are documented here.](results.md)

The underlying heat-removal arrangements belong to the earlier bare-metal-sphere posts. This post takes that work as its starting point and asks the narrower question of how neighboring modules change the radiating surfaces' view of space. Heat pipes can deliver heat to those surfaces, but mutual interception still depends on their geometry. If the emitting surfaces are moved away from the spherical envelope, their actual arrangement should replace the sphere approximation in this incremental calculation. The [earlier thermal work](../bare_metal_sphere/README.md) remains supporting context rather than a new research agenda here.

## What happens to the metal around the connection?

A spherical pressure vessel is an efficient shape because its wall carries tension in two surface directions. Cutting an opening interrupts that pattern. Adding a strong ring is not the whole solution: the surrounding shell has to transfer its forces into the ring without excessive local bending or stress concentration.

An internal annular collar gives a concrete way to examine that problem. It occupies part of the shared interior around the opening, and each shell joins it through a thickened transition. The collar carries circumferential tension and can also rotate slightly under the unequal moments from the two shells.

![Simple internal collar model](illustrations/collar_section.svg)

A first analytical model couples the collar's expansion and rotation to the membrane and bending response of both shells. For an illustrative 10 km-radius sphere joined to a 20 km-radius sphere at 100 kPa, it gives:

| Opening radius | Estimated local wall-thickness multiplier |
|---|---:|
| 100 m | 1.05 times the ordinary wall |
| 300 m | 1.36 times |
| 1,000 m | 2.61 times |

These results use one specified rectangular collar and a smooth thickness taper. The material assumptions are steel-like; the ordinary shell works at 180 MPa and the model limits equivalent stress to 200 MPa. The wall is thickened locally, not over the entire sphere. The estimates omit local fillet and weld stresses and pressure-induced geometric stiffening, which may be significant at these dimensions. They establish a calculable design problem, not a validated joint.

One particularly useful result is that a ring's strength and stiffness are different requirements. A spherical shell under equal tension in two directions does not expand by the same amount as a hoop carrying tension mainly in one direction. Sizing the collar to match the shells' expansion can remove the disturbance in the ideal model. In the reference example, this requires about 59% more collar area than the initial strength-based choice, and can avoid the modeled need for extra shell thickness.

Why would the stiffness differ if both parts are the same metal? The metal's Young modulus E can be identical, while the section and stress state differ. In the ideal sphere, equal tensile stresses S in two directions give a circumferential strain (1 − ν)S/E. In a hoop carrying mainly circumferential tension, the corresponding strain is σ_hoop/E. The tension in the sphere's other direction reduces its circumferential extension through Poisson's effect.

For ν = 0.3, a hoop and shell both working at 180 MPa would therefore have different strains: the hoop would stretch about 43% more. A hoop working at 126 MPa would match that shell instead. At the required hoop tension, its cross-sectional area sets that stress and hence the extension. The 59% increase above compares this matched 126 MPa hoop with the original hoop sized at 200 MPa. No different metal is needed.

A practical design would aim for compatible deformation. The soft and rigid cases are comparisons that explain the consequences of missing that target, rather than equally desirable design choices. That gives a trade between collar material, surrounding reinforcement, and opening size. It also explains why “just make the ring stronger” is not a complete structural argument. The [full collar model](collar_model.md) contains the equations, section dimensions, computed stress profiles, and limitations.

The reference design is a genuinely load-bearing collar attached to spherical shells. It does not require the surrounding wall to be deliberately built with a large bow or bulge. There are two different effects: the fabricated wall is locally thicker near the attachment, and under pressure the wall undergoes a local elastic change in curvature where its deformation adjusts to the collar. In the 300 m-opening example, the ordinary 2.78 m and 5.56 m walls become approximately 3.79 m and 7.58 m at the reinforced landings. This is added construction material, not metal becoming thicker as it bends. A perfectly strain-matched collar eliminates the first-order bending disturbance in the ideal uniform-shell case; an ordinary structural collar does not automatically provide that match.

The change in curvature can go either way. In a comparison that holds two equal spherical walls fixed and varies only hoop restraint, a compliant hoop lets the nearby wall bow outward, a matched hoop leaves the natural inflated shape undisturbed, and an over-stiff hoop produces an inward departure. “Inward” here is relative to the sphere's freely inflated shape, not necessarily inward from its unpressurized shape. The [visual comparison of hoop options](collar_shape_options.md) distinguishes no added hoop, a compliant structural hoop, the strain match, a stiffer hoop, and the rigid limit. The matched hoop still carries the full restraint required by the ideal membrane solution; it is not a half-strength compromise.

## Can an old sphere be removed?

The settlement should be able to retire a pressure volume as well as add one. This need not involve undoing a giant reusable docking mechanism.

The straightforward construction scheme is to build a permanent pressure dome across the opening while both sides still contain atmosphere. Then recover the old sphere's atmosphere, transfer the loads, and cut away its shell outside the collar attachment. The collar and a short skirt remain with the surviving habitat as the frame of a closed opening.

![Growth and retirement at opposite ends](illustrations/modular_renewal.svg)

*Adding new spheres at one end and retiring the oldest at the other gives a simple renewal sequence. Removing a middle sphere would require a bypass or a different connection arrangement.*

![Four construction stages for closing and separating an old sphere](illustrations/retirement_sequence.svg)

*Close the opening, recover the old atmosphere while transferring loads, cut the old shell outside the retained collar, then separate and recycle it. The closure bulges toward the retired sphere, where the space is now available.*

Keeping the collar is not a large sacrifice of recyclable material in the reference example: it contains about 0.12% of the old sphere's ordinary shell mass. The old shell can be separated and dismantled in controlled sections without first cutting apart the collar that still supports the surviving habitat.

The closure shape provides another design choice. A deep dome can be a relatively light pressure membrane, but leaves substantial restraint to the collar. A shallow cap approaching the surviving sphere's original curvature supplies more of that restraint itself. The actual load transfer during depressurization still needs a staged structural calculation. Reserved closure seats, cutting access, handling attachments, and clearance for the old sphere's departure would make this much easier.

The [retirement study](retirement.md) works through the sequence and the closure-force estimates. Complete collar removal remains possible in principle, but requires constructing an independent replacement pressure-shell load path first.

## Why the next sphere gets larger

The transit argument supplies the reason. A connection that is modest compared with the sphere is structurally easier to accommodate, but it concentrates travel between two large populations into a limited opening. Dividing every expansion into many small pressure volumes introduces more of those bottlenecks.

If future demand can be anticipated, the next sphere can be built large enough to accommodate more of that future activity within one continuous atmosphere. People still need transit inside it, but more destinations can be reached without crossing a narrow inter-sphere connection. The size of the next sphere is therefore a planning decision informed by future population, jobs, and travel demand, rather than simply repeating the current module until its connections are overloaded. The [existing transit work](../transit/transit_argument/README.md) supplies the broader context; the specific collar bottleneck is an architectural argument here, not a newly computed traffic simulation.

Growing space industry supplies the complementary capability argument. Under the assumed exponential growth in industrial capacity, later construction projects can be substantially larger than the first. For geometrically similar pressure-sized shells, shell mass scales with volume, approximately as R³. If the material available for each successive project grows by a factor G, a radius increase of roughly G^(1/3) is compatible with that growth. The increasing spheres in the illustration represent this kind of progression, not expansion of shells that are already inhabited.

The reason for growing module size is thus anticipated demand and fewer transit bottlenecks, supported by growing construction capability. Heat removal remains subject to the design discussed in the earlier posts; it is not being offered as the reason to build progressively larger spheres.

## What this establishes

The resulting architecture has a simple progression: build a larger neighboring sphere for the next generation of demand, join it through a structural collar, and eventually retire the oldest end of the settlement through a construction operation. Most of each exterior remains available for heat rejection, and retirement does not require dismantling the collar that supports the surviving habitat.

The numerical collar results are still first-order estimates. Their local bending, pressure-stiffening corrections, and the transfer of loads to a retirement closure need further structural checks. Those qualifications belong with the estimates; they do not require this post to reopen the whole habitat's thermal, transit, and subsystem design.

The [scope and remaining structural checks](open_questions.md) and [publication notes](publication_notes.md) distinguish this post's claims from its supporting work.
