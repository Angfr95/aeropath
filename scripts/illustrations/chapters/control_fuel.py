"""Air traffic control and fuel planning: wake, separation, holding, radar identification, radio failure, fuel and flight plan."""
import math

from figures.weather import barb

from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, EDGE, GREEN, GREY, GROUND, INK, MUTED, ORANGE, PANEL, PURPLE, RED, SKY, polar
from .clouds_airspace import calendar, clock
from .radar_planning import airliner

SCREEN, METAL, PINK, PLAN = '#0b1016', '#9db2c8', '#ff9aa6', '#8293a8'


def pencil(b, x, y, length, turn=45, color=AMBER):
    """Pencil centred on (x, y), its point downwards when turn is zero."""
    half, wide = length / 2, length * .13
    with b.group(f'translate({x:.1f} {y:.1f}) rotate({turn})'):
        b.rect(-wide, -half, 2 * wide, length * .14, PINK, DARK, 1.5, 3)
        b.rect(-wide, -.36 * length, 2 * wide, length * .62, color, DARK, 1.5)
        b.poly([(-wide, .26 * length), (wide, .26 * length), (0, half)], INK, DARK, 1.5)
        b.poly([(-wide * .4, .4 * length), (wide * .4, .4 * length), (0, half)], DARK)


@diagram('ATPL_010_117')
def pro_010_117(b, t):
    """The wake hangs below the heavy's path: an early lift-off stays above it, a late one goes through it."""
    ground, rotation, middle = 610, 687, 530
    heavy = lambda x: ground - .42 * (x - rotation)
    light = lambda x, lift: ground - .53 * (x - lift)

    b.rect(30, ground + 14, 1140, 18, GROUND)
    b.rect(60, ground + 8, 940, 12, INK, radius=2)
    b.line(rotation, ground, 1010, heavy(1010), MUTED, 4, '14 10')
    for x, radius in ((752, 17), (818, 25), (892, 29), (968, 31)):
        b.swirl(x, heavy(x) + radius + 10, radius, 2, 90, True, METAL, 4, 0)
    airliner(b, 1076, heavy(1076), .72, math.degrees(math.atan(.42)))

    for start, lift, end, color in ((60, 330, 1000, GREEN), (middle, 800, 1000, ORANGE)):
        b.line(start + 76, ground, lift, ground, color, 6)
        b.arrow(lift, ground, end, light(end, lift), color, 6, size=26)
        b.side_aeroplane(start + 62, ground - 23, .62, 0, color)
    for x, color in ((62, GREEN), (middle, ORANGE), (rotation, INK)):
        b.line(x, ground + 8, x, ground + 44, color, 4)

    b.text(62, 676, t('Début de piste', 'Beginning of runway'), 28, GREEN, 'start', 700)
    b.text(622, 676, t('Point intermédiaire', 'Intermediate point'), 28, ORANGE, 'end', 700)
    b.text(rotation - 20, 676, 'Rotation', 28, INK, 'start', 700)
    b.text(620, 330, t('Trajectoire dégagée', 'Clear path'), 32, GREEN, weight=700)
    b.text(1062, 376, t('Gros-porteur', 'Heavy'), 30, INK, weight=700)
    b.callout(800, 470, t('Sillage', 'Wake'), (814, heavy(818) + 26), METAL, 30)
    b.lines(1024, 556, t(('Traverse', 'le sillage'), ('Crosses', 'the wake')), 30, ORANGE, 'start', 700, 1.2)


