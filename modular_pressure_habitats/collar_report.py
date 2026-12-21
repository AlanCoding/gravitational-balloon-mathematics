"""Generate numerical tables and editable SVGs for the analytical collar model."""
from dataclasses import replace
from pathlib import Path
from html import escape
import json
import math
import numpy as np
from scipy.optimize import brentq
from collar_model import Design, matched_area, solve

HERE = Path(__file__).resolve().parent
BLUE, ORANGE, INK = '#24658a', '#b55d23', '#172f42'


def sized(design):
    def demand(factor):
        r = solve(replace(design, factors=(factor, factor)))
        return max(r['ring_equivalent_stress'], *(p['peak'] for p in r['profiles']))/design.allowable-1
    if demand(1) <= 0:
        factor = 1.
    else:
        previous = 1.
        for upper in np.linspace(1.1, 5, 40):
            if demand(upper) <= 0:
                factor = brentq(demand, previous, upper, xtol=1e-5)
                break
            previous = upper
        else:
            raise RuntimeError('No acceptable factor found in [1,5] for this thickness profile')
    chosen = replace(design, factors=(factor, factor))
    r = solve(chosen)
    row = dict(radii_m=design.radii, opening_m=design.opening, seat=design.seat,
               multiplier=factor, base_thickness_m=design.thicknesses,
               landing_thickness_m=[factor*t for t in design.thicknesses],
               transition_extent_m=[4*math.sqrt(R*t*factor) for R,t in zip(design.radii,design.thicknesses)],
               ring_area_m2=design.ring_area, matched_ring_area_m2=matched_area(design),
               ring_stress_MPa=r['ring_stress']/1e6,
               ring_bending_stress_MPa=r['ring_bending_stress']/1e6,
               ring_equivalent_stress_MPa=r['ring_equivalent_stress']/1e6,
               ring_width_m=r['ring_width'], ring_depth_m=r['ring_depth'],
               ring_rotation_rad=r['ring_rotation'],
               peak_shell_MPa=[p['peak']/1e6 for p in r['profiles']],
               peak_distance_m=[p['peak_distance'] for p in r['profiles']],
               radial_motion_m=r['radial_motion'])
    return row, r


def svg_start(width, height, title):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
            f'<title>{escape(title)}</title>', '<rect width="100%" height="100%" fill="white"/>',
            '<style>text{font-family:Arial,sans-serif;fill:#172f42;font-size:18px}.small{font-size:15px}.title{font-size:26px;font-weight:600}</style>',
            '<defs><marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10" fill="none" stroke="#172f42"/></marker></defs>']


def txt(x,y,s,cls=''):
    return f'<text x="{x}" y="{y}" class="{cls}">{escape(s)}</text>'


