"""Autopilot and data link: loop gain, alert height, hidden trim force, three links to two correspondents."""
import math

from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, EDGE, GREEN, GROUND, INK, MUTED, ORANGE, PANEL, PURPLE, RED, section
from .classa_takeoff import jet as geared
from .earth_loading import TAILPLANE, jet
from .pbn_radio import antenna
from .radar_planning import airliner, satellite
from .reports_radio import tower

METAL, GLASS, SKIN = '#9db2c8', '#2b4a6b', '#f0c39c'


@diagram('ATPL_022_113')
def pro_022_113(b, t):
    """One loop with one delay, solved three times: the gust is the same, only the gain changes."""
    gust, width, delay, kick, right = 214, 56, 52, 40, 1150
    b.rect(gust, 172, width, 522, ORANGE, opacity=.22, radius=10)
    b.text(gust + width / 2, 150, t('Rafale', 'Gust'), 32, ORANGE, weight=700)

    def height(gain):
        """Distance above the requested value, pixel by pixel: the correction answers what was measured one delay ago."""
        values = [0]
        for i in range(right - gust):
            late = values[i - delay] if i >= delay else 0
            push = kick * math.pi / 2 / width * math.sin(math.pi * i / width) if i < width else 0
            values.append(values[-1] + push - gain / delay * late)
        return values

    for line, top, low, gain, color, name in ((252, 172, 302, .09, BLUE, t('Gain trop faible', 'Gain too low')),
                                              (414, 314, 460, .38, GREEN, t('Gain adapté', 'Correct gain')),
                                              (604, 472, 694, 1.64, RED, t('Gain trop fort', 'Gain too high'))):
        b.rect(30, top, 1140, low - top, 'none', EDGE, 2, 12)
        b.line(44, line, right, line, INK, 3, '3 10')
        airliner(b, 118, line, .62)
        b.arrow(gust + width / 2, line + 44, gust + width / 2, line + 6, ORANGE, 12, size=26)
        b.curve([(gust + i, line - h) for i, h in enumerate(height(gain)) if i % 8 == 0], color, 8, 28)
        b.text(right, top + 30, name, 36, color, 'end', 700)
    b.text(right, 281, t('Valeur demandée', 'Requested value'), 28, INK, 'end', 600)
    b.text(300, 502, t('Oscillation qui grandit', 'Growing oscillation'), 32, RED, 'start', 700)


@diagram('ATPL_022_114')
def pro_022_114(b, t):
    """One approach path, one alert height, the same failure on each side of it."""
    ground, alert, touch, slope = 634, 440, 940, .43
    path = lambda x: ground - 16 - (touch - x) * slope
    b.rect(30, 130, 1140, alert - 130, '#1b4270')
    b.rect(30, alert, 1140, ground - alert, '#17463b')
    for x, y, wide in ((640, 316, 480), (50, 384, 200), (200, 486, 340), (820, 474, 300)):
        for low in (0, 26):
            b.poly([(x + low + wide * i / 48, y + low + 5 * math.sin(math.pi * i / 6)) for i in range(49)], stroke='#c3d2e2', width=9, closed=False, opacity=.22)
    b.rect(30, ground, 1140, 66, GROUND)
    b.rect(touch - 60, ground - 2, 1170 - touch + 60, 16, DARK)
    for x in range(touch - 46, 1150, 44):
        b.line(x, ground + 6, x + 22, ground + 6, INK, 4, cap='butt')
    b.line(30, alert, 1170, alert, AMBER, 7, cap='butt')
    b.text(1156, alert - 28, t('Hauteur d’alerte', 'Alert height'), 34, AMBER, 'end', 700)
    for end in (ground, alert + 4):
        b.arrow(76, (ground + alert) / 2, 76, end, PURPLE, 7, size=24)
    b.text(98, 540, t('Radioaltimètre', 'Radio altimeter'), 30, PURPLE, 'start', 700)

    above, below, size, tilt = 270, 700, .72, math.radians(-14)
    b.line(44, path(44), below, path(below), INK, 4, '14 12')
    b.curve([(above + 70, path(above) + 20), (above + 150, path(above) + 34), (above + 240, path(above) - 6), (above + 330, path(above) - 120)], CYAN, 13, 40)
    # Straight on, then a flare tangent to the approach path and to the runway.
    nose, low = path(below) + 24, ground - 24
    run = (low - nose) / slope
    flare = [(below + 84 + run * (.5 + u), low - (1 - u) ** 2 * (low - nose) / 2) for u in (.25, .5, .75, 1)]
    b.curve([(below + 84, nose), (below + 84 + run / 2, (nose + low) / 2)] + flare + [(1150, low)], GREEN, 13, 40)
    for x, box, words in ((above, (322, 208), (322, 160)), (below, (590, 586), (508, 586))):
        b.line(x, path(x), *box, RED, 4)
        geared(b, x + size * (48 * math.sin(tilt) - 14 * math.cos(tilt)), path(x) + size * (48 * math.cos(tilt) + 14 * math.sin(tilt)), size, math.degrees(tilt))
        b.rect(box[0] - 70, box[1] - 27, 140, 54, DARK, INK, 2.5, 8)
        for side, color in ((-33, RED), (33, METAL)):
            b.rect(box[0] + side - 29, box[1] - 20, 58, 40, color, radius=6)
            b.text(box[0] + side, box[1], t('PA', 'AP'), 28, DARK, weight=700)
        b.line(box[0] - 62, box[1] + 20, box[0] - 4, box[1] - 20, INK, 6)
        b.text(*words, t('Une panne', 'One failure'), 30, '#ffb3bc', 'middle' if x == above else 'end', 700)
    b.lines(650, 208, t(('Interrompre, ou', 'relever le minimum'), ('Discontinue, or', 'raise the minimum')), 36, CYAN, 'start', 700)
    b.text(1150, 540, t('Poursuivre', 'Continue'), 38, GREEN, 'end', 700)
    b.text(600, 676, t('Système fail-operational', 'Fail-operational system'), 28, INK, weight=600)


