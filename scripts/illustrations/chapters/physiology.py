"""Human performance: the error chain, blood and oxygen, hypoxia, accelerations and the eye."""
import math

from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, GREEN, GROUND, INK, MUTED, ORANGE, PANEL, RED, polar

STEEL = '#9db2c8'
BLOOD = '#e5394d'


def gradient(b, stops, start, end):
    """Paint running between two points of the sheet; stops are (offset, colour, opacity)."""
    name = b.uid('grad')
    marks = ''.join(f'<stop offset="{at}" stop-color="{colour}" stop-opacity="{opacity}"/>' for at, colour, opacity in stops)
    b.add(f'<defs><linearGradient id="{name}" gradientUnits="userSpaceOnUse" x1="{start[0]}" y1="{start[1]}" x2="{end[0]}" y2="{end[1]}">{marks}</linearGradient></defs>')
    return f'url(#{name})'


@diagram('ATPL_040_101')
def pro_040_101(b, t):
    """Every barrier sends part of the chain back to normal flight, so the arrow gets thinner."""
    discs, y, r, normal = (136, 446, 756, 1066), 316, 88, 596
    names = ((t('Menace', 'Threat'), AMBER), (t('Erreur', 'Error'), ORANGE), (t('État indésirable', 'Undesired state'), RED), ('Accident', INK))
    for x, (name, colour) in zip(discs, names):
        b.circle(x, y, r, '#5b6672' if name == 'Accident' else PANEL, RED if name == 'Accident' else colour, 7)
        b.text(x, y + r + 36, name, 32, colour, weight=700)
    b.arrow(40, normal, 1165, normal, GREEN, 12, size=40)
    b.text(60, normal + 48, t('Vol normal', 'Normal flight'), 34, GREEN, 'start', 700)
    for left, right, width, name in zip(discs, discs[1:], (24, 15, 8), (('Anticiper', 'Anticipate'), ('Détecter', 'Detect'), ('Rétablir', 'Recover'))):
        x = (left + right) / 2
        b.arrow(left + r + 8, y, right - r - 6, y, MUTED, width, size=22 + width)
        for top in (y - 100, y + 28):
            b.rect(x - 10, top, 20, 72, GREEN, radius=5)
        b.text(x, y - 130, t(*name), 32, GREEN, weight=700)
        b.curve([(x, y + 104), (x, y + 150), (x + 12, y + 206), (x + 48, y + 246), (x + 108, normal - 7)], GREEN, 9, 32)
    # Threat: thunderstorm
    b.cloud(136, y - 18, .8, '#c3d2e2')
    b.poly([(142, y - 2), (116, y + 36), (134, y + 36), (124, y + 66), (160, y + 24), (141, y + 24), (156, y - 2)], AMBER)
    # Error: finger on a selector
    b.circle(416, y - 16, 38, '#2b4a6b', INK, 4)
    b.line(416, y - 16, 396, y - 42, INK, 7)
    with b.group(f'translate(428 {y + 6}) rotate(6)'):
        b.rect(-8, -11, 66, 22, '#f0c9a4', DARK, 2, 11)
        b.rect(34, -13, 48, 58, '#f0c9a4', DARK, 2, 14)
        for up in (12, 28):
            b.line(36, up, 56, up, DARK, 2)
    # Undesired state: too high above the descent path
    b.line(686, y - 4, 802, y + 52, INK, 4, '10 9')
    b.side_aeroplane(762, y - 28, .5, -14, gear=False)
    # Accident: the ground is reached
    with b.group(clip=b.clip(f'<circle cx="1066" cy="{y}" r="{r - 4}"/>')):
        b.rect(970, y + 42, 190, 60, GROUND)
    b.side_aeroplane(1058, y + 4, .5, -34, gear=False)


