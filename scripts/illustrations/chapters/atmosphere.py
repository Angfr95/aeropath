"""The atmosphere at rest and in motion: profile, daily cycle, pressure centres, clouds and fog."""
import math
from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, GREEN, GROUND, INK, MUTED, ORANGE, PURPLE, RED, SKY, polar

CLOUD, STORM = '#b9c6d6', '#7f91a8'


@diagram('PPL_MET_001')
def ppl_met_001(b, t):
    """Temperature against height: a constant slope, then a vertical line."""
    left, right, bottom, top = 130, 830, 640, 136
    x = lambda celsius: left + (celsius + 65) / 90 * (right - left)
    y = lambda feet: bottom - feet / 45000 * (bottom - top)
    b.rect(left, y(36090), right - left, bottom - y(36090), SKY)
    b.rect(left, top, right - left, y(36090) - top, '#3b2f66')
    for feet in range(0, 45001, 10000):
        b.line(left - 8, y(feet), left, y(feet), MUTED, 3)
        b.text(left - 16, y(feet), t(f'{feet:,}'.replace(',', ' '), f'{feet:,}'), 24, MUTED, 'end')
    for celsius in range(-60, 21, 20):
        b.line(x(celsius), bottom, x(celsius), bottom + 8, MUTED, 3)
        b.text(x(celsius), bottom + 28, t(f'{celsius} °C', f'{celsius} °C').replace('-', '−'), 24, MUTED)
    b.text(60, top - 2, 'ft', 24, MUTED)
    b.line(left, y(36090), right, y(36090), PURPLE, 4, '14 9')
    b.poly([(x(15), y(0)), (x(-56.5), y(36090)), (x(-56.5), y(45000))], stroke=RED, width=9, closed=False)
    b.text(812, top + 34, t('Stratosphère', 'Stratosphere'), 32, PURPLE, 'end', 700)
    b.text(812, y(36090) + 30, t('Troposphère', 'Troposphere'), 32, '#8fc7ff', 'end', 700)
    b.text(150, 560, t('−2 °C par 1 000 ft', '−2 °C per 1,000 ft'), 30, RED, 'start', 700)
    b.lines(1014, y(36090) - 38, t(('Tropopause', '36 090 ft', '−56,5 °C'), ('Tropopause', '36,090 ft', '−56.5 °C')), 30, PURPLE, weight=700, gap=1.2)
    for level, pressure, celsius in ((50, 850, 5), (100, 700, -5), (180, 500, -21), (300, 300, -45)):
        px, py = x(celsius), y(level * 100)
        b.line(px + 14, py, 850, py, MUTED, 2.5, '4 8')
        b.circle(px, py, 11, AMBER, DARK, 3)
        b.text(862, py, f'FL {level:03d} : {pressure} hPa'.replace(' :', t(' :', ':')), 28, AMBER, 'start', 600)
    b.circle(x(15), y(0), 11, AMBER, DARK, 3)
    b.lines(862, 646, t(('Niveau de la mer :', '15 °C, 1 013,25 hPa'), ('Sea level:', '15 °C, 1,013.25 hPa')), 28, INK, 'start', 600)


