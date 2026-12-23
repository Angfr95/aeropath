"""Life of a depression, pressure systems, regional winds and airframe icing."""
import math

from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, GROUND, INK, MUTED, ORANGE, PURPLE, RED, polar, section, smooth

PALE_BLUE, PALE_ORANGE = '#a9ccff', '#ffd0a6'
COLD, WARM, SKY, NIGHT = '#24548c', '#9c5a2c', '#2f6d9f', '#0b1530'
CLOUD, STORM, ICE, WATER = '#c3d2e2', '#55687e', '#9fe6ff', '#8fd0ff'


def closed(points):
    """SVG path of a smooth outline through the points."""
    return f'M{points[0][0]:.1f} {points[0][1]:.1f}{smooth(points)}Z'


def billows(points):
    """SVG path of a cloud: rounded lumps from point to point, clockwise, closed by a straight base."""
    path = f'M{points[0][0]} {points[0][1]}'
    for start, end in zip(points, points[1:]):
        radius = .58 * math.dist(start, end)
        path += f'A{radius:.1f} {radius:.1f} 0 0 1 {end[0]} {end[1]}'
    return path + 'Z'


def dense(points, cuts=16):
    """Many points along the smooth curve that goes through a few of them."""
    padded = [points[0]] + points + [points[-1]]
    curve = [points[0]]
    for a, p, q, d in zip(padded, padded[1:], padded[2:], padded[3:]):
        for k in (i / cuts for i in range(1, cuts + 1)):
            curve.append(tuple(.5 * (2 * p[i] + (q[i] - a[i]) * k + (2 * a[i] - 5 * p[i] + 4 * q[i] - d[i]) * k * k + (3 * p[i] - a[i] - 3 * q[i] + d[i]) * k ** 3) for i in (0, 1)))
    return curve


def normals(curve):
    """Unit vectors on the left-hand side of the direction of travel, one per point."""
    result = []
    for (x1, y1), (x2, y2) in zip([curve[0]] + curve[:-1], curve[1:] + [curve[-1]]):
        length = math.hypot(x2 - x1, y2 - y1)
        result.append(((y2 - y1) / length, (x1 - x2) / length))
    return result


def front(b, curve, kind, count):
    """Front line with its symbols on the left-hand side of the travel; a stationary front puts its triangles on the other side."""
    reach, total = [0], 0
    for start, end in zip(curve, curve[1:]):
        total += math.dist(start, end)
        reach.append(total)
    sides = normals(curve)
    at = lambda length: min(range(len(curve)), key=lambda i: abs(reach[i] - length))
    colors = {'cold': (BLUE,), 'warm': (RED,), 'occlusion': (PURPLE,), 'stationary': (RED, BLUE)}[kind]
    for i in range(count):
        color = colors[i % len(colors)]
        first, last = at(i * total / count), at((i + 1) * total / count)
        b.poly(curve[first:last + 1], stroke=color, width=7, closed=False)
        middle = at((i + .5) * total / count)
        (x, y), (nx, ny) = curve[middle], sides[middle]
        triangle = kind == 'cold' or kind != 'warm' and i % 2
        if triangle and kind == 'stationary':
            nx, ny = -nx, -ny
        outline = ((-16, 0), (0, 25), (16, 0)) if triangle else [(-16 * math.cos(math.pi * k / 12), 16 * math.sin(math.pi * k / 12)) for k in range(13)]
        b.poly([(x + ny * u + nx * v, y - nx * u + ny * v) for u, v in outline], color, color, 2)


def cloud_band(b, curve, near, far):
    """Grey strip along a front, between two distances counted towards its left-hand side; it starts with a rounded end."""
    sides = normals(curve)
    edge = lambda away: [(x + nx * away * k, y + ny * away * k) for (x, y), (nx, ny), k in ((p, n, min(1, i / 14) ** .5) for i, (p, n) in enumerate(zip(curve, sides)))]
    b.poly(edge(near) + edge(far)[::-1], CLOUD, opacity=.62)