@diagram('ATPL_040_102')
def pro_040_102(b, t):
    """Body seen from the front: blue on the left, red on the right, the colour changes in the capillaries."""
    lungs = gradient(b, ((0, BLUE, 1), (1, RED, 1)), (400, 0), (640, 0))
    b.path('M506 178C500 138 454 132 424 164C394 196 380 236 384 272C420 262 470 264 506 252Z', STEEL, INK, 3, opacity=.55)
    b.path('M534 178C540 138 586 132 616 164C646 196 660 236 656 272C628 262 600 268 584 250C566 240 548 246 534 240Z', STEEL, INK, 3, opacity=.55)
    b.poly([(488, 180), (520, 160), (552, 180)], stroke=INK, width=8, closed=False)
    b.line(520, 132, 520, 160, INK, 12)
    for bow in (-16, 8, 32):
        b.curve([(384, 214), (440, 214 + bow), (520, 214 + bow), (600, 214 + bow), (656, 214)], lungs, 6)
    for x, y in ((420, 604), (478, 680), (520, 592), (562, 680), (620, 604)):
        b.circle(x, y, 24, '#d9c39a', DARK, 2)
        b.circle(x, y, 8, '#8a6d3b')
    for bow in (-26, 0, 26):
        b.curve([(384, 638), (440, 638 + bow / 2), (520, 638 + bow), (600, 638 + bow / 2), (656, 638)], lungs, 6)
    # Vessels: both circuits turn clockwise on the sheet
    for sign, colour in ((-1, BLUE), (1, RED)):
        side = lambda points: [(520 + sign * dx, y) for dx, y in points]
        b.curve(side([(134, 214), (212, 220), (246, 256), (212, 294), (150, 306), (80, 312), (48, 330), (40, 370)]), colour, 20)
        b.curve(side([(38, 430), (46, 474), (80, 492), (154, 502), (218, 526), (248, 580), (218, 628), (134, 638)]), colour, 20)
        b.arrow(520 + sign * 112 + 35, 309 - sign * 3, 520 + sign * 112 - 35, 309 + sign * 3, colour, 20, size=58)
        b.arrow(520 + sign * 120 - 37, 497 - sign * 5, 520 + sign * 120 + 37, 497 + sign * 5, colour, 20, size=58)
    b.path('M520 372C505 332 442 334 442 386C442 432 500 456 520 486Z', BLUE, INK, 3)
    b.path('M520 372C535 332 598 334 598 386C598 432 540 456 520 486Z', RED, INK, 3)
    b.line(520, 372, 520, 484, INK, 6)
    b.text(424, 396, t('Cœur droit', 'Right heart'), 30, '#8db9f7', 'end', 700)
    b.text(616, 396, t('Cœur gauche', 'Left heart'), 30, '#ff9aa6', 'start', 700)
    b.text(414, 552, t('pauvre en O₂', 'low in O₂'), 28, '#8db9f7', weight=600)
    b.text(628, 552, t('riche en O₂', 'rich in O₂'), 28, '#ff9aa6', weight=600)
    b.lines(142, 256, t(('Circuit', 'pulmonaire'), ('Pulmonary', 'circuit')), 32, INK, weight=700)
    b.lines(142, 560, t(('Circuit', 'général'), ('Systemic', 'circuit')), 32, INK, weight=700)
    b.callout(852, 680, t('Capillaires', 'Capillaries'), (590, 652), INK, 32, 'start')
    b.callout(142, 680, t('Cellules', 'Cells'), (460, 684), '#e8d3a8', 32)
    # Magnified alveolus: air above, capillary wrapped round the bottom
    x, y, r = 1010, 290, 136
    b.circle(618, 184, 13, 'none', CYAN, 4)
    b.line(631, 184, x - r + 28, 214, CYAN, 4)
    b.circle(x, y, r, '#0b1a2e', CYAN, 6)
    wall = gradient(b, ((0, BLUE, 1), (1, RED, 1)), (x - 70, 0), (x + 70, 0))
    b.curve([(x + dx, y + 8 + dy) for dx, dy in (polar(102, a) for a in range(250, 109, -10))], wall, 24)
    b.path(f'M{x - 26} {y - 128}V{y - 72}A82 82 0 1 0 {x + 26} {y - 72}V{y - 128}', '#dfe8f2', 'none')
    b.arrow(x - 13, y + 104, x - 13, y - 122, '#5b6672', 7, size=24)
    b.arrow(x + 13, y - 122, x + 13, y + 104, '#c2283c', 7, size=24)
    b.text(x - 24, y + 6, 'CO₂', 26, DARK, 'end', 700)
    b.text(x + 26, y + 6, 'O₂', 28, '#c2283c', 'start', 700)
    b.text(x, y + r + 34, t('Alvéole', 'Alveolus'), 32, CYAN, weight=700)


