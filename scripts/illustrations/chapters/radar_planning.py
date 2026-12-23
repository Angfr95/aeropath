"""Radar, satellite navigation and IFR flight planning: beams, replies, spheres, routes, minimum altitudes and the log."""
import math

from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, EDGE, GREEN, GREY, GROUND, INK, MUTED, ORANGE, PANEL, PURPLE, RED, polar

METAL, PINK, ICE = '#9db2c8', '#ffb3bc', '#cfe6ff'


def airliner(b, x, y, scale=1, turn=0):
    """Jet seen from the side, nose to the right, about 240 × 80 at scale 1. Positive turn = nose up."""
    with b.group(f'translate({x:.1f} {y:.1f}) rotate({-turn:.1f}) scale({scale})'):
        b.path('M-84-10L-122-58H-100L-52-14Z', METAL, DARK, 1.5)
        b.path('M-120-6C-96-16-80-16-60-16H78C98-16 116-6 120 2C116 12 98 16 78 16H-40C-70 16-100 6-120-6Z', INK)
        b.path('M88-10H99L108-3H90Z', '#2b4a6b')
        for window in range(-56, 76, 12):
            b.rect(window, -7, 6, 6, '#2b4a6b', radius=2)
        b.rect(4, 17, 38, 16, METAL, DARK, 1.5, 7)
        b.path('M34 6L-34 30H-50L-8 6Z', METAL, DARK, 1.5)
        b.path('M-88-4L-122 6H-132L-112-6Z', METAL, DARK, 1.5)


def satellite(b, x, y, scale=1, turn=0):
    """Satellite with two solar panels and an antenna below it, about 150 × 60 at scale 1."""
    with b.group(f'translate({x:.1f} {y:.1f}) rotate({turn:.1f}) scale({scale})'):
        b.line(-34, 0, 34, 0, METAL, 5)
        for left in (-76, 30):
            b.rect(left, -17, 46, 34, '#2d62ad', INK, 2.5, 2)
            b.line(left + 23, -17, left + 23, 17, INK, 2)
            b.line(left, 0, left + 46, 0, INK, 2)
        b.rect(-16, -20, 32, 38, INK, DARK, 1.5, 4)
        b.path('M-11 28Q0 14 11 28Z', CYAN)


