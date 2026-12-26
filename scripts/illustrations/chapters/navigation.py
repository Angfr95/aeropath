"""Navigation: headings, time, earth's field, charts, obstacles, wind, slide rule and usable altitudes."""
import math
from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, GREEN, GROUND, INK, MUTED, ORANGE, PANEL, PURPLE, RED, polar


def around(x, y, radius, start, end, steps=16):
    """Points of an arc about (x, y), in degrees clockwise from the top."""
    return [(x + dx, y + dy) for dx, dy in (polar(radius, start + (end - start) * i / steps) for i in range(steps + 1))]


@diagram('PPL_NAV_001')
def ppl_nav_001(b, t):
    """One nose, three norths, hence three angles."""
    x, y = 420, 590
    for turn, name, colour in ((0, t('Nv', 'TN'), GREEN), (-10, t('Nc', 'CN'), AMBER), (-20, t('Nm', 'MN'), CYAN)):
        dx, dy = polar(405, turn)
        b.arrow(x, y, x + dx, y + dy, colour, 5, size=22)
        dx, dy = polar(430, turn)
        b.text(x + dx, y + dy, name, 30, colour, weight=700)
    dx, dy = polar(400, 80)
    b.line(x, y, x + dx, y + dy, INK, 3, '12 9')
    b.aeroplane(x, y, .85, 80, INK)
    for radius, start, name, colour, place in ((150, 0, t('Cv 080°', 'TH 080°'), GREEN, 38), (245, -10, t('Cc 090°', 'CH 090°'), AMBER, 44), (340, -20, t('Cm 100°', 'MH 100°'), CYAN, 48)):
        b.curve(around(x, y, radius, start + 1, 79), colour, 6, 24)
        dx, dy = polar(radius, place)
        b.text(x + dx, y + dy, name, 32, colour, weight=700, halo='#0d1a2f')
    b.curve(around(x, y, 292, -1, -19, 6), INK, 4, 18)
    b.text(x - 128, y - 262, t('Dm 20° W', 'VAR 20° W'), 28, INK, 'end', 700)
    b.curve(around(x, y, 200, -19, -11, 4), INK, 4, 16)
    b.text(x - 92, y - 186, t('d 10° E', 'DEV 10° E'), 28, INK, 'end', 700)
    b.rect(816, 150, 350, 530, PANEL, '#35506f', 2, 16)
    for i, (short, french, english, colour) in enumerate(((t('Nv', 'TN'), 'nord vrai', 'true north', GREEN), (t('Nm', 'MN'), 'nord magnétique', 'magnetic north', CYAN), (t('Nc', 'CN'), 'nord compas', 'compass north', AMBER))):
        b.text(840, 192 + i * 46, short, 28, colour, 'start', 700)
        b.text(896, 192 + i * 46, t(french, english), 28, INK, 'start')
    b.text(991, 368, t('Cv = Cm + Dm', 'TH = MH + VAR'), 34, GREEN, weight=700)
    b.text(991, 416, '100 − 20 = 080°', 32, INK)
    b.text(991, 492, t('Cm = Cc + d', 'MH = CH + DEV'), 34, CYAN, weight=700)
    b.text(991, 540, '90 + 10 = 100°', 32, INK)
    b.lines(991, 632, t(('angles agrandis', 'pour la lecture'), ('angles enlarged', 'for clarity')), 25, MUTED)


