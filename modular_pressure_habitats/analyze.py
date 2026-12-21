"""First-pass docking loads and diffuse sphere view factors; no shell FEA.

Run: python analyze.py --samples 1000000
All structural inputs use SI. Radiation geometry is dimensionless.
"""
import argparse
import json
import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
INK, BLUE, ORANGE, LIGHT = '#203449', '#277eaa', '#c36a26', '#eff5f8'


def port_loads(p, radius, aperture, allowable):
    """Membrane baseline and ideal ring replacing the cap's radial restraint.

    Ring area is an equivalent tensile area, NOT a nozzle reinforcement design.
    """
    if not (p > 0 and radius > aperture > 0 and allowable > 0):
        raise ValueError('Require p, allowable > 0 and 0 < aperture < radius')
    membrane = p * radius / 2
    ring_tension = membrane * aperture * math.sqrt(1 - (aperture / radius)**2)
    return dict(shell_thickness_m=membrane / allowable,
                membrane_N_per_m=membrane,
                passage_thrust_N=p * math.pi * aperture**2,
                neck_hoop_thickness_m=p * aperture / allowable,
                ideal_ring_tension_N=ring_tension,
                ideal_ring_area_m2=ring_tension / allowable)


def emission_rays(rng, count):
    """Uniform sphere area and outward Lambertian (cosine-weighted) rays."""
    normal = rng.normal(size=(count, 3))
    normal /= np.linalg.norm(normal, axis=1)[:, None]
    # Choose a reference axis that never approaches parallel to the normal.
    ref = np.zeros_like(normal)
    use_x = np.abs(normal[:, 2]) > .9
    ref[use_x, 0] = 1
    ref[~use_x, 2] = 1
    tangent = np.cross(normal, ref)
    tangent /= np.linalg.norm(tangent, axis=1)[:, None]
    other = np.cross(normal, tangent)
    mu = np.sqrt(rng.random(count))
    phi = 2 * np.pi * rng.random(count)
    direction = (mu[:, None] * normal + np.sqrt(1 - mu**2)[:, None] *
                 (np.cos(phi)[:, None] * tangent + np.sin(phi)[:, None] * other))
    return normal, direction


def ray_distance(points, directions, center, radius):
    delta = np.asarray(center) - points
    projection = np.sum(delta * directions, axis=1)
    discriminant = projection**2 - np.sum(delta * delta, axis=1) + radius**2
    near = projection - np.sqrt(np.maximum(discriminant, 0))
    return np.where((discriminant >= 0) & (near > 1e-10 * radius), near, np.inf)


def view_factors(centers, radii, samples=1000000, seed=20261220):
    centers, radii = np.array(centers, float), np.array(radii, float)
    if centers.shape != (len(radii), 3) or np.any(radii <= 0) or samples < 1:
        raise ValueError('Invalid sphere geometry or sample count')
    for i in range(len(radii)):
        for j in range(i):
            if np.linalg.norm(centers[i] - centers[j]) < radii[i] + radii[j] - 1e-10:
                raise ValueError('Thermal model requires nonoverlapping complete spheres')
    rng = np.random.default_rng(seed)
    factors = np.zeros((len(radii), len(radii)))
    for i, radius in enumerate(radii):
        hits = np.zeros(len(radii), int)
        for start in range(0, samples, 100000):
            count = min(100000, samples - start)
            normal, directions = emission_rays(rng, count)
            points = centers[i] + radius * normal
            nearest = np.full(count, np.inf)
            target = np.full(count, -1, int)
            for j in range(len(radii)):
                if i == j:
                    continue
                distance = ray_distance(points, directions, centers[j], radii[j])
                closer = distance < nearest
                nearest[closer], target[closer] = distance[closer], j
            hits += np.bincount(target[target >= 0], minlength=len(radii))
        factors[i] = hits / samples
    escape = 1 - factors.sum(axis=1)
    weights = radii**2 / np.sum(radii**2)
    fraction = float(weights @ escape)
    standard_error = float(np.sqrt(np.sum(weights**2 * escape * (1 - escape) / samples)))
    return dict(view_factors=factors.tolist(), escape_by_sphere=escape.tolist(),
                retained_fraction=fraction, loss_percent=100 * (1 - fraction),
                ci95_percentage_points=196 * standard_error,
                samples_per_sphere=samples, seed=seed)


