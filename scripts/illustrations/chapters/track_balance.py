"""Dead reckoning, visual navigation and balance: wind triangle, fixes, contour lines, loads, trim sheet, cargo restraint."""
import math

from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, EDGE, GREEN, INK, MUTED, PANEL, PURPLE, RED, polar, smooth
from .earth_loading import METAL, SEA, jet

CARDBOARD = '#c79a63'


def go(point, course, distance):
    """Point reached from another one along a course, north at the top."""
    dx, dy = polar(distance, course)
    return point[0] + dx, point[1] + dy


def course(a, b):
    """Direction from one point to another, in degrees from north."""
    return math.degrees(math.atan2(b[0] - a[0], a[1] - b[1])) % 360


def meeting(a, course_a, b, course_b):
    """Crossing point of two lines, each given by a point and a course."""
    (ux, uy), (vx, vy) = polar(1, course_a), polar(1, course_b)
    reach = ((b[0] - a[0]) * vy - (b[1] - a[1]) * vx) / (ux * vy - uy * vx)
    return a[0] + reach * ux, a[1] + reach * uy


@diagram('ATPL_061_105')
def pro_061_105(b, t):
    """The ground vector is computed as air plus wind, so the triangle closes and the drift arc is the real angle."""
    heading, wind_from = 68, 330
    start = 70, 590
    air = go(start, heading, 840)
    ground = go(air, wind_from + 180, 280)
    track = course(start, ground)
    b.arrow(*start, *ground, AMBER, 9, heads=2, size=38, at_end=False)
    b.arrow(*start, *air, INK, 9, heads=1, size=38, at_end=False)
    b.arrow(*air, *ground, CYAN, 9, heads=3, size=36, at_end=False)
    for corner in (start, air, ground):
        b.circle(*corner, 9, INK, DARK, 2)
    b.aeroplane(*go(start, heading, 660), .6, heading)
    b.curve([go(start, heading + (track - heading) * i / 12, 330) for i in range(13)], GREEN, 6, 22)
    middle = go(start, (heading + track) / 2, 350)
    b.text(middle[0], middle[1] + 2, t('Dérive', 'Drift'), 34, GREEN, 'start', 700)

    x, y = go(go(start, heading, 390), heading - 90, 40)
    b.text(x, y, t('Air : cap et TAS', 'Air: heading and TAS'), 36, INK, weight=700, turn=heading - 90)
    x, y = go(go(start, track, 480), track + 90, 42)
    b.text(x, y, t('Sol : route et GS', 'Ground: track and GS'), 36, AMBER, weight=700, turn=track - 90)
    x, y = (air[0] + ground[0]) / 2 + 74, (air[1] + ground[1]) / 2
    b.lines(x, y, t(('Vent :', 'direction', 'et force'), ('Wind:', 'direction', 'and speed')), 32, CYAN, 'start', 700)
    b.text(start[0] - 34, start[1] + 48, t('Départ', 'Departure'), 32, INK, 'start', 600)

    rose = 336, 280
    b.circle(*rose, 84, PANEL, MUTED, 4)
    for point in range(0, 360, 30):
        b.line(*go(rose, point, 72), *go(rose, point, 84), MUTED, 3)
    b.text(rose[0], rose[1] - 108, 'N', 34, INK, weight=700)
    source = go(rose, wind_from, 84)
    b.arrow(*source, *rose, CYAN, 7, heads=3, size=20)
    b.circle(*source, 10, CYAN, DARK, 2)
    b.lines(source[0] - 22, source[1] - 24, t(('Le vent', 'vient d’ici'), ('The wind', 'comes from here')), 30, CYAN, 'end', 700)