def bust(b, x, y, scale, skin, eyes, tilt=0):
    """Pilot with a headset, seen from the front; eyes go from 1 (open) to 0 (closed)."""
    with b.group(f'translate({x} {y}) rotate({tilt}) scale({scale})'):
        b.path('M-58 78Q-54 38 0 36Q54 38 58 78Z', '#dfe8f2', DARK, 3)
        b.rect(-13, 22, 26, 26, skin)
        b.poly([(-7, 44), (7, 44), (5, 78), (-5, 78)], DARK)
        b.path('M-32-12C-32-50 32-50 32-12C32 18 16 36 0 36C-16 36-32 18-32-12Z', skin, DARK, 3)
        b.path('M-36-10C-38-62 38-62 36-10', stroke=DARK, width=9)
        for side in (-1, 1):
            b.rect(side * 38 - 8, -20, 16, 30, '#2b4a6b', DARK, 2, 6)
            if eyes:
                b.circle(side * 13, -4, 5, DARK)
            if eyes < 1:
                b.line(side * 13 - 8, -8 if eyes else -2, side * 13 + 8, -8 if eyes else -2, DARK, 5)
        b.line(-9, 18, 9, 18, DARK, 4)


@diagram('ATPL_040_103')
def pro_040_103(b, t):
    """Thresholds stand at their true height; each dial shows its share of the useful time left at 20,000 ft."""
    left, right, ground, summit = 190, 1165, 686, 134
    y = lambda feet: ground - feet * .0126
    red, orange, yellow, green = '#8e2438', '#a8561f', '#8f7a1c', '#226b48'
    for low, high, colour in ((ground, y(7000), green), (y(7000), y(10000), yellow), (y(12000) + 1, y(22000), orange), (y(22000), summit, red)):
        b.rect(left, high, right - left, low - high, colour)
    b.rect(left, y(12000), right - left, y(10000) - y(12000), gradient(b, ((0, yellow, 1), (1, orange, 1)), (0, y(10000)), (0, y(12000))))
    b.line(left, y(7000), right, y(7000), INK, 4, cap='butt')
    b.line(left, y(22000), right, y(22000), INK, 4, cap='butt')
    b.arrow(left, ground, left, summit - 2, INK, 5, size=24)
    for feet, name in ((0, t('Sol', 'Ground')), (40000, t('40 000 ft', '40,000 ft'))):
        b.line(left - 12, y(feet), left, y(feet), INK, 4)
        b.text(left - 20, y(feet), name, 30, INK, 'end', 600)
    b.text(left + 24, y(22000) - 30, t('Critique', 'Critical'), 36, INK, 'start', 700)
    b.text(left + 24, y(12000) - 26, t('Perturbation', 'Disturbance'), 36, INK, 'start', 700)
    b.text(left + 24, y(7000) - 22, t('Réaction', 'Reaction'), 34, INK, 'start', 700)
    b.rect(470, y(8000), 260, y(6000) - y(8000), CYAN, DARK, 2, 6)
    b.text(600, y(6000) + 34, t('Altitude cabine', 'Cabin altitude'), 32, CYAN, weight=700)
    x, r = 690, 46
    b.lines(600, y(40000) + 26, t(('Temps', 'd’action utile'), ('Useful', 'time')), 34, INK, 'end', 700)
    for feet, minutes in ((20000, 30), (30000, 1.5), (40000, .3)):
        share = minutes / 30
        b.rect(x - 7, y(feet) - r - 14, 14, 16, STEEL)
        b.circle(x, y(feet), r, PANEL, INK, 6)
        if share == 1:
            b.circle(x, y(feet), r - 6, AMBER)
        else:
            (dx, dy) = polar(r - 6, 360 * share)
            b.path(f'M{x} {y(feet):.1f}V{y(feet) - r + 6:.1f}A{r - 6} {r - 6} 0 0 1 {x + dx:.1f} {y(feet) + dy:.1f}Z', AMBER, AMBER, 2)
    bust(b, 960, 640, .55, '#f0b48c', 1)
    bust(b, 960, 474, .72, '#dcc3b4', .5)
    bust(b, 960, 268, 1.1, '#b9c3d6', 0, 14)


