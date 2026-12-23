"""Flight mechanics: sideslip stability, axes and control surfaces, balance tabs, wing flutter."""
import math

from . import diagram
from .board import AMBER, CYAN, DARK, GREEN, INK, MUTED, ORANGE, PURPLE, RED, polar, section
from .stall_stability import METAL, SKIN, STEEL


def mass_centre(b, x, y, radius=17, color=INK):
    """Quartered disc that stands for the centre of gravity."""
    b.circle(x, y, radius, color, DARK, 3)
    for side in (-1, 1):
        b.path(f'M{x:.1f} {y:.1f}v{-side * radius}a{radius} {radius} 0 0 1 {side * radius} {side * radius}Z', DARK)


@diagram('ATPL_081_116')
def pro_081_116(b, t):
    """Air from the front right in both views: the fin is pushed left, so the nose goes right; the right wing goes up."""
    slip, half = 28, 196
    b.line(697, 150, 697, 690, MUTED, 3, '4 10')
    b.text(36, 150, t('Vu de dessus', 'From above'), 34, INK, 'start', 700)
    b.text(728, 150, t('Vu de derrière', 'From behind'), 34, INK, 'start', 700)

    x, y = 300, 470
    at = lambda reach, angle: (x + polar(reach, angle)[0], y + polar(reach, angle)[1])
    b.poly([(x - 72, y + 176), (x + 72, y + 176), (x + 66, y + 208), (x - 66, y + 208)], STEEL, INK, 3)
    b.poly([(x - half, y - 24), (x, y - 38), (x + half, y - 24), (x + half, y + 18), (x, y + 42), (x - half, y + 18)], STEEL, INK, 3)
    b.path(f'M{x} {y - 172}C{x - 25} {y - 172} {x - 29} {y - 110} {x - 28} {y}C{x - 26} {y + 90} {x - 10} {y + 180} {x} {y + 214}C{x + 10} {y + 180} {x + 26} {y + 90} {x + 28} {y}C{x + 29} {y - 110} {x + 25} {y - 172} {x} {y - 172}Z', STEEL, INK, 3)
    b.line(x, y - 20, x, y - 316, INK, 3, '10 8')
    b.line(*at(20, slip), *at(100, slip), CYAN, 3, '10 8')
    b.arrow(*at(330, slip), *at(96, slip), CYAN, 16, size=44)
    b.curve([at(268, a) for a in range(0, slip - 1, 2)], INK, 4)
    b.curve([at(214, a) for a in range(-68, -6, 5)], AMBER, 11, 38)
    b.arrow(x, y + 192, x - 166, y + 192, DARK, 23, size=50)
    b.arrow(x, y + 192, x - 160, y + 192, GREEN, 15, size=38)
    b.poly([(x, y + 150), (x + 6, y + 172), (x, y + 222), (x - 6, y + 172)], INK, DARK, 2)
    b.text(*at(222, .46 * slip), 'β', 40, INK, weight=700)
    b.text(476, 196, t('Vent relatif', 'Relative wind'), 32, CYAN, 'start', 700)
    b.lines(464, 300, t(('β : angle', 'de dérapage'), ('β: sideslip', 'angle')), 32, INK, 'start', 700)
    b.lines(36, 226, t(('Lacet', 'vers le vent'), ('Yaw into', 'the wind')), 32, AMBER, 'start', 700)
    b.lines(36, 584, t(('Force', 'sur la dérive'), ('Force', 'on the fin')), 32, GREEN, 'start', 700)
    b.line(x + 10, y + 12, 462, 582, INK, 2.5)
    b.lines(428, 622, t(('Centre', 'de gravité'), ('Centre', 'of gravity')), 32, INK, 'start', 700)
    mass_centre(b, x, y)

    x, y = 926, 470
    rise = math.radians(9)
    b.poly([(x - 72, y - 6), (x + 72, y - 6), (x + 72, y + 2), (x - 72, y + 2)], METAL, DARK, 2)
    b.poly([(x - 6, y - 118), (x + 6, y - 118), (x + 9, y), (x - 9, y)], INK, DARK, 2)
    for side in (-1, 1):
        tip = x + side * half, y + 12 - half * math.sin(rise)
        b.poly([(x, y + 4), (tip[0], tip[1] - 4), (tip[0], tip[1] + 5), (x, y + 24)], STEEL, INK, 3)
    b.circle(x, y, 33, STEEL, INK, 3)
    mass_centre(b, x, y)
    b.arrow(x + 240, y + 84, x + 44, y + 84, CYAN, 16, size=44)
    b.curve([(x + dx, y + dy) for dx, dy in (polar(232, a) for a in range(88, 33, -5))], PURPLE, 11, 38)
    b.text(x + 142, y + 134, t('Vent relatif', 'Relative wind'), 32, CYAN, weight=700)
    b.lines(x + 100, 236, t(('Roulis qui relève', 'l’aile au vent'), ('Roll raising', 'the windward wing')), 32, PURPLE, weight=700)


