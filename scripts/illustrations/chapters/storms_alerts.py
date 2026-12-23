"""Microburst, low-level wind shear, visibility through fog and runway measurements, then the radio altimeter, TCAS, EFIS and ND."""
import math

from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, GREEN, GREY, GROUND, INK, ORANGE, PANEL, RED, polar
from .radar_planning import airliner
from .weather_systems import billows

PALE_BLUE, FOG, STORM, SKY, NIGHT = '#a9ccff', '#e6edf5', '#55687e', '#2f6d9f', '#0b1530'
METAL, GLASS, PINK, SOIL, YELLOW = '#9db2c8', '#0b1220', '#ff8ae0', '#d19a63', '#ffe14d'


@diagram('ATPL_050_124')
def pro_050_124(b, t):
    """Flying left to right: the outflow blows against the nose, the core pushes down, then the outflow blows from behind."""
    ground, core, touchdown, top = 640, 540, 1040, 400
    glide = lambda x: ground - .262 * (touchdown - x)
    b.rect(30, 130, 1140, ground - 130, '#2a5b87')
    b.poly([(core - 95, 270), (core + 95, 270), (core + 100, 350), (core + 140, top), (1010, top), (1030, ground), (50, ground), (70, top), (core - 140, top), (core - 100, 350)], BLUE, opacity=.38)
    b.rect(30, ground, 1140, 60, GROUND)
    b.rect(960, ground, 200, 14, INK)

    b.line(60, glide(60), touchdown, ground, INK, 4, '14 10')
    for side in (-1, 1):
        flow = [(62, 265), (64, 400), (78, 530), (134, 604), (230, 622), (330, 620), (412, 588), (438, 530), (418, 474), (372, 464), (346, 498), (366, 532)]
        b.curve([(core + side * dx, y) for dx, y in flow], PALE_BLUE, 11, 34)
        b.poly([(core + side * dx, y) for dx, y in ((296, 622), (262, 607), (262, 637))], PALE_BLUE)
    b.arrow(core, 265, core, 440, PALE_BLUE, 11, size=38)
    with b.group(clip=b.clip('<rect x="30" y="130" width="1140" height="200"/>')):
        b.path(billows([(330, 270), (296, 222), (320, 160), (380, 90), (700, 90), (760, 160), (784, 222), (750, 270)]), STORM)
    b.text(core, 206, 'Cumulonimbus', 36, INK, weight=700)

    b.curve([(60, glide(60)), (160, glide(160) - 1), (260, 418), (350, 424), (440, 448), (core, 500), (620, 556), (700, 590)], AMBER, 6)
    for x, y, turn in ((320, 419, 0), (core, 498, -10), (700, 588, -8)):
        airliner(b, x, y, .46, turn)
    for x, y, number, name in ((214, 350, '1', t('Vent de face', 'Headwind')), (654, 466, '2', t('Enfoncement', 'Sinking')), (640, 672, '3', t('Vent arrière', 'Tailwind'))):
        b.marker(x, y, number, AMBER, r=21)
        b.text(x + 32, y, name, 30, AMBER, 'start', 700)
    b.text(664, 326, t('Courant descendant', 'Downdraught'), 30, PALE_BLUE, 'start', 700)
    b.text(60, 672, t('Air froid qui s’étale', 'Cold outflow'), 30, PALE_BLUE, 'start', 700)
    b.text(1060, 676, t('Piste', 'Runway'), 30, INK, weight=700)
    b.callout(1046, 360, t('Tourbillon', 'Vortex'), (970, 498), PALE_BLUE, 28, weight=700)
    b.callout(330, 548, t('Plan d’approche', 'Glide path'), (400, glide(400)), INK, 26, weight=600)
    b.measure(1038, top, 1038, ground, t('1 000 ft', '1,000 ft'))