def cases():
    return [
        ('Two equal, touching', [[0, 0, 0], [2, 0, 0]], [1, 1]),
        ('Two equal, gap = one radius', [[0, 0, 0], [3, 0, 0]], [1, 1]),
        ('Two unequal, 1:2 radii, touching', [[0, 0, 0], [3, 0, 0]], [1, 2]),
        ('Three equal, straight chain', [[0, 0, 0], [2, 0, 0], [4, 0, 0]], [1]*3),
        ('Three equal, triangle', [[0, 0, 0], [2, 0, 0], [1, math.sqrt(3), 0]], [1]*3),
        ('Four equal, straight chain', [[2*i, 0, 0] for i in range(4)], [1]*4),
        ('Four equal, tetrahedron', [[0, 0, 0], [2, 0, 0], [1, math.sqrt(3), 0],
                                     [1, math.sqrt(3)/3, math.sqrt(8/3)]], [1]*4),
    ]


def font(size):
    candidates = ['/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',
                  '/usr/share/fonts/google-noto-vf/NotoSans[wght].ttf']
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default(size=size)


def arrow(draw, start, end, color=ORANGE, width=5):
    draw.line([start, end], fill=color, width=width)
    angle = math.atan2(end[1] - start[1], end[0] - start[0])
    tip = [(end[0] - 16*math.cos(angle+s), end[1] - 16*math.sin(angle+s))
           for s in (-.45, .45)]
    draw.polygon([end, *tip], fill=color)


from draw_junction import structure_diagram


def thermal_diagram(results):
    img = Image.new('RGB', (1800, 1110), 'white')
    d = ImageDraw.Draw(img)
    d.text((55, 30), 'How much radiation still reaches space?', font=font(47), fill=INK)
    d.text((55, 100), 'Equal temperature, black diffuse surfaces; complete spheres, no bridges or bracing.',
           font=font(27), fill=INK)
    for i, result in enumerate(results):
        y = 180 + i*115
        d.text((55, y), result['name'], font=font(27), fill=INK)
        d.rectangle((720, y, 1560, y+48), fill='#f3e1d2')
        d.rectangle((720, y, 720 + 840*result['retained_fraction'], y+48), fill=BLUE)
        d.text((1580, y), f"{100*result['retained_fraction']:.1f}%", font=font(32), fill=INK)
        d.text((720, y+53), f"Loss {result['loss_percent']:.2f}%  (95% MC uncertainty ±"
               f"{result['ci95_percentage_points']:.2f} percentage points)", font=font(21), fill=INK)
    d.text((55, 1025), 'Area-weighted cluster totals. A smaller sphere next to a larger one can suffer more than the average.',
           font=font(25), fill=INK)
    img.save(HERE / 'illustrations/radiation_retained.png')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--samples', type=int, default=1000000)
    args = parser.parse_args()
    (HERE / 'illustrations').mkdir(exist_ok=True)
    results = []
    for name, centers, radii in cases():
        result = dict(name=name, centers=centers, radii=radii,
                      **view_factors(centers, radii, args.samples))
        results.append(result)
        print(f"{name}: loss {result['loss_percent']:.3f}%", flush=True)
    loads = {f'R_{r}_m': port_loads(100000, r, 100, 200e6) for r in [10000, 20000]}
    (HERE / 'results.json').write_text(json.dumps(dict(structure=loads, radiation=results), indent=2)+'\n')
    rows = ['# Reproducible numerical results', '',
            'Generated by `python analyze.py --samples %d` (seed 20261220).' % args.samples, '',
            'Black, diffuse, isothermal complete spheres; no connector geometry. Loss is relative to the same spheres isolated at the same temperature.', '',
            '| Arrangement | Radiation lost | 95% Monte Carlo interval (percentage points) |',
            '|---|---:|---:|']
    for result in results:
        rows.append(f"| {result['name']} | {result['loss_percent']:.3f}% | ±{result['ci95_percentage_points']:.3f} |")
    rows += ['', '## Small sphere beside a larger sphere', '']
    pair = results[2]['escape_by_sphere']
    rows.append(f'The radius-1 sphere loses {100*(1-pair[0]):.2f}%; the radius-2 sphere loses '
                f'{100*(1-pair[1]):.2f}%. Their surface areas have ratio 1:4.')
    rows += ['', '## Structural example', '',
             'p = 100 kPa, opening radius = 100 m, illustrative allowable stress = 200 MPa.', '',
             '| Sphere radius | Shell membrane thickness | Axial passage thrust | Ideal equivalent ring area |',
             '|---|---:|---:|---:|']
    for r in [10000, 20000]:
        load = loads[f'R_{r}_m']
        rows.append(f"| {r/1000:g} km | {load['shell_thickness_m']:.2f} m | "
                    f"{load['passage_thrust_N']/1e9:.3f} GN | {load['ideal_ring_area_m2']:.1f} m² |")
    rows += ['', 'The ring areas are an idealized alternative load path, not final hardware sizing. See README for derivation and limitations.', '']
    (HERE / 'results.md').write_text('\n'.join(rows))
    structure_diagram()
    thermal_diagram(results)


if __name__ == '__main__':
    main()