@diagram('PPL_NAV_010')
def ppl_nav_010(b, t):
    """Noon faces the Sun; every fifteen degrees east is one hour later."""
    x, y, r = 600, 424, 172
    b.circle(x, y, r, '#152238', INK, 4)
    b.path(f'M{x} {y - r}A{r} {r} 0 0 0 {x} {y + r}Z', '#3f86c9')
    for i in range(6):
        b.arrow(50, y - 150 + i * 60, 260, y - 150 + i * 60, AMBER, 6, size=24)
    b.text(150, 226, t('Soleil', 'Sun'), 34, AMBER, weight=700)
    places = (('0°', 12), ('45° E', 15), ('90° E', 18), ('135° E', 21), ('180°', 0), ('135° W', 3), ('90° W', 6), ('45° W', 9))
    for i, (longitude, hour) in enumerate(places):
        angle = 270 - 45 * i
        dx, dy = polar(r, angle)
        dateline = longitude == '180°'
        b.line(x, y, x + dx, y + dy, RED if dateline else INK, 6 if dateline else 3, '14 9' if dateline else None)
        dx, dy = polar(r + 68, angle)
        b.text(x + dx, y + dy - 17, longitude, 28, RED if dateline else MUTED, weight=600)
        b.text(x + dx, y + dy + 17, t(f'{hour:02d} h', f'{hour:02d}:00'), 32, INK, weight=700)
    b.circle(x, y, 9, INK)
    b.text(x + 26, y - 30, t('pôle Nord', 'North Pole'), 26, INK, 'start', 600, halo=DARK)
    b.curve(around(x, y, 336, 140, 60), GREEN, 8, 32)
    b.lines(1066, 424, t(('15°', 'par heure'), ('15°', 'per hour')), 40, GREEN, weight=700)
    b.lines(x + 240, y + 72, t(('changement', 'de date'), ('International', 'date line')), 26, RED, weight=700)


@diagram('PPL_NAV_011')
def ppl_nav_011(b, t):
    """The same field, more and more buried: the part that aligns the compass shrinks."""
    x, y, r, force = 400, 676, 380, 190
    clip = b.clip('<rect x="0" y="0" width="1200" height="700"/>')
    with b.group(clip=clip):
        b.circle(x, y, r, '#1d4468', '#7fa8c9', 5)
    for angle, dip in ((0, 90), (49, 60), (90, 0)):
        a = math.radians(angle)
        px, py = x + r * math.sin(a), y - r * math.cos(a)
        along, down = (-math.cos(a), -math.sin(a)), (-math.sin(a), math.cos(a))
        b.line(px - 130 * along[0], py - 130 * along[1], px + 130 * along[0], py + 130 * along[1], MUTED, 3, '9 8')
        h, z = force * math.cos(math.radians(dip)), force * math.sin(math.radians(dip))
        fx, fy = px + h * along[0] + z * down[0], py + h * along[1] + z * down[1]
        if dip == 60:
            b.line(fx, fy, px + h * along[0], py + h * along[1], MUTED, 3, '6 8')
            b.line(fx, fy, px + z * down[0], py + z * down[1], MUTED, 3, '6 8')
            b.arrow(px, py, px + h * along[0], py + h * along[1], CYAN, 9, size=30)
            b.arrow(px, py, px + z * down[0], py + z * down[1], RED, 9, size=30)
            b.text(px + h * along[0] - 6, py + h * along[1] - 34, 'H', 36, CYAN, weight=700)
            b.text(px + z * down[0] + 24, py + z * down[1] + 26, 'Z', 36, RED, weight=700)
        b.arrow(px, py, fx, fy, AMBER, 11, size=36)
        b.circle(px, py, 10, INK)
        if dip == 60:
            b.text(fx - 26, fy - 4, 'F', 38, AMBER, weight=700)
        elif dip == 90:
            b.text(fx - 34, fy - 20, 'F', 38, AMBER, weight=700)
        else:
            b.text(fx + 34, fy + 20, 'F', 38, AMBER, weight=700)
    for px, py, name, dip, meaning in ((40, 160, t('Pôle magnétique', 'Magnetic pole'), '90°', t('H = 0 : compas inutilisable', 'H = 0: compass useless')),
                                       (742, 318, 'France', '60°', t('H = moitié de F', 'H = half of F')),
                                       (812, 566, t('Équateur magnétique', 'Magnetic equator'), '0°', t('H = F : compas stable', 'H = F: compass steady'))):
        b.text(px, py, name, 32, INK, 'start', 700)
        b.text(px, py + 42, t('inclinaison ', 'dip ') + dip, 30, AMBER, 'start', 700)
        b.text(px, py + 82, meaning, 30, CYAN, 'start', 600)


