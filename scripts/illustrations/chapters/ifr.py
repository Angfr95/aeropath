"""Instrument rating: minimum altitudes, altimeter settings, fuel plan, illusions, icing, VOR, DME, ILS and clearances."""
import math
import random
from html import escape

from . import diagram
from .board import AMBER, CYAN, DARK, EDGE, GREEN, GREY, GROUND, INK, MUTED, ORANGE, PANEL, PURPLE, RED, SKY, polar


@diagram('IR_010_001')
def ir_010_001(b, t):
    """The highest obstacle within 8 km sets the floor: 1,000 ft above it, 2,000 ft in mountains."""
    y = lambda feet: 684 - feet * .057
    b.terrain([(0, y(900)), (150, y(1000)), (318, y(1300)), (440, y(1000)), (560, y(1500)), (640, y(3300)), (705, y(4100)), (760, y(5100)),
               (850, y(6200)), (930, y(4700)), (990, y(5200)), (1080, y(3200)), (1200, y(2400))])
    b.line(318, y(1300), 318, y(2400), RED, 8, cap='butt')
    b.line(318, y(1300), 318, y(2400), INK, 8, '9 9', 'butt')
    for centre, reach, x, top, floor, margin in ((250, 190, 318, 2400, 3400, t('+ 1 000 ft', '+ 1,000 ft')), (850, 230, 850, 6200, 8200, t('+ 2 000 ft', '+ 2,000 ft'))):
        for side in (-reach, reach):
            b.line(centre + side, y(floor), centre + side, 684, INK, 3, '3 11')
        b.line(centre - reach, y(floor), centre + reach, y(floor), GREEN, 6)
        b.measure(x, y(top) - 4, x, y(floor) + 4, '')
        b.text(x - 16, (y(top) + y(floor)) / 2, margin, 32, AMBER, 'end', 700)
        b.side_aeroplane(centre, y(floor) - 28, .5, 0, INK, gear=False)
        b.measure(centre, 664, centre + reach, 664, '', INK)
        b.text(centre + reach / 2, 638, '8 km', 30, INK, weight=700)
    b.text(378, y(3400) - 28, t('3 400 ft', '3,400 ft'), 34, GREEN, weight=700)
    b.text(306, y(1900) + 8, t('2 400 ft', '2,400 ft'), 30, INK, 'end', 700)
    b.text(996, y(8200) - 28, t('8 200 ft', '8,200 ft'), 34, GREEN, weight=700)
    b.text(850, y(6200) + 82, t('6 200 ft', '6,200 ft'), 32, INK, weight=700)
    b.text(850, y(6200) + 126, t('montagne', 'mountains'), 30, INK)
    for i, (colour, rule) in enumerate(((CYAN, t('Minimum de l’État : l’appliquer.', 'State minimum: apply it.')), (GREEN, t('Pas de minimum : le calculer.', 'No minimum: work it out.')))):
        b.circle(58, 168 + i * 58, 21, colour)
        b.text(58, 168 + i * 58, str(i + 1), 30, DARK, weight=700)
        b.text(92, 168 + i * 58, rule, 32, INK, 'start')


