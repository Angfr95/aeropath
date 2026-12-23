"""Ground effect, high-lift devices, spoilers, shock wave and sweep; class B engines, runway distances, obstacles and charts."""
import math

from . import diagram
from .aero_performance import METAL, STEEL
from .board import AMBER, BLUE, CYAN, DARK, EDGE, GREEN, GROUND, INK, MUTED, ORANGE, PANEL, PURPLE, RED, polar, section, smooth

SKIN = '#c9d8e8'


def on_wheels(b, x, y, scale, turn=0):
    """Light aeroplane whose main wheels touch the point (x, y)."""
    a = math.radians(turn)
    b.side_aeroplane(x - scale * (4 * math.cos(a) + 44 * math.sin(a)), y - scale * (44 * math.cos(a) - 4 * math.sin(a)), scale, turn)


def runway_side(b, left, right, top):
    """Runway seen from the side, with the ground around it."""
    b.rect(30, top, 1140, 22, GROUND)
    b.rect(left, top, right - left, 22, METAL)


@diagram('ATPL_081_106')
def pro_081_106(b, t):
    """One scale for both views: one span above the runway, then 15 % of the span, where the vortices are squashed."""
    ground, half = 632, 168
    b.rect(30, ground, 1140, 44, STEEL)
    b.line(30, ground, 1170, ground, INK, 4)
    b.line(600, 150, 600, ground - 14, MUTED, 3, '4 10')

    def view(x, height, wide, tall, down):
        """Air goes round each tip from below to above, and down behind the wing."""
        wing = ground - height
        for side in (-1, 1):
            spiral = [polar(.2 + .8 * i / 30, side * (330 - 16 * i)) for i in range(31)]
            b.curve([(x + side * (half + 36) + wide * u, wing + tall * v) for u, v in spiral], CYAN, 6, 24)
        for shift in (-118, -70, 70, 118):
            b.arrow(x + shift, wing + 18, x + shift, wing + 18 + down, GREEN, 9, size=22)
        for side in (-1, 1):
            b.line(x + side * 26, wing, x + side * 30, wing + 28, INK, 5)
            b.rect(x + side * 30 - 5, wing + 24, 10, 22, DARK, INK, 2, 4)
        b.from_behind(x, wing - 11, 0, half)
        return wing

    far, near = view(300, 2 * half, 64, 64, 150), view(890, .15 * 2 * half, 44, 25, 28)
    b.text(300, 156, t('Loin du sol', 'Away from the ground'), 34, INK, weight=700)
    b.text(890, 156, t('Près du sol', 'Close to the ground'), 34, INK, weight=700)
    b.text(300, far + 200, t('Air dévié vers le bas', 'Downwash'), 32, GREEN, weight=700)
    b.callout(300, 572, t('Tourbillon d’extrémité', 'Wing tip vortex'), (300 - half - 73, far + 6), CYAN, 32, weight=700)
    b.text(600, ground + 22, t('Piste', 'Runway'), 30, INK, weight=700)
    for x in (890 - half, 890 + half):
        b.line(x, near - 146, x, near - 96, MUTED, 2.5, '4 8')
    b.measure(890 - half, near - 146, 890 + half, near - 146, t('Envergure', 'Wing span'), INK, 32)
    b.measure(1148, ground - 3, 1148, near, '', AMBER)
    b.line(1136, near, 1160, near, AMBER, 4)
    b.text(1166, near - 62, t('Hauteur de l’aile', 'Wing height'), 32, AMBER, 'end', 700)