@diagram('PPL_MET_003')
def ppl_met_003(b, t):
    """Constant dew point: the humidity curve mirrors the temperature curve."""
    left, right = 120, 1120
    x = lambda hour: left + hour / 24 * (right - left)
    vapour = lambda c: math.exp(17.62 * c / (243.12 + c))
    temperature = lambda h: 13 - 5 * math.cos(math.pi * (h - 6) / 9) if 6 <= h <= 15 else 13 + 5 * math.cos(math.pi * ((h - 15) % 24) / 15)
    warm = lambda c: 390 - (c - 4) / 16 * 230
    humid = lambda p: 640 - (p - 40) / 60 * 200
    hours = [h / 2 for h in range(49)]
    b.poly([(x(h), warm(temperature(h))) for h in hours] + [(x(24), warm(6)), (x(0), warm(6))], RED, opacity=.16)
    for celsius in (6, 10, 14, 18):
        b.text(left - 14, warm(celsius), f'{celsius} °C', 24, MUTED, 'end')
    for percent in (50, 75, 100):
        b.text(left - 14, humid(percent), t(f'{percent} %', f'{percent}%'), 24, MUTED, 'end')
    b.line(left, 640, right, 640, MUTED, 3)
    for hour in (0, 6, 12, 15, 18, 24):
        b.text(x(hour), 668, f'{hour} h', 26, AMBER if hour in (6, 15) else MUTED, weight=700 if hour in (6, 15) else 400)
    for hour in (6, 15):
        b.line(x(hour), 150, x(hour), 640, AMBER, 3, '6 9')
    b.line(x(0), warm(6), x(24), warm(6), BLUE, 6)
    b.curve([(x(h), warm(temperature(h))) for h in hours], RED, 8)
    b.curve([(x(h), humid(100 * vapour(6) / vapour(temperature(h)))) for h in hours], GREEN, 8)
    b.text(x(9.4), warm(18), t('Température', 'Temperature'), 34, RED, weight=700)
    b.text(x(10.5), warm(6) + 28, t('Point de rosée 6 °C', 'Dew point 6 °C'), 30, '#8fc0ff', weight=700)
    b.text(x(20), 486, t('Humidité relative', 'Relative humidity'), 34, GREEN, weight=700)
    b.text(x(6) + 14, 460, t('87 %', '87%'), 34, GREEN, 'start', 700)
    b.text(x(15) + 14, 584, t('45 %', '45%'), 34, GREEN, 'start', 700)
    b.lines(x(6) - 18, 196, t(('Écart minimal :', 'risque de', 'brouillard'), ('Smallest', 'spread:', 'fog risk')), 28, AMBER, 'end', 700)
    b.arrow(x(5), 258, x(5.75), warm(7.4), AMBER, 4, size=18)
    b.text(x(15) + 14, 412, t('le plus sec', 'driest'), 28, AMBER, 'start', 700)


@diagram('PPL_MET_004')
def ppl_met_004(b, t):
    """Aloft the wind runs along the isobars; the surface wind crosses them by thirty degrees."""
    high, low, y = 250, 950, 420
    for centre, letter, pressure, side in ((high, t('A', 'H'), t('1 030 hPa', '1,030 hPa'), 1), (low, t('D', 'L'), '995 hPa', -1)):
        for radius in (85, 150, 215):
            b.circle(centre, y, radius, stroke=MUTED, width=3)
        colour = AMBER if side == 1 else CYAN
        b.text(centre, y - 14, letter, 62, colour, weight=700)
        b.text(centre, y + 34, pressure, 26, INK, weight=600)
        for start in (20, 140, 260):   # wind aloft, along the middle isobar
            arc = [polar(150, start + side * a) for a in range(0, 57, 8)]
            b.curve([(centre + dx, y + dy) for dx, dy in arc], BLUE, 9, 32)
        for angle in (60, 150, 240, 330):   # surface wind, turned 30 degrees towards the low
            dx, dy = polar(215, angle)
            heading = math.radians(angle + side * 90 - 30) if side == 1 else math.radians(angle - 90 - 30)
            ux, uy = math.sin(heading) * 52, -math.cos(heading) * 52
            b.arrow(centre + dx - ux, y + dy - uy, centre + dx + ux, y + dy + uy, ORANGE, 8, size=28)
    # Between a high to the west and a low to the east, the wind blows from the north
    b.aeroplane(600, 440, .72, 180, INK)
    b.arrow(600, 262, 600, 366, BLUE, 9, size=30)
    b.text(600, 540, t('Dos au vent :', 'Back to the wind:'), 28, INK, weight=700)
    b.text(600, 576, t('D à gauche', 'low on the left'), 28, CYAN, weight=700)
    b.arrow(330, 680, 400, 680, BLUE, 9, size=28)
    b.text(414, 680, t('vent à 3 000 ft', 'wind at 3,000 ft'), 28, '#8fc0ff', 'start', 700)
    b.arrow(700, 680, 770, 680, ORANGE, 9, size=28)
    b.text(784, 680, t('vent au sol', 'surface wind'), 28, ORANGE, 'start', 700)
    b.arrow(60, 210, 60, 150, MUTED, 4, size=20)
    b.text(60, 228, 'N', 28, MUTED, weight=700)


