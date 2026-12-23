"""Operator rules: levels of rules, operator and commander, decision gates of a flight, approach in fog, required equipment."""
import math

from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, EDGE, GREEN, GREY, GROUND, INK, MUTED, ORANGE, PANEL, PURPLE, RED
from .control_fuel import pencil
from .earth_loading import jet
from .ifr_procedures import barrier
from .pbn_radio import parked
from .radar_planning import airliner

METAL, GLASS, SKIN, NAVY, STORM = '#9db2c8', '#2b4a6b', '#e0a37c', '#1a2d45', '#6f8298'


def captain(b, x, foot, scale):
    """Head and shoulders of the commander, about 130 × 150 at scale 1, with the cap and four stripes."""
    with b.group(f'translate({x} {foot}) scale({scale})'):
        b.path('M-64 0V-22Q-62-52-30-58L-12-64H12L30-58Q62-52 64-22V0Z', INK, DARK, 2)
        b.poly([(-6, -60), (6, -60), (10, -6), (0, 0), (-10, -6)], DARK)
        for side in (-1, 1):
            b.poly([(side * 26, -58), (side * 56, -48), (side * 60, -30), (side * 26, -40)], DARK)
            for i in range(4):
                b.line(side * (32 + 7 * i), -55 + 2.6 * i, side * (32 + 7 * i), -40 + 2.6 * i, AMBER, 3, cap='butt')
        b.rect(-11, -74, 22, 18, SKIN)
        b.circle(0, -94, 27, SKIN, DARK, 2)
        b.path('M-32-104Q-46-136 0-142Q46-136 32-104Z', '#24415f', INK, 3)
        b.path('M-32-104Q0-116 32-104Q22-92 0-94Q-22-92-32-104Z', DARK, INK, 2)
        b.circle(0, -122, 7, AMBER)


def seats(b, x, floor, scale, count, color):
    """Row of seats seen from the side and facing right, centred on x; each is 60 × 80 at scale 1."""
    with b.group(f'translate({x} {floor}) scale({scale})'):
        for i in range(count):
            left = (i - count / 2) * 64
            b.path(f'M{left + 12:.1f}-8L{left + 8:.1f} 0M{left + 44:.1f}-8L{left + 48:.1f} 0', stroke=METAL, width=5)
            b.path(f'M{left + 7:.1f}-72L{left + 16:.1f}-18H{left + 50:.1f}', stroke=color, width=15)
            b.path(f'M{left + 24:.1f}-40H{left + 46:.1f}', stroke=METAL, width=6)


