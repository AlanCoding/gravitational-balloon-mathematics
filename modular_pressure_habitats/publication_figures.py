"""Editable publication SVGs and view factors for the exact illustrated growth chain."""
from pathlib import Path
from html import escape
import json
from analyze import view_factors

HERE = Path(__file__).resolve().parent
RADII = [1., 1.4, 1.9, 2.5]
BLUE, INK, ORANGE, GREEN = '#28749a', '#253b4a', '#b75b22', '#25724f'


def txt(x,y,value,size=20,color=INK):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}">{escape(value)}</text>'


def start(width,height,title):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
            f'<title>{escape(title)}</title>', '<rect width="100%" height="100%" fill="white"/>',
            '<g font-family="Arial,sans-serif">']


def positions(radii):
    xs=[0.]
    for i in range(1,len(radii)):
        xs.append(xs[-1]+radii[i-1]+radii[i])
    return xs


def prepared_port(svg,x,y,fill='white',label=False):
    """A reserved rim with a closed pressure cap, not an elastic shell bulge."""
    svg += [f'<rect x="{x-5}" y="{y-10}" width="11" height="20" fill="{fill}"/>',
            f'<path d="M{x} {y-10} Q{x+23} {y} {x} {y+10}" fill="{fill}" stroke="{GREEN}" stroke-width="3"/>',
            f'<path d="M{x-5} {y-10} H{x+5} M{x-5} {y+10} H{x+5}" stroke="{ORANGE}" stroke-width="4"/>']
    if label:
        svg += [f'<path d="M{x+16} {y} H{x+31}" stroke="#7a8a94"/>',
                txt(x+38,y-3,'Future connection',17),txt(x+38,y+21,'rim + pressure cap',16,GREEN)]


def chain(svg, count, x0,y,scale, newest=False, omitted_first=False):
    xs=positions(RADII)
    for i in range(count):
        if omitted_first and i==0:
            continue
        x=x0+xs[i]*scale; r=RADII[i]*scale
        color=BLUE if newest and i==count-1 else INK
        fill='#edf6fb' if newest and i==count-1 else 'white'
        svg += [f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{color}" stroke-width="3"/>',
                txt(x-7,y+7,'ABCD'[i],21,color)]
    for i in range(count-1):
        if omitted_first and i==0:
            continue
        x=x0+(xs[i]+RADII[i])*scale
        svg += [f'<rect x="{x-5}" y="{y-9}" width="10" height="18" fill="white"/>',
                f'<path d="M{x-5} {y-9} H{x+5} M{x-5} {y+9} H{x+5}" fill="none" stroke="{ORANGE}" stroke-width="4"/>']
    end=x0+(xs[count-1]+RADII[count-1])*scale
    prepared_port(svg,end,y,'#edf6fb' if newest else 'white',label=newest)


def growth():
    s=start(1150,1090,'Growth with a prepared rim and pressure cap on the next connection site')
    s += [txt(35,42,'Grow beside the existing habitat',30),
          txt(35,77,'Each new sphere joins the last. Existing spheres keep their size and their exposed exterior.',18)]
    for count,y in [(1,180),(2,365),(3,590),(4,875)]:
        s += [txt(35,y-12,f'Stage {count}',23),
              txt(35,y+20,['Start with A','Attach larger B','Attach larger C','Attach larger D'][count-1],18)]
        chain(s,count,300,y,45,True)
    s += [txt(35,1025,'Relative radii A:B:C:D = 1:1.4:1.9:2.5. Orange = reinforced rims / collars; green = closed pressure caps.',17),
          txt(35,1057,'The cap at each growth site is removed after the next connection is completed. Ports and caps are exaggerated.',17),
          '</g></svg>']
    (HERE/'illustrations/modular_growth.svg').write_text('\n'.join(s))


def renewal():
    s=start(1150,790,'A growing chain can retire its oldest end module')
    s += [txt(35,42,'Growth and renewal can happen at opposite ends',29),
          txt(35,78,'Adding at one end leaves the oldest sphere at the other end, where retirement does not break the chain.',17),
          txt(35,150,'Before retirement',22)]
    chain(s,4,190,290,44)
    s += [txt(35,460,'After A is retired',22)]
    chain(s,4,190,605,44,omitted_first=True)
    # Remove the now-unused opening in B and show a permanent shallow dome.
    x=190+RADII[0]*44
    s += [f'<rect x="{x-6}" y="596" width="12" height="18" fill="white"/>',
          f'<path d="M{x} 596 Q{x-20} 605 {x} 614" fill="none" stroke="{GREEN}" stroke-width="4"/>',
          f'<path d="M{x-5} 596 H{x+5} M{x-5} 614 H{x+5}" stroke="{ORANGE}" stroke-width="4"/>',
          '<circle cx="105" cy="605" r="44" fill="#f5f5f5" stroke="#8d969e" stroke-width="2" stroke-dasharray="6 5"/>',
          txt(98,612,'A',21,'#7d858c'),txt(35,680,'Recycling',17),
          txt(250,700,'The closure and collar stay with B.',17,GREEN),
          txt(35,760,'Removing a middle module would require a bypass or a different arrangement; it is not shown here.',17),
          '</g></svg>']
    (HERE/'illustrations/modular_renewal.svg').write_text('\n'.join(s))


