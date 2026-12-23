"""Warnings and displays: stall thresholds, terrain warning, synthetic and enhanced vision, flight recorders."""
import math

from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, EDGE, GREEN, INK, MUTED, ORANGE, PANEL, PURPLE, RED, section
from .cabin_ocean import simulator
from .earth_loading import jet
from .radar_planning import airliner, satellite

METAL, GLASS, SKIN, NIGHT = '#9db2c8', '#2b4a6b', '#c9d8e8', '#0b1a2e'
SOFT_BLUE, STALL = '#8db9f7', '#b3202e'


@diagram('ATPL_022_121')
def pro_022_121(b, t):
    """The chord turns about the trailing edge, from the wind line up: green, shaker, pusher, stall."""
    px, py, inner, outer, chord, now = 56, 590, 556, 610, 350, 12
    zones = ((0, 16, GREEN), (16, 23, AMBER), (23, 29, RED), (29, 37, STALL))

    def at(radius, angle):
        """Point at an angle above the wind line; the angles are widened, the real thresholds are a few degrees apart."""
        a = math.radians(angle)
        return px + radius * math.cos(a), py - radius * math.sin(a)

    def sweep(radius, start, end):
        return [at(radius, start + (end - start) * i / 16) for i in range(17)]

    for start, end, color in zones:
        b.poly(sweep(outer, start, end) + sweep(inner, end, start), color, DARK, 3)
    b.poly(sweep(outer, 29, 37) + sweep(inner, 37, 29), b.hatch(INK, 4, 16), INK, 3, opacity=.45)

    # Wind line, chord line and the angle between them
    b.line(*at(outer + 12, 0), px, py, CYAN, 4, '4 10')
    b.line(px, py, *at(inner - 6, now), INK, 4, '14 9')
    cuts = [(1 - math.cos(math.pi * i / 40)) / 2 for i in range(41)]

    def place(along, up):
        """Nose to the right: the trailing edge stays on the pivot."""
        a, u, v = math.radians(now), (1 - along) * chord, up * chord
        return px + u * math.cos(a) - v * math.sin(a), py - u * math.sin(a) - v * math.cos(a)

    b.poly([place(s, section(s)[1]) for s in cuts] + [place(s, section(s)[0]) for s in cuts[::-1]], SKIN, INK, 3)
    b.line(px, py, *place(0, 0), DARK, 3, '14 9')
    b.curve(sweep(470, 0, now), INK, 7, 26)
    b.callout(290, 436, t('Angle d’attaque', 'Angle of attack'), at(470, 4), INK, 34, weight=700)
    b.arrow(640, 660, 470, 660, CYAN, 9, size=30)
    b.arrow(228, 660, 58, 660, CYAN, 9, size=30)
    b.text(349, 660, t('Vent relatif', 'Relative wind'), 34, CYAN, weight=700)

    # Time left between the first warning and the stall
    arc = sweep(inner - 28, 16.3, 28.7)
    b.curve(arc[8:], AMBER, 6, 22)
    b.curve(arc[8::-1], AMBER, 6, 22)
    b.lines(496, 362, t(('Marge pour', 'réagir'), ('Time to', 'react')), 34, AMBER, 'end', 700, 1.15)
    b.tag(516, 188, t('Décrochage', 'Stall'), STALL, 34, INK)
    b.text(690, 610, t('Vol normal', 'Normal flight'), 34, GREEN, 'start', 700)

    def column(x, floor, lean):
        """Control column from the side, hinged on the floor, grip on the pilot's side."""
        with b.group(f'translate({x} {floor}) rotate({lean})'):
            b.line(0, 0, 0, -104, METAL, 15)
            b.line(0, -104, -20, -112, METAL, 11)
            b.path('M-34-140L-18-86', stroke=INK, width=17)

    for top, color, zone, name, role in ((142, RED, 26, t('Pousseur', 'Pusher'), t('il agit', 'it acts')),
                                         (364, AMBER, 19.5, t('Vibreur', 'Shaker'), t('il prévient', 'it warns'))):
        x, floor = 792, top + 182
        b.line(*at(outer + 4, zone), 700, top + (128 if color == RED else 60), color, 4)
        b.rect(700, top, 470, 206, PANEL, color, 4, 16)
        b.line(724, floor + 4, 960, floor + 4, METAL, 8, cap='butt')
        # Instrument panel under its glareshield, ahead of the column
        b.poly([(x + 104, floor - 124), (x + 166, floor - 124), (x + 166, floor), (x + 130, floor)], GLASS, METAL, 3)
        b.poly([(x + 78, floor - 140), (x + 172, floor - 140), (x + 172, floor - 122), (x + 90, floor - 122)], DARK, METAL, 3)
        b.line(x + 109, floor - 106, x + 121, floor - 48, CYAN, 9, cap='butt')
        if color == RED:
            b.line(x - 16, floor, x - 16, floor - 104, MUTED, 4, '7 8')
            b.line(x - 50, floor - 140, x - 34, floor - 86, MUTED, 4, '7 8')
            column(x - 16, floor, 24)
            b.arrow(x - 40, floor - 158, x + 64, floor - 158, color, 11, size=32)
        else:
            x += 14
            column(x, floor, 0)
            for side in (-1, 1):
                for reach in (32, 50):
                    middle = x - 26 + side * reach
                    b.path(f'M{middle} {floor - 140}Q{middle + side * 14} {floor - 113} {middle} {floor - 86}', stroke=color, width=6)
            b.circle(x, floor - 46, 17, color, DARK, 3)
        b.text(978, top + 80, name, 42, color, 'start', 700)
        b.text(978, top + 130, role, 34, INK, 'start', 600)


