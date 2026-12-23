"""Principles of flight: turns, vortices, stall, flaps, controls, speeds, propeller and climb."""
import math
from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, GREEN, INK, MUTED, ORANGE, PANEL, PURPLE, RED, polar, section

SKIN = '#c9d8e8'


@diagram('PPL_POF_002')
def ppl_pof_002(b, t):
    """The steeper the bank, the longer the lift for the same weight, and the higher the stalling speed."""
    y, weight, straight = 330, 100, 50
    b.line(400, y - weight, 1160, y - weight, MUTED, 3, '10 8')
    b.text(590, y - weight - 30, t('Composante verticale = poids', 'Vertical component = weight'), 27, MUTED, weight=600)
    for x, bank in ((430, 0), (690, 45), (960, 60)):
        n = 1 / math.cos(math.radians(bank))
        b.from_behind(x, y, bank, 105)
        b.arrow(x, y, x, y + weight, INK, 8, size=24)
        b.arrow(x, y, x + weight * n * math.sin(math.radians(bank)), y - weight, CYAN, 8, size=24)
        b.circle(x, y, 7, DARK, INK, 2.5)
        b.tag(x, 486, f'{bank}°', AMBER, 32)
        factor = f'{n:.2f}'.rstrip('0').rstrip('.')
        b.text(x, 546, factor.replace('.', t(',', '.')), 38, CYAN, weight=700)
        b.text(x, 606, f'{straight * math.sqrt(n):.0f} kt', 40, RED, weight=700)
    b.callout(180, 262, t('Portance', 'Lift'), (430, 272), CYAN, 30, weight=700)
    b.callout(180, 402, t('Poids', 'Weight'), (430, 392), INK, 30, weight=700)
    for row, french, english, colour in ((486, 'Inclinaison', 'Bank angle', AMBER), (546, 'Facteur de charge n', 'Load factor n', CYAN), (606, 'Décrochage à', 'Stalls at', RED)):
        b.text(36, row, t(french, english), 28, colour, 'start', 600)
    b.rect(250, 640, 700, 54, PANEL, RED, 2.5, 16)
    b.text(600, 668, t('Vitesse de décrochage × √n', 'Stalling speed × √n'), 32, RED, weight=700)


@diagram('PPL_POF_005')
def ppl_pof_005(b, t):
    """Air flowing round the tips rolls up into two vortices: it sinks between them and rises outside."""
    wing = 392
    b.rect(384, wing - 60, 432, 48, BLUE, radius=24, opacity=.45)
    b.rect(384, wing + 16, 432, 50, ORANGE, radius=24, opacity=.45)
    b.poly([(592, 230), (608, 230), (612, 345), (588, 345)], INK)
    b.poly([(496, 316), (704, 316), (698, 326), (502, 326)], '#9db2c8')
    b.circle(600, 368, 48, '#dfe8f2', DARK, 3)
    b.poly([(285, wing - 7), (915, wing - 7), (915, wing + 1), (600, wing + 13), (285, wing + 1)], INK, DARK, 2)
    for side, clockwise in ((-1, True), (1, False)):
        tip = 600 + side * 315
        b.swirl(tip, wing - 4, 84, 2.2, -side * 50, clockwise, CYAN, 6, 26)
        b.lines(tip + side * 12, wing + 146, t(('Tourbillon', 'marginal'), ('Wing-tip', 'vortex')), 30, CYAN, weight=700, gap=1.15)
        b.arrow(tip + side * 160, wing + 62, tip + side * 160, wing - 62, PURPLE, 8, size=24)
        b.text(tip + side * 160, wing - 88, t('Air montant', 'Upwash'), 28, PURPLE, weight=700)
    b.text(420, wing - 108, t('Pression plus faible', 'Lower pressure'), 28, '#9cc3ff', weight=700)
    b.text(600, wing + 42, t('Pression plus forte', 'Higher pressure'), 28, INK, weight=700)
    for x in (400, 480, 720, 800):
        b.arrow(x, wing + 82, x, wing + 172, GREEN, 8, size=24)
    b.text(600, wing + 128, t('Déflexion', 'Downwash'), 32, GREEN, weight=700)
    b.rect(170, 616, 860, 62, PANEL, AMBER, 2.5, 16)
    b.text(600, 647, t('Incidence effective plus faible → traînée induite', 'Lower effective angle of attack → induced drag'), 30, AMBER, weight=700)


