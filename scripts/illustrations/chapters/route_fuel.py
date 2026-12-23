"""Flight planning: choice of a visual route, altitude on a cold day, navigation log and fuel items."""
import math

from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, EDGE, GREEN, GROUND, INK, MUTED, ORANGE, PANEL, RED, SKY, polar
from .pbn_radio import dial
from .radar_planning import airliner
from .winds_automation import thermometer

LAND, STRIP, WATER, ROAD, PALE, METAL = '#1b3338', '#35545b', '#3f7f9c', '#d9a066', '#8fb9ff', '#9db2c8'


@diagram('ATPL_033_101')
def pro_033_101(b, t):
    """The corridor is the set of points within one distance of the route, so its width is the same in the bends."""
    departure, bridge, town, arrival = route = [(128, 246), (372, 520), (790, 548), (1074, 336)]
    zone, half = [(476, 196), (670, 158), (790, 232), (768, 398), (550, 420), (458, 330)], 48
    b.rect(30, 134, 1140, 564, LAND, EDGE, 3, 14)
    with b.group(clip=b.clip('<rect x="32" y="136" width="1136" height="560" rx="13"/>')):
        b.poly(route, stroke=INK, width=2 * half + 5, closed=False)
        b.poly(route, stroke=STRIP, width=2 * half, closed=False)
        b.curve([(392, 120), (406, 240), (388, 400), bridge, (346, 620), (380, 720)], WATER, 16)
        x, y = town
        b.poly([(x - 44, y + 12), (x - 30, y - 24), (x + 4, y - 36), (x + 40, y - 18), (x + 46, y + 18), (x + 8, y + 36), (x - 30, y + 32)], ROAD)
        b.curve([(10, 684), (200, 676), (312, 606), bridge, (480, 594), (640, 604), town, (834, 440), (860, 300), (850, 120)], ROAD, 9)
    for side in (-1, 1):   # parapets of the bridge
        b.poly([(x, 520 + side * y) for x, y in ((346, 20), (354, 11), (390, 11), (398, 20))], stroke=INK, width=5, closed=False)
    b.poly(zone, b.hatch(RED, 4, 20), RED, 5)
    b.line(*departure, *arrival, MUTED, 5, '18 12')
    b.poly(route, stroke=BLUE, width=9, closed=False)
    for x, y in (departure, arrival):
        b.circle(x, y, 19, INK, BLUE, 6)
        b.line(x - 18, y + 10, x + 18, y - 10, BLUE, 8, cap='butt')
    aid = 1056, 478
    b.poly([(aid[0] + dx, aid[1] + dy) for dx, dy in (polar(26, 60 * i + 30) for i in range(6))], '#2d62ad', INK, 4)
    b.circle(*aid, 5, INK)

    lean = lambda a, c: math.degrees(math.atan2(c[1] - a[1], c[0] - a[0]))
    b.text(128, 164, t('Départ', 'Departure'), 30, INK, weight=700)
    b.text(1074, 264, t('Arrivée', 'Arrival'), 30, INK, weight=700)
    b.text(290, 236, t('Ligne directe', 'Direct line'), 28, MUTED, weight=700, turn=lean(departure, arrival))
    b.lines(620, 344, t(('Zone', 'réglementée'), ('Restricted', 'area')), 30, '#ffc2c9', weight=700, gap=1.15, halo=LAND)
    b.text(590, 509, t('Route retenue', 'Chosen route'), 30, PALE, weight=700, turn=lean(bridge, town))
    b.callout(174, 570, t('Repère sûr', 'Reliable landmark'), (344, 530), ROAD, 28, weight=700)
    b.text(1060, 532, t('Aide radio', 'Radio aid'), 30, PALE, weight=700)
    b.callout(930, 640, t('Couloir des obstacles', 'Obstacle corridor'), (918, 512), INK, 30, weight=700)
    b.arrow(1130, 222, 1130, 176, MUTED, 6, size=24)
    b.text(1130, 158, 'N', 28, MUTED, weight=700)