@diagram('ATPL_081_117')
def pro_081_117(b, t):
    """Each curved arrow lies in the plane perpendicular to its axis; axis, arrow and control surface share a colour."""
    cx, cy, size = 560, 462, 358
    heading, view = math.radians(212), math.radians(30)

    def see(ahead, left, up):
        """Canvas position of a body point, seen from above and from the front left of the aeroplane."""
        east, north = ahead * math.cos(heading) - left * math.sin(heading), ahead * math.sin(heading) + left * math.cos(heading)
        return cx + size * east, cy - size * (up * math.cos(view) + north * math.sin(view))

    def plate(points, fill=STEEL):
        b.poly([see(*p) for p in points], fill, INK, 2.5)

    def tube(points, edge=3):
        """Round body made of discs: (ahead, left, up, radius)."""
        for grow, color in ((edge, INK), (0, STEEL)):
            for *p, radius in points:
                b.circle(*see(*p), size * radius + grow, color)

    def between(p, q, share):
        return tuple(u + (v - u) * share for u, v in zip(p, q))

    def surface(front, back, start, end, depth, color):
        """Rear strip of a wing: front and back edges from root to tip, spanwise limits, share of the chord."""
        cuts = [(between(*front, s), between(*back, s)) for s in (start, end)]
        plate([between(f, k, 1 - depth) for f, k in cuts] + [k for f, k in cuts[::-1]], color)

    def wing(side):
        front, back = ((.24, 0, -.05), (-.26, side * .98, .04)), ((-.2, 0, -.05), (-.4, side * .98, .04))
        tube([(.2 - .012 * i, side * .36, -.11, .052 - .0008 * max(0, i - 8)) for i in range(20)])
        plate([*front, *back[::-1]])
        surface(front, back, .68, .95, .3, PURPLE)

    def tailplane(side):
        front, back = ((-.8, 0, .04), (-.98, side * .38, .06)), ((-1.0, 0, .04), (-1.08, side * .38, .06))
        plate([*front, *back[::-1]])
        surface(front, back, .12, 1, .42, RED)

    wing(-1)
    tailplane(-1)
    tube([(.98 - .02 * i, 0, .03 * max(0, i - 70) / 30, .105 * min(1, (i + 1) / 13) ** .5 * min(1, (106 - i) / 40) ** .7) for i in range(103)])
    front, back = ((-.68, 0, .1), (-1.0, 0, .5)), ((-1.0, 0, .08), (-1.14, 0, .5))
    plate([*front, *back[::-1]])
    surface(front, back, 0, 1, .4, AMBER)
    tailplane(1)
    wing(1)
    plate([(.93, .06, .05), (.93, -.05, .06), (.85, -.06, .09), (.85, .08, .07)], METAL)

    def axis(way, start, end, solid, u, v, color):
        """Line through the centre of gravity, dashed where the aeroplane hides it; its arrow turns from u towards v."""
        put = lambda reach: see(*(c * reach for c in way))
        nearer = lambda p: p[2] * math.sin(view) - (p[0] * math.sin(heading) + p[1] * math.cos(heading)) * math.cos(view)
        middle, radius = end - .2, .18
        ring = []
        for angle in (*range(-200, 61, 10), 90):
            offset = tuple(m * math.cos(math.radians(angle)) + n * math.sin(math.radians(angle)) for m, n in zip(u, v))
            ring.append((see(*(c * middle + radius * o for c, o in zip(way, offset))), nearer(offset) > 0))
        b.line(*put(start), *put(end), color, 4, '10 9')
        b.curve([place for place, _ in ring], color, 9, 28)
        for low, high in solid:
            b.line(*put(low), *put(high), color, 6)
        near = [i for i, (_, front) in enumerate(ring) if front]
        b.curve([place for place, _ in ring[near[0]:near[-1] + 1]], color, 9, 28 if near[-1] == len(ring) - 1 else 0)

    axis((1, 0, 0), -1.3, 1.42, ((-1.3, -1.1), (.99, 1.42)), (0, 1, 0), (0, 0, 1), PURPLE)
    axis((0, 1, 0), -1.0, 1.28, ((-1.0, -.45), (.1, 1.28)), (1, 0, 0), (0, 0, 1), RED)
    axis((0, 0, 1), -.5, 1, ((.12, 1),), (1, 0, 0), (0, -1, 0), AMBER)
    b.lines(36, 446, t(('Axe', 'longitudinal'), ('Longitudinal', 'axis')), 32, PURPLE, 'start', 700)
    b.callout(1030, 556, 'Ailerons', see(-.33, .84, .03), PURPLE, 32, 'start', 700)
    b.text(862, 660, t('Axe latéral', 'Lateral axis'), 32, RED, 'start', 700)
    b.callout(990, 470, t('Profondeur', 'Elevator'), see(-1.02, .27, .055), RED, 32, 'start', 700)
    b.text(652, 166, t('Axe normal', 'Normal axis'), 32, AMBER, 'start', 700)
    b.line(922, 262, *see(-1.01, 0, .26), AMBER, 2.5)
    b.lines(930, 262, t(('Gouverne', 'de direction'), ('Rudder',)), 32, AMBER, 'start', 700)
    b.line(505, 630, cx - 6, cy + 16, INK, 2.5)
    mass_centre(b, cx, cy, 20)
    b.text(440, 654, t('Centre de gravité', 'Centre of gravity'), 32, INK, weight=700)