@diagram('PPL_MET_005')
def ppl_met_005(b, t):
    """Ten genera placed at their usual height; two of them cross several levels."""
    left, bottom, top = 110, 660, 136
    y = lambda feet: bottom - feet / 40000 * (bottom - top)
    b.rect(left, y(6500), 1056, bottom - y(6500), '#1d4468', opacity=.8)
    b.rect(left, y(20000), 1056, y(6500) - y(20000), '#183757', opacity=.8)
    for feet in (0, 6500, 20000, 40000):
        b.text(left - 10, y(feet), t(f'{feet:,}'.replace(',', ' '), f'{feet:,}'), 23, MUTED, 'end')
    for feet in (6500, 20000):
        b.line(left, y(feet), 1166, y(feet), CYAN, 3, '12 9')
    b.text(52, y(30000), 'ft', 24, MUTED)
    for feet, french, english in ((38300, 'Étage supérieur', 'High level'), (18300, 'Étage moyen', 'Middle level')):
        b.text(left + 14, y(feet), t(french, english), 26, CYAN, 'start', 700)
    b.text(left + 14, 684, t('Étage inférieur, au-dessous de 6 500 ft', 'Low level, below 6,500 ft'), 26, CYAN, 'start', 700)
    name = lambda x, feet, value, colour=INK: b.text(x, y(feet), value, 30, colour, weight=700)
    # High level
    for i in range(3):
        b.curve([(150 + i * 38, y(29500) + i % 2 * 8), (178 + i * 38, y(31500)), (212 + i * 38, y(32300)), (232 + i * 38, y(31000))], INK, 4)
    name(212, 25600, 'Ci')
    b.circle(446, y(30600), 21, AMBER)
    b.circle(446, y(30600), 42, stroke='#fff3d0', width=4)
    b.rect(340, y(32600), 212, 48, INK, radius=22, opacity=.3)
    name(446, 25000, 'Cs')
    for i in range(12):
        b.circle(634 + i % 6 * 30, y(31800) + i // 6 * 24, 9, INK)
    name(710, 25600, 'Cc')
    # Middle level
    b.circle(206, y(13400), 23, '#d8c48f', opacity=.75)
    b.rect(130, y(15400), 196, 50, STORM, radius=16, opacity=.72)
    name(228, 9000, 'As')
    for i in range(8):
        b.circle(404 + i % 4 * 46, y(14600) + i // 4 * 34, 19, CLOUD)
    name(474, 9000, 'Ac')
    # Low level
    b.rect(130, y(3300), 160, 26, CLOUD, radius=10)
    b.rain(146, 276, y(3300) + 27, bottom, 30, 2, MUTED)
    name(210, 5100, 'St')
    for i in range(4):
        b.circle(348 + i * 36, y(4300), 23, CLOUD)
    b.rect(326, y(4300), 152, 22, CLOUD, radius=8)
    name(402, 1100, 'Sc')
    b.path(f'M524 {y(2400):.0f}Q506 {y(4300):.0f} 540 {y(4500):.0f}Q552 {y(6700):.0f} 582 {y(5700):.0f}Q616 {y(6100):.0f} 610 {y(4300):.0f}Q632 {y(3300):.0f} 616 {y(2400):.0f}Z', '#eef4fb')
    name(570, 900, 'Cu')
    # Nimbostratus and cumulonimbus cross the levels
    b.rect(690, y(18000), 190, y(2600) - y(18000), '#5f7088', radius=26)
    name(785, 11000, 'Ns')
    b.rain(704, 872, y(2600) + 6, bottom, 24, 8)
    b.path(f'M968 {y(3000):.0f}Q930 {y(8000):.0f} 966 {y(13000):.0f}Q934 {y(20000):.0f} 974 {y(27000):.0f}Q960 {y(34000):.0f} 900 {y(37000):.0f}L1162 {y(37000):.0f}Q1096 {y(33000):.0f} 1086 {y(26000):.0f}Q1120 {y(18000):.0f} 1086 {y(12000):.0f}Q1112 {y(7000):.0f} 1082 {y(3000):.0f}Z', '#dfe7f1')
    name(1028, 18000, 'Cb', DARK)
    b.rain(972, 1080, y(3000) + 6, bottom, 20, 10)


@diagram('PPL_MET_006')
def ppl_met_006(b, t):
    """Heat leaving the ground on a clear night; mild air sliding over a cold sea."""
    for x in (30, 610):
        b.rect(x, 134, 560, 558, '#0c1a33' if x == 30 else '#23557f', '#35506f', 2, 16)
    b.text(310, 172, t('Rayonnement', 'Radiation'), 40, CYAN, weight=700)
    b.text(890, 172, 'Advection', 40, AMBER, weight=700)
    # Clear night over a valley
    b.path('M96 214A30 30 0 1 0 130 252A24 24 0 0 1 96 214Z', '#f4ecc8')
    for x, y in ((190, 226), (256, 260), (404, 228), (470, 262), (540, 218)):
        b.circle(x, y, 4, INK)
    b.path('M32 420L150 420Q205 424 236 500Q262 540 320 540Q376 540 404 500Q436 424 490 420L588 420V570H32Z', GROUND)
    b.path('M208 452Q230 520 262 531Q318 548 378 531Q410 520 432 452Q320 436 208 452Z', '#d5dee9', opacity=.85)
    b.text(320, 492, t('brouillard', 'fog'), 28, DARK, weight=700)
    for x in (88, 142, 500, 552):
        b.curve([(x, 410), (x + 11, 388), (x - 9, 364), (x + 9, 340), (x, 306)], RED, 6, 24)
    b.lines(320, 330, t(('le sol perd', 'sa chaleur'), ('the ground', 'loses heat')), 30, RED, weight=700)
    # Mild air over a cold sea, then the coast
    b.rect(612, 500, 300, 70, '#12406b')
    b.path('M912 570V492Q960 470 1010 452Q1090 430 1168 428V570Z', GROUND)
    b.rect(622, 420, 350, 78, '#d5dee9', radius=34, opacity=.85)
    b.text(780, 459, t('brouillard', 'fog'), 28, DARK, weight=700)
    b.text(762, 536, t('surface froide', 'cold surface'), 30, '#8fd0ff', weight=700)
    b.arrow(640, 346, 1130, 346, ORANGE, 26, size=64)
    b.text(850, 288, t('air doux et humide', 'mild, humid air'), 32, ORANGE, weight=700)
    for x, wind, end in ((310, t('vent 2 à 8 kt', 'wind 2 to 8 kt'), t('se dissipe en matinée', 'clears in the morning')), (890, t('vent 10 à 15 kt', 'wind 10 to 15 kt'), t('dure avec le vent', 'lasts with the wind'))):
        b.text(x, 612, wind, 34, INK, weight=700)
        b.text(x, 660, end, 32, GREEN, weight=700)


@diagram('PPL_MET_011')
def ppl_met_011(b, t):
    """One closed loop: down in the high, across the ground, up in the low."""
    ground = 636
    b.rect(30, 134, 1140, ground - 134, SKY, radius=14)
    b.rect(30, ground, 1140, 58, GROUND)
    b.text(300, 172, t('A  Anticyclone', 'H  High'), 40, AMBER, weight=700)
    b.text(900, 172, t('D  Dépression', 'L  Low'), 40, CYAN, weight=700)
    # High: sinking, inversion, haze trapped underneath
    b.rect(44, 508, 500, 82, '#a9b4c2', opacity=.55)
    b.line(44, 500, 544, 500, RED, 5, '16 10')
    for x in (150, 450):
        b.arrow(x, 268, x, 476, BLUE, 16, size=46)
    b.lines(300, 340, t(('Subsidence :', 'l’air descend'), ('Subsidence:', 'air sinks')), 32, '#a9d0ff', weight=700)
    b.text(300, 470, t('Inversion', 'Inversion'), 32, RED, weight=700)
    b.text(300, 549, t('brume sèche, brouillard, stratus', 'haze, fog, stratus'), 27, DARK, weight=700)
    b.arrow(250, 612, 60, 612, AMBER, 10, size=32)
    b.arrow(350, 612, 660, 612, AMBER, 10, size=32)
    b.text(300, 668, 'Divergence', 32, INK, weight=700)
    # Low: converging, rising, cloud and rain
    for x, y, scale in ((750, 336, 1.4), (890, 316, 1.7), (1034, 336, 1.4), (896, 356, 2)):
        b.cloud(x, y, scale, '#8d9db1')
    b.rain(690, 790, 398, 590, 30, 8)
    b.rain(1010, 1110, 398, 590, 30, 8)
    for x in (846, 958):
        b.arrow(x, 584, x, 414, RED, 16, size=46)
    b.text(900, 336, t('L’air monte', 'Air rises'), 34, DARK, weight=700)
    b.arrow(700, 612, 850, 612, AMBER, 10, size=32)
    b.arrow(1140, 612, 954, 612, AMBER, 10, size=32)
    b.text(902, 668, 'Convergence', 32, INK, weight=700)
    b.curve([(760, 236), (680, 214), (560, 210), (470, 232)], MUTED, 6, 26)
