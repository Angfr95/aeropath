"""Internal clock and authority gradient, then tropical storm, Hadley cells, monsoon and gridded forecasts."""
import math

from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, GREEN, GROUND, INK, MUTED, ORANGE, PANEL, RED, polar
from .clouds_airspace import cumulonimbus
from .radar_planning import airliner
from .weather_systems import billows, dense, normals
from .winds_automation import drop, thermometer

PALE_BLUE, YELLOW = '#a9ccff', '#ffe14d'
CLOUD, STORM, STEEL = '#c3d2e2', '#55687e', '#9db2c8'
SKY, SEA, SPACE = '#24548c', '#1d6f8f', '#0d1c3a'


def ribbon(points, width, head):
    """Outline of a broad arrow along a smooth line; head is the length of its point."""
    line = dense(points)
    while math.dist(line[-1], line[-2]) < head and math.dist(line[-2], points[-1]) < head:
        line.pop()
    line.pop()
    sides = normals(line)
    edge = lambda away: [(x + nx * away, y + ny * away) for (x, y), (nx, ny) in zip(line, sides)]
    (x, y), (nx, ny) = line[-1], sides[-1]
    return edge(width / 2) + [(x + nx * width, y + ny * width), points[-1], (x - nx * width, y - ny * width)] + edge(-width / 2)[::-1]


def sun(b, x, y, radius, color):
    b.circle(x, y, radius, color)
    for turn in range(0, 360, 45):
        (x1, y1), (x2, y2) = polar(1.35 * radius, turn), polar(1.8 * radius, turn)
        b.line(x + x1, y + y1, x + x2, y + y2, color, .2 * radius)


@diagram('ATPL_040_108')
def pro_040_108(b, t):
    """The ring is a gauge bent around the day: nearly empty before dawn, full in the late afternoon."""
    cx, cy, inner, full = 575, 416, 165, 95
    levels = [(-3, .74), (0, .5), (2, .24), (4, .1), (5, .08), (6, .16), (8, .5), (10, .78), (12, .8), (14, .6), (15.5, .78), (17, 1), (19, .94), (21, .74), (24, .5), (26, .24)]
    day = [(hour, level) for hour, level in dense(levels) if 0 <= hour <= 24]

    def at(hour, radius):
        dx, dy = polar(radius, 15 * hour)
        return cx + dx, cy + dy

    def slice_of(first, last, color, low=0):
        """Part of the gauge between two hours, filled up to the alertness; low = 1 gives the empty part."""
        kept = [(hour, level) for hour, level in day if first <= hour <= last]
        b.poly([at(hour, inner + full * (1 if low else level)) for hour, level in kept] + [at(hour, inner + full * level * low) for hour, level in kept[::-1]], color)

    slice_of(0, 24, '#1b3350', 1)
    slice_of(0, 24, STEEL)
    slice_of(2, 6, '#143c80', 1)
    slice_of(2, 6, BLUE)
    slice_of(13, 15, PALE_BLUE)
    slice_of(16, 18, ORANGE)
    b.circle(cx, cy, inner, '#10203a', INK, 4)
    b.circle(cx, cy, inner + full, 'none', MUTED, 2)
    for hour in range(24):
        b.line(*at(hour, inner), *at(hour, inner - (16 if hour % 6 == 0 else 8)), INK, 4 if hour % 6 == 0 else 2.5)
    for hour in (0, 6, 12, 18):
        b.text(*at(hour, inner - 36 - 16 * (hour % 12 == 6)), t(f'{hour} h', f'{hour:02}:00'), 24, INK, weight=700)

    # Head in profile, looking at the light, with the clock inside the skull
    with b.group(f'translate({cx - 6} {cy - 30}) scale(.98)'):
        b.path('M-34 74V40C-62 18-66-30-40-54C-14-78 34-74 48-44C54-32 53-20 54-10L68 12Q70 19 58 20L59 32Q60 37 54 39L56 46Q55 60 38 59L24 58V74Z', STEEL, DARK, 3)
        b.circle(-2, -16, 33, INK, DARK, 4)
        for turn in range(0, 360, 90):
            (x1, y1), (x2, y2) = polar(24, turn), polar(29, turn)
            b.line(x1 - 2, y1 - 16, x2 - 2, y2 - 16, DARK, 4)
        b.line(-2, -16, -2, -36, DARK, 5)
        b.line(-2, -16, 11, -8, DARK, 5)
    b.lines(cx, cy + 74, t(('Horloge', 'interne'), ('Internal', 'clock')), 28, INK, weight=700, gap=1.1)

    b.lines(900, 212, t(('Creux principal', '2 h à 6 h'), ('Main low', '02:00 to 06:00')), 32, PALE_BLUE, 'start', 700, 1.2)
    b.line(890, 232, *at(4, inner + full + 6), PALE_BLUE, 2.5)
    thermometer(b, 1140, 282, .12, BLUE)
    sun(b, 1070, 484, 30, YELLOW)
    b.poly(ribbon([(1004, 486), (880, 498), (760, 492), (642, 446)], 14, 36), YELLOW, DARK, 3)
    b.text(1160, 568, t('La lumière recale', 'Light resets'), 32, YELLOW, 'end', 700)
    b.curve([at(hour, inner + full + 24) for hour in (8.6, 9.2, 9.8, 10.4, 11)], CYAN, 7, 28)
    b.text(800, 662, t('Environ 24 heures', 'About 24 hours'), 32, CYAN, 'start', 700)
    b.lines(262, 478, t(('Vigilance', 'maximale', 'vers 17 h'), ('Peak', 'alertness', 'about 17:00')), 32, ORANGE, 'end', 700, 1.15)
    b.line(272, 478, *at(17, inner + full + 6), ORANGE, 2.5)
    b.lines(300, 640, t(('Creux léger', 'vers 14 h'), ('Mild dip', 'about 14:00')), 32, PALE_BLUE, 'end', 700, 1.15)
    b.line(312, 646, *at(14, inner + full * .6), PALE_BLUE, 2.5)