@diagram('ATPL_033_102')
def pro_033_102(b, t):
    """Six pressure steps on both sides: lower and thinner on the right, above the same mountain and the same sea."""
    sea, summit, step = 640, 472, 62
    for left, name, lowered, thickness, color, margin, shade in (
            (30, t('Atmosphère type', 'Standard atmosphere'), 0, 1, GREEN, t('Marge prévue', 'Planned margin'), SKY),
            (770, t('Air froid, QNH bas', 'Cold air, low QNH'), 26, .72, RED, t('Marge réelle', 'Actual margin'), '#1e4263')):
        layer = lambda i: sea + lowered - i * step * thickness
        peak = left + 170
        b.rect(left, 188, 400, sea - 188, shade)
        for i in range(1, 6):
            b.line(left, layer(i), left + 400, layer(i), METAL, 3, cap='butt')
        b.line(left, layer(6), left + 400, layer(6), INK, 5, cap='butt')
        b.poly([(left, sea), (left + 40, 596), (left + 84, 568), (peak, summit), (left + 232, 552), (left + 290, 572), (left + 400, sea)], GROUND)
        b.side_aeroplane(left + 78, layer(6) - 8, .52)
        b.arrow(peak, (summit + layer(6)) / 2, peak, layer(6), color, 7, size=20)
        b.arrow(peak, (summit + layer(6)) / 2, peak, summit, color, 7, size=20)
        b.text(peak + 17, (layer(6) + layer(5)) / 2, margin, 27, color, 'start', 700)
        b.text(left + 200, 160, name, 30, INK, weight=700)
    b.line(200, summit, 940, summit, MUTED, 3, '4 10')
    b.line(30, sea, 1170, sea, PALE, 5)
    b.text(600, 672, t('Niveau de la mer', 'Mean sea level'), 30, PALE, weight=700)
    for x in (510, 690):
        dial(b, x, 262, 60, ((40, .78), (290, .52)), 'ALT')
    b.text(600, 262, '=', 48, INK, weight=700)
    b.lines(600, 366, t(('Même', 'indication'), ('Same', 'reading')), 30, INK, weight=700, gap=1.15)
    b.lines(600, 544, t(('Couches', 'de pression'), ('Pressure', 'layers')), 28, METAL, weight=700, gap=1.15)
    b.line(430, sea - 2 * step, 512, 536, METAL, 3)
    b.line(770, sea + 26 - 2 * step * .72, 688, 552, METAL, 3)


def elapsed(b, x, y, radius, spans):
    """Clock face with one slice for each (first angle, last angle, colour)."""
    b.circle(x, y, radius, INK, METAL, radius * .14)
    for first, last, color in spans:
        (x1, y1), (x2, y2) = polar(radius * .86, first), polar(radius * .86, last)
        b.path(f'M{x} {y}L{x + x1:.1f} {y + y1:.1f}A{radius * .86:.1f} {radius * .86:.1f} 0 0 1 {x + x2:.1f} {y + y2:.1f}Z', color, DARK, 2.5)