def diagram():
    s = svg_start(1100, 680, 'Internal collar and the modeled shell transition')
    s += [txt(35,40,'Internal collar: geometry used in the model','title'),
          txt(35,72,'Axial section; dimensions exaggerated. The orange block is a section through one annular hoop.','small'),
          '<path d="M245 115 Q290 185 310 275 M455 115 Q410 185 390 275" fill="none" stroke="#24658a" stroke-width="4"/>',
          '<path d="M240 120 Q266 200 275 285 M460 120 Q434 200 425 285" fill="none" stroke="#24658a" stroke-width="11" opacity=".35"/>',
          '<rect x="250" y="265" width="200" height="65" rx="3" fill="#f8e7d8" stroke="#b55d23" stroke-width="3"/>',
          txt(313,155,'vacuum'),txt(68,230,'sphere 1'),txt(490,230,'sphere 2'),
          txt(70,260,'atmosphere','small'),txt(490,260,'atmosphere','small'),
          txt(260,306,'internal collar'),
          '<line x1="250" y1="365" x2="450" y2="365" stroke="#172f42" marker-start="url(#arrow)" marker-end="url(#arrow)"/>',
          txt(324,390,'depth h'),
          '<line x1="480" y1="265" x2="480" y2="330" stroke="#172f42" marker-start="url(#arrow)" marker-end="url(#arrow)"/>',
          txt(490,302,'width w'),
          '<line x1="40" y1="455" x2="620" y2="455" stroke="#777" stroke-dasharray="6 5"/>',
          txt(40,480,'axis of the shared opening','small'),
          '<line x1="190" y1="455" x2="190" y2="298" stroke="#172f42" marker-start="url(#arrow)" marker-end="url(#arrow)"/>',
          txt(150,385,'a'),
          txt(655,135,'Collar section'),txt(655,168,'A = w h'),
          txt(655,213,'Baseline choice: w = 0.1 a'),
          txt(655,246,'h = A / (0.1 a)'),
          txt(655,295,'Most of the collar lies inside the two lobes.','small'),
          txt(655,320,'A small exposed web closes the vacuum-side gap.','small'),
          txt(655,365,'Shell landing thickness: t = λ t₀'),
          txt(655,405,'Plateau length: L = √(R λ t₀)'),
          txt(655,445,'Cosine taper back to t₀ over the next 3L.'),
          txt(35,535,'Boundary model','title'),
          txt(35,575,'Hoop expansion is solved together with both shells. Axial force is pπa²; lobe separation is free.'),
          txt(35,610,'Main case: collar angle is solved from its section stiffness EI/a² and the moments from both shells.'),
          txt(35,645,'Centerline loading; local fillet stresses and the collar’s three-dimensional stress field are not resolved.','small'),'</svg>']
    (HERE/'illustrations/collar_section.svg').write_text('\n'.join(s))


def profiles_svg(design, row, result):
    s = svg_start(1100, 650, 'Calculated shell stress and thickness around the collar')
    s += [txt(35,40,'Calculated stress away from the opening','title'),
          txt(35,75,f"a = {design.opening:g} m; R = 10 / 20 km; λ = {row['multiplier']:.3f}; elastic rectangular collar",'small')]
    x0,y0,w,h = 100,510,920,350
    xmax = max(row['transition_extent_m'])*1.6
    for value in [0,50,100,150,200,250]:
        y=y0-h*value/250
        s += [f'<line x1="{x0}" y1="{y}" x2="{x0+w}" y2="{y}" stroke="#ddd"/>',txt(48,y+6,str(value),'small')]
    for value in np.linspace(0,xmax,5):
        x=x0+w*value/xmax
        s += [txt(x-20,y0+30,f'{value:.0f}','small')]
    for profile,color,name in zip(result['profiles'],[BLUE,ORANGE],['10 km sphere','20 km sphere']):
        ids=np.where(profile['distance']<=xmax)[0][::5]
        points=' '.join(f'{x0+w*profile["distance"][i]/xmax:.2f},{y0-h*profile["envelope"][i]/1e6/250:.2f}' for i in ids)
        s.append(f'<polyline points="{points}" fill="none" stroke="{color}" stroke-width="3"/>')
    s += [f'<line x1="{x0}" y1="{y0-h*200/250}" x2="{x0+w}" y2="{y0-h*200/250}" stroke="#172f42" stroke-dasharray="7 5"/>',
          txt(800,218,'200 MPa limit','small'),txt(100,135,'Equivalent stress [MPa]'),
          txt(350,575,'Distance along shell from the opening [m]'),
          f'<line x1="140" y1="615" x2="180" y2="615" stroke="{BLUE}" stroke-width="3"/>',txt(190,621,'10 km sphere'),
          f'<line x1="430" y1="615" x2="470" y2="615" stroke="{ORANGE}" stroke-width="3"/>',txt(480,621,'20 km sphere'),'</svg>']
    (HERE/'illustrations/collar_stress.svg').write_text('\n'.join(s))


