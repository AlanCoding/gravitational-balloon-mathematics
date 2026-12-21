# Directly docked spherical pressure habitats

[Repository topic index](../README.md) · [Bare-metal sphere](../bare_metal_sphere/README.md) · [Transit argument](../transit/transit_argument/README.md)

## Publication entry point

Start with **[Growing a Space Habitat One Sphere at a Time — main blog draft](BLOG_POST.md)**. It introduces the concept for new readers and consolidates growth, cooling, the internal collar, and retirement into a single narrative.

- [Scope and remaining structural checks](open_questions.md)
- [Publication notes and evidence map](publication_notes.md)
- [Growing-sphere SVG](illustrations/modular_growth.svg) and [renewal SVG](illustrations/modular_renewal.svg)
- [Connection construction sequence](illustrations/connection_sequence.svg) and [retirement sequence](illustrations/retirement_sequence.svg)
- [Thermal calculation for the illustrated growing chain](growth_view_factors.md)
- [Visual guide: outward bow, strain match, and inward dimple](collar_shape_options.md)

## Supporting analysis

**Quantitative follow-up:** [An elastic internal collar](collar_model.md) defines a collar section, derives the coupled shell/ring equations, and estimates local thickening versus opening and sphere size. It includes [numerical results](collar_results.md) and simple editable SVG diagrams. The notes below are the earlier qualitative and equilibrium background.

**End-of-life construction:** [Retiring and recycling one attached sphere](retirement.md) works through a permanent closure, controlled load transfer, and shell separation while leaving the collar with the surviving habitat. It includes cap estimates and an SVG sequence.

Working notes, 2026-12-20. This studies stationary, material-supported pressure shells containing rotating cylinders with nested flow dividers. The common atmosphere is in microgravity. There is no gravitational support of the pressure envelope.

The growth concept is to build a new, potentially larger sphere beside an existing sphere and permanently join them. The intended geometry is **directly adjoining spheres with a shared opening and atmosphere-side reinforcement**, not a long transfer tube or a sphere enclosing an earlier sphere.

The immediate structural question is what happens **in the solid shell surrounding the penetration**, even when an adequate circumferential restraint is provided.

![Internal collar section](illustrations/collar_section.svg)

## What the shell material experiences

An intact thin sphere under uniform pressure above vacuum, p, has approximately equal tensile stresses in two surface directions:

```
N_s = N_phi = p R / 2          membrane force per unit length [N/m]
sigma_s = sigma_phi = p R / (2t)
```

Here s is the meridional direction, running toward the opening, and phi runs around the opening. Thickness is t. These are far-field results; they are not the peak stresses at a penetration.

At the joint, four effects need to be distinguished:

1. **Membrane redistribution.** Removing a cap interrupts the existing load path. A collar supplies a replacement, but the surrounding shell still has to deliver its force into that collar. Circumferential and meridional stresses become unequal and spatially varying.
2. **Discontinuity bending.** The two shells and collar would generally expand and rotate differently if allowed to respond independently. Because they are joined, they must satisfy displacement and rotation compatibility. The interface therefore transmits bending moments and transverse shear as well as membrane force. This occurs under pressure alone; external docking maneuvers are not needed to produce it. Classical shell-junction analysis explicitly solves these compatibility forces and moments [2].
3. **Attachment eccentricity.** Atmosphere-side reinforcement is a coherent choice. However, if the transferred force acts away from the shell midsurface, that offset introduces a moment. For force per unit circumference n and eccentricity e, the additional moment per unit circumference is of order m = n e. Being inside the atmosphere does not eliminate this mechanical effect. An integral, smoothly blended collar can distribute the transfer; a narrow pad or abrupt attachment does not automatically do so.
4. **Local notch stresses.** Fillet geometry, weld toes/roots, abrupt thickness changes, and small corner radii add local concentrations. An ideal sharp re-entrant corner can produce a singular elastic peak. A mesh-dependent peak at such a corner is not a physical material stress prediction.

The face stresses in an ordinary thin-shell region, in either surface direction, can be written approximately as:

```
sigma_inner,outer = N/t +/- 6M/t^2
```

M is the bending moment per unit width, with the sign convention determining which face receives the plus sign. Thus a wall that looks acceptable using its average tensile stress N/t can have a substantially higher tensile stress on one face. If bending is sufficiently large, the other face can become locally compressive. Within the thick collar, fillet, or weld itself, a three-dimensional stress model is more appropriate than this thin-shell formula.

**“Pinching” is therefore not a complete description.** The expected pressure-only disturbance is a combination of tensile stress concentration, local flexure, and shear transfer. Local yielding or cracking can occur without the entire sphere collapsing or the opening simply being squeezed shut. Compression, contact crushing, and local instability are possible in particular details/load cases, but are not an inevitable consequence of joining two spheres.