@diagram('ATPL_010_118')
def pro_010_118(b, t):
    """One panel per kind of separation; the orange gap is what control protects."""
    for left, name, how in ((30, t('Verticale', 'Vertical'), t('Niveaux différents', 'Different levels')),
                            (415, t('Latérale', 'Lateral'), t('Routes différentes', 'Different tracks')),
                            (800, t('Longitudinale', 'Longitudinal'), t('Intervalle', 'Interval'))):
        b.rect(left, 136, 370, 450, PANEL, EDGE, 2, 16)
        b.text(left + 185, 176, name, 36, INK, weight=700)
        b.text(left + 185, 548, how, 32, ORANGE, weight=700)

    for y in (268, 450):
        b.line(56, y, 374, y, BLUE, 3, '10 10')
        airliner(b, 215, y, .82)
    for end in (308, 408):
        b.arrow(215, 358, 215, end, ORANGE, 7, size=24)

    beacon, reach, half = (600, 486), 236, 24
    for side in (-half, half):
        dx, dy = polar(reach, side)
        b.line(*beacon, beacon[0] + dx * 1.27, beacon[1] + dy * 1.27, BLUE, 4)
        b.aeroplane(beacon[0] + dx, beacon[1] + dy, .5, side, INK)
    b.path(f'M{beacon[0] + polar(130, -half)[0]:.1f} {beacon[1] + polar(130, -half)[1]:.1f}A130 130 0 0 1 {beacon[0] + polar(130, half)[0]:.1f} {beacon[1] + polar(130, half)[1]:.1f}', stroke=ORANGE, width=7)
    b.poly([(beacon[0] + dx, beacon[1] + dy) for dx, dy in (polar(20, a) for a in range(30, 390, 60))], BLUE, INK, 3)
    b.circle(*beacon, 4, INK)

    b.line(820, 390, 1150, 390, BLUE, 4)
    for x in (870, 1096):
        b.aeroplane(x, 390, .5, 90, INK)
    for end in (924, 1048):
        b.arrow(986, 390, end, 390, ORANGE, 7, size=24)
    clock(b, 986, 296, 44, ORANGE)

    b.path('M415 604V620H1170V604M792 620V636', stroke=INK, width=4)
    b.text(792, 662, t('Horizontale', 'Horizontal'), 34, INK, weight=700)
    b.text(215, 662, t('Pas à l’échelle', 'Not to scale'), 24, MUTED)


@diagram('ATPL_010_119')
def pro_010_119(b, t):
    """Right-hand holds 1,000 ft apart: the lowest aeroplane leaves, the two others step down."""
    left, fix, depth, levels = 300, 540, 28, (236, 368, 500)
    b.rect(30, 650, 1140, 40, GROUND, radius=8)
    b.line(fix, levels[0] - depth, fix, 622, MUTED, 3, '4 10')
    for y, at in zip(levels, (356, 440, 380)):
        b.path(f'M{left} {y - depth}H{fix}A50 {depth} 0 0 1 {fix} {y + depth}H{left}A50 {depth} 0 0 1 {left} {y - depth}Z', stroke=BLUE, width=5)
        b.poly([(400, y + depth), (424, y + depth - 12), (424, y + depth + 12)], BLUE)
        airliner(b, at, y - depth - 6, .5)
        b.line(74, y, 110, y, INK, 5)
    for top in levels[:2]:
        b.curve([(598, top + 4), (632, top + 34), (640, top + 66), (630, top + 100), (600, top + 126)], METAL, 6, 24)
        for end in (top + 6, top + 126):
            b.arrow(92, top + 66, 92, end, AMBER, 4, size=16)
        b.text(114, top + 66, t('1 000 ft', '1,000 ft'), 28, AMBER, 'start', 700)
    b.curve([(594, 502), (680, 524), (780, 566), (880, 612), (962, 644)], ORANGE, 8, 30)
    b.rect(950, 644, 200, 12, INK, radius=2)
    b.poly([(fix, 622), (fix + 20, 654), (fix - 20, 654)], CYAN, DARK, 2)

    b.text(420, 156, t('Pile d’attente', 'Holding stack'), 34, INK, weight=700)
    b.text(666, 304, t('Descend d’un niveau', 'Descends one level'), 32, METAL, 'start', 700)
    b.text(740, 506, t('Départ vers l’approche', 'Leaving for approach'), 32, ORANGE, 'start', 700)
    b.text(504, 606, t('Repère d’attente', 'Holding fix'), 30, CYAN, 'end', 700)
    b.text(1060, 612, t('Piste', 'Runway'), 30, INK, weight=700)