@diagram('ATPL_050_116')
def pro_050_116(b, t):
    """Four plan views: the warm air bulges northwards, forms a sector, then leaves the surface."""
    width, height = 550, 275
    corners = [(width, height), (0, height)]
    frame = b.clip(f'<rect width="{width}" height="{height}" rx="14"/>')
    # Every line starts at the centre, or in the west, so that its left-hand side is the side of the movement.
    stationary = dense([(0, 160), (140, 152), (280, 160), (420, 152), (550, 160)])
    wave_cold = dense([(275, 128), (215, 160), (130, 182), (0, 172)])
    wave_warm = dense([(275, 128), (345, 150), (440, 164), (550, 160)])
    cold = dense([(215, 98), (192, 150), (150, 212), (92, 285)])
    warm = dense([(215, 98), (300, 112), (410, 152), (560, 226)])
    occluded = dense([(214, 176), (196, 146), (216, 112), (268, 98), (324, 116), (366, 162)])
    late_cold = dense([(366, 162), (360, 206), (334, 246), (300, 285)])
    late_warm = dense([(366, 162), (430, 176), (490, 202), (560, 244)])
    scenes = (
        (30, 130, t('Front stationnaire', 'Stationary front'), None, stationary),
        (620, 130, t('Onde', 'Wave'), (275, 116), wave_cold[::-1] + wave_warm),
        (30, 425, t('Maturité', 'Maturity'), (215, 98), cold[::-1] + warm),
        (620, 425, 'Occlusion', (256, 156), late_cold[::-1] + late_warm))
    for number, (left, top, name, centre, limit) in enumerate(scenes, 1):
        with b.group(f'translate({left} {top})'):
            with b.group(clip=frame):
                b.rect(0, 0, width, height, COLD)
                b.poly(limit + corners[:1 if limit[0][1] > height else 2], WARM)
                if number == 1:
                    front(b, stationary, 'stationary', 8)
                    b.text(275, 100, t('Air froid', 'Cold air'), 30, PALE_BLUE, weight=700)
                    b.text(275, 222, t('Air chaud', 'Warm air'), 30, PALE_ORANGE, weight=700)
                elif number == 2:
                    front(b, wave_cold, 'cold', 4)
                    front(b, wave_warm, 'warm', 4)
                elif number == 3:
                    cloud_band(b, warm, 0, 84)
                    cloud_band(b, cold, -14, 14)
                    front(b, cold, 'cold', 4)
                    front(b, warm, 'warm', 5)
                    b.text(340, 212, t('Secteur chaud', 'Warm sector'), 32, PALE_ORANGE, weight=700)
                    b.text(432, 116, t('Nuages', 'Cloud'), 28, DARK, weight=700, turn=25)
                else:
                    cloud_band(b, occluded + late_warm[1:], 0, 56)
                    cloud_band(b, late_cold, -14, 14)
                    front(b, late_cold, 'cold', 3)
                    front(b, late_warm, 'warm', 4)
                    front(b, occluded, 'occlusion', 6)
                    b.lines(24, 212, t(('Dépression', 'qui se comble'), ('Filling', 'depression')), 28, INK, 'start', 700, 1.2)
            b.marker(34, 34, str(number), INK, r=20)
            b.text(66, 34, name, 32, PURPLE if number == 4 else INK, 'start', 700)
            if centre:
                b.circle(*centre, 27, DARK)
                b.text(*centre, t('D', 'L'), 42, INK, weight=700)
            else:
                b.arrow(516, 76, 516, 26, INK, 5, size=22)
                b.text(484, 50, 'N', 30, INK, weight=700)
    for x1, y1, x2, y2 in ((574, 267, 630, 267), (624, 396, 576, 434), (574, 562, 630, 562)):
        b.circle((x1 + x2) / 2, (y1 + y2) / 2, 38, DARK)
        b.arrow(x1, y1, x2, y2, INK, 9, size=28)


