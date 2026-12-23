"""Airframe and gear: design philosophies, wing bending, hydraulics and the main landing-gear leg."""
import math

from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, EDGE, GREEN, GROUND, GREY, INK, MUTED, ORANGE, PANEL, PAPER, PURPLE, RED, polar

STEEL = '#9db2c8'
FLUID = '#1f5f9e'


@diagram('ATPL_021_101')
def pro_021_101(b, t):
    """The same load pulls three parts; only the answer to a crack changes."""
    top, bottom, half = 284, 548, 40
    columns = ((210, CYAN, t(('Durée de', 'vie sûre'), ('Safe life',)), t(('Remplacée', 'à échéance'), ('Replaced', 'at the limit'))),
               (600, GREEN, t(('Sécurité', 'intégrée'), ('Fail-safe',)), t(('Un autre', 'chemin'), ('Another', 'load path'))),
               (990, AMBER, t(('Tolérance', 'aux dommages'), ('Damage-tolerant',)), t(('Fissure lente,', 'inspectée'), ('Slow crack,', 'inspected'))))
    for x, colour, name, answer in columns:
        b.rect(x - 180, 130, 360, 566, PANEL, colour, 3, 18)
        b.lines(x, 174, name, 34, colour, weight=700, gap=1.1)
        b.lines(x, 649, answer, 32, INK, weight=600, gap=1.12)
    # The bar stands left of the axis when something is drawn beside it
    for x in (130, 600, 930):
        b.arrow(x, top, x, top - 52, INK, 12, size=30)
        b.arrow(x, bottom, x, bottom + 52, INK, 12, size=30)
        if x != 600:
            b.rect(x - half, top, 2 * half, bottom - top, STEEL, DARK, 2)
        for y in (top, bottom - 34):
            b.rect(x - half - 18, y, 2 * half + 36, 34, GREY, DARK, 2, 6)
    # Safe life: the calendar decides
    x, y = 288, 416
    b.rect(x - 41, y - 36, 82, 76, PAPER, DARK, 2, 8)
    b.path(f'M{x - 41} {y - 14}V{y - 28}Q{x - 41} {y - 36} {x - 33} {y - 36}H{x + 33}Q{x + 41} {y - 36} {x + 41} {y - 28}V{y - 14}Z', CYAN)
    for side in (-20, 20):
        b.line(x + side, y - 44, x + side, y - 28, INK, 6)
    b.line(x - 18, y - 2, x + 18, y + 28, DARK, 7)
    b.line(x + 18, y - 2, x - 18, y + 28, DARK, 7)
    b.curve([(x + dx, y + dy) for dx, dy in (polar(70, a) for a in range(30, 331, 20))], CYAN, 9, 30)
    # Fail-safe: the broken half carries nothing, the other one carries everything
    x, y = 600, (top + bottom) / 2
    b.rect(x + 8, top + 34, half + 4, bottom - top - 68, GREEN, DARK, 2)
    b.arrow(x + 30, y - 8, x + 30, top + 40, DARK, 14, size=34)
    b.arrow(x + 30, y + 8, x + 30, bottom - 40, DARK, 14, size=34)
    left, right = x - half - 12, x - 8
    for end, break_at in ((top + 34, y - 20), (bottom - 34, y + 20)):
        b.poly([(left, end), (left, break_at - 6), (left + 12, break_at + 8), (left + 22, break_at - 8), (left + 33, break_at + 8), (right, break_at - 4), (right, end)], STEEL, RED, 4)
    # Damage-tolerant: the lens doubles the small crack at the edge of the bar
    x, y, r = 970, 416, 74
    b.line(x + 52, y + 52, x + 108, y + 108, AMBER, 22)
    with b.group(clip=b.clip(f'<circle cx="{x}" cy="{y}" r="{r}"/>')):
        b.rect(x - r, y - r, 2 * r, 2 * r, DARK)
        b.rect(x - r, y - r, r + 26, 2 * r, STEEL)
        b.poly([(x + 28, y - 9), (x + 4, y - 3), (x - 14, y - 12), (x - 40, y + 3), (x - 12, y - 1), (x + 5, y + 8), (x + 28, y + 7)], RED, DARK, 2)
    b.circle(x, y, r, 'none', AMBER, 9)