@diagram('ATPL_061_106')
def pro_061_106(b, t):
    """Air position plus forecast wind gives the DR position; what is left to the new fix is the wind error."""
    b.rect(30, 132, 1140, 566, SEA, EDGE, 3, 14, opacity=.55)
    for x in range(220, 1170, 190):
        b.line(x, 134, x, 696, EDGE, 2)
    for y in (274, 416, 558):
        b.line(32, y, 1168, y, EDGE, 2)
    heading = 66
    start = 104, 530
    air = go(start, heading, 770)
    estimate = go(air, 172, 270)
    fix = go(estimate, 130, 150)
    track = course(start, estimate)
    b.line(*start, *estimate, AMBER, 6, '16 11')
    middle = (start[0] + estimate[0]) / 2, (start[1] + estimate[1]) / 2
    b.arrow(*go(middle, track + 180, 70), *go(middle, track, 70), AMBER, 6, heads=2, size=30, at_end=False)
    b.arrow(*start, *air, INK, 8, heads=1, size=32, at_end=False)
    b.arrow(*air, *estimate, CYAN, 8, heads=3, size=28, at_end=False)
    b.arrow(*estimate, *fix, RED, 8, heads=3, size=22, at_end=False)
    for x, y in (start, fix):
        b.circle(x, y, 21, DARK, INK, 5)
        b.circle(x, y, 6, INK)
    for dx in (-17, 17):
        b.line(air[0] - dx, air[1] - 17, air[0] + dx, air[1] + 17, INK, 8)
    x, y = estimate
    b.poly([(x, y - 26), (x + 24, y + 16), (x - 24, y + 16)], DARK, AMBER, 5)
    b.circle(x, y + 1, 5, AMBER)

    b.lines(50, start[1] + 66, t(('Dernier recalage,', 'heure notée'), ('Last fix,', 'time noted')), 32, INK, 'start', 700)
    x, y = go(go(start, heading, 390), heading - 90, 40)
    b.text(x, y, t('Cap et TAS', 'Heading and TAS'), 34, INK, weight=700, turn=heading - 90)
    b.text(air[0] + 36, air[1] - 8, t('Position air', 'Air position'), 32, INK, 'start', 700)
    x, y = (air[0] + estimate[0]) / 2 + 34, (air[1] + estimate[1]) / 2
    b.lines(x, y, t(('Vent prévu', '× temps'), ('Forecast wind', '× time')), 32, CYAN, 'start', 700)
    b.text(middle[0], middle[1] - 44, t('Route et GS', 'Track and GS'), 34, AMBER, weight=700, turn=track - 90)
    b.text(estimate[0] - 26, estimate[1] + 52, t('Position estimée', 'DR position'), 32, AMBER, 'end', 700)
    x, y = (estimate[0] + fix[0]) / 2 + 34, (estimate[1] + fix[1]) / 2 - 24
    b.lines(x, y, t(('Erreur du', 'vent × temps'), ('Wind error', '× time')), 32, RED, 'start', 700)
    b.text(fix[0], fix[1] + 54, t('Nouveau recalage', 'New fix'), 32, INK, weight=700)
    b.arrow(76, 236, 76, 176, MUTED, 6, size=26)
    b.text(76, 156, 'N', 30, MUTED, weight=700)


