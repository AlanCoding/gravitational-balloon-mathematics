"""Simple cross-section; colors identify components, not computed stresses."""
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
INK, BLUE, ORANGE = '#203449', '#277eaa', '#bb6325'


def font(size):
    for path in ['/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',
                 '/usr/share/fonts/google-noto-vf/NotoSans[wght].ttf']:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default(size=size)


def structure_diagram():
    img = Image.new('RGB', (1800, 1330), 'white')
    d = ImageDraw.Draw(img)
    def text(x, y, s, size=27, color=INK):
        d.text((x, y), s, font=font(size), fill=color)
    def arrow(a, b, color=ORANGE):
        d.line([a, b], fill=color, width=5)
        phi = math.atan2(b[1]-a[1], b[0]-a[0])
        d.polygon([b]+[(b[0]-17*math.cos(phi+s), b[1]-17*math.sin(phi+s))
                      for s in [-.45, .45]], fill=color)
    text(50, 20, 'Direct docking: stresses around the opening', 46)
    text(50, 85, 'Axial cross-section • atmosphere-side reinforcement • no long connecting tube', 28)
    # Two truncated spherical shells sharing a finite circular opening.
    seam, cy, a = 720, 390, 72
    for radius, side in [(230, -1), (260, 1)]:
        theta = math.asin(a/radius)
        cx = seam+side*math.sqrt(radius**2-a**2)
        lo, hi = (theta, 2*math.pi-theta) if side == -1 else (math.pi+theta, 3*math.pi-theta)
        pts = [(cx+radius*math.cos(lo+(hi-lo)*i/500),
                cy+radius*math.sin(lo+(hi-lo)*i/500)) for i in range(501)]
        d.polygon(pts, fill='#f1f7fb')
        d.line(pts, fill=BLUE, width=7)
    d.rectangle((seam-12, cy-a+3, seam+12, cy+a-3), fill='#f1f7fb')
    for y, sign in [(cy-a, 1), (cy+a, -1)]:
        # Two cross-sections of ONE annular reinforcement, projecting into air.
        d.rounded_rectangle((seam-31, min(y, y+sign*25), seam+31, max(y, y+sign*25)),
                            radius=9, fill=ORANGE)
    text(350, 400, 'atmosphere', 28)
    text(990, 400, 'atmosphere', 28)
    text(630, 160, 'vacuum', 27)
    text(1325, 270, 'One annular collar', 25, ORANGE)
    text(1325, 310, 'appears twice in', 25, ORANGE)
    text(1325, 350, 'this section.', 25, ORANGE)
    d.line([(1320, 300), (1130, 230), (750, cy-a+10)], fill=ORANGE, width=3)
    text(1325, 455, 'Passage through', 25)
    text(1325, 495, 'the shared opening', 25)
    d.line([(1320, 490), (1170, 610), (740, cy)], fill=INK, width=2)
    text(50, 695, 'Local shaping makes a finite opening; nominal spheres can be almost tangent. Geometry is exaggerated.', 25)
    d.rounded_rectangle((35, 755, 885, 1230), radius=18, fill='#f3f6f8')
    d.rounded_rectangle((920, 755, 1765, 1230), radius=18, fill='#f3f6f8')
    text(60, 775, '1  The surrounding shell carries the load', 31)
    text(60, 830, 'Far away: nearly uniform biaxial tension.', 27)
    text(60, 880, 'Near the rim:', 27)
    text(90, 925, '• In-plane stress redistributes around the opening.', 25)
    text(90, 970, '• Shell / collar mismatch creates bending + shear.', 25)
    text(90, 1015, '• Fillets and attachment edges can have peaks.', 25)
    text(60, 1090, 'A rigid collar does not, by itself, solve these stresses.', 26, ORANGE)
    text(60, 1160, 'Smooth, gradual reinforcement spreads the transfer.', 25)
    text(945, 775, '2  Bending makes the two faces different', 30)
    text(945, 830, 'Illustrative stress across thickness, not a calculation', 25)
    # Stress-vs-thickness graph: membrane constant and total linear stress.
    x0, y0 = 1100, 1080
    arrow((x0, 1110), (x0, 875), INK)
    arrow((1070, y0), (1620, y0), INK)
    d.line([(1330, 910), (1330, 1050)], fill=BLUE, width=4)
    d.line([(1190, 910), (1500, 1050)], fill=ORANGE, width=6)
    text(950, 910, 'face A', 24)
    text(950, 1010, 'face B', 24)
    text(1515, 1085, 'tension', 24)
    text(1365, 885, 'membrane', 23, BLUE)
    text(1365, 925, '+ bending', 23, ORANGE)
    text(945, 1145, 'σ(face) ~ N/t ± 6M/t²', 34)
    text(50, 1260, 'Failure concerns: local yielding, cracking at the joint, and possible local compression from bending.', 26)
    img.save(HERE / 'illustrations/structural_load_paths.png')


if __name__ == '__main__':
    structure_diagram()
