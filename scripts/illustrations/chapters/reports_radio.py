"""Weather observations, messages and charts, then data link, broadcasts, radio failure, distress and VHF range."""
import math

from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, GREEN, GREY, GROUND, INK, MUTED, ORANGE, PANEL, PURPLE, RED, polar
from .clouds_airspace import cumulonimbus
from .pbn_radio import antenna, link, parked
from .radar_planning import airliner, satellite
from .weather_systems import billows, closed, dense, front

SKY, MIST, CLOUD = '#2f6d9f', '#5f7389', '#c3d2e2'
METAL, GLASS, WARM = '#9db2c8', '#2b4a6b', '#9c5a2c'


def facing_left(b, x, y, scale):
    """Airliner with its nose to the left."""
    with b.group(f'translate({x} {y}) scale(-1 1)'):
        airliner(b, 0, 0, scale)


def headset(b, x, y, scale, color=INK, lost=False):
    """Headset with its microphone, about 90 pixels wide at scale 1; crossed out when the radio is lost."""
    with b.group(f'translate({x} {y}) scale({scale})'):
        b.path('M-34 2V-6A34 34 0 0 1 34-6V2', stroke=color, width=8)
        b.path('M36 22Q34 42 8 42', stroke=color, width=5)
        b.circle(5, 42, 7, color)
        for side in (-1, 1):
            b.rect(side * 36 - 10, -4, 20, 32, color, radius=8)
        if lost:
            b.line(-46, 46, 46, -46, DARK, 18)
            b.line(-46, 46, 46, -46, RED, 10)


def tower(b, x, ground, high):
    """Small control tower standing on the ground."""
    b.poly([(x - .16 * high, ground), (x - .11 * high, ground - .7 * high), (x + .11 * high, ground - .7 * high), (x + .16 * high, ground)], METAL)
    b.poly([(x - .27 * high, ground - high), (x + .27 * high, ground - high), (x + .17 * high, ground - .66 * high), (x - .17 * high, ground - .66 * high)], INK)
    b.poly([(x - .2 * high, ground - .93 * high), (x + .2 * high, ground - .93 * high), (x + .15 * high, ground - .76 * high), (x - .15 * high, ground - .76 * high)], GLASS)


def sheet(b, x, y, wide, high, color=BLUE):
    """Printed page centred on its point, with a heading and lines of text."""
    b.rect(x - wide / 2, y - high / 2, wide, high, INK, DARK, 2, 5)
    b.rect(x - .36 * wide, y - .38 * high, .46 * wide, .12 * high, color)
    for i, share in enumerate((.72, .72, .5)):
        b.line(x - .36 * wide, y + (-.1 + .18 * i) * high, x + (share - .36) * wide, y + (-.1 + .18 * i) * high, GREY, 4)


