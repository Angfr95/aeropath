"""Augmented satellite navigation, performance-based navigation and IFR radiotelephony."""
import math

from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, EDGE, GREEN, GREY, GROUND, INK, MUTED, ORANGE, PANEL, PURPLE, RED, polar
from .radar_planning import airliner, satellite

METAL, FACE, GLASS, YELLOW = '#9db2c8', '#0b1016', '#2b4a6b', '#ffd21f'


def link(b, start, end, color, width=5, size=20, gaps=(0, 0)):
    """Arrow between two things, cut short at each end so that it touches neither."""
    way, far = math.atan2(end[1] - start[1], end[0] - start[0]), math.dist(start, end)
    near, last = gaps[0], far - gaps[1]
    b.arrow(start[0] + near * math.cos(way), start[1] + near * math.sin(way), start[0] + last * math.cos(way), start[1] + last * math.sin(way), color, width, size=size)


def antenna(b, x, foot, height, color=INK, waves=()):
    """Lattice mast standing on the ground, with a wave front on each side for every radius given."""
    top = foot - height
    b.poly([(x - height * .22, foot), (x, top), (x + height * .22, foot)], stroke=color, width=5, closed=False)
    b.line(x - height * .12, foot - height * .45, x + height * .12, foot - height * .45, color, 4)
    b.circle(x, top, 7, color)
    for reach in waves:
        for side in (90, -90):
            b.curve([(x + dx, top + dy) for dx, dy in (polar(reach, side + a) for a in range(-40, 41, 10))], color, 4)


def dial(b, x, y, r, needles, name=''):
    """Altimeter: ten marks, a short name in the lower half, one needle for each (angle, share of the radius)."""
    b.circle(x, y, r, FACE, INK, 4)
    for tick in range(0, 360, 36):
        (x1, y1), (x2, y2) = polar(r - 4, tick), polar(r - 11, tick)
        b.line(x + x1, y + y1, x + x2, y + y2, INK, 3)
    if name:
        b.text(x, y + r * .37, name, max(22, r * .44), AMBER, weight=700)
    for angle, share in needles:
        dx, dy = polar(r * share, angle)
        b.line(x, y, x + dx, y + dy, INK, 5)
    b.circle(x, y, 5, INK)


def parked(b, x, ground, scale, left=False):
    """Jet on its wheels, nose to the right unless left is set."""
    with b.group(f'translate({x} {ground - 46 * scale:.1f}) scale({-1 if left else 1} 1)'):
        for wheel in (84, -8):
            b.line(wheel * scale, 14 * scale, wheel * scale, 38 * scale, METAL, 6 * scale)
            b.circle(wheel * scale, 38 * scale, 8 * scale, DARK, INK, 2)
        airliner(b, 0, 0, scale)