@diagram('PPL_POF_006')
def ppl_pof_006(b, t):
    """The separation point moves from the trailing edge to the nose as the angle of attack grows."""
    chord, left, points = 350, 40, []
    rows = ((204, 5, .97, ('Écoulement collé', 'Cz augmente'), ('Attached flow', 'CL increasing'), GREEN),
            (366, 12, .72, ('Arrière décollé', 'Cz proche du maximum'), ('Rear part separated', 'CL close to maximum'), AMBER),
            (548, 18, .05, ('Décrochage', 'Cz chute, Cx augmente'), ('Stall', 'CL drops, CD increases'), RED))
    for y, angle, leaves, french, english, colour in rows:
        place = b.aerofoil(250, y, chord, angle, SKIN)
        above = lambda along, gap: place(along, section(along)[1] + gap)
        stop = above(leaves, .004)
        points.append(stop)
        for gap in (.045, .13):
            start = above(.02, gap + .02)
            line = [(left, start[1] + 16), (left + 60, start[1] + 12), start]
            line += [above(s, gap) for s in (.12, .25, .4, .55, .72, .86, .97) if s <= leaves + .01]
            x, up = line[-1]
            if angle == 18:
                line = line[:3] + [(x + 80, up - 26), (x + 200, up - 34), (x + 340, up - 16), (x + 500, up + 12)]
            elif angle == 12:
                line += [(x + 70, up + 6), (x + 170, up + 22), (x + 250, up + 36)]
            else:
                line += [(x + 90, up + 16), (x + 150, up + 22)]
            b.curve(line, CYAN, 4.5, 18)
        if angle == 12:
            for along, r in ((.84, 13), (.99, 17)):
                b.swirl(*above(along, .035), r, 1.4, 40, True, ORANGE, 3.5, 11)
        if angle == 18:
            for along, up, r in ((.27, .07, 17), (.5, .11, 25), (.78, .16, 33), (1.08, .19, 36)):
                b.swirl(*place(along, section(min(along, 1))[1] + up), r, 1.6, 40, True, ORANGE, 4, 14)
        b.tag(745, y - 20, f'{angle}°', AMBER, 32)
        b.text(800, y - 20, t(french, english)[0], 32, colour, 'start', 700)
        b.text(800, y + 24, t(french, english)[1], 27, INK, 'start')
    b.curve(points, RED, 4, 20, '4 9')
    for stop in points:
        b.circle(*stop, 10, RED, INK, 2.5)
    b.callout(628, 276, t('Point de décollement', 'Separation point'), points[0], RED, 27)
    b.text(640, 640, t('Sillage décollé', 'Separated wake'), 28, ORANGE, weight=700)


