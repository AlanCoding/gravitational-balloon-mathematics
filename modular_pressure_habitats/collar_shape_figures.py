"""Compare hoop stiffness with everything else held fixed; editable SVG output."""
from dataclasses import replace
from pathlib import Path
from html import escape
import json
import math
import numpy as np
from collar_model import Design, matched_area, solve

HERE=Path(__file__).resolve().parent
CASES=[('unreinforced',0,'No added hoop','Unreinforced seam','#806046'),
       ('elastic',.5,'Compliant hoop','Half the matched stiffness','#ba6625'),
       ('elastic',1.,'Strain-matched','Matched stiffness','#287d5a'),
       ('elastic',2.,'Stiffer hoop','Twice the matched stiffness','#2f6fa8'),
       ('rigid',0,'Rigid limit','Opening cannot expand','#704f98')]


def text(x,y,value,size=19,color='#263c4d',anchor='start'):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}">{escape(value)}</text>'


def start(w,h,title):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
            f'<title>{escape(title)}</title>','<rect width="100%" height="100%" fill="white"/>',
            '<g font-family="Arial,sans-serif">']


def data():
    # Retain the 2.778 m wall from a 100 kPa / 180 MPa service-sizing example,
    # but compare at 1 kPa so even the unsupported-ring limit stays in a small,
    # elastic perturbation regime. Pressure and nominal stress are both /100.
    base=Design(radii=(10000.,10000.),opening=300.,pressure=1000.,nominal_stress=1.8e6)
    A=matched_area(base)
    free_r=base.opening*(1-base.poisson)*base.nominal_stress/base.young
    free_w=base.radii[0]*(1-base.poisson)*base.nominal_stress/base.young
    T0=base.opening*sum(base.pressure*math.sqrt(R*R-base.opening**2)/2 for R in base.radii)
    rows=[]
    for mode,k,label,description,color in CASES:
        result=solve(replace(base,radial_model=mode,ring_area=k*A))
        p=result['profiles'][0]
        delta=p['w']-free_w
        rows.append(dict(mode=mode,k=k if mode=='elastic' else (0 if mode=='unreinforced' else None),
                         label=label,description=description,color=color,
                         opening_expansion_mm=1000*result['radial_motion'],
                         expansion_ratio=result['radial_motion']/free_r,
                         normal_departure_at_rim_mm=1000*delta[0],
                         normal_departure_min_mm=1000*float(delta.min()),
                         normal_departure_max_mm=1000*float(delta.max()),
                         hoop_force_N=result['hoop_force'],hoop_force_ratio=result['hoop_force']/T0,
                         peak_shell_stress_MPa=p['peak']/1e6,
                         distance=p['distance'],departure_mm=1000*delta))
    metadata=dict(pressure_Pa=base.pressure,sphere_radii_m=base.radii,
                  opening_radius_m=base.opening,wall_thickness_m=base.thicknesses,
                  young_Pa=base.young,poisson=base.poisson,
                  matched_area_m2=A,free_opening_expansion_mm=1000*free_r,
                  free_sphere_normal_inflation_mm=1000*free_w,
                  note='Small test-pressure comparison, not a service-pressure design. Equal uniform shells, no taper. Normal displacement is relative to the freely inflated sphere in the same far-field reference frame.')
    return metadata,rows


