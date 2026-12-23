"""Clouds, fog, precipitation, air masses and fronts, then altimeter settings, ACAS and air traffic services."""
import math

from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, GREEN, GREY, GROUND, INK, MUTED, ORANGE, PANEL, RED, polar

PINK, PALE_BLUE, FOG = '#ffb3bc', '#a9ccff', '#e6edf5'
CLOUD, SHEET, STORM = '#c3d2e2', '#8fa3b8', '#55687e'


def cumulonimbus(b, x, base, top, width):
    """Tower spreading into an anvil; width is the span of the anvil, twice that of the tower."""
    with b.group(f'translate({x} {base}) scale({width / 400:.3f} {(base - top) / 400:.3f})'):
        b.path('M-92 0C-128 0-134-50-98-58C-128-92-98-134-68-130C-88-170-66-214-46-222C-50-300-90-350-200-400L200-400'
               'C100-350 56-300 52-222C78-210 92-168 68-130C108-128 126-88 98-60C136-50 130 0 94 0Z', CLOUD)
    b.line(x - .22 * width, base, x + .22 * width, base, STORM, 7)


@diagram('ATPL_050_111')
def pro_050_111(b, t):
    """Each genus sits in its level; only the thick clouds cross the limits."""
    lid, ground = 176, 664
    high, middle, low = (lid, 356), (322, 508), (508, ground)
    b.rect(30, 130, 1140, lid - 130, '#0d1c3a')
    for (top, bottom), color in ((low, '#3a76a8'), (middle, '#29598c'), (high, '#1a3d6b')):
        b.rect(30, top, 1140, bottom - top, color)
    b.rect(30, middle[0], 1140, high[1] - middle[0], '#214b7b')
    b.line(30, lid, 1170, lid, AMBER, 6, cap='butt')
    b.rect(30, ground, 1140, 36, GROUND)
    b.text(50, 152, 'Tropopause', 28, AMBER, 'start', 700)
    b.text(50, ground + 19, t('Sol', 'Ground'), 26, INK, 'start', 700)
    for x, (top, bottom), label in ((52, high, t('Étage supérieur', 'High level')), (70, middle, t('Étage moyen', 'Middle level')), (52, low, t('Étage inférieur', 'Low level'))):
        b.line(x, top + 8, x, bottom - 6, CYAN, 6)
        b.text(88, (top + bottom) / 2, label, 29, CYAN, 'start', 700)

    for x, y in ((350, 226), (420, 214), (490, 228)):
        b.curve([(x, y), (x + 34, y - 5), (x + 56, y - 12), (x + 64, y - 22), (x + 56, y - 28)], INK, 5)
    for i in range(12):
        b.circle(574 + i % 4 * 17, 202 + i // 4 * 14, 5, INK)
    b.rect(345, 242, 290, 11, INK, radius=5, opacity=.45)
    b.lines(345, 290, ('Cirrus, cirrocumulus,', 'cirrostratus'), 27, INK, 'start', 700, 1.15)
    for i in range(7):
        b.path(f'M{350 + i * 42} 394a17 11 0 1 1 34 0a17 9 0 1 1-34 0Z', INK)
    b.rect(345, 418, 290, 24, SHEET, radius=10)
    b.text(345, 472, 'Altocumulus, altostratus', 26, INK, 'start', 700)
    for i in range(3):
        b.path(f'M{348 + i * 57} 552a27 20 0 1 1 54 0a27 11 0 1 1-54 0Z', CLOUD)
    b.rect(345, 574, 176, 18, SHEET, radius=8)
    b.cloud(590, 572, .72, INK)
    b.lines(345, 628, ('Stratus, stratocumulus,', 'cumulus'), 26, INK, 'start', 700, 1.12)

    b.rain(722, 850, 606, ground, 30, color=PALE_BLUE)
    cumulonimbus(b, 785, 600, lid + 6, 330)
    b.text(785, 572, 'Cumulonimbus', 26, DARK, weight=700)
    b.rain(950, 1150, 580, ground, 28, color=PALE_BLUE)
    b.path('M935 352Q930 336 960 338Q1000 324 1045 336Q1100 326 1140 338Q1160 340 1158 356V556Q1160 574 1138 572Q1090 582 1046 572Q1000 582 958 572Q932 574 935 552Z', STORM)
    b.text(1047, 456, 'Nimbostratus', 30, INK, weight=700)


@diagram('ATPL_050_112')
def pro_050_112(b, t):
    """One landscape, one white layer: only the reason why the air saturates changes."""
    level, bottom = 520, 580
    scenes = ((30, '#0b1530', t('Rayonnement', 'Radiation')), (315, '#2f6d9f', 'Advection'), (600, '#2f6d9f', t('Orographique', 'Orographic')), (885, '#3d5570', 'Frontal'))
    for x, sky, name in scenes:
        b.rect(x, 130, 285, bottom - 130, sky)
        b.text(x + 142, 164, name, 32, INK, weight=700)
    for x, y in ((62, 215), (120, 250), (182, 208), (246, 242), (288, 212), (76, 310), (276, 318)):
        b.circle(x, y, 3.5, INK)

    b.path(f'M60 {level - 52}Q170 {level - 66} 290 {level - 52}V{level + 10}H60Z', FOG)
    b.poly([(30, bottom), (30, 400), (62, 424), (100, 486), (138, level), (212, level), (246, 486), (280, 440), (300, 446), (315, 480), (315, bottom)], GROUND)
    for x in (142, 208):
        b.curve([(x + 9 * math.sin(i * math.pi / 4), level - 4 - i * 8.6) for i in range(25)] + [(x, level - 220), (x, level - 240)], RED, 7, 28)

    b.rect(316, level, 300, bottom - level, '#1d4f80')
    for i in range(2):
        b.path(f'M330 {level + 22 + i * 22}' + 'q17-10 34 0t34 0' * 4, stroke=BLUE, width=3)
    b.path(f'M322 {level + 2}Q318 {level - 44} 360 {level - 42}Q460 {level - 60} 556 {level - 42}Q600 {level - 44} 598 {level + 2}Z', FOG)
    b.arrow(345, 415, 565, 415, ORANGE, 16, size=42)

    b.poly([(598, bottom), (598, level), (640, level - 12), (700, 440), (752, 360), (792, 306), (822, 342), (852, 410), (890, level), (890, bottom)], GROUND)
    b.path('M676 430Q664 396 696 384Q700 344 734 334Q742 280 790 270Q838 262 846 306Q880 340 850 366Q800 380 762 416Q716 452 676 430Z', FOG, opacity=.9)
    b.curve([(618, 466), (646, 446), (662, 404), (682, 350), (712, 296)], ORANGE, 14, 38)

    slope = lambda x: level - .62 * (x - 905)
    b.poly([(905, level), (1170, slope(1170)), (1170, level)], '#24548c')
    for x in range(972, 1160, 27):
        for y in range(int(slope(x)) + 8, level - 20, 28):
            b.line(x, y, x - 6, y + 16, PALE_BLUE, 4)
    with b.group(clip=b.clip('<rect x="885" y="130" width="285" height="450"/>')):
        with b.group(f'translate(905 {level}) rotate({-math.degrees(math.atan(.62)):.2f})'):
            b.path('M34-14Q14-52 64-66Q90-98 146-88Q190-112 236-92Q300-116 390-92V-14Z', SHEET)
    b.line(905, level, 1170, slope(1170), RED, 5, cap='butt')
    b.path(f'M935 {level + 2}Q936 {level - 34} 975 {level - 36}Q1070 {level - 50} 1170 {level - 38}V{level + 2}Z', FOG)
    b.rect(885, level, 285, bottom - level, GROUND)
    for x, _, _ in scenes[1:]:
        b.line(x, 130, x, bottom, '#0d1a2c', 6, cap='butt')

    b.rect(40, 628, 66, 30, FOG, radius=12)
    b.text(124, 643, t('Visibilité inférieure à 1 000 m', 'Visibility below 1,000 m'), 30, FOG, 'start', 700)
    frame = b.clip('<rect x="672" y="592" width="250" height="108" rx="14"/>')
    with b.group(clip=frame):
        b.rect(672, 592, 250, 108, '#0f2c50')
        b.rect(672, 672, 250, 28, ORANGE)
        for x in range(706, 910, 46):
            b.curve([(x + 9 * math.sin(i * 1.1), 670 - i * 8) for i in range(8)], FOG, 9)
    b.rect(672, 592, 250, 108, stroke=MUTED, width=3, radius=14)
    b.text(942, 643, t('Fumée de mer', 'Sea smoke'), 32, INK, 'start', 700)


@diagram('ATPL_050_113')
def pro_050_113(b, t):
    """The same snowflake arrives as snow, rain or freezing rain, according to the layers it crosses."""
    top, ground, cold, warm = 214, 588, '#2a5c9b', '#b3602a'
    below, above = t('Moins de 0 °C', 'Below 0 °C'), t('Plus de 0 °C', 'Above 0 °C')
    columns = (
        (40, ((top, ground, cold, below),), (t('Neige', 'Snow'), 'SN')),
        (425, ((top, 344, cold, below), (344, ground, warm, above)), (t('Pluie', 'Rain'), 'RA')),
        (810, ((top, 344, cold, below), (344, 474, warm, above), (474, ground, cold, below)), (t('Pluie verglaçante', 'Freezing rain'), 'FZRA')))
    for left, layers, (name, code) in columns:
        for start, end, color, label in layers:
            b.rect(left, start, 350, end - start, color)
            b.text(left + 16, (start + end) / 2 + (10 if start == top else 0), label, 28, INK, 'start', 700)
        melted = layers[1][0] + 26 if len(layers) > 1 else ground
        for i in range(27):
            x, y = left + 238 + i % 3 * 40, top + 36 + i // 3 * 38 + i % 3 * 12
            if y < min(melted, ground - 14):
                for angle in (0, 60, 120):
                    dx, dy = polar(11, angle)
                    b.line(x - dx, y - dy, x + dx, y + dy, INK, 3.5)
            elif y < ground - 14:
                b.path(f'M{x} {y - 13}C{x + 4} {y - 5} {x + 8} {y - 1} {x + 8} {y + 4}A8 8 0 0 1 {x - 8} {y + 4}C{x - 8} {y - 1} {x - 4} {y - 5} {x} {y - 13}Z', '#8fd0ff', DARK, 1.5)
        b.text(left + 175, 636, name, 32, INK, weight=700)
        b.text(left + 175, 678, code, 34, AMBER, weight=700)
    b.path('M30 150Q30 134 60 138Q130 126 210 138Q330 124 440 138Q560 126 680 138Q800 124 910 138Q1030 126 1130 138Q1170 134 1170 152V206Q1160 224 1110 216Q1000 228 900 216Q780 228 660 216Q540 228 420 216Q300 228 190 216Q90 226 50 216Q30 214 30 200Z', SHEET)
    b.text(600, 178, t('Nuage froid, neige', 'Cold cloud, snow'), 32, DARK, weight=700)
    b.rect(30, ground, 1140, 16, GREY)
    for i in range(9):
        b.circle(62 + i * 38, ground + 1, 12, INK)
    b.rect(40, ground, 350, 9, INK)
    b.rect(810, ground - 7, 350, 13, '#c9f4ff', CYAN, 2, 6)
    for x in range(840, 1130, 70):
        b.line(x, ground - 2, x + 34, ground - 2, '#ffffff', 4)


# Simplified coastlines, longitude then latitude in degrees.
CONTINENTS = (
    (110, 74), (60, 69), (54, 68.5), (46, 68), (44, 66.5), (40, 65), (38, 64.2), (34.5, 64.5), (33, 66.6), (41, 66.4), (41, 67.6), (33, 69.4), (26, 71), (19, 69.8), (14, 67.5),
    (11, 64.5), (6, 62.3), (5, 60.5), (5.5, 59), (7, 58), (8.5, 58.2), (10.6, 59.3), (11.3, 58.8), (12.7, 56.2), (13, 55.4), (14.3, 55.5), (16, 56.2), (16.7, 57.5), (18.5, 59.5),
    (17.3, 61), (18, 62.6), (21.5, 64.3), (22.5, 65.8), (25, 65.2), (25, 64.7), (21.5, 63), (21.3, 61), (23, 60), (28, 60.5), (30, 59.9), (28, 59.5), (24, 59.4), (23.5, 58.7),
    (24.4, 58.2), (24.2, 57.2), (22.5, 57.6), (21, 56.8), (21, 55.5), (19.8, 54.5), (18.5, 54.7), (16.5, 54.5), (14.2, 53.9), (12.5, 54.4), (11, 54), (9.8, 55), (10.9, 56.4),
    (10.6, 57.6), (8.2, 57), (8.1, 55.6), (8.8, 54), (7, 53.5), (5, 53.2), (4.5, 52.2), (3.5, 51.4), (1.7, 50.9), (1.5, 50.1), (.2, 49.6), (-1.3, 49.4), (-1.8, 49.7), (-1.5, 48.7),
    (-4.7, 48.5), (-4.3, 47.9), (-2.3, 47.2), (-1.2, 46), (-1.3, 44.5), (-1.8, 43.4), (-4.5, 43.4), (-8, 43.7), (-9.2, 43), (-8.8, 41.5), (-9.4, 38.8), (-8.8, 37.1), (-7, 37.2),
    (-6.2, 36.4), (-5.5, 36.1), (-2.2, 36.8), (-.7, 37.7), (.1, 38.7), (-.3, 39.5), (.9, 41), (3.2, 41.9), (3.1, 43.1), (4.8, 43.4), (7.5, 43.8), (8.9, 44.4), (10.3, 43.2),
    (12.3, 41.7), (14.5, 40.6), (15.7, 39.5), (15.7, 38), (16.6, 38.5), (17.1, 39.2), (16.8, 40.4), (18.4, 40), (17, 41.1), (16, 41.8), (14.2, 42.5), (13.5, 43.6), (12.4, 44.6),
    (12.4, 45.4), (13.7, 45.6), (13.9, 45), (15, 44.7), (16, 43.5), (18.5, 42.3), (19.5, 41), (20.2, 39.5), (21.3, 37.8), (22.5, 36.5), (23.2, 37.9), (24, 38), (22.8, 39.3),
    (23, 40.4), (24, 40.2), (26, 40.8), (26.4, 39.5), (26.5, 38.5), (27.5, 37), (30.5, 36.7), (32.5, 36.1), (36, 36.8), (35.8, 35), (34.9, 32.5), (34.2, 31.3), (32.3, 31.2),
    (30, 31.3), (25, 31.6), (23, 32.6), (20, 32.5), (20, 30.7), (18, 30.6), (15.3, 32.3), (11.5, 33.1), (10.3, 34.3), (11, 36.9), (9.8, 37.3), (5, 36.8), (0, 35.9), (-2.2, 35.1),
    (-5.4, 35.9), (-6.2, 35), (-9.6, 32), (-9.8, 30), (-13, 27.8), (-16, 24), (-17, 21), (-16.5, 14), (10, 5), (60, 5), (110, 10))
ISLANDS = (
    ((-5.7, 50.1), (-3.5, 50.3), (1.3, 51.1), (.7, 51.5), (1.7, 52.7), (.2, 53), (-.2, 54), (-1.6, 55.3), (-3, 56), (-2, 57.5), (-4, 57.7), (-3.1, 58.6), (-5, 58.6), (-5.8, 57.3),
     (-5.5, 56), (-4.8, 54.8), (-3, 54.8), (-3, 53.4), (-4.5, 53.2), (-4.1, 52.4), (-5.2, 51.9), (-3, 51.4), (-4.3, 51.1)),
    ((-6.2, 52.2), (-9.8, 51.5), (-10, 53.3), (-8.5, 54.3), (-7.5, 55.3), (-5.6, 54.6), (-6.1, 53.3)),
    ((-22.5, 63.9), (-18.8, 63.4), (-14.6, 64.4), (-14.8, 65.7), (-16.3, 66.5), (-20.3, 65.9), (-22.5, 66.4), (-24.3, 65.6), (-22, 64.5)),
    ((-43.5, 60), (-40, 65), (-32, 68), (-22, 70.2), (-20, 74), (-18, 80), (-60, 82), (-54, 70), (-51, 64)),
    ((8.2, 41), (9.6, 41), (9.6, 39.2), (8.4, 39)), ((8.6, 42.4), (9.4, 43), (9.5, 41.6), (8.8, 41.6)), ((12.5, 38), (15.6, 38.2), (15.1, 36.7), (12.6, 37.6)),
    ((11, 55.6), (12.5, 56), (12.2, 55)), ((11, 79), (16, 76.6), (25, 78.5), (20, 80)))
INLAND_SEAS = (
    ((29, 41.2), (31.5, 41.3), (35, 42), (38, 41), (41.5, 41.5), (39, 44), (37, 45), (39, 47), (35, 46.3), (36.5, 45.2), (33.5, 44.5), (32.5, 46), (30.8, 46.5), (28.8, 44.5), (27.7, 42.5)),
    ((47, 45), (51, 47), (53, 45.5), (51, 44.5), (53, 41), (54, 37), (49, 37.5), (50, 40.4), (47.5, 43)))


@diagram('ATPL_050_114')
def pro_050_114(b, t):
    """Six arrows into western Europe: colour gives the temperature, outline the humidity."""
    def place(longitude, latitude):
        """Stereographic projection centred on 4° E 50° N, 11.5 pixels per degree there."""
        east, north, centre = math.radians(longitude - 4), math.radians(latitude), math.radians(50)
        scale = 2 * math.degrees(11.5) / (1 + math.sin(centre) * math.sin(north) + math.cos(centre) * math.cos(north) * math.cos(east))
        return 590 + scale * math.cos(north) * math.sin(east), 436 - scale * (math.cos(centre) * math.sin(north) - math.sin(centre) * math.cos(north) * math.cos(east))

    sea, land = '#173a5c', '#8496a0'
    with b.group(clip=b.clip('<rect x="30" y="130" width="1140" height="570" rx="16"/>')):
        b.rect(30, 130, 1140, 570, sea)
        for shapes, color in (((CONTINENTS,) + ISLANDS, land), (INLAND_SEAS, sea)):
            for shape in shapes:
                b.poly([place(*point) for point in shape], color, color, 2)
    target = place(3, 48)
    for source, color, solid, code, name, at in (
            ((3, 71), BLUE, True, 'mA', t('Arctique maritime', 'Maritime arctic'), (556, 164, 'end')),
            ((48, 68), BLUE, False, 'cA', t('Arctique continental', 'Continental arctic'), (818, 164, 'start')),
            ((-36, 58), BLUE, True, 'mP', t('Polaire maritime', 'Maritime polar'), (60, 232, 'start')),
            ((44, 51), BLUE, False, 'cP', t('Polaire continental', 'Continental polar'), (898, 340, 'start')),
            ((-28, 38), ORANGE, True, 'mT', t('Tropical maritime', 'Maritime tropical'), (60, 548, 'start')),
            ((5, 29), ORANGE, False, 'cT', t('Tropical continental', 'Continental tropical'), (650, 626, 'start'))):
        x, y = place(*source)
        length = math.hypot(target[0] - x, target[1] - y) - 100
        with b.group(f'translate({x:.1f} {y:.1f}) rotate({math.degrees(math.atan2(target[1] - y, target[0] - x)):.1f})'):
            b.poly([(0, -17), (length - 48, -17), (length - 48, -33), (length, 0), (length - 48, 33), (length - 48, 17), (0, 17)], color, INK, 5, dash=None if solid else '11 9')
        b.text(at[0], at[1], code, 34, INK, at[2], 700, halo=DARK)
        b.text(at[0], at[1] + 36, name, 27, INK, at[2], 700, halo=DARK)
    for y, dash, meaning in ((622, None, t('air humide', 'moist air')), (664, '11 9', t('air sec', 'dry air'))):
        b.poly([(960, y - 12), (1012, y - 12), (1012, y + 12), (960, y + 12)], DARK, INK, 5, dash=dash)
        b.text(1028, y, meaning, 27, INK, 'start', 600, halo=DARK)


@diagram('ATPL_050_115')
def pro_050_115(b, t):
    """Both surfaces lean over the cold air; the same exaggeration keeps the cold front three times as steep."""
    exaggeration, cold, warm = 30, '#24548c', '#6b4650'
    for top, ground, name, color in ((130, 392, t('Front chaud', 'Warm front'), PINK), (416, 688, t('Front froid', 'Cold front'), PALE_BLUE)):
        b.rect(30, top, 1140, ground - top, warm)
    # Warm front: the surface rises ahead of its foot, to the right.
    foot, ground = 345, 392
    rise = exaggeration / 150
    y = lambda x: ground - rise * (x - foot)
    b.poly([(foot, ground), (1170, y(1170)), (1170, ground)], cold)
    for x in range(400, 660, 26):
        for drop in range(int(y(x)) + 6, ground - 14, 26):
            b.line(x, drop, x - 5, drop + 14, PALE_BLUE, 4)
    lean = math.degrees(math.atan(rise))
    with b.group(f'translate({foot} {ground}) rotate({-lean:.2f})'):
        b.path('M30-14Q14-54 70-66Q92-104 150-98Q190-122 240-104Q300-116 322-92Q342-50 324-14Z', STORM)
        b.rect(346, -78, 210, 36, SHEET, radius=16)
        b.rect(570, -86, 104, 12, INK, radius=6, opacity=.55)
    for x in (1022, 1094):
        b.curve([(x, y(x) - 74), (x + 32, y(x) - 80), (x + 52, y(x) - 88), (x + 58, y(x) - 98), (x + 50, y(x) - 103)], INK, 5)
    b.line(foot, ground, 1170, y(1170), RED, 7, cap='butt')
    b.text(850 + 30 * math.sin(math.radians(lean)), y(850) + 30, t('Pente 1/150 environ', 'Slope about 1/150'), 28, INK, weight=700, turn=-lean)
    b.text(1080, 350, t('Air froid', 'Cold air'), 30, PALE_BLUE, weight=700)
    b.text(50, 250, t('Air chaud', 'Warm air'), 30, '#ffc79b', 'start', 700)

    # Cold front: the surface rises behind its foot, to the left.
    foot, ground = 790, 688
    rise = exaggeration / 50
    y = lambda x: ground - rise * (foot - x)
    crest = foot - (ground - 416) / rise
    b.poly([(foot, ground), (crest, 416), (30, 416), (30, ground)], cold)
    b.rain(800, 930, 632, ground, 26, color=PALE_BLUE)
    cumulonimbus(b, 868, 628, 426, 300)
    b.cloud(330, 520, .55, CLOUD)
    b.cloud(210, 545, .42, CLOUD)
    b.line(foot, ground, crest + 8, 416 + 8 * rise, BLUE, 8, cap='butt')
    lean = math.degrees(math.atan(rise))
    away = polar(32, 180 + lean)
    b.text(590 + away[0], y(590) + away[1], t('Pente 1/50 environ', 'Slope about 1/50'), 28, INK, weight=700, turn=lean)
    b.text(50, 590, t('Air froid', 'Cold air'), 30, PALE_BLUE, 'start', 700)
    b.text(1080, 540, t('Air chaud', 'Warm air'), 30, '#ffc79b', weight=700)
    b.lines(1156, 660, t(('Pentes exagérées', '30 fois'), ('Slopes exaggerated', '30 times')), 24, MUTED, 'end', gap=1.1)

    for top, ground, name, color in ((130, 392, t('Front chaud', 'Warm front'), PINK), (416, 688, t('Front froid', 'Cold front'), PALE_BLUE)):
        b.rect(30, ground, 1140, 10, GROUND)
        b.text(50, top + 32, name, 34, color, 'start', 700)
        b.text(50, ground - 36, t('Déplacement', 'Movement'), 26, INK, 'start', 600)
        b.arrow(t(222, 196), ground - 36, t(312, 286), ground - 36, INK, 7, size=26)


@diagram('ATPL_010_111')
def pro_010_111(b, t):
    """One height of flight, three zeros: the sea, the aerodrome and the 1,013.2 hPa surface."""
    flight, field, standard, sea = 206, 440, 556, 640
    b.rect(30, sea, 800, 60, '#1d4f80')
    b.line(30, sea, 790, sea, BLUE, 5)
    b.curve([(x, standard + 7 * math.sin(x / 48)) for x in range(30, 800, 12)], AMBER, 5, dash='16 12')
    b.poly([(752, 700), (775, sea), (806, field), (1170, field), (1170, 700)], GROUND)
    b.rect(830, field - 8, 330, 12, '#c9d8e8')
    b.line(70, flight, 1130, flight, MUTED, 3, '4 10')
    b.side_aeroplane(650, flight, 1.2, gear=False)
    for x, end, color, setting, value in (
            (110, sea, CYAN, 'QNH', 'altitude'),
            (450, standard + 7 * math.sin(450 / 48), AMBER, t('1 013,2 hPa', '1,013.2 hPa'), t('niveau de vol', 'flight level')),
            (890, field - 9, GREEN, 'QFE', t('hauteur', 'height'))):
        b.arrow(x, flight, x, end - 2, color, 10, size=32)
        b.text(x + 24, 316, setting, 40, color, 'start', 700)
        b.text(x + 24, 362, value, 34, color, 'start', 600)
    b.text(740, standard - 32, t('surface 1 013,2 hPa', '1,013.2 hPa surface'), 27, AMBER, 'end', 600)
    b.text(50, sea + 32, t('niveau moyen de la mer', 'mean sea level'), 28, PALE_BLUE, 'start', 600)
    b.text(995, field + 38, t('aérodrome', 'aerodrome'), 30, INK, weight=600)


@diagram('ATPL_010_112')
def pro_010_112(b, t):
    """The same aeroplane is 312 ft or 300 ft high, depending on the end of the runway that serves as zero."""
    flight, high, low, start, end = 206, 500, 596, 640, 1120
    b.poly([(30, 700), (30, 664), (300, 650), (520, 618), (start, low), (end, high), (1170, high + 6), (1170, 700)], GROUND)
    b.line(start, low, end, high, '#c9d8e8', 14, cap='butt')
    for left, right, y, color in ((70, start, low, AMBER), (400, end, high, CYAN)):
        b.line(left, y, right, y, color, 3, '10 8')
        b.circle(right, y, 9, color, DARK, 2)
    b.line(60, flight, 480, flight, MUTED, 3, '4 10')
    b.side_aeroplane(265, flight - 6, 1.1)
    b.text(500, flight, 'altitude 650 ft', 32, INK, 'start', 700)
    for x, y, color, value, reference in (
            (100, low, AMBER, '312 ft', t('au-dessus du seuil', 'above the threshold')),
            (440, high, CYAN, '300 ft', t('au-dessus de l’aérodrome', 'above the aerodrome'))):
        b.arrow(x, flight, x, y - 2, color, 9, size=30)
        # The broken shaft tells that the heights are shortened.
        b.poly([(x - 16, 440), (x + 16, 428), (x + 16, 440), (x - 16, 452)], '#0d1c31')
        for cut in (440, 452):
            b.line(x - 16, cut, x + 16, cut - 12, color, 4)
        b.text(x + 24, 316, value, 40, color, 'start', 700)
        b.text(x + 24, 360, reference, 29, color, 'start', 600)
    b.text(start + 24, 648, t('seuil : 338 ft', 'threshold: 338 ft'), 30, AMBER, 'start', 700)
    b.text(1156, high - 38, t('aérodrome : 350 ft', 'aerodrome: 350 ft'), 30, CYAN, 'end', 700)
    b.text(1164, 150, t('Pente très exagérée', 'Slope greatly exaggerated'), 24, MUTED, 'end')


@diagram('ATPL_010_113')
def pro_010_113(b, t):
    """Time before the closest point, not distance, triggers the traffic advisory and then the resolution advisory."""
    closest, second, level, ruler = 600, 9, 246, 404
    x = lambda seconds: closest - second * seconds
    b.side_aeroplane(x(53), level, .7, gear=False)
    with b.group('translate(1200 0) scale(-1 1)'):
        b.side_aeroplane(x(53), level, .7, gear=False)
    for side in (-1, 1):
        nose = closest + side * 400
        b.line(nose - side * 76, level, closest + side * 16, level, MUTED, 4, '12 10')
        for reach in (18, 38, 58):
            b.curve([(nose + dx, level + dy) for dx, dy in (polar(reach, -side * 90 + a) for a in range(-36, 37, 9))], CYAN, 5)
        b.line(closest + side * t(120, 114), 168, nose - side * 44, level - 38, CYAN, 2.5)
    b.text(closest, 164, t('transpondeurs', 'transponders'), 30, CYAN, weight=700)
    b.circle(closest, level, 12, INK, DARK, 3)
    b.line(closest, level + 16, closest, ruler - 12, INK, 3, '5 8')
    b.text(closest + 20, 312, t('point le plus rapproché : 0 s', 'closest point: 0 s'), 30, INK, 'start', 700)
    advisories = (
        (500, 48, 20, AMBER, t('avis de trafic (TA)', 'traffic advisory (TA)'), t('20 à 48 s avant', '20 to 48 s before')),
        (620, 35, 15, RED, t('avis de résolution (RA)', 'resolution advisory (RA)'), t('15 à 35 s avant', '15 to 35 s before')))
    for row, first, last, color, _, _ in advisories:
        for limit in (first, last):
            b.line(x(limit), ruler, x(limit), row - 30, color, 3, '4 8')
    for row, first, last, color, name, value in advisories:
        b.rect(x(first), row - 30, (first - last) * second, 60, color, radius=6)
        if color == AMBER:
            b.circle(closest + 44, row, 28, color)
        else:
            b.rect(closest + 18, row - 26, 52, 52, color)
        b.lines(closest + 94, row, (name, value), 32, color, 'start', 700, 1.2)
    b.arrow(x(56), ruler, closest + 2, ruler, INK, 5, size=22)
    for seconds in range(0, 51, 10):
        b.line(x(seconds), ruler - 10, x(seconds), ruler + 10, INK, 4)
        if seconds:
            b.text(x(seconds), ruler - 32, f'{seconds} s', 26, INK, weight=600)


@diagram('ATPL_010_114')
def pro_010_114(b, t):
    """Three services; only control is divided again."""
    top, middle, bottom = 144, 306, 566
    services = ((30, 550, CYAN, t('Contrôle (ATC)', 'Control (ATC)')),
                (600, 316, AMBER, t('Information de vol (FIS)', 'Flight information (FIS)')),
                (936, 234, GREEN, t('Alerte', 'Alerting')))
    b.rect(200, top, 800, 78, PANEL, INK, 4, 14)
    b.text(600, top + 40, t('Services de la circulation aérienne (ATS)', 'Air traffic services (ATS)'), 34, INK, weight=700)
    b.line(600, top + 80, 600, 264, MUTED, 5)
    b.line(305, 264, 1053, 264, MUTED, 5)
    for left, width, color, name in services:
        x = left + width / 2
        b.line(x, 264, x, middle, MUTED, 5)
        b.rect(left, middle, width, 190, PANEL, color, 5, 14)
        words = name.rsplit(' ', 1) if color == AMBER else [name]
        b.lines(x, middle + (138 if len(words) == 1 else 134), words, 31, color, weight=700, gap=1.15)
    b.poly([(277, 416), (291, 360), (319, 360), (333, 416)], CYAN)
    b.poly([(259, 328), (351, 328), (337, 360), (273, 360)], INK)
    b.path('M712 326H804Q816 326 816 338V370Q816 382 804 382H756L734 404V382H712Q700 382 700 370V338Q700 326 712 326Z', AMBER)
    for y in (344, 363):
        b.line(718, y, 798, y, DARK, 5)
    b.path('M1012 396Q1025 386 1025 362Q1025 334 1053 332Q1081 334 1081 362Q1081 386 1094 396Z', GREEN)
    b.circle(1053, 405, 9, GREEN)
    b.line(1053, 332, 1053, 326, GREEN, 8)
    b.line(305, middle + 190, 305, 532, CYAN, 5)
    b.line(117, 532, 493, 532, CYAN, 5)
    for x, name in ((117, t('Régional', 'Area')), (305, t('Approche', 'Approach')), (493, t('Aérodrome', 'Aerodrome'))):
        b.line(x, 532, x, bottom, CYAN, 5)
        b.rect(x - 87, bottom, 174, 92, PANEL, CYAN, 4, 14)
        b.text(x, bottom + 47, name, 28, CYAN, weight=700)


def clock(b, x, y, radius, color):
    b.circle(x, y, radius, INK, color, radius * .16)
    b.line(x, y, x, y - radius * .6, DARK, radius * .12)
    b.line(x, y, x + radius * .42, y + radius * .2, DARK, radius * .12)


def calendar(b, x, y, color, label=''):
    """Calendar page centred on (x, y), 120 × 116, with a grid of days when there is no label."""
    b.rect(x - 60, y - 58, 120, 116, INK, DARK, 3, 10)
    b.rect(x - 60, y - 58, 120, 32, color, DARK, 3, 10)
    for side in (-30, 30):
        b.line(x + side, y - 68, x + side, y - 48, INK, 7)
    if label:
        b.text(x, y + 18, label, 42, DARK, weight=700)
    else:
        for i in range(12):
            b.rect(x - 45 + i % 4 * 25, y - 14 + i // 4 * 22, 15, 13, GREY)


@diagram('ATPL_010_115')
def pro_010_115(b, t):
    """The plan narrows from months to one day, and ends in a take-off slot."""
    axis = 560
    b.arrow(30, axis, 962, axis, MUTED, 14, size=44)
    for left, width, color, name, when in (
            (30, 370, CYAN, t('Stratégique', 'Strategic'), t('des mois avant', 'months before')),
            (416, 270, AMBER, t('Prétactique', 'Pre-tactical'), t('la veille', 'the day before')),
            (702, 226, GREEN, t('Tactique', 'Tactical'), t('le jour même', 'the day itself'))):
        x = left + width / 2
        b.rect(left, 160, width, 340, PANEL, color, 5, 16)
        b.text(x, 390, name, 36, color, weight=700)
        b.text(x, 444, when, 31, INK, weight=600)
        b.circle(x, axis, 15, color, DARK, 3)
        if color == CYAN:
            for shift in (-88, 0, 88):
                calendar(b, x + shift, 272, color)
        elif color == AMBER:
            calendar(b, x, 272, color, t('J−1', 'D−1'))
        else:
            clock(b, x, 270, 60, color)
    clock(b, 1070, 420, 38, INK)
    b.side_aeroplane(1066, 542, .82)
    b.rect(975, 578, 195, 10, GREY)
    b.lines(1072, 634, t(('Créneau', 'de décollage'), ('Take-off', 'slot')), 32, INK, weight=700, gap=1.2)