Putting more metal in the collar is not sufficient by itself: it changes stiffness as well as strength, and can move the largest stress into the adjacent thinner shell. The transition region needs to be part of the design. Published nozzle/sphere work treats reinforcement geometry and local stresses explicitly [3]; it is relevant precedent, not a ready-made solution for this two-sphere joint.

## How local is the disturbance?

A useful thin-shell bending length scale is

```
ell ~ sqrt(R t)
```

with coefficients depending on Poisson ratio, geometry, and the definition of decay distance. This is an order-of-magnitude bending-disturbance scale, not an exact reinforcement width. Opening radius a also matters: stress redistribution around a hole is not controlled by ell alone. Near a small polar opening the axisymmetric geometry must be retained rather than assuming a straight, infinitely long shell edge. Classical guidance for isolated spherical nozzles also uses separation distances proportional to sqrt(R t) [3].

For illustration only, take p = 100 kPa, R = 10 km, and nominal membrane stress = 200 MPa. Then t = 2.5 m and sqrt(R t) is about 158 m. A 100 m-radius opening can therefore disturb a substantial surrounding region. This example does **not** establish the required reinforcement width or an allowable peak stress. The 200 MPa value is an assumed design parameter, not a selected material qualification.

## Direct contact does not require a long tube

Exactly tangent mathematical spheres meet at a point. A finite passage requires local shaping, removal of small caps, or a short built-up joint. That alteration can be tiny compared with the sphere dimensions.

For complete spheres tangent on their centerline, their surface separation at transverse radius a is

```
gap(a) = R1 - sqrt(R1^2-a^2) + R2 - sqrt(R2^2-a^2)
       ~ (a^2/2) (1/R1 + 1/R2), for a << R1,R2.
```

With R1 = 10 km, R2 = 20 km, and a = 100 m, this is only about 0.75 m. Alternatively, truncated spherical surfaces can share a rim at center separation sqrt(R1^2-a^2) + sqrt(R2^2-a^2). These are nominal midsurface geometries; a real finite-thickness joint requires additional shaping. Neither construction requires a long transfer tunnel.

The diagram uses truncated spheres and a schematic internal annular collar. It exaggerates the opening and omits the fillet detail. It is **not** a stress contour or a proposed sharp-corner fabrication detail.

## Two useful equilibrium checks, not a stress solution

Cut the joined assembly across the opening. Uniform pressure on either lobe gives an axial separating force

```
F = p pi a^2
```

even with equal pressure on both sides. This is the projected-area resultant on the lobe's remaining shell, not a pressure difference across an imaginary internal door. A closed isolation door under unequal pressures is a separate load case, F_door = delta_p pi a^2.

For an ideal spherical membrane ending at an opening, define theta by sin(theta) = a/R. Its meridional tension has an outward radial component per unit circumference N_s cos(theta). An ideal separate ring replacing that restraint requires circumferential tensile force

```
T_one_shell = a N_s cos(theta)
            = (p R a / 2) sqrt(1-a^2/R^2).
```

For a shared ring directly joining two ideal truncated spherical membranes at common pressure, the outward radial contributions add:

```
T_shared = (p a / 2) [sqrt(R1^2-a^2) + sqrt(R2^2-a^2)].
```

The opposing axial components balance through the connection. The ring is in hoop tension because both shells pull its circumference outward. An integrated collar and adjacent shell can share this restraint through membrane and bending action. Consequently, dividing T by an allowable stress gives only an **equivalent ideal tensile area**, not a finished collar size, attachment stress, or proof against failure. The per-sphere areas in results.md must be added for the ideal shared-ring interpretation.

If instead the transition is made as a smooth shell with a concave meridian, local membrane normal equilibrium at a circular throat gives

```
N_phi/a - N_s/rho = p
N_phi = p a + (a/rho) N_s
```

where rho is the magnitude of the concave meridional curvature radius. For tensile N_s, tighter concave curvature demands additional hoop tension. This is a membrane interpretation of a smooth waist; it does not supply the omitted bending solution at an abrupt collar junction.

## The next structural calculation

For pressure alone and coaxial circular openings, an axisymmetric model can directly address the material-stress question without modeling the entire internal city. Start with both spherical shells, an internal collar, finite fillets, and gradual thickness transitions. Use axisymmetric solid elements in the joint region; retain enough surrounding shell to check boundary independence.

Sweep opening radius, both sphere R/t ratios, collar stiffness, inward offset, blend radius, and reinforcement taper length. Report meridional and hoop membrane stresses, bending stresses on both faces, local equivalent stress, deformation, and load-transfer shear. Check convergence with mesh refinement and surrounding-shell extent. Separate local notch peaks from membrane-plus-bending stresses, and add elastic-plastic analysis if the elastic peaks imply yielding. A plotted color contour without these checks would be misleading.