@diagram('ATPL_070_101')
def pro_070_101(b, t):
    """The rules come down one floor at a time, then cross from the operator to the commander."""
    left, right, wall, ground = 40, 880, 458, 654
    floors = ((140, 272, '#1d3048'), (286, 424, '#1d3048'), (438, ground, '#20405c'))
    b.rect(30, ground, 1140, 46, GROUND)
    b.rect(left - 10, 130, right - left + 20, ground - 130, METAL, radius=4)
    for top, bottom, color in floors:
        b.rect(left, top, right - left, bottom - top, color)
    b.rect(wall - 5, 438, 10, 98, METAL)

    # Globe and book of the annex
    b.circle(272, 206, 50, '#3d6f9c', MUTED, 3)
    b.line(222, 206, 322, 206, MUTED, 2.5)
    b.path('M272 156Q226 206 272 256Q318 206 272 156M233 177Q272 194 311 177M233 235Q272 218 311 235', stroke=MUTED, width=2.5)
    b.rect(362, 162, 70, 92, STORM, MUTED, 3, 5)
    b.line(377, 162, 377, 254, MUTED, 3)
    b.lines(484, 207, t(('OACI', 'annexe 6'), ('ICAO', 'Annex 6')), 38, INK, 'start', 700, 1.2)

    # Shelf of binders: the two that rule an airline flight carry their names
    for i, name in enumerate(('ORO', 'CAT', '', '', '')):
        x = 222 + 44 * i
        b.rect(x, 304, 40, 100, STORM if name else '#3c5069', MUTED, 2, 4)
        if name:
            b.text(x + 20, 354, name, 32, INK, weight=700, turn=-90)
        else:
            b.rect(x + 10, 320, 20, 30, MUTED, opacity=.5)
    b.rect(210, 404, 240, 9, METAL)
    b.lines(484, 355, t(('Règlement', 'européen'), ('European', 'regulation')), 38, INK, 'start', 700, 1.2)

    # Operator: the manual being written
    b.lines(286, 486, t(('Exploitant', 'écrit son manuel'), ('Operator', 'writes its manual')), 34, AMBER, weight=700, gap=1.2)
    with b.group('translate(44 0)'):
        b.rect(74, 626, 250, 11, METAL)
        for foot in (88, 310):
            b.line(foot, 637, foot, ground, METAL, 7, cap='butt')
        b.path('M196 620C166 602 130 602 98 610V552C130 542 166 544 196 560C226 544 262 542 294 552V610C262 602 226 602 196 620Z', AMBER, DARK, 3)
        b.line(196, 560, 196, 620, DARK, 3)
        for side in (-1, 1):
            for y in (566, 580, 594):
                b.line(196 + side * 24, y, 196 + side * 78, y - 6, '#8a6420', 4)
        pencil(b, 292, 564, 72, 50, INK)

    # Commander: cap and flight bag
    b.lines(676, 486, t(('Commandant', 'décide le jour du vol'), ('Commander', 'decides on the day')), 34, GREEN, weight=700, gap=1.2)
    captain(b, 650, ground, .86)
    b.path('M756 596V584H796V596', stroke=METAL, width=6)
    b.rect(730, 596, 92, 56, '#7a4d2a', DARK, 3, 7)
    b.rect(766, 612, 20, 14, AMBER)

    b.arrow(100, 216, 100, 344, INK, 12, size=34)
    b.arrow(100, 366, 100, 494, INK, 12, size=34)
    b.arrow(394, 590, 560, 590, INK, 12, size=34)
    parked(b, 1036, ground, 1.05)


@diagram('ATPL_070_102')
def pro_070_102(b, t):
    """Five files come down to the aeroplane; the last word is in the cockpit."""
    top, bottom, ground, wide = 184, 372, 676, 212
    colors = (PURPLE, ORANGE, CYAN, BLUE, AMBER)
    names = (t(('Certificat', '(AOC)'), ('Certificate', '(AOC)')), t(('Altitudes', 'minimales'), ('Minimum', 'altitudes')), t(('Espace', 'RVSM'), ('RVSM', 'airspace')),
             t(('Minimums',), ('Minima',)), t(('Passagers', 'et issues'), ('Passengers', 'and exits')))
    b.rect(30, ground, 1140, 24, GROUND)
    b.text(600, 147, t('L’exploitant prépare', 'The operator prepares'), 34, INK, weight=700)
    middles = [30 + wide / 2 + i * (wide + 20) for i in range(5)]
    for x, color, rows in zip(middles, colors, names):
        b.path(f'M{x - 106} {top + 12}V{top - 4}Q{x - 106} {top - 12} {x - 98} {top - 12}H{x - 40}L{x - 24} {top + 12}Z', color)
        b.rect(x - wide / 2, top, wide, bottom - top, PANEL, color, 4, 8)
        b.line(x, bottom, x, 396, MUTED, 3)
        b.lines(x, 328, rows, 28, color, weight=700, gap=1.15)
    b.line(middles[0], 396, middles[-1], 396, MUTED, 3)
    b.arrow(600, 396, 600, 530, MUTED, 6, size=24)

    stamp, relief, levels, runway, cabin = middles
    b.rect(stamp - 36, 198, 72, 88, INK, DARK, 2, 5)
    for y in (214, 228, 242):
        b.line(stamp - 24, y, stamp + 24, y, GREY, 4)
    b.circle(stamp + 24, 268, 19, PURPLE, DARK, 3)
    b.path(f'M{stamp + 15} 268L{stamp + 22} 275L{stamp + 34} 261', stroke=DARK, width=5)

    b.poly([(relief - 86, 286), (relief - 46, 248), (relief - 26, 258), (relief + 14, 226), (relief + 46, 262), (relief + 62, 254), (relief + 86, 286)], '#7c8a5c')
    b.line(relief - 86, 210, relief + 86, 210, ORANGE, 5, '14 9')

    for y in (222, 278):
        airliner(b, levels - 14, y, .44)
    b.arrow(levels + 62, 250, levels + 62, 216, CYAN, 4, size=14)
    b.arrow(levels + 62, 250, levels + 62, 284, CYAN, 4, size=14)

    b.poly([(runway - 60, 292), (runway - 14, 252), (runway + 14, 252), (runway + 60, 292)], GREY, INK, 3)
    b.line(runway, 288, runway, 257, INK, 4, '9 8', 'butt')
    b.cloud(runway, 230, .58)

    seats(b, cabin - 32, 290, .95, 2, AMBER)
    b.rect(cabin + 42, 206, 44, 84, NAVY, GREEN, 4, 8)
    b.arrow(cabin + 48, 246, cabin + 82, 246, GREEN, 6, size=16)

    jet(b, 740, ground - 150 * .66, .66, True)
    b.line(214, 500, 446, 560, GREEN, 3)
    b.circle(446, 560, 6, GREEN)
    b.circle(150, 494, 78, NAVY, GREEN, 5)
    captain(b, 150, 556, .82)
    b.lines(150, 612, t(('Le commandant', 'décide'), ('The commander', 'decides')), 32, GREEN, weight=700, gap=1.2)