@diagram('ATPL_050_117')
def pro_050_117(b, t):
    """One loop: what gathers aloft sinks over the high, what leaves aloft is replaced by the ascent over the low."""
    ceiling, ground, aloft, surface, inversion = 182, 648, 268, 610, 500
    high, low, half = 320, 880, 185
    b.rect(30, 130, 1140, ceiling - 130, '#0d1c3a')
    b.rect(30, ceiling, 1140, ground - ceiling, '#1a3d6b')
    b.rect(high - half, ceiling, 2 * half, ground - ceiling, '#2f6fb5')
    b.rect(low - half, ceiling, 2 * half, ground - ceiling, WARM)
    b.line(30, ceiling, 1170, ceiling, AMBER, 6, cap='butt')
    b.text(50, 156, 'Tropopause', 28, AMBER, 'start', 700)
    b.rect(30, ground, 1140, 52, GROUND)
    b.text(50, ground + 27, t('Sol', 'Ground'), 28, INK, 'start', 700)
    b.text(1150, ground + 27, t('Hauteurs très exagérées', 'Heights greatly exaggerated'), 24, INK, 'end')

    b.path(billows([(low - 140, 525), (low - 150, 455), (low - 130, 385), (low - 60, 335), (low + 30, 325), (low + 105, 365), (low + 150, 430), (low + 145, 525)]), STORM)
    b.text(high, 222, 'Convergence', 32, INK, weight=700)
    b.text(low, 222, 'Divergence', 32, INK, weight=700)
    # The same current leaves the top of the low and enters the top of the high; the reverse happens at the surface.
    for start, end, y in ((40, high - 40, aloft), (low - 40, high + 40, aloft), (low + 40, 1160, aloft),
                          (high - 60, 40, surface), (high + 60, low - 60, surface), (1160, low + 60, surface)):
        b.arrow(start, y, end, y, INK, 9, size=30)
    b.arrow(high - 90, 306, high - 90, 482, PALE_BLUE, 34, size=74)
    b.text(high - 40, 390, 'Subsidence', 32, PALE_BLUE, 'start', 700)
    b.arrow(low - 90, 560, low - 90, 310, ORANGE, 34, size=74)
    b.text(low - 46, 440, t('Ascendance', 'Ascent'), 32, PALE_ORANGE, 'start', 700)
    b.line(high - half, inversion, high + half, inversion, AMBER, 5, '16 10')
    b.text(high, inversion + 30, 'Inversion', 30, AMBER, weight=700)
    for x, letter in ((high, t('A', 'H')), (low, t('D', 'L'))):
        b.text(x, surface - 14, letter, 78, INK, weight=700)