@diagram('ATPL_022_115')
def pro_022_115(b, t):
    """Leading edge down on the stabiliser, trailing edge down on the elevator: equal pushes until the elevator lets go."""
    chord, hinge, trim, elevator, push = 360, .62, 11, 27, 72

    def tail(left, down):
        """Tail section seen from the left, nose to the left; down is the droop of the elevator from the stabiliser."""
        x, y = left + 300, 452

        def place(along, up, extra=0):
            u, v = (along - hinge) * chord, up * chord
            a = math.radians(extra)
            u, v = u * math.cos(a) + v * math.sin(a), -u * math.sin(a) + v * math.cos(a)
            # Turned about the hinge: the leading edge goes down, the hinge stays.
            a = math.radians(trim)
            return x + u * math.cos(a) + v * math.sin(a), y - (u * math.sin(a) + v * math.cos(a))

        b.line(left + 40, y, left + 520, y, MUTED, 3, '4 9')
        for start, end, droop, color in ((0, hinge, 0, ORANGE), (hinge, 1, down, BLUE)):
            cuts = [start + (end - start) * (1 - math.cos(math.pi * i / 30)) / 2 for i in range(31)]
            half = section(start, 0, .13)[1]
            nose = [(start - half * math.sin(math.pi * i / 12), -half * math.cos(math.pi * i / 12)) for i in range(1, 12)] if start else []
            b.poly([place(s, section(s, 0, .13)[1], droop) for s in cuts] + [place(s, section(s, 0, .13)[0], droop) for s in cuts[::-1]]
                   + [place(*p, droop) for p in nose], color, INK, 2.5)
        b.circle(x, y, 7, DARK, INK, 3)
        fx, fy = place(.3, -.07)
        b.arrow(fx, fy + 4, fx, fy + 4 + push, ORANGE, 15, size=38)
        if down:
            fx, fy = place(.8, section(.8, 0, .13)[1], down)
            b.arrow(fx, fy - 5, fx, fy - 5 - push, BLUE, 15, size=38)

    for left, name, raised in ((30, t('Pilote automatique engagé', 'Autopilot engaged'), 0), (610, t('Débrayé, mains libres', 'Disengaged, hands off'), 12)):
        b.rect(left, 132, 560, 460, PANEL, EDGE, 2, 16)
        b.text(left + 280, 164, name, 34, INK, weight=700)
        x, y, size = left + 250, 262, .36
        if raised:
            b.line(x - 215, y, x + 215, y, MUTED, 3, '4 9')
        with b.group(f'rotate({raised} {x} {y})'):
            jet(b, x, y, size)
        a = math.radians(raised)
        ex, ey = x + TAILPLANE * size * math.cos(a), y + TAILPLANE * size * math.sin(a)
        b.circle(ex, ey, 30, stroke=INK, width=3)
        b.line(ex - 26, ey + 15, left + 60, 352, MUTED, 2.5)
        b.line(ex + 26, ey + 15, left + 500, 352, MUTED, 2.5)
        b.rect(left + 18, 352, 524, 226, '#0d1a2c', INK, 3, 24)
        tail(left, 0 if raised else elevator)
    b.text(60, 382, t('Stabilisateur à cabrer', 'Stabiliser nose up'), 28, ORANGE, 'start', 700)
    b.text(562, 552, t('Profondeur à piquer', 'Elevator nose down'), 28, '#7fb0ff', 'end', 700)
    b.curve([(648, 262), (650, 232), (662, 194)], ORANGE, 12, 34)
    b.text(918, 204, t('Le nez monte', 'The nose rises'), 32, ORANGE, weight=700)

    # Hand closed round the grip
    x, y = 330, 694
    b.path(f'M{x - 36} {y}Q{x} {y - 26} {x + 36} {y}Z', GLASS, METAL, 3)
    b.line(x, y - 14, x, y - 56, METAL, 13)
    b.rect(x - 14, y - 92, 28, 48, DARK, METAL, 3, 9)
    b.line(x + 80, y - 26, x + 22, y - 56, BLUE, 28)
    b.rect(x - 20, y - 80, 48, 42, SKIN, DARK, 3, 13)
    for k in range(1, 4):
        b.line(x - 17, y - 80 + 10.5 * k, x + 6, y - 80 + 10.5 * k, '#8a5a45', 3)
    b.text(446, 650, t('Tenir avant de débrayer', 'Hold before disengaging'), 38, GREEN, 'start', 700)