def pilot(b, x, floor, stripes):
    """Seated pilot seen from behind, 180 pixels high, with the stripes of the rank on both shoulders."""
    with b.group(f'translate({x} {floor})'):
        b.path('M-60-22V-74Q-60-104-30-109L-12-114H12L30-109Q60-104 60-74V-22Z', INK, DARK, 3)
        b.rect(-13, -126, 26, 20, '#d79a74')
        for side in (-1, 1):
            b.poly([(side * 25, -108), (side * 56, -98), (side * 58, -84), (side * 25, -92)], DARK)
            for i in range(stripes):
                b.line(side * (31 + 7 * i), -105 + 2 * i, side * (31 + 7 * i), -92 + 2 * i, AMBER, 3.4, cap='butt')
            b.circle(side * 27, -144, 7, '#d79a74', DARK, 2)
        b.circle(0, -147, 27, '#4a3020', DARK, 3)
        b.path('M-31-146A31 31 0 0 1 31-146', stroke=STEEL, width=6)
        for side in (-1, 1):
            b.rect(side * 29 - 7, -156, 14, 26, STEEL, DARK, 2, 6)
        b.rect(-40, -92, 80, 84, '#2f4a68', STEEL, 4, 14)
        b.rect(-26, -8, 52, 8, STEEL)


@diagram('ATPL_040_115')
def pro_040_115(b, t):
    """Same two seats three times; only the slope between them changes, and with it the way information travels."""
    width, floor, bottom = 372, 604, 700
    b.text(600, 154, t('Gradient d’autorité', 'Authority gradient'), 34, INK, weight=700)
    scenes = ((178, RED, '#6b2a3a', '#ff9aa6', t('Autocratique', 'Autocratic')),
              (42, GREEN, '#1f5a3e', GREEN, t('Synergique', 'Synergistic')),
              (0, ORANGE, '#6e452c', ORANGE, t('Laisser-faire', 'Laissez-faire')))
    frame = b.clip(f'<rect y="190" width="{width}" height="{bottom - 190}" rx="14"/>')
    for number, (rise, color, fill, words, name) in enumerate(scenes):
        with b.group(f'translate({30 + number * (width + 12)} 0)', frame):
            b.rect(0, 190, width, bottom - 190, '#17304d')
            high = floor - rise
            slope = [(-9, high), (154, high), (230, floor), (width + 9, floor)]
            b.poly(slope + [(width, bottom), (0, bottom)], fill)
            b.poly(slope, stroke=color, width=11, closed=False)
            pilot(b, 92, high, 4)
            pilot(b, 292, floor, 3)
            b.text(width / 2, 222, name, 34, words, weight=700)
            b.text(92, 662, t('Commandant', 'Captain'), 25, INK, weight=700)
            b.text(292, 662, t('Copilote', 'Co-pilot'), 25, INK, weight=700)
    b.arrow(30 + 160, 332, 30 + 256, 418, '#ff9aa6', 14, size=42)
    left = 30 + width + 12
    b.arrow(left + 136, 409, left + 246, 431, GREEN, 11, size=34)
    b.arrow(left + 246, 471, left + 136, 449, GREEN, 11, size=34)


