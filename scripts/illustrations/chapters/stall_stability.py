"""Flight mechanics: separation and stall, wing planforms, spin and spiral dive, static margin, pitch oscillations."""
import math

from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, GREEN, INK, MUTED, ORANGE, PURPLE, RED, polar, section
from .earth_loading import TAILPLANE, jet
from .physiology import gradient

SKIN, STEEL, METAL = '#c9d8e8', '#27415f', '#9db2c8'


def speed_dial(b, x, y, radius, needle, color):
    """Airspeed indicator without numbers: speed grows clockwise from the top."""
    b.circle(x, y, radius, '#0b1524', METAL, 5)
    for tick in range(40, 341, 30):
        (x1, y1), (x2, y2) = polar(radius * .72, tick), polar(radius * .88, tick)
        b.line(x + x1, y + y1, x + x2, y + y2, INK, 3)
    b.arrow(x, y, *(c + d for c, d in zip((x, y), polar(radius * .74, needle))), color, radius * .12, size=radius * .34)
    b.circle(x, y, radius * .12, color)


@diagram('ATPL_081_111')
def pro_081_111(b, t):
    """Same section at 4, 13 and 22 degrees: the red point moves forward, the wake grows, lift rises and then falls."""
    chord, level, base = 270, 378, 692

    def between(points, x):
        """Height at x of a line whose points go from left to right, level beyond its ends."""
        for (x1, y1), (x2, y2) in zip(points, points[1:]):
            if x1 <= x <= x2:
                return y1 + (y2 - y1) * (x - x1) / (x2 - x1 or 1)
        return points[0][1] if x < points[0][0] else points[-1][1]

    def layer(wall, x, far):
        """Streamline at a distance from a wall in plane potential flow (Poisson kernel): it smooths the wall as it moves away."""
        cuts = [x + far * math.tan(math.pi * (i - 40) / 82) for i in range(81)]
        return sum(between(wall, cut) for cut in cuts) / len(cuts)

    cases = ((215, 4, .97, 76, t('Petit angle', 'Small angle'), [(.9, -.16), (1.6, -.2)], [(.9, -.17), (1.6, -.21)], ()),
             (600, 13, .66, 152, t('Grand angle', 'Large angle'), [(.55, -.06), (.8, -.1), (1.2, -.13)], [(.95, -.25), (1.2, -.27)], ((.56, -.112, 9, True), (.72, -.135, 11, True))),
             (985, 22, .1, 105, t('Au-delà de αCRIT', 'Beyond αCRIT'), [(0, .2), (.2, .245), (.5, .26), (.9, .24), (1.2, .21)], [(.9, -.37), (1.2, -.38)], ((.08, .15, 13, True), (.27, .13, 19, True), (.52, .06, 27, True), (.66, -.14, 14, False))))
    marks = []
    for x, angle, leaves, lift, name, edge, under, swirls in cases:
        canvas = lambda p: (x + chord * (p[0] - .23), level - chord * p[1])
        a = math.radians(angle)
        turn = lambda s, up: ((s - .25) * math.cos(a) + up * math.sin(a), up * math.cos(a) - (s - .25) * math.sin(a))
        cuts = [(1 - math.cos(math.pi * i / 40)) / 2 for i in range(41)]
        top, bottom = ([turn(s, section(s)[side]) for s in cuts] for side in (1, 0))
        stop = turn(leaves, section(leaves)[1])
        stagnation = turn(.0025 * angle, section(.0025 * angle)[0])
        ahead = [(stagnation[0] - d, stagnation[1] - .012 * angle * (1 - math.exp(-d / .5))) for d in (2.5, 1.6, 1.2, .9, .6, .4, .2, .1, 0)]
        nose = min(range(41), key=lambda i: top[i][0])
        attached = [p for s, p in zip(cuts, top) if s < leaves]
        upper = ahead + attached[nose:] + [stop] + edge
        lower = ahead + [p for p in bottom if p[0] > stagnation[0]] + under
        left, reach = .23 - 175 / chord, .23 + 175 / chord

        wake = [stop] + edge
        tail = min(reach, wake[-1][0])
        outline = [p for p in wake if p[0] < tail] + [(tail, between(wake, tail)), (tail, between(under, tail))] + [p for p in under[::-1] if p[0] < tail] + [p for s, p in zip(cuts, top) if s > leaves][::-1]
        b.poly([canvas(p) for p in outline], gradient(b, ((0, ORANGE, .5), (.55, ORANGE, .4), (1, ORANGE, .05)), canvas(stop), canvas((tail, stop[1]))))
        for wall, way, gaps in ((upper, 1, (.05, .15, .27)), (lower, -1, (.07, .19))):
            for gap in gaps:
                line = [canvas((u, layer(wall, u, gap) + way * gap)) for u in (left + (reach - left) * i / 40 for i in range(41))]
                b.curve(line, CYAN, 4.5, 18)
        b.aerofoil(*canvas((0, 0)), chord, angle, SKIN)
        for u, v, radius, clockwise in swirls:
            b.swirl(*canvas((u, v)), radius, 1.5, 40, clockwise, ORANGE, 4, .5 * radius + 4)
        b.circle(*canvas(stop), 11, RED, INK, 3)
        marks.append(canvas(stop))
        b.line(x - 70, base, x + 70, base, MUTED, 3)
        b.arrow(x, base, x, base - lift, GREEN, 15, size=42)
        b.text(x, 160, name, 34, INK, weight=700)
    b.line(640, base - 152, 1006, base - 152, GREEN, 3, '4 9')
    b.text(626, 640, t('Portance', 'Lift'), 32, GREEN, 'start', 700)
    b.callout(215, 226, t('Air collé', 'Attached air'), (215, 340), CYAN, 32, weight=700)
    b.callout(600, 226, t('Point de décollement', 'Separation point'), (marks[1][0], marks[1][1] - 12), RED, 32, weight=700)
    b.callout(985, 226, t('Air décollé', 'Separated air'), (1021, 380), ORANGE, 32, weight=700)