@diagram('ATPL_062_113')
def pro_062_113(b, t):
    """Same aeroplane, same GPS signals; only the amber path changes: from the aerodrome, from space, from on board."""
    ground, plane_y = 640, 452
    for left, name, middle in ((30, 'GBAS', 186), (414, 'SBAS', 112), (798, 'ABAS', 186)):
        b.rect(left, 132, 372, 566, PANEL, EDGE, 2, 14)
        b.rect(left + 2, ground, 368, 44, GROUND)
        b.text(left + 24, 170, name, 40, INK, 'start', 700)
        plane = left + middle, plane_y
        for side in (-1, 1):
            spot = left + middle + side * (76 if name != 'SBAS' else 50), 330
            link(b, spot, plane, CYAN, 3.5, 16, (30, 34))
            satellite(b, *spot, .46)
        b.text(left + middle, 294, 'GPS', 28, CYAN, weight=700)
        airliner(b, *plane, .62)

    left = 30
    antenna(b, left + 62, ground, 74, AMBER, (18, 32))
    link(b, (left + 62, ground - 74), (left + 186, plane_y), AMBER, 9, 28, (42, 30))
    b.rect(left + 190, ground - 5, 164, 9, INK)
    b.lines(left + 150, 556, t(('VHF,', 'environ 20 NM'), ('VHF,', 'about 20 NM')), 28, AMBER, 'start', 700, 1.2)
    b.text(left + 24, ground + 23, t('Station au sol', 'Ground station'), 28, INK, 'start', 700)

    left = 414
    centre, relay = (left + 312, ground - 58), (left + 296, 190)
    for x in (44, 118, 192):
        antenna(b, left + x, ground, 48, AMBER)
    b.arrow(left + 44, ground - 64, left + 262, ground - 64, AMBER, 5, size=18)
    b.rect(left + 268, ground - 52, 88, 52, METAL, INK, 2.5, 3)
    for i in range(3):
        b.rect(left + 278 + 26 * i, ground - 36, 16, 18, GLASS)
    link(b, centre, relay, AMBER, 9, 28, (6, 34))
    link(b, relay, (left + 166, plane_y), AMBER, 9, 28, (42, 20))
    satellite(b, *relay, .84)
    b.lines(left + 24, 228, t(('Satellite', 'géostationnaire'), ('Geostationary', 'satellite')), 26, AMBER, 'start', 700, 1.15)
    b.lines(left + 254, 412, t(('Bande', 'GPS'), ('Band of', 'GPS')), 28, AMBER, weight=700, gap=1.15)
    b.text(left + 24, ground + 23, t('Réseau au sol', 'Ground network'), 28, INK, 'start', 700)

    left = 798
    b.poly([(left + 166, 504), (left + 186, 478), (left + 206, 504)], AMBER)
    b.rect(left + 18, 502, 336, 130, FACE, AMBER, 4, 14)
    b.line(left + 72, 550, left + 300, 550, AMBER, 6)
    dial(b, left + 72, 550, 40, ((48, .75), (310, .5)), 'ALT')
    for x, value in ((186, 'GNSS'), (300, 'IRS')):
        b.rect(left + x - 42, 526, 84, 48, '#2d62ad' if x == 186 else METAL, INK, 3, 6)
        b.text(left + x, 550, value, 26, INK if x == 186 else DARK, weight=700)
    b.text(left + 226, 604, t('Altimètre et IRS', 'Altimeter and IRS'), 28, AMBER, weight=700)


@diagram('ATPL_062_114')
def pro_062_114(b, t):
    """Half deflection everywhere: the amber distance stays the same above and is halved below."""
    far, near, apex, half = 260, 705, 1150, 102
    upper, lower, row, threshold = 262, 570, 416, 930
    funnel = lambda x: half * (apex - x) / (apex - far)
    edges = lambda axis, width: [(40, axis - width(40)), (threshold, axis - width(threshold)), (threshold, axis + width(threshold)), (40, axis + width(40))]
    spread = math.degrees(math.atan2(half, apex - far))
    arc = [(apex + dx, lower + dy) for dx, dy in (polar(560, 270 - spread * i / 8) for i in range(9))]
    b.poly([(apex, lower)] + arc, INK, opacity=.28)
    for axis, width in ((upper, lambda x: half), (lower, funnel)):
        corners = edges(axis, width)
        b.poly(corners, CYAN, opacity=.13)
        b.line(*corners[0], *corners[1], CYAN, 6)
        b.line(*corners[3], *corners[2], CYAN, 6)
        b.rect(threshold, axis - 17, 200, 34, GREY, INK, 3)
        b.line(threshold + 16, axis, threshold + 186, axis, INK, 3, '16 12')
        b.line(40, axis, threshold - 8, axis, INK, 3, '14 10')
        for x in (far, near):
            away = width(x) / 2
            b.aeroplane(x, axis - away, .27, 90, INK)
            b.line(x - 40, axis, x - 40, axis - away, AMBER, 9, cap='butt')
            b.line(x - 52, axis - away, x - 28, axis - away, AMBER, 4)
    for side in (-1, 1):
        b.line(threshold, lower + side * funnel(threshold), apex, lower, CYAN, 3, '4 9')

    # The needle of both aeroplanes of a column: half of the scale, towards the centre line.
    for x in (far, near):
        b.rect(x - 84, row - 27, 168, 54, FACE, METAL, 4, 10)
        for dot in (-60, -30, 30, 60):
            b.circle(x + dot, row, 5, INK)
        b.line(x, row - 8, x, row + 8, INK, 3)
        b.line(x + 30, row - 20, x + 30, row + 20, AMBER, 8)
    b.text((far + near) / 2, row, t('Même déviation', 'Same deflection'), 32, AMBER, weight=700)

    b.text(60, upper + 56, t('Linéaire', 'Linear'), 40, CYAN, 'start', 700)
    b.text(60, lower + 56, t('Angulaire', 'Angular'), 40, CYAN, 'start', 700)
    for side in (-1, 1):
        b.measure(480, upper, 480, upper + side * (half - 4), '', INK)
        b.text(498, upper + side * half / 2, t('0,3 NM', '0.3 NM'), 32, INK, 'start', 700)
    b.text(50, upper - 24, t('Axe', 'Centre line'), 26, INK, 'start', 600)
    b.text(1030, upper - 44, t('Piste', 'Runway'), 30, INK, weight=600)
    b.curve(arc, INK, 5)
    b.callout(760, 662, t('Angle fixe', 'Fixed angle'), arc[4], INK, 32, weight=700)
    b.text(1166, 684, t('Largeurs agrandies', 'Widths enlarged'), 24, MUTED, 'end')