@diagram('ATPL_021_102')
def pro_021_102(b, t):
    """The colour follows the stress: blue squeezed, orange stretched, and the two faces swap on the ground."""
    root, tip = 215, 1140
    squeezed, stretched = (BLUE, t('Compression', 'Compression')), (ORANGE, t('Traction', 'Tension'))
    for name, hull, rise, upper, lower in ((t('En vol', 'In flight'), 290, 125, squeezed, stretched), (t('Au sol', 'On the ground'), 525, -42, stretched, squeezed)):
        flying = rise > 0
        middle = lambda x: hull + 30 - rise * ((x - root) / (tip - root)) ** 2
        depth = lambda x: 46 - 30 * (x - root) / (tip - root)
        face = lambda x, side: middle(x) + side * depth(x)
        cuts = [root - 40 + (tip - root + 40) * i / 30 for i in range(31)]
        if not flying:
            b.rect(30, 688, 1140, 12, GROUND)
            b.line(268, hull + 60, 268, 652, STEEL, 14)
            b.circle(268, 658, 30, DARK, STEEL, 7)
        # Engine under the wing, then the two faces of the wing
        engine = face(622, 1) + 26
        b.circle(622, engine, 38, DARK, STEEL, 9)
        b.circle(622, engine, 9, STEEL)
        for side, colour in ((-1, upper[0]), (1, lower[0])):
            b.poly([(x, face(x, side)) for x in cuts] + [(x, middle(x)) for x in cuts[::-1]], colour, DARK, 3)
        # Fuselage and fin, seen from the front
        b.poly([(143, hull - 60), (147, hull - 130), (157, hull - 130), (161, hull - 60)], STEEL, DARK, 2)
        b.circle(152, hull, 80, '#dfe8f2', DARK, 3)
        b.poly([(104, hull - 18), (116, hull - 44), (149, hull - 48), (149, hull - 18)], '#2b4a6b')
        b.poly([(200, hull - 18), (188, hull - 44), (155, hull - 48), (155, hull - 18)], '#2b4a6b')
        # Stress arrows lie inside each face, along the curve
        for side, (colour, _) in ((-1, upper), (1, lower)):
            along = lambda x: (x, middle(x) + side * depth(x) * .5)
            for outer, inner in ((290, 405), (550, 435)):
                start, end = (outer, inner) if colour == BLUE else (inner, outer)
                b.arrow(*along(start), *along(end), DARK, 9, size=28)
        b.text(420, face(420, -1) - 28, upper[1], 34, '#8db9f7' if flying else ORANGE, weight=700)
        b.text(438, face(438, 1) + 32, lower[1], 34, ORANGE if flying else '#8db9f7', weight=700)
        for x, length in ((745, 88), (900, 76), (1055, 60)):
            near = face(x, 1) + 5
            far = near + length * (1 if flying else .85)
            b.arrow(x, far if flying else near, x, near if flying else far, INK, 10, size=30)
        b.text(620, hull - 118 if flying else hull - 72, name, 40, INK, 'start', 700)
        b.text(*((1055, 350) if flying else (978, 640)), t('Portance', 'Lift') if flying else t('Poids', 'Weight'), 32, INK, weight=600)


@diagram('ATPL_021_103')
def pro_021_103(b, t):
    """Areas 1 to 8: widths 1 to 2.83, strokes 8 to 1, and a force arrow eight times as wide."""
    cm, small = 15, 76
    large = small * math.sqrt(8)
    left, right = 330, 790
    rim, floor, ceiling = 252, 690, 575
    # Lower face of each piston before and after the stroke
    pistons = ((left, small, 285, 285 + 16 * cm, 34, 26), (right, large, 415, 415 - 2 * cm, 48, 26 * math.sqrt(8)))
    a, c, d, e = left - small / 2, left + small / 2, right - large / 2, right + large / 2
    b.poly([(a, pistons[0][3]), (a, floor), (e, floor), (e, pistons[1][3]), (d, pistons[1][3]), (d, ceiling), (c, ceiling), (c, pistons[0][3])], FLUID)
    for wall in ([(a, rim), (a, floor), (e, floor), (e, rim)], [(c, rim), (c, ceiling), (d, ceiling), (d, rim)]):
        b.poly(wall, stroke=STEEL, width=9, closed=False)
    for x, wide, before, after, thick, rod in pistons:
        b.poly([(x - wide / 2 + 6, before), (x - wide / 2 + 6, before - thick), (x + wide / 2 - 6, before - thick), (x + wide / 2 - 6, before)], stroke=MUTED, width=3, dash='9 8')
        b.rect(x - rod / 2, 240, rod, after - thick - 240, STEEL, DARK, 2)
        b.rect(x - wide / 2 + 5, after - thick, wide - 10, thick, INK, DARK, 2)
    # Same length, width in the ratio of the forces
    for x, times, tail, head in ((left, 1, 134, 236), (right, 8, 236, 134)):
        neck = head + (tail - head) * .42
        b.poly([(x - 6 * times, tail), (x - 6 * times, neck), (x - 11 * times, neck), (x, head), (x + 11 * times, neck), (x + 6 * times, neck), (x + 6 * times, tail)], AMBER)
    b.text(left + 34, 176, '100 N', 38, AMBER, 'start', 700)
    b.text(right + 104, 176, '800 N', 38, AMBER, 'start', 700)
    # Both rulers share one scale
    for edge, side, (_, _, before, after, _, _), length in ((a - 16, -1, pistons[0], 16), (e + 16, 1, pistons[1], 2)):
        top = min(before, after)
        b.rect(min(edge, edge + side * 40), top, 40, length * cm, PAPER, DARK, 1.5)
        for i in range(length + 1):
            b.line(edge, top + i * cm, edge + side * (24 if i % 2 == 0 else 14), top + i * cm, DARK, 2.5, cap='butt')
        b.lines(edge + side * 58, top + length * cm / 2, (t('Course', 'Travel'), f'{length} cm'), 34, GREEN, 'end' if side < 0 else 'start', 700, 1.15)
    b.callout(c + 58, pistons[0][3] - 90, '3 cm²', (left + 14, pistons[0][3] - 17), INK, 32, 'start', 700)
    b.text(right, pistons[1][3] - 24, '24 cm²', 34, DARK, weight=700)
    # Pressure pushes alike in every direction
    for x, y in ((left + 20, 632), (right + 24, 632), (right, 480)):
        for turn in range(0, 360, 45):
            (x1, y1), (x2, y2) = polar(12, turn), polar(42, turn)
            b.arrow(x + x1, y + y1, x + x2, y + y2, CYAN, 4, size=13)
    b.lines((left + right) / 2 + 12, 632, t(('Même pression', 'partout'), ('Same pressure', 'everywhere')), 34, INK, weight=700, gap=1.15)