@diagram('ATPL_040_104')
def pro_040_104(b, t):
    """One body, three loads: the blood follows the apparent weight."""
    head, heart, legs = 236, 372, 600
    for y, name in ((head, t('Cerveau', 'Brain')), (heart, t('Cœur', 'Heart')), (legs, t('Jambes', 'Legs'))):
        b.text(36, y, name, 32, INK, 'start', 700)
        b.line(186, y, 1165, y, MUTED, 3, '4 10')

    def body(x, colour, spread):
        """Seated pilot facing right, as rounded limbs; spread thickens the outline."""
        b.path(f'M{x - 26} 312C{x - 60} 330 {x - 58} 420 {x - 50} 490Q{x - 46} 517 {x - 18} 517H{x + 34}C{x + 42} 440 {x + 46} 340 {x + 16} 312Z', colour, colour, 2 * spread + 1)
        b.line(x - 2, 262, x - 6, 330, colour, 30 + 2 * spread)
        b.poly([(x - 18, 492), (x + 116, 492), (x + 116, 640)], stroke=colour, width=50 + 2 * spread, closed=False)
        b.line(x + 116, 650, x + 152, 650, colour, 30 + 2 * spread)
        b.path(f'M{x - 40} 238C{x - 42} 176 {x + 44} 174 {x + 42} 226L{x + 56} 248L{x + 42} 254C{x + 42} 288 {x + 20} 288 {x} 284C{x - 26} 280 {x - 40} 262 {x - 40} 238Z', colour, colour, 2 * spread + 1)

    loads = ((290, '1 g', ((0, .5), (1, .5)), 1), (600, '+Gz', ((0, .03), (.32, .2), (.6, .9), (1, 1)), 2.4), (920, '−Gz', ((0, 1), (.2, .9), (.42, .4), (.65, .08), (1, .03)), -2.4))
    for x, name, spread, load in loads:
        b.path(f'M{x - 74} 300L{x - 84} 540H{x + 74}', stroke='#35506f', width=22)
        body(x, INK, 4)
        body(x, '#22344b', 0)
        mask = b.uid('mask')
        b.add(f'<defs><mask id="{mask}" maskUnits="userSpaceOnUse" x="0" y="0" width="1200" height="720">')
        body(x, '#ffffff', 0)
        b.add('</mask></defs>')
        paint = gradient(b, [(at, BLOOD, amount) for at, amount in spread], (0, 190), (0, 665))
        b.add(f'<g mask="url(#{mask})">')
        b.rect(x - 90, 170, 280, 510, paint)
        b.add('</g>')
        b.line(x, heart, x, head, INK, 3)
        b.circle(x, head, 7, INK)
        b.path(f'M{x} {heart + 18}C{x - 34} {heart - 6} {x - 14} {heart - 24} {x} {heart - 8}C{x + 14} {heart - 24} {x + 34} {heart - 6} {x} {heart + 18}Z', INK, DARK, 2)
        b.text(x + 10, 150, name, 42, AMBER, weight=700)
        length = 70 * abs(load)
        top, bottom = 352 - length / 2, 352 + length / 2
        b.arrow(x + 122, *((top, x + 122, bottom) if load > 0 else (bottom, x + 122, top)), AMBER, 12 if load == 1 else 26, size=30 if load == 1 else 56)
    b.lines(412, 274, t(('poids', 'apparent'), ('apparent', 'weight')), 28, AMBER, weight=600, gap=1.15)