@diagram('ATPL_050_128')
def pro_050_128(b, t):
    """The beam stops on a distinct base, or fades away in fog that rests on the ground."""
    ground, base, lost, wide = 610, 300, 440, 560
    b.rect(30, 130, wide, ground - 130, SKY)
    b.rect(610, 130, wide, ground - 130, MIST)
    frame = b.clip(f'<rect x="30" y="130" width="{wide}" height="{ground - 130}"/>')
    with b.group(clip=frame):
        b.path(billows([(10, base), (10, 196), (110, 178), (210, 192), (320, 176), (420, 190), (520, 176), (620, 196), (620, base)]), MIST)
    for y, start in ((236, 640), (290, 880), (352, 640), (408, 880), (578, 880)):
        b.curve([(start, y), (start + 90, y - 9), (start + 180, y + 7), (start + 270, y - 4)], CLOUD, 5)
    b.rect(30, ground, 1140, 90, GROUND)
    for left in (30, 610):
        b.rect(left + 200, ground, 330, 14, INK)
    b.rect(810, ground - 14, 330, 28, MIST, opacity=.55)

    fade = b.uid('fade')
    b.add(f'<defs><linearGradient id="{fade}" gradientUnits="userSpaceOnUse" x1="0" y1="{ground}" x2="0" y2="{lost}"><stop offset="0" stop-color="{CYAN}"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></linearGradient></defs>')
    for x, top, fill in ((130, base, CYAN), (710, lost, f'url(#{fade})')):
        b.rect(x - 7, top, 14, ground - 20 - top, fill)
        b.rect(x - 28, ground - 26, 56, 26, INK, DARK, 2, 5)
        b.text(x, 656, t('Célomètre', 'Ceilometer'), 30, CYAN, weight=700)
    b.path(f'M94 {base}A36 14 0 0 1 166 {base}Z', CYAN)
    b.measure(250, ground, 250, base, '')
    b.measure(830, ground, 830, lost, '')
    b.lines(276, 440, t(('Hauteur', 'de la base'), ('Height', 'of base')), 34, AMBER, 'start', 700, 1.2)
    b.lines(856, 505, t(('Visibilité', 'verticale'), ('Vertical', 'visibility')), 34, AMBER, 'start', 700, 1.2)
    b.text(310, 246, t('Couche BKN ou OVC', 'BKN or OVC layer'), 34, INK, weight=700)
    b.text(890, 180, t('Ciel invisible', 'Sky obscured'), 34, INK, weight=700)
    b.text(570, 566, t('Air clair', 'Clear air'), 32, INK, 'end', 700)
    b.callout(420, 670, t('Altitude de l’aérodrome', 'Aerodrome elevation'), (420, ground + 7), INK, 28)


@diagram('ATPL_050_129')
def pro_050_129(b, t):
    """One colour for each observer; the airborne radar looks at the liquid part, the satellite at the frozen top."""
    ground, x, base, top = 650, 690, 566, 246
    b.rect(30, 130, 1140, ground - 130, '#24557f')
    b.rect(30, ground, 1140, 50, GROUND)
    b.poly([(x, 190), (x - 170, top + 4), (x + 170, top + 4)], PURPLE, opacity=.45)
    satellite(b, x, 166, .8)
    b.text(x + 84, 166, t('Satellite : sommet du nuage', 'Satellite: cloud top'), 28, '#d3c8ff', 'start', 700)

    b.poly([(352, 588), (x + 84, 540), (x + 84, 642)], CYAN, opacity=.5)
    b.poly([(958, 424), (x + 40, 392), (x + 40, 502)], AMBER, opacity=.6)
    b.rain(x - 74, x + 74, base + 4, ground, 24, color=INK)
    cumulonimbus(b, x, base, top, 390)
    b.text(x, 274, t('Cristaux de glace', 'Ice crystals'), 28, DARK, weight=700)
    b.lines(x, 480, t(('Eau', 'liquide'), ('Liquid', 'water')), 30, DARK, weight=700, gap=1.1)

    b.poly([(304, ground), (324, 596), (344, ground)], METAL)
    with b.group('translate(330 590) rotate(-4)'):
        b.path('M14-40Q-26 0 14 40Z', INK, DARK, 2)
        b.line(-4, 0, 26, 0, INK, 4)
    b.text(324, 676, t('Radar au sol : précipitations', 'Ground radar: precipitation'), 28, CYAN, weight=700)
    facing_left(b, 1050, 420, .78)
    b.text(1050, 350, t('Radar de bord', 'Airborne radar'), 30, AMBER, weight=700)

    b.path('M84 646Q110 470 250 390T412 290', stroke=GREEN, width=5, dash='2 13')
    b.line(420, 216, 420, 270, INK, 2.5)
    b.path('M420 218C386 200 384 148 420 146C456 148 454 200 420 218Z', GREEN, DARK, 2)
    b.rect(407, 268, 26, 22, INK, DARK, 2, 3)
    b.lines(48, 214, t(('Radiosonde :', 'pression, température,', 'humidité'), ('Radiosonde:', 'pressure, temperature,', 'humidity')), 28, GREEN, 'start', 700, 1.25)
    b.arrow(268, 448, 440, 448, GREEN, 7, size=24)
    b.text(354, 486, t('Dérive = vent', 'Drift = wind'), 28, GREEN, weight=700)