def both_ways(b, points, color):
    """Link through the points with an arrowhead at each end: messages travel in both directions."""
    first, last = ([(p + q) / 2 for p, q in zip(*pair)] for pair in (points[:2], points[-2:]))
    b.poly([first] + points[1:-1] + [last], stroke=color, width=8, closed=False)
    b.arrow(*first, *points[0], color, 8, size=26)
    b.arrow(*last, *points[-1], color, 8, size=26)


@diagram('ATPL_022_116')
def pro_022_116(b, t):
    """Three links leave the aeroplane, one network gathers them, two separate correspondents read the messages."""
    radius, summit = 3400, 462

    def ground(x, height=0):
        """Point at a height above the curved ground."""
        return x, summit - height + radius - math.sqrt(radius ** 2 - (x - 600) ** 2)

    span = range(30, 1171, 30)
    b.poly([ground(x, 215) for x in span] + [ground(x, 262) for x in span][::-1], BLUE, opacity=.35)
    b.text(1156, ground(1100, 238)[1], t('Ionosphère', 'Ionosphere'), 28, INK, 'end', 600)
    b.terrain([ground(x) for x in span], '#2c4034')
    b.curve([ground(x) for x in span], METAL, 3)

    plane, space = (500, 318), (285, 160)
    dish, mast, far = ground(150), ground(690), ground(1040)
    # The HF ray bends inside the layer: a parabola tangent to both straight legs.
    aboard, ashore, turn = (594, 304), (far[0] - 14, far[1] - 78), (716, 214)
    ends = [[c + (e - c) * share for c, e in zip(turn, end)] for end, share in ((aboard, .42), (ashore, .17))]
    bend = [[(1 - u) ** 2 * p + 2 * u * (1 - u) * c + u * u * q for p, c, q in zip(ends[0], turn, ends[1])] for u in (i / 12 for i in range(13))]
    for points, color in (([(422, 266), (space[0] + 34, space[1] + 32)], AMBER), ([(space[0] - 26, space[1] + 34), (dish[0] + 18, dish[1] - 72)], AMBER),
                          ([(548, 346), (mast[0] - 14, mast[1] - 74)], CYAN),
                          ([aboard] + bend + [ashore], PURPLE)):
        both_ways(b, points, color)
    airliner(b, *plane, .72)
    satellite(b, *space, 1, -8)
    antenna(b, *mast, 66)
    antenna(b, *far, 66)
    b.line(dish[0], dish[1], dish[0], dish[1] - 34, INK, 8)
    b.path(f'M{dish[0] - 20} {dish[1] - 62}Q{dish[0] - 14} {dish[1] - 18} {dish[0] + 38} {dish[1] - 30}Z', INK)

    b.text(382, 152, 'SATCOM', 36, AMBER, 'start', 700)
    b.text(716, 298, 'HF', 38, PURPLE, weight=700)
    b.text(560, 404, 'VHF', 38, CYAN, weight=700)

    cx, cy, foot, airline, control = 600, 594, 654, 170, 1040
    for x, y in (dish, mast, far):
        b.line(x, y + 4, cx + (x - cx) * .2, cy - 14, METAL, 5)
    for side, to in ((-1, airline + 62), (1, control - 44)):
        both_ways(b, [(cx + side * 158, cy + 14), (to, cy + 14)], INK)
    b.cloud(cx, cy, 1.6, '#dfe8f2')
    b.text(cx, cy + 6, t('Réseau', 'Network'), 34, DARK, weight=700)
    b.rect(airline - 48, foot - 104, 96, 104, INK, DARK, 3, 4)
    for i in range(9):
        if i != 7:
            b.rect(airline - 36 + i % 3 * 27, foot - 92 + i // 3 * 32, 18, 20, GLASS)
    b.rect(airline - 10, foot - 28, 20, 28, GLASS)
    tower(b, control, foot, 112)
    b.text(airline, 680, t('Compagnie (AOC)', 'Airline (AOC)'), 30, INK, weight=700)
    b.text(control, 680, t('Contrôle (ATC)', 'Control (ATC)'), 30, INK, weight=700)