@diagram('ATPL_010_120')
def pro_010_120(b, t):
    """Three echoes betray who they are: beside the runway, over the reported point, in the requested turn."""
    x, y, radius = 600, 415, 278
    b.circle(x, y, radius, SCREEN, METAL, 6)
    for ring in (1, 2):
        b.circle(x, y, radius * ring / 3, stroke='#2b5a4a', width=2)
    b.line(x - radius, y, x + radius, y, '#2b5a4a', 2)
    b.line(x, y - radius, x, y + radius, '#2b5a4a', 2)

    def echo(at, color=GREEN):
        b.circle(*at, 11, color)

    # Nine miles to the rim: a runway of 1.7 NM, and an echo half a mile past its end.
    runway = [(462 + dx, 556 + dy) for dx, dy in (polar(along * radius / 9, 45) for along in (0, 1.7, 2.3))]
    b.line(*runway[0], *runway[1], INK, 9, cap='butt')
    echo(runway[2])

    b.poly([(570 + dx, 254 + dy) for dx, dy in (polar(32, a) for a in (0, 120, 240))], stroke=INK, width=4)
    echo((570, 254))
    b.text(612, 258, 'MORAN', 26, INK, 'start', 700)

    trail, at = [], (690, 540)
    for heading in (10, 10, 10, 10, 35, 60, 80, 80, 80):
        trail.append(at)
        dx, dy = polar(23, heading)
        at = at[0] + dx, at[1] + dy
    for i, dot in enumerate(trail):
        b.circle(*dot, 5, GREEN, opacity=.35 + .06 * i)
    echo(at)
    for stray in ((540, 392), (642, 356)):
        echo(stray, METAL)

    b.text(40, 166, t('Radar primaire', 'Primary radar'), 32, MUTED, 'start', 700)
    b.rect(48, 246, 232, 104, PANEL, GREEN, 4, 20)
    b.poly([(276, 282), (276, 314), (546, 262)], GREEN)
    b.lines(164, 298, t(('Position', 'annoncée'), ('Reported', 'position')), 32, GREEN, weight=700, gap=1.2)
    b.lines(48, 560, t(('Décollage', 'récent'), ('Recent', 'take-off')), 32, GREEN, 'start', 700, 1.2)
    b.line(216, 560, runway[2][0] - 18, runway[2][1] + 6, GREEN, 3)
    b.callout(200, 668, t('Piste', 'Runway'), (runway[0][0] + 8, runway[0][1] - 2), INK, 30)
    b.lines(930, 400, t(('Virage', 'demandé'), ('Requested', 'turn')), 32, GREEN, 'start', 700, 1.2)
    b.line(920, 404, at[0] + 18, at[1], GREEN, 3)
    b.lines(930, 210, t(('Écho non', 'identifié'), ('Unidentified', 'echo')), 32, METAL, 'start', 700, 1.2)
    b.line(920, 222, 656, 350, METAL, 3)


@diagram('ATPL_010_121')
def pro_010_121(b, t):
    """The voice goes up, no voice comes back, but an action seen on the radar does."""
    b.rect(30, 690, 1140, 12, GROUND)
    b.tower(124)
    airliner(b, 972, 206, 1.05)
    path = lambda x, shift=0: 262 - .1 * (x - 200) + shift
    b.arrow(204, path(204), 816, path(816), CYAN, 10, size=34)
    b.arrow(816, path(816, 64), 214, path(214, 64), RED, 6, size=28)
    for side in (-1, 1):
        b.line(510 - 24, path(510, 64) - 24 * side, 510 + 24, path(510, 64) + 24 * side, RED, 10)

    b.rect(452, 414, 716, 252, 'none', GREEN, 4, 18)
    b.arrow(972, 256, 972, 412, GREEN, 6, size=24)
    b.arrow(450, 540, 206, 540, GREEN, 10, size=34)
    for left, name in ((468, t('Virage', 'Turn')), (703, t('Signal IDENT', 'IDENT signal')), (938, t('Nouveau code', 'New code'))):
        b.rect(left, 430, 214, 162, PANEL, EDGE, 2, 12)
        b.text(left + 107, 628, name, 30, INK, weight=700)
    b.aeroplane(530, 536, .42, 0, INK)
    b.curve([(530, 494), (534, 472), (552, 456), (582, 452), (606, 466), (618, 492), (620, 530)], GREEN, 7, 24)
    b.circle(810, 511, 72, SCREEN, METAL, 4)
    b.circle(770, 536, 8, GREEN)
    b.line(776, 530, 790, 518, GREEN, 3)
    b.rect(790, 490, 62, 28, SCREEN, GREEN, 3, 4)
    b.line(800, 504, 842, 504, GREEN, 5)
    b.add(f'<ellipse cx="821" cy="504" rx="46" ry="29" fill="none" stroke="{AMBER}" stroke-width="5"/>')
    b.rect(954, 468, 182, 86, '#26313f', METAL, 3, 8)
    b.rect(968, 482, 154, 58, SCREEN, radius=4)
    b.text(1045, 511, '2 6 1 4', 40, AMBER, weight=700)

    b.text(510, 188, t('Voix du contrôle', 'Control voice'), 32, CYAN, weight=700)
    b.text(510, 352, t('Émetteur en panne', 'Transmitter failed'), 32, RED, weight=700)
    b.lines(328, 480, t(('Réponse', 'visible'), ('Visible', 'reply')), 32, GREEN, weight=700, gap=1.15)