@diagram('PPL_NAV_012')
def ppl_nav_012(b, t):
    """The two lines swap shapes from one projection to the other; both charts are computed."""
    b.text(310, 156, t('Mercator directe', 'Direct Mercator'), 34, INK, weight=700)
    b.text(890, 156, t('Lambert conforme', 'Lambert conformal'), 34, INK, weight=700)
    stretch = lambda lat: math.log(math.tan(math.radians(45 + lat / 2)))
    mercator = lambda lat, lon: (310 + math.radians(lon) * 300, 716 - stretch(lat) * 300)
    for lon in range(-40, 41, 20):
        b.line(*mercator(10, lon), *mercator(70, lon), MUTED, 2.5)
    for lat in (10, 30, 50, 70):
        b.line(*mercator(lat, -40), *mercator(lat, 40), MUTED, 2.5)
    great = [(math.degrees(math.atan(math.tan(math.radians(50)) / math.cos(math.radians(40)) * math.cos(math.radians(lon)))), lon) for lon in range(-40, 41, 5)]
    b.line(*mercator(50, -40), *mercator(50, 40), BLUE, 8)
    b.curve([mercator(*p) for p in great], ORANGE, 8)
    cone = .707
    lambert = lambda lat, lon: (890 + polar(560 * (math.tan(math.radians(45 - lat / 2)) / math.tan(math.radians(20))) ** cone, lon * cone)[0], -130 - polar(560 * (math.tan(math.radians(45 - lat / 2)) / math.tan(math.radians(20))) ** cone, lon * cone)[1])
    for lon in range(-28, 29, 14):
        b.line(*lambert(30, lon), *lambert(70, lon), MUTED, 2.5)
    for lat in (30, 43, 57, 70):
        b.curve([lambert(lat, lon) for lon in range(-28, 29, 7)], MUTED, 2.5)
    b.curve([lambert(50, lon) for lon in range(-28, 29, 7)], BLUE, 8)
    b.line(*lambert(50, -28), *lambert(50, 28), ORANGE, 8)
    for place, lon in ((mercator, 40), (lambert, 28)):
        for name, side in (('A', -1), ('B', 1)):
            px, py = place(50, side * lon)
            b.circle(px, py, 11, INK)
            b.text(px + side * 32, py, name, 36, INK, weight=700)
    for px, great_y, rhumb_y in ((310, 320, 452), (890, 354, 470)):
        b.text(px, great_y, t('orthodromie', 'great circle'), 32, ORANGE, weight=700, halo='#0c182b')
        b.text(px, rhumb_y, t('loxodromie', 'rhumb line'), 32, '#8fc0ff', weight=700, halo='#0c182b')


@diagram('PPL_NAV_002')
def ppl_nav_002(b, t):
    """Altitude starts at the sea, height starts at the ground."""
    y = lambda feet: 628 - feet * .34
    top, ground = y(1230), y(810)
    b.rect(30, 628, 1140, 62, '#1b5a94')
    b.poly([(400, 628), (430, 540), (476, 420), (520, ground), (760, ground), (790, 440), (830, 560), (850, 628)], GROUND)
    b.poly([(612, ground), (640, top), (668, ground)], stroke=INK, width=6, closed=False)
    for share in (.25, .5, .75):
        half = 28 * (1 - share)
        b.line(640 - half, ground + (top - ground) * share, 640 + half, ground + (top - ground) * share, INK, 4)
    b.line(200, top, 940, top, MUTED, 3, '10 9')
    b.line(760, ground, 940, ground, MUTED, 3, '10 9')
    b.measure(220, 626, 220, top + 2, '', CYAN)
    b.lines(244, 440, t(('altitude', '1 230 ft', 'AMSL'), ('altitude', '1,230 ft', 'AMSL')), 34, CYAN, 'start', 700)
    b.measure(920, ground, 920, top + 2, '', ORANGE)
    b.lines(944, (top + ground) / 2, t(('hauteur', '420 ft'), ('height', '420 ft')), 34, ORANGE, 'start', 700)
    b.measure(920, 626, 920, ground + 2, '', MUTED)
    b.lines(944, 500, t(('sol', '810 ft'), ('ground', '810 ft')), 34, MUTED, 'start', 700)
    b.text(600, 660, t('niveau moyen de la mer', 'mean sea level'), 30, INK, weight=700)
    b.rect(330, 134, 270, 62, '#f5f1e4', INK, 2, 10)
    b.poly([(352, 184), (366, 148), (380, 184)], stroke='#23406b', width=4, closed=False)
    b.circle(366, 186, 3, '#23406b')
    b.text(396, 166, '1230', 32, '#1668b8', 'start', 700)
    b.text(484, 166, '(420)', 32, '#c25a12', 'start', 700)
    b.text(316, 166, t('sur la carte', 'on the chart'), 30, INK, 'end', 600)