@diagram('ATPL_081_112')
def pro_081_112(b, t):
    """Four half-wings of the same span and area; the stalled part starts at the trailing edge, where the planform puts it."""
    half, area = 440, 88
    bump = lambda middle, reach, depth: lambda s: depth * max(0, 1 - ((s - middle) / reach) ** 2)
    straight = lambda taper: lambda s: 2 * area / (1 + taper) * (1 - (1 - taper) * s)
    wings = ((92, 180, straight(1), 0, bump(0, .46, .9), t('Rectangulaire', 'Rectangular')),
             (680, 180, straight(.45), 0, bump(.52, .3, .75), t('Effilement modéré', 'Moderate taper')),
             (92, 462, straight(.38), 20, bump(1, .42, .95), t('Flèche', 'Swept-back')),
             (680, 462, lambda s: area * 4 / math.pi * math.sqrt(max(0, 1 - s * s)), 0, lambda s: .3, t('Elliptique', 'Elliptical')))
    cuts = [math.sin(math.pi / 2 * i / 60) for i in range(61)]
    hatch = b.hatch(ORANGE, 7, 15)
    for x, y, chord, sweep, depth, name in wings:
        at = lambda s, share: (x + half * s, y + 30 + half * s * math.tan(math.radians(sweep)) + (share - .25) * chord(s))
        b.rect(x - 44, y - 38, 44, 206, STEEL)
        b.line(x, y - 38, x, y + 168, METAL, 4)
        b.poly([at(s, 0) for s in cuts] + [at(s, 1) for s in cuts[::-1]], STEEL, INK, 4)
        lost = [s for s in cuts if depth(s) > 0]
        zone = [at(s, 1 - depth(s)) for s in lost] + [at(s, 1) for s in lost[::-1]]
        b.poly(zone, ORANGE, opacity=.35)
        b.poly(zone, hatch, ORANGE, 4)
        b.text(x + half * (.7 if sweep else .5), y - 26, name, 34, INK, weight=700)
    b.text(100, 306, t('Emplanture', 'Root'), 30, MUTED, 'start', 600)
    b.text(532, 306, t('Extrémité', 'Tip'), 30, MUTED, 'end', 600)
    legend = t('Première zone décrochée', 'First stalled area')
    left = 600 - len(legend) * 8.6 - 34
    b.rect(left, 353, 54, 34, ORANGE, opacity=.35)
    b.rect(left, 353, 54, 34, hatch, ORANGE, 3)
    b.text(left + 70, 370, legend, 32, ORANGE, 'start', 700)
    b.curve([(120, 484), (136, 518), (176, 549), (240, 575), (330, 606)], CYAN, 7, 28)
    b.callout(170, 668, t('L’air dérive', 'Air drifts'), (184, 555), CYAN, 32, weight=700)