@diagram('ATPL_050_118')
def pro_050_118(b, t):
    """One half is drawn, then mirrored: in along the sea, up in the wall, out at the top, down in the eye only."""
    axis, sea, base = 600, 636, 552
    b.rect(30, 130, 1140, sea - 130, SKY)
    glow = b.uid('sea')
    b.add(f'<defs><linearGradient id="{glow}" x2="0" y2="1"><stop stop-color="#c2683a"/><stop offset="1" stop-color="{SEA}"/></linearGradient></defs>')
    for side in (-1, 1):
        with b.group(f'translate({axis} 0) scale({side} 1)'):
            b.path('M104 172C240 158 440 172 560 208C440 214 330 226 232 262L100 262Z', INK, opacity=.8)
            for left, top in ((262, 372), (424, 424)):
                b.path(billows([(left, base), (left + 2, 500), (left + 10, (500 + top) / 2 + 6), (left + 34, top + 20), (left + 74, top), (left + 112, top + 26), (left + 118, (500 + top) / 2 + 10), (left + 112, 502), (left + 104, base)]), CLOUD)
                b.line(left + 4, base, left + 100, base, STORM, 7)
            b.path(f'M42 {base}C44 420 62 280 104 172L250 172C262 220 250 250 234 274A48 48 0 0 1 226 352A46 46 0 0 1 210 428A44 44 0 0 1 200 500A32 32 0 0 1 184 {base}Z', CLOUD)
            b.line(44, base, 184, base, STORM, 7)
            b.poly(ribbon([(236, 192), (330, 188), (430, 194), (548, 212)], 16, 40), CYAN, DARK, 2.5)
            b.poly(ribbon([(560, 596), (400, 596), (230, 596), (150, 578), (116, 510), (120, 400), (148, 290), (172, 236)], 38, 70), ORANGE, DARK, 2.5)
    b.rect(30, sea, 1140, 64, f'url(#{glow})')
    b.arrow(axis, 268, axis, 540, INK, 6, size=26)
    b.text(axis, 230, t('Œil', 'Eye'), 36, INK, weight=700)
    b.text(212, 596, t('Air chaud et humide', 'Warm moist air'), 28, DARK, weight=700)
    b.text(220, 312, t('Mur de l’œil', 'Eyewall'), 30, INK, weight=700)
    b.line(t(318, 286), 312, 352, 312, INK, 2.5)
    b.text(985, 330, t('Bandes spirales', 'Spiral bands'), 30, INK, weight=700)
    for x in (944, 1052):
        b.line(985 + (x - 985) * .5, 352, x, 376 + (x > 1000) * 60, INK, 2.5)
    b.text(1000, 152, t('Cirrus sortants', 'Cirrus outflow'), 30, CYAN, weight=700)
    b.text(axis, 672, t('Mer chaude', 'Warm sea'), 32, INK, weight=700)
    b.text(1156, 680, t('Hauteurs exagérées', 'Heights exaggerated'), 24, INK, 'end')


