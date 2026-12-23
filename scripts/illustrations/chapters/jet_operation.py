"""Jet engine in use: cold-stream reverser, dials of a normal start, limits of a flat-rated engine."""
from . import diagram
from .board import AMBER, BLUE, DARK, GREEN, GREY, INK, MUTED, ORANGE, PANEL, PURPLE, RED, polar, smooth
from .controls_air import PALE, SOFT_BLUE, STEEL

HOLLOW, COLD, HOT = '#0b1a2e', '#1f4f80', '#a8552a'
DEEP_GREEN = '#2f7d50'
SLIDE, DOOR = 85, 80   # travel of the reverser cowl and length of a blocker door, in the units of jet_engine


def jet_engine(b, x, y, scale=1, reverser=None, turbine=PALE):
    """High bypass engine cut along its axis, air from the left; (x, y) is the axis in the plane of the intake lip.

    At scale 1 it is 735 long and 414 high. Stations along the axis: fan 110, compressor 205 to 355, combustion
    chamber 375 to 455, turbine 480 to 580, end of the cold duct 560 (outer wall 146, inner wall 72), hot nozzle 680
    (radius 46). reverser is None for a plain nacelle, or a pair (upper half open, lower half open) for a cold-stream
    reverser. turbine is the colour of the turbine blades.
    Returns place(along, height): canvas point of a station, height counted upwards from the axis.
    """
    core = [(175, 68), (260, 85), (430, 84), (560, 72), (680, 46)]
    with b.group(f'translate({x} {y}) scale({scale})'):
        for side, opened in zip((-1, 1), reverser or (False, False)):
            half = lambda points: [(along, side * height) for along, height in points]
            shift = SLIDE if opened else 0
            # Cold air: it stops at the doors when they are across the duct
            end = [(412, 163), (430, 84)] if opened else [(435, 161), (560, 146), (560, 72), (430, 84)]
            b.poly(half([(4, 0), (4, 170), (25, 160), (100, 165), (325, 163)] + end + [(260, 85), (175, 68), (175, 0)]), COLD)
            # Core: cold up to the chamber, hot behind it
            b.poly(half([(175, 0)] + core[:3] + [(430, 0)]), COLD)
            b.poly(half([(375, 0), (375, 84), (430, 84), (560, 72), (680, 46), (680, 0)]), HOT)
            b.poly(half([(360, 0), (360, 36), (474, 36), (474, 0)]), HOLLOW)
            b.poly(half([(110, 0), (110, 12), (198, 12), (206, 22), (356, 38), (362, 14), (472, 14), (480, 32), (588, 32), (640, 24), (735, 0)]), GREY)
            for i in range(6):
                b.line(210 + 28 * i, side * (24 + 2 * i), 210 + 28 * i, side * (70 - 2 * i), PALE, 7, cap='butt')
            b.rect(380, side * 56 - 13, 74, 26, ORANGE, INK, 2, 13)
            for i in range(4):
                b.line(488 + 29 * i, side * 32, 488 + 29 * i, side * (62 + 2 * i), turbine, 13, cap='butt')
            b.poly(half(core + [(675, 38), (560, 64), (430, 75), (260, 76)]), STEEL, DARK, 2)
            # Fan and nacelle
            b.poly(half([(98, 26), (122, 26), (118, 160), (96, 160)]), PALE, DARK, 2)
            lip = half([(100, 165), (25, 160), (2, 172), (24, 193), (80, 204), (150, 207)])
            rear = [(380, 205), (440, 195), (560, 148), (435, 161)]
            back = [(325, 207), (325, 163)] if reverser else [(325, 207)] + rear
            b.path(f'M{lip[0][0]} {lip[0][1]}' + smooth(lip) + ''.join(f'L{u} {v}' for u, v in half(back)) + 'Z', STEEL, DARK, 2)
            if not reverser:
                continue
            # Moving cowl, hollow at the front: it hides the fixed vanes when it is forward
            with b.group(f'translate({shift} 0)'):
                b.poly(half([(327, 203), (412, 199), (412, 163), (327, 163)]), DEEP_GREEN)
                b.poly(half([(327, 207)] + rear + [(410, 163), (410, 192), (327, 197)]), GREEN, DARK, 2)
            hinge, lean = (327 + shift, side * 163), 13 if opened else 90
            dx, dy = polar(DOOR, lean)
            b.line(*hinge, hinge[0] + dx, hinge[1] + side * dy, PURPLE, 11)
            b.rect(232, side * 185 - 10, 84, 20, AMBER, DARK, 2, 4)
            if opened:
                b.line(316, side * 185, 327 + shift, side * 185, AMBER, 7, cap='butt')
        b.path('M110 -34Q66 -26 58 0Q66 26 110 34Z', GREY, DARK, 2)
    return lambda along, height: (x + scale * along, y - scale * height)