@diagram('ATPL_033_108')
def pro_033_108(b, t):
    """Both distances to one scale: the headwind adds the amber part to the way through the air."""
    start, mile = 80, 1000 / 1080
    town, end = start + 900 * mile, start + 1000
    air, soil = 222, 540
    b.rect(30, 134, 1140, 124, SKY, radius=14)
    b.line(start, air, end, air, CYAN, 12, cap='butt')
    b.line(town, air, end, air, AMBER, 12, cap='butt')
    b.rect(30, soil, 1140, 66, GROUND, radius=14)
    b.line(start, soil, town, soil, GREEN, 12, cap='butt')
    for x, name in ((start, 'A'), (town, 'B')):
        b.line(x, air, x, soil, MUTED, 3, '4 10')
        b.circle(x, soil, 13, INK, DARK, 3)
        b.text(x, soil + 40, name, 34, INK, weight=700)
    for x in (start, end):
        b.line(x, air - 20, x, air + 20, INK, 5)

    airliner(b, 250, 350, 1.05)
    for y, tail in ((322, 860), (350, 884), (378, 860)):
        b.arrow(tail, y, tail - 260, y, AMBER, 6, size=24)
    clock(b, 1030, 338, 44, METAL)

    b.text(start + 20, 172, t('1 080 NAM : distance air', '1,080 NAM: air distance'), 34, CYAN, 'start', 700)
    b.text(250, 426, 'TAS 420 kt', 32, CYAN, weight=700)
    b.text(740, 426, t('Vent de face 70 kt', 'Headwind 70 kt'), 32, AMBER, weight=700)
    b.text(1036, 426, t('Même durée', 'Same time'), 32, METAL, weight=700)
    b.text(start + 20, 498, t('900 NGM : distance sol', '900 NGM: ground distance'), 34, GREEN, 'start', 700)
    b.text(740, 498, 'GS 350 kt', 32, GREEN, weight=700)
    b.text(600, 660, 'NAM = NGM × TAS ÷ GS', 40, INK, weight=700)


@diagram('ATPL_033_112')
def pro_033_112(b, t):
    """Each gate reads its own letters of the notice; only a notice that passes all three changes the plan."""
    flow = 268
    b.rect(34, 142, 146, 386, INK, METAL, 3, 8)
    b.text(107, 174, 'NOTAM', 30, DARK, weight=700)
    ours = {'B': AMBER, 'C': AMBER, 'D': CYAN, 'A': PURPLE, 'F': PURPLE, 'G': PURPLE}
    for i, letter in enumerate('ABCDEFG'):
        y = 220 + i * 45
        b.rect(48, y - 19, 38, 38, ours.get(letter, '#d5dde6'), radius=6)
        b.text(67, y, letter, 28, DARK, weight=700)
        b.line(100, y, 164, y, METAL, 5)

    for left, color, name, letters in (
            (222, AMBER, t('Période', 'Period'), t('B et C, en UTC', 'B and C, in UTC')),
            (478, CYAN, t('Horaire', 'Schedule'), 'D'),
            (734, PURPLE, t('Lieu, niveau', 'Place, level'), 'A, F, G')):
        x = left + 107
        b.arrow(left - 40, flow, left - 4, flow, GREEN, 9, size=26)
        b.rect(left, 142, 214, 386, PANEL, color, 6, 14)
        b.text(x, 400, name, 32, color, weight=700)
        b.text(x, 456, letters, 26, INK, weight=700)
        b.arrow(x, 531, x, 598, RED, 9, size=28)
    calendar(b, 329, flow, AMBER)
    clock(b, 585, flow, 62, CYAN)
    b.rect(756, 218, 170, 100, PURPLE, opacity=.3)
    for y in (218, 318):
        b.line(756, y, 926, y, PURPLE, 4, '10 8')
    airliner(b, 841, flow, .58)
    b.arrow(952, flow, 996, flow, GREEN, 9, size=26)

    airliner(b, 1086, 206, .6)
    b.line(1016, 318, 1092, 318, GREEN, 6, '14 10')
    pencil(b, 1122, 286, 78, 38)
    b.lines(1086, 390, t(('Modifier', 'le plan'), ('Change', 'the plan')), 32, GREEN, weight=700, gap=1.25)
    b.rect(222, 602, 726, 68, PANEL, RED, 4, 14)
    b.text(585, 636, t('Non concerné', 'Not affected'), 34, PINK, weight=700)