@diagram('PPL_NAV_003')
def ppl_nav_003(b, t):
    """The wind splits into a part along the track and a part across it, at one scale."""
    x, y, knot = 210, 420, 15
    b.arrow(60, y, 1150, y, INK, 5, size=26)
    b.text(1010, y + 36, t('route 090°', 'track 090°'), 32, INK, weight=700)
    nose = polar(400, 84)
    b.line(x, y, x + nose[0], y + nose[1], CYAN, 4, '14 9')
    b.aeroplane(x, y, 1, 84, CYAN)
    b.curve(around(x, y, 330, 90, 84.4, 4), CYAN, 6)
    b.text(x + 230, y - 72, t('dérive 6°', 'drift 6°'), 34, CYAN, weight=700)
    tip = (700, y - 6)
    along, across = 20 * math.cos(math.radians(30)) * knot, 10 * knot
    b.arrow(tip[0] + along, tip[1] - across, *tip, AMBER, 13, size=40)
    b.arrow(tip[0] + along, tip[1] - across, tip[0], tip[1] - across, RED, 7, size=28)
    b.arrow(tip[0], tip[1] - across, *tip, PURPLE, 7, size=28)
    b.curve(around(*tip, 120, 61, 89, 5), INK, 4)
    b.text(tip[0] + 154, tip[1] - 34, '30°', 30, INK, weight=700)
    b.lines(tip[0] + 210, tip[1] - 76, t(('vent 060°', '20 kt'), ('wind 060°', '20 kt')), 32, AMBER, 'start', 700)
    b.text(tip[0] + along / 2, tip[1] - across - 32, t('effectif : 18 kt de face', 'headwind: 18 kt'), 32, RED, weight=700)
    b.lines(tip[0] - 20, tip[1] - across + 58, t(('traversier :', '10 kt'), ('crosswind:', '10 kt')), 32, PURPLE, 'end', 700)
    for row, (name, value, colour) in enumerate(((t('Vp', 'TAS'), 100, CYAN), (t('Vs', 'GS'), 82, GREEN))):
        by = 536 + row * 78
        b.text(110, by + 30, name, 36, colour, 'end', 700)
        b.rect(130, by, value * 7.6, 60, colour, radius=6)
        b.text(154, by + 31, f'{value} kt', 34, DARK, 'start', 700)
    b.rect(130 + 82 * 7.6, 614, 18 * 7.6, 60, 'none', RED, 4, 6)
    b.text(130 + 91 * 7.6, 645, '−18 kt', 32, RED, weight=700)
    b.arrow(80, 210, 80, 150, MUTED, 4, size=20)
    b.text(80, 232, 'N', 28, MUTED, weight=700)


@diagram('PPL_NAV_009')
def ppl_nav_009(b, t):
    """Air vector plus wind vector gives the ground vector; all three to scale."""
    start, knot = (90, 166), 7.9
    ends = {}
    for name, direction, speed in (('air', 130, 90), ('ground', 120, 80)):
        dx, dy = polar(speed * knot, direction)
        ends[name] = start[0] + dx, start[1] + dy
    b.arrow(*start, *ends['air'], CYAN, 7, 1, 30, False)
    b.arrow(*start, *ends['ground'], GREEN, 7, 2, 30, False)
    b.arrow(*ends['air'], *ends['ground'], AMBER, 7, 3, 24, False)
    b.circle(*start, 11, INK)
    b.curve(around(*start, 250, 120.5, 129.5, 4), INK, 5)
    b.text(430, 200, t('dérive 10°', 'drift 10°'), 34, INK, 'start', 700)
    b.line(424, 212, start[0] + polar(250, 125)[0] + 6, start[1] + polar(250, 125)[1] - 4, INK, 2.5)
    b.lines(70, 500, t(('Air', 'cap 130°, 90 kt'), ('Air', 'heading 130°, 90 kt')), 32, CYAN, 'start', 700)
    b.lines(500, 316, t(('Sol', 'route 120°, 80 kt'), ('Ground', 'track 120°, 80 kt')), 32, GREEN, 'start', 700)
    b.lines(ends['air'][0] + 34, 556, t(('Vent', 'du 180°, 18 kt'), ('Wind', 'from 180°, 18 kt')), 32, AMBER, 'start', 700)
    b.rect(820, 142, 340, 216, PANEL, '#35506f', 2, 16)
    for i, (name, colour) in enumerate(((t('air', 'air'), CYAN), (t('sol', 'ground'), GREEN), (t('vent', 'wind'), AMBER))):
        y = 184 + i * 66
        b.arrow(850, y, 970, y, colour, 6, i + 1, 24, False)
        b.text(994, y, name, 32, colour, 'start', 700)
    b.arrow(1100, 500, 1100, 436, MUTED, 4, size=20)
    b.text(1100, 522, 'N', 28, MUTED, weight=700)