@diagram('ATPL_061_107')
def pro_061_107(b, t):
    """The climb rate fades so that half of the climb time is spent below 2/3 of the height; the descent is a straight line."""
    sea, height = 630, 420
    begin, top, leave, end = 110, 500, 760, 1090
    climb = lambda share: (begin + share * (top - begin), sea - height * (1 - 4 ** -share) / .75)
    b.rect(30, sea, 1140, 68, SEA)
    b.line(30, sea, 1170, sea, MUTED, 4)
    for edge, parts, reached in ((60, 3, 2), (1140, 2, 1)):
        step = height / parts
        b.line(edge, sea, edge, sea - height, MUTED, 5)
        b.line(edge, sea, edge, sea - reached * step, AMBER, 13, cap='butt')
        for i in range(parts + 1):
            b.line(edge - 16, sea - i * step, edge + 16, sea - i * step, INK, 4)
    b.curve([climb(i / 20) for i in range(21)], INK, 9)
    b.line(top, sea - height, leave, sea - height, INK, 9)
    b.line(leave, sea - height, end, sea, INK, 9)
    b.side_aeroplane(top + 12, sea - height - 14, .72, gear=False)

    for share in (.05, .24, .72):
        x, y = climb(share)
        b.arrow(x, y - 12, x, y - 12 - 130 * 4 ** -share, GREEN, 8, size=24)
    for share in (.12, .38, .75):
        x, y = leave + share * (end - leave), sea - height * (1 - share)
        b.arrow(x, y - 86, x, y - 12, GREEN, 8, size=24)
    b.text((begin + top) / 2, sea + 36, t('Le taux diminue', 'The rate decreases'), 34, GREEN, weight=700)
    b.text((leave + end) / 2, sea + 36, t('Taux constant', 'Constant rate'), 34, GREEN, weight=700)

    x, y = climb(.5)
    b.line(76, y, x, y, AMBER, 4, '10 8')
    b.circle(x, y, 13, AMBER, DARK, 3)
    b.lines(x + 34, y + 30, t(('TAS et vent', 'de montée : 2/3'), ('Climb TAS', 'and wind: 2/3')), 34, AMBER, 'start', 700)
    x, y = (leave + end) / 2, sea - height / 2
    b.line(x, y, 1124, y, AMBER, 4, '10 8')
    b.circle(x, y, 13, AMBER, DARK, 3)
    b.lines(x - 34, y + 74, t(('TAS et vent', 'de descente : 1/2'), ('Descent TAS', 'and wind: 1/2')), 34, AMBER, 'end', 700)
    b.text((top + leave) / 2 + 40, sea - height - 36, t('Croisière', 'Cruise'), 34, INK, weight=700)


@diagram('ATPL_061_108')
def pro_061_108(b, t):
    """The same bearing error on both sides: a small zone when the lines cross squarely, a long one when they hardly do."""
    error = 4

    def tower(x, y):
        """Water tower standing on its point."""
        b.poly([(x - 9, y), (x + 9, y), (x + 7, y - 34), (x - 7, y - 34)], METAL)
        b.poly([(x - 11, y - 30), (x + 11, y - 30), (x + 32, y - 56), (x + 32, y - 68), (x - 32, y - 68), (x - 32, y - 56)], INK, DARK, 2)

    def church(x, y):
        """Church with its spire above its point."""
        b.poly([(x + 13, y), (x + 13, y - 26), (x + 24, y - 40), (x + 50, y - 40), (x + 58, y - 26), (x + 58, y)], METAL, DARK, 2)
        b.poly([(x - 13, y), (x - 13, y - 44), (x, y - 88), (x + 13, y - 44), (x + 13, y)], INK, DARK, 2)

    def fix(spot, bearings, distances, scale, turn):
        """Landmarks, the zone allowed by the bearing error, the two lines and the aircraft at their crossing."""
        (first, second), (one, two) = bearings, [go(spot, *polar_) for polar_ in zip(bearings, distances)]
        zone = [meeting(one, first + u * error, two, second + v * error) for u, v in ((-1, -1), (-1, 1), (1, 1), (1, -1))]
        b.poly(zone, AMBER, AMBER, 3, opacity=.6)
        for mark, bearing, color in ((one, first, CYAN), (two, second, PURPLE)):
            b.line(*mark, *go(spot, bearing + 180, 74), color, 6)
        b.aeroplane(*spot, scale, turn)
        tower(*one)
        church(*two)

    spot, bearings = (420, 584), (300, 28)
    b.curve([go(spot, bearings[0] + (bearings[1] + 360 - bearings[0]) * i / 16, 96) for i in range(17)], GREEN, 6)
    fix(spot, bearings, (376, 390), .36, 344)
    b.lines(spot[0] - 46, spot[1] - 142, t(('Angle proche', 'de 90°'), ('Angle close', 'to 90°')), 30, GREEN, weight=700, gap=1.15)
    b.text(40, 566, t('Ligne de position 1', 'Position line 1'), 32, CYAN, 'start', 700)
    b.text(550, 300, t('Ligne de position 2', 'Position line 2'), 32, PURPLE, 'end', 700)
    b.text(spot[0] + 52, spot[1] + 8, t('Recalage', 'Fix'), 34, INK, 'start', 700)

    b.rect(740, 136, 430, 560, PANEL, EDGE, 3, 16)
    fix((955, 490), (348, 372), (220, 220), .3, 0)
    b.lines(955, 642, t(('Angle faible :', 'position imprécise'), ('Small angle:', 'inaccurate position')), 32, AMBER, weight=700)