@diagram('IR_022_001')
def ir_022_001(b, t):
    """Three heights of one aeroplane, each measured from the zero of its own setting."""
    y = lambda feet: 598 - feet * .258
    level = y(1650)
    b.rect(0, y(0), 1200, 720 - y(0), SKY)
    b.terrain([(120, y(0)), (176, y(430)), (206, y(450)), (540, y(450)), (640, y(500)), (780, y(900)), (890, y(1290)), (960, y(1400)), (1030, y(1250)), (1130, y(700)), (1200, y(560))])
    b.rect(250, y(450) - 5, 250, 10, GREY)
    b.line(30, y(-135), 1170, y(-135), PURPLE, 4, '14 10')
    b.line(60, level, 830, level, MUTED, 3, '4 10')
    b.side_aeroplane(960, level, .9, 0, INK, gear=False)
    for x, zero, colour, name, value in ((82, 0, AMBER, 'QNH', t('1 650 ft', '1,650 ft')), (300, 450, CYAN, 'QFE', t('1 200 ft', '1,200 ft')), (546, -135, PURPLE, t('1 013 hPa', '1013 hPa'), t('niveau de vol', 'flight level'))):
        b.measure(x, y(zero), x, level, '', colour)
        middle = (y(450) + level) / 2
        b.text(x + 20, middle - 22, name, 38, colour, 'start', 700)
        b.text(x + 20, middle + 22, value, 34, INK, 'start')
    b.measure(960, y(1400) - 2, 960, level + 20, '', RED)
    b.text(980, (y(1400) + level) / 2 + 14, '250 ft', 34, RED, 'start', 700, halo=DARK)
    b.text(960, y(1400) + 60, t('relief', 'hill'), 32, INK, halo=GROUND)
    b.text(375, y(450) + 34, t('aérodrome', 'aerodrome'), 32, INK, halo=GROUND)
    b.text(60, 666, t('mer', 'sea'), 30, INK)
    b.text(1160, y(-135) + 34, t('surface 1 013 hPa', '1013 hPa surface'), 30, PURPLE, 'end', 700)


@diagram('IR_033_001')
def ir_033_001(b, t):
    """The flight above, the tank below: same colours, every litre used once."""
    ground = 372
    b.rect(0, ground, 1200, 8, GROUND)
    b.curve([(36, ground - 8), (96, ground - 8)], MUTED, 10)
    b.curve([(96, ground - 8), (170, ground - 60), (250, 196), (330, 178), (470, 178), (560, 192), (660, ground - 40), (700, ground - 20)], CYAN, 9)
    b.curve([(700, ground - 20), (760, ground - 66), (830, 252), (890, 240), (940, 252), (1010, ground - 40), (1076, ground - 10)], ORANGE, 9)
    b.path('M392 178C392 134 470 134 470 178', stroke=PURPLE, width=7, dash='13 10', cap='butt')
    b.path('M1008 214C968 214 968 160 1008 160H1108C1148 160 1148 214 1108 214Z', stroke=GREEN, width=8)
    b.arrow(1050, 160, 1072, 160, GREEN, 8, size=26)
    b.side_aeroplane(300, 166, .42, 4, INK, gear=False)
    b.text(700, ground + 34, t('destination', 'destination'), 30, INK)
    b.text(1080, ground + 34, t('dégagement', 'alternate'), 30, INK)
    b.text(1058, 187, '45 min', 28, GREEN, weight=700)
    parts = ((MUTED, t('Roulage', 'Taxi'), 44), (CYAN, t('Trajet', 'Trip'), 384), (PURPLE, t('Aléa', 'Contingency'), 66), (ORANGE, t('Dégagement', 'Alternate'), 236),
             (GREEN, t('Réserve finale', 'Final reserve'), 276), ('none', t('Marge', 'Margin'), 134))
    x, top, height = 30, 520, 96
    for colour, name, width in parts:
        b.rect(x, top, width, height, colour, INK if colour == 'none' else DARK, 3)
        if width < 70:
            b.line(x + width / 2, top + height, x + width / 2, top + height + 22, colour, 4)
            b.text(max(x + width / 2, 92), top + height + 44, name, 32, colour, weight=700)
        else:
            b.text(x + width / 2, top + height / 2, name, 34, INK if colour == 'none' else DARK, weight=700)
        x += width
    b.measure(30, 496, x, 496, '', INK)
    b.text((30 + x) / 2, 464, t('carburant utilisable au départ', 'usable fuel at departure'), 32, INK, halo=DARK)