@diagram('ATPL_050_121')
def pro_050_121(b, t):
    """Both winds go down a slope: the foehn arrives warm and dry, the bora started so cold that it is still cold."""
    top, base, bottom = 130, 392, 408
    b.rect(30, top, 1140, bottom - top, SKY)
    b.path(billows([(215, 318), (228, 252), (290, 204), (372, 182), (456, 166), (540, 172), (606, 212), (628, 268), (560, 318)]), CLOUD)
    b.rain(238, 420, 322, base, 26, color=PALE_BLUE)
    b.poly([(30, bottom), (30, base), (225, 388), (330, 356), (430, 300), (505, 246), (560, 224), (612, 262), (680, 326), (745, 370), (820, base), (1170, base), (1170, bottom)], GROUND)
    b.curve([(60, 344), (170, 334), (290, 296), (400, 244), (480, 206)], INK, 12, 36)
    b.curve([(560, 196), (610, 220), (672, 282), (738, 336), (836, 366)], ORANGE, 16, 46)
    # Lee wave: trough over the foot of the slope, lens cloud on the crest, rotor turning under the crest.
    b.curve([(668, 206), (712, 236), (770, 280), (822, 278), (880, 232), (936, 212), (992, 232), (1060, 280), (1146, 296)], ORANGE, 5, 22)
    b.path('M838 222Q886 188 936 188Q986 188 1034 222Q986 234 936 234Q886 234 838 222Z', INK)
    b.swirl(936, 332, 40, 1.6, 120, True, INK, 7, 24)
    b.text(50, 164, 'Foehn', 38, ORANGE, 'start', 700)
    b.callout(648, 158, t('Mur de foehn', 'Foehn wall'), (594, 180), INK, 28, 'start', 700)
    b.text(936, 164, t('Lenticulaire', 'Lenticular'), 28, INK, weight=700)
    b.text(994, 332, 'Rotor', 28, INK, 'start', 700)

    top, sea, bottom = 424, 652, 700
    b.rect(30, top, 1140, bottom - top, SKY)
    b.poly([(330, sea), (420, 520), (478, 462), (520, 478), (560, 506), (660, sea)], '#6d7c5a')
    b.path('M30 498H440C520 498 560 508 620 560C680 610 730 622 800 622H1120Q1150 624 1150 652H30Z', '#143c80')
    b.rect(720, sea, 450, bottom - sea, '#1d6f8f')
    b.poly([(30, bottom), (30, 622), (300, 620), (390, 590), (450, 556), (490, 546), (530, 560), (600, 610), (680, 644), (760, 660), (800, bottom)], GROUND)
    b.curve([(400, 540), (490, 516), (560, 538), (630, 590), (712, 626)], PALE_BLUE, 13, 38)
    b.arrow(750, 637, 890, 637, PALE_BLUE, 13, size=36)
    b.arrow(930, 637, 1070, 637, PALE_BLUE, 13, size=36)
    b.text(50, 458, 'Bora', 38, PALE_BLUE, 'start', 700)
    b.text(50, 562, t('Air continental froid', 'Cold continental air'), 28, PALE_BLUE, 'start', 700)
    b.callout(488, 612, t('Col', 'Pass'), (488, 550), INK, 30, weight=700)
    b.text(985, 678, t('Adriatique', 'Adriatic'), 28, INK, weight=700)
    b.text(1156, 456, t('Hauteurs exagérées', 'Heights exaggerated'), 24, INK, 'end')


def crystal(b, x, y, radius, color):
    for angle in (0, 60, 120):
        dx, dy = polar(radius, angle)
        b.line(x - dx, y - dy, x + dx, y + dy, color, 3)