@diagram('ATPL_062_115')
def pro_062_115(b, t):
    """Side view above, the corridor seen from above below it, its half-width to scale: 10, 5, 1 then 0.3 NM."""
    edge, column, axis, mile = 30, 285, 592, 9.4
    pale = '#8fc0ff'
    cells = [(t('Océan', 'Ocean'), ('RNAV 10', 'RNP 4', 'RNP 2')), (t('En route', 'En route'), ('RNAV 5', 'RNAV 2', 'RNP 2')),
             (t('Arrivée, départ', 'Arrival, departure'), ('RNAV 1', 'RNP 1')), (t('Approche', 'Approach'), ('RNP APCH',))]
    for i, (phase, names) in enumerate(cells):
        left, x = edge + i * column, edge + (i + .5) * column
        b.rect(left, 130, column, 568, PANEL if i % 2 else '#1b3049')
        b.text(x, 156, phase, 31, INK, weight=700)
        for j, name in enumerate(names):
            y = 201 + 49 * j
            if name.startswith('RNP'):
                b.tag(x, y, name, AMBER, 26)
            else:
                b.text(x, y, name, 28, pale, weight=700)
    b.callout(edge + 3.5 * column, 270, t('Alerte à bord', 'On-board alert'), (edge + 3.5 * column, 224), AMBER, 30, weight=700)

    ground, cruise = 470, 362
    b.rect(edge, ground - 8, column, 20, BLUE)
    b.poly([(315, ground + 12), (315, ground - 8), (350, ground - 22), (420, ground - 30), (480, ground - 46), (530, ground - 26), (600, ground - 14), (1170, ground - 8), (1170, ground + 12)], GROUND)
    b.rect(1062, ground - 13, 100, 8, INK)
    path = [(edge + 6, cruise), (330, cruise), (585, cruise), (650, cruise + 4), (840, 412), (890, 420), (940, 424), (1066, ground - 15)]
    b.poly(path, stroke=INK, width=5, closed=False)
    airliner(b, 172, cruise, .5)

    start = lambda i: edge + i * column
    steps = [(start(0), 10), (start(1), 5), (start(2), 1), (start(3) + 100, .3), (1112, None)]
    for (x, value), (stop, _) in zip(steps, steps[1:]):
        b.rect(x, axis - value * mile, stop - x, 2 * value * mile, CYAN, opacity=.55 if value > 1 else 1)
    b.line(edge, axis, start(2), axis, INK, 3, '14 10')
    b.rect(1112, axis - 7, 50, 14, GREY, INK, 2.5)
    for i, value in ((0, 10), (1, 5)):
        x = start(i) + 110
        b.measure(x, axis, x, axis - value * mile, '', INK)
        b.text(x + 20, axis - value * mile / 2, f'{value} NM', 32, INK, 'start', 700)
    b.callout(start(2) + 142, axis - 48, '1 NM', (start(2) + 142, axis - mile), INK, 32, weight=700)
    b.callout(start(3) + 142, axis - 48, t('0,3 NM', '0.3 NM'), (start(3) + 142, axis - 3), INK, 32, weight=700)
    b.lines(start(3), 654, t(('Vu de dessus :', 'valeur de chaque côté de l’axe'), ('Seen from above:', 'value on each side of the axis')), 28, CYAN, weight=600, gap=1.2)


