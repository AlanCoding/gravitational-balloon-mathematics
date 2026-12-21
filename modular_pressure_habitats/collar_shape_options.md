# Outward bow, strain match, or inward dimple?

**Yes: in a controlled comparison, changing hoop stiffness can produce either sign of local shell departure.** A more compliant hoop allows the opening to expand farther than the intact sphere would. A stiffer hoop restrains that expansion. The strain-matched hoop produces the intact membrane deformation without an extra local bow in the ideal model.

![Five hoop-restraint cases](illustrations/collar_stiffness_options.svg)

The diagram shows opening expansion at the top and a local shell-normal displacement profile at the bottom. These are different motions. The top outlines represent the opening edge, not the thickness or amount of ring metal. The bottom curves have the sphere's ordinary inflated shape subtracted: their dashed baseline is not an initially flat physical wall. Displacements are exaggerated.

## Why vary stiffness if the metal is the same?

The preferred finished joint should aim for compatible strain; the sweep illustrates what happens when it misses that target. It does not propose choosing an arbitrary hoop stiffness in service.

For the same Young modulus E, an equal-biaxial spherical membrane has circumferential strain (1 − ν)S/E, whereas a predominantly uniaxial hoop has strain T/(EA). Thus even using the same metal at the same nominal tensile stress does not match the strain. With ν = 0.3 and shell stress 180 MPa, the matched hoop stress is 126 MPa. A hoop at 180 MPa would extend about 43% more; one sized at the original 200 MPa strength limit needs about 59% more area to reach the matched 126 MPa state at the same required tension.

Section area changes extensional stiffness EA, and section shape changes bending stiffness EI. The ideal matched area is a design target, not a material property that two steel components automatically share. With proportional pressure loading and unchanged linear-elastic properties, the ideal match persists as pressure changes.

A **prepared rim and pressure cap** at a future growth site have a different load state from a completed two-sphere joint. The cap's intentional outward bulge is not the elastic shell departure plotted here. The prepared rim must be completed or adapted for the final neighbor and its loads; see the [connection sequence in the publication draft](BLOG_POST.md#preparing-and-making-the-next-connection).

## Define the two ends of the comparison

**No added hoop** means the two pressure shells still have a sealed, connected seam, but there is no added annular hoop cross-section. It does not mean an open hole to vacuum. The shell material must redistribute the loads. In the mathematical model this is the zero-ring-stiffness limit, with common edge displacement, compatible rotations, and balanced edge forces/moments. It is a comparison case, not a recommendation to build the service-pressure joint without reinforcement.

**Rigid hoop** is the interpretation used here for “100% hoop”: infinite extensional stiffness, so the opening cannot expand, and its edge angles are held. It does not mean the opening disappears. It is an ideal displacement constraint, not a proposed finite section.

**Strain-matched** is not “50% of the load.” The matched finite collar carries the entire radial restraint required by the undisturbed membrane solution. It has exactly the extension needed to remain compatible with the surrounding shells. A very rigid collar can actually develop a larger reaction by preventing their natural motion.

## What is held fixed

To isolate the effect of the hoop, both spheres have radius 10 km, the opening radius is 300 m, and both walls are uniform at 2.778 m. There is no thickness taper in this comparison. E = 200 GPa and ν = 0.3; all attachment loads are centered as in the underlying idealized model.

The applied test pressure is **1 kPa**, one hundredth of the earlier 100 kPa example. The physical wall thickness is unchanged. This keeps the unreinforced comparison in a small elastic response regime instead of extrapolating it to stresses well beyond the earlier 200 MPa limit. The equations remain first-order and omit geometric stiffening and local seam/fillet effects. These illustrations explain the deformation mechanism; they are not new service-pressure sizing results.

With equal spheres and equal uniform walls, symmetry suppresses the common ring-section rotation. The main varied quantity is therefore the hoop's extensional stiffness E_c A. This removes the unequal-sphere and taper effects present in the previous design study.

Let

```
k = (E_c A)/(E_c A)_matched.
```

The matched area is approximately 2,379.9 m² for this fixed geometry and material. The cases use k = 0, 0.5, 1, 2, and the rigid limit. Finite sections otherwise follow the existing rectangular-section convention.