@diagram('ATPL_050_125')
def pro_050_125(b, t):
    """Calm in the cold air on the ground, strong wind above the warm lid, and one climb through both."""
    ground, thousand = 640, 220
    y = lambda feet: ground - feet * thousand / 1000
    b.rect(30, 130, 1140, ground - 130, NIGHT)
    for sx, sy in ((230, 168), (330, 226), (420, 160), (700, 230), (860, 160), (1010, 226), (1130, 190), (1140, 330), (730, 160), (980, 330)):
        b.circle(sx, sy, 3.5, INK)
    b.path('M1070 148A26 26 0 1 0 1096 186A30 30 0 0 1 1070 148Z', AMBER)
    b.rect(150, y(900), 1020, ground - y(900), '#24548c')
    b.rect(150, y(1100), 1020, y(900) - y(1100), ORANGE)
    b.rect(30, ground, 1140, 60, GROUND)
    b.rect(700, ground, 340, 14, INK)

    b.line(150, 150, 150, ground, INK, 4)
    for feet, label in ((0, '0'), (1000, '1 000'), (2000, '2 000')):
        b.line(138, y(feet), 162, y(feet), INK, 4)
        b.text(130, y(feet), t(label, label.replace(' ', ',')), 26, INK, 'end', 700)
    b.text(130, 166, 'ft', 26, INK, 'end', 700)

    for feet in (1350, 1650, 1950):
        b.arrow(210, y(feet), 900, y(feet), CYAN, 13, size=40)
    b.text(555, 172, t('Vent fort', 'Strong wind'), 34, CYAN, weight=700)
    b.text(1060, y(1000), 'Inversion', 32, DARK, weight=700)
    b.text(180, 600, t('Air froid et stable', 'Cold, stable air'), 32, PALE_BLUE, 'start', 700)

    slope = 24
    path = lambda x: ground - (960 - x) * math.tan(math.radians(slope))
    b.line(940, path(940), 390, path(390), INK, 5, '4 12')
    b.arrow(396, path(396), 368, path(368), INK, 5, size=28)
    with b.group('translate(1400 0) scale(-1 1)'):
        airliner(b, 700, path(700), .75, slope)
    b.callout(870, 480, t('Montée initiale', 'Initial climb'), (870, path(870)), INK, 30, weight=700)

    mast = 1090
    b.line(mast, ground, mast, 530, INK, 5)
    for i, (upper, lower) in enumerate(((11, 10), (10, 9), (9, 8), (8, 7))):
        b.poly([(mast + 14 - upper, 534 + i * 17), (mast + 14 + upper, 534 + i * 17), (mast + 14 + lower, 551 + i * 17), (mast + 14 - lower, 551 + i * 17)], INK if i % 2 else RED)
    b.text(mast, 498, t('Vent calme', 'Calm wind'), 28, CYAN, weight=700)
    b.text(870, 677, t('Piste', 'Runway'), 30, INK, weight=700)


@diagram('ATPL_050_126')
def pro_050_126(b, t):
    """Orange is the part of each line of sight that lies inside the fog."""
    ground, top, threshold, above = 610, 500, 880, 990
    slant = lambda x: ground - .25 * (threshold - x)
    entry = threshold - (ground - top) / .25
    b.rect(30, 130, 1140, ground - 130, SKY)
    b.path(f'M30 {ground}V{top + 4}Q160 {top - 8} 330 {top}T640 {top}T900 {top}T1170 {top}V{ground}Z', FOG, opacity=.5)
    b.rect(30, ground, 1140, 90, GROUND)
    b.rect(threshold, ground, 290, 14, INK)

    b.line(130, slant(130), entry, top, INK, 5, '14 9')
    b.line(entry, top, threshold, ground, ORANGE, 12)
    b.line(above, 262, above, top, INK, 5, '14 9')
    b.line(above, top, above, ground, ORANGE, 12)
    airliner(b, 124, slant(124) - 8, .72, -14)
    airliner(b, above, 240, .85)
    b.circle(86, 558, 11, DARK)
    b.path('M72 608V590Q72 574 86 574Q100 574 100 590V608Z', DARK)
    b.arrow(108, 562, 390, 562, ORANGE, 12, size=34)

    b.text(500, 220, t('Air clair', 'Clear air'), 36, PALE_BLUE, weight=700)
    b.text(250, 408, t('Visibilité oblique', 'Slant visibility'), 32, INK, 'start', 700)
    b.text(above - 22, 350, t('Visibilité verticale', 'Vertical visibility'), 32, INK, 'end', 700)
    b.text(60, 655, t('Visibilité au sol', 'Ground visibility'), 32, INK, 'start', 700)
    b.callout(720, 440, t('Couche de brouillard', 'Fog layer'), (720, 526), FOG, 30, weight=700)
    b.text(1025, 655, t('Piste', 'Runway'), 32, INK, weight=700)
    b.measure(1090, top, 1090, ground, '')
    b.text(1090, 468, t('Épaisseur', 'Thickness'), 28, AMBER, weight=700)
    b.text(620, 676, t('Hauteurs agrandies', 'Heights enlarged'), 24, INK)


