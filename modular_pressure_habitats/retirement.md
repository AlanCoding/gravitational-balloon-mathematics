# Retiring one sphere without dismantling its neighbor

This is a proposed one-time construction and recycling operation, not a reusable docking system. Assume the 10 km sphere is retired while the 20 km sphere remains occupied and pressurized. The reference connection has a = 300 m, p = 100 kPa, and the 30 m × 75 m internal collar from [the collar model](collar_model.md).

**Preferred architecture: leave the complete collar with the surviving habitat, install a permanent pressure closure, and cut the retired shell outside its collar attachment.** The collar then becomes the frame of a closed construction opening. It need not be disassembled to recover nearly all the old sphere.

![Retirement sequence](illustrations/retirement_sequence.svg)

## A plausible construction sequence

1. **Clear the work volume and redirect services.** Recover useful internal machinery, stop or remove the rotating cylinders that will be dismantled, and disconnect shared utilities through planned isolation points. Oversized components can remain for later dismantling; they need not all fit through the opening. Install temporary handling fixtures with independent attachments to both spheres. These will control relative movement and the last mechanical connections, not replace the permanent collar in ordinary service.
2. **Build a closure in the existing atmosphere.** Assemble a welded or otherwise permanently joined dome from segments on a prepared collar seat. Equal pressure on its two sides makes this a construction job without full differential pressure during assembly. Provide small closable access/service penetrations where useful; no giant moving door is needed. The dome projects toward the old sphere, so pressure from the retained habitat subsequently loads it primarily in tension.
3. **Transfer pressure and mechanical loads gradually.** Recover the old atmosphere into other volumes or storage. As its pressure falls, the dome takes increasing differential pressure and the old shell loses its pressure-supported tension. Verify the new pressure boundary and monitor the collar/transition deformation. The previous equal-pressure, two-sphere stress calculation does not certify this stage.
4. **Cut the old shell, leaving the hoop continuous.** Choose a circular cut outside the collar's envelope and the material needed for the surviving attachment. Leave a short old-side skirt rather than machining deep into the collar. Remove shell sectors or cut progressively while temporary fixtures and adjustable ties carry the remaining mechanical reactions. Zero old-side pressure does not imply zero force in the remaining attachment: elastic incompatibility and handling loads can persist. Confirm transfer of those reactions before removing the final connections.
5. **Move the retired body away and dismantle it in controlled pieces.** An external handling frame, paired tugs, or adjustable construction booms establish clearance. The old shell now has a large open end and no need for another pressure cap if it is going directly to recycling. Capture panels before severing them; recover plate stock and components first, then remelt material where useful. A lightly loaded internal frame can maintain useful geometry as the unpressurized shell is progressively opened. Gas inventory and rotor angular momentum are managed during preparation rather than left to the separation itself.

These are functions required of the construction system, not a claim that a current commercial system exists at this scale. NASA's [ISAM overview](https://www.nasa.gov/isam/) provides the broader servicing/assembly/manufacturing context; this habitat-scale process and sequence are speculation.

## What the collar changes at retirement

| Question | Consequence for the construction design |
|---|---|
| Must the massive collar be cut through? | No. Retain the full hoop and cut the old shell attachment instead. |
| Does closing the opening unload the collar? | Not generally. The retained sphere still pulls on it, and the cap supplies a new edge load. |
| Could it physically trap the old sphere? | Yes, if the chosen cut leaves a smaller hole than the retained collar/flanges. Make the old-side cut opening clear the complete retained envelope, with movement margin. |
| Does a cap seat at either axial end work equally well? | No. A load transferred far from the existing shell/collar plane adds a bending lever arm. Reserve a seat near the intended load-transfer plane and calculate the actual eccentricity. |
| Is more collar metal always helpful after separation? | No. Removing one sphere changes stiffness matching. A previously suitable ring can become too stiff or too compliant for the new shell/cap pair. |
| Does every part of the collar have to be recycled? | No. Retaining it is a small material penalty relative to the old shell, and it remains useful structure. |

The geometric clearance issue is avoidable: the retired body need not slide over an unchanged narrow bore or be threaded off a protruding flange. Enlarge the sacrificial cut in its own shell. The retained dome must also fit through that cut's swept clearance as the old body moves away. This is a reason to reserve cutting access and an unobstructed departure direction, not a reason to make the entire collar a release mechanism.

## The closure is large, but its basic pressure load is straightforward

For an effective closure-seat radius a,

```
F_closure = Δp πa².
```

At a = 300 m and Δp = 100 kPa, this is **28.27 GN**. This is the same projected-area scale as the original connection's axial pressure thrust; it is not pressure times a hemisphere of the entire habitat.

For a spherical cap of rise f toward the retired volume, define its curvature radius C:

```
C = (a² + f²)/(2f),                  0 < f ≤ a,
t_cap = Δp C/(2S_cap),
surface area = π(a² + f²).                                  (1)
```

The axial force is independent of cap rise, but the cap's radial force on the collar is not. In a membrane idealization, the cap pulls radially inward with force per unit circumference

```
q_cap = Δp sqrt(C²−a²)/2 = Δp(a²−f²)/(4f).                 (2)
```

After the old side is evacuated, an otherwise undisturbed retained sphere would pull outward with

```
q_keep = p sqrt(R_keep²−a²)/2.
T_ring,ideal = a(q_keep − q_cap).                           (3)
```

The signs matter. A shallow cap helps supply the radial restraint formerly needed at the opening. A hemisphere has q_cap = 0 and leaves that radial restraint to the collar.

With S_cap = 180 MPa and a steel-like density of 7,850 kg/m³:

| Closure | Rise into retired volume | Membrane thickness | Membrane mass | Ideal net ring tension |
|---|---:|---:|---:|---:|
| Hemisphere | 300 m | 0.083 m | 0.370 million tonnes | 300 GN |
| Shallow dome | 30 m | 0.421 m | 0.943 million tonnes | 278 GN |
| Uniform-membrane strain-match reference | 40.25 m | 0.316 m | 0.714 million tonnes | 283.5 GN |
| Restore original 20 km curvature | 2.250 m | 5.556 m | 12.33 million tonnes | Approximately zero |

These are pressure-membrane estimates only, excluding joints, stiffeners during construction, shielding, and local bending. They use an effective 300 m seat radius; the earlier collar's approximate 285 m clear bore is not silently substituted for that seat. A final seat design determines the exact loaded area.

### Why the 40 m-rise reference is interesting

Retain the existing A = 2,250 m² collar rather than removing material from it. In the uniform-membrane reference state, the desired circumferential strain is

```
epsilon_free = (1−ν)S0/E = 0.00063.
```

The required cap edge restraint to match that ring is

```
q_cap,target = q_keep − E_c A epsilon_free/a.               (4)
```

Here it is about 54.89 MN/m. Substituting into (2) gives f ≈ 40.25 m. The resulting collar mean hoop stress is 126 MPa, matching the reference strain. This shows that **cap geometry is an additional adjustment available at retirement**; re-machining the collar is not the only way to obtain compatible deformation.

This is not a solved retirement configuration for the existing thickened shell. The actual 3.79 / 7.58 m landing and taper change the stiffness, as do the cap attachment and its rotational behavior. The 40.25 m value is an analytical starting geometry for that next calculation, not a certified cap rise. It deliberately uses the same uniform-membrane benchmark that checked the original collar model.

## Why leaving the collar behind is reasonable

The existing collar's approximate volume and mass are

```
V_ring = 2πa A = 4.24 million m³,
M_ring ≈ 33.3 million tonnes.
```

The 10 km-radius old sphere's ordinary 2.778 m pressure shell contains approximately **27.4 billion tonnes** of the same material. The collar is therefore about **0.12%** of that old shell mass. This comparison excludes both spheres' local reinforcement and any retained skirt, but makes the scale clear: leaving the collar is compatible with recovering almost all the retired sphere's shell material.

The existing collar should not be treated as scrap merely because the old atmosphere is gone. Its initial mean-hoop elastic strain energy alone is about 255 GJ in the preceding model, and a surviving pressurized shell can continue to load it. The useful construction distinction is to cut an unloaded/restrained old attachment, not to open the loaded hoop.

The old shell's free pressure-contraction scale is about 6.3 m in radius for the stated working stress and modulus. Actual motion while attached will differ, but this gives the handling fixtures a displacement scale to accommodate as the gas is recovered. Pressure loss also removes tensile stiffening, so the recycling operation uses a construction frame rather than assuming the unpressurized shell retains its service behavior.

## If a clean spherical wall is eventually wanted

There is a second, more extensive project: build a pressure-bearing patch that restores the retained sphere's original curvature and **splices directly into its shell**, bypassing the old collar. For R_keep = 20 km and a = 300 m, that curvature has only a 2.25 m rise, but needs roughly the ordinary 5.56 m shell thickness at 180 MPa. A wider splice beyond the old reinforcement would have its own radius and dimensions.

In the ideal membrane force balance, a same-curvature patch supplies exactly the missing inward radial edge force. However, zero net required ring force in equation (3) does **not** prove an already-attached collar is stress-free: it can still constrain elastic deformation. Restore the independent continuous pressure-shell load path, transfer and verify the loads, then remove the collar in restrained sections. Simply attaching a cap to the old ring and sawing the ring apart is not this operation.

This is how the collar can be completely recycled if desired. It requires reconstructing the pressure boundary, but no fundamental geometric obstacle prevents it. For a once-in-a-lifetime retirement, retaining the collar and a closed port is the less elaborate option.

## Small provisions worth including in the original construction

- A documented closure-seat and splice region near the intended load-transfer plane, available for end-of-life use.
- An accessible, sacrificial old-side shell cutting zone, outside the material that must remain with the pressure closure and surviving shell.
- Construction attachment points for a temporary restraint frame, jacks, inspection equipment, and section-handling robots.
- A place to retain a small airlock/service penetration after the large passage is sealed.
- Utility routing and a departure envelope that do not force cuts through the permanent collar.

If either sphere may eventually be retired, reserve these provisions on both sides. They are passive construction features; the concept does not require a giant operational latch or routinely exercised pressure door.

## Remaining collar-specific calculation

The next structural analysis is a staged extension of the existing model: retained sphere pressure fixed, old pressure reduced from p to zero, cap differential pressure increased from zero to p, and the old attachment then removed. It should include the existing taper, cap curvature, real attachment eccentricity, and the temporary construction supports. It must check the intermediate states and the final capped state, not just the initial equal-pressure pair. The original model's geometric-stiffness and local-junction limitations still apply.

The present work establishes a plausible construction concept, closure force/mass scales, a cap-shape lever for collar compatibility, and a practical reason to leave the collar in place. It does not claim that the entire pressure-transfer sequence has already been stress-verified.

## Reproduce

Run `python retirement_estimates.py` in this directory. It writes [the numerical estimates](retirement_estimates.json) and the editable SVG, and checks cap axial-force balance, the hemispherical radial-force limit, the strain-matching reference, and the original-curvature cancellation. The prior `collar_results.json` supplies the existing collar stress used only for the stored-energy estimate.