@diagram('ATPL_050_130')
def pro_050_130(b, t):
    """Amber covers the whole region, cyan one aerodrome; green is what the crew hears on the radio."""
    ground, cruise = 560, 300
    b.rect(32, 134, 1136, 564, '#24557f', AMBER, 5, 16)
    b.text(600, 168, t('Région : SIGMET, AIRMET, GAMET', 'Region: SIGMET, AIRMET, GAMET'), 32, AMBER, weight=700)
    b.poly([(35, ground), (300, ground), (360, 520), (410, 468), (446, 414), (476, 440), (506, 428), (560, 508), (610, ground), (1165, ground), (1165, 684), (1153, 695), (47, 695), (35, 684)], GROUND)
    b.rain(640, 730, 506, ground, 24, color='#a9ccff')
    cumulonimbus(b, 680, 502, 352, 200)
    for left, wide in ((46, 268), (846, 310)):
        b.rect(left, 424, wide, 264, CYAN, radius=12, opacity=.16)
        b.rect(left, 424, wide, 264, 'none', CYAN, 4, 12)

    b.curve([(190, ground - 8), (240, 520), (330, 370), (400, 310), (460, cruise), (640, cruise), (740, 306), (800, 360), (850, 480), (892, ground - 8)], INK, 5, dash='14 10')
    airliner(b, 520, cruise, .62)
    for reach in (26, 44, 62):
        b.curve([(590 + dx, cruise - 8 + dy) for dx, dy in (polar(reach, a) for a in range(30, 81, 10))], GREEN, 5)
    b.text(452, 238, t('En vol : VOLMET', 'In flight: VOLMET'), 32, GREEN, weight=700)

    b.rect(110, ground - 6, 180, 12, INK)
    tower(b, 76, ground, 72)
    b.lines(180, 624, t(('Départ :', 'METAR, TREND'), ('Departure:', 'METAR, TREND')), 31, CYAN, weight=700, gap=1.2)

    b.rect(862, ground - 6, 122, 12, INK)
    tower(b, 1006, ground, 72)
    for reach in (16, 30):
        for side in (0, 180):
            b.curve([(1006 + dx, ground - 84 + dy) for dx, dy in (polar(reach, side + a) for a in range(50, 131, 10))], GREEN, 4)
    parked(b, 1090, ground, .45, left=True)
    for foot in (1048, 1136):
        b.line(foot, ground, 1094, ground - 26, ORANGE, 4)
    b.lines(1001, 624, t(('Avions stationnés :', 'AD WRNG'), ('Parked aircraft:', 'AD WRNG')), 31, CYAN, weight=700, gap=1.2)
    b.lines(1010, 270, t(('Arrivée prévue :', 'TAF'), ('Planned arrival:', 'TAF')), 31, CYAN, weight=700, gap=1.2)
    b.text(1010, 392, t('Approche : ATIS', 'Approach: ATIS'), 31, GREEN, weight=700)