@diagram('ATPL_021_104')
def pro_021_104(b, t):
    """Red pressure runs to the right, blue return comes back below; only the gear and flap branch meets the priority valve."""
    main, low, back = 292, 500, 672
    pump, split, card, out = 372, 742, 914, 1158
    # Suction and return
    b.poly([(268, low), (268, main), (pump, main)], stroke=BLUE, width=12, closed=False)
    b.line(188, low, pump, low, BLUE, 12)
    b.poly([(card + 210, main), (out, main), (out, back), (112, back), (112, 530)], stroke=BLUE, width=12, closed=False)
    b.line(card + 210, low, out, low, BLUE, 12)
    # Pressure
    b.line(pump, main, card - 24, main, RED, 14, cap='butt')
    b.poly([(pump, low), (482, low), (482, main)], stroke=RED, width=14, closed=False)
    b.poly([(split, main), (split, low), (card - 24, low)], stroke=RED, width=14, closed=False)
    b.line(590, main, 590, 240, RED, 14)
    for x, y, turn, colour in ((318, main, 90, BLUE), (318, low, 90, BLUE), (out, 600, 180, BLUE), (640, back, 270, BLUE), (112, 556, 0, BLUE),
                               (482, 380, 0, RED), (680, main, 90, RED), (split, 420, 180, RED), (card - 2, main, 90, RED), (card - 2, low, 90, RED)):
        (dx, dy), (sx, sy) = polar(34, turn), polar(17, turn + 90)
        b.poly([(x, y), (x - dx + sx, y - dy + sy), (x - dx - sx, y - dy - sy)], colour, DARK, 1.5)
    # Reservoir, half full
    b.rect(36, 352, 152, 176, PANEL, STEEL, 6, 16)
    b.path('M39 440H185V512Q185 525 172 525H52Q39 525 39 512Z', BLUE)
    b.text(112, 322, t('Réservoir', 'Reservoir'), 32, INK, weight=700)
    # Pumps: the triangle points the way the fluid leaves
    for y, name in ((main, t('Pompe moteur', 'Engine pump')), (low, t('Pompe de demande', 'Demand pump'))):
        b.circle(pump, y, 42, PANEL, INK, 6)
        b.poly([(pump + 36, y), (pump + 2, y - 22), (pump + 2, y + 22)], RED)
        b.text(pump, y + (-68 if y == main else 72), name, 32, INK, weight=700)
    # Accumulator: gas above the membrane, fluid below
    b.circle(590, 196, 52, '#dfe8f2')
    b.path('M538 196A52 52 0 0 0 642 196Z', RED)
    b.circle(590, 196, 52, 'none', INK, 6)
    b.line(540, 196, 640, 196, DARK, 5)
    b.text(658, 180, t('Accumulateur', 'Accumulator'), 32, INK, 'start', 700)
    b.text(610, main + 40, t('3 000 psi', '3,000 psi'), 36, RED, weight=700)
    # Priority valve, on the branch that can be shed
    x = 822
    b.poly([(x, low - 46), (x + 46, low), (x, low + 46), (x - 46, low)], AMBER, DARK, 3)
    b.lines(x, low + 88, t(('Clapet', 'de priorité'), ('Priority', 'valve')), 32, AMBER, weight=700, gap=1.12)
    for y, name in ((main, t(('Commandes', 'de vol'), ('Flight', 'controls'))), (low, t(('Train,', 'volets'), ('Gear,', 'flaps')))):
        b.rect(card, y - 62, 220, 124, PANEL, INK, 4, 14)
        b.lines(card + 110, y, name, 32, INK, weight=700, gap=1.2)