@diagram('ATPL_050_127')
def pro_050_127(b, t):
    """The horizon circle around the observer, the RVR along the runway and the wind mast beside it: three places, three measurements."""
    x, y, radius, runway = 600, 412, 276, 560
    for start, end, color in ((-50, 60, '#4d92cf'), (60, 145, '#5a6b7d'), (145, 260, '#35699a'), (260, 310, '#465565')):
        (x1, y1), (x2, y2) = polar(radius, start), polar(radius, end)
        b.path(f'M{x} {y}L{x + x1:.1f} {y + y1:.1f}A{radius} {radius} 0 0 1 {x + x2:.1f} {y + y2:.1f}Z', color, DARK, 3)
        dx, dy = polar(1, (start + end) / 2)
        reach = 88 if dy > .5 else 140
        b.arrow(x + 30 * dx, y + 30 * dy, x + reach * dx, y + reach * dy, INK, 7, size=24)
    b.circle(x, y, radius, stroke=INK, width=5)
    b.circle(x, y, 20, INK, DARK, 3)
    b.circle(x, y, 9, DARK)

    b.rect(385, runway - 25, 430, 50, GREY, INK, 3)
    b.line(480, runway, 805, runway, INK, 4, '22 14', cap='butt')
    b.aeroplane(425, runway, .4, 90)
    b.arrow(466, runway, 640, runway, ORANGE, 12, size=34)
    for sensor in (428, 600, 772):
        b.rect(sensor - 11, runway + 38, 22, 22, ORANGE, DARK, 2.5, 4)
    b.text(500, 512, 'RVR', 34, ORANGE, weight=700)
    b.text(600, 650, t('Mi-piste', 'Mid-point'), 28, ORANGE, weight=700)
    for sensor, end, anchor, words in ((428, 330, 'end', t(('Toucher', 'des roues'), ('Touchdown',))), (772, 870, 'start', t(('Extrémité', 'd’arrêt'), ('Stop end',)))):
        b.line(sensor + math.copysign(12, end - sensor), runway + 52, end, 640, ORANGE, 3)
        b.lines(end + math.copysign(10, end - sensor), 646, words, 32, ORANGE, anchor, 700, 1.15)

    b.circle(392, 470, 6, CYAN)
    b.line(392, 470, 392, 412, CYAN, 5)
    b.poly([(392, 410), (446, 418), (446, 430), (392, 438)], CYAN)
    b.text(410, 380, t('Vent', 'Wind'), 32, CYAN, weight=700)
    b.text(654, 462, t('Observateur', 'Observer'), 30, INK, 'start', 700)
    b.callout(190, 200, t('Tour d’horizon', 'Horizon circle'), (x + polar(radius, -58)[0], y + polar(radius, -58)[1]), INK, 34, weight=700)
    b.callout(956, runway, t('Piste', 'Runway'), (815, runway), INK, 34, 'start', 700)