@diagram('IR_040_001')
def ir_040_001(b, t):
    """The same aeroplane as it is and as it feels: the resultant is taken for the vertical."""
    tilt = math.degrees(math.atan(.25))
    b.line(600, 140, 600, 696, EDGE, 3)
    for x, name, colour in ((300, t('Réel : en palier', 'Real: level'), CYAN), (900, t('Ressenti : cabré', 'Felt: nose up'), RED)):
        b.text(x, 164, name, 40, colour, weight=700)
    x, y, weight, push = 262, 322, 216, 54
    b.side_aeroplane(x, 264, 1.4, 0, INK, gear=False)
    b.arrow(424, 264, 574, 264, CYAN, 10, size=32)
    b.text(494, 220, t('accélération', 'acceleration'), 30, CYAN, weight=700)
    b.arrow(x, y, x, y + weight, INK, 8, size=26)
    b.arrow(x, y, x - push, y, MUTED, 8, size=22)
    b.line(x - push, y, x - push, y + weight, MUTED, 3, '6 9')
    b.line(x, y + weight, x - push, y + weight, MUTED, 3, '6 9')
    b.arrow(x, y, x - push, y + weight, AMBER, 11, size=34)
    b.text(x + 20, 444, t('pesanteur', 'gravity'), 32, INK, 'start')
    b.text(x - push - 14, 334, t('inertie', 'inertia'), 32, MUTED, 'end')
    b.text(x - push - 12, 474, t('résultante', 'resultant'), 34, AMBER, 'end', 700)
    b.side_aeroplane(900, 300, 1.4, round(tilt, 1), INK, gear=False)
    b.line(712, 300, 1090, 300, MUTED, 3, '6 9')
    b.text(1112, 258, '14°', 38, RED, weight=700)
    b.arrow(900, 356, 900, 356 + math.hypot(weight, push), AMBER, 11, size=34)
    b.text(880, 450, t('« le bas »', '“down”'), 34, AMBER, 'end', 700)
    b.text(880, 492, t('ressenti', 'as felt'), 34, AMBER, 'end', 700)
    b.figure('attitude', {'pitch': 0, 'bank': 0}, 1050, 574, 226, 226, t)
    b.text(918, 632, t('l’horizon artificiel', 'the attitude indicator'), 30, INK, 'end')
    b.text(918, 670, t('reste à plat', 'stays level'), 30, INK, 'end')
    b.text(300, 640, t('L’oreille ne sépare pas', 'The inner ear cannot tell'), 32, INK)
    b.text(300, 680, t('pesanteur et accélération.', 'gravity from acceleration.'), 32, INK)


@diagram('IR_050_001')
def ir_050_001(b, t):
    """Same temperature on both sides; only the cloud holds liquid drops that freeze on impact."""
    b.rect(30, 134, 556, 562, '#1d4468', radius=16)
    b.rect(614, 134, 556, 562, '#566a80', radius=16)
    picks = random.Random(5)
    for row in range(8):
        for column in range(10):
            x, y = 640 + column * 54 + row % 2 * 27 + picks.uniform(-11, 11), 246 + row * 58 + picks.uniform(-11, 11)
            if x < 1150 and y < 670 and not (640 < x < 1160 and 384 < y < 528) and not (690 < x < 1100 and 570 < y < 640):
                b.circle(x, y, 8, '#bfe3ff', '#2d62ad', 2)
    for left, name in ((30, t('A : air sec', 'A: dry air')), (614, t('B : gouttes liquides', 'B: liquid drops'))):
        b.text(left + 24, 182, name, 38, INK, 'start', 700)
        b.tag(left + 474, 182, '−6 °C', INK, 34)
    b.aerofoil(184, 452, 430, 3)
    place = b.aerofoil(842, 460, 390, 3)
    b.poly([place(*point) for point in ((.17, .102), (.11, .15), (.065, .13), (.03, .165), (-.02, .115), (-.04, .07), (-.085, .045), (-.07, 0), (-.09, -.04), (-.045, -.07),
                                        (-.015, -.115), (.03, -.085), (.085, -.075), (.08, -.043), (.03, -.032), (0, 0), (.02, .045), (.07, .08))], INK, '#8fb7d6', 3)
    for dy in (-40, 0, 40):
        b.circle(642, 462 + dy, 8, '#bfe3ff', '#2d62ad', 2)
        b.arrow(656, 462 + dy, 704, 462 + dy, INK, 6, size=20)
    b.text(308, 604, t('aile propre', 'clean wing'), 38, GREEN, weight=700)
    b.text(892, 604, t('elles gèlent à l’impact', 'they freeze on impact'), 36, INK, weight=700)