@diagram('ATPL_050_131')
def pro_050_131(b, t):
    """Same region twice: the jet runs on the cold side of the fronts, the cumulonimbus stand over the cold front."""
    upper, lower, deep = 172, 512, 180

    def see(points, top):
        """Map points, in thousandths of its width and depth, seen in perspective on a plane."""
        return [(600 + (x / 1000 - .5) * (820 + .3 * y), top + deep * y / 1000) for x, y in points]

    low, high = (480, 310), (120, 330)
    cold = dense([low, (468, 480), (430, 720), (365, 1000)])
    warm = dense([low, (590, 350), (695, 520), (775, 800)])

    def isobar(centre, size, lines=()):
        """Closed line around a centre, with a kink where it crosses each front."""
        kinks = []
        for line in lines:
            x, y = min(line, key=lambda p: abs(math.hypot(p[0] - centre[0], (p[1] - centre[1]) / 2.4) - size * 1.15))
            kinks.append(math.atan2((y - centre[1]) / 2.4, x - centre[0]))
        points = []
        for angle in (math.tau * i / 120 for i in range(120)):
            reach = size * (1 + .16 * sum(math.exp(-abs((angle - kink + math.pi) % math.tau - math.pi) / .3) for kink in kinks))
            points.append((centre[0] + reach * math.cos(angle), centre[1] + 2.4 * reach * math.sin(angle)))
        return points

    corners = [(0, 0), (1000, 0), (1000, 1000), (0, 1000)]
    for above, below in zip(see(corners, upper), see(corners, lower)):
        b.line(*above, *below, MUTED, 3, '3 11')
    ground = see(corners, lower)
    frame = b.clip('<path d="M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in ground) + 'Z"/>')
    with b.group(clip=frame):
        b.poly(ground, '#24548c')
        b.poly(see(cold[::-1] + warm + [(800, 1000)], lower), WARM)
        for size in (62, 118, 180, 250):
            b.poly(see(isobar(low, size, (cold, warm)), lower), stroke=INK, width=2.5)
        for size in (50, 92):
            b.poly(see(isobar(high, size), lower), stroke=INK, width=2.5)
        front(b, see(cold, lower), 'cold', 3)
        front(b, see(warm, lower), 'warm', 5)
    b.poly(ground, stroke=INK, width=4)
    for place, name, size, color in ((low, t('D', 'L'), 44, INK), (high, t('A', 'H'), 44, INK), ((820, 230), t('Tête', 'Frontal side'), 30, INK),
                                     ((590, 760), t('Secteur chaud', 'Warm sector'), 30, '#ffd0a6'), ((235, 820), t('Traîne', 'Rear side'), 30, INK)):
        (x, y), = see([place], lower)
        b.text(x, y, name, size, color, weight=700, halo=DARK)

    sky = see(corners, upper)
    b.poly(sky, '#1b3d66', INK, 4)
    b.curve(see([(20, 940), (170, 800), (310, 540), (410, 240), (530, 110), (680, 180), (850, 460), (960, 740)], upper), CYAN, 16, 46)
    b.path(closed(see([(185 + 135 * math.cos(math.tau * i / 16), 325 + 265 * math.sin(math.tau * i / 16)) for i in range(17)], upper)), stroke=AMBER, width=5, dash='16 11')
    rim = see([(450 + 128 * math.cos(math.tau * i / 14), 690 + 160 * math.sin(math.tau * i / 14)) for i in range(15)], upper)
    b.path(billows(rim), '#4a5f78', INK, 4)
    (x, y), = see([(190, 325)], upper)
    b.lines(x, y, t(('Turbulence', 'en air clair'), ('Clear-air', 'turbulence')), 28, AMBER, weight=700, gap=1.12)
    (x, y), = see([(450, 690)], upper)
    b.text(x, y, 'Cumulonimbus', 28, INK, weight=700)
    (x, y), = see([(700, 520)], upper)
    b.text(x, y, t('Courant-jet', 'Jet stream'), 32, CYAN, weight=700)

    b.text(210, 148, t('Temps significatif', 'Significant weather'), 32, INK, 'start', 700)
    b.text(210, 486, t('Carte de surface', 'Surface chart'), 32, INK, 'start', 700)
    airliner(b, 640, 424, .8)


@diagram('ATPL_090_106')
def pro_090_106(b, t):
    """Three written steps in order, and one voice line that never stops underneath."""
    left, right = 300, 890

    def step(x, y, number, value, color):
        b.circle(x, y, 23, color)
        b.text(x, y, number, 32, DARK, weight=700)
        b.text(x + 38, y, value, 34, INK, 'start', 700)

    airliner(b, 158, 372, .98)
    b.poly([(920, 578), (920, 330), (1040, 282), (1160, 330), (1160, 578)], METAL, INK, 3)
    b.rect(944, 350, 192, 136, DARK, INK, 4, 8)
    for radius in (22, 44):
        b.circle(1040, 418, radius, 'none', GREEN, 3)
    b.line(1040, 418, 1086, 380, GREEN, 4)
    b.rect(1008, 486, 64, 18, GREY)
    b.rect(944, 504, 192, 22, '#26323f', INK, 2, 4)
    sheet(b, 1050, 200, 78, 98, BLUE)
    b.text(1002, 170, t('Plan de vol', 'Flight plan'), 30, BLUE, 'end', 700)

    step(392, 172, '1', t('Notification : LOG ON', 'Notification: LOG ON'), BLUE)
    b.arrow(left, 226, 990, 226, BLUE, 10, size=34)
    step(460, 284, '2', t('Connexion', 'Connection'), GREEN)
    b.arrow(right, 334, left, 334, GREEN, 10, size=34)

    b.circle(332, 462, 23, PURPLE)
    b.text(332, 462, '3', 32, DARK, weight=700)
    for y, name, x, tail in ((422, t('Montant', 'Uplink'), 610, 760), (502, t('Descendant', 'Downlink'), 610, 460)):
        b.rect(x - 130, y - 30, 260, 56, PURPLE, radius=16)
        b.text(x, y - 2, name, 34, DARK, weight=700)
    b.arrow(470, 420, 372, 420, PURPLE, 10, size=34)
    b.line(750, 420, right, 420, PURPLE, 10, cap='butt')
    b.line(372, 500, 470, 500, PURPLE, 10, cap='butt')
    b.arrow(750, 500, right, 500, PURPLE, 10, size=34)

    b.poly([(158, 424), (158, 640), (1040, 640), (1040, 590)], stroke=ORANGE, width=9, closed=False)
    b.rect(406, 598, 384, 84, '#0e1c30', ORANGE, 4, 42)
    headset(b, 468, 636, .66, ORANGE)
    b.text(520, 640, t('Veille vocale', 'Voice watch'), 36, ORANGE, 'start', 700)


@diagram('ATPL_090_107')
def pro_090_107(b, t):
    """The farther from the destination, the wider the source: VOLMET, then D-ATIS, then the ATIS of one aerodrome."""
    ground, cruise = 560, 312
    b.rect(30, 130, 1140, ground - 130, '#24557f')
    b.rect(30, ground, 1140, 140, GROUND)
    b.curve([(70, ground - 6), (130, 510), (220, 380), (290, 324), (350, cruise), (600, cruise), (780, cruise), (840, 322), (900, 384), (960, 480), (1010, ground - 6)], INK, 5, dash='14 10')
    airliner(b, 430, cruise, .66)
    airliner(b, 846, 326, .5, -16)

    for x, side in ((216, 1), (312, 1), (572, -1)):
        tower(b, x, ground, 54)
        b.rect(min(x + side * 12, x + side * 78), ground - 5, 66, 10, INK)
    antenna(b, 430, ground, 92, CYAN, (20, 36))
    link(b, (430, ground - 92), (430, cruise), CYAN, 7, 26, (20, 32))
    b.text(430, 606, 'VOLMET', 38, CYAN, weight=700)
    b.text(430, 656, t('Plusieurs aérodromes', 'Several aerodromes'), 32, INK, weight=700)

    tower(b, 1100, ground, 104)
    b.rect(960, ground - 5, 110, 10, INK)
    for reach in (26, 46, 66):
        b.curve([(1100 + dx, ground - 112 + dy) for dx, dy in (polar(reach, a) for a in range(270, 331, 10))], ORANGE, 5)
    b.text(1010, 606, 'ATIS', 38, ORANGE, weight=700)
    b.text(1010, 656, t('Un aérodrome', 'One aerodrome'), 32, INK, weight=700)

    b.curve([(1100, 440), (1080, 320), (1010, 244), (860, 214), (680, 232), (520, 286)], '#8fc0ff', 6, 28, '15 10')
    sheet(b, 700, 184, 70, 88, BLUE)
    b.text(750, 160, 'D-ATIS', 38, '#8fc0ff', 'start', 700)
    b.text(886, 160, t('Texte à bord', 'Text on board'), 32, INK, 'start', 700)


@diagram('ATPL_090_108')
def pro_090_108(b, t):
    """Whoever sees the ground lands at the nearest suitable aerodrome; whoever stays in cloud follows the published procedure."""
    columns, wide = (215, 600, 985), 350
    airliner(b, 420, 172, .6)
    headset(b, 548, 168, .62, INK, lost=True)
    b.text(604, 170, t('Contact perdu', 'Contact lost'), 36, INK, 'start', 700)
    b.rect(370, 216, 460, 54, INK, radius=12)
    b.text(600, 243, t('Essayer tous les moyens', 'Try all means'), 32, DARK, weight=700)
    for x in columns:
        b.arrow(x, 292, x, 322, MUTED, 6, size=20)
    b.poly([(600, 270), (600, 292)], stroke=MUTED, width=6, closed=False)
    b.line(columns[0], 292, columns[2], 292, MUTED, 6)

    names = (t('VFR en VMC', 'VFR in VMC'), t('IFR, reste en VMC', 'IFR, stays in VMC'), t('IFR en IMC', 'IFR in IMC'))
    for x, name, color in zip(columns, names, (GREEN, GREEN, ORANGE)):
        b.rect(x - wide / 2, 324, wide, 170, SKY, color, 5, 14)
        b.text(x, 466, name, 32, INK, weight=700)
    b.circle(96, 372, 22, AMBER)
    for angle in range(0, 360, 45):
        (x1, y1), (x2, y2) = polar(29, angle), polar(38, angle)
        b.line(96 + x1, 372 + y1, 96 + x2, 372 + y2, AMBER, 5)
    b.side_aeroplane(236, 392, .74, gear=False)
    airliner(b, 640, 386, .68)
    b.cloud(516, 392, 1.05, CLOUD)
    airliner(b, 985, 386, .68)
    for x, y, size in ((900, 398, 1), (1070, 396, 1), (985, 420, .9)):
        b.cloud(x, y, size, CLOUD, .82)

    b.rect(40, 560, 735, 136, PANEL, GREEN, 5, 14)
    for x in columns[:2]:
        b.arrow(x, 498, x, 556, GREEN, 10, size=32)
    b.arrow(columns[2], 498, columns[2], 556, ORANGE, 10, size=32)
    b.poly([(96, 676), (134, 586), (170, 586), (208, 676)], GREY, INK, 3)
    b.line(152, 668, 152, 592, INK, 5, '16 11', 'butt')
    tower(b, 250, 676, 88)
    b.lines(300, 628, t(('Terrain approprié', 'le plus proche'), ('Nearest suitable', 'aerodrome')), 36, INK, 'start', 700, 1.2)
    b.rect(810, 560, wide, 136, PANEL, ORANGE, 5, 14)
    sheet(b, 868, 628, 76, 100, ORANGE)
    b.lines(922, 628, t(('Procédure', 'de panne'), ('Failure', 'procedure')), 36, INK, 'start', 700, 1.2)


@diagram('ATPL_090_109')
def pro_090_109(b, t):
    """One question at the top, two answers, and the same content for both messages underneath."""
    for x, color, dark, signal, name in ((305, RED, '#5a1f33', 'MAYDAY', t('Détresse', 'Distress')), (895, ORANGE, '#5a3a1c', 'PAN PAN', t('Urgence', 'Urgency'))):
        b.rect(x - 275, 262, 550, 296, dark, color, 5, 16)
        b.text(x, 308, signal, 62, INK, weight=700)
        b.text(x, 366, name, 38, color, weight=700)
    b.poly([(600, 132), (790, 196), (600, 260), (410, 196)], INK)
    b.text(600, 196, t('Aide immédiate ?', 'Immediate help?'), 32, DARK, weight=700)
    b.poly([(408, 196), (305, 196), (305, 224)], stroke=RED, width=10, closed=False)
    b.arrow(305, 200, 305, 258, RED, 10, size=34)
    b.poly([(792, 196), (895, 196), (895, 224)], stroke=ORANGE, width=10, closed=False)
    b.arrow(895, 200, 895, 258, ORANGE, 10, size=34)
    b.text(284, 200, t('Oui', 'Yes'), 38, RED, 'end', 700)
    b.text(916, 200, t('Non', 'No'), 38, ORANGE, 'start', 700)

    airliner(b, 325, 464, 1.35)
    b.path('M340 492C322 464 296 486 282 468C276 486 250 480 226 492C252 496 244 510 268 508C280 524 320 524 340 508Z', AMBER, RED, 5)
    airliner(b, 895, 464, 1.35)
    # The same engine only shakes: the flight goes on.
    b.poly([(862 + 16 * i, 526 + 16 * (i % 2)) for i in range(9)], stroke=AMBER, width=6, closed=False)

    b.rect(30, 578, 1140, 120, '#3d4a5a', METAL, 4, 16)
    b.poly([(96, 638), (126, 608), (216, 608), (216, 668), (126, 668)], INK)
    b.circle(128, 638, 8, '#3d4a5a')
    b.text(240, 638, t('Qui', 'Who'), 42, INK, 'start', 700)
    with b.group('translate(520 638) rotate(45)'):
        b.path('M-8 44V-8A22 22 0 0 1-12-42V-22H12V-42A22 22 0 0 1 8-8V44Z', INK)
    b.text(572, 638, t('Quoi', 'What'), 42, INK, 'start', 700)
    b.path('M880 674C862 644 852 634 852 620A28 28 0 0 1 908 620C908 634 898 644 880 674Z', INK)
    b.circle(880, 620, 11, '#3d4a5a')
    b.text(930, 638, t('Où', 'Where'), 42, INK, 'start', 700)


@diagram('ATPL_090_110')
def pro_090_110(b, t):
    """The limit is the tangent from the top of the antenna: above it the line of sight is free, below it the Earth hides the aeroplane."""
    centre, radius, mast, where = (400, 1630), 1100, 80, -13

    def at(degrees, up):
        """Point above the surface, at an angle from the top of the Earth."""
        dx, dy = polar(radius + up, degrees)
        return centre[0] + dx, centre[1] + dy

    arc = lambda up: [at(-22 + 65 * i / 40, up) for i in range(41)]
    frame = b.clip('<rect x="30" y="130" width="1140" height="570"/>')
    grazing = where + math.degrees(math.acos(radius / (radius + mast)))
    tip, touch = at(where, mast), at(grazing, 0)
    slope = (touch[1] - tip[1]) / (touch[0] - tip[0])
    beyond = lambda x: (x, tip[1] + slope * (x - tip[0]))
    with b.group(clip=frame):
        b.rect(30, 130, 1140, 570, '#1d4468')
        b.poly(arc(382) + arc(318)[::-1], '#6f5fc0')
        b.poly([(30, 700)] + arc(0) + [(1170, 700)], GROUND)
        b.curve(arc(0), INK, 4)
    b.line(*tip, *beyond(1165), AMBER, 5, '4 13')
    with b.group(f'rotate({where} {tip[0]:.1f} {tip[1]:.1f})'):
        antenna(b, tip[0], tip[1] + mast, mast, INK, (22, 40))
    high = 900, 392
    link(b, tip, high, GREEN, 9, 32, (52, 88))
    airliner(b, *high, .62)
    link(b, tip, (272, 134), PURPLE, 8, 30, (48, 0))

    low = 1012, 648
    with b.group(f'translate({low[0]} {low[1]}) scale(.46)'):
        b.add('<g opacity=".6">')
        airliner(b, 0, 0, 1)
        b.add('</g>')
    b.text(560, 392, t('Vue directe', 'Line of sight'), 34, GREEN, weight=700)
    b.callout(660, 500, t('Horizon radio', 'Radio horizon'), touch, AMBER, 34, weight=700)
    b.text(172, 640, t('Station au sol', 'Ground station'), 32, INK, weight=700)
    b.text(520, 200, t('Ionosphère', 'Ionosphere'), 34, INK, weight=700, turn=6)
    headset(b, 564, 660, .6, INK, lost=True)
    b.line(858, 664, 948, 654, INK, 2.5)
    b.circle(948, 654, 5, INK)
    b.text(848, 664, t('Hors de portée', 'Out of range'), 34, INK, 'end', 700)