def scaling_svg(rows):
    s=svg_start(1100,650,'Required shell thickening versus opening size')
    s += [txt(35,40,'Opening size changes the required thickening','title'),
          txt(35,75,'10 km / 20 km spheres; p = 100 kPa; nominal 180 MPa; limit 200 MPa; A [m²] = 7.5 a [m]','small')]
    x0,y0,w,h=100,500,900,340
    selected=[r for r in rows if r['radii_m']==(10000.,20000.)]
    for f in [1,1.5,2,2.5,3]:
        y=y0-h*(f-1)/2
        s += [f'<line x1="{x0}" y1="{y}" x2="{x0+w}" y2="{y}" stroke="#ddd"/>',txt(45,y+6,f'{f:g}×','small')]
    for a in [100,300,1000]:
        x=x0+w*math.log10(a/100)
        s += [txt(x-20,y0+30,str(a),'small')]
    for seat,color in [('elastic_ring',BLUE),('moment',ORANGE)]:
        pts=[]
        for r in selected:
            if r['seat']!=seat: continue
            x=x0+w*math.log10(r['opening_m']/100)
            y=y0-h*(r['multiplier']-1)/2
            pts.append((x,y))
            s += [f'<circle cx="{x}" cy="{y}" r="5" fill="{color}"/>']
        s += [f'<polyline points="'+ ' '.join(f'{x},{y}' for x,y in pts)+f'" fill="none" stroke="{color}" stroke-width="3"/>']
    s += [txt(100,130,'Local thickness / ordinary shell thickness'),txt(370,575,'Opening radius a [m, logarithmic axis]'),
          f'<line x1="100" y1="615" x2="140" y2="615" stroke="{BLUE}" stroke-width="3"/>',txt(150,621,'Elastic collar'),
          f'<line x1="440" y1="615" x2="480" y2="615" stroke="{ORANGE}" stroke-width="3"/>',txt(490,621,'Zero edge moment'),'</svg>']
    (HERE/'illustrations/collar_scaling.svg').write_text('\n'.join(s))


def main():
    rows=[]
    for radii, apertures in [((10000.,20000.),[100.,300.,1000.]),
                             ((10000.,10000.),[300.]),((10000.,40000.),[300.])]:
        for a in apertures:
            area=.5*100000*a*sum(radii)/200e6
            for seat in ['elastic_ring','moment']:
                d=Design(radii=radii,opening=a,ring_area=area,seat=seat)
                row,result=sized(d)
                rows.append(row)
                print(radii,a,seat,round(row['multiplier'],5),flush=True)
                if radii==(10000.,20000.) and a==300 and seat=='elastic_ring':
                    profiles_svg(d,row,result)
    (HERE/'collar_results.json').write_text(json.dumps(rows,indent=2)+'\n')
    lines=['# Collar model results','','Generated by `python collar_report.py`. See collar_model.md for the equations and boundary conditions.','',
           'p = 100 kPa; E = 200 GPa; ν = 0.3; ordinary shell stress = 180 MPa; equivalent stress limit = 200 MPa.','',
           '| Sphere radii (km) | Opening radius (m) | Edge condition | Factor λ | Landing thicknesses (m) | Collar area (m²) |',
           '|---|---:|---|---:|---|---:|']
    for r in rows:
        lines.append(f"| {r['radii_m'][0]/1000:g} / {r['radii_m'][1]/1000:g} | {r['opening_m']:g} | "
                     f"{'Elastic collar' if r['seat']=='elastic_ring' else 'Zero moment'} | {r['multiplier']:.3f} | "
                     f"{r['landing_thickness_m'][0]:.3f} / {r['landing_thickness_m'][1]:.3f} | {r['ring_area_m2']:g} |")
    lines += ['', 'λ is the smallest common multiplier found for the prescribed plateau-and-taper profile; it is not an optimized joint or a universal stress concentration factor.',
              '', 'For the elastic collar, w = 0.1 a, h = A/w, and I = wh³/12 determine its extensional and rotational response. Local fillet and contact stresses are not resolved.', '']
    (HERE/'collar_results.md').write_text('\n'.join(lines))
    diagram()
    scaling_svg(rows)


if __name__=='__main__':
    main()