@diagram('IR_062_001')
def ir_062_001(b, t):
    """Left, from above: radial out, track in. Right, from the side: the slant range."""
    x, y, radius = 252, 440, 168
    b.line(620, 140, 620, 696, EDGE, 3)
    b.text(300, 160, t('VOR, vu de dessus', 'VOR, from above'), 36, INK, weight=700)
    b.text(896, 160, t('DME, vu de côté', 'DME, from the side'), 36, INK, weight=700)
    b.circle(x, y, radius, PANEL, EDGE, 3)
    for angle in range(0, 360, 10):
        (x1, y1), (x2, y2) = polar(radius, angle), polar(radius - (20 if angle % 30 == 0 else 11), angle)
        b.line(x + x1, y + y1, x + x2, y + y2, MUTED, 3 if angle % 30 == 0 else 2)
    for angle, name in ((0, '360'), (90, '090'), (180, '180'), (270, '270')):
        dx, dy = polar(radius - 48, angle)
        if angle != 90:
            b.text(x + dx, y + dy, name, 28, MUTED)
    b.poly([(x + dx, y + dy) for dx, dy in (polar(26, 60 * i + 30) for i in range(6))], '#2d62ad', INK, 3)
    b.circle(x, y, 5, INK)
    b.arrow(x + 32, y - 22, 498, y - 22, CYAN, 8, size=28)
    b.arrow(498, y + 22, x + 32, y + 22, AMBER, 8, size=28)
    b.text(446, y - 58, t('radial 090', 'radial 090'), 34, CYAN, weight=700, halo=DARK)
    b.text(446, y + 62, t('route 270', 'track 270'), 34, AMBER, weight=700, halo=DARK)
    b.aeroplane(550, y, .5, 280, INK)
    b.text(520, y + 122, t('cap 280', 'heading 280'), 32, INK)
    b.line(546, y + 100, 550, y + 40, INK, 3)
    b.text(300, 668, t('Le vent change le cap, pas le radial.', 'Wind changes heading, not radial.'), 30, INK)
    left, right, base = 672, 1022, 520
    high = base - (right - left) * .85 / 3.1
    b.rect(640, base, 540, 9, GROUND)
    b.poly([(left, base), (right, base), (right, high)], PANEL)
    b.line(left, base, right, base, INK, 5)
    b.line(right, base, right, high, AMBER, 5)
    b.line(left, base, right, high, CYAN, 8)
    b.poly([(right - 22, base), (right - 22, base - 22), (right, base - 22)], stroke=INK, width=3, closed=False)
    b.poly([(left - 14, base), (left + 14, base), (left, base - 34)], INK)
    b.side_aeroplane(right, high - 14, .62, 0, INK, gear=False)
    b.text(780, 372, t('le DME lit', 'DME reads'), 32, CYAN)
    b.text(780, 414, t('s = 3,2 NM', 's = 3.2 NM'), 38, CYAN, weight=700)
    b.text(right + 16, base - 66, 'h =', 32, AMBER, 'start', 700)
    b.text(right + 16, base - 28, t('0,85 NM', '0.85 NM'), 32, AMBER, 'start', 700)
    b.text((left + right) / 2, base + 40, t('d = 3,1 NM', 'd = 3.1 NM'), 34, INK, weight=700)
    b.text(896, 616, 's² = d² + h²', 38, INK, weight=700)
    b.text(896, 668, t('À la verticale, il lit h, pas zéro.', 'Overhead, it reads h, not zero.'), 30, INK)