@diagram('ATPL_061_109')
def pro_061_109(b, t):
    """The lower edge of the map is the line of the section, so each contour drops onto its own height."""
    tints = '#d5e3ad', '#ead9a0', '#dfbf80', '#cb9c62', '#ae7a4a', '#8a5a36'
    line, river, rise, base = '#5d3a1e', 620, 42, 692
    top, bottom = 226, 412
    left, right = [river - 20 - 100 * k for k in range(1, 6)], [river + 20 + 34 * k for k in range(1, 6)]
    bend = lambda y: 24 * math.sin((bottom - y) / (bottom - top) * 4.4)
    follow = lambda x: [(x + bend(y), y) for y in range(bottom, top - 1, -6)]

    frame = b.clip(f'<rect x="40" y="{top}" width="1120" height="{bottom - top}"/>')
    with b.group(clip=frame):
        b.rect(40, top, 1120, bottom - top, tints[5])
        for k in range(5, 0, -1):
            b.poly(follow(left[k - 1]) + follow(right[k - 1])[::-1], tints[k - 1])
        for x in left + right:
            b.curve(follow(x), line, 4)
        b.curve(follow(river), BLUE, 13)
    b.rect(40, top, 1120, bottom - top, stroke=INK, width=3)

    level = lambda k: base - k * rise
    profile = ([(40, level(5.55))] + [(x, level(k)) for k, x in zip(range(5, 0, -1), left[::-1])] + [(river - 14, level(.5)), (river + 14, level(.5))]
               + [(x, level(k)) for k, x in enumerate(right, 1)] + [(860, level(5.6)), (960, level(5.7)), (1160, level(5.75))])
    outline = f'M{profile[0][0]} {profile[0][1]:.1f}' + smooth(profile)
    ground = b.clip(f'<path d="{outline}L1160 {base}L40 {base}Z"/>')
    with b.group(clip=ground):
        for k, tint in enumerate(tints):
            b.rect(40, level(k + 1), 1120, rise + .5, tint)
    for k in range(1, 6):
        for x in (left[k - 1], right[k - 1]):
            b.line(x, bottom + 4, x, level(k), MUTED, 3, '7 7')
    b.path(outline, stroke=INK, width=5)
    b.line(river - 14, level(.55), river + 14, level(.55), BLUE, 13)

    for first, last, x, name in ((left[4], left[0], 282, t('Courbes écartées : pente douce', 'Contours far apart: gentle slope')),
                                 (right[0], right[4], 918, t('Courbes serrées : pente forte', 'Close contours: steep slope'))):
        shift = bend(top)
        b.poly([(first + shift, top - 6), (first + shift, top - 22), (last + shift, top - 22), (last + shift, top - 6)], stroke=AMBER, width=5, closed=False)
        b.text(x, 168, name, 30, AMBER, weight=700)
    b.callout(river - 12, 168, t('Rivière', 'River'), (river + bend(top), top + 6), '#7db4ff', 30, weight=700)
    b.text(1000, (top + bottom) / 2, t('Vue de dessus', 'From above'), 34, INK, weight=700)
    b.text(1000, level(2.5), t('Profil', 'Profile'), 34, DARK, weight=700)
    b.text(300, level(.5), t('Teinte : tranche d’altitude', 'Tint: band of elevation'), 32, DARK, weight=700)


