# Publication notes — not part of the blog prose

The canonical reader-facing draft is [BLOG_POST.md](BLOG_POST.md). The README is the repository entry point, and the analytical documents remain supporting material. No blog publication, commit, or push has been performed.

## Narrative and audience

The draft assumes no familiarity with flow dividers or the distinction between a gravitationally supported envelope and a material-supported pressure vessel. It introduces those points before discussing modular growth. Its central argument is accommodating anticipated transit demand in successively larger volumes while preserving useful existing modules, exposed emitting area, and a practical end-of-life route.

Heat removal is prior-post context, not a new research agenda in this post. The modularity-specific thermal result is mutual radiation interception. The author's motivation for increasing sphere size is the transit bottleneck at structurally modest openings, combined with foreseeable demand and the assumed exponential growth of industrial capability. Do not reintroduce “why larger?” as an unanswered objection. The illustrative radius sequence is still not an optimized forecast.

The new growth figures are editable SVGs. They show direct connections and increasing radii, with no nested outer sphere, long transfer tubes, or vegetation in microgravity. The radii are illustrative. The same radius sequence and ideal tangent-sphere chain are used in the geometric radiation calculation; prepared rims, pressure-cap bulges, and finite openings are omitted from that approximation.

## Claim and evidence map

| Reader-facing claim | Supporting document or data | Important scope |
|---|---|---|
| Four illustrated growing spheres lose about 10.2% of ideal radiation capacity | [growth_view_factors.md](growth_view_factors.md), [JSON](growth_view_factors.json) | Equal temperature; black diffuse complete spheres; no shielding/connectors |
| Cluster averages conceal different module losses | Same JSON, per-sphere escape fractions | In this chain the middle modules lose about 15%, newest about 6% |
| Arrangement changes thermal interception | [results.md](results.md) | Equal-sphere line and tetrahedron are different geometries from the growth image |
| Local thickening estimates depend on opening size | [collar_model.md](collar_model.md), [collar_results.md](collar_results.md) | Specified collar and taper; first-order linear model, omitted geometric stiffness and local fillets |
| Strain matching can eliminate the ideal disturbance | Equation (8) in [collar_model.md](collar_model.md) | Exact benchmark of the idealized uniform-shell model, not zero real-joint stress |
| Retirement can retain the collar | [retirement.md](retirement.md) | Proposed construction sequence; staged stress analysis outstanding |
| Collar is about 0.12% of old shell mass | [retirement_estimates.json](retirement_estimates.json) | Reference 300 m seat and 10 km old sphere, same density; excludes skirts and local reinforcement |
| Growing construction capability is compatible with larger successive volumes | Pressure-shell scaling t ∝ R, hence shell mass ∝ R³ | Exponential industrial growth is a scenario assumption, not a forecast |
| A structural collar can cause local shell bending | Physical interpretation in [collar_model.md](collar_model.md) | Fabricated thickness and elastic deflection are distinct; the matched solution is a special case |

## Images and regeneration

| SVG | Purpose |
|---|---|
| [modular_growth.svg](illustrations/modular_growth.svg) | One, two, three, then four successively larger spheres |
| [connection_sequence.svg](illustrations/connection_sequence.svg) | Prepared rim and cap, construction of the next sphere, pressure equalization/load transfer, cap removal |
| [modular_renewal.svg](illustrations/modular_renewal.svg) | End-module retirement while the remaining chain stays connected |
| [modular_heat_path.svg](illustrations/modular_heat_path.svg) | Heat collection, transport, and exterior emission |
| [collar_section.svg](illustrations/collar_section.svg) | Internal-collar construction model |
| [retirement_sequence.svg](illustrations/retirement_sequence.svg) | More detailed end-of-life construction sequence |
| [collar_stiffness_options.svg](illustrations/collar_stiffness_options.svg) | Five hoop-restraint cases, with opening expansion and local bow |
| [collar_wall_profiles.svg](illustrations/collar_wall_profiles.svg) | Computed outward/inward departures for the controlled comparison |

Run `python publication_figures.py` to regenerate the growth, connection, renewal, and heat-path SVGs and the illustrated-chain radiation calculation. Existing collar and retirement figures have their own generators documented in their supporting studies. Raster files from earlier work are not the source of the new growth illustrations.

Run `python collar_shape_figures.py` for the hoop-restraint comparison. It uses equal uniform shells at a small 1 kPa test pressure to isolate the elastic mechanism. Do not label its deformations as service-pressure predictions or describe the strain match as carrying only part of the required membrane restraint. See [collar_shape_options.md](collar_shape_options.md).

The prepared-cap connection sequence is a proposed in-place construction method, not a solved staged structural model. The cap bulge is fabricated geometry, not elastic shell bowing. Equalizing pressure alone does not establish that the cap is mechanically unloaded. The rim is completed or adapted to the final two-sphere joint; its initial capped state and final strain match are distinct design conditions.

## Before publishing

1. Review voice and length. The opening italic draft note and this file are editorial material, not final blog copy.
2. Keep caveats next to numerical results. In particular, do not promote the collar multipliers to verified engineering dimensions or the geometric radiation percentages to a complete thermal budget.
3. Decide which figures to embed. The draft now embeds growth, the four-stage connection sequence, collar section, renewal, and the four-stage retirement sequence. It links the detailed elastic-deformation comparison and heat-path study.
4. Make supporting files publicly available before turning repository-relative links into blog hyperlinks. The verified repository remote is `https://github.com/AlanCoding/gravitational-balloon-mathematics`; the new files are not yet committed or pushed. Use the eventual published branch/commit, not assumed live URLs.
5. Check the blog host's handling of SVG. Preserve the SVG originals; export publication-size PNG copies if the image uploader requires them. No raster conversion is needed for the analysis itself.

## Prior-post context

- [Bare Metal Sphere Habitat](https://gravitationalballoon.blogspot.com/2026/02/bare-metal-sphere-habitat.html) is the explicit starting post.
- The indexed [February 2026 archive](https://gravitationalballoon.blogspot.com/2026/02/) includes the follow-up discussion of internal shielding and conflicts between shielding placement and heat rejection.
- The indexed [2026 archive](https://gravitationalballoon.blogspot.com/2026/) includes a preview of heat pipes through the wall under “Bare Sphere Habitat with External Shielding.” Treat this as prior design context, not a completed heat-pipe calculation.
- [April 2026](https://gravitationalballoon.blogspot.com/2026/04/) includes “Water Cooled Gravity Tubes,” relevant to heat collection inside the pressure volume. This is a different step from final radiation to space.

No new experimental result is asserted in the draft. The analysis and diagrams are computational/conceptual contributions, with their assumptions preserved in the linked documents.