@diagram('PPL_NAV_016')
def ppl_nav_016(b, t):
    """Turning the inner disc to one ratio solves every time and distance at that speed."""
    x, y, rim, seam, hub = 808, 418, 272, 214, 152
    turn = 360 * math.log10(9 / 6)
    b.circle(x, y, rim, '#23405f', INK, 4)
    b.circle(x, y, seam, '#0f2036', INK, 4)
    b.circle(x, y, hub, PANEL, MUTED, 3)
    for value in (10, 12, 15, 20, 25, 30, 40, 50, 60, 70, 80, 90):
        angle = 360 * math.log10(value / 10)
        for inner, start, end, place, shift, colour in ((False, seam, seam + 14, 243, 0, INK), (True, seam - 14, seam, 182, turn, CYAN)):
            (ax, ay), (bx, by), (cx, cy) = polar(start, angle + shift), polar(end, angle + shift), polar(place, angle + shift)
            b.line(x + ax, y + ay, x + bx, y + by, colour, 4)
            marked = (value, inner) in ((60, True), (90, False), (20, True), (30, False))
            shade = (AMBER if value in (60, 90) else GREEN) if marked else colour
            b.text(x + cx, y + cy, str(value), 32 if marked else 25, shade, weight=700)
    for angle, colour in ((360 * math.log10(9), AMBER), (360 * math.log10(3), GREEN)):
        (ax, ay), (bx, by) = polar(hub + 6, angle), polar(rim + 6, angle)
        side = polar(27, angle + 90)
        b.line(x + ax + side[0], y + ay + side[1], x + bx + side[0], y + by + side[1], colour, 4)
        b.line(x + ax - side[0], y + ay - side[1], x + bx - side[0], y + by - side[1], colour, 4)
    b.lines(x, y, t(('La règle donne', 'les chiffres,', 'la tête place', 'la virgule'), ('The rule gives', 'the digits,', 'your head the', 'decimal point')), 29, INK, weight=600)
    b.text(40, 176, t('60 min face à 90 kt', '60 min against 90 kt'), 38, AMBER, 'start', 700)
    b.line(t(420, 442), 172, x - 104, y - 262, AMBER, 3)
    b.text(40, 660, t('20 min face à 30 NM', '20 min against 30 NM'), 38, GREEN, 'start', 700)
    b.line(t(430, 446), 664, x + 10, y + 276, GREEN, 3)
    b.text(40, 372, 'Distance (NM)', 34, INK, 'start', 700)
    b.line(290, 372, x - 246, y - 38, INK, 3)
    b.text(40, 450, t('Temps (min)', 'Time (min)'), 34, CYAN, 'start', 700)
    b.line(250, 450, x - 190, y + 26, CYAN, 3)


