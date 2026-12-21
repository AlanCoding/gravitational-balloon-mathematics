# An elastic internal collar: a quantitative first model

This replaces an unspecified “reinforce the opening” argument with a particular cross-section, an elastic ring model, and coupled axisymmetric shell equations. The equations are analytical; the variable-thickness boundary-value problem is solved numerically. No three-dimensional finite-element model or empirical stress-concentration factor is used.

**Main result for the example below:** the local shell-thickness multiplier is 1.054, 1.365, and 2.611 for opening radii of 100, 300, and 1,000 m. These numbers belong to the specified collar and taper. They are not universal multipliers for spherical penetrations.

There is also an exact analytical special case: if the collar is sized to match the intact spheres' circumferential strain, the ideal model requires no additional shell thickness. Thus compatibility, rather than just missing area or collar strength, is central to the problem.

![Internal collar section](illustrations/collar_section.svg)

## 1. Geometry and chosen design

Two stationary spherical pressure shells have radii R1 and R2, pressure p above vacuum, and a common circular attachment radius a. Remove small caps so their nominal midsurfaces meet at that circle. There is no long connecting tube. The center separation before pressurization is sqrt(R1²−a²) + sqrt(R2²−a²). Translating one complete lobe changes this separation without straining the lobe, so the model does not impose an artificial axial displacement constraint between their distant parts.

Use one continuous internal annular collar of rectangular section:

- radial width w = ηa, with η = 0.1;
- axial depth h, shared between the interiors of the two lobes;
- cross-sectional area A = wh;
- second moment I = wh³/12 for variation of hoop stress across the axial depth.

Here a is the mean/load-transfer radius in the thin-ring approximation. A section centered radially at a reduces the clear passage radius to approximately a−w/2. The shell attachment is collapsed to that mean circle. The sketch exaggerates the local shaping; a real solid cross-section must be blended into the shell and close the vacuum-side cleft. Most of its axial depth is in the common atmosphere. A 75 m-deep block occupying part of both interiors is not a 75 m-long external corridor.

The ring model assumes plane cross-sections and linear hoop strain across h. It resolves overall extension and rotation of the collar section, but not stress concentrations at the shell/collar blend. We use centered load transfer: radial force is delivered at the ring's axial centroidal plane. An eccentric, one-sided lap attachment would be a different model.

For a first collar area, choose its nominal hoop stress limit S_c:

```
A_strength = p a (R1 + R2) / (2 S_c).                         (1)
h = p (R1 + R2) / (2 η S_c).                                (2)
```

Equation (1) uses the small-opening membrane load, deliberately before allowing the shells to redistribute their loads. Actual ring force is then solved, not fixed to this estimate. Equation (2) shows that, with w proportional to a, the collar depth is independent of opening radius. The exact intact-membrane load contains sqrt(R_i²−a²) rather than R_i.

## 2. Numerical example and thickness estimate

The assumed material parameters are steel-like illustrative values, not a material qualification:

| Input | Value |
|---|---:|
| R1 / R2 | 10 km / 20 km |
| Pressure p | 100 kPa |
| Shell and collar E | 200 GPa |
| Shell Poisson ratio ν | 0.30 |
| Ordinary-shell working stress S0 | 180 MPa |
| Shell equivalent-stress limit S | 200 MPa |
| Collar equivalent-stress limit S_c | 200 MPa |

The ordinary wall thicknesses are

```
t0_i = p R_i / (2 S0) = 2.778 m and 5.556 m.                (3)
```

The 180 MPa working stress is intentional: the unmodified shell has 10% stress reserve relative to the 200 MPa limit. These are therefore slightly thicker ordinary walls than the earlier 200 MPa membrane-only example. The reserve must be stated; quietly sizing the whole sphere exactly at its limit would change the reinforcement problem.

Use a common local thickness multiplier λ for both spheres. The following values are the smallest acceptable λ found within the prescribed profile family, including the ring's overall stress check:

| Attachment radius a | Collar section w × h | λ | Local t1 / t2 | Increase over ordinary wall |
|---|---|---:|---|---:|
| 100 m | 10 m × 75 m | 1.054 | 2.927 m / 5.855 m | 5.4% |
| 300 m | 30 m × 75 m | 1.365 | 3.791 m / 7.581 m | 36.5% |
| 1,000 m | 100 m × 75 m | 2.611 | 7.252 m / 14.504 m | 161.1% |

For the 300 m case, the ring's mean hoop stress is about 155.2 MPa, its bending contribution about 3.36 MPa, and its estimated maximum equivalent stress about 158.3 MPa. The surrounding shell, not gross collar stress, sets λ in this example.

### Where that extra thickness goes