@diagram('ATPL_031_106')
def pro_031_106(b, t):
    """Blocks with areas in proportion to their masses; the triangle stands at the computed balance point."""
    datum, x, y, scale, floor = 80, 560, 342, 4.3, 378
    loads = ((60, 706, GREEN, t('bagages', 'baggage')),
             (150, 618, CYAN, t('sièges arrière', 'rear seats')),
             (160, 536, PURPLE, t('sièges avant', 'front seats')),
             (700, 424, BLUE, t('avion à vide', 'empty aeroplane')))
    cg = sum(mass * station for mass, station, *_ in loads) / sum(mass for mass, *_ in loads)
    with b.group(f'translate({x} {y}) scale(-{scale} {scale})'):
        b.side_aeroplane(0, 0, gear=False)
    b.line(datum, 150, datum, 700, INK, 5)
    b.text(datum + 18, 166, t('référence', 'datum'), 34, INK, 'start', 700)
    for i, (mass, station, color, name) in enumerate(loads):
        side, row = 4.1 * math.sqrt(mass), 540 + 48 * i
        b.line(station, floor, station, row, color, 4, '9 8')
        b.rect(station - side / 2, floor - side, side, side, color, DARK, 3, 5)
        b.arrow(datum + 3, row, station, row, color, 8, size=26)
        b.text(station + 18, row, name, 34, color, 'start', 700)
    b.text(datum + 110, 508, t('bras', 'arm'), 34, INK, weight=700)
    b.poly([(cg, 432), (cg + 46, 508), (cg - 46, 508)], AMBER, DARK, 3)
    b.text(cg, 489, 'CG', 28, DARK, weight=700)


@diagram('ATPL_031_107')
def pro_031_107(b, t):
    """Same crate shifted, then added: both CG moves are computed, and only the second one turns the needle."""
    x, scale, load, old, front, rear, half = 540, .7, .15, -40, -200, 200, 20
    moves = ((270, t('déplacer', 'shift'), load * (rear - front), 0, t(('même', 'masse'), ('same', 'mass'))),
             (556, t('ajouter', 'add'), load * (rear - old) / (1 + load), load, t(('masse', 'plus grande'), ('greater', 'mass'))))
    before, hold, forward = x + scale * old, x + scale * rear, x + scale * front
    for y, title, move, extra, reading in moves:
        jet(b, x, y, scale)
        b.text(40, y - 96, title, 38, INK, 'start', 700)
        b.rect(hold - half, y - 6, 2 * half, 2 * half, CYAN, DARK, 3, 3)
        after, foot = before + scale * move, y + 72
        for station, fill in ((before, 'none'), (after, AMBER)):
            b.poly([(station, foot), (station + 11, foot + 28), (station - 11, foot + 28)], fill, AMBER, 4)
        b.text(before - 26, foot + 16, t('ancien CG', 'old CG'), 32, AMBER, 'end', 700)
        b.text(after + 26, foot + 16, t('nouveau CG', 'new CG'), 32, AMBER, 'start', 700)

        dial, reach = (1055, y - 36), 66
        b.circle(*dial, reach, DARK, INK, 5)
        for angle in range(-135, 136, 30):
            b.line(*go(dial, angle, 50), *go(dial, angle, 59), MUTED, 4)
        needle = 180 * (1 + extra) - 135
        if extra:
            b.line(*dial, *go(dial, 45, 46), MUTED, 5, '7 7')
        b.line(*dial, *go(dial, needle, 50), GREEN, 8)
        b.circle(*dial, 8, GREEN)
        b.lines(dial[0], dial[1] + 112, reading, 32, GREEN, weight=700, gap=1.15)

    y = moves[0][0]
    b.poly([(forward + dx, y - 6 + dy) for dx, dy in ((-half, 0), (half, 0), (half, 2 * half), (-half, 2 * half))], stroke='#1e6f86', width=4, dash='9 8')
    level = y - 62
    for station in (forward, hold):
        b.line(station, y - 10, station, level - 12, '#1e9db2', 4, '7 7')
    b.arrow(forward, level, hold, level, CYAN, 8, size=28)
    b.text((forward + hold) / 2, level - 32, t('distance', 'distance'), 34, CYAN, weight=700)
    y = moves[1][0]
    b.arrow(hold, y - 122, hold, y - 14, CYAN, 9, size=28)
    b.text(hold - 38, y - 88, '+', 60, CYAN, weight=700)