@diagram('PPL_NAV_008')
def ppl_nav_008(b, t):
    """The lower limit clears the active area, the upper one stays below the class D floor."""
    y = lambda feet: 668 - feet * .117
    b.rect(30, y(4500), 1140, y(3000) - y(4500), BLUE, opacity=.4)
    b.line(30, y(3000), 1170, y(3000), '#8fc0ff', 4)
    for px, scale in ((130, 1), (330, 1.2), (560, 1.05), (800, 1.25), (1040, 1.1)):
        b.cloud(px, y(3800) - 22 * scale, scale, '#c7d2df')
    b.rect(30, y(2800), 1140, y(2400) - y(2800), GREEN, opacity=.45)
    b.terrain([(30, 668), (380, 660), (520, 590), (620, y(1400)), (720, 580), (860, 656), (1170, 668)])
    b.rect(500, y(1900), 250, 668 - y(1900), RED, RED, 4, opacity=.35)
    b.text(625, 480, t('zone R active', 'active R area'), 32, INK, weight=700)
    b.text(770, y(1900), t('1 900 ft', '1,900 ft'), 32, RED, 'start', 700)
    b.text(620, 610, t('1 400 ft', '1,400 ft'), 28, INK, weight=700)
    b.text(44, y(3000) - 28, t('TMA classe D : dès 3 000 ft', 'Class D TMA: from 3,000 ft'), 32, INK, 'start', 700)
    b.text(1156, y(3800) + 26, t('nuages : 3 800 ft', 'cloud: 3,800 ft'), 30, INK, 'end', 700)
    b.text(1150, y(2600), t('2 400 à 2 800 ft', '2,400 to 2,800 ft'), 36, INK, 'end', 700)
    b.side_aeroplane(170, y(2600) - 2, .52, 0, INK, gear=False)
    b.poly([(400, y(2600) - 26), (426, y(2600)), (400, y(2600) + 26), (374, y(2600))], AMBER, DARK, 3)
    b.text(366, 436, t('point de décision', 'decision point'), 30, AMBER, 'end', 700)
    b.curve([(394, y(2600) + 30), (380, 480), (330, 540), (190, 560)], AMBER, 6, 28, '14 10')
    b.text(130, 600, t('repli', 'way out'), 32, AMBER, weight=700)


@diagram('PPL_NAV_007')
def ppl_nav_007(b, t):
    """The error grows with the distance flown, so the river ahead settles it."""
    y, start, estimate, mile = 440, 110, 790, 34
    b.path('M1004 134Q1030 230 1000 320Q974 420 1008 520Q1034 610 1004 690H1076Q1106 610 1080 520Q1046 420 1072 320Q1102 230 1076 134Z', '#2a78bd')
    b.line(40, y, 996, y, INK, 5)
    b.arrow(1082, y, 1164, y, INK, 5, size=26)
    b.circle(estimate, y, 2 * mile, '#3a2a1c', ORANGE, 5)
    b.circle(start, y, 15, GREEN, INK, 3)
    b.circle(estimate, y, 11, ORANGE)
    b.aeroplane(estimate - 8, y - 34, .34, 90, INK)
    b.arrow(estimate + 30, y - 34, estimate + 150, y - 34, INK, 7, size=28)
    b.text(estimate + 64, y - 96, t('tenir le cap', 'hold the heading'), 32, INK, weight=700)
    b.measure(start, 564, estimate, 564, '', AMBER)
    b.tag((start + estimate) / 2, 564, t('20 NM en 12 min, à 100 kt', '20 NM in 12 min, at 100 kt'), AMBER, 30)
    b.lines(start - 70, 330, t(('dernier point sûr', '10 h 00'), ('last certain point', '10:00')), 32, GREEN, 'start', 700)
    b.lines(560, 262, t(('point estimé', '10 h 12'), ('estimated point', '10:12')), 32, ORANGE, weight=700)
    b.line(620, 300, estimate - 8, y - 14, ORANGE, 3)
    b.line(estimate, y, estimate + 48, y + 48, ORANGE, 4)
    b.text(estimate + 8, y + 100, t('rayon 2 NM', 'radius 2 NM'), 30, ORANGE, weight=700)
    b.lines(1040, 640, t(('ligne', 'd’arrêt'), ('stop', 'line')), 32, INK, weight=700, halo='#174a78')