Let s measure meridional distance from the opening. For each sphere define

```
L_i = sqrt(R_i λ t0_i).
t_i(s) = t0_i [1 + (λ−1) f(s/L_i)],                        (4)
```

where

```
f(x) = 1                                      for 0 ≤ x ≤ 1,
       0.5 [1 + cos(π(x−1)/3)]                for 1 < x < 4,
       0                                      for x ≥ 4.
```

This is a constant-thickness landing followed by a smooth cosine taper. Its dimensions are a design choice, not an inferred universal decay distance. For the 300 m opening, the landing lengths are approximately 195 m and 389 m; the entire modified regions extend approximately 779 m and 1,558 m along the two shells. Changing the taper changes the answer and requires resolving the same equations.

![Calculated stress profile](illustrations/collar_stress.svg)

The plotted stress is the maximum equivalent stress through the shell wall, including membrane, bending, and an approximate parabolic transverse-shear distribution. It is not the unresolved local fillet stress.

### Does a structural collar bend or distort the surrounding sphere?

Generally, yes: compatibility with a load-bearing collar produces local elastic curvature changes and bending stress. A solid collar is not a promise of a moment-free shell edge. The model begins with a nominally spherical midsurface and changes the wall thickness near the opening; it does not prescribe a large built-in bow or bulge.

For the 300 m-opening reference case, the computed maximum meridional bending contribution to face stress, |6M_s/t²|, is about 77 MPa in the smaller sphere and 52 MPa in the larger one. Thus bending is explicitly present in the reported thickness result. These maxima occur at their own locations and should not be added indiscriminately to other separately reported maximum stresses. The calculated maximum local rotations are approximately 0.42° and 0.25°, respectively, within the existing first-order model.

The locally thicker wall is a construction choice to carry those combined loads. It does not thicken itself under pressure. Keeping the nominal spherical midsurface while increasing thickness is the model's centered reinforcement idealization; placing all added metal on the atmosphere side changes the midsurface/load eccentricity and requires a corresponding model adjustment.

There is no inevitable minimum bow associated simply with the word “structural.” The matched uniform-shell solution in section 3 has zero edge-bending disturbance while its collar still carries hoop tension. Ordinary mismatch produces bending; matching the necessary displacements and rotations can remove that disturbance in the ideal case. Real fillet and attachment effects remain outside that benchmark.

## 3. Closed-form result: matching the collar to the spheres

For an intact spherical membrane,

```
N_s = N_phi = N0 = pR/2,
sigma_s = sigma_phi = S0,
epsilon_phi = (1−ν) S0/E.                                  (5)
```

Thus the opening circle's natural radial expansion is

```
δa_free = a (1−ν) S0/E.                                    (6)
```

This is the same for both spheres when their wall thicknesses scale with R and they share E, ν, and S0. Different sphere radii alone do not cause incompatible opening-circle expansion.

At the opening, sin θ_i = a/R_i. The intact membrane would pull the collar radially outward with force per unit circumference

```
q_i0 = (pR_i/2) cos θ_i.
T0 = a(q_10 + q_20).                                       (7)
```

An elastic hoop with area A and modulus E_c expands by

```
δa_ring = a T0/(E_c A).
```

Matching (6) gives the exact undisturbed solution of this idealization:

```
A_match = a(q_10 + q_20) E / [E_c (1−ν) S0].                (8)
```

With equal moduli and small openings,

```
A_match / A_strength ≈ S_c / [(1−ν) S0].                   (9)
```

For the stated values, this ratio is about **1.587**. At a = 300 m, A_strength = 2,250 m², whereas A_match ≈ 3,570.6 m². Keeping w = 30 m gives h ≈ 119.0 m. The matched collar's mean hoop stress is 126 MPa. Both shells then retain their uniform 180 MPa membrane state, their edge bending moments vanish, and λ = 1 is sufficient **within the model**.

This is a useful analytical design trade: more collar area can remove the shell disturbance by matching elastic strain. It is not a claim that an actual sharp joint has zero local stress concentration. Pressure acting directly on the finite collar, transverse Poisson effects within it, and the local attachment shape are neglected in this exact special case.

## 4. The shell equations used away from that match

This section specifies the model completely so the reported thickening is reproducible.

For each shell let θ increase away from the opening, s = R(θ−θ0), and r = R sin θ. Let u be tangential displacement along increasing θ, w_n be outward normal displacement, and β = u/R − dw_n/ds. To avoid confusion, w_n here is shell displacement; w in sections 1–3 is collar width. Let c = cot θ/R.

Use the leading-order linear thin-shell strains and curvature changes