@diagram('ATPL_031_108')
def pro_031_108(b, t):
    """Each step follows the graduations of its band; the last vertical falls inside the envelope."""
    unit, left, right, start = 56, 40, 1160, 432
    at = lambda graduations: start + graduations * unit
    b.rect(left, 140, right - left, 56, PANEL, INK, 3, 8)
    for i in range(-6, 13):
        b.line(at(i), 196, at(i), 182, INK, 3)
    b.text(at(1) + 20, 158, t('indice de base', 'basic index'), 32, AMBER, 'start', 700)

    index, y = 0, 181
    for i, (step, name) in enumerate(((-3, t('soute avant', 'forward hold')), (5, t('soute arrière', 'aft hold')),
                                      (4, t('cabine', 'cabin')), (-2, t('carburant', 'fuel')))):
        top = 208 + 62 * i
        b.rect(left, top, right - left, 54, PANEL, EDGE, 2, 8)
        for mark in range(-6, 7):
            b.line(at(mark), top + 40, at(mark), top + 54, EDGE, 3)
        b.text(right - 20, top + 27, name, 34, INK, 'end', 700)
        level = top + 27
        b.line(at(index), y, at(index), level, AMBER, 7)
        b.arrow(at(index), level, at(index + step), level, AMBER, 7, size=26)
        index, y = index + step, level
    b.circle(at(0), 181, 12, AMBER, DARK, 3)

    envelope = [(372, 696), (330, 560), (386, 470), (880, 470), (924, 560), (838, 696)]
    b.poly(envelope, '#1f5a45', GREEN, 5)
    b.arrow(at(index), y, at(index), 562, AMBER, 7, size=26)
    b.circle(at(index), 576, 14, AMBER, DARK, 3)
    b.text(at(index) + 26, 576, t('décollage', 'take-off'), 34, AMBER, 'start', 700)
    b.text(605, 656, t('domaine de centrage', 'CG envelope'), 34, GREEN, weight=700)

    wheel = 1060, 552
    b.arrow(932, 552, 976, 552, CYAN, 8, size=26)
    b.circle(*wheel, 70, 'none', METAL, 16)
    for angle in range(0, 360, 45):
        b.line(*go(wheel, angle, 14), *go(wheel, angle, 64), METAL, 6)
        b.circle(*go(wheel, angle + 22, 70), 5, DARK)
    b.circle(*wheel, 15, INK, DARK, 3)
    b.text(wheel[0], 670, t('compensateur', 'trim'), 30, CYAN, weight=700)