@diagram('ATPL_022_122')
def pro_022_122(b, t):
    """The radio altimeter measures straight down; the search ahead is computed along the path, from a position and a map."""
    ground, x, y, end = 590, 250, 335, 1170
    hill = [(690, ground), (760, 572), (822, 520), (872, 440), (920, 382), (962, 300), (1012, 262), (1052, 206), (1090, 250), (1126, 268), (end, 340)]
    slope = lambda level: next(x1 + (x2 - x1) * (y1 - level) / (y1 - y2) for (x1, y1), (x2, y2) in zip(hill, hill[1:]) if y2 <= level <= y1)
    height = lambda at: next((ground - y1 - (y2 - y1) * (at - x1) / (x2 - x1) for (x1, y1), (x2, y2) in zip(hill, hill[1:]) if x1 <= at <= x2), 0)
    top, low, near, split = y + 4, y + 76, 408, 640

    # Search corridor: detached from the nose, same height all along, drawn under the prolonged path
    for left, right, color in ((near, split, RED), (split, 980, AMBER)):
        b.rect(left, top, right - left, low - top, color, opacity=.42)
        b.poly([(right, top), (left, top), (left, low), (right, low)], stroke=color, width=4, closed=False, dash='12 9')
    b.poly([(x - 14, y + 26), (x + 14, y + 26), (x + 84, ground), (x - 84, ground)], BLUE, opacity=.5)
    b.terrain([(30, ground)] + hill)
    b.poly([(slope(low), low), *[p for p in hill[:8] if top < p[1] < low], (slope(top), top)], stroke=AMBER, width=13, closed=False)
    b.arrow(x + 136, y + 2, slope(y) - 12, y + 2, INK, 5, size=24)
    airliner(b, x, y, 1.08)

    satellite(b, 122, 172, 1, -8)
    b.arrow(146, 212, 206, 288, GREEN, 8, size=26)
    b.text(214, 166, t('Position GPS', 'GPS position'), 32, GREEN, 'start', 700)
    # Terrain database: the same hill, cell by cell
    left, foot, cell, columns, rows = 494, 265, 14, 15, 8
    east, up = (end - 120) / columns, (ground - 206) / rows
    b.rect(left - 14, 142, columns * cell + 28, 134, NIGHT, PURPLE, 4, 10)
    for column in range(columns):
        count = round(height(120 + (column + .5) * east) / up)
        for row in range(rows):
            b.rect(left + column * cell, foot - (row + 1) * cell, cell, cell, PURPLE if row < count else 'none', EDGE, 1.5)
    b.circle(left + (x - 120) / east * cell, foot - (ground - y) / up * cell, 9, GREEN, DARK, 2)
    b.arrow(left - 20, 236, x + 122, y - 28, PURPLE, 8, size=26)
    b.lines(left + columns * cell + 32, 208, t(('Base de données', 'du relief'), ('Terrain', 'database')), 32, PURPLE, 'start', 700, 1.15)

    b.text(338, 520, t('Radiosonde', 'Radio altimeter'), 34, SOFT_BLUE, 'start', 700)
    b.text(600, 448, t('Recherche devant', 'Look-ahead'), 34, INK, weight=700)
    for level, right, color, name in ((624, x + 84, SOFT_BLUE, 'GPWS'), (670, slope(low), INK, 'TAWS')):
        b.poly([(x - 84, level - 14), (x - 84, level + 6), (right, level + 6), (right, level - 14)], stroke=color, width=6, closed=False)
        b.text(right + 18, level, name, 38, color, 'start', 700)