@diagram('ATPL_062_116')
def pro_062_116(b, t):
    """Four levels from the path wanted to the true position; the total is the sum of the three steps on the picture."""
    desired, coded, estimated, true = 628, 556, 428, 226
    x, errors, total = 180, 760, 960
    b.line(40, desired, 1160, desired, INK, 8)
    b.line(40, coded, 786, coded, CYAN, 6, '20 13', 'butt')
    b.line(x + 78, estimated, errors + 40, estimated, MUTED, 3, '3 10')
    b.line(x + 78, true, total + 60, true, MUTED, 3, '3 10')
    with b.group(f'translate({x} {estimated}) rotate(90) scale(.8)'):
        b.add('<path fill="#58dfed" fill-opacity=".22" stroke="#58dfed" stroke-width="4" stroke-dasharray="9 6" stroke-linejoin="round" d="M0-80C-12-74-13-45-10-20L-85 17-85 30-10 15-6 58-30 75-30 83 0 74 30 83 30 75 6 58 10 15 85 30 85 17 10-20C13-45 12-74 0-80Z"/>')
    b.aeroplane(x, true, .8, 90, INK)
    for low, high, name, colour in ((desired, coded, 'PDE', PURPLE), (coded, estimated, 'FTE', GREEN), (estimated, true, 'NSE', '#8fc0ff')):
        middle = (low + high) / 2
        b.arrow(errors, middle, errors, low - 5, colour, 6, size=20)
        b.arrow(errors, middle, errors, high + 5, colour, 6, size=20)
        b.text(errors + 24, middle, name, 40, colour, 'start', 700)
    b.arrow(total, 420, total, desired - 5, AMBER, 13, size=38)
    b.arrow(total, 420, total, true + 5, AMBER, 13, size=38)
    b.text(total + 36, (desired + true) / 2, 'TSE', 56, AMBER, 'start', 700)
    b.text(290, true - 34, t('Position réelle', 'True position'), 34, INK, 'start', 700)
    b.text(290, estimated - 34, t('Position estimée', 'Estimated position'), 34, CYAN, 'start', 700)
    b.text(290, coded - 32, t('Route codée', 'Coded path'), 34, CYAN, 'start', 700)
    b.text(290, desired + 40, t('Route voulue', 'Desired path'), 34, INK, 'start', 700)