@diagram('ATPL_050_119')
def pro_050_119(b, t):
    """Two loops turning opposite ways share one ascent; the low inversion only covers the trade winds."""
    axis, sea, ceiling = 600, 628, 200
    drop_of = lambda dx: 26 * (dx / 570) ** 2   # curvature of the ocean, shared by every layer
    layer = lambda y: [(axis + dx, y + drop_of(dx)) for dx in range(-570, 571, 30)]
    frame = b.clip('<rect x="30" y="130" width="1140" height="570"/>')
    with b.group(clip=frame):
        b.rect(30, 130, 1140, 570, SPACE)
        b.poly(layer(ceiling) + [(1170, 700), (30, 700)], SKY)
        b.poly(layer(ceiling), stroke=AMBER, width=6, closed=False)
        for left in (axis - 172, axis + 62):
            b.path(billows([(left, 574), (left + 4, 520), (left + 12, 460), (left + 34, 412), (left + 76, 412), (left + 98, 460), (left + 106, 520), (left + 110, 574)]), STEEL)
        cumulonimbus(b, axis, 574, 214, 350)
        b.rain(axis - 104, axis + 104, 582, sea - 6, 26, 8, PALE_BLUE)
        for side in (-1, 1):
            with b.group(f'translate({axis} 0) scale({side} 1)'):
                b.poly(ribbon([(190, 252), (270, 252), (360, 256), (452, 276)], 20, 48), INK, DARK, 2)
                b.poly(ribbon([(500, 304), (516, 380), (518, 450), (510, 536)], 20, 48), PALE_BLUE, DARK, 2)
                b.poly(ribbon([(480, 603), (380, 596), (250, 590), (136, 588)], 20, 48), CYAN, DARK, 2)
                b.poly([(dx, 440 + .09 * (dx - 150) + drop_of(dx)) for dx in range(200, 461, 26)], stroke=AMBER, width=5, closed=False, dash='16 10')
                for dx in (244, 330, 416):
                    y = 500 + .09 * (dx - 150) + drop_of(dx)
                    b.path(f'M{dx - 32} {y}Q{dx - 40} {y - 20} {dx - 22} {y - 26}Q{dx} {y - 34} {dx + 22} {y - 26}Q{dx + 40} {y - 20} {dx + 32} {y}Z', CLOUD)
        b.poly(layer(sea) + [(1170, 700), (30, 700)], SEA)
    b.poly(ribbon([(axis, 560), (axis, 470), (axis, 380), (axis, 268)], 30, 66), ORANGE, DARK, 2.5)
    b.text(axis, 156, 'Tropopause', 30, AMBER, weight=700)
    for side, wind in ((-1, 'end'), (1, 'start')):
        b.lines(axis + side * 392, 326, t(('Air qui', 'descend'), ('Sinking', 'air')), 32, PALE_BLUE, weight=700, gap=1.15)
        b.text(axis + side * 330, 410, 'Inversion', 28, AMBER, weight=700)
        b.text(axis + side * 286, 550, t('Alizé', 'Trade wind'), 32, CYAN, weight=700)
    b.text(axis, 668, t('Zone de convergence', 'Convergence zone'), 32, INK, weight=700)
    b.text(56, 678, t('Sud', 'South'), 28, INK, 'start', 700)
    b.text(1144, 678, t('Nord', 'North'), 28, INK, 'end', 700)
    b.text(1156, 152, t('Hauteurs exagérées', 'Heights exaggerated'), 24, MUTED, 'end')


@diagram('ATPL_050_120')
def pro_050_120(b, t):
    """The same coast twice: full arrow, sun and rain inwards, then hollow arrow, cold land and clear sky outwards."""
    width, height, shore, ground = 1140, 280, 470, 216
    relief = [(shore, ground + 8), (540, 204), (600, 186), (660, 160), (706, 138), (736, 146), (790, 182), (850, 200), (940, 206), (width, 204)]
    frame = b.clip(f'<rect width="{width}" height="{height}" rx="14"/>')
    for top, summer in ((130, True), (420, False)):
        with b.group(f'translate(30 {top})', frame):
            b.rect(0, 0, width, height, '#2f6d9f' if summer else '#1c3d63')
            b.rect(0, ground, width, height - ground, SEA)
            if summer:
                b.rain(596, 728, 124, 190, 26, 8, PALE_BLUE)
                b.poly(relief + [(width, height), (shore - 30, height)], '#7a5a2e')
                cumulonimbus(b, 664, 118, 10, 176)
                sun(b, 1010, 54, 25, YELLOW)
                flow = [(40, 160), (220, 160), (400, 158), (540, 140)]
                b.poly(ribbon(flow, 46, 66), CYAN, DARK, 2.5)
                for x in (80, 130, 180, 230, 280, 330, 380, 430):
                    drop(b, x, 164, 8, BLUE)
            else:
                b.poly(relief + [(width, height), (shore - 30, height)], '#b9c6d3')
                for x in (210, 324, 438):
                    b.path(f'M{x - 34} 82Q{x - 44} 60 {x - 22} 56Q{x - 8} 30 {x + 12} 48Q{x + 40} 48 {x + 34} 82Z', CLOUD)
                flow = [(846, 168), (780, 136), (706, 98), (620, 126), (520, 158), (330, 164), (40, 164)]
                b.poly(ribbon(flow, 40, 62), '#1c3d63', AMBER, 6)
            b.text(24, 36, t('Été', 'Summer') if summer else t('Hiver', 'Winter'), 38, YELLOW if summer else INK, 'start', 700)
            thermometer(b, 1090, 130, .92 if summer else .1, RED if summer else BLUE)
            letter = t('D', 'L') if summer else t('A', 'H')
            b.text(930, 148, letter, 84, INK, weight=700)
            name = t('Dépression thermique', 'Thermal low') if summer else t('Anticyclone froid', 'Cold high')
            b.text(930, 246, name, 30, INK if summer else DARK, weight=700)
            b.text(250, 110 if summer else 116, t('Air humide', 'Moist air') if summer else t('Air sec', 'Dry air'), 32, CYAN if summer else AMBER, weight=700)
            b.text(220, 249, t('Océan', 'Ocean'), 28, INK, weight=700)


