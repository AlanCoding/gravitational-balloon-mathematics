# Gravitational Space Balloons: studies and worksheets

Calculations, publication drafts, diagrams, and Python tools supporting
[Gravitational Space Balloons](https://gravitationalballoon.blogspot.com/).
The repository includes both gravitationally supported concepts and
material-supported pressure habitats; each study states its own assumptions.

## Topics

| Topic | Starting point |
|---|---|
| Bare-metal spherical pressure habitats | [Thermal and shielding feasibility](bare_metal_sphere/README.md), with material-specific results |
| Modular pressure habitats | [Growing a Space Habitat One Sphere at a Time](modular_pressure_habitats/BLOG_POST.md): adjoining spheres, internal structural collars, connection and retirement sequences; [analysis and reproduction guide](modular_pressure_habitats/README.md) |
| Rotating cylinders and flow dividers | [Multi-shell wedge models](wedge/README.md): exploratory friction-buffer dynamics and their limitations |
| Heat removal from gravity tubes | [Scaling sweep](thermal/gravity_tube_scaling_sweep.py) and [results](thermal/gravity_tube_scaling_sweep.csv) |
| External shielding geometry | [Chevron shielding](shielding/README.md): Monte Carlo transmission and geometry diagrams |
| Transit and settlement size | [Transit argument](transit/transit_argument/README.md): city reachability, space-city mobility, and thermal comparisons |
| Space-industrial resources | [Mining the Solar System](bodies/README.md): accessible material and visualization studies |

The modular-habitat study builds on the bare-metal sphere and transit work.
Topic folders keep their supporting calculations and figures together. Use each
folder's installation and reproduction instructions; the root library setup
does not install every study's dependencies. These are research models and
working drafts, with limitations documented alongside their results.

## Python library

The original work used Excel macros. Historical source is in [porting/](porting/),
and some functions have been converted into the [gb](gb/) Python library.
From a checkout of this repository:

```sh
python -m pip install -r requirements.txt
python -m pip install -e .
```

This makes the `gb` module importable. Run its tests with:

```sh
python -m pytest tests/
```

## Notebooks

Earlier interactive worksheets are in [content/](content/), including pressure,
volume, air-pressure effects, and turbulent friction buffers. To open them:

```sh
jupyter notebook
```

Newer studies also use Markdown documents and standalone scripts in the topic
folders listed above.