@diagram('ATPL_062_117')
def pro_062_117(b, t):
    """One slope, three heights to stop at; severe cold flattens a barometric slope in the ratio 2.5 to 3."""
    start, threshold, top, ground = 40, 985, 262, 634
    drop = (ground - 8 - top) / (threshold - start)
    slope = lambda x, share=1: ground - 8 - share * drop * (threshold - x)
    tilt = -math.degrees(math.atan(drop))
    b.terrain([(30, 652), (90, 640), (150, 610), (196, 572), (236, 590), (290, 566), (340, 604), (400, 632), (480, ground), (1170, ground)])
    b.rect(threshold - 20, ground - 5, 180, 10, INK)
    b.line(start, slope(start, 2.5 / 3), threshold, slope(threshold), ORANGE, 6, '18 12')
    b.line(start, slope(start), threshold, slope(threshold), CYAN, 8)
    for y, name, kind, colour in ((362, 'LNAV', '2D, MDA', PURPLE), (452, 'LNAV/VNAV', '3D, DA', GREEN), (542, 'LPV', '3D, DA', INK)):
        x = threshold - (ground - 8 - y) / drop
        b.line(x + 62, y, 1160, y, colour, 5, '16 11')
        b.side_aeroplane(x, y, .5, tilt, INK, gear=False)
        b.text(x + 92, y - 30, t(f'{name} : {kind}', f'{name}: {kind}'), 34, colour, 'start', 700)
    satellite(b, 116, 176, 1)
    b.text(212, 176, 'SBAS', 38, INK, 'start', 700)
    b.lines(60, 482, t(('Baro-VNAV', 'par grand froid'), ('Baro-VNAV in', 'severe cold')), 30, ORANGE, 'start', 700, 1.2)
    b.line(130, 436, 130, slope(130, 2.5 / 3) + 4, ORANGE, 2.5)
    b.circle(130, slope(130, 2.5 / 3), 5, ORANGE)


@diagram('ATPL_090_101')
def pro_090_101(b, t):
    """True angles: 040 and 035 opened at the station, 220 opened at the aeroplane, on one single line."""
    station, bearing, length = (400, 640), 40, 520

    def at(degrees, radius, origin=station):
        dx, dy = polar(radius, degrees)
        return origin[0] + dx, origin[1] + dy

    plane = at(bearing, length)
    arc = lambda origin, radius, first, last: [at(first + (last - first) * i / 24, radius, origin) for i in range(25)]
    b.line(*station, *plane, INK, 5)
    b.arrow(*station, *at(0, 490), INK, 6, size=26)
    b.line(*station, *at(5, 462), MUTED, 5, '16 10')
    tip = at(5, 490)
    b.poly([tip, at(5 + 158, 26, tip), at(5 + 202, 26, tip)], MUTED)
    b.curve(arc(station, 340, 0, bearing), CYAN, 7, 26)
    b.curve(arc(station, 215, 5, bearing), MUTED, 7, 26)
    b.text(*at(24, 392), 'QDR 040', 36, CYAN, weight=700)
    b.text(*at(24, 268), 'QTE 035', 34, MUTED, weight=700)
    antenna(b, station[0], station[1] + 46, 46, INK)

    b.line(*plane, plane[0], plane[1] - 104, INK, 3, '8 7')
    b.curve(arc(plane, 84, 0, 220), GREEN, 7, 26)
    b.aeroplane(*plane, .5, 220, INK)
    shift = polar(28, bearing + 90)
    (x1, y1), (x2, y2) = at(bearing, length - 120), at(bearing, 120)
    b.arrow(x1 + shift[0], y1 + shift[1], x2 + shift[0], y2 + shift[1], GREEN, 10, size=32)
    b.text(plane[0] + 108, plane[1], 'QDM 220', 40, GREEN, 'start', 700)

    b.text(station[0] - 20, 176, t('Nord magnétique', 'Magnetic north'), 30, INK, 'end', 700)
    b.text(tip[0] + 20, 160, t('Nord vrai', 'True north'), 30, MUTED, 'start', 700)
    b.text(station[0] - 40, 652, t('Station VDF', 'VDF station'), 32, INK, 'end', 700)
    b.text(690, 580, t('QDM : vers la station', 'QDM: to the station'), 32, GREEN, 'start', 700)
    b.text(690, 632, t('QDR, QTE : depuis la station', 'QDR, QTE: from the station'), 32, INK, 'start', 700)