def padlock(b, x, y, size=1):
    """Closed padlock centred on (x, y): 64 × 84 at size 1."""
    with b.group(f'translate({x} {y}) scale({size})'):
        for ink, width in ((DARK, 19), (INK, 11)):
            b.path('M-19 0V-18A19 19 0 0 1 19 -18V0', stroke=ink, width=width, cap='butt')
        b.rect(-32, -6, 64, 48, INK, DARK, 4, 8)
        b.circle(0, 13, 7, DARK)
        b.line(0, 14, 0, 28, DARK, 6)


@diagram('ATPL_021_128')
def pro_021_128(b, t):
    """The same cold air on both sides of the axis: straight out behind, or stopped by the doors and thrown forwards."""
    axis = 415
    place = jet_engine(b, 215, axis, 1, (False, True))
    b.line(30, axis, 268, axis, MUTED, 3, '16 10')
    for side in (1, -1):
        b.arrow(*place(-165, side * 105), *place(72, side * 105), BLUE, 12, size=36)
        b.curve([place(along, side * height) for along, height in ((590, 50), (680, 32), (800, 28))], ORANGE, 14, 38)
    for i, height in enumerate((145, 124, 103)):
        b.curve([place(*p) for p in ((150, height), (330, height), (450, height - 3), (560, 129 - 16 * i), (760, 118 - 20 * i))], BLUE, 8, 28)
        gap = 346 + 24 * i   # each stream passes between two vanes
        b.curve([place(along, -out) for along, out in ((150, height), (gap - 50, height), (gap - 11, height + 6), (gap + 2, 170), (gap + 2, 183), (gap - 9, 197), (gap - 80, 266))], BLUE, 8, 24)
    # Vanes over the air they guide, curved forwards
    for side in (1, -1):
        for i in range(4):
            (x1, y1), (x2, y2), (x3, y3) = (place(334 + 24 * i + dx, side * height) for dx, height in ((0, 167), (6, 184), (-9, 197)))
            b.path(f'M{x1} {y1}Q{x2} {y2} {x3} {y3}', stroke=INK, width=5)

    b.text(30, 160, t('Fermé', 'Stowed'), 40, INK, 'start', 700)
    b.text(30, 670, t('Ouvert', 'Deployed'), 40, INK, 'start', 700)
    b.callout(30, 372, t('Soufflante', 'Fan'), place(106, 60), PALE, 32, 'start', 700)
    b.callout(490, 160, t('Vérin', 'Actuator'), place(275, 185), AMBER, 32, weight=700)
    b.text(1060, 262, t('Flux froid', 'Cold stream'), 34, BLUE, weight=700)
    b.lines(1105, axis, t(('Flux', 'chaud'), ('Hot', 'stream')), 34, ORANGE, weight=700, gap=1.1)
    b.callout(890, 540, t('Portes de blocage', 'Blocker doors'), place(425, -122), PURPLE, 32, 'start', 700)
    b.callout(890, 632, t('Capot coulissant', 'Translating cowl'), place(570, -178), GREEN, 32, 'start', 700)
    b.callout(640, 676, t('Grilles', 'Cascade vanes'), place(399, -197), INK, 32, 'start', 700)