@diagram('ATPL_022_119')
def pro_022_119(b, t):
    """True heights at one scale: the aeroplane stays level, the ground does not."""
    y = lambda feet: 700 - .146 * feet
    level = y(2000)
    ground = [(30, 900), (90, 1060), (150, 1170), (210, 1200), (270, 1170), (330, 960), (390, 620), (420, 420), (450, 300), (745, 300), (780, 380), (825, 540), (870, 600), (1170, 600)]
    b.rect(30, 130, 1140, 570, '#24557f')
    b.poly([(30, 130)] + [(x, y(feet + 2500)) for x, feet in ground] + [(1170, 130)], '#5b6672')
    b.poly([(30, 700)] + [(x, y(feet)) for x, feet in ground] + [(1170, 700)], GROUND)
    b.rect(870, y(600), 270, 12, INK)
    b.line(40, level, 1160, level, INK, 3, '4 10')
    for x, terrain, height in ((210, 1200, '800 ft'), (595, 300, t('1 700 ft', '1,700 ft')), (985, 600, t('1 400 ft', '1,400 ft'))):
        bottom, start = y(terrain), level + 22
        b.arrow(x, (start + bottom) / 2, x, start, CYAN, 9, size=26)
        b.arrow(x, (start + bottom) / 2, x, bottom, CYAN, 9, size=26)
        airliner(b, x, level, .66)
        b.tag(x, (start + bottom) / 2 + (48 if x == 595 else 0), height, CYAN, 28)
    b.arrow(575, level + 26, 458, y(300) - 4, INK, 6, size=24)
    b.arrow(735, y(300) - 4, 618, level + 26, AMBER, 6, size=24)
    b.text(524, 486, t('Onde émise', 'Transmitted wave'), 28, INK, 'end', 700)
    b.text(664, 486, t('Écho', 'Echo'), 28, AMBER, 'start', 700)
    b.text(700, 180, t('À plus de 2 500 ft du sol : affichage vide', 'More than 2,500 ft above the ground: blank display'), 28, INK, weight=700)
    b.text(400, 350, t('Altitude constante : 2 000 ft', 'Constant altitude: 2,000 ft'), 28, INK, weight=600)
    b.text(1156, 330, t('Hauteur radioaltimétrique', 'Radio height'), 28, CYAN, 'end', 700)
    b.line(1104, 350, 1050, 502, CYAN, 3)
    b.text(210, 610, t('Colline', 'Hill'), 32, INK, weight=700)
    b.text(595, 680, t('Vallée', 'Valley'), 32, INK, weight=700)
    b.text(1005, 662, t('Piste', 'Runway'), 32, INK, weight=700)


@diagram('ATPL_022_120')
def pro_022_120(b, t):
    """Same seconds, twice: halving the closing speed halves the distances and leaves the times alone."""
    nose = 170
    for y, second, half, name in ((262, 17, 100, t('Rapprochement rapide', 'Fast closure')), (554, 8.5, 80, t('Rapprochement lent', 'Slow closure'))):
        for seconds, width, color in ((48, half, AMBER), (35, .72 * half, RED)):
            reach = seconds * second
            shoulder = reach - width
            b.path(f'M{nose} {y}C{nose + .3 * reach:.0f} {y - .7 * width:.0f} {nose + .6 * reach:.0f} {y - width:.0f} {nose + shoulder:.0f} {y - width:.0f}'
                   f'A{width:.0f} {width:.0f} 0 0 1 {nose + shoulder:.0f} {y + width:.0f}C{nose + .6 * reach:.0f} {y + width:.0f} {nose + .3 * reach:.0f} {y + .7 * width:.0f} {nose} {y}Z', color, DARK, 3)
        intruder, below = nose + 48 * second, y + half + 26
        b.aeroplane(nose - 56, y, .7, 90)
        b.aeroplane(intruder + 58, y, .7, -90, PALE_BLUE)
        b.text(intruder + 62, y - 84, t('Intrus', 'Intruder'), 30, PALE_BLUE, weight=700)
        b.text(nose + 80, y - 116, name, 32, INK, 'start', 700)
        # Equal speeds: the two aeroplanes will meet half-way between their noses.
        b.circle((nose + intruder) / 2, y, 14, INK, DARK, 4)
        b.measure(nose, below, intruder, below, '')
        b.path(f'M{intruder + 24} {below - 21}H{intruder + 54}L{intruder + 24} {below + 21}H{intruder + 54}Z', AMBER, AMBER, 4)
        b.text(intruder + 70, below, '48 s', 38, AMBER, 'start', 700)
    b.lines(nose + 270, 262, ('RA', t('15 à 35 s', '15 to 35 s')), 32, DARK, weight=700)
    b.lines(nose + 700, 262, ('TA', t('20 à 48 s', '20 to 48 s')), 32, DARK, weight=700)
    b.text(nose + 116, 554, 'RA', 32, DARK, weight=700)
    b.text(nose + 353, 554, 'TA', 32, DARK, weight=700)
    b.text(114, 178, t('Avion équipé', 'Own aircraft'), 30, INK, weight=700)
    b.circle(828, 540, 14, INK, DARK, 4)
    b.lines(858, 559, t(('CPA : point', 'le plus proche'), ('CPA: closest point', 'of approach')), 30, INK, 'start', 700)