@diagram('ATPL_081_118')
def pro_081_118(b, t):
    """Same raised surface twice: the push on a lowered tab opposes the push on the surface, the push on a raised tab adds to it."""
    chord, hinge, split, thick, raised, turn = 700, .48, .84, .14, 18, 24
    push, tab_push, x = 130, 40, 560

    def swing(point, pivot, degrees):
        """Point turned about a pivot, trailing edge up when the angle is positive."""
        a = math.radians(degrees)
        u, v = point[0] - pivot[0], point[1] - pivot[1]
        return pivot[0] + u * math.cos(a) - v * math.sin(a), pivot[1] + u * math.sin(a) + v * math.cos(a)

    def panel(y, tab_turn, word):
        canvas = lambda p: (x + chord * (p[0] - hinge), y - chord * p[1])
        surface = lambda p: canvas(swing(p, (hinge, 0), raised))
        tab = lambda p: canvas(swing(swing(p, (split, 0), tab_turn), (hinge, 0), raised))
        edge = lambda s, side: (s, section(s, 0, thick)[side])
        for place, start, end, color in ((canvas, 0, hinge, STEEL), (surface, hinge, split, SKIN), (tab, split, 1, AMBER)):
            cuts = [start + (end - start) * (1 - math.cos(math.pi * i / 40)) / 2 for i in range(41)]
            half = edge(start, 1)[1]
            nose = [(start - half * math.sin(math.pi * i / 12), half * math.cos(math.pi * i / 12)) for i in range(1, 12)] if start else []
            b.poly([place(edge(s, 1)) for s in cuts] + [place(edge(s, 0)) for s in cuts[::-1]] + [place((u, v)) for u, v in nose[::-1]], color, INK, 2.5)
        b.circle(x, y, 10, DARK, INK, 4)
        for up in (-32, 0, 32):
            b.arrow(36, y + up, 186, y + up, CYAN, 5, size=22)

        middle, side = surface(edge(hinge + .6 * (split - hinge), 1)), int(tab_turn > 0)
        end, way = tab(edge((split + 1) / 2, side)), 1 if side else -1
        b.arrow(middle[0], middle[1] - 6 - push, middle[0], middle[1] - 6, GREEN, 15, size=38)
        b.arrow(end[0], end[1] - way * (6 + tab_push), end[0], end[1] - way * 6, GREEN, 15, size=30)

        # The pilot balances both moments about the hinge: the arrow is as long as what is left to hold.
        effort, reach = (push * (middle[0] - x) + way * tab_push * (end[0] - x)) / 135, 396
        turned, cuts = math.degrees(effort / reach), round(effort / 30)
        arc = [(x + dx, y + dy) for dx, dy in (polar(reach, 75 + turned * (.5 - i / cuts)) for i in range(cuts + 1))]
        b.curve(arc, PURPLE, 13, 34)
        b.lines(990, y - 100, word, 32, PURPLE, 'start', 700)

    panel(374, -turn, t(('Effort', 'plus faible'), ('Smaller', 'stick force')))
    panel(648, turn, t(('Effort', 'plus grand'), ('Larger', 'stick force')))
    b.text(36, 300, t('Vent relatif', 'Relative wind'), 32, CYAN, 'start', 700)
    b.callout(470, 466, t('Charnière', 'Hinge'), (x - 4, 384), INK, 32, weight=700)
    b.callout(450, 262, t('Gouverne levée', 'Control surface up'), (610, 317), INK, 32, weight=700)
    b.text(730, 180, t('Force de l’air', 'Air force'), 32, GREEN, 'start', 700)
    b.text(886, 368, t('Tab d’équilibrage', 'Balance tab'), 32, AMBER, 'start', 700)
    b.text(800, 681, t('Tab anti-équilibrage', 'Anti-balance tab'), 32, AMBER, 'start', 700)