## What the calculation says

The intact pressure-loaded opening would expand by 1.89 mm under the small test pressure. The intact spherical surface would move outward normally by 63 mm.

| Case | Opening expansion / natural expansion | Normal departure at the rim from the freely inflated sphere | Hoop force / matched hoop force |
|---|---:|---:|---:|
| No added hoop | 5.55 | +170.0 mm | 0 |
| Compliant hoop, k = 0.5 | 1.69 | +25.9 mm | 0.85 |
| Strain-matched, k = 1 | 1.00 | 0 | 1.00 |
| Stiffer hoop, k = 2 | 0.55 | −16.8 mm | 1.10 |
| Rigid limit | 0 | −37.3 mm | 1.22 |

Positive normal departure is toward vacuum; negative departure is toward the atmosphere, **relative to the freely inflated reference sphere**. The comparison uses the same far-field displacement reference for every case. A free rigid-body translation of the entire lobe is not counted as bowing.

An inward departure does not necessarily mean inward movement from the unpressurized shape. For example, the rigid-hoop case has approximately 63 − 37.3 = 25.7 mm of total outward normal displacement at the edge in this reference frame. It has moved outward, but less than the neighboring freely inflating shell, so its profile is locally indented relative to that sphere.

![Calculated normal displacement profiles](illustrations/collar_wall_profiles.svg)

The small reversal farther from the opening is part of the computed bending transition. “Bows outward” and “dimples inward” describe the dominant near-rim departure, not a guarantee that the displacement keeps the same sign everywhere.

## A useful mechanical interpretation

Think of the intact sphere as supplying a preferred edge expansion, not merely a fixed force. The collar and shell must agree on a common expansion:

- A compliant collar lets the edge move past its undisturbed position. The shell redistributes its stress and bows outward near the seam.
- A matched collar stretches with the sphere while supplying the required restraint. There is no extra bending disturbance in the ideal uniform-shell solution.
- An over-stiff collar holds the edge short of its natural expansion. The shell changes curvature to join that restrained edge, producing the inward departure.

There is a straightforward spring-like representation for this symmetric linear comparison. Write the combined outward shell reaction per unit circumference as

```
q_shell = q0 − K_shell(δa − δa0),
K_ring = E_c A/a²,
K_ring δa = q_shell.
```

Here δa0 is the undisturbed expansion and q0 is the reaction supplied by the matched hoop. K_shell is the effective radial stiffness of both shells subject to the stated axial/rotational conditions; it is obtained from the shell solution, not assumed from a flat bar. Then

```
δa = (q0 + K_shell δa0)/(K_ring + K_shell).
```

This captures the ordering: reducing ring stiffness increases opening expansion; increasing it reduces expansion. It does not replace the shell equations needed to determine the wall's curvature and stress.

## How this relates to the preferred structural collar

All finite hoops in the comparison are structural. “Structural” does not select one unique bow direction, and “strain-matched” does not mean flimsy. It means the load-bearing collar's elastic response is compatible with the shell.

The earlier practical example also changes wall thickness near the collar and joins unequal spheres. Those changes introduce their own displacement and rotational effects. Consequently, the simple sign map above should not be applied unchanged to arbitrary tapers, eccentric attachments, dissimilar materials, or thermal distortions. It answers the controlled question: what happens when hoop restraint alone is changed around otherwise identical spherical shells?

Nothing in the pictures requires pre-building the metal with a conspicuous bulge or dimple. The plotted shape is the elastic response of a nominally spherical shell. Deliberately shaping the unstressed transition would be another design choice, outside this comparison.

## Reproduce and check

Run `python collar_shape_figures.py` with the existing NumPy/SciPy dependencies. It writes both editable SVGs and [the numerical summary](collar_shape_results.json).

The new solver limits impose zero added radial ring reaction for the unreinforced seam and zero edge radial displacement for the rigid hoop. Tests compare those exact limits with very small and very large positive-area rings, verify the signs on either side of the strain match, and retain the existing force-balance, scaling, and matched-state checks. A finite-ring stress is deliberately not reported for either ideal limit.