def options(rows):
    s=start(1540,800,'No added hoop, compliant hoop, strain match, stiffer hoop, and rigid limit')
    s += [text(28,43,'Hoop stiffness changes the local shell response',31),
          text(28,80,'Same shells, opening, and pressure. Only the hoop restraint changes; the strain match is a finite load-bearing collar.',20),
          text(28,112,'Top: opening viewed face-on. Bottom: normal wall departure near the rim. All departures are exaggerated for visibility.',17)]
    responses=['Bows outward','Bows outward','No added bow','Dimples inward','Dimples inward']
    for i,row in enumerate(rows):
        left=20+300*i; cx=left+143
        s.append(f'<rect x="{left}" y="137" width="286" height="559" rx="7" fill="#fbfcfd" stroke="#dbe2e7"/>')
        s += [text(cx,177,row['label'],23,row['color'],'middle'),
              text(cx,207,row['description'],16,anchor='middle')]
        radius=48+7*(row['expansion_ratio']-1)
        s += [f'<circle cx="{cx}" cy="303" r="48" fill="none" stroke="#929da5" stroke-width="2" stroke-dasharray="6 5"/>',
              f'<circle cx="{cx}" cy="303" r="{radius}" fill="none" stroke="{row["color"]}" stroke-width="3"/>',
              text(cx,411,'Opening expansion',17,anchor='middle'),
              text(cx,444,f"{row['expansion_ratio']:.2f} × natural",23,row['color'],'middle'),
              text(cx,485,responses[i],21,row['color'],'middle')]
        x0=left+30; width=226; baseline=615
        s.append(f'<line x1="{x0}" y1="{baseline}" x2="{x0+width}" y2="{baseline}" stroke="#929da5" stroke-dasharray="5 4"/>')
        indices=np.where(row['distance']<=650)[0][::3]
        points=' '.join(f'{x0+width*row["distance"][j]/650:.2f},{baseline-.5*row["departure_mm"][j]:.2f}' for j in indices)
        s.append(f'<polyline points="{points}" fill="none" stroke="{row["color"]}" stroke-width="3"/>')
        s += [text(x0,645,'Rim',15),text(x0+width,645,'Away along shell',15,anchor='end')]
    s += [text(28,735,'Dashed = the same sphere freely inflated at the same pressure. “Inward” means below that reference, not necessarily below its unloaded shape.',18),
          text(28,772,'No added hoop still has a sealed, joined shell seam. The rigid limit is infinite stiffness, not “100% of the load.” Profiles use one common scale.',17),
          '</g></svg>']
    (HERE/'illustrations/collar_stiffness_options.svg').write_text('\n'.join(s))


def profiles(rows):
    s=start(1150,1020,'Calculated outward and inward shell departures versus hoop stiffness')
    s += [text(30,42,'The wall can bow either side of its freely inflated shape',28),
          text(30,78,'Two equal 10 km spheres; 300 m opening; uniform 2.778 m walls; small test pressure of 1 kPa.',18)]
    for i,row in enumerate(rows):
        x=35+222*i
        s += [f'<line x1="{x}" y1="113" x2="{x+25}" y2="113" stroke="{row["color"]}" stroke-width="3"/>',
              text(x+32,119,row['label'],16)]
    for ytop,height,low,high,subset,title in [(185,300,-50,180,rows,'All five cases'),
                                            (645,260,-45,35,rows[1:],'Closer view: finite hoops and the rigid limit')]:
        x0,width,xmax=100,995,900
        s += [text(35,ytop-28,title,23),text(35,ytop-5,'Normal departure [mm]: + outward toward vacuum, − inward toward atmosphere',16)]
        ticks=[-40,0,40,80,120,160] if high==180 else [-40,-20,0,20]
        for v in ticks:
            y=ytop+height*(high-v)/(high-low)
            s += [f'<line x1="{x0}" y1="{y}" x2="{x0+width}" y2="{y}" stroke="{"#6f7e88" if v==0 else "#e0e5e8"}" stroke-dasharray="{"6 4" if v==0 else "none"}"/>',
                  text(x0-15,y+5,str(v),15,anchor='end')]
        for v in [0,150,300,450,600,750,900]:
            s.append(text(x0+width*v/xmax,ytop+height+27,str(v),16,anchor='middle'))
        for row in subset:
            ids=np.where(row['distance']<=xmax)[0][::2]
            points=' '.join(f'{x0+width*row["distance"][j]/xmax:.2f},{ytop+height*(high-row["departure_mm"][j])/(high-low):.2f}' for j in ids)
            s.append(f'<polyline points="{points}" fill="none" stroke="{row["color"]}" stroke-width="3"/>')
        s.append(text(575,ytop+height+59,'Distance from the opening along either shell [m]',18,anchor='middle'))
    s += [text(30,995,'First-order elastic model. The small overshoot is part of the computed transition; service-pressure yielding and geometric stiffening are not shown.',16),'</g></svg>']
    (HERE/'illustrations/collar_wall_profiles.svg').write_text('\n'.join(s))


def main():
    metadata,rows=data()
    serial=[{k:v for k,v in row.items() if k not in ('distance','departure_mm')} for row in rows]
    (HERE/'collar_shape_results.json').write_text(json.dumps(dict(parameters=metadata,cases=serial),indent=2)+'\n')
    options(rows)
    profiles(rows)
    for row in serial:
        print(row['label'], 'expansion ratio',round(row['expansion_ratio'],4),
              'rim normal departure mm',round(row['normal_departure_at_rim_mm'],3),
              'hoop load / matched',round(row['hoop_force_ratio'],4))


if __name__=='__main__':
    main()