@diagram('ATPL_022_125')
def pro_022_125(b, t):
    """One runway, one point of view, two origins: drawn from a map on the left, seen by a camera on the right."""
    wide, high, top, sky, near, end = 530, 300, 282, 104, 256, 124
    half = lambda v: (v - sky) * .95
    ridge = ((-270, 66), (-214, 34), (-168, 58), (-112, 20), (-52, 78), (-10, 92), (60, 88), (130, 52), (176, 68), (224, 30), (270, 56))

    def scene(left, drawn):
        """Approach view of the runway; the geometry is the same, only the colours and what glows differ."""
        above, far, land, runway, paint = ('#3f8fe0', '#8a6238', '#3f7d35', '#39424e', '#ffffff') if drawn else ('#7b8086', '#64696f', '#3b3f44', '#7d8288', '#a3a8ad')
        at = lambda u, v: (left + wide / 2 + u, top + v)
        with b.group(clip=b.clip(f'<rect x="{left}" y="{top}" width="{wide}" height="{high}" rx="12"/>')):
            b.rect(left, top, wide, high, above)
            b.poly([at(-270, sky)] + [at(*p) for p in ridge] + [at(270, sky)], far)
            b.rect(left, top + sky, wide, high - sky, land)
            if drawn:
                # Terrain of the database: a mesh that follows the same perspective
                for u, v in ridge[1:-1]:
                    b.line(*at(u, v), *at(u * 1.12, sky), '#c79a63', 2)
                for reach in (1.7, 3, 5.5, 14):
                    for side in (-1, 1):
                        b.line(*at(0, sky), *at(side * half(high) * reach, high), '#7fb86a', 2)
                for v in (111, 122, 142, 176, 232):
                    b.line(*at(-270, v), *at(270, v), '#7fb86a', 2)
            b.poly([at(-half(near), near), at(-half(end), end), at(half(end), end), at(half(near), near)], runway, paint, 4 if drawn else 1.5)
            for v1, v2 in ((133, 140), (148, 158), (168, 182), (194, 212)):
                b.poly([at(s * half(v) * .05, v) for s, v in ((-1, v1), (1, v1), (1, v2), (-1, v2))], paint)
            for share in (-.8, -.58, -.36, .36, .58, .8):
                b.poly([at(half(v) * (share + d), v) for d, v in ((-.06, 226), (.06, 226), (.06, 248), (-.06, 248))], paint)
            if not drawn:
                # Hot lamps, evenly spaced on the ground: nearer means larger and further apart
                lamps = [(side * half(v) * 1.05, v) for side in (-1, 1) for v in (sky + (near - sky) / (1 + .7 * i) for i in range(8))]
                lamps += [(half(near) * share, near + 4) for share in (-.75, -.5, -.25, 0, .25, .5, .75)] + [(u, 284) for u in (-56, -28, 0, 28, 56)]
                for u, v in lamps:
                    size = (v - sky) / (near - sky)
                    b.circle(*at(u, v), 3 + 8 * size, INK, opacity=.3)
                    b.circle(*at(u, v), 2 + 4 * size, '#ffffff')
        b.rect(left, top, wide, high, 'none', CYAN if drawn else ORANGE, 5, 12)

    scene(40, True)
    scene(630, False)
    # Memory: a position and a gridded globe
    satellite(b, 122, 172, 1, -8)
    b.arrow(150, 206, 184, 272, CYAN, 9, size=28)
    b.text(212, 170, 'Position', 34, CYAN, 'start', 700)
    x, y, r = 468, 190, 56
    b.circle(x, y, r, '#1d4f80', INK, 4)
    for reach in (.36, .78):
        b.path(f'M{x} {y - r}A{r * reach} {r} 0 0 0 {x} {y + r}A{r * reach} {r} 0 0 0 {x} {y - r}', stroke=SOFT_BLUE, width=2.5)
    b.line(x - r, y, x + r, y, SOFT_BLUE, 2.5)
    for up in (-28, 28):
        b.line(x - r * .866, y + up, x + r * .866, y + up, SOFT_BLUE, 2.5)
    b.arrow(402, 218, 366, 272, CYAN, 9, size=28)
    # Sight: the aeroplane from the front in mist, a camera in its nose
    x, y = 895, 186
    for side in (-1, 1):
        b.poly([(x, y + 14), (x + side * 236, y - 14), (x + side * 236, y - 8), (x, y + 32)], METAL, DARK, 2)
        b.circle(x + side * 86, y + 30, 19, INK, DARK, 2)
        b.circle(x + side * 86, y + 30, 13, GLASS)
        b.poly([(x, y - 14), (x + side * 82, y - 22), (x + side * 82, y - 17), (x, y - 4)], METAL, DARK, 2)
    b.poly([(x - 4, y - 58), (x + 4, y - 58), (x + 8, y - 24), (x - 8, y - 24)], METAL, DARK, 2)
    b.circle(x, y, 36, INK, DARK, 2)
    b.path(f'M{x - 25} {y - 9}Q{x} {y - 27} {x + 25} {y - 9}L{x + 20} {y}Q{x} {y - 9} {x - 20} {y}Z', GLASS)
    for u, v, reach in ((-256, -44, 146), (92, -44, 146), (-256, 38, 122), (116, 38, 122)):
        for low in (0, 22):
            b.curve([(x + u + low + reach * i / 32, y + v + low + 4 * math.sin(math.pi * i / 4)) for i in range(33)], '#6b7f95', 8)
    b.circle(x, y + 17, 12, DARK, ORANGE, 5)
    b.arrow(x, y + 32, x, 274, ORANGE, 9, size=28)

    for x, color, name, words in ((305, CYAN, t('SVS : base de données', 'SVS: database'), t('Ce qui devrait être là', 'What should be there')),
                                  (895, ORANGE, t('EVS : caméra infrarouge', 'EVS: infrared camera'), t('Ce qui est là', 'What is there'))):
        b.text(x, 618, name, 38, color, weight=700)
        b.text(x, 668, words, 34, INK, weight=600)