@diagram('ATPL_040_105')
def pro_040_105(b, t):
    """Right eye seen from above, 20 pixels to the millimetre: the cornea bends light twice as much as the lens."""
    x, axis, r, inner = 560, 416, 240, 224
    front = x - math.sqrt(r ** 2 - 116 ** 2)
    cornea = lambda up: front + math.sqrt(156 ** 2 - 116 ** 2) - math.sqrt(156 ** 2 - up ** 2)

    def wall(angle, radius):
        """Point of the wall at a clockwise angle from the axis, at the back of the eye."""
        return x + radius * math.cos(math.radians(angle)), axis + radius * math.sin(math.radians(angle))

    def layer(start, stop, radius, colour, width):
        (x1, y1), (x2, y2) = wall(start, radius), wall(stop, radius)
        b.path(f'M{x1:.1f} {y1:.1f}A{radius} {radius} 0 {int(stop - start > 180)} 1 {x2:.1f} {y2:.1f}', stroke=colour, width=width, cap='butt')

    # The blind spot lies 15 degrees from the fovea, seen from a point 17 mm in front of the retina.
    blind, limbus = math.degrees(math.asin(math.radians(15) * 17 / 12)), 180 - math.degrees(math.asin(116 / r))
    b.circle(x, axis, r - 4, '#1b3a5c')
    bulge = f'M{front:.1f} {axis - 116}A156 156 0 0 0 {front:.1f} {axis + 116}'
    b.path(bulge + 'Z', '#1b3a5c')
    layer(-limbus, limbus, r, '#e8eef5', 16)
    b.path(bulge, stroke=CYAN, width=14)
    layer(-105, 105, inner, ORANGE, 18)
    (x1, y1), (x2, y2) = wall(-9, inner - 10), wall(9, inner - 10)
    b.path(f'M{x1:.1f} {y1:.1f}Q{x + inner + 20} {axis} {x2:.1f} {y2:.1f}Z', '#1b3a5c')
    # Optic nerve through the wall
    root, end = wall(blind, inner + 8), wall(blind + 4, r + 190)
    b.line(*root, *end, '#e9d9a6', 56, cap='butt')
    for shift in (-14, 0, 14):
        b.line(root[0] - shift * .5, root[1] + shift, end[0] - shift * .5, end[1] + shift, '#a8925a', 3, cap='butt')
    b.circle(*wall(blind, inner - 6), 20, DARK, INK, 3)
    # Iris on both sides of the pupil, lens hung just behind
    iris, lens = x - 190, x - 148
    for side in (-1, 1):
        b.line(lens, axis + side * 92, x - 176, axis + side * 148, MUTED, 3)
        b.line(iris, axis + side * 80, iris - 8, axis + side * 130, GREEN, 18)
    b.line(iris, axis - 66, iris, axis + 66, INK, 3, '7 8')
    b.path(f'M{lens} {axis - 94}A200 200 0 0 0 {lens} {axis + 94}A120 120 0 0 0 {lens} {axis - 94}Z', '#bfe3f5', INK, 3, opacity=.8)
    fovea, entry = x + inner + 3, cornea(50)
    at_lens = 50 - (lens - entry) * math.tan(math.radians(4.2))
    for side in (-1, 1):
        b.arrow(36, axis + side * 50, 160, axis + side * 50, AMBER, 6, size=28)
        b.poly([(140, axis + side * 50), (entry, axis + side * 50), (lens, axis + side * at_lens), (fovea, axis)], stroke=AMBER, width=6, closed=False)
    b.callout(150, 230, t('Cornée', 'Cornea'), (cornea(84), axis - 84), CYAN, 32)
    b.callout(230, 160, 'Iris', (iris - 4, axis - 106), GREEN, 32)
    b.callout(170, 610, t('Pupille', 'Pupil'), (iris, axis + 60), INK, 32)
    b.callout(560, 290, t('Cristallin', 'Lens'), (lens + 22, axis - 62), '#bfe3f5', 32)
    b.callout(900, 200, t('Rétine', 'Retina'), wall(-38, inner), ORANGE, 32, 'start')
    b.callout(900, axis, t('Fovéa', 'Fovea'), (fovea, axis), AMBER, 32, 'start')
    b.callout(560, 560, t('Tache aveugle', 'Blind spot'), (wall(blind, inner - 6)[0] - 14, wall(blind, inner - 6)[1] + 14), INK, 32)
    b.text(1010, 660, t('Nerf optique', 'Optic nerve'), 32, '#e9d9a6', weight=700)