@diagram('ATPL_090_102')
def pro_090_102(b, t):
    """One question, three branches; the exceptions hang under the branch they belong to."""
    b.tag(632, 160, t('Quel nombre ?', 'Which number?'), INK, 34)
    columns = ((30, 400, CYAN, t('Chiffre par chiffre', 'Digit by digit')), (446, 372, GREEN, t('Centaines et milliers', 'Hundreds and thousands')), (834, 336, ORANGE, t('Six chiffres', 'Six digits')))
    for left, wide, colour, name in columns:
        x = left + wide / 2
        b.poly([(632, 188), (632, 204), (x, 204), (x, 222)], stroke=MUTED, width=5, closed=False)
        b.rect(left, 222, wide, 282 if colour == CYAN else 474, PANEL, colour, 4, 14)
        b.text(x, 254, name, min(32, 620 / len(name)), colour, weight=700)

    b.figure('heading', {'hdg': 80}, 136, 370, 184, 184, t)
    b.text(136, 479, '080', 34, INK, weight=700)
    b.rect(268, 328, 132, 96, '#c62839', INK, 4, 8)
    b.text(334, 376, '27', 62, INK, weight=700)
    b.rect(30, 520, 400, 176, PANEL, CYAN, 4, 14)
    b.text(230, 546, 'Exceptions', 30, CYAN, weight=700)
    for i, (value, spoken) in enumerate((('FL 200', 'TWO HUNDRED'), ('QNH 1000', 'ONE THOUSAND'), (t('Code 2000', 'Code 2000'), 'TWO THOUSAND'))):
        b.text(46, 588 + 38 * i, value, 26, AMBER, 'start', 700)
        b.text(194, 588 + 38 * i, spoken, 26, INK, 'start', 700)

    dial(b, 632, 376, 92, ((360 * 3.4 / 10, .32), (360 * 4 / 10, .54)))
    for digit in range(10):
        dx, dy = polar(64, 36 * digit)
        b.text(632 + dx, 376 + dy, digit, 24, INK, weight=600)
    b.text(632, 496, t('3 400 ft', '3,400 ft'), 34, INK, weight=700)
    b.cloud(632, 582, 1.1, METAL)
    b.line(520, 676, 744, 676, GROUND, 10)
    b.measure(632, 668, 632, 612, '', INK)

    b.rect(858, 362, 288, 196, '#26323f', METAL, 4, 12)
    b.rect(882, 384, 240, 84, FACE, EDGE, 3, 6)
    b.text(1002, 426, t('118,005', '118.005'), 56, ORANGE, weight=700)
    for x in (916, 1088):
        b.circle(x, 514, 26, GREY, INK, 3)
        b.line(x, 514, x + 12, 496, INK, 4)
    b.text(1002, 514, 'VHF', 30, INK, weight=700)