def light_aeroplane(b, at, size, heading, pitch, bank, stalled=None):
    """High-wing light aeroplane in space, seen from 18 degrees above; size is its half-span.

    Heading is counted anticlockwise from the right of the sheet, bank is positive to the right.
    stalled gives the share of the chord, from the trailing edge, that is hatched on the left and right wings."""
    h, p, k, view = (math.radians(a) for a in (heading, pitch, bank, 18))
    ahead = math.cos(h) * math.cos(p), math.sin(h) * math.cos(p), math.sin(p)
    level = -math.sin(h), math.cos(h), 0
    above = -math.cos(h) * math.sin(p), -math.sin(h) * math.sin(p), math.cos(p)
    left = [v * math.cos(k) + n * math.sin(k) for v, n in zip(level, above)]
    up = [n * math.cos(k) - v * math.sin(k) for v, n in zip(level, above)]

    def see(point):
        """Canvas position of a body point (ahead, left, up), then its nearness to the reader."""
        x, y, z = (sum(c * axis[i] for c, axis in zip(point, (ahead, left, up))) for i in range(3))
        return at[0] + size * x, at[1] - size * (z * math.cos(view) + y * math.sin(view)), z * math.sin(view) - y * math.cos(view)

    def plate(points, *style):
        return lambda: b.poly([see(q)[:2] for q in points], *style)

    def wing(side, share):
        chordwise = lambda s, aft: (.17 - .34 * aft, side * s, .13)
        plate([chordwise(.03, 0), chordwise(1, 0), chordwise(1, 1), chordwise(.03, 1)], SKIN, DARK, 2)()
        if not stalled and see((0, 0, 1))[2] > 0:
            for s in (.3, .55, .8):
                b.curve([see(chordwise(s, aft))[:2] for aft in (-.35, .5, 1.45)], CYAN, 3.5, 11)
        if share:
            zone = [chordwise(.1, 1 - share), chordwise(.98, 1 - share), chordwise(.98, 1), chordwise(.1, 1)]
            plate(zone, ORANGE)()
            plate(zone, b.hatch(DARK, 3, 9))()

    def body():
        for i in range(41):
            x, y, _ = see((.46 - .035 * i, 0, 0))
            b.circle(x, y, size * (.035 + .1 * math.sin(math.pi * min(1, (i + 3) / 28) ** .8) ** .7), INK)

    parts = [((0, .5, .13), lambda: wing(1, stalled and stalled[0])), ((0, -.5, .13), lambda: wing(-1, stalled and stalled[1])), ((-.1, 0, 0), body),
             ((-.85, 0, .02), plate([(-.78, .32, .02), (-.78, -.32, .02), (-.95, -.32, .02), (-.95, .32, .02)], METAL, DARK, 2)),
             ((-.85, 0, .2), plate([(-.72, 0, .03), (-.86, 0, .3), (-.97, 0, .3), (-.94, 0, .03)], METAL, DARK, 2))]
    for _, draw in sorted(parts, key=lambda part: see(part[0])[2]):
        draw()