```
epsilon_s   = du/ds + w_n/R,
epsilon_phi = c u + w_n/R,
kappa_s     = dβ/ds,
kappa_phi   = c β.                                         (10)
```

The elastic stiffnesses and resultants are

```
C = E t/(1−ν²),             D = E t³/[12(1−ν²)],
N_s   = C(epsilon_s + ν epsilon_phi),
N_phi = C(epsilon_phi + ν epsilon_s),
M_s   = D(kappa_s + ν kappa_phi),
M_phi = D(kappa_phi + ν kappa_s).                           (11)
```

The six first-order differential equations solved are

```
u'   = N_s/C − ν(cu + w_n/R) − w_n/R,
w_n' = u/R − β,
β'   = M_s/D − νcβ,
N_s' = c(N_phi − N_s) − Q/R,
M_s' = c(M_phi − M_s) + Q,
Q'   = (N_s + N_phi)/R − p − cQ.                           (12)
```

Primes denote d/ds. Q is transverse shear force per unit length. The equilibrium equations can be derived by varying

```
2π ∫ r { 1/2 [N_s epsilon_s + N_phi epsilon_phi
              + M_s kappa_s + M_phi kappa_phi] − p w_n
          + Q(w_n' − u/R + β) } ds.                        (13)
```

In (13), the constitutive relations are substituted into the quadratic strain energy before variation; Q is a constraint multiplier enforcing the rotation/displacement relation. This makes the shear and moment signs in (12) checkable rather than relying on an unexplained shell formula.

## 5. Coupling the two shells to the solid hoop

At each shell edge:

```
δa_i = u_i cos θ_i + w_ni sin θ_i,
q_i  = N_si cos θ_i + Q_i sin θ_i.                         (14)
```

The axial force condition is

```
N_si sin θ_i − Q_i cos θ_i = p a/2.                        (15)
```

Multiplying by 2πa gives pπa². This condition matters: fixing N_s = pR/2 at the disturbed edge while also inventing a shear force would generally violate axial equilibrium.

The ring's radial compatibility and force balance are

```
δa_1 = δa_2 = δa,
δa = a²(q_1+q_2)/(E_c A).                                 (16)
```

For the rotational condition, define a global small collar-section rotation ψ such that β1 = −ψ and β2 = ψ. A rotated section develops a hoop-strain gradient of magnitude ψz/a across its axial coordinate z. Its additional strain energy per unit circumferential length is E_c I ψ²/(2a²). Hence

```
K_ring = E_c I/a²,
β1 + β2 = 0,
M_s2 − M_s1 = K_ring ψ.                                   (17)
```

Equations (16) and (17) derive collar displacement and rotation from its dimensions. The main result does not assume an infinitely rigid collar or arbitrarily assign an edge moment. Opposite local shell-coordinate conventions explain the minus sign between the two moments.

As comparison models, the code can instead impose β_i = 0 (angle held) or M_si = 0 (moment-free attachments). These are sensitivity cases, **not guaranteed upper and lower bounds** on every possible joint. A moment-free attachment would need deliberate rotational compliance and is not equivalent to an ordinary integral collar.

At the remote ends of both modeled shell regions, the boundary values are those of the intact sphere:

```
u = 0,   w_n = (1−ν) S0 R/E,   β = 0.                      (18)
```

The default modeled length is 12L_i. Independent rigid translation of each lobe is a displacement reference choice and does not change its stress. A longer-domain check uses 18L_i.

## 6. Stress criterion and numerical sizing

At thickness coordinate ζ ∈ [−1,1], estimate

```
sigma_s   = N_s/t + 6ζ M_s/t²,
sigma_phi = N_phi/t + 6ζ M_phi/t²,
tau       = 1.5(Q/t)(1−ζ²),
sigma_eq  = sqrt(sigma_s² − sigma_s sigma_phi + sigma_phi² + 3tau²). (19)
```

The shell calculation samples 4,001 meridional locations and 41 through-thickness positions, including the faces and midsurface. The reported maximum is therefore a well-resolved sampled maximum, not an exact algebraic maximum over the continuous domain.

The ring's mean and bending hoop stresses are

```
sigma_ring,mean = a(q1+q2)/A,
sigma_ring,bend = E_c |ψ| h/(2a).                          (20)
```

Its axial separating-force stress is estimated as p a/(2w), or 0.5 MPa for w = 0.1a and p = 100 kPa. The code checks the equivalent stress at both axial extremes of the ring section using these hoop and axial stresses. This is a gross-section estimate, not the local shell-to-ring contact stress.

For each λ, equations (12)–(18) are solved with `scipy.integrate.solve_bvp`. A scalar search finds the first crossing at which the peak shell and ring equivalent stresses are at or below 200 MPa. The search scans for a bracket rather than assuming that unlimited thickening always improves the result: a stiff transition can create a new stress peak farther out.