@diagram('ATPL_062_109')
def pro_062_109(b, t):
    """Section to scale, heights stretched: only the slice of the storm inside the beam is lit."""
    nose, level, mile, thousand, ground = 180, 262, 14, 11.76, 650
    tilt, half = -4.5, 2

    def edge(degrees, miles):
        """Point of a ray from the nose: one degree is 100 ft per NM."""
        return nose + miles * mile, level - degrees * miles * thousand / 10

    altitude = lambda feet: ground - feet / 1000 * thousand
    far = 990 / mile
    landing = 33 / (half - tilt) * 10
    beam = [(nose, level), edge(tilt + half, far), (nose + far * mile, ground), edge(tilt - half, landing)]
    storm = 'M640 622C606 600 616 560 636 548C604 520 612 470 640 456C612 424 620 384 644 372C618 340 624 296 646 278C636 244 610 216 552 196C548 172 620 158 700 156C790 152 890 158 918 178C900 210 836 220 806 244C828 274 830 312 808 336C832 362 830 408 806 432C832 470 826 516 802 540C822 570 812 606 786 622Z'
    body, slice_ = b.clip(f'<path d="{storm}"/>'), b.clip('<path d="M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in beam) + 'Z"/>')

    b.rect(30, ground, 1140, 50, GROUND)
    b.poly(beam, CYAN, opacity=.2)
    b.path(storm, '#3a4d63')
    with b.group(clip=slice_):
        with b.group(clip=body):
            b.path(storm, ICE)
            for spread, colour in ((108, GREEN), (72, '#ffe14d'), (38, RED)):
                b.add(f'<ellipse cx="716" cy="{altitude(9000):.0f}" rx="{spread}" ry="{spread * 1.35:.0f}" fill="{colour}"/>')
    b.path(storm, stroke=METAL, width=3)
    b.line(*edge(tilt + half, 0), *edge(tilt + half, far), CYAN, 4)
    b.line(*edge(tilt - half, 0), *edge(tilt - half, landing), CYAN, 4)
    for i in range(23):
        x = nose + landing * mile + 8 + i * 12
        b.circle(x, ground + 5 + 9 * (i % 3), 5, GREEN if i % 2 else '#ffe14d')

    b.line(nose, level, 640, level, INK, 3, '14 9')
    b.line(nose, level, *edge(tilt, 27), INK, 3, '4 9')
    slope = math.degrees(math.atan2(edge(tilt, 1)[1] - level, mile))
    b.curve([(nose + dx, level + dy) for dx, dy in (polar(320, 90 + slope * i / 8) for i in range(9))], AMBER, 6, 20)
    b.line(60, altitude(15000), 1160, altitude(15000), BLUE, 4, '16 10')
    airliner(b, 110, level - 1, .58)

    b.text(520, 236, 'Horizon', 28, INK, weight=600)
    b.text(518, 296, 'Tilt', 32, AMBER, 'start', 700)
    b.callout(60, 380, t('Faisceau : 3 à 5°', 'Beam: 3 to 5°'), edge(tilt - 1, 10.5), CYAN, 30, 'start', 700)
    b.text(60, 450, t('Niveau de congélation', 'Freezing level'), 28, '#8fb9ff', 'start', 600)
    b.lines(60, 554, t(('Eau et grêle mouillée :', 'écho fort'), ('Water and wet hail:', 'strong echo')), 30, PINK, 'start', 700, 1.25)
    b.line(t(396, 350), 536, 690, 520, PINK, 2.5)
    b.circle(690, 520, 5, PINK)
    b.lines(872, 290, t(('Cristaux de glace :', 'écho faible'), ('Ice crystals:', 'weak echo')), 30, ICE, 'start', 700, 1.25)
    b.line(862, 300, 790, 404, ICE, 2.5)
    b.circle(790, 404, 5, DARK)
    b.text(60, 676, t('Hauteurs agrandies', 'Heights enlarged'), 24, INK, 'start')
    b.text(1010, 612, t('Échos de sol', 'Ground returns'), 30, GREEN, weight=700)


@diagram('ATPL_062_110')
def pro_062_110(b, t):
    """Same scene twice: a weak echo above, a full reply on another frequency below."""
    for top, name in ((134, t('Radar primaire : écho', 'Primary radar: echo')), (424, t('Radar secondaire : réponse', 'Secondary radar: reply'))):
        b.rect(30, top, 1140, 274, PANEL, EDGE, 2, 16)
        b.text(56, top + 36, name, 32, INK, 'start', 700)
        b.rect(30, top + 254, 1140, 20, GROUND, radius=10)
        b.line(858, top + 20, 858, top + 238, EDGE, 3)
        b.poly([(104, top + 254), (124, top + 176), (136, top + 176), (156, top + 254)], METAL)
        airliner(b, 700, top + 84, .9)

    # Lane of the exchange: distance along the path, then shift to its right.
    ends = (178, 146), (572, 88)
    angle = math.atan2(ends[1][1] - ends[0][1], ends[1][0] - ends[0][0])
    length = math.dist(*ends)
    lane = lambda top, along, side: (178 + along * math.cos(angle) - side * math.sin(angle), top + 146 + along * math.sin(angle) + side * math.cos(angle))

    b.path('M116 254Q176 282 164 334Q136 318 116 254Z', INK, DARK, 2)
    b.line(140, 298, 178, 276, INK, 5)
    b.arrow(*lane(134, 6, 0), *lane(134, length, 0), CYAN, 11, size=34)
    b.arrow(*lane(134, length, 38), *lane(134, 6, 38), MUTED, 3, size=16)
    b.rect(76, 566, 108, 34, INK, DARK, 2, 5)
    for post in range(88, 180, 14):
        b.line(post, 570, post, 596, GREY, 3)
    b.arrow(*lane(424, 24, 0), *lane(424, length, 0), CYAN, 11, size=34)
    b.poly([(752, 522), (772, 522), (762, 542)], ORANGE)
    b.arrow(746, 550, 214, 614, ORANGE, 11, size=34)

    b.text(1014, 170, t('Le contrôleur sait', 'The controller knows'), 28, MUTED, weight=600)
    b.circle(1014, 248, 46, '#0b1016', METAL, 3)
    b.line(1014, 248, 1040, 212, GREEN, 3)
    b.circle(1034, 220, 7, INK)
    b.lines(1014, 332, t(('Relèvement', 'et distance'), ('Bearing', 'and distance')), 30, INK, weight=700, gap=1.2)
    b.rect(886, 448, 256, 132, '#0b1016', METAL, 3, 8)
    b.rect(904, 505, 16, 16, 'none', GREEN, 4)
    b.line(922, 508, 950, 488, GREEN, 3)
    b.lines(960, 514, ('2614', 'FL 240', 'NOVA 12'), 32, GREEN, 'start', 700, 1.15)
    b.lines(1014, 622, t(('Code, altitude,', 'identité'), ('Code, altitude,', 'identity')), 30, INK, weight=700, gap=1.2)
    b.text(369, 508, t('Interrogation 1 030 MHz', 'Interrogation 1,030 MHz'), 28, CYAN, weight=700, turn=math.degrees(angle))
    b.text(440, 634, t('Réponse 1 090 MHz', 'Reply 1,090 MHz'), 28, ORANGE, weight=700)
    b.callout(738, 626, t('Transpondeur', 'Transponder'), (762, 540), ORANGE, 28)


@diagram('ATPL_062_111')
def pro_062_111(b, t):
    """Every arrow shows who sends what; none leaves the aeroplane."""
    ground = lambda x: 3240 - math.sqrt(2650 ** 2 - (x - 600) ** 2)
    orbit = lambda x: 2410 - math.sqrt(2200 ** 2 - (x - 520) ** 2)
    b.curve([(x, orbit(x)) for x in range(40, 1171, 30)], MUTED, 3, dash='4 12')
    b.terrain([(x, ground(x)) for x in range(30, 1171, 30)], '#2c4034')
    b.curve([(x, ground(x)) for x in range(30, 1171, 30)], GREEN, 3)
    spots = [(x, orbit(x)) for x in (330, 520, 710)]
    plane = 940, 474

    # Coded signal: rays with wave fronts, to the aeroplane and to the monitoring station.
    for i, (x, y) in enumerate(spots):
        far, way = math.dist((x, y), plane), math.atan2(plane[1] - 34 - y, plane[0] - x)
        b.arrow(x + 44 * math.cos(way), y + 44 * math.sin(way), x + (far - 40) * math.cos(way), y + (far - 40) * math.sin(way), CYAN, 5, size=22)
        for reach in (70, 92, 114):
            b.curve([(x + reach * math.cos(way + s / 20), y + reach * math.sin(way + s / 20)) for s in range(-5, 6)], CYAN, 4)
    listener = 100, ground(100) - 78
    way = math.atan2(listener[1] - spots[0][1], listener[0] - spots[0][0])
    b.arrow(spots[0][0] + 44 * math.cos(way), spots[0][1] + 44 * math.sin(way), listener[0] + 14, listener[1] - 14, CYAN, 4, size=20)

    x = 100
    b.line(x, ground(x), x, ground(x) - 66, INK, 6)
    b.path(f'M{x - 18} {ground(x) - 66}Q{x} {ground(x) - 100} {x + 18} {ground(x) - 66}Z', INK)
    x = 222
    b.rect(x - 44, ground(x) - 52, 88, 56, METAL, INK, 2.5, 3)
    for i in range(3):
        b.rect(x - 34 + 26 * i, ground(x) - 38, 16, 18, '#2b4a6b')
    x = 384
    b.poly([(x - 22, ground(x) + 3), (x + 22, ground(x) + 3), (x, ground(x) - 48)], METAL)
    b.path(f'M{x - 62} {ground(x) - 96}Q{x - 4} {ground(x) - 14} {x + 54} {ground(x) - 84}Z', INK, DARK, 2)
    b.arrow(x - 6, ground(x) - 104, 336, spots[0][1] + 44, AMBER, 11, size=34)
    for a, z in ((124, 170), (274, 336)):
        b.arrow(a, ground(a) - 22, z, ground(z) - 22, AMBER, 5, size=16)

    for x, y in spots:
        satellite(b, x, y, .85, math.degrees(math.atan2(orbit(x + 1) - orbit(x - 1), 2)))
    airliner(b, *plane, .9)
    b.path(f'M{plane[0] - 14} {plane[1] - 14}Q{plane[0]} {plane[1] - 34} {plane[0] + 14} {plane[1] - 14}Z', PURPLE)
    b.measure(1130, ground(1130) - 4, 1130, orbit(1130) + 4, '', INK)

    b.text(520, 152, t('Segment spatial', 'Space segment'), 34, INK, weight=700)
    b.text(230, 668, t('Segment de contrôle', 'Control segment'), 34, INK, weight=700)
    b.text(940, 668, t('Segment utilisateur', 'User segment'), 34, INK, weight=700)
    b.text(1112, 342, t('Environ 20 200 km', 'About 20,200 km'), 28, INK, 'end', 600)
    b.text(600, 676, t('Pas à l’échelle', 'Not to scale'), 24, MUTED)
    b.lines(400, 414, t(('Nouvelles', 'données'), ('New', 'data')), 30, AMBER, 'start', 700, 1.2)
    b.text(690, 414, t('Signal codé', 'Coded signal'), 30, CYAN, weight=700)
    b.text(940, 544, t('Récepteur passif', 'Passive receiver'), 30, PURPLE, weight=700)


@diagram('ATPL_062_112')
def pro_062_112(b, t):
    """True 3D caps: a slow quartz clock stops the four spheres short of the aeroplane by the same length."""
    reach, tilt, colours = 238, math.radians(20), (CYAN, AMBER, PURPLE, GREEN)
    unit = lambda azimuth, height: (math.cos(height) * math.sin(azimuth), math.cos(height) * math.cos(azimuth), math.sin(height))
    ways = [unit(math.radians(a), math.radians(h)) for a, h in ((240, 15), (330, 35), (0, 90), (100, 15))]

    def clock(x, y, r, minutes, colour):
        b.circle(x, y, r, '#0b1016', colour, 5)
        for tick in range(0, 360, 90):
            (x1, y1), (x2, y2) = polar(r - 5, tick), polar(r - 11, tick)
            b.line(x + x1, y + y1, x + x2, y + y2, INK, 3)
        dx, dy = polar(r - 12, 6 * minutes)
        b.line(x, y, x + dx, y + dy, INK, 5)
        b.circle(x, y, 4, INK)

    for left, gap, name in ((30, 68, t('Avant correction', 'Before correction')), (610, 0, t('Après correction', 'After correction'))):
        x, y = left + 280, 504
        see = lambda p: (x + p[0], y - p[2] * math.cos(tilt) - p[1] * math.sin(tilt))
        b.rect(left, 134, 560, 566, PANEL, EDGE, 2, 16)
        b.text(left + 280, 170, name, 34, INK, weight=700)
        for way, colour in zip(ways, colours):
            sat = [reach * c for c in way]
            side = (way[1], -way[0], 0)
            side = [c / math.hypot(*side) for c in side] if way[2] < .99 else (1, 0, 0)
            up = (side[1] * way[2], -side[0] * way[2], side[0] * way[1] - side[1] * way[0])

            def cap(off, turn):
                """Point of the sphere centred on the satellite, at an angle from the ray to the aeroplane."""
                a, s = math.radians(off), math.radians(turn)
                return see([q + (reach - gap) * (-math.cos(a) * w + math.sin(a) * (math.cos(s) * u + math.sin(s) * v)) for q, w, u, v in zip(sat, way, side, up)])

            b.line(*see(sat), *cap(0, 0), colour, 4, '3 9')
            b.poly([cap(16, 10 * i) for i in range(36)], colour, colour, 4, opacity=.25)
            b.poly([cap(16, 10 * i) for i in range(36)], stroke=colour, width=4)
            for turn in (0, 90):
                b.curve([cap(16 - 2 * i, turn) for i in range(17)], colour, 2.5)
        for way in ways:
            satellite(b, *see([reach * c for c in way]), .5)
        airliner(b, x, y, .36)
        b.circle(x, y, 9, INK, DARK, 3)
        clock(x + 78, 262, 28, 0, INK)
        clock(left + 70, 636, 40, 52 if gap else 0, PINK if gap else INK)
        b.text(left + 128, 616, t('Horloge à quartz', 'Quartz clock'), 28, INK, 'start', 700)
        b.text(left + 128, 658, t('Écart d’horloge Δt', 'Clock offset Δt') if gap else t('Δt corrigé', 'Δt corrected'), 28, PINK if gap else INK, 'start', 700)
        b.lines(x + 118, 262, t(('Horloge', 'atomique'), ('Atomic', 'clock')), 26, INK, 'start', 600, 1.15)
    b.callout(160, 560, t('Pseudo-distances', 'Pseudo-ranges'), (190, 498), CYAN, 28, weight=700)


@diagram('ATPL_033_104')
def pro_033_104(b, t):
    """One enlarged segment drawn along its own course, 080 degrees, with every inscription explained."""
    x, y, slope = 190, 512, math.tan(math.radians(10))
    route = lambda place: y - (place - x) * slope
    last, middle, top = 1000, 595, 348
    b.line(x, y, last, route(last), INK, 7)
    b.poly([(x + dx, y + dy) for dx, dy in (polar(32, 60 * i + 30) for i in range(6))], '#2d62ad', INK, 4)
    b.circle(x, y, 6, INK)
    b.poly([(last + dx, route(last) + dy) for dx, dy in (polar(30, 120 * i) for i in range(3))], INK)
    b.text(last + 36, route(last) + 2, 'DELTA', 32, INK, 'start', 700)

    b.line(x, 342, x, y - 32, BLUE, 3)
    b.rect(52, 250, 276, 92, '#0b1016', BLUE, 4, 8)
    b.text(x, 278, t('ABC 114,80', 'ABC 114.80'), 34, INK, weight=700)
    place = 84
    for letter in ('.-', '-...', '-.-.'):
        for sign in letter:
            size = 7 if sign == '.' else 20
            b.rect(place, 314, size, 8, INK, radius=3)
            place += size + 7
        place += 13

    b.rect(middle - 92, top, 184, 168, '#0b1016', INK, 4, 8)
    rows = [top + 26 + 39 * i for i in range(4)]
    for row, value, colour in zip(rows, ('N 25', 'FL 245', 'FL 105', '52 NM'), (CYAN, PINK, GREEN, PURPLE)):
        b.text(middle, row, value, 32, colour, weight=700)
    b.line(middle - 54, rows[1] - 18, middle + 54, rows[1] - 18, PINK, 3)
    b.line(middle - 54, rows[2] + 18, middle + 54, rows[2] + 18, GREEN, 3)
    b.text(322, route(322) + 32, '080°', 36, AMBER, weight=700, turn=-10)
    b.text(880, route(880) + 32, '260°', 36, AMBER, weight=700, turn=-10)

    b.callout(248, 186, t('Fréquence et indicatif Morse', 'Frequency and Morse identifier'), (190, 250), '#8fb9ff', 28)
    b.callout(middle, 252, t('Indicatif de route', 'Route designator'), (middle, top), CYAN, 28)
    b.callout(790, 296, t('Niveau maximal', 'Maximum level'), (middle + 68, rows[1]), PINK, 28)
    b.callout(last, 222, t('obligatoire', 'report'), (last, route(last) - 32), INK, 28)
    b.text(last, 186, t('Compte rendu', 'Compulsory'), 28, INK, weight=600)
    b.callout(180, 622, t('Route magnétique', 'Magnetic course'), (312, route(322) + 54), AMBER, 28)
    b.text(180, 658, t('au départ d’ABC', 'leaving ABC'), 28, AMBER, weight=600)
    b.callout(478, 594, t('Niveau minimal', 'Minimum level'), (middle - 68, rows[2]), GREEN, 28)
    b.callout(660, 662, t('Distance du tronçon', 'Segment distance'), (640, top + 168), PURPLE, 28)
    b.callout(950, 536, t('Route au retour', 'Return course'), (886, route(880) + 54), AMBER, 28)


@diagram('ATPL_033_105')
def pro_033_105(b, t):
    """Section above, plan below on the same horizontal scale: 4 pixels per NM."""
    height = lambda feet: 442 - feet * .023
    start, turn, field, axis, mile = 110, 560, 1040, 584, 4
    b.poly([(30, 446)] + [(x, height(feet)) for x, feet in (
        (30, 500), (110, 600), (170, 1200), (215, 1900), (260, 1100), (340, 700), (460, 900), (560, 1500), (620, 2700), (690, 4300), (750, 5300),
        (800, 6000), (850, 5200), (900, 3900), (940, 3000), (985, 1700), (1015, 900), (1170, 900))] + [(1170, 446)], GROUND)
    b.rect(30, 458, 1140, 242, PANEL, EDGE, 2, 14)
    b.line(turn, height(1500), turn, axis, MUTED, 2.5, '3 9')

    b.line(60, height(13000), field, height(13000), PINK, 5)
    b.line(start, height(4500), turn, height(4500), GREEN, 6)
    b.line(turn, height(9500), field, height(9500), GREEN, 6)
    b.line(start, height(3000), turn, height(3000), AMBER, 5, '14 10')
    b.line(turn, height(8000), field, height(8000), AMBER, 5, '14 10')
    b.line(field - 25 * mile, height(4000), field + 25 * mile, height(4000), CYAN, 6)
    b.poly([(60, height(6500)), (470, height(6500)), (turn, height(8000)), (716, height(10600)), (960, height(10600))], stroke=INK, width=3, closed=False, dash='3 7')
    airliner(b, 850, height(10600) - 2, .5)
    b.arrow(turn, height(4500) - 3, turn, height(7500), PURPLE, 7, size=22)
    b.line(turn - 24, height(7500), turn + 24, height(7500), PURPLE, 7)
    b.rect(field - 45, height(900) - 5, 90, 8, INK)

    # Plan view: true widths of the corridor and of the sector.
    b.rect(start - 10 * mile, axis - 10 * mile, field - start + 20 * mile, 20 * mile, b.hatch('#6b5a35', 5, 16), ORANGE, 3, 10 * mile)
    b.circle(field, axis, 25 * mile, stroke=CYAN, width=5)
    b.line(start, axis, field, axis, INK, 5)
    for x in (start, field):
        b.poly([(x + dx, axis + dy) for dx, dy in (polar(16, 60 * i + 30) for i in range(6))], '#2d62ad', INK, 3)
    b.poly([(turn + dx, axis + dy) for dx, dy in (polar(18, 120 * i) for i in range(3))], INK, DARK, 2)
    for side in (-1, 1):
        b.arrow(210, axis + 4 * side, 210, axis + 10 * mile * side, ORANGE, 5, size=16)
    b.arrow(field, axis, field + 71, axis + 71, CYAN, 5, size=20)

    b.text(60, height(13000) + 26, t('MAA : maximum', 'MAA: maximum'), 28, PINK, 'start', 700)
    b.text(118, height(4500) - 22, t('MEA : obstacles + réception', 'MEA: obstacles + reception'), 27, GREEN, 'start', 700)
    b.text(306, height(3000) + 22, t('MOCA : obstacles', 'MOCA: obstacles'), 28, AMBER, 'start', 700)
    b.text(530, height(7500) - 32, t('MCA : au passage', 'MCA: when crossing'), 28, PURPLE, 'end', 700)
    b.lines(field + 6, height(4000) - 40, t(('MSA : obstacle', '+ 1 000 ft'), ('MSA: obstacle', '+ 1,000 ft')), 27, CYAN, weight=700, gap=1.2)
    b.text(turn + 14, axis - 62, 'DELTA', 26, INK, 'start', 700)
    b.text(380, 668, t('MORA : 10 NM de chaque côté', 'MORA: 10 NM either side'), 28, ORANGE, weight=700)
    b.text(50, 484, t('Vue de dessus', 'From above'), 24, MUTED, 'start')
    b.text(930, 668, t('MSA : 25 NM', 'MSA: 25 NM'), 28, CYAN, 'end', 700)


@diagram('ATPL_033_106')
def pro_033_106(b, t):
    """One flight path in four colours; each chart hands over to the next at a named point."""
    ground, bar = 520, 560
    delta, alpha, iaf, lowest = (350, 300), (640, 232), (870, 392), (1070, 484)
    b.rect(30, ground, 1140, 10, GROUND)
    for x in (44, 1092):
        b.rect(x, ground - 4, 76, 10, INK)
    phases = (
        (50, 350, CYAN, 'SID', t(('de la piste', 'au point DELTA'), ('from runway', 'to point DELTA'))),
        (350, 640, INK, t('Route ATS', 'ATS route'), t(('de DELTA', 'à ALPHA'), ('from DELTA', 'to ALPHA'))),
        (640, 870, AMBER, 'STAR', t(('du point ALPHA', 'à l’IAF'), ('from ALPHA', 'to the IAF'))),
        (870, 1070, GREEN, t('Approche', 'Approach'), t(('de l’IAF', 'au minimum'), ('from the IAF', 'to minimum'))))
    for first, last, colour, name, words in phases:
        b.rect(first + 3, bar, last - first - 6, 132, colour, radius=10)
        b.text((first + last) / 2, bar + 30, name, 34, DARK, weight=700)
        b.lines((first + last) / 2, bar + 86, words, 26, DARK, weight=600, gap=1.2)
    for x, y in (delta, alpha, iaf, lowest):
        b.line(x, y + 12, x, bar, MUTED, 2.5, '3 9')
    b.curve([(100, ground - 6), (140, ground - 14), (190, 470), delta], CYAN, 9)
    b.curve([delta, (400, 254), (450, 232), (500, 232), alpha], INK, 9)
    b.curve([alpha, (680, 246), (800, 366), iaf], AMBER, 9)
    b.curve([iaf, (930, 398), lowest], GREEN, 9)
    b.curve([lowest, (1096, 484), (1124, 450), (1150, 366)], PINK, 6, 24, '14 9')
    airliner(b, 530, 226, .5)
    for x, y in (delta, alpha, iaf):
        b.poly([(x + dx, y + dy) for dx, dy in (polar(20, 120 * i) for i in range(3))], INK, DARK, 3)
    b.circle(*lowest, 9, INK, DARK, 3)
    b.lines(236, 236, ('DELTA', t('Nom de la SID', 'Name of the SID')), 30, CYAN, weight=700, gap=1.25)
    b.lines(alpha[0] + 50, 158, ('ALPHA', t('Nom de la STAR', 'Name of the STAR')), 30, AMBER, weight=700, gap=1.25)
    b.text(iaf[0] + 34, iaf[1] - 32, 'IAF', 30, INK, weight=700)
    b.lines(1064, 300, t(('Approche', 'interrompue'), ('Missed', 'approach')), 30, PINK, weight=700, gap=1.2)


@diagram('ATPL_033_107')
def pro_033_107(b, t):
    """Time runs from left to right at 14 pixels per minute, for the profile, the legs and the total."""
    at = lambda minutes: 60 + 14.2 * minutes
    height = lambda feet: 424 - feet * .0079
    legs = (('SID', 6, PURPLE), (t('Montée', 'Climb'), 10, CYAN), (t('Croisière', 'Cruise'), 35, GREEN), (t('Descente', 'Descent'), 9, AMBER), ('STAR', 8, ORANGE))
    cruise, end = 26000, 5000
    level = {0: 0, 6: cruise * 6 / 16, 16: cruise, 51: cruise, 60: cruise - (cruise - end) * 9 / 17, 68: end}
    b.rect(30, height(0), 1140, 10, GROUND)
    for x in (32, 1112):
        b.rect(x, height(0) - 4, 56, 9, INK)
    b.line(at(68), height(end), 1116, height(0) - 5, MUTED, 5, '4 11')
    total, rule = 0, 606
    b.arrow(at(0), rule, 1090, rule, INK, 6, size=26)
    b.line(at(0), rule - 12, at(0), rule + 12, INK, 5)
    for name, minutes, colour in legs:
        first, total = total, total + minutes
        b.line(at(total), height(level[total]) + 10, at(total), rule, MUTED, 2.5, '3 9')
        b.line(at(first), height(level[first]), at(total), height(level[total]), colour, 9)
        b.rect(at(first) + 2, 456, 14.2 * minutes - 4, 104, colour, radius=8)
        b.text((at(first) + at(total)) / 2, 484, name, 25, DARK, weight=700)
        b.text((at(first) + at(total)) / 2, 530, f'{minutes} min', 26, DARK, weight=700)
        b.line(at(total), rule - 12, at(total), rule + 12, INK, 5)
        b.text(at(total), rule + 36, total, 34, INK, weight=700)
    airliner(b, 536, height(cruise) - 5, .56)
    for minutes, words in ((16, ('TOC', t('début de croisière', 'top of climb'))), (51, ('TOD', t('début de descente', 'top of descent')))):
        b.circle(at(minutes), height(cruise), 11, INK, DARK, 3)
        b.lines(at(minutes), height(cruise) - 56, words, 30, INK, weight=700, gap=1.2)
    b.text(536, height(cruise) + 40, 'FL 260', 32, GREEN, weight=700)
    b.text(at(68) + 28, height(end) - 26, 'IAF', 28, INK, weight=700)
    b.text(at(34), rule + 78, t('Temps cumulé (min)', 'Accumulated time (min)'), 30, INK, weight=700)