@diagram('PPL_POF_007')
def ppl_pof_007(b, t):
    """Four ways of extending the rear of the same section."""
    nose, chord, cut = 130, 310, .70

    def part(y, start, end):
        cuts = [start + (end - start) * i / 24 for i in range(25)]
        return [(nose + s * chord, y - section(s)[1] * chord) for s in cuts] + [(nose + s * chord, y - section(s)[0] * chord) for s in cuts[::-1]]

    rows = ((200, ('Volet de courbure', 'l’arrière pivote'), ('Plain flap', 'rear part hinges down'), 110),
            (330, ('Volet d’intrados', 'plaque sous l’aile'), ('Split flap', 'plate under the wing'), 130),
            (465, ('Volet à fente', 'l’air passe par la fente'), ('Slotted flap', 'air through the slot'), 185),
            (600, ('Volet Fowler', 'recule et s’abaisse'), ('Fowler flap', 'moves back and down'), 245))
    b.text(1015, 148, t('Gain de Cz max', 'Gain in maximum CL'), 27, CYAN, weight=700)
    for n, (y, french, english, gain) in enumerate(rows, 1):
        for dy in (-14, 14):
            b.arrow(36, y + dy, 108, y + dy, BLUE, 4, size=15)
        hinge = nose + cut * chord, y - sum(section(cut)) / 2 * chord
        b.poly(part(y, 0, 1 if n == 2 else cut), SKIN, INK, 2.5)
        if n != 2:
            b.poly(part(y, cut, 1), 'none', MUTED, 2.5, dash='7 6')
        if n == 1:
            thick = (section(cut)[1] - section(cut)[0]) / 2 * chord
            with b.group(f'rotate(38 {hinge[0]:.1f} {hinge[1]:.1f})'):
                b.poly(part(y, cut, 1), AMBER, INK, 2.5)
            b.circle(*hinge, thick, AMBER)
        if n == 2:
            foot = nose + cut * chord, y - section(cut)[0] * chord
            b.line(*foot, foot[0] + 68, foot[1] + 62, AMBER, 11)
        if n == 3:
            b.aerofoil(hinge[0] + 34, hinge[1] + 16, 104, 36, AMBER, .05, .2)
            b.curve([(nose + .52 * chord, y + 40), (nose + .66 * chord, y + 30), (hinge[0] + 9, y + 8), (hinge[0] + 36, y - 17), (hinge[0] + 84, y + 8), (hinge[0] + 118, y + 44)], CYAN, 5, 18)
        if n == 4:
            b.line(nose + cut * chord, y - section(cut)[1] * chord, nose + chord, y - 2, INK, 5)
            b.aerofoil(nose + chord + 22, y + 9, 116, 28, AMBER, .05, .2)
            b.measure(nose + cut * chord, y + 58, nose + chord + 110, y + 58, t('surface +', 'area +'), GREEN, 26, -26)
        b.marker(598, y - 14, str(n))
        b.text(632, y - 16, t(french, english)[0], 30, AMBER, 'start', 700)
        b.text(632, y + 22, t(french, english)[1], 25, INK, 'start')
        b.rect(912, y - 24, gain, 40, CYAN, radius=6)


@diagram('PPL_POF_008')
def ppl_pof_008(b, t):
    """Rolling left: the rising right wing has more induced drag and swings the nose right."""
    x, y, scale = 600, 392, 2.3
    at = lambda u, v: (x + scale * u, y + scale * v)
    b.aeroplane(x, y, scale, color=SKIN)
    for side in (-1, 1):
        b.poly([at(side * 84, 30), at(side * 48, 23), at(side * 48, 13), at(side * 84, 20)], AMBER, DARK, 2)
    b.arrow(*at(-60, 28), at(-60, 28)[0], at(-60, 28)[1] + 52, RED, 7, size=20)
    b.arrow(*at(60, 28), at(60, 28)[0], at(60, 28)[1] + 132, RED, 15, size=38)
    b.lines(205, 400, t(('Aileron levé',), ('Aileron up',)), 31, AMBER, weight=700)
    b.text(205, 442, t('L’aile descend', 'Wing goes down'), 28)
    b.lines(995, 400, t(('Aileron baissé',), ('Aileron down',)), 31, AMBER, weight=700)
    b.text(995, 442, t('L’aile monte', 'Wing rises'), 28)
    b.text(775, 566, t('Traînée induite +', 'Induced drag +'), 30, RED, 'start', 700)
    b.curve([(520, 190), (575, 168), (640, 168), (700, 192), (738, 232)], ORANGE, 9, 30)
    b.text(770, 178, t('Lacet inverse', 'Adverse yaw'), 32, ORANGE, 'start', 700)
    b.curve([(470, 330), (440, 262), (380, 214), (300, 192)], GREEN, 6, 24, '14 9')
    b.text(200, 160, t('Virage voulu', 'Intended turn'), 30, GREEN, weight=700)
    b.rect(250, 636, 200, 44, INK, radius=22)
    for mark in (328, 372):
        b.line(mark, 638, mark, 678, DARK, 4)
    b.circle(300, 658, 17, DARK)
    for left, colour in ((498, GREEN), (548, 'none')):
        b.rect(left, 632, 38, 52, colour, GREEN if colour == GREEN else MUTED, 3, 8)
    b.text(614, 658, t('Remède : pied gauche', 'Remedy: left rudder'), 31, GREEN, 'start', 700)