@diagram('ATPL_021_105')
def pro_021_105(b, t):
    """The same left leg from outboard and from behind: each brace shows its true slope in one view."""
    axle, r, soil = 578, 60, 640
    side, rear = 310, 850
    b.rect(30, soil, 1140, 60, GROUND)

    def rod(x1, y1, x2, y2, colour, width):
        b.line(x1, y1, x2, y2, DARK, width + 6)
        b.line(x1, y1, x2, y2, colour, width)
        for x, y in ((x1, y1), (x2, y2)):
            b.circle(x, y, width * .62, colour, DARK, 3)

    # Structure of the aeroplane
    for left, right in ((70, 560), (660, 1140)):
        b.rect(left, 180, right - left, 24, GREY, EDGE, 2, 4)
    # Side view, nose to the left
    for x in (side - 124, side + 124):
        b.circle(x, axle, r, DARK, STEEL, 5)
        b.circle(x, axle, 25, STEEL, DARK, 3)
    # Seen from behind: the rear pair of wheels hides the front one
    b.line(rear - 80, axle, rear + 80, axle, STEEL, 16)
    for x in (rear - 84, rear + 84):
        b.rect(x - 28, axle - r, 56, 2 * r, DARK, STEEL, 5, 18)
    for x in (side, rear):
        b.rect(x - 17, 420, 34, axle - 420, INK, DARK, 2)
        b.rect(x - 32, 200, 64, 232, STEEL, DARK, 3, 6)
        b.rect(x - 38, 414, 76, 22, STEEL, DARK, 3, 5)
    rod(118, 212, side - 34, 396, RED, 18)
    rod(side - 124, axle, side + 124, axle, BLUE, 24)
    b.rect(rear - 24, axle - 22, 48, 44, BLUE, DARK, 3, 8)
    rod(side + 38, 428, side + 100, 482, PURPLE, 13)
    rod(side + 100, 482, side + 20, 542, PURPLE, 13)
    rod(rear, 430, rear, 542, PURPLE, 13)
    # Hinge of the leg: it folds towards the stay
    b.circle(rear, 222, 11, DARK, INK, 3)
    # Side stay in two pieces, held straight by the lock at its joint
    foot, knee, head = (rear + 34, 408), (rear + 137, 310), (rear + 240, 212)
    rod(*foot, *knee, GREEN, 18)
    rod(*knee, *head, GREEN, 18)
    rod(rear + 36, 280, *knee, AMBER, 11)
    b.circle(*knee, 17, AMBER, DARK, 3)
    # Actuator, on the outboard side: it stands in front of the cylinder in the side view
    for x1, x2 in ((rear - 150, rear - 34), (side, side)):
        rod(x1, 212, x2, 322, CYAN, 12)
        b.line(x1 + .12 * (x2 - x1), 225, x1 + .58 * (x2 - x1), 276, CYAN, 26, cap='butt')
    b.text(side, 152, t('Vue de côté, avant à gauche', 'Side view, nose to the left'), 30, MUTED, weight=600)
    b.text(rear + 50, 152, t('Vue de derrière', 'Rear view'), 30, MUTED, weight=600)
    b.lines(400, 318, t(('Jambe', 'oléopneumatique'), ('Oleo', 'leg')), 30, INK, 'start', 700, 1.15)
    b.line(392, 300, side + 24, 300, INK, 2.5)
    b.circle(side + 24, 300, 5, DARK)
    b.lines(118, 398, t(('Contrefiche', 'de traînée'), ('Drag', 'strut')), 30, RED, weight=700, gap=1.15)
    b.line(140, 362, 190, 306, RED, 2.5)
    b.text(430, 474, t('Compas', 'Torsion links'), 30, PURPLE, 'start', 700)
    b.callout(side, 671, t('Balancier de boggie', 'Bogie beam'), (side, axle + 6), '#9cc4ff', 30, weight=700)
    b.callout(700, 372, t('Vérin', 'Actuator'), (rear - 96, 266), CYAN, 30, weight=700)
    b.callout(1046, 310, t('Verrou', 'Lock'), (rear + 142, 310), AMBER, 30, 'start', 700)
    b.lines(1000, 420, t(('Contrefiche', 'latérale'), ('Side', 'stay')), 30, GREEN, 'start', 700, 1.15)
    b.line(992, 402, rear + 96, 354, GREEN, 2.5)