@diagram('ATPL_033_113')
def pro_033_113(b, t):
    """Grey is the plan, amber the revision, which moves on from link to link."""
    centres = [135 + 232.5 * i for i in range(5)]
    names = (t(('Vent et', 'température'), ('Wind and', 'temperature')), t(('Cap', 'magnétique'), ('Magnetic', 'heading')),
             t(('Vitesse', 'sol'), ('Ground', 'speed')), t(('Temps', 'par branche'), ('Time', 'per leg')),
             t(('Carburant', 'd’étape + 5 %'), ('Trip fuel', '+ 5 %')))
    for x, name in zip(centres, names):
        b.rect(x - 98, 138, 196, 272, PANEL, EDGE, 2, 14)
        b.lines(x, 358, name, 26, INK, weight=700, gap=1.2)
    for x in centres[:-1]:
        b.arrow(x + 99, 236, x + 134, 236, AMBER, 9, size=26)

    wind, compass, speed, time, fuel = centres
    for dx, heading, knots, color in ((-56, 350, 20, PLAN), (8, 14, 45, AMBER)):
        with b.group(f'translate({wind + dx:.1f} 290)'):
            barb(b, heading, knots, 112, color, 7)
    b.circle(compass, 234, 70, SCREEN, METAL, 4)
    for bearing in range(0, 360, 30):
        b.line(*(c + d for c, d in zip((compass, 234), polar(66, bearing))), *(c + d for c, d in zip((compass, 234), polar(56, bearing))), METAL, 3)
    for bearing, color in ((40, PLAN), (68, AMBER)):
        b.arrow(compass, 234, *(c + d for c, d in zip((compass, 234), polar(54, bearing))), color, 7, size=22)
    b.circle(compass, 234, 7, METAL)
    airliner(b, speed, 188, .6)
    b.arrow(speed - 76, 238, speed + 76, 238, PLAN, 8, size=24)
    b.arrow(speed - 76, 268, speed + 44, 268, AMBER, 8, size=24)
    b.line(speed - 82, 296, speed + 82, 296, '#7c9160', 10)
    b.circle(time, 234, 66, INK, METAL, 7)
    (x1, y1), (x2, y2) = polar(58, 150), polar(58, 200)
    b.path(f'M{time} 234L{time + x1:.1f} {234 + y1:.1f}A58 58 0 0 1 {time + x2:.1f} {234 + y2:.1f}Z', AMBER)
    for bearing, reach in ((0, 50), (150, 50), (200, 50)):
        b.line(time, 234, time + polar(reach, bearing)[0], 234 + polar(reach, bearing)[1], DARK if bearing == 200 else PLAN, 5)
    b.rect(fuel - 34, 164, 68, 138, SCREEN, METAL, 5, 8)
    b.rect(fuel - 29, 226, 58, 71, PLAN)
    b.rect(fuel - 29, 196, 58, 30, AMBER)

    b.rect(37, 434, 1126, 262, PANEL, EDGE, 2, 14)
    b.poly([(600, 694), (690, 652), (760, 664), (870, 590), (930, 626), (1010, 650), (1161, 694)], GROUND)
    top, scale = 474, .15
    pressure, true = top + 300 * scale, top + 650 * scale   # course example: FL 90, minus 300 ft, minus 350 ft
    b.line(610, top, 1140, top, PLAN, 4, '12 9')
    b.arrow(700, top, 700, pressure, AMBER, 8, size=22)
    b.line(686, pressure, 834, pressure, METAL, 3, '4 8')
    b.arrow(820, pressure, 820, true, AMBER, 8, size=22)
    b.line(806, true, 1140, true, AMBER, 4, '12 9')
    airliner(b, 1010, true, .6)
    b.text(66, 500, t('Altitude vraie', 'True altitude'), 34, AMBER, 'start', 700)
    b.text(66, 560, t('1. Pression', '1. Pressure'), 30, INK, 'start', 700)
    b.text(66, 606, t('2. Température', '2. Temperature'), 30, INK, 'start', 700)
    for x, y, digit in ((668, (top + pressure) / 2, '1'), (788, (pressure + true) / 2, '2')):
        b.text(x, y, digit, 30, INK, weight=700)
    b.rect(66, 648, 30, 18, PLAN)
    b.text(106, 657, t('Prévu', 'Planned'), 26, MUTED, 'start', 600)
    b.rect(230, 648, 30, 18, AMBER)
    b.text(270, 657, t('Révisé', 'Revised'), 26, AMBER, 'start', 600)