@diagram('ATPL_070_103')
def pro_070_103(b, t):
    """Hoops along one path: the take-off alternate is chosen on the ground, and used, if ever, after the climb starts."""
    axis, ground, peak = 588, 634, 330
    first, second, third, fourth, fifth = 112, 294, 484, 860, 1000
    path = [(36, axis), (200, axis), (420, axis), (540, axis), (590, 574), (650, 516), (720, 430), (790, 356), (fourth, peak), (926, 356), (fifth, 452), (1064, 548), (1104, 580), (1160, axis)]
    hoops = (((first, axis), CYAN), ((second, axis), ORANGE), ((third, axis), GREEN), ((fourth, peak), PURPLE), ((fifth, 452), AMBER))
    b.rect(30, ground, 1140, 66, GROUND)
    for start, end in ((520, 690), (1040, 1166)):
        b.rect(start, ground - 5, end - start, 14, INK)
    b.rect(760, ground - 5, 120, 14, ORANGE)
    b.curve([(700, 455), (738, 482), (774, 540), (806, ground - 10)], ORANGE, 5, 22, '13 10')

    def hoop(x, y, color, front):
        """Half of the hoop, so that the path goes through it."""
        b.path(f'M{x} {y - 48}A17 48 0 0 {int(front)} {x} {y + 48}', stroke=color, width=9)

    for spot, color in hoops:
        hoop(*spot, color, False)
    b.curve(path, INK, 6, 24)
    for spot, color in hoops:
        hoop(*spot, color, True)
    airliner(b, 655, 510, .56, 48)

    b.lines(first, 324, t(('Dossier', 'et carburant'), ('Documents', 'and fuel')), 29, CYAN, weight=700, gap=1.2)
    b.lines(second, 246, t(('Dégagement', 'au décollage'), ('Take-off', 'alternate')), 29, ORANGE, weight=700, gap=1.2)
    b.lines(third, 324, t(('Avion propre,', 'cabine prête'), ('Clean aeroplane,', 'cabin ready')), 29, GREEN, weight=700, gap=1.2)
    b.lines(fourth, 222, t(('Équipage au poste,', 'oxygène'), ('Crew at station,', 'oxygen')), 29, PURPLE, weight=700, gap=1.2)
    b.lines(1092, 318, t(('Météo,', 'longueur', 'de piste'), ('Weather,', 'runway', 'length')), 29, AMBER, weight=700, gap=1.2)

    for x, top, color in ((first, 506, CYAN), (second, 428, ORANGE), (third, 512, GREEN)):
        b.line(x, top, x, axis - 56, color, 3)
    # Clipboard and fuel drop
    b.rect(50, 402, 70, 92, INK, CYAN, 5, 7)
    b.rect(70, 394, 30, 16, CYAN, radius=4)
    for y in (430, 448, 466):
        b.line(64, y, 106, y, GREY, 5)
    b.path('M154 422Q178 458 178 472A24 24 0 0 1 130 472Q130 458 154 422Z', CYAN, DARK, 2)
    # Another aerodrome, off the route: the same sign as beside the climb
    b.rect(232, 402, 124, 14, ORANGE)
    b.curve([(238, 330), (276, 334), (308, 356), (326, 394)], ORANGE, 5, 22, '12 9')
    # Clean wing over the cabin seats
    b.aerofoil(448, 418, 150, 0, METAL)
    seats(b, third, 500, .66, 3, GREEN)
    # Pilot with the oxygen mask on
    with b.group(f'translate({fourth} 514)'):
        b.path('M-52 0V-14Q-50-38-24-44H24Q50-38 52-14V0Z', INK, DARK, 2)
        b.circle(0, -72, 32, SKIN, DARK, 2)
        b.path('M-32-76A32 32 0 0 1 32-76Q0-92-32-76Z', '#4a3020', DARK, 2)
        for side in (-1, 1):
            b.circle(side * 11, -76, 3.5, DARK)
            b.line(side * 14, -60, side * 31, -70, DARK, 4)
        b.path('M0-70Q18-66 17-52Q14-38 0-38Q-14-38-17-52Q-18-66 0-70Z', PURPLE, DARK, 2.5)
        b.path('M0-40Q4-14 40 0', stroke=PURPLE, width=9, cap='butt')
    # Rain on the arrival runway
    b.cloud(1108, 424, .7)
    b.rain(1076, 1144, 446, 552, 26)


