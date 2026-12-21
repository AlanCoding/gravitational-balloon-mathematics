"""Membrane estimates and SVG for one-time sphere retirement; standard library only."""
from pathlib import Path
import json
import math
from xml.sax.saxutils import escape

HERE = Path(__file__).resolve().parent


def cap(a, rise, pressure=100000., stress=180e6, density=7850.):
    if not (0 < rise <= a and pressure > 0 and stress > 0 and density > 0):
        raise ValueError('Require 0 < cap rise <= base radius and positive parameters')
    radius = (a*a+rise*rise)/(2*rise)
    area = math.pi*(a*a+rise*rise)
    thickness = pressure*radius/(2*stress)
    return dict(base_radius_m=a, rise_m=rise, curvature_radius_m=radius,
                membrane_thickness_m=thickness, surface_area_m2=area,
                membrane_mass_kg=density*area*thickness,
                axial_thrust_N=pressure*math.pi*a*a,
                inward_edge_load_N_per_m=pressure*(a*a-rise*rise)/(4*rise))


def compute():
    a,p,R_old,R_keep,S,E,density,A = 300.,100000.,10000.,20000.,180e6,200e9,7850.,2250.
    # Stable form of R - sqrt(R^2-a^2).
    original_rise = a*a/(R_keep+math.sqrt(R_keep*R_keep-a*a))
    q_keep = p*math.sqrt(R_keep*R_keep-a*a)/2
    desired_strain = (1-.3)*S/E
    q_cap_match = q_keep-E*A*desired_strain/a
    assert q_cap_match >= 0
    x = 2*q_cap_match/p
    strain_matched_rise = a*a/(math.hypot(a,x)+x)
    caps = []
    for name,rise in [('hemisphere',a),('shallow_30_m',30.),
                      ('uniform_membrane_strain_match',strain_matched_rise),
                      ('original_curvature',original_rise)]:
        result = dict(name=name, **cap(a,rise,p,S,density))
        result['net_ideal_ring_tension_N'] = a*(q_keep-result['inward_edge_load_N_per_m'])
        caps.append(result)
    ring_volume = 2*math.pi*a*A
    ring_mass = density*ring_volume
    old_t = p*R_old/(2*S)
    old_mass = 4*math.pi*R_old*R_old*old_t*density
    # The initial elastic collar result, not an independent stress prediction.
    previous = json.loads((HERE/'collar_results.json').read_text())
    example = next(r for r in previous if r['opening_m']==a and r['radii_m']==[R_old,R_keep]
                   and r['seat']=='elastic_ring')
    hoop_stress = example['ring_stress_MPa']*1e6
    return dict(pressure_Pa=p, seat_radius_m=a, old_sphere_radius_m=R_old,
                retained_sphere_radius_m=R_keep, nominal_stress_Pa=S,
                density_kg_m3=density, cap_estimates=caps,
                collar_mass_kg=ring_mass, old_shell_mass_kg=old_mass,
                collar_to_old_shell_mass_percent=100*ring_mass/old_mass,
                collar_hoop_strain_energy_J=hoop_stress**2*ring_volume/(2*E),
                old_free_radial_pressure_contraction_m=(1-.3)*S*R_old/E)


def text(x,y,value,size=17,color='#203449'):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}">{escape(value)}</text>'


def diagram():
    out=['<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="960" viewBox="0 0 1100 960">',
         '<title>One-time retirement: retain the collar, close the habitat, remove the old shell</title>',
         '<rect width="1100" height="960" fill="white"/>',
         '<g font-family="Arial,sans-serif">',text(30,38,'Retire the sphere; keep the collar',28),
         text(30,69,'Schematic axial sections. Blue = pressurized volume; green = new pressure dome; orange = retained collar.',16)]
    for index, (ox,oy) in enumerate([(20,100),(565,100),(20,500),(565,500)]):
        out.append(f'<g transform="translate({ox},{oy})">')
        out.append('<rect x="0" y="0" width="515" height="370" rx="8" fill="#fafbfd" stroke="#dce3e9"/>')
        title=['1. Prepare the retirement joint','2. Build a permanent closure','3. Recover gas and unload the old shell','4. Separate, then dismantle in sections'][index]
        out.append(text(15,29,title,20))
        leftfill='#e8f3fa' if index<2 else '#f1f1f1'
        shift=-45 if index==3 else 0
        # Left shell is trimmed at its dock; last panel shows its near-side skirt
        # left behind, with the retired body moving away through an enlarged cut.
        if index==3:
            left='M212 114 A85 85 0 1 0 212 236'
        else:
            left='M230 140 A85 85 0 1 0 230 210'
        out.append(f'<path d="{left}" transform="translate({shift},0)" fill="{leftfill}" stroke="#7a8791" stroke-width="3"/>')
        out.append('<path d="M230 140 A105 105 0 1 1 230 210" fill="#e8f3fa" stroke="#24658a" stroke-width="3"/>')
        if index>=1:
            out.append('<path d="M230 140 A35 35 0 0 0 230 210" fill="#e8f3fa" stroke="#26724e" stroke-width="4"/>')
        if index==3:
            out.append('<path d="M212 114 Q224 129 230 140 M230 210 Q224 221 212 236" fill="none" stroke="#7a8791" stroke-width="3"/>')
        for y in [136,206]:
            out.append(f'<rect x="219" y="{y}" width="22" height="8" fill="#b55d23"/>')
        out += [text(92 if index<3 else 48,170,'old',18),text(303,170,'retained',18)]
        if index>=2:
            out.append(text(70 if index<3 else 28,194,'depressurized',13))
        if index==2:
            # Mark only the old shell intersections, not a cutting path through the dome.
            for y in [114,236]:
                out.append(f'<path d="M205 {y-7} L219 {y+7} M205 {y+7} L219 {y-7}" stroke="#b53030" stroke-width="3"/>')
            out += [text(22,310,'Red marks: cut old skin only, outside the collar.',15),
                    text(22,340,'Temporary fixtures control the remaining loads.',15)]
        elif index==3:
            out += [text(22,310,'The collar, closure, and a short old-side skirt stay.',15),
                    text(22,340,'Capture and cut retired panels at a work site.',15)]
        elif index==1:
            out += [text(22,310,'Dome bulges toward the old sphere.',15),
                    text(22,340,'Build with equal pressure; then transfer the load.',15)]
        else:
            out += [text(22,310,'Reserve a cap seat and access for shell cutting.',15),
                    text(22,340,'No reusable docking mechanism is needed.',15)]
        out.append('</g>')
    out += [text(30,920,'The key distinction: sever the retired shell attachment, not the continuous hoop carrying the retained habitat.',16),
            '</g></svg>']
    (HERE/'illustrations/retirement_sequence.svg').write_text('\n'.join(out))


def main():
    results=compute()
    # Independent equilibrium checks for the cap formulas.
    for c in results['cap_estimates']:
        a=c['base_radius_m']; R=c['curvature_radius_m']; p=results['pressure_Pa']
        assert math.isclose(2*math.pi*a*(p*R/2)*(a/R), c['axial_thrust_N'],rel_tol=1e-12)
    assert results['cap_estimates'][0]['inward_edge_load_N_per_m']==0
    matched=results['cap_estimates'][2]
    assert math.isclose(matched['net_ideal_ring_tension_N']/2250.,126e6,rel_tol=1e-12)
    assert abs(results['cap_estimates'][-1]['net_ideal_ring_tension_N'])<1.
    (HERE/'retirement_estimates.json').write_text(json.dumps(results,indent=2)+'\n')
    diagram()
    print(json.dumps(results,indent=2))


if __name__=='__main__':
    main()