@diagram('ATPL_022_126')
def pro_022_126(b, t):
    """Two separate chains: the protected orange boxes lead to the investigation, the grey one to everyday work."""
    x, y = 600, 338
    jet(b, x, y)
    # Openings in the skin
    b.rect(196, y - 44, 176, 88, NIGHT, METAL, 4, 12)
    b.rect(690, y - 48, 262, 92, NIGHT, METAL, 4, 12)
    b.rect(216, y - 30, 136, 60, METAL, INK, 3, 6)
    b.text(284, y, 'ACMS', 36, DARK, weight=700)
    for left, name in ((706, 'CVR'), (828, 'FDR')):
        b.rect(left, y - 34, 108, 64, ORANGE, INK, 3, 6)
        b.text(left + 54, y - 2, name, 38, DARK, weight=700)

    # Sounds and values, to the investigation only
    glass = 822, 582
    b.arrow(760, 390, 792, 514, ORANGE, 10, size=32)
    b.arrow(882, 390, 852, 514, ORANGE, 10, size=32)
    for i, tall in enumerate((8, 20, 34, 16, 28, 40, 22, 10, 26, 12)):
        b.line(588 + 12 * i, 474 - tall / 2, 588 + 12 * i, 474 + tall / 2, ORANGE, 6)
    b.text(642, 524, t('Des sons', 'Sounds'), 32, ORANGE, weight=700)
    b.poly([(934, 446), (934, 492), (1064, 492)], stroke=MUTED, width=4, closed=False)
    b.curve([(942, 480), (964, 474), (988, 454), (1012, 464), (1036, 450), (1060, 456)], ORANGE, 6)
    b.text(1000, 524, t('Des valeurs', 'Values'), 32, ORANGE, weight=700)
    b.line(glass[0] + 38, glass[1] + 38, glass[0] + 78, glass[1] + 78, METAL, 18)
    b.circle(*glass, 52, NIGHT, INK, 10)
    b.curve([(glass[0] - 34, glass[1] + 6), (glass[0] - 16, glass[1] - 14), (glass[0] + 2, glass[1] + 14), (glass[0] + 18, glass[1] - 8), (glass[0] + 34, glass[1] + 2)], ORANGE, 6)
    b.text(930, 612, t('Enquête', 'Investigation'), 38, ORANGE, 'start', 700)

    # Data, to maintenance and to training
    b.arrow(240, 392, 190, 520, PURPLE, 10, size=32)
    b.arrow(288, 392, 402, 524, CYAN, 10, size=32)
    for i in range(3):
        airliner(b, 82 + 12 * (i % 2), 548 + 38 * i, .4)
    simulator(b, 214, 586, 1)
    with b.group('translate(452 588) rotate(40)'):
        b.path('M-11-62V-42L0-34L11-42V-62A25 25 0 0 1 10-17V28A17 17 0 1 1-10 28V-17A25 25 0 0 1-11-62Z', CYAN, DARK, 2)
        b.circle(0, 42, 7, NIGHT)
    b.text(170, 676, t('Entraînement', 'Training'), 36, PURPLE, weight=700)
    b.text(452, 676, 'Maintenance', 36, CYAN, weight=700)