@diagram('PPL_POF_009')
def ppl_pof_009(b, t):
    """Each marked speed and what happens beyond it."""
    x = lambda knots: 90 + (knots - 40) * 1050 / 130
    top, low = 372, 428
    b.rect(x(40), top, x(170) - x(40), low - top, '#26384d', radius=6)
    b.rect(x(44), top - 26, x(90) - x(44), 20, INK, radius=4)
    b.rect(x(50), top, x(125) - x(50), low - top, GREEN)
    b.rect(x(125), top, x(160) - x(125), low - top, AMBER)
    b.text(x(142.5), (top + low) / 2, t('Air calme', 'Calm air'), 30, DARK, weight=700)
    for knots in range(40, 171, 20):
        b.line(x(knots), low, x(knots), low + 10, MUTED, 3)
        b.text(x(knots), low + 28, knots, 24, MUTED)
    marks = ((44, 'VS0', 214, 0, INK), (50, 'VS1', 268, 22, GREEN), (90, 'VFE', 268, -20, INK), (97, 'VA', 214, 0, PURPLE), (125, 'VNO', 268, 0, AMBER), (160, 'VNE', 268, 0, RED))
    for knots, name, y, shift, colour in marks:
        b.line(x(knots), y + 24, x(knots), top - 26 if knots in (44, 90) else low, colour, 11 if name == 'VNE' else 4, '10 8' if name == 'VA' else None)
        b.text(x(knots) + shift, y, f'{name} {knots}', 31, colour, weight=700)
    dangers = ((47, -1, 500, ('Décrochage',), ('Stall',), INK), (90, 1, 500, ('Volets', 'déformés'), ('Flap', 'damage'), INK), (125, 1, 500, ('Rafales',), ('Gusts',), AMBER),
               (160, 1, 500, ('Flutter,', 'rupture'), ('Flutter,', 'break-up'), RED))
    for knots, side, y, french, english, colour in dangers:
        b.arrow(x(knots) - side * 26, y, x(knots) + side * 34, y, colour, 7, size=20)
        b.lines(x(knots) - (22 if knots == 90 else 0), y + 42 + 17 * (len(french) - 1), t(french, english), 29, colour, weight=700, gap=1.15)
    b.line(x(97), low + 48, x(97), 596, PURPLE, 4, '10 8')
    b.text(x(97) + 14, 622, t('Braquage complet des gouvernes', 'Full control deflection'), 29, PURPLE, weight=700)
    b.text(x(97) + 14, 660, t('limite qui varie avec la masse', 'limit that varies with mass'), 25, MUTED)


@diagram('PPL_POF_010')
def ppl_pof_010(b, t):
    """Torque, slipstream and descending blade all swing a right-turning propeller aeroplane to the left."""
    x, y, r = 600, 372, 172
    b.circle(x, y, r, CYAN, opacity=.13)
    b.path(f'M{x} {y - r}A{r} {r} 0 0 1 {x} {y + r}Z', GREEN, opacity=.38)
    b.circle(x, y, r, 'none', MUTED, 3)
    with b.group(f'rotate(-9 {x} {y})'):
        b.poly([(x - 340, y + 24), (x + 340, y + 24), (x + 340, y + 33), (x, y + 48), (x - 340, y + 33)], INK, DARK, 2)
        b.poly([(x - 118, y - 42), (x + 118, y - 42), (x + 112, y - 32), (x - 112, y - 32)], '#9db2c8')
        b.circle(x, y, 54, '#dfe8f2', DARK, 3)
        b.poly([(x - 8, y - 158), (x + 8, y - 158), (x + 12, y - 46), (x - 12, y - 46)], INK, DARK, 2)
    sweep = lambda radius, start, end: [(x + dx, y + dy) for dx, dy in (polar(radius, start + (end - start) * i / 12) for i in range(13))]
    b.curve(sweep(r + 24, -42, 48), BLUE, 9, 32)
    b.text(x, 146, t('L’hélice tourne à droite', 'Propeller turns right'), 31, '#9cc3ff', weight=700)
    b.curve(sweep(104, -150, -22), CYAN, 13, 34)
    b.marker(72, 246, '2', CYAN)
    b.lines(106, 262, t(('Souffle sur la face', 'gauche de la dérive'), ('Slipstream on the left', 'side of the fin')), 28, CYAN, 'start', 600, 1.2)
    b.arrow(276, 470, 276, 556, RED, 12, size=32)
    b.marker(72, 596, '1', RED)
    b.text(106, 596, t('Couple : roulis à gauche', 'Torque: roll to the left'), 28, RED, 'start', 600)
    b.curve(sweep(r - 34, 62, 118), GREEN, 12, 32)
    b.marker(828, 214, '3', GREEN)
    b.lines(862, 230, t(('Pale descendante :', 'traction plus forte'), ('Descending blade:', 'more thrust')), 28, GREEN, 'start', 600, 1.2)
    b.arrow(560, 658, 384, 658, AMBER, 15, size=40)
    b.text(366, 658, t('Nez à gauche', 'Nose left'), 33, AMBER, 'end', 700)
    for left, colour in ((676, 'none'), (726, GREEN)):
        b.rect(left, 632, 38, 52, colour, GREEN if colour == GREEN else MUTED, 3, 8)
    b.text(790, 658, t('Remède : pied droit', 'Remedy: right rudder'), 31, GREEN, 'start', 700)