@diagram('ATPL_022_123')
def pro_022_123(b, t):
    """The sensors feed the generators, the generators feed the screens; the standby instruments depend on none of them."""
    rows, left, right, middle = (254, 380, 506), 350, 690, 520
    b.rect(40, 150, 220, 436, PANEL, CYAN, 3, 16)
    b.text(150, 184, t('Capteurs', 'Sensors'), 30, CYAN, weight=700)
    for i, name in enumerate(('Attitude', t('Données air', 'Air data'), 'Radio', t('FMS et radar', 'FMS, radar'))):
        b.rect(56, 218 + i * 91, 188, 72, '#24405f', radius=10)
        b.text(150, 254 + i * 91, name, 27, INK, weight=600)
    b.arrow(268, rows[1], left - 8, rows[1], CYAN, 12, size=36)

    b.rect(left, 150, right - left, 436, PANEL, AMBER, 3, 16)
    b.text(middle, 184, t('Générateurs de symboles', 'Symbol generators'), 27, AMBER, weight=700)
    for y, name in zip(rows, (t('Gauche', 'Left'), t('Secours', 'Standby'), t('Droit', 'Right'))):
        b.path(f'M{left + 40} {y - 38}H{right - 40}V{y + 38}H{left + 40}Z', '#24405f', AMBER, 4, '12 8' if y == rows[1] else None)
        b.text(middle, y, name, 32, INK, weight=700)

    b.line(right + 10, rows[1], 738, rows[1], AMBER, 5, '10 7', 'butt')
    for y, pilot, caption, corner in ((rows[0], t('Commandant', 'Captain'), 334, 318), (rows[2], t('Copilote', 'Co-pilot'), 426, 442)):
        b.arrow(right + 8, y, 802, y, AMBER, 12, size=36)
        b.curve([(738, rows[1]), (800, corner)], AMBER, 5, 22, '10 7')
        for x, name in ((872, 'PFD'), (1012, 'ND')):
            b.rect(x - 62, y - 56, 124, 112, GLASS, METAL, 4, 8)
            b.text(x, y + 36, name, 28, INK, weight=700)
        b.rect(842, y - 46, 60, 34, '#2f8fd8')
        b.rect(842, y - 12, 60, 28, '#8a5a33')
        b.line(850, y - 12, 894, y - 12, AMBER, 5)
        for x in (820, 910):
            b.rect(x, y - 46, 14, 62, GREY)
        b.curve([(1012 + dx, y + 22 + dy) for dx, dy in (polar(66, a) for a in range(-42, 43, 6))], INK, 3)
        b.poly([(1012, y + 12), (1012, y - 10), (1034, y - 30)], stroke=PINK, width=5, closed=False)
        b.text(942, caption, pilot, 28, INK, weight=700)

    for turn in range(0, 360, 45):
        (x1, y1), (x2, y2) = polar(17, turn), polar(25, turn)
        b.line(804 + x1, 156 + y1, 804 + x2, 156 + y2, YELLOW, 4)
    b.circle(804, 156, 12, YELLOW)
    b.rect(850, 144, 30, 24, INK, DARK, 2, 5)
    b.circle(865, 156, 7, BLUE)
    b.arrow(865, 170, 865, 196, INK, 5, size=15)
    b.text(894, 156, t('Capteur de lumière', 'Light sensor'), 28, INK, 'start', 700)

    b.rect(left, 632, right - left, 62, PANEL, GREEN, 4, 12)
    b.text(middle, 663, t('Panneau de commande', 'Control panel'), 29, GREEN, weight=700)
    b.arrow(middle, 630, middle, 591, GREEN, 12, size=28)

    b.rect(790, 590, 370, 106, PANEL, INK, 3, 14)
    b.text(975, 611, t('Instruments de secours', 'Standby instruments'), 28, INK, weight=700)
    dial = 659
    b.path(f'M867 {dial}A28 28 0 0 1 923 {dial}Z', '#2f8fd8')
    b.path(f'M867 {dial}A28 28 0 0 0 923 {dial}Z', '#8a5a33')
    b.line(878, dial, 912, dial, AMBER, 5)
    for x, hands in ((975, ((20, 60),)), (1055, ((21, 30), (13, 200)))):
        b.circle(x, dial, 28, GLASS)
        for reach, turn in hands:
            dx, dy = polar(reach, turn)
            b.line(x, dial, x + dx, dial + dy, INK, 5)
    for x in (895, 975, 1055):
        b.circle(x, dial, 28, stroke=METAL, width=4)