@diagram('ATPL_050_132')
def pro_050_132(b, t):
    """Values live on the nodes; the aircraft between two of them gets a mixture, and the display adds what was really met."""
    def at(east, north, up):
        """Oblique view of the grid: one step is 207 pixels along a parallel, 135 upwards."""
        return 100 + 207 * east + 66 * north, 634 - 135 * up - 56 * north

    faint, strong = '#4d6d92', '#7f9cbd'
    b.poly([at(0, 0, 1), at(2, 0, 1), at(2, 2, 1), at(0, 2, 1)], BLUE, opacity=.22)
    for north in (2, 1, 0):
        for up in range(3):
            b.line(*at(0, north, up), *at(2, north, up), strong if north == 0 else faint, 2.5)
        for east in range(3):
            b.line(*at(east, north, 0), *at(east, north, 2), strong if north == 0 else faint, 2.5)
    for east in range(3):
        for up in range(3):
            b.line(*at(east, 0, up), *at(east, 2, up), faint, 2.5)
    for north in (2, 1, 0):
        for east in range(3):
            for up in range(3):
                b.circle(*at(east, north, up), 6, INK)
    # Axes
    origin = at(0, 0, 0)
    b.arrow(72, origin[1], 72, 300, CYAN, 6, size=24)
    b.lines(36, 226, t(('Altitude', 'ou pression'), ('Height', 'or pressure')), 28, CYAN, 'start', 700, 1.15)
    b.arrow(origin[0], 658, at(2, 0, 0)[0], 658, CYAN, 6, size=24)
    b.text(307, 684, 'Longitude', 28, CYAN, weight=700)
    (x1, y1), (x2, y2) = at(2, 0, 0), at(2, 2, 0)
    b.arrow(x1 + 22, y1 + 6, x2 + 22, y2 + 6, CYAN, 6, size=24)
    b.text(612, 606, 'Latitude', 28, CYAN, 'start', 700)
    # Node under the magnifying glass
    node = at(1, 2, 2)
    b.poly([(node[0], node[1]), (340, 226), (620, 226)], INK, opacity=.2)
    b.rect(330, 134, 300, 96, PANEL, INK, 4, 48)
    b.arrow(368, 200, 432, 164, AMBER, 9, size=30)
    with b.group('translate(480 184) scale(.62)'):
        thermometer(b, 0, 0, .55, RED)
    drop(b, 562, 192, 20)
    b.circle(*node, 11, AMBER, INK, 3)
    # Route on the middle level
    route = [at(east, north, 1) for east, north in ((.12, -.35), (.28, .4), (.5, 1), (1.02, 1.5), (2.1, 1.8))]
    b.curve(route, GREEN, 6, 26)
    x, y = at(.5, 1, 1)
    for side in (-1, 1):
        b.arrow(x + side * 90, y, x + side * 42, y, AMBER, 7, size=22)
        b.circle(x + side * 103.5, y, 11, AMBER, INK, 3)
    b.line(x, y + 18, x, 540, AMBER, 3)
    airliner(b, x, y, .32, 14)
    b.tag(x + 30, 551, 'Interpolation', AMBER, 26)
    # Display
    left, top, w, h = 770, 236, 386, 372
    b.poly([(690, 404), (724, 404), (724, 388), (756, 416), (724, 444), (724, 428), (690, 428)], INK)
    b.rect(left - 14, top - 14, w + 28, h + 28, '#2a3b50', STEEL, 4, 22)
    with b.group(f'translate({left} {top})', b.clip(f'<rect width="{w}" height="{h}" rx="8"/>')):
        b.rect(0, 0, w, h, '#0b1220')
        b.poly([(0, h), (0, 330), (70, 322), (130, 296), (180, 318), (250, 330), (320, 312), (w, 326), (w, h)], GROUND)
        b.path('M96 26C170 8 300 10 346 38C376 70 362 118 310 134C220 148 120 142 74 112C50 80 60 42 96 26Z', ORANGE)
        b.lines(210, 76, t(('Turbulence', 'prévue'), ('Forecast', 'turbulence')), 32, DARK, weight=700, gap=1.12)
        b.line(0, 262, w, 262, GREEN, 5, '14 10')
        airliner(b, 62, 262, .36)
        b.circle(306, 146, 27, DARK, INK, 4)
        b.aeroplane(306, 146, .24, 90)
        b.text(268, 206, t('Compte rendu', 'Report'), 30, INK, weight=700)