@diagram('ATPL_081_107')
def pro_081_107(b, t):
    """The three pieces of the clean section are the same at the bottom, only moved: slat forward, flap aft and down."""
    chord, left, thick, camber = 620, 262, .125, .025
    low, high = (lambda s, side=side: (s, section(s, camber, thick)[side]) for side in (0, 1))
    cuts = lambda start, end, count=14: [start + (end - start) * i / count for i in range(count + 1)]
    arch = lambda *p: [tuple(sum(k * q[axis] for k, q in zip(((1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u ** 3), p)) for axis in (0, 1)) for u in cuts(0, 1, 16)]
    nose = arch(high(.17), (.08, .055), (.02, -.01), low(.085))
    cove = arch(high(.88), (.76, .045), (.67, .01), low(.745))
    slat = [low(s) for s in cuts(.085, 0)] + [high(s * s) for s in cuts(0, .17 ** .5)] + nose
    flap = [low(s) for s in cuts(.745, 1)] + [high(s) for s in cuts(1, .88)] + cove
    body = [high(s) for s in cuts(.17, .88, 24)] + cove + [low(s) for s in cuts(.745, .085, 24)] + nose[::-1]

    def moved(piece, pivot, degrees, along, up):
        """Piece turned about a point (positive = nose down), then shifted, in chords."""
        c, s = math.cos(math.radians(degrees)), math.sin(math.radians(degrees))
        return [(pivot[0] + along + (x - pivot[0]) * c - (y - pivot[1]) * s, pivot[1] + up + (x - pivot[0]) * s + (y - pivot[1]) * c) for x, y in piece]

    def put(piece, level):
        return [(left + chord * x, level - chord * y) for x, y in piece]

    clean, slow = 236, 486
    out_slat = moved(slat, high(.17), 24, -.1, -.012)
    out_flap = moved(flap, (.72, .008), -34, .15, -.035)
    for level, front, back in ((clean, slat, flap), (slow, out_slat, out_flap)):
        for piece, color in ((body, SKIN), (front, AMBER), (back, PURPLE)):
            b.poly(put(piece, level), color, DARK, 2)

    b.curve(put([(-.3, .1), (0, .118), (.35, .145), (.7, .115), (1, .08), (1.35, .06)], clean), CYAN, 5, 22)
    b.curve(put([(-.3, -.075), (0, -.08), (.35, -.085), (.7, -.08), (1, -.075), (1.35, -.08)], clean), CYAN, 5, 22)
    b.curve(put([(-.3, .02), (-.13, .08), (.05, .155), (.35, .175), (.7, .135), (.95, .045), (1.12, -.08), (1.24, -.2)], slow), CYAN, 5, 24)
    b.curve(put([(.06, -.125), (.03, -.07), (.03, .0), (.075, .065), (.15, .1), (.27, .118)], slow), ORANGE, 6, 20)
    b.curve(put([(.68, -.125), (.76, -.05), (.84, .012), (.91, .012), (1, -.055), (1.08, -.15), (1.13, -.23)], slow), ORANGE, 6, 24)

    b.text(left + .42 * chord, clean + 2, t('Aile lisse', 'Clean wing'), 34, DARK, weight=700)
    b.callout(130, 560, t('Bec', 'Slat'), put([out_slat[16]], slow)[0], AMBER, 34, weight=700)
    b.callout(790, 616, t('Volet', 'Flap'), put([out_flap[5]], slow)[0], PURPLE, 34, weight=700)
    b.text(680, 588, t('Air de l’intrados', 'Air from below'), 32, ORANGE, 'end', 700)
    b.callout(356, 604, t('Fente', 'Slot'), (287, 512), INK, 34, weight=700)
    tail, head = max(x for x, _ in put(out_flap, slow)), min(x for x, _ in put(out_slat, slow))
    b.measure(left, 322, left + chord, 322, '', MUTED)
    b.text(left + chord + 18, 322, t('Corde', 'Chord'), 30, MUTED, 'start', 700)
    b.measure(head, 684, tail, 684, t('Corde plus longue', 'Longer chord'), INK, 32, 28)
    b.lines(1004, 462, t(('Air dévié', 'vers le bas'), ('Downwash',)), 31, CYAN, 'start', 700)


@diagram('ATPL_081_108')
def pro_081_108(b, t):
    """The same four panels per wing: one up, two half up on each side, then all of them fully up."""
    half, level = 172, 390

    def airliner(x, y, bank, raised, gear=False):
        """Seen from behind and slightly above; raised gives the height of the panels that are up, by (side, panel)."""
        edge = lambda out, aft: y + 2 + (24 - 10 * out / half) * aft - 10 * out / half
        with b.group(f'rotate({bank} {x} {y})'):
            for side in (-1, 1):
                if gear:
                    b.line(x + side * 38, y + 14, x + side * 38, y + 62, INK, 8)
                    b.rect(x + side * 38 - 15, y + 48, 30, 34, DARK, INK, 3, 8)
                b.circle(x + side * 82, y + 34, 18, STEEL, METAL, 3)
                b.poly([(x + side * out, edge(out, aft)) for out, aft in ((20, 0), (half, 0), (half, 1), (20, 1))], SKIN, DARK, 2)
                for panel in range(4):
                    span, tall = (42 + 28 * panel, 66 + 28 * panel), raised.get((side, panel), 0)
                    base = [(x + side * out, edge(out, .4)) for out in span]
                    top = [(px, py - tall) for px, py in base] if tall else [(x + side * out, edge(out, .8)) for out in span]
                    b.poly(base + top[::-1], RED if tall else METAL, DARK, 2)
            b.poly([(x - 66, y - 26), (x + 66, y - 26), (x + 62, y - 17), (x - 62, y - 17)], METAL, DARK, 1.5)
            b.poly([(x - 5, y - 108), (x + 5, y - 108), (x + 8, y - 20), (x - 8, y - 20)], INK, DARK, 1.5)
            b.circle(x, y, 34, '#dfe8f2', DARK, 2.5)

    for x in (400, 800):
        b.line(x, 150, x, 690, MUTED, 3, '4 10')
    for x, name in ((210, t('En roulis', 'Roll')), (600, t('En vol', 'In flight')), (990, t('Au sol', 'On the ground'))):
        b.text(x, 160, name, 38, INK, weight=700)

    airliner(210, level, -18, {(-1, 2): 56})
    b.curve([(210 + dx, level + dy) for dx, dy in (polar(150, 34 - 9 * i) for i in range(9))], INK, 7, 26)
    b.lines(210, 580, t(('Panneau', 'levé'), ('Raised', 'panel')), 34, RED, weight=700)
    b.line(146, 532, 110, 414, RED, 3)

    airliner(600, level, 0, {(side, panel): 28 for side in (-1, 1) for panel in (1, 2)})
    for side in (-1, 1):
        for out, up, size in ((74, 58, 20), (118, 70, 26), (160, 52, 18)):
            b.swirl(600 + side * out, level - up, size, 1.4, side * 90, side > 0, CYAN, 5, 0)
    b.lines(600, 580, t(('Écoulement', 'décollé'), ('Separated', 'flow')), 34, CYAN, weight=700)

    b.rect(824, level + 82, 346, 20, METAL)
    airliner(990, level, 0, {(side, panel): 56 for side in (-1, 1) for panel in range(4)}, True)
    for side in (-1, 1):
        b.arrow(990 + side * 38, level + 86, 990 + side * 38, level + 166, AMBER, 16, size=38)
    b.lines(990, 600, t(('Poids', 'sur les roues'), ('Weight', 'on wheels')), 34, AMBER, weight=700)


@diagram('ATPL_081_109')
def pro_081_109(b, t):
    """Supersonic bubble on the upper surface, closed by a shock square to the skin; the lines spread behind it."""
    chord, foot, start, camber, thick = 800, .56, .09, .02, .115
    top = lambda s: section(s, camber, thick)[1]
    ease = lambda u: (1 - math.cos(math.pi * min(1, max(0, u)))) / 2
    x0, y0, tilt = 400, 500, 1.5
    canvas = b.aerofoil(x0, y0, chord, tilt, SKIN, camber, thick)

    slope = math.atan2(top(foot + .01) - top(foot - .01), .02)
    high = .3
    shock = lambda up: (foot - up * math.sin(slope), top(foot) + up * math.cos(slope))
    sonic = [(start, top(start)), (.1, .13), (.14, .2), (.2, .26), (.28, .306), (.38, .336), (.48, .35), shock(high)]
    skin = [(start + (foot - start) * i / 20, top(start + (foot - start) * i / 20)) for i in range(21)]
    bubble = [canvas(*p) for p in sonic]
    clip = b.clip(f'<path d="M{bubble[0][0]:.1f} {bubble[0][1]:.1f}' + smooth(bubble) + ''.join(f'L{x:.1f} {y:.1f}' for x, y in (canvas(*p) for p in skin[::-1])) + 'Z"/>')
    with b.group(clip=clip):
        b.rect(30, 130, 1140, 570, ORANGE, opacity=.3)

    def height(far, s):
        """Line that starts at a height above the nose: squeezed over the crest, released behind the shock."""
        lift = .098 * ease((s + .25) / .45) * (1 - .8 * ease((s - foot) / .45))
        return far + lift * math.exp(-far / .32)

    ends = -.21, 1.21
    steps = [ends[0] + (ends[1] - ends[0]) * i / 60 for i in range(61)]
    lines = [[canvas(s, height(far, s)) for s in steps] for far in (.045, .115, .19, .27)]
    for line in lines:
        b.curve(line, BLUE, 5, 20)
    with b.group(clip=clip):
        for line in lines:
            b.curve(line, ORANGE, 7)
    b.curve([canvas(s, -.11 + .02 * ease((s - .5) / .7)) for s in steps], BLUE, 5, 20)

    layer = lambda s: .006 + .006 * s + .02 * ease((s - foot + .01) / .12) * (.8 + .7 * (s - foot))
    along = [.03 + .97 * i / 50 for i in range(51)]
    b.poly([canvas(s, top(s)) for s in along] + [canvas(s, top(s) + layer(s)) for s in along[::-1]], PURPLE, opacity=.9)
    b.line(*canvas(*shock(0)), *canvas(*shock(high)), INK, 9)

    b.curve(bubble, AMBER, 5, dash='13 10')

    b.text(150, 648, t('Air subsonique', 'Subsonic air'), 32, '#8fb8f7', 'start', 700)
    b.callout(170, 186, t('Mach local = 1', 'Local Mach = 1'), canvas(*sonic[3]), AMBER, 32, weight=700)
    b.callout(500, 156, t('Zone supersonique', 'Supersonic area'), canvas(.4, .29), ORANGE, 32, weight=700)
    b.callout(830, 170, t('Onde de choc', 'Shock wave'), canvas(*shock(high * .84)), INK, 34, weight=700)
    b.callout(960, 648, t('Couche limite', 'Boundary layer'), canvas(.9, top(.9) + layer(.9) / 2), PURPLE, 32, weight=700)
    name = canvas(.36, .012)
    b.text(name[0], name[1] + 12, t('Extrados', 'Upper surface'), 32, DARK, weight=700)
    b.line(name[0], name[1] - 12, *canvas(.36, top(.36) - .008), DARK, 3)


@diagram('ATPL_081_110')
def pro_081_110(b, t):
    """Velocity split along and across the quarter chord line of a wing swept by 35 degrees, all arrows to scale."""
    sweep, speed = math.radians(35), 200
    root, tip, across, base, end = 98, 720, 200, 190, 84
    line = lambda x: across + (x - root) * math.tan(sweep)
    b.rect(30, 134, 60, 566, STEEL)
    b.line(90, 134, 90, 700, METAL, 3)
    b.poly([(90, across - base / 4), (tip, line(tip) - end / 4), (tip, line(tip) + end * .75), (90, across + base * .75)], STEEL, METAL, 3)
    b.line(root, across, tip, line(tip), AMBER, 5, '16 10')
    b.line(root, across, 460, across, MUTED, 3, '4 9')
    b.curve([(root + dx, across + dy) for dx, dy in (polar(300, 90 + 35 * i / 8) for i in range(9))], AMBER, 5)

    x = 430
    y = line(x)
    square, along = speed * math.cos(sweep), speed * math.sin(sweep)
    normal = x - square * math.sin(sweep), y + square * math.cos(sweep)
    parallel = x + along * math.cos(sweep), y + along * math.sin(sweep)
    for side in (normal, parallel):
        b.line(*side, x, y + speed, INK, 3, '5 9')
    c, d = 48 * math.cos(sweep), 48 * math.sin(sweep)
    b.poly([(x - d, y + c), (x + c - d, y + c + d), (x + c, y + d)], stroke=INK, width=3, closed=False)
    b.arrow(x, y, *parallel, '#b9c3cf', 10, size=30)
    b.arrow(x, y, *normal, ORANGE, 13, size=38)
    b.arrow(x, y, x, y + speed, BLUE, 13, size=38)
    b.circle(x, y, 9, INK, DARK, 3)

    b.text(414, 268, t('Angle de flèche', 'Sweep angle'), 32, AMBER, 'start', 700)
    b.callout(905, 540, t('Ligne du quart de corde', 'Quarter chord line'), (650, line(650)), AMBER, 30, weight=700)
    b.text(x + 14, y + speed + 40, t('Vitesse de l’air', 'Airflow velocity'), 32, BLUE, weight=700)
    b.lines(206, 596, t(('Composante', 'perpendiculaire'), ('Perpendicular', 'component')), 30, ORANGE, weight=700)
    b.callout(690, 396, t('Composante parallèle', 'Parallel component'), (parallel[0] - 8, parallel[1] - 8), '#b9c3cf', 30, weight=700)

    b.text(1010, 160, t('Aile sans flèche', 'Unswept wing'), 32, INK, weight=700)
    b.rect(860, 200, 300, 84, STEEL, METAL, 3)
    b.line(860, 221, 1160, 221, AMBER, 5, '16 10')
    b.arrow(996, 221, 996, 221 + speed, BLUE, 13, size=38)
    b.arrow(1032, 221, 1032, 221 + speed, ORANGE, 13, size=38)


@diagram('ATPL_032_105')
def pro_032_105(b, t):
    """Both thrust lines sit on the down-going blade, to the right of the hub: short arm on the left, long arm on the right."""
    axis, engine, shift, blade, disc, thrust, arms = 600, 190, 46, 66, 352, 226, 196
    b.poly([(axis - 430, 452), (axis, 428), (axis + 430, 452), (axis + 430, 502), (axis, 530), (axis - 430, 502)], STEEL, METAL, 3)
    b.poly([(axis - 130, 640), (axis, 628), (axis + 130, 640), (axis + 130, 668), (axis, 680), (axis - 130, 668)], STEEL, METAL, 3)
    b.path(f'M{axis} 290C{axis - 26} 300 {axis - 40} 350 {axis - 40} 420C{axis - 40} 540 {axis - 18} 640 {axis - 7} 696H{axis + 7}'
           f'C{axis + 18} 640 {axis + 40} 540 {axis + 40} 420C{axis + 40} 350 {axis + 26} 300 {axis} 290Z', STEEL, METAL, 3)
    b.line(axis, 190, axis, 704, INK, 4, '4 11')
    for hub, edge, width in ((axis - engine, AMBER, 9), (axis + engine, METAL, 3)):
        b.path(f'M{hub - 26} 520V392Q{hub - 24} 368 {hub - 9} 362H{hub + 9}Q{hub + 24} 368 {hub + 26} 392V520Q{hub} 544 {hub - 26} 520Z', STEEL, edge, width)
        b.path(f'M{hub - 9} 362Q{hub - 7} 340 {hub} 336Q{hub + 7} 340 {hub + 9} 362Z', METAL)
        b.line(hub - blade, disc, hub + blade, disc, INK, 7)
        b.circle(hub + shift, disc, 21, 'none', PURPLE, 5)
        b.arrow(hub + shift, disc - 24, hub + shift, thrust, GREEN, 13, size=38)
        b.line(hub + shift, thrust - 6, hub + shift, arms - 4, MUTED, 2.5, '4 6')

    b.measure(axis - engine + shift, arms, axis - 4, arms, t('Bras court', 'Short arm'), CYAN, 32, 30)
    b.measure(axis + 4, arms, axis + engine + shift, arms, t('Bras long', 'Long arm'), CYAN, 32, 30)
    b.text(axis - engine + shift - 26, 264, t('Poussée', 'Thrust'), 34, GREEN, 'end', 700)
    b.text(axis + engine + shift + 26, 264, t('Poussée', 'Thrust'), 34, GREEN, 'start', 700)
    b.callout(1020, 396, t('Pale descendante', 'Down-going blade'), (axis + engine + shift + 21, disc + 4), PURPLE, 32, weight=700)
    b.callout(196, 590, t('Moteur critique', 'Critical engine'), (axis - engine - 14, 526), AMBER, 34, weight=700)
    b.callout(884, 590, t('Axe de l’avion', 'Aeroplane centreline'), (axis + 4, 590), INK, 32, weight=700)


@diagram('ATPL_032_106')
def pro_032_106(b, t):
    """Brake release to lift-off, then lift-off to 50 ft: the wheels follow the path."""
    ground, start, off, end, high = 412, 140, 610, 960, 104
    rotate = .4 * (end - off)
    slope = high / (end - off - rotate / 2)
    climb = lambda x: ground - (slope * (x - off) ** 2 / (2 * rotate) if x < off + rotate else slope * (x - off - rotate / 2))
    runway_side(b, 60, 1140, ground)
    b.line(start, ground - 3, off, ground - 3, GREEN, 6)
    b.curve([(off + (1090 - off) * i / 24, climb(off + (1090 - off) * i / 24)) for i in range(25)], BLUE, 6, dash='4 13')
    b.line(end, ground, end, ground - high, INK, 5)
    on_wheels(b, start, ground, .9)
    on_wheels(b, off, ground, .9, 9)
    on_wheels(b, end, ground - high, .9, math.degrees(math.atan(slope)) - 4)
    for x, low in ((start, 628), (off, 526), (end, 628)):
        b.line(x, ground + 26, x, low, MUTED, 2.5, '4 8')
    b.text(46, 270, t('Lâcher des freins', 'Brake release'), 32, INK, 'start', 700)
    b.text(off, 270, t('Envol', 'Lift-off'), 32, INK, weight=700)
    b.text(end + 20, ground - 46, '50 ft', 34, INK, 'start', 700)
    b.measure(start, 526, off, 526, t('Roulement', 'Ground roll'), GREEN, 32, 28)
    b.measure(off, 526, end, 526, t('Segment en vol', 'Airborne segment'), BLUE, 32, 28)
    b.measure(start, 628, end, 628, t('Distance de décollage', 'Take-off distance'), AMBER, 34, 30)


@diagram('ATPL_032_107')
def pro_032_107(b, t):
    """Half-width 90 m + 0.125 D up to 300 m; widths are drawn at twice the scale of the distances."""
    axis, toda, right, scale = 402, 290, 1150, .33
    edge = lambda metres: 2 * scale * min(300, 90 + .125 * metres)
    at = lambda metres: toda + scale * metres
    limit, checked = 1680, 1150
    upper = [(at(m), axis - edge(m)) for m in (0, limit)] + [(right, axis - edge(limit))]
    lower = [(x, 2 * axis - y) for x, y in upper]
    b.poly(upper + lower[::-1], AMBER, opacity=.17)
    for side in (upper, lower):
        b.poly(side, stroke=AMBER, width=5, closed=False)

    b.rect(30, axis - 30, toda - 30, 60, STEEL, METAL, 3)
    for x in range(48, toda - 40, 52):
        b.rect(x, axis - 3, 30, 6, INK)
    b.line(toda, 196, toda, 640, INK, 6)
    b.line(toda + 14, axis, 1120, axis, CYAN, 6, '18 12', 'butt')
    b.poly([(1142, axis), (1114, axis - 13), (1114, axis + 13)], CYAN)

    x = at(checked)
    for foot, color, name in ((axis - 34, RED, t('À franchir', 'To be cleared')), (axis - edge(checked) - 16, MUTED, t('Ignorée', 'Ignored'))):
        b.poly([(x - 15, foot), (x, foot - 58), (x + 15, foot)], 'none', color, 5)
        b.line(x - 9, foot - 22, x + 9, foot - 22, color, 4)
        b.circle(x, foot - 60, 6, color)
        b.text(x - 28, foot - 26, name, 32, color, 'end', 700)
    b.measure(x, axis + edge(checked) - 3, x, axis + 5, '', GREEN)
    b.text(x + 18, axis + edge(checked) / 2 + 4, t('Demi-largeur', 'Half-width'), 32, GREEN, 'start', 700)
    b.line(x, axis + edge(checked) + 6, x, 640, MUTED, 2.5, '4 8')
    b.measure(toda + 4, 640, x, 640, 'Distance D', INK, 32, 28)
    b.text(toda, 168, t('Fin de la TODA', 'End of TODA'), 32, INK, weight=700)
    b.text(980, axis - 34, t('Route prévue', 'Intended track'), 32, CYAN, weight=700)
    b.callout(1010, 160, t('Limite latérale', 'Lateral limit'), (1010, axis - edge(limit)), AMBER, 32, weight=700)


@diagram('ATPL_032_108')
def pro_032_108(b, t):
    """Reading path computed on the drawn curves: up, across to the reference, then along the guides."""
    floor, high, wide, lefts = 604, 410, 300, (70, 410, 750)
    curve = lambda level, x: level * (1 + .24 * x + .15 * x * x)
    mass = lambda level, x: level * (1 - .44 * x + .06 * x * x)
    wind = lambda level, x: level * (1 - .4 * x + .04 * x * x)
    levels = [.22 + .13 * i for i in range(6)]

    def trace(panel, law, level, end=1.0):
        return [(lefts[panel] + wide * end * i / 12, floor - high * law(level, end * i / 12)) for i in range(13)]

    for panel, name in enumerate((t('Température', 'Temperature'), t('Masse', 'Mass'), t('Vent', 'Wind'))):
        b.rect(lefts[panel], floor - high, wide, high, PANEL, EDGE, 3)
        b.text(lefts[panel] + wide / 2, 164, name, 34, INK, weight=700)
        for level in (.42, .56, .72) if panel == 0 else levels:
            b.curve(trace(panel, (curve, mass, wind)[panel], level), INK if panel == 0 else MUTED, 4 if panel == 0 else 2.5)
        if panel:
            b.line(lefts[panel], floor - high, lefts[panel], floor, AMBER, 8)
            b.text(lefts[panel], floor + 32, t('Référence', 'Reference'), 30, AMBER, weight=700)

    temperature, load, breeze = .55, .62, .6
    first = curve(.56, temperature)
    second = mass(first, load)
    third = wind(second, breeze)
    y = lambda level: floor - high * level
    slopes = trace(1, mass, first, load), trace(2, wind, second, breeze)
    track = [(lefts[0] + wide * temperature, floor), (lefts[0] + wide * temperature, y(first))] + slopes[0] + slopes[1] + [(1140, y(third))]
    for x, y_end in (slopes[0][-1], slopes[1][-1]):
        b.line(x, y_end, x, floor, CYAN, 3, '4 9')
    b.poly(track, stroke=CYAN, width=10, closed=False)
    for (x1, y1), (x2, y2), size in ((track[0], (lefts[0] + wide * temperature, y(first) + 110), 34), (track[1], (lefts[1] - 70, y(first)), 34),
                                     (slopes[0][5], slopes[0][8], 34), (slopes[1][5], slopes[1][8], 34), (track[-2], (1168, y(third)), 40)):
        angle = math.atan2(y2 - y1, x2 - x1)
        b.poly([(x2, y2)] + [(x2 - size * math.cos(angle + side), y2 - size * math.sin(angle + side)) for side in (.5, -.5)], CYAN)
    b.text(1112, y(third) - 40, 'Distance', 28, CYAN, weight=700)
    b.callout(600, 682, t('Suivre les guides', 'Follow the guides'), slopes[0][9], CYAN, 32, weight=700)


@diagram('ATPL_032_109')
def pro_032_109(b, t):
    """The stop from 50 ft ends just inside the first 70 % of the runway; both shares are to scale."""
    ground, left, right, high = 360, 190, 1130, 96
    share, touch, stop = left + .7 * (right - left), 486, 782
    path = [(left + (touch - left) * i / 20, ground - high * (1 - i / 20) ** 1.5) for i in range(21)]
    runway_side(b, left, right, ground)
    b.line(left, ground, left, ground - high, INK, 5)
    b.curve(path, BLUE, 6, dash='4 13')
    b.line(touch, ground - 3, stop, ground - 3, GREEN, 6)
    on_wheels(b, left, ground - high, .7, -3)
    on_wheels(b, stop, ground, .7)
    for x, low in ((left, 640), (touch, 470), (stop, 470), (right, 640)):
        b.line(x, ground + 26, x, low, MUTED, 2.5, '4 8')
    b.text(left - 16, ground - 44, '50 ft', 34, INK, 'end', 700)
    b.text(left - 12, ground + 46, t('Seuil', 'Threshold'), 30, INK, 'end', 700)
    b.text(stop, ground - 92, t('Arrêt complet', 'Full stop'), 32, INK, weight=700)
    b.measure(left, 470, touch, 470, t('Segment en vol', 'Airborne segment'), BLUE, 32, 28)
    b.measure(touch, 470, stop, 470, t('Roulement', 'Ground roll'), GREEN, 32, 28)
    b.rect(left, 520, share - left, 56, SKIN, INK, 3)
    b.rect(share, 520, right - share, 56, b.hatch(RED, 6, 18), INK, 3)
    b.text((left + share) / 2, 548, '70 %', 36, DARK, weight=700)
    b.text((share + right) / 2, 490, t('Réserve 30 %', 'Reserve 30 %'), 32, RED, weight=700)
    b.measure(left, 650, right, 650, 'LDA', AMBER, 36, 30)