@diagram('ATPL_022_124')
def pro_022_124(b, t):
    """Each item on the display has the colour of the box that sends it."""
    x, y, radius, left, right, heading = 600, 640, 420, 352, 848, 50
    spot = lambda bearing, share: (x + polar(share * radius, bearing)[0], y + polar(share * radius, bearing)[1])
    b.rect(left, 134, right - left, 562, GLASS, METAL, 5, 20)
    with b.group(clip=b.clip(f'<rect x="{left + 3}" y="137" width="{right - left - 6}" height="556" rx="18"/>')):
        b.path(f'M{left} 696V500Q384 486 402 516Q432 520 440 556Q470 580 462 618Q488 650 480 696Z', SOIL)
        for share in (1 / 3, 2 / 3):
            b.curve([spot(a, share) for a in range(-60, 61, 5)], GREY, 3, dash='8 10')
        with b.group(f'translate({spot(-22, .72)[0]:.0f} {spot(-22, .72)[1]:.0f})'):
            b.path('M-58 6C-66-28-36-50-8-44C18-62 58-40 56-8C70 20 40 48 10 42C-18 58-54 40-58 6Z', GREEN)
            b.path('M-28 4C-30-16-10-26 6-22C28-24 36-4 28 10C18 26-22 28-28 4Z', YELLOW)
        b.curve([spot(a, 1) for a in range(-36, 37, 4)], INK, 4)
        for mark in range(heading - 30, heading + 31, 10):
            (x1, y1), (x2, y2) = spot(mark - heading, 1), spot(mark - heading, 1.045)
            b.line(x1, y1, x2, y2, INK, 4)
            if mark % 30 == 0:
                b.text(*spot(mark - heading, 1.09), str(mark // 10), 30, INK, weight=700, turn=mark - heading)
    b.rect(x - 42, 148, 84, 46, GLASS, AMBER, 4, 6)
    b.text(x, 171, f'{heading:03d}', 34, AMBER, weight=700)
    b.poly([(x, y - radius + 2), (x - 14, y - radius - 22), (x + 14, y - radius - 22)], AMBER)

    route = [(x, y - 40), spot(0, .36), spot(14, .62), spot(8, .9)]
    b.poly(route, stroke=PINK, width=6, closed=False)
    for px, py in route[1:]:
        b.poly([(px, py - 15), (px + 11, py), (px, py + 15), (px - 11, py)], GLASS, PINK, 4)
    b.arrow(*spot(24, .72), *spot(24, .98), CYAN, 7, size=30)
    b.aeroplane(x, y - 6, .42)
    tx, ty = spot(48, .5)
    b.poly([(tx, ty - 18), (tx + 14, ty), (tx, ty + 18), (tx - 14, ty)], stroke=INK, width=4)
    b.text(tx, ty - 34, '+12', 26, INK, weight=700)

    boxes = (
        (30, 196, AMBER, t('Centrale inertielle', 'Inertial unit'), t('cap', 'heading'), 196, (x - 46, 171)),
        (30, 408, GREEN, 'Radar', t('orages', 'storms'), 408, (spot(-22, .72)[0] - 50, spot(-22, .72)[1])),
        (30, 604, SOIL, 'TAWS', t('relief', 'terrain'), 604, (384, 604)),
        (890, 196, CYAN, 'VOR, ADF', t('aiguilles', 'pointers'), 234, spot(24, .76)),
        (890, 408, PINK, 'FMS', t('route et points', 'route, waypoints'), 408, spot(14, .62)),
        (890, 604, INK, 'TCAS', t('trafic, sans ordre', 'traffic, no command'), 604, (tx + 14, ty)))
    for bx, by, color, source, item, leave, target in boxes:
        b.rect(bx, by - 48, 280, 96, PANEL, color, 4, 14)
        b.text(bx + 140, by - 19, source, 29, color, weight=700)
        b.text(bx + 140, by + 20, item, 28, INK)
        b.line(bx + 282 if bx < x else bx - 2, leave, *target, color, 4)
        b.circle(*target, 6, color)