@diagram('ATPL_050_122')
def pro_050_122(b, t):
    """One temperature scale for every cloud: liquid water between 0 and -20 °C, crystals only above -40 °C."""
    ground = 650
    level = lambda celsius: 500 + 7.5 * celsius   # 0 °C at 10,000 ft and 2 °C per 1,000 ft
    b.rect(30, 130, 1140, ground - 130, '#1f4a78')
    water = b.uid('water')
    share = lambda celsius: (ground - level(celsius)) / (ground - 130)
    b.add(f'<defs><linearGradient id="{water}" gradientUnits="userSpaceOnUse" x1="0" y1="{ground}" x2="0" y2="130"><stop offset="{share(0):.3f}" stop-color="{CLOUD}"/><stop offset="{share(0):.3f}" stop-color="{BLUE}"/>'
          f'<stop offset="{share(-20):.3f}" stop-color="{BLUE}"/><stop offset="{share(-40):.3f}" stop-color="#eef5fc"/></linearGradient></defs>')
    for celsius in (-20, -40):
        b.line(130, level(celsius), 1170, level(celsius), MUTED, 3, '4 12')
    for celsius, color in ((0, CYAN), (-20, INK), (-40, INK)):
        b.text(120, level(celsius), f'{celsius} °C'.replace('-', '−'), 28, color, 'end', 700)

    # The lifted air is colder than its surroundings: the isotherm sags over the mountain, and the colours of the cloud with it.
    sag = 24
    with b.group(f'translate(0 {sag})'):
        b.path(closed([(166, 566), (170, 510), (208, 444), (262, 408), (318, 416), (362, 460), (386, 520), (384, 566)]), f'url(#{water})')
    b.curve([(130, 500), (150, 510), (176, 500 + sag), (276, 500 + sag), (376, 500 + sag), (404, 510), (430, 500)], CYAN, 5)
    b.poly([(130, ground), (178, 588), (214, 520), (244, 494), (272, 478), (300, 498), (334, 548), (372, 600), (420, ground)], GROUND)
    b.rect(452, 400, 290, 34, f'url(#{water})', radius=17)
    b.path('M790 592A34 34 0 0 1 772 532A46 46 0 0 1 774 446A46 46 0 0 1 790 362A46 46 0 0 1 816 280C826 238 806 210 760 194Q742 184 756 168Q776 150 860 150H1090Q1160 152 1166 170Q1160 188 1096 192C1000 194 905 198 898 280'
           'A46 46 0 0 1 950 358A46 46 0 0 1 972 442A46 46 0 0 1 976 530A34 34 0 0 1 958 592Z', f'url(#{water})')
    b.line(430, level(0), 1170, level(0), CYAN, 5)
    for i in range(13):
        crystal(b, 788 + i * 28, 162 + i % 2 * 16, 7, '#2c5f9e')

    for x, y in ((290, 290), (610, 262), (1090, 420)):
        b.side_aeroplane(x, y, .36, gear=False)
    b.text(276, 400, t('Nuage orographique', 'Orographic cloud'), 26, INK, weight=700)
    b.text(600, 372, t('Couche stratiforme', 'Stratiform layer'), 26, INK, weight=700)
    b.text(600, 526, t('Isotherme 0 °C', '0 °C isotherm'), 28, CYAN, weight=700)
    b.lines(873, 424, t(('Eau', 'surfondue'), ('Supercooled', 'water')), 27, DARK, weight=700, gap=1.15)
    b.text(1162, 228, t('Cristaux de glace', 'Ice crystals'), 26, INK, 'end', 700)

    b.rect(30, ground, 1140, 50, GROUND)
    b.side_aeroplane(560, 612, .86)
    with b.group('translate(560 612) scale(.86)'):
        b.path('M-34 12Q4 4 44 13Q10 22-34 12Z', CYAN, DARK, 1.5)
    b.callout(588, 678, t('Aile froide', 'Cold wing'), (588, 624), CYAN, 28, weight=700)
    b.text(1156, 677, t('Hauteurs exagérées', 'Heights exaggerated'), 24, INK, 'end')