@diagram('ATPL_070_104')
def pro_070_104(b, t):
    """Decision heights in the ratio 4 : 2 : 1; the pile of equipment grows as they come down."""
    ground, first, start, slope = 620, 320, 250, .7
    fog = b.uid('fog')
    b.add(f'<defs><linearGradient id="{fog}" x2="0" y2="1"><stop offset="0" stop-color="{STORM}" stop-opacity="0"/><stop offset="1" stop-color="{STORM}"/></linearGradient></defs>')
    b.rect(30, 130, 1140, ground - 130, f'url(#{fog})')
    b.rect(30, ground, 1140, 80, '#33475c')
    touch = start + first / slope
    b.line(110, ground - (touch - 110) * slope, touch, ground, INK, 5, '16 11')
    airliner(b, 120, ground - (touch - 120) * slope, .72, -14)

    equipment = (('ILS', CYAN), (t('Radioaltimètre', 'Radio altimeter'), PURPLE), (t('Atterrissage automatique', 'Automatic landing'), GREEN), (t('Guidage au roulage', 'Roll-out guidance'), ORANGE))
    levels = ((first, 'I', 330, 110, 1), (first / 2, 'II', 548, 216, 2), (first / 4, 'III', 806, 358, 4))
    for height, number, left, wide, count in levels:
        x, y = touch - height / slope, ground - height
        b.line(x, y, left + wide, y, INK, 6)
        b.circle(x, y, 10, INK, DARK, 3)
        b.text(x - 24, y + 4, t(f'Catégorie {number}', f'Category {number}'), 32, INK, 'end', 700)
        for i, (name, color) in enumerate(equipment[:count]):
            b.rect(left, y - 6 - 46 * (i + 1), wide, 42, color, DARK, 2, 7)
            b.text(left + wide / 2, y + 15 - 46 * (i + 1), name, 27, DARK, weight=700)

    # Runway lights
    b.rect(touch, ground - 2, 1170 - touch, 14, DARK)
    for x in range(int(touch) - 90, 1170, 36):
        b.circle(x, ground - 6, 15, AMBER, opacity=.25)
        b.circle(x, ground - 6, 7, AMBER)

    # Lorry kept away from the runway
    b.rect(180, 540, 92, 62, METAL, DARK, 3, 5)
    b.path('M276 602V560H306L326 582V602Z', INK, DARK, 3)
    b.path('M284 580V566H303L315 580Z', GLASS)
    for wheel in (206, 246, 302):
        b.circle(wheel, 606, 13, DARK, INK, 4)
    barrier(b, 366, 586, False)
    b.text(330, 662, t('Procédures par faible visibilité', 'Low-visibility procedures'), 32, RED, weight=700)