@diagram('ATPL_033_115')
def pro_033_115(b, t):
    """Three blocks travel with the message; the rescue block stays where the plan was filed."""
    tops = [136 + 142 * i for i in range(4)]
    for top, color, question, items in zip(tops, (CYAN, CYAN, CYAN, ORANGE), t(
            ('Quel avion ?', 'Quel trajet ?', 'Quelles précisions ?', 'Quel secours ?'),
            ('Which aircraft?', 'Which journey?', 'Which details?', 'Which rescue data?')), t(
            ('Cases 7 à 10', 'Cases 13, 15, 16', 'Case 18', 'Case 19'),
            ('Items 7 to 10', 'Items 13, 15, 16', 'Item 18', 'Item 19'))):
        b.rect(40, top, 640, 130, PANEL, color, 4, 12)
        b.line(230, top + 14, 230, top + 116, EDGE, 3)
        b.text(258, top + 44, question, 34, INK, 'start', 700)
        b.text(258, top + 92, items, 32, color, 'start', 700)
    plane, journey, details, rescue = (top + 65 for top in tops)
    airliner(b, 136, plane + 8, .68)
    for x in (62, 164):
        b.rect(x, journey + 26, 46, 10, INK, radius=2)
    b.curve([(86, journey + 14), (108, journey - 22), (136, journey - 32), (164, journey - 22), (186, journey + 14)], CYAN, 5, dash='2 11')
    b.poly([(72, details), (98, details - 32), (202, details - 32), (202, details + 32), (98, details + 32)], INK, DARK, 2)
    b.circle(98, details, 8, PANEL)
    for y, end in ((-12, 184), (12, 160)):
        b.line(122, details + y, end, details + y, GREY, 6)
    b.circle(102, rescue, 32, stroke=INK, width=18)
    for bearing in range(45, 360, 90):
        (x1, y1), (x2, y2) = polar(23, bearing), polar(41, bearing)
        b.line(102 + x1, rescue + y1, 102 + x2, rescue + y2, ORANGE, 14, cap='butt')
    b.rect(176, rescue - 10, 28, 48, ORANGE, DARK, 2, 5)
    b.line(190, rescue - 10, 190, rescue - 44, INK, 4)

    b.path(f'M692 {plane}H722V{details}H692', stroke=CYAN, width=5)
    b.arrow(722, journey, 806, journey, CYAN, 9, size=30)
    b.rect(824, journey - 104, 316, 176, SCREEN, METAL, 6, 12)
    b.poly([(950, journey + 74), (1014, journey + 74), (1030, journey + 104), (934, journey + 104)], METAL)
    for ring in (30, 62):
        b.circle(982, journey - 16, ring, stroke='#2b5a4a', width=3)
    for x, y in ((-52, -34), (30, 22), (78, -40)):
        b.circle(982 + x, journey - 16 + y, 7, GREEN)
        b.line(982 + x + 12, journey - 16 + y, 982 + x + 46, journey - 16 + y, GREEN, 5)
    b.text(982, journey + 140, t('Message transmis', 'Message sent'), 34, CYAN, weight=700)
    b.arrow(692, rescue, 806, rescue, ORANGE, 9, size=30)
    b.path(f'M822 {rescue + 46}V{rescue - 44}H858L870 {rescue - 30}H914V{rescue + 46}Z', '#b9672f', DARK, 2)
    b.rect(836, rescue - 26, 66, 60, INK, DARK, 1.5, 3)
    for y in (-14, -1):
        b.line(846, rescue + y, 892, rescue + y, GREY, 4)
    b.path(f'M816 {rescue + 8}H920L914 {rescue + 46}H822Z', ORANGE, DARK, 2)
    b.lines(938, rescue, t(('Gardée au', 'lieu de dépôt'), ('Kept where', 'filed')), 34, ORANGE, 'start', 700, 1.2)