@diagram('ATPL_021_129')
def pro_021_129(b, t):
    """Start in progress: little fuel, EGT up and well below its limit, rotor still under idle speed; arrows show what is rising."""
    y, radius = 344, 150
    angle = lambda share: -130 + 260 * share
    signs = ((205, .14, INK, t('Débit de carburant', 'Fuel flow'), t(('Le carburant', 'arrive-t-il ?'), ('Is fuel', 'arriving?'))),
             (600, .46, ORANGE, 'EGT', t(('La flamme', 'a-t-elle pris ?'), ('Has the', 'flame lit?'))),
             (995, .4, SOFT_BLUE, 'N2', t(('Le rotor', 'accélère-t-il ?'), ('Is the rotor', 'accelerating?'))))
    for x, share, colour, name, question in signs:
        b.circle(x, y, radius, PANEL, STEEL, 7)
        with b.group(f'translate({x} {y})'):
            if name == 'EGT':
                b.arc(120, angle(0), angle(.62), GREEN, 15)
                b.arc(120, angle(.62), angle(.76), AMBER, 15)
                b.line(*polar(98, angle(.76)), *polar(136, angle(.76)), RED, 11, cap='butt')
            else:
                for i in range(11):
                    b.line(*polar(112, angle(i / 10)), *polar(128, angle(i / 10)), MUTED, 5, cap='butt')
            if name != signs[0][3]:
                b.curve([polar(84, angle(share) + a) for a in range(14, 57, 7)], INK, 8, 28)
            b.line(0, 0, *polar(100, angle(share)), colour, 13)
            b.circle(0, 0, 14, INK, DARK, 3)
        b.text(x, 158, name, 36, colour, weight=700)
        b.lines(x, 588, question, 38, INK, weight=700, gap=1.2)
    # What each dial speaks about: a drop, a flame, a bladed wheel
    drop, flame, wheel = ((x, y + 82) for x, *_ in signs)
    b.path(f'M{drop[0]} {drop[1] - 34}C{drop[0] + 10} {drop[1] - 14} {drop[0] + 23} {drop[1] - 4} {drop[0] + 23} {drop[1] + 10}A23 23 0 0 1 {drop[0] - 23} {drop[1] + 10}C{drop[0] - 23} {drop[1] - 4} {drop[0] - 10} {drop[1] - 14} {drop[0]} {drop[1] - 34}Z', INK)
    for size, colour in ((1, ORANGE), (.52, '#ffe9a8')):
        with b.group(f'translate({flame[0]} {flame[1] + 33}) scale({size})'):
            b.path('M2 -68C8 -48 28 -40 26 -18C25 -4 14 0 0 0C-14 0 -26 -6 -26 -21C-26 -34 -16 -38 -14 -50C-6 -46 -4 -42 -3 -38C2 -46 4 -56 2 -68Z', colour)
    b.circle(*wheel, 34, stroke=SOFT_BLUE, width=5)
    for i in range(12):
        with b.group(f'translate({wheel[0]} {wheel[1]}) rotate({30 * i})'):
            b.path('M0 -8Q-1 -20 9 -31', stroke=SOFT_BLUE, width=5)
    b.circle(*wheel, 11, SOFT_BLUE)
    for (left, *_), (right, *_) in zip(signs, signs[1:]):
        b.arrow(left + radius + 18, y, right - radius - 18, y, INK, 16, size=46)


@diagram('ATPL_021_130')
def pro_021_130(b, t):
    """Same engine twice: the padlock holds the thrust on a cold day, the turbine on a hot day, when the thrust is shorter."""
    axis, row, full = 432, 612, 400
    for left, hot, tint, colour, name in ((30, False, BLUE, SOFT_BLUE, t('Temps froid', 'Cold day')), (600, True, ORANGE, ORANGE, t('Temps chaud', 'Hot day'))):
        b.rect(left, 184, 570, 516, tint, opacity=.18)
        # Thermometer: the white mark is the reference temperature
        x, bulb, mark = left + 48, 300, 244
        b.rect(x - 13, 200, 26, 100, PANEL, INK, 4, 13)
        b.circle(x, bulb, 21, colour, INK, 4)
        b.line(x, bulb, x, 219 if hot else 268, colour, 13)
        b.line(x + 17, mark, x + 36, mark, INK, 6, cap='butt')
        b.text(left + 102, 222, name, 38, colour, 'start', 700)

        place = jet_engine(b, left + 72, axis, .6, turbine=RED if hot else PALE)
        tail, tip = left + 450, left + 450 - (.68 if hot else 1) * full
        if hot:
            b.poly([(tip + 4, row - 13), (tail - full + 50, row - 13), (tail - full + 50, row - 32), (tail - full, row), (tail - full + 50, row + 32), (tail - full + 50, row + 13), (tip + 4, row + 13)], stroke=GREEN, width=4, closed=False, dash='10 8')
            padlock(b, *place(532, -82), .9)
            b.callout(left + 552, 290, t('Turbine à sa limite', 'Turbine at its limit'), place(578, 52), RED, 32, 'end', 700)
        b.arrow(tail, row, tip, row, GREEN, 28, size=62)
        if not hot:
            padlock(b, (tail + tip) / 2 + 20, row - 3)
        b.text(left + 285, 672, t('Poussée en baisse', 'Thrust falls') if hot else t('Poussée plafonnée', 'Thrust capped'), 34, GREEN, weight=700)
    b.line(600, 184, 600, 700, INK, 5, '18 10', 'butt')
    b.text(600, 156, t('Température de référence', 'Reference temperature'), 34, INK, weight=700)