@diagram('ATPL_090_103')
def pro_090_103(b, t):
    """One flight from left to right: words said on the ground stand under the ground, the others along the path."""
    ground, cruise = 500, 300
    b.rect(30, ground - 14, 1140, 34, '#3b4754')
    for left, right in ((348, 520), (956, 1064)):
        b.rect(left, ground - 14, right - left, 34, GREY, INK, 2.5)
        b.line(left + 14, ground + 3, right - 12, ground + 3, INK, 4, '16 12')
    b.rect(30, 410, 22, 76, METAL, INK, 2.5)
    b.curve([(440, ground - 22), (486, ground - 36), (546, 398), (610, 326), (662, cruise), (730, cruise), (782, 328), (856, 392), (930, 448), (980, ground - 24)], CYAN, 6)

    parked(b, 122, ground, .48, left=True)
    b.rect(50, ground - 22, 28, 15, YELLOW, DARK, 2, 3)
    for wheel in (57, 71):
        b.circle(wheel, ground - 5, 6, DARK, INK, 2)
    b.arrow(74, 434, 148, 434, YELLOW, 7, size=24)
    parked(b, 254, ground, .42)
    # Holding position marking: two solid lines on the side of the aeroplane, two broken ones towards the runway.
    for i in range(4):
        b.line(315 + 7 * i, ground - 13, 315 + 7 * i, ground + 19, YELLOW, 3.5, '7 6' if i > 1 else None, 'butt')
    parked(b, 416, ground, .42)
    airliner(b, 552, 390, .42, 46)
    airliner(b, 696, cruise, .42)
    airliner(b, 850, 387, .42, -40)
    parked(b, 1118, ground, .42)
    b.line(984, 454, 1142, 411, ORANGE, 6, '16 11', 'butt')
    b.poly([(1166, 404), (1138, 400), (1145, 424)], ORANGE)

    for x, words in ((100, ('REQUEST', 'PUSHBACK')), (258, ('HOLDING', 'SHORT')), (436, ('CLEARED FOR', 'TAKE-OFF')), (1096, ('RUNWAY', 'VACATED'))):
        b.lines(x, 562, words, 27, INK, weight=700, gap=1.15)
    b.text(500, 360, 'PASSING', 30, CYAN, 'end', 700)
    b.text(696, 244, 'REQUEST', 30, CYAN, weight=700)
    b.text(826, 318, 'ESTABLISHED', 30, CYAN, 'start', 700)
    b.text(1166, 374, 'GOING AROUND', 30, ORANGE, 'end', 700)
    for left, right, name in ((30, 632, t('Départ', 'Departure')), (642, 750, t('En route', 'En route')), (760, 1170, t('Arrivée', 'Arrival'))):
        b.rect(left, 632, right - left, 8, MUTED)
        b.text((left + right) / 2, 670, name, 30, MUTED, weight=700)


@diagram('ATPL_090_104')
def pro_090_104(b, t):
    """Filled boxes are the characters that stay; the flight number loses nothing, so it has no short form."""
    cell, rows = 62, ((CYAN, t('Immatriculation', 'Registration'), '', 'FGKLM', 'FLM'),
                      (GREEN, t('Exploitant + 4 caractères', 'Operator + 4 characters'), 'BLUEJET', 'GKLM', 'LM'),
                      (ORANGE, t('Exploitant + vol', 'Operator + flight'), 'BLUEJET', '264', ''))

    def boxes(x, y, operator, letters, kept, colour):
        """Row of boxes; the ones that are kept are filled. Returns the abscissa of its end."""
        for value, wide, stays in [(operator, 176, bool(kept))] * bool(operator) + [(letter, cell, letter in kept) for letter in letters]:
            b.rect(x, y - 31, wide - 6, cell, colour if stays else FACE, colour, 3, 8)
            b.text(x + wide / 2 - 3, y, value, 36, DARK if stays else INK, weight=700)
            x += wide
        return x

    for i, (colour, name, operator, letters, short) in enumerate(rows):
        top = 132 + 148 * i
        b.rect(30, top, 1140, 140, PANEL, EDGE, 2, 14)
        b.text(214, top + 30, name, 30, colour, 'start', 700)
        if operator:
            airliner(b, 122, top + 74, .58)
        else:
            b.side_aeroplane(124, top + 74, .62, 0, INK)
        y = top + 92
        end = boxes(214, y, operator, letters, short, colour)
        b.arrow(max(end, 668) + 8, y, 790, y, colour if short else MUTED, 8, size=28)
        if short:
            boxes(830, y, operator, short, short, colour)
        else:
            for side in (-1, 1):
                b.line(842, y - side * 22, 886, y + side * 22, RED, 11)
            b.text(914, y, t('Pas d’abrégé', 'No short form'), 34, INK, 'start', 700)

    with b.group('translate(68 532) scale(.24)'):
        b.tower(70)
    b.arrow(150, 676, 1010, 676, AMBER, 9, size=32)
    b.text(580, 638, t('La station abrège d’abord', 'The station abbreviates first'), 34, AMBER, weight=700)
    airliner(b, 1092, 664, .56)