Only after that pressure-only baseline should additional cases be introduced: relative acceleration, bending and torsion between modules, thermal expansion mismatch, pressure imbalance, joint construction sequence, and loads transmitted by internal rotor supports. Nonaxisymmetric docking loads need a broader model. Multiple openings also need a check for interacting disturbed regions.

No finite-element stress solution has been performed in this folder. The equations and code establish baseline loads and thermal geometry, not a validated joint design.

## Thermal modularity: initial geometric check

The adjacent [bare-metal-sphere study](../bare_metal_sphere/README.md) supplies the context, but docking adds mutual radiation interception. The lost sky view is larger than the physical docking footprint.

[Numerical results](results.md) and [machine-readable results](results.json) use cosine-weighted ray tracing from uniformly sampled points on complete spheres. The first sphere hit is counted, avoiding double counting in clusters. This follows the diffuse view-factor definition [4]. It omits local truncation, collars, supports, and passages, so it is a small-port baseline rather than an exact model of the structural diagram.

For equal-temperature black surfaces in a cold environment:

```
Q_cluster = sigma_SB (T^4 - T_space^4) sum_i [A_i F_i,space]
retained_fraction = sum_i [A_i F_i,space] / sum_i A_i
```

At equal temperature, inter-sphere exchange has zero net transfer; surfaces viewing one another do not provide the same net rejection as surfaces viewing cold space. For gray or reflective bare metal, multiple reflections require a radiosity/ray-reflection model. Simply multiplying the black-surface result by emissivity is not generally an exact treatment. Unequal surface temperatures and internal heat transport also change the problem.

![Radiation retained by different sphere arrangements](illustrations/radiation_retained.png)

The initial calculation gives about 7.5% loss for two equal touching spheres, 10.1% for three in a straight chain, 11.3% for four in a straight chain, and 22.1% for four in a compact tetrahedron. Thus a modest penalty is plausible, but it depends on arrangement. A radius-1 sphere beside a radius-2 sphere loses much more of its own radiation capacity than the larger sphere does; the cluster average hides this asymmetry.

Adding modules adds useful radiating area. Making the next module larger still has the original surface-to-volume constraint: at fixed surface heat flux, total heat capacity scales as R^2 and allowable heat production per unit volume scales as 1/R. Pressure-sized wall thickness also grows with R for fixed stress, affecting conduction. Docking does not remove these individual-module limits.

## Reproduce

From the repository root:

```sh
cd modular_pressure_habitats
python -m pip install -r requirements.txt
python -m unittest discover -s . -p 'test_*.py' -v
```

The 14 tests cover the geometric radiation calculation and the elastic collar,
including force balance, strain matching, stiffness limits, and scaling. These
checks validate properties of the stated models, not a finished joint design.

Run the relevant script from this folder to regenerate its checked-in outputs:

| Command | Outputs |
|---|---|
| `python analyze.py --samples 1000000` | Initial load/radiation tables (`results.json`, `results.md`) and two PNG diagrams |
| `python collar_report.py` | Collar sizing tables and section, stress, and scaling SVGs |
| `python collar_shape_figures.py` | Controlled stiffness-comparison JSON and two SVGs |
| `python retirement_estimates.py` | Closure estimates JSON and retirement-sequence SVG |
| `python publication_figures.py` | Growth, connection, renewal, and heat-path SVGs; growing-chain view-factor JSON and Markdown |

The publication draft and explanatory Markdown studies are hand-maintained.
Generated tables and figures are retained so readers can inspect results without
running the solvers. Monte Carlo intervals describe sampling error only, not
modeling uncertainty. SVGs are editable vector figures; the two earlier PNGs are
also drawn from code. No generated concept art is used in this study.

## Sources

1. [Bare Metal Sphere Habitat, February 2026](https://gravitationalballoon.blogspot.com/2026/02/bare-metal-sphere-habitat.html). The direct page could not be retrieved by the browser tool; indexed February archive excerpts and this repository's existing bare_metal_sphere material supplied context.
2. [Theoretical Elastic Stress Distributions Arising from Discontinuities and Edge Loads in Several Shell-Type Structures](https://ntrs.nasa.gov/archive/nasa/casi.ntrs.nasa.gov/19980223076.pdf). Primary shell-junction analysis of compatibility, edge moments, and shear.
3. [Evaluation of Experimental and Theoretical Data on Radial Nozzles in Pressure Vessels](https://ntrs.nasa.gov/citations/19680021106), NASA-CR-95896 / TID-24342. Relevant established treatment of spherical openings, reinforcement, and stress distributions. Its design rules are not claimed to apply directly to the proposed shared-ring geometry.
4. [NASA / University of Maryland spacecraft thermal lecture, 2023](https://ntrs.nasa.gov/api/citations/20230001953/downloads/ENAE%20691%20Spring23%20Thermal%20Cottingham.pdf), view-factor discussion. Basis for the diffuse geometric interpretation; numerical values here are newly computed, not quoted from this source.