@diagram('ATPL_081_119')
def pro_081_119(b, t):
    """Sections drawn where the wing crosses its rest position, at full speed: twist and added lift follow the motion and grow."""
    level, first, step, growth, chord = 420, 260, 250, 1.5, 184
    size = lambda x: 74 * growth ** ((x - first) / step - .5)
    path = lambda x: level - size(x) * math.sin(math.pi * (x - first) / step)
    b.line(184, level, 1130, level, MUTED, 3, '4 10')
    b.arrow(1130, level, 1164, level, MUTED, 3, size=20)
    b.curve([(x, path(x)) for x in range(first - 70, first + 4 * step - 150, 10)], MUTED, 6, 28)
    for i in range(3):
        x = first + (i + .54) * step
        b.arrow(x, level, x, path(x) + (6 if path(x) < level else -6), PURPLE, 5, size=22)
    for y in (level - 30, level, level + 30):
        b.arrow(36, y, 160, y, CYAN, 5, size=22)
    for i in range(4):
        x, way = first + i * step, 1 if i % 2 == 0 else -1
        angle = way * 6 * growth ** i
        place = b.aerofoil(x - .1 * chord * math.cos(math.radians(angle)), level - .1 * chord * math.sin(math.radians(angle)), chord, angle, SKIN, .02)
        nose = place(.2, .02)
        b.arrow(*nose, nose[0], nose[1] - way * (24 + 36 * growth ** i), GREEN, 15, size=38)
        b.circle(x, level, 11, INK, DARK, 4)
        mass_centre(b, *place(.56, .01), 14, ORANGE)

    b.text(36, 492, t('Vent relatif', 'Relative wind'), 32, CYAN, 'start', 700)
    b.text(246, 306, t('L’aile monte', 'Wing rises'), 32, INK, weight=700)
    b.text(480, 540, t('L’aile descend', 'Wing falls'), 32, INK, weight=700)
    b.text(654, 270, t('Portance ajoutée', 'Added lift'), 32, GREEN, weight=700)
    b.text(first + 2.5 * step, 208, t('Amplitude croissante', 'Growing amplitude'), 32, PURPLE, weight=700)
    b.callout(276, 566, t('Axe de torsion', 'Torsion axis'), (first, level + 10), INK, 32, 'end', 700)
    b.callout(354, 636, t('Centre de gravité', 'Centre of gravity'), (first + 40, level + 17), ORANGE, 32, weight=700)
    b.text(1164, 456, t('Temps', 'Time'), 30, MUTED, 'end', 700)