@diagram('ATPL_031_109')
def pro_031_109(b, t):
    """Every restraint has one colour, and each one ends on the structure."""
    roof, floor, plate = 160, 560, 532
    b.rect(30, floor, 1140, 34, METAL)
    b.line(30, roof, 1170, roof, METAL, 12, cap='butt')
    b.line(1164, roof, 1164, floor, METAL, 12, cap='butt')
    container, pallet = (64, 296), (366, 598)
    for left, right in (container, pallet):
        for x in range(left + 20, right - 9, 32):
            b.circle(x, floor - 9, 8, DARK, METAL, 4)
        b.rect(left, plate, right - left, 11, INK)

    left, right = container
    b.rect(left, 300, right - left, plate - 300, '#5f7f9f', INK, 4, 4)
    b.rect(left + 4, 450, right - left - 8, plate - 452, '#48637e')
    b.line(left, 450, right, 450, INK, 3)
    for x in range(left + 46, right - 10, 46):
        b.line(x, 316, x, 434, '#48637e', 5)

    left, right = pallet
    for x, y, w, h in ((8, 446, 104, 86), (116, 446, 108, 86), (8, 372, 74, 70), (86, 372, 138, 70), (34, 304, 80, 64), (118, 304, 76, 64)):
        b.rect(left + x, y, w, h, CARDBOARD, DARK, 3, 3)
    cover = [(left, plate + 4), (left + 2, 372), (left + 30, 298), (right - 34, 298), (right - 2, 372), (right, plate + 4)]
    shape = b.clip('<path d="M' + 'L'.join(f'{x} {y}' for x, y in cover) + 'Z"/>')
    with b.group(clip=shape):
        for x in range(left - 240, right + 240, 40):
            b.line(x, plate, x + 240, plate - 240, AMBER, 4)
            b.line(x, plate, x - 240, plate - 240, AMBER, 4)
    b.poly(cover, stroke=AMBER, width=5, closed=False)

    for left, right in (container, pallet):
        for edge, out in ((left, -1), (right, 1)):
            b.poly([(edge + out * x, y) for x, y in ((30, floor + 3), (7, floor + 3), (5, plate - 1), (-14, plate - 1), (9, plate - 24))], AMBER, DARK, 2)

    x, top = 768, 440
    b.rect(x - 56, top, 112, floor - top, '#7f93a8', DARK, 3, 6)
    b.circle(x, top + 66, 32, '#48637e', DARK, 3)
    b.circle(x, top + 66, 12, METAL)
    b.rect(x - 22, top - 18, 44, 18, '#7f93a8', DARK, 3)
    anchors = x - 112, x + 112
    for anchor in anchors:
        b.line(x, top - 20, anchor, floor - 6, AMBER, 9)
        b.circle(anchor, floor + 4, 13, DARK, CYAN, 6)
    b.circle(x, top - 20, 8, AMBER, DARK, 2)

    net = 922
    for x, y, w, h, color in ((944, 484, 104, 76, '#b3574f'), (1052, 494, 100, 66, '#4a74a8'), (950, 414, 78, 68, '#5b8a62'), (1034, 418, 114, 74, CARDBOARD), (972, 350, 92, 62, '#7d6aa8')):
        b.rect(x, y, w, h, color, DARK, 3, 9)
    for x, y in ((1018, 349), (1091, 417)):
        b.path(f'M{x - 13} {y}v-9h26v9', stroke=MUTED, width=5)
    b.line(net, roof + 8, net, floor, AMBER, 7)
    for y in range(roof + 34, floor, 32):
        b.line(net - 9, y, net + 9, y, AMBER, 5)

    for x, name in ((180, t('conteneur', 'container')), (482, t('palette et filet', 'pallet and net')), (768, t('machine', 'machine')), (1040, t('vrac', 'bulk'))):
        b.text(x, 624, name, 32, INK, weight=700)
    b.text(331, 678, t('verrous', 'latches'), 32, AMBER, weight=700)
    for x in (314, 348):
        b.line(x, 656, x, floor - 2, AMBER, 3)
    b.text(768, 678, t('points d’ancrage', 'tie-down points'), 32, CYAN, weight=700)
    for anchor in anchors:
        b.line(anchor, 656, anchor, floor + 20, CYAN, 3)
    b.callout(768, 330, t('sangles', 'straps'), (806, 462), AMBER, 32, weight=700)
    b.callout(886, 230, t('filet de soute', 'hold net'), (net, 230), AMBER, 32, 'end', 700)