@diagram('ATPL_070_105')
def pro_070_105(b, t):
    """Four questions around the aeroplane, and each piece of equipment where it sits on board."""
    x0, y0, wide, high = 600, 438, 290, 160
    cards = ((30, 136, t('Quel moteur ?', 'Which engine?')), (880, 136, t('Quelle masse ?', 'What mass?')), (30, 540, t('Combien de sièges ?', 'How many seats?')), (880, 540, t('Quel vol ?', 'Which flight?')))
    for left, top, words in cards:
        b.rect(left, top, wide, high, PANEL, EDGE, 3, 14)
        b.text(left + wide / 2, top + 135, words, 28, INK, weight=700)

    # Propeller, then fan
    for turn in (20, 110, 200, 290):
        b.add(f'<ellipse cx="110" cy="174" rx="8" ry="24" transform="rotate({turn} 110 196)" fill="{INK}"/>')
    b.circle(110, 196, 9, METAL, DARK, 2)
    b.circle(232, 196, 42, NAVY, METAL, 7)
    for turn in range(0, 360, 30):
        a = math.radians(turn)
        b.line(232 + 12 * math.cos(a), 196 + 12 * math.sin(a), 232 + 34 * math.cos(a + .35), 196 + 34 * math.sin(a + .35), INK, 5)
    b.circle(232, 196, 11, METAL)
    # Aeroplane on a weighing scale
    parked(b, 1025, 212, .62)
    b.rect(935, 214, 180, 9, METAL)
    b.path('M975 223H1075L1085 252H965Z', METAL)
    b.path('M1006 250A19 19 0 0 1 1044 250Z', INK, DARK, 2)
    b.line(1025, 249, 1034, 236, RED, 4)
    seats(b, 175, 646, .95, 3, INK)
    # Night, cloud and thunderstorm
    b.path('M972 562A32 32 0 1 0 992 618A27 27 0 0 1 972 562Z', AMBER)
    b.cloud(1072, 594, .8)
    b.path('M1076 606L1060 632H1072L1066 652L1085 624H1073L1082 606Z', AMBER, DARK, 1.5)

    with b.group(f'translate({x0} {y0})'):
        b.path('M196-60L256-136H300L318-34Z', METAL, DARK, 2)
        b.path('M-320 14C-312-8-282-26-250-34L-222-58Q-206-66-180-66H150C220-66 280-50 320-34L318-18C280 20 220 56 120 60H-230C-280 58-318 40-320 14Z', NAVY, INK, 7)
        b.path('M-246-30L-218-54H-182V-30Z', '#6fa9d8', INK, 3)
        b.line(-250, 30, 190, 30, METAL, 4)
        with b.group('scale(-1 1)'):
            seats(b, -50, 28, .72, 5, STORM)
        b.path('M-20 46H160L110 64H-10Z', METAL, DARK, 2)
        b.path('M-110 40Q-100 22-70 22H60Q90 30 100 50Q60 66-70 64Q-100 62-110 40Z', INK, DARK, 2)
        b.path('M-110 43Q-122-20-114-34Q-102-20-110 43Q-100 106-108 120Q-120 106-110 43Z', METAL, DARK, 2)
        b.path('M232-40L340-56V-44L250-28Z', METAL, DARK, 2)
        b.path('M-304 14Q-276-16-276 14Q-276 44-304 14Z', CYAN)
        b.rect(-240, -22, 30, 26, AMBER, DARK, 2, 4)
        b.rect(-196, -4, 40, 28, GREEN, DARK, 2, 4)
        b.path('M60-68Q80-92 100-68Z', PURPLE, DARK, 2)
        b.rect(212, -30, 44, 26, ORANGE, INK, 2, 4)
    b.callout(446, 584, t('Radar météo', 'Weather radar'), (x0 - 292, y0 + 20), CYAN, 30, weight=700)
    b.lines(428, 232, t(('Avertisseur', 'd’altitude'), ('Altitude', 'alert')), 30, AMBER, weight=700, gap=1.15)
    b.line(428, 276, x0 - 225, y0 - 10, AMBER, 2.5)
    b.callout(552, 296, 'TAWS', (x0 - 176, y0 + 8), GREEN, 30, weight=700)
    b.callout(716, 262, 'ACAS II', (x0 + 80, y0 - 78), PURPLE, 30, weight=700)
    b.callout(760, 584, t('Enregistreur', 'Flight recorder'), (x0 + 234, y0 - 16), ORANGE, 30, weight=700)