@diagram('ATPL_081_113')
def pro_081_113(b, t):
    """Left turns in both views: tight and stalled on the left, wide, unstalled and ever faster on the right."""
    b.line(600, 150, 600, 690, MUTED, 3, '4 10')
    b.text(440, 164, t('Vrille', 'Spin'), 38, INK, weight=700)
    b.text(1000, 164, t('Virage engagé', 'Spiral dive'), 38, INK, weight=700)

    axis = 180
    b.curve([(axis, 200), (axis, 450), (axis, 700)], MUTED, 4, 24, '14 10')
    b.curve([(axis + 62 * math.cos(math.radians(a)), 652 - 17 * math.sin(math.radians(a))) for a in range(140, 401, 20)], INK, 5, 22)
    for y, heading in ((252, -145), (404, -90), (554, -35)):
        light_aeroplane(b, (axis, y), 102, heading, -52, -18, (1, .5))
    b.callout(440, 250, t('Ailes décrochées', 'Stalled wings'), (266, 414), ORANGE, 32, weight=700)
    speed_dial(b, 450, 470, 78, 75, GREEN)
    b.lines(450, 622, t(('Vitesse', 'stable'), ('Steady', 'speed')), 32, GREEN, weight=700)

    centre, radius = 790, 128
    drop = lambda a: 252 + 36 * (a / 90) + 9 * (a / 90) ** 2
    path = lambda a: (centre + radius * math.cos(math.radians(a + 135)), drop(a) - radius * math.sin(math.radians(a + 135)) * math.sin(math.radians(18)))
    b.curve([path(a) for a in range(0, 461, 10)], MUTED, 4, 0, '14 10')
    for a, trail in ((0, 30), (180, 70), (360, 112)):
        b.curve([path(a - trail + 5 * i) for i in range(trail // 5 + 1)], GREEN, 9)
        light_aeroplane(b, path(a), 96, a + 225, -25, -45)
    b.callout(1050, 250, t('Air collé', 'Attached air'), (742, 254), CYAN, 32, weight=700)
    speed_dial(b, 1068, 470, 78, 250, GREEN)
    b.curve([(1068 + dx, 470 + dy) for dx, dy in (polar(97, a) for a in range(150, 271, 12))], GREEN, 7, 26)
    b.lines(1068, 622, t(('Vitesse', 'en hausse'), ('Rising', 'speed')), 32, GREEN, weight=700)


@diagram('ATPL_081_114')
def pro_081_114(b, t):
    """Arrows and arms to scale: the resultant of the added lift is at the neutral point, behind the centre of gravity."""
    x, y, focus, wing, tail = 606, 392, -19, 245, 68
    neutral = focus + (TAILPLANE - focus) * tail / (wing + tail)
    gravity = focus + .4 * (neutral - focus)
    jet(b, x, y)
    for at in (80, *range(292, 1141, 106)):
        b.arrow(at, 696, at, 606, BLUE, 5, size=20)
    for at, foot, lift, width, size in ((x + focus, y + 44, wing, 17, 46), (x + TAILPLANE, y - 4, tail, 15, 36)):
        b.arrow(at, foot, at, foot - lift - 8, DARK, width + 8, size=size + 13)
        b.arrow(at, foot, at, foot - lift, GREEN, width, size=size)

    cx, cy, nx = x + gravity, y + 4, x + neutral
    b.circle(cx, cy, 20, INK, DARK, 3)
    for side in (-1, 1):
        b.path(f'M{cx:.1f} {cy}v{-side * 19}a19 19 0 0 1 {side * 19} {side * 19}Z', DARK)
    b.poly([(nx, cy - 22), (nx + 18, cy), (nx, cy + 22), (nx - 18, cy)], ORANGE, DARK, 3)
    b.curve([(cx + dx, cy + dy) for dx, dy in (polar(557, a) for a in range(277, 261, -2))], RED, 11, 38)

    b.line(cx, cy + 24, cx, 560, INK, 3, '4 8')
    b.line(x + TAILPLANE, y + 14, x + TAILPLANE, 560, INK, 3, '4 8')
    b.measure(cx, 548, x + TAILPLANE, 548, t('Bras de levier', 'Lever arm'), INK, 32, 28)
    b.text(40, 514, t('Moment à piquer', 'Nose-down moment'), 32, RED, 'start', 700)
    b.text(558, 190, t('Portance ajoutée', 'Added lift'), 34, GREEN, 'end', 700)
    b.callout(800, 262, t('Point neutre', 'Neutral point'), (nx, cy - 18), ORANGE, 32, weight=700)
    b.callout(450, 556, t('Centre de gravité', 'Centre of gravity'), (cx - 10, cy + 18), INK, 32, weight=700)
    b.text(186, 650, t('Rafale', 'Gust'), 32, BLUE, weight=700)


@diagram('ATPL_081_115')
def pro_081_115(b, t):
    """Top: the aeroplane follows its wave at a constant angle. Bottom: its nose leaves an almost straight path."""
    middle, high, crest, wave = 262, 46, 250, 740
    phase = lambda x: 2 * math.pi * (x - crest) / wave
    path = lambda x: middle - high * math.cos(phase(x))
    b.curve([(x, path(x)) for x in range(40, 1161, 20)], MUTED, 5, 22, '14 10')
    for share in (0, .25, .5, .75):
        x = crest + wave * share
        slope = math.degrees(math.atan(-high * 2 * math.pi / wave * math.sin(phase(x))))
        b.side_aeroplane(x, path(x), .62, slope, gear=False)
    for x, y, needle, name in ((250, 316, 70, t('Sommet : lent', 'Crest: slow')), (620, 196, 245, t('Creux : rapide', 'Trough: fast'))):
        speed_dial(b, x, y, 44, needle, GREEN)
        b.text(x + 60, y, name, 30, GREEN, 'start', 700)
    b.text(1160, 160, t('Phugoïde', 'Phugoid'), 38, INK, 'end', 700)

    b.line(40, 408, 1160, 408, MUTED, 3, '4 10')
    b.text(1160, 446, t('Courte période', 'Short period'), 38, INK, 'end', 700)
    level = 604
    swing = lambda x: 28 * .62 ** ((x - 150) / 215) * math.cos(math.pi * (x - 150) / 215)
    b.curve([(x, level + .25 * swing(x)) for x in range(40, 1161, 20)], MUTED, 5, 22, '14 10')
    for i in range(5):
        x = 150 + 215 * i
        b.side_aeroplane(x, level, .72, swing(x), gear=False)
        (x1, y1), (x2, y2) = polar(72, 90 - swing(x)), polar(116, 90 - swing(x))
        b.line(x + x1, level + y1, x + x2, level + y2, PURPLE, 4)
        b.curve([(x + dx, level + dy) for dx, dy in (polar(98, 90 - swing(x) * j / 6) for j in range(7))], PURPLE, 7)
    b.text(258, 512, t('Angle d’attaque', 'Angle of attack'), 32, PURPLE, weight=700)
    b.text(1160, 650, t('Trajectoire', 'Flight path'), 30, MUTED, 'end', 700)