@diagram('PPL_NAV_004')
def ppl_nav_004(b, t):
    """What each aid measures: from the station, from the nose, or a slant length."""
    for x, name, color, meaning in ((210, 'VOR', CYAN, t(('radiale 090 :', 'à l’est, quel que', 'soit le cap'), ('radial 090:', 'to the east,', 'any heading'))),
                                    (600, 'NDB + ADF', AMBER, t(('gisement 040° :', 'angle depuis', 'le nez'), ('relative bearing', '040°: angle', 'from the nose'))),
                                    (990, 'DME', GREEN, t(('distance', 'oblique,', 'pas au sol'), ('slant range,', 'not ground', 'distance')))):
        b.text(x, 160, name, 42, color, weight=700)
        b.lines(x, 620, meaning, 32, INK, weight=600, gap=1.22)
    for x in (405, 795):
        b.line(x, 140, x, 690, '#2c4560', 3)
    # VOR: compass rose, radial to the east, nose elsewhere
    centre = 160, 380
    b.circle(*centre, 112, stroke=MUTED, width=3)
    for angle in range(0, 360, 30):
        (dx, dy), (ex, ey) = polar(112, angle), polar(96, angle)
        b.line(centre[0] + dx, centre[1] + dy, centre[0] + ex, centre[1] + ey, MUTED, 4)
    b.text(centre[0], centre[1] - 76, 'N', 32, MUTED, weight=700)
    b.line(*centre, 316, 380, CYAN, 7)
    b.circle(*centre, 12, CYAN)
    b.aeroplane(330, 380, .42, 320, INK)
    # ADF: the angle starts at the nose
    plane, beacon = (560, 470), polar(228, 40)
    b.line(*plane, plane[0], 236, MUTED, 4, '12 10')
    b.line(*plane, plane[0] + beacon[0], plane[1] + beacon[1], AMBER, 6)
    b.circle(plane[0] + beacon[0], plane[1] + beacon[1], 14, AMBER)
    b.curve([(plane[0] + polar(150, a)[0], plane[1] + polar(150, a)[1]) for a in range(4, 39, 4)], INK, 6, head=22)
    b.text(plane[0] + 34, plane[1] - 178, '040°', 32, INK, 'start', 700)
    b.aeroplane(*plane, .5, 0, INK)
    # DME: from the aeroplane down to the station
    b.line(836, 500, 1160, 500, GROUND, 14)
    b.poly([(864, 494), (884, 440), (904, 494)], GREEN)
    b.line(1090, 292, 1090, 490, MUTED, 4, '12 10')
    b.line(892, 446, 1072, 290, GREEN, 7)
    b.side_aeroplane(1086, 262, .58, 0, INK, gear=False)


@diagram('PPL_NAV_006')
def ppl_nav_006(b, t):
    """Planned times above the route, observed and revised times below; legs drawn to scale."""
    start, mile, route = 130, 15.2, 372
    fixes = [start, start + 27 * mile, start + 63 * mile]
    clock = lambda hour, minute: t(f'{hour} h {minute:02d}', f'{hour}:{minute:02d}')
    b.text(36, 150, t('prévu', 'planned'), 34, MUTED, 'start', 700)
    b.text(152, 566, t('réel, puis révisé', 'actual, then revised'), 34, AMBER, 'start', 700)
    b.line(fixes[0], route, fixes[2], route, INK, 7)
    for x, name, planned, actual, color in zip(fixes, 'PQR', ((9, 5), (9, 23), (9, 47)), ((9, 5), (9, 25), (9, 52)), (INK, GREEN, AMBER)):
        b.circle(x, route, 30, '#152a44', INK, 5)
        b.text(x, route, name, 34, INK, weight=700)
        b.text(x, 212, clock(*planned), 38, MUTED, weight=600)
        b.line(x, 238, x, route - 34, MUTED, 3, '6 9')
        b.line(x, route + 34, x, 610, color, 3, '6 9')
        b.text(x, 640, clock(*actual), 46, color, weight=700)
    for left, right, length, plan, real, color in ((0, 1, '27 NM', t('18 min à 90 kt', '18 min at 90 kt'), t(('20 min', 'donc 81 kt'), ('20 min', 'so 81 kt')), GREEN),
                                                   (1, 2, '36 NM', t('24 min à 90 kt', '24 min at 90 kt'), t(('à 81 kt', 'donc 27 min'), ('at 81 kt', 'so 27 min')), AMBER)):
        x = (fixes[left] + fixes[right]) / 2
        b.text(x, route - 34, length, 36, INK, weight=700)
        b.text(x, 262, plan, 32, MUTED, weight=600)
        b.lines(x, 470, real, 40, color, weight=700, gap=1.2)