@diagram('IR_062_002')
def ir_062_002(b, t):
    """Localizer seen from above, glide path seen from the side, on one distance scale."""
    end, mile, base = 960, 150, 662
    b.text(36, 158, t('Localizer, vu de dessus', 'Localizer, from above'), 32, INK, 'start', 700)
    half = lambda x: (1130 - x) * math.tan(math.radians(2.5))
    b.poly([(60, 238 - half(60)), (1130, 238), (60, 238 + half(60))], '#1f4f73')
    b.line(60, 238, end, 238, CYAN, 4, '16 10')
    b.rect(end, 226, 130, 24, GREY)
    for i in range(3):
        b.rect(1118 + i * 9, 220, 5, 36, AMBER)
    b.aeroplane(180, 238, .42, 90, INK)
    b.measure(400, 238 - half(400), 400, 238 + half(400), '', AMBER)
    b.text(420, 200, t('± 2,5°', '± 2.5°'), 32, AMBER, 'start', 700, halo=DARK)
    b.line(30, 330, 1170, 330, EDGE, 3)
    b.text(36, 366, t('Glide, vu de côté', 'Glide path, from the side'), 32, INK, 'start', 700)
    b.rect(0, base, 1200, 40, GROUND)
    b.rect(end, base - 5, 130, 10, GREY)
    height = lambda miles: 318 * miles * .142
    for miles in range(1, 6):
        x = end - miles * mile
        b.line(x, base, x, base - height(miles), MUTED, 3, '4 9')
        b.text(x, base + 20, f'{miles} NM', 26, INK, weight=700)
        b.text(x + 14, base - height(miles) - 24, t(f'{318 * miles:,}'.replace(',', '\u00a0'), f'{318 * miles:,}'), 30, CYAN, weight=700)
    b.line(end, base, end - 5 * mile, base - height(5), CYAN, 7)
    b.line(end, base, end - 232, base - height(3 * 232 / mile), RED, 5, '12 9')
    b.text(end - 246, base - 200, t('faux plan', 'false path'), 30, RED, 'end', 700)
    b.line(36, base - height(5), end - 5 * mile, base - height(5), INK, 5)
    b.side_aeroplane(112, base - height(5) - 20, .55, 0, INK, gear=False)
    b.text(1158, 372, t('3° : 318 ft par NM', '3°: 318 ft per NM'), 36, CYAN, 'end', 700)
    b.text(1158, 416, t('au-dessus du point visé', 'above the aiming point'), 28, INK, 'end')
    b.text(36, base - height(5) + 36, t('intercepter', 'intercept'), 28, INK, 'start')
    b.text(36, base - height(5) + 70, t('par-dessous', 'from below'), 28, INK, 'start')


@diagram('IR_090_001')
@diagram('CPL_090_001')
@diagram('ATPL_090_001')
def ir_090_001(b, t):
    """Four lines between the tower and the aeroplane: the wrong level is caught by listening."""
    b.tower(108)
    b.side_aeroplane(1084, 330, .74, 0, INK, gear=False)
    rows = ((1, CYAN, t('cap 270, maintenez ', 'heading 270, maintain '), t('3 000 ft', '3,000 ft'), GREEN), (-1, AMBER, t('cap 270, je maintiens ', 'heading 270, maintaining '), t('2 000 ft', '2,000 ft'), RED),
            (1, CYAN, t('négatif, je répète : ', 'negative, I say again: '), t('3 000 ft', '3,000 ft'), GREEN), (-1, AMBER, t('je maintiens ', 'maintaining '), t('3 000 ft', '3,000 ft'), GREEN))
    names = (t('Clairance', 'Clearance'), t('Collationnement', 'Readback'), t('Le contrôleur écoute et corrige', 'The controller listens and corrects'), t('Le pilote collationne de nouveau', 'The pilot reads back again'))
    for i, ((way, colour, words, value, tone), name) in enumerate(zip(rows, names)):
        y = 150 + i * 142
        b.text(590, y, name, 30, colour)
        b.add(f'<text x="590" y="{y + 56}" fill="{INK}" font-family="Segoe UI, Arial, sans-serif" font-size="38" font-weight="700" text-anchor="middle">{escape(words)}<tspan fill="{tone}">{escape(value)}</tspan></text>')
        b.arrow(*((216, y + 86, 964, y + 86) if way > 0 else (964, y + 86, 216, y + 86)), colour, 8, size=30)