@diagram('ATPL_090_105')
def pro_090_105(b, t):
    """Down, back, check, and down again only if the read-back is wrong; what to repeat is drawn below."""
    with b.group('translate(28 -12) scale(.7)'):
        b.tower(140)
    with b.group('translate(1050 300) scale(-1 1)'):
        airliner(b, 0, 0, .92)
    b.curve([(210, 250), (400, 214), (580, 202), (760, 212), (940, 256)], BLUE, 9, 32)
    b.curve([(920, 324), (760, 316), (580, 313), (400, 316), (222, 324)], GREEN, 9, 32)
    b.path('M345 424Q620 454 904 376', stroke=ORANGE, width=9, dash='22 14', cap='butt')
    b.poly([(936, 366), (900, 360), (910, 392)], ORANGE)

    # Ear of the controller, close to the tower.
    b.path('M262 398C246 360 274 338 298 346C326 354 324 386 306 402C294 412 296 432 276 432C262 432 260 418 266 412', stroke=INK, width=6)
    b.path('M274 384C270 366 286 358 296 366C304 374 296 386 286 390', stroke=INK, width=5)

    def step(x, y, number, value, colour, ink=DARK):
        b.circle(x, y, 23, colour)
        b.text(x, y, number, 32, ink, weight=700)
        b.text(x + 38, y, value, 32, INK, 'start', 700)

    step(480, 162, '1', t('Clairance', 'Clearance'), BLUE)
    step(430, 272, '2', t('Collationnement', 'Read-back'), GREEN)
    step(360, 372, '3', t('Écoute', 'Listening'), INK)
    step(400, 482, '4', 'NEGATIVE, I SAY AGAIN', ORANGE)
    b.text(826, 482, t('si erreur', 'if wrong'), 30, ORANGE, 'start', 600)

    b.rect(30, 518, 690, 180, PANEL, GREEN, 4, 14)
    b.rect(740, 518, 430, 180, PANEL, MUTED, 4, 14)
    b.text(375, 546, t('À répéter', 'Read back'), 32, GREEN, weight=700)
    b.text(955, 546, t('À ne pas répéter', 'Not read back'), 32, INK, weight=700)
    y = 630
    b.poly([(86, y + 54), (108, y - 54), (152, y - 54), (174, y + 54)], GREY, INK, 3)
    b.line(130, y + 22, 130, y - 46, INK, 5, '18 12', 'butt')
    for side in (-28, -14, 0, 14, 28):
        b.line(130 + side, y + 48, 130 + side * .93, y + 32, INK, 6, cap='butt')
    dial(b, 290, y, 54, ((50, .75), (310, .5)), 'QNH')
    b.rect(386, y - 40, 132, 80, '#26323f', METAL, 4, 10)
    b.rect(398, y - 28, 108, 42, FACE, EDGE, 2, 4)
    b.text(452, y - 7, '2400', 34, GREEN, weight=700)
    for x in range(410, 500, 21):
        b.circle(x, y + 27, 6, METAL)
    b.circle(622, y, 54, FACE, INK, 4)
    for tick in range(0, 360, 30):
        (x1, y1), (x2, y2) = polar(50, tick), polar(42, tick)
        b.line(622 + x1, y + y1, 622 + x2, y + y2, INK, 3)
    dx, dy = polar(40, 60)
    b.arrow(622 - dx, y - dy, 622 + dx, y + dy, AMBER, 8, size=26)
    b.line(838, y + 54, 838, y - 52, INK, 6)
    sock = [(838, 26), (872, 22), (906, 18), (940, 14), (974, 10)]
    for i, ((x1, h1), (x2, h2)) in enumerate(zip(sock, sock[1:])):
        b.poly([(x1, y - 52 + 5 * i), (x2, y - 47 + 5 * i), (x2, y - 47 + 5 * i + 2 * h2 * .8), (x1, y - 52 + 5 * i + 2 * h1 * .8)], INK if i % 2 else ORANGE, DARK, 1.5)
    b.cloud(1074, y + 4, .95, METAL)