@diagram('ATPL_033_116')
def pro_033_116(b, t):
    """Five gestures clockwise around the aeroplane; the amber arrow starts the round again."""
    centre, across, up, icon = (600, 424), 300, 208, 62

    def rim(degrees):
        dx, dy = polar(1, degrees)
        return centre[0] + across * dx, centre[1] + up * dy

    for i in range(5):
        # The arrow runs between the two discs: walk along the ellipse until it is clear of each of them.
        arc = [rim(72 * i + step) for step in range(73)]
        clear = [p for p in arc if math.dist(p, arc[0]) > icon + 8 and math.dist(p, arc[-1]) > icon + 8]
        b.curve([clear[round(k * (len(clear) - 1) / 6)] for k in range(7)], AMBER if i == 4 else CYAN, 8, 28)
    stations = [rim(72 * i) for i in range(5)]
    for x, y in stations:
        b.circle(x, y, icon, PANEL, CYAN, 5)
    airliner(b, *centre, 1.15)

    (x, y), *_ = stations
    clock(b, x - 20, y - 2, 27, METAL)
    b.rect(x + 18, y - 28, 24, 56, SCREEN, INK, 3, 4)
    b.rect(x + 21, y - 2, 18, 27, AMBER)
    x, y = stations[1]
    b.rect(x - 28, y - 38, 56, 76, INK, DARK, 2, 7)
    b.rect(x - 20, y - 30, 40, 18, '#2b4a6b', radius=3)
    for i in range(9):
        b.rect(x - 20 + i % 3 * 15, y - 5 + i // 3 * 13, 10, 9, GREY, radius=2)
    x, y = stations[2]
    b.line(x - 38, y + 32, x + 38, y + 32, INK, 4)
    b.rect(x - 28, y - 14, 22, 44, METAL)
    b.rect(x + 6, y - 32, 22, 62, CYAN)
    x, y = stations[3]
    b.line(x + 14, y + 14, x + 34, y + 34, INK, 12)
    b.circle(x - 8, y - 8, 27, SKY, INK, 7)
    pencil(b, *stations[4], 88, 35)
    for i, (x, y) in enumerate(stations):
        dx, dy = polar(icon, (315, 45, 135, 225, 315)[i])
        b.marker(x + dx, y + dy, str(i + 1), CYAN, DARK, 21)

    b.lines(676, 158, t(('Relever heure', 'et carburant'), ('Read time', 'and fuel')), 30, INK, 'start', 700, 1.15)
    b.lines(966, 360, t(('Calculer', 'vitesse sol', 'et débit'), ('Calculate', 'ground speed', 'and flow')), 30, INK, 'start', 700, 1.2)
    b.lines(860, 610, t(('Comparer', 'au plan'), ('Compare', 'with the plan')), 30, INK, 'start', 700, 1.2)
    b.lines(340, 610, t(('Chercher', 'la cause'), ('Find', 'the cause')), 30, INK, 'end', 700, 1.2)
    b.lines(234, 360, t(('Réviser', 'le reste', 'du vol'), ('Revise', 'the rest of', 'the flight')), 30, INK, 'end', 700, 1.2)
    b.text(400, 212, t('Repère suivant', 'Next checkpoint'), 30, AMBER, 'end', 700)