@diagram('ATPL_050_123')
def pro_050_123(b, t):
    """The same nose four times: large drops run back, tiny ones freeze where they strike, vapour needs no drop."""
    width, height, chord = 560, 278, 860
    frame = b.clip(f'<rect width="{width}" height="{height}" rx="14"/>')
    steps = [i / 80 for i in range(-80, 81)]   # -1 = far aft on the lower surface, 0 = nose, 1 = far aft on the upper one
    names = (t('Glace claire', 'Clear ice'), t('Givre blanc', 'Rime ice'), t('Givre mixte', 'Mixed ice'), t('Gelée blanche', 'Hoar frost'))
    for number, name in enumerate(names, 1):
        with b.group(f'translate({30 + (number - 1) % 2 * 580} {130 + (number - 1) // 2 * 292})'):
            with b.group(clip=frame):
                b.rect(0, 0, width, height, NIGHT if number == 4 else '#24486e')
                place = b.aerofoil(205 + chord / 4, 167, chord, 0, '#8496aa', camber=.02)
                skin = [place(.45 * u * u, section(.45 * u * u, .02)[u > 0]) for u in steps]
                sides = normals(skin)

                def coat(thickness, first=-1, last=1, forward=0):
                    """Outline of a deposit: its thickness in pixels along the skin, grown outwards or straight into the wind."""
                    kept = [(p, n, thickness(u)) for u, p, n in zip(steps, skin, sides) if first <= u <= last]
                    grown = [(x + (nx * (1 - forward) - forward) * d, y + ny * (1 - forward) * d) for (x, y), (nx, ny), d in kept]
                    return grown + [p for p, _, _ in kept][::-1]

                rough = lambda u: 3 * math.sin(37 * u) + 2 * math.sin(83 * u + 1)
                fade = lambda u, end, over: min(1, max(0, end - abs(u)) / over) ** .5
                if number == 1:
                    b.poly(coat(lambda u: 15 * fade(u, .9, .25) + 28 * math.exp(-((abs(u) - .29) / .06) ** 2), -.9, .9), ICE, INK, 3, opacity=.62)
                elif number == 2:
                    b.poly(coat(lambda u: max(0, 62 * math.exp(-(u / .25) ** 4) + rough(u)) * fade(u, .4, .1), -.4, .4, forward=1), INK, INK, 2)
                    for x, y in ((156, 164), (168, 152), (170, 176), (182, 164), (184, 142), (186, 187), (196, 154), (197, 176)):
                        b.circle(x, y, 2.6, '#8496aa')
                elif number == 3:
                    b.poly(coat(lambda u: (24 + 3 * rough(u)) * fade(u, .8, .3), -.8, .8), ICE, INK, 3, opacity=.62)
                    for first, last in ((-.62, -.4), (-.17, .14), (.29, .44), (.55, .7)):
                        b.poly(coat(lambda u: (32 + 2 * rough(u)) * max(0, math.sin(math.pi * (u - first) / (last - first))) ** .4, first, last), INK, INK, 2)
                else:
                    wait = 0
                    for start, end, (nx, ny) in zip(skin[82:158], skin[83:159], sides[83:]):
                        length = math.dist(start, end)
                        while wait < length:
                            x, y = (p + (q - p) * wait / length for p, q in zip(start, end))
                            b.line(x, y, x + nx * 20, y + ny * 20, INK, 3)
                            wait += 11
                        wait -= length
                    for x, y in ((342, 40), (398, 64), (440, 28), (40, 220), (110, 240), (30, 90)):
                        b.circle(x, y, 3.5, INK)
                    b.path('M494 12A23 23 0 1 0 517 46A27 27 0 0 1 494 12Z', AMBER)
                    for curve in ([(158, 128), (188, 130), (212, 142)], [(158, 112), (206, 92), (246, 104)], [(150, 96), (240, 62), (326, 80)]):
                        b.curve(curve, PALE_BLUE, 4, 18, '4 8')
                    b.text(96, 122, t('Vapeur', 'Vapour'), 28, PALE_BLUE, weight=700)
            if number < 4:
                b.arrow(24, 69, 132, 69, AMBER, 8, size=26)
                # Same cloud volume, but each deposit has its own range of drop sizes.
                sizes, step, right = (((11,), 46, 176), ((3,), 21, 140), ((11, 3, 6, 4, 9), 34, 160))[number - 1]
                for row in range(int(120 / step) + 1):
                    for column in range(int((right - 34 - row % 2 * step / 2) / step) + 1):
                        b.circle(34 + column * step + row % 2 * step / 2, 114 + row * step, sizes[(2 * row + column) % len(sizes)], WATER)
            if number == 1:
                b.text(146, 69, t('Vent relatif', 'Relative airflow'), 28, AMBER, 'start', 700)
                b.text(20, 257, t('Gouttes surfondues', 'Supercooled drops'), 27, WATER, 'start', 700)
            b.marker(34, 34, str(number), INK, r=20)
            b.text(66, 34, name, 32, INK, 'start', 700)