def calculate():
    rows=[]
    for count in [2,3,4]:
        radii=RADII[:count]
        centers=[[x,0,0] for x in positions(radii)]
        result=dict(spheres=count,radii=radii,centers=centers,
                    **view_factors(centers,radii,samples=1000000,seed=20261220))
        rows.append(result)
        print(count,result['loss_percent'],result['escape_by_sphere'],flush=True)
    (HERE/'growth_view_factors.json').write_text(json.dumps(rows,indent=2)+'\n')
    lines=['# View factors for the illustrated growth chain','',
           'Relative radii 1 : 1.4 : 1.9 : 2.5. Complete externally tangent spheres on a straight line.',
           'Equal-temperature black diffuse surfaces, cold space, and no connector/shielding geometry. One million rays per sphere; seed 20261220.','',
           '| Stage | Cluster radiation loss | Oldest sphere A loss | 95% sampling interval on cluster loss (percentage points) |',
           '|---|---:|---:|---:|']
    for r in rows:
        lines.append(f"| {r['spheres']} spheres | {r['loss_percent']:.2f}% | "
                     f"{100*(1-r['escape_by_sphere'][0]):.2f}% | ±{r['ci95_percentage_points']:.3f} |")
    lines += ['', 'Prepared rims and pressure-cap bulges in the growth illustration are omitted from this complete-sphere approximation.', '',
              'These are separate calculations for the new illustration, not the equal-sphere chain results in results.md. '
              'Sampling intervals do not include modeling uncertainty. Radii are illustrative, not an optimized size progression.', '']
    (HERE/'growth_view_factors.md').write_text('\n'.join(lines))
    return rows


def heat_path():
    s=start(1150,520,'Heat transport and heat rejection are distinct requirements')
    s += [txt(35,42,'Heat pipes move heat; the exterior still has to radiate it',29)]
    boxes=[(30,120,230,105,'Occupied cylinders',['Heat from people,','equipment, and rotation']),
           (315,120,230,105,'Collection network',['Air flow / liquid loops','gather and move heat']),
           (600,120,230,105,'Shell or heat pipes',['Conduct or transport heat','to emitting surfaces']),
           (885,120,230,105,'Exterior emission',['Radiating surface','with a view of space'])]
    for x,y,w,h,title,lines in boxes:
        s += [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="#f4f8fa" stroke="#718694"/>',
              txt(x+12,y+28,title,19),txt(x+12,y+60,lines[0],16),txt(x+12,y+84,lines[1],16)]
        if x<885:
            s += [f'<path d="M{x+w+8} 173 H{x+w+43} l-8 -6 m8 6 l-8 6" fill="none" stroke="{INK}" stroke-width="2"/>']
    s += [txt(35,295,'Neighboring spheres affect the last step: some outgoing radiation reaches another module.',19),
          txt(35,338,'Shielding, coatings, sunlight, temperature, and radiator placement determine the usable exterior.',19),
          txt(35,400,'Fixed population + larger sphere: more emitting area can help.',20,BLUE),
          txt(35,438,'Fixed population density + larger sphere: heat demand grows faster than surface area.',20,ORANGE),
          '</g></svg>']
    (HERE/'illustrations/modular_heat_path.svg').write_text('\n'.join(s))


def connection():
    s=start(1100,955,'Build a new sphere against a prepared, capped connection site')
    s += [txt(30,38,'Make the next connection around a prepared rim',28),
          txt(30,70,'One construction sequence: D stays pressurized behind its cap while the larger E is built beside it.',17)]
    titles=['1. D has a prepared, capped rim','2. Build E and complete the joint',
            '3. Equalize pressure; transfer loads','4. Remove cap; open the passage']
    captions=[['The dome closes the future connection site.','Its outward bulge is a built pressure cap.'],
              ['D’s cap remains its pressure boundary.','Complete E’s shell, seal, and structural collar.'],
              ['Both volumes are at operating pressure.','Verify the joint carries the intended loads.'],
              ['Remove the old cap in controlled sections.','E has its own prepared site for a later F.']]
    for i,(ox,oy) in enumerate([(20,100),(565,100),(20,500),(565,500)]):
        s += [f'<g transform="translate({ox},{oy})">',
              '<rect width="515" height="370" rx="8" fill="#fafbfd" stroke="#dce3e9"/>',
              txt(15,30,titles[i],20)]
        if i>0:
            fill='#eef6fb' if i>=2 else '#fafbfd'
            s += [f'<path d="M220 150 A105 105 0 1 1 220 200" fill="{fill}" stroke="{BLUE if i>=2 else "#81909a"}" stroke-width="3" stroke-dasharray="{"6 5" if i==1 else "none"}"/>',
                  txt(315,177,'E',22),txt(276,203,'pressurized' if i>=2 else 'unpressurized',15)]
            # Far edge of the larger sphere, including its next growth site.
            prepared_port(s,426.98,175,fill)
        s += ['<path d="M220 150 A75 75 0 1 0 220 200" fill="#eef6fb" stroke="#253b4a" stroke-width="3"/>',
              txt(142,177,'D',22),txt(99,203,'pressurized',15)]
        if i<3:
            s.append(f'<path d="M220 150 Q260 175 220 200" fill="#eef6fb" stroke="{GREEN}" stroke-width="3"/>')
        else:
            s.append('<rect x="216" y="153" width="8" height="44" fill="#eef6fb"/>')
        for y in [147,197]:
            s.append(f'<rect x="211" y="{y}" width="18" height="6" fill="{ORANGE}"/>')
        if i==0:
            s += [txt(285,170,'Prepared rim',17,ORANGE),txt(285,199,'and pressure cap',17,GREEN),
                  '<path d="M241 176 H274" stroke="#81909a"/>']
        s += [txt(22,310,captions[i][0],16),txt(22,340,captions[i][1],16),'</g>']
    s += [txt(30,912,'The cap is not an elastic bulge of the surrounding shell. The prepared rim is completed or adapted for the final joint.',16),
          '</g></svg>']
    (HERE/'illustrations/connection_sequence.svg').write_text('\n'.join(s))


if __name__=='__main__':
    growth()
    renewal()
    heat_path()
    connection()
    calculate()