## 7. Scaling with opening and sphere sizes

The useful structural groups are

```
a/R_i,
χ_i = a/sqrt(R_i t0_i) = (a/R_i) sqrt(2S0/p),
A/[a(t01+t02)],
E_c/E, ν, S0/S, and the collar section proportions.        (21)
```

Consequences for the chosen design family:

- Collar area grows approximately as a(R1+R2), not a²(R1+R2).
- Collar volume grows approximately as a²(R1+R2), since circumference also grows with a.
- With w = 0.1a, h scales with R1+R2 and does not grow with a at fixed sphere sizes.
- The ring's rotational stiffness E_c wh³/(12a²) then decreases as 1/a. Increasing the opening can make rotation and bending much more important even though nominal hoop stress was held constant in the initial sizing rule.
- Each sphere still has its own bending length and stiffness. The sum R1+R2 is enough for initial hoop-force sizing, but not enough to predict the surrounding shell stress.
- Scaling every length by k, including both sphere radii, a, h, w, and the wall/taper dimensions, leaves λ and all stresses unchanged; collar area scales as k² and mass as k³. This invariance is tested numerically.

![Opening-size scaling](illustrations/collar_scaling.svg)

At fixed R1 = 10 km and a = 300 m, the elastic-collar model gives λ ≈ 1.455 for R2 = 10 km, 1.365 for R2 = 20 km, and 1.284 for R2 = 40 km. The larger collar associated with the larger second sphere helps the smaller sphere in this design family. Total metal still increases; a smaller multiplier is not a mass saving by itself.

The [full numerical table](collar_results.md) also gives the moment-free sensitivity. At a = 1 km it gives λ ≈ 1.551 rather than 2.611. That large difference is a quantitative reason to make the attachment's rotational behavior explicit.

## 8. What this estimate establishes—and what remains outside it

This model predicts the **distributed shell membrane and bending stresses** and their dependence on a specific collar's overall elastic properties. It includes the stress introduced by the prescribed thickness taper. It is a more specific result than assuming that a ring alone solves the penetration.

The model is geometrically linear, small-strain thin-shell theory plus a slender-in-radial-width ring approximation. It does not include stress stiffening from the pressurized reference state, large-deformation effects, local notch/fillet stress, weld geometry, residual stress, nonaxisymmetric loads, instability, or a resolved three-dimensional stress field through the collar. It is not a proven conservative bound. The axial/membrane gross ring checks do not substitute for a solid-junction check.

The omitted pressure-prestress stiffness can matter in very thin large spheres: an indicative ratio comparing membrane geometric stiffness with ordinary shell bending/foundation stiffness is N0 R/(E t0²) = S0 R/(E t0), about 3.24 for this example. Thus the numerical multipliers should be treated as a **first-order model estimate, not a high-accuracy prediction**. The exact strain-matching construction and the dimensional scaling remain useful benchmarks, but quantitative engineering sizing should add a prestressed or geometrically nonlinear shell calculation and a local solid model. This limitation is stated explicitly rather than hidden in extra digits in the table.

The next refinement can retain the same collar section and taper while adding geometric stiffness and a finite fillet. It does not require modeling the rotating habitats inside.

## Reproduce and checks

```sh
python -m pip install -r requirements.txt
python collar_report.py
python -m unittest test_collar test_analysis -v
```

Outputs are `collar_results.json`, `collar_results.md`, and three editable SVGs. Tests cover the exact matched-membrane solution, axial force balance, geometric scale invariance, exchanging the two spheres, and a longer domain with tighter solver tolerance. The domain/tolerance comparison changes the checked peak stresses by less than 0.1%. These are checks on the stated equations and their implementation; they do not validate the excluded physics.

## Context and sources

The ring compatibility and coupled energy derivation above are worked out here. They use the same membrane/bending distinction as established shell theory:

- [A. F. Bower, Applied Mechanics of Solids, shell solutions](https://solidmechanics.org/Text/Chapter10_7/Chapter10_7.php): membrane theory and the importance of edge bending when motion is constrained.
- [NASA, Theoretical Elastic Stress Distributions Arising from Discontinuities and Edge Loads in Several Shell-Type Structures](https://ntrs.nasa.gov/citations/19980223076): classical shell-junction displacement compatibility and stress analysis.
- [NASA-CR-95896, Evaluation of Experimental and Theoretical Data on Radial Nozzles in Pressure Vessels](https://ntrs.nasa.gov/citations/19680021106): established context for spherical penetrations and reinforcement. No claim is made that its nozzle design rules directly cover this two-sphere collar.