@diagram('ATPL_033_103')
def pro_033_103(b, t):
    """Six boxes read like two lines of text; the wind and the distance come in from outside the chain."""
    first, second, third = 195, 600, 1005
    upper, lower = 322, 536
    for x, top, height in ((first, 138, 262), (second, 138, 262), (third, 222, 178), (first, 456, 240), (second, 456, 160)):
        b.rect(x - 165, top, 330, height, PANEL, EDGE, 3, 14)
    b.rect(third - 165, 456, 330, 240, GREEN, radius=14)
    for y in (upper, lower):
        for x in (first, second):
            b.arrow(x + 169, y, x + 238, y, INK, 10, size=28)
    b.poly([(third, 402), (third, 428), (first, 428)], stroke=INK, width=10, closed=False)
    b.arrow(first, 423, first, 456, INK, 10, size=26)

    dial(b, first - 48, 224, 62, ((40, .78), (290, .52)), 'ALT')
    thermometer(b, first + 70, 222, .5, INK)
    b.lines(first, 344, t(('Altitude-pression,', 'OAT'), ('Pressure altitude,', 'OAT')), 30, INK, weight=700, gap=1.2)
    airspeed, correction = 200, 16
    b.side_aeroplane(second - 4, 204, .8, gear=False)
    b.arrow(second - airspeed / 2, 264, second + airspeed / 2, 264, INK, 9, size=28)
    b.lines(second, 344, t(('Vitesse', 'propre'), ('True', 'airspeed')), 30, INK, weight=700, gap=1.2)

    # The wind blows straight across the track, so the ground speed is the airspeed times the cosine of the correction.
    b.line(third - 145, 292, third + 145, 292, AMBER, 5, '14 10')
    b.aeroplane(third - 30, 292, .6, 90 - correction)
    b.text(third, 370, t('Correction et cap', 'Correction and heading'), 26, INK, weight=700)
    b.arrow(third + 135, 142, third + 135, 276, CYAN, 9, size=28)
    mast = third - 152
    b.line(mast, 142, mast, 210, METAL, 6)
    for i in range(4):
        b.poly([(mast + 4 + 13 * i, 144 + 1.5 * i), (mast + 17 + 13 * i, 145.5 + 1.5 * i), (mast + 17 + 13 * i, 168.5 - 1.5 * i), (mast + 4 + 13 * i, 170 - 1.5 * i)], INK if i % 2 else CYAN)
    b.text(third + 14, 180, t('Vent prévu', 'Forecast wind'), 30, CYAN, weight=700)

    ground = airspeed * math.cos(math.radians(correction))
    b.side_aeroplane(first - 4, 512, .7, gear=False)
    b.arrow(first - ground / 2, 570, first + ground / 2, 570, AMBER, 9, size=28)
    b.rect(first - 125, 584, 250, 14, GROUND, radius=4)
    b.text(first, 648, t('Vitesse sol', 'Ground speed'), 32, AMBER, weight=700)
    elapsed(b, second, 514, 42, ((0, 75, GREEN),))
    b.text(second, 588, t('Temps de la branche', 'Leg time'), 30, GREEN, weight=700)
    b.line(452, 662, 530, 662, AMBER, 5)
    for x in (452, 530):
        b.circle(x, 662, 9, AMBER)
    b.text(620, 662, 'Distance', 30, AMBER, weight=700)
    b.arrow(718, 694, 718, 622, AMBER, 9, size=28)
    elapsed(b, third, 548, 74, ((0, 70, METAL), (70, 130, METAL), (130, 205, GREEN)))
    b.text(third, 658, t('Temps cumulé', 'Accumulated time'), 34, DARK, weight=700)


@diagram('ATPL_033_109')
def pro_033_109(b, t):
    """Each colour runs over the part of the flight that its fuel item pays for; the green block belongs to no part."""
    ground, path = 566, 558
    b.rect(30, ground, 1140, 14, GROUND)
    for x in (128, 700, 1050):
        b.rect(x, ground - 4, 112, 10, INK, radius=2)
    b.path(f'M44 {path}H130', stroke=METAL, width=11, cap='butt')
    b.path(f'M640 512C664 523 690 440 790 440H890C970 440 964 503 1020 530L1078 {path}H1120', stroke=ORANGE, width=10, cap='butt')
    b.path(f'M130 {path}H180C250 {path} 280 376 400 376H530C600 376 572 481 640 512L740 {path}H770', stroke=BLUE, width=10, cap='butt')
    b.circle(640, 512, 12, INK, DARK, 3)
    airliner(b, 466, 372, .55)
    b.rect(206, 136, 520, 126, PANEL, GREEN, 4, 16)
    b.cloud(296, 188, .8)
    b.arrow(368, 234, 228, 234, CYAN, 8, size=24)
    b.lines(550, 199, t(('Réserve de route :', 'les imprévus'), ('Contingency fuel:', 'the unforeseen')), 32, GREEN, weight=700, gap=1.2)
    b.text(466, 314, t('Carburant d’étape', 'Trip fuel'), 32, PALE, weight=700)
    b.text(880, 396, t('Carburant de dégagement', 'Alternate fuel'), 32, ORANGE, weight=700)
    b.text(450, 470, t('Approche', 'Missed'), 28, INK, weight=600)
    b.callout(450, 504, t('interrompue', 'approach'), (628, 511), INK, 28)
    b.callout(50, 672, t('Carburant de roulage', 'Taxi fuel'), (86, path), METAL, 32, 'start', 700)
    for x, name in ((184, t('Départ', 'Departure')), (756, 'Destination'), (1070, t('Dégagement', 'Alternate'))):
        b.text(x, 612, name, 30, INK, weight=700)