@diagram('PPL_POF_011')
def ppl_pof_011(b, t):
    """Forces in a steady climb; drawn at 20° so that the component of weight can be seen."""
    x, y, slope, weight, drag = 590, 392, math.radians(20), 262, 112
    along = lambda length: (x + length * math.cos(slope), y - length * math.sin(slope))
    share, lift = weight * math.sin(slope), weight * math.cos(slope)
    b.line(*along(-520), *along(560), MUTED, 3, '12 9')
    b.line(*along(-520), along(-520)[0] + 250, along(-520)[1], MUTED, 3)
    corner = along(-520)
    b.path(f'M{corner[0] + 170:.1f} {corner[1]:.1f}A170 170 0 0 0 {corner[0] + 170 * math.cos(slope):.1f} {corner[1] - 170 * math.sin(slope):.1f}', stroke=AMBER, width=4)
    b.text(corner[0] + 10, corner[1] + 36, t('Pente 10 % ≈ 6° (angle exagéré)', 'Gradient 10% ≈ 6° (exaggerated)'), 26, AMBER, 'start', 600)
    b.side_aeroplane(x, y, 1.5, 20, '#8ea3b8')
    b.arrow(x, y, x, y + weight, INK, 10, size=28)
    b.arrow(x, y, x - lift * math.sin(slope), y - lift * math.cos(slope), CYAN, 10, size=28)
    b.arrow(x, y, *along(drag + share), GREEN, 10, size=28)
    b.arrow(x, y, *along(-drag), RED, 10, size=28)
    b.line(*along(-drag), *along(-drag - share + 20), ORANGE, 8, '14 8', cap='butt')
    b.arrow(*along(-drag - share + 22), *along(-drag - share), ORANGE, 8, size=26)
    b.circle(x, y, 9, DARK, INK, 3)
    b.text(x + 20, y + weight - 18, t('Poids 8 000 N', 'Weight 8,000 N'), 30, INK, 'start', 700)
    b.text(x - lift * math.sin(slope) + 26, 162, t('Portance 7 960 N', 'Lift 7,960 N'), 30, CYAN, 'start', 700)
    b.text(along(drag + share)[0] + 26, along(drag + share)[1] + 40, t('Traction 1 900 N', 'Thrust 1,900 N'), 30, GREEN, 'start', 700)
    b.callout(262, 300, t('Traînée 1 100 N', 'Drag 1,100 N'), along(-drag + 22), RED, 30, weight=700)
    b.callout(232, 372, t('Part du poids 800 N', 'Share of weight 800 N'), along(-drag - share / 2), ORANGE, 28, weight=700)
    for place, value, colour in ((830, t('1 900', '1,900'), GREEN), (902, '=', INK), (975, t('1 100', '1,100'), RED), (1048, '+', INK), (1103, '800', ORANGE)):
        b.text(place, 566, value, 38, colour, weight=700)
