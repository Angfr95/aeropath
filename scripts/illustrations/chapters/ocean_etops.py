"""Ocean and long range: organised tracks by day and night, two deviations, ETOPS circles, failure before a flight."""
import math

from . import diagram
from .board import AMBER, CYAN, DARK, GREEN, GROUND, INK, MUTED, ORANGE, PURPLE, RED
from .cabin_ocean import GHOST, METAL, STORM
from .clouds_airspace import clock
from .law_rescue import walker
from .operator_rules import captain
from .pbn_radio import parked
from .radar_planning import airliner
from .reports_radio import sheet
from .sleep_climates import sun

PALE_BLUE, SEA, SAND = '#a9ccff', '#1d5273', '#d9c99a'
ABOVE, BESIDE = '#174a70', '#1d3350'   # views from above and from the side, as in 070_109


@diagram('ATPL_070_110')
def pro_070_110(b, t):
    """The same tracks twice: westbound by day, eastbound by night; one meridian and its clock serve both."""
    middle, high, start, end = 600, 250, 196, 1004
    for top, way, sea, land, color, name in ((130, -1, '#23618c', '#4d6b45', AMBER, t('Jour : vers l’ouest', 'Day: westbound')),
                                             (450, 1, '#15264d', '#2f4638', PALE_BLUE, t('Nuit : vers l’est', 'Night: eastbound'))):
        frame = b.clip(f'<rect x="30" y="{top}" width="1140" height="{high}" rx="14"/>')
        with b.group(clip=frame):
            b.rect(30, top, 1140, high, sea)
            for coast in ([(20, -9), (150, -9), (166, 40), (150, 74), (178, 118), (166, 166), (182, 204), (168, 260), (20, 260)],
                          [(1180, -9), (1040, -9), (1022, 46), (1042, 84), (1020, 130), (1036, 176), (1016, 214), (1030, 260), (1180, 260)]):
                b.poly([(x, top + y) for x, y in coast], land, SAND, 4)
        b.lines(97, top + 125, t(('Amérique', 'du Nord'), ('North', 'America')), 26, INK, weight=700, gap=1.15)
        b.text(1100, top + 125, 'Europe', 26, INK, weight=700)
        track = lambda x, i: top + 112 + 38 * i - 120 * (x - start) * (end - x) / (end - start) ** 2
        for i in range(4):
            line = [(x, track(x, i)) for x in range(start, end + 1, 8)]
            b.curve(line[::way], color, 6, 28)
        gap = track(middle, 1)   # the meridian is open around the aeroplane that crosses it
        b.line(middle, top, middle, gap - 30, INK, 8, cap='butt')
        b.line(middle, gap + 30, middle, top + high, INK, 8, cap='butt')
        for i, x in ((0, 800), (1, middle), (2, 380), (3, 720)):
            slope = math.degrees(math.atan2(track(x + way, i) - track(x, i), way))
            b.aeroplane(x, track(x, i), .27, 90 + slope, INK)
        if way < 0:
            sun(b, 226, top + 36, 14, AMBER)
        else:
            b.path(f'M222 {top + 18}A19 19 0 1 0 240 {top + 48}A17 17 0 0 1 222 {top + 18}Z', PALE_BLUE)
        b.text(264, top + 36, name, 32, color, 'start', 700)
    b.text(812, 166, t('Routes organisées', 'Organised tracks'), 30, INK, weight=700)

    b.line(middle, 380, middle, 450, INK, 8, cap='butt')
    clock(b, middle, 415, 36, CYAN)
    b.text(546, 415, '30° W', 38, CYAN, 'end', 700)
    b.text(654, 415, t('Heure comptée ici', 'Time counted here'), 30, CYAN, 'start', 700)
    b.arrow(62, 386, 62, 446, INK, 10, size=30)
    b.arrow(1138, 444, 1138, 384, INK, 10, size=30)
    b.text(88, 415, t('Changement', 'Changeover'), 28, INK, 'start', 700)
    b.text(1112, 415, t('Changement', 'Changeover'), 28, INK, 'end', 700)


@diagram('ATPL_070_111')
def pro_070_111(b, t):
    """Eastbound, same scales on both sides: the failure ends between two levels, the storm ends where it began."""
    wide, route, five, cleared, gap = 563, 262, 74, 578, 90
    turn, radius = math.radians(30), 100
    bend_x, bend_y = radius * math.sin(turn), radius * (1 - math.cos(turn))
    leave = 120
    parallel = leave + 2 * bend_x + (five - 2 * bend_y) / math.tan(turn)
    ease = lambda s: s * s * (3 - 2 * s)

    def shift(x1, y1, x2, y2):
        """Smooth passage from one height to another."""
        return [(x1 + (x2 - x1) * i / 20, y1 + (y2 - y1) * ease(i / 20)) for i in range(21)]

    def views(x, title):
        b.text(x + wide / 2, 154, title, 34, INK, weight=700)
        b.rect(x, 180, wide, 250, ABOVE, radius=14)
        b.rect(x, 442, wide, 258, BESIDE, radius=14)
        b.text(x + 18, 404, t('Vue de dessus', 'From above'), 26, MUTED, 'start', 700)
        b.text(x + 18, 466, t('Vue de côté', 'From the side'), 26, MUTED, 'start', 700)
        for level in (cleared - gap, cleared + gap):
            b.line(x + 10, level, x + wide - 10, level, MUTED, 2.5)
        for y in (route, cleared):
            b.line(x + 10, y, x + wide - 10, y, MUTED, 3, '14 10')

    def ghost(x, y):
        with b.group(f'translate({x} {y}) scale(.36)'):
            b.path('M-84-10L-122-58H-100L-52-14ZM-120-6C-96-16-80-16-60-16H78C98-16 116-6 120 2C116 12 98 16 78 16H-40C-70 16-100 6-120-6Z', GHOST)
            b.path('M34 6L-34 30H-50L-8 6Z', GHOST, BESIDE, 4)

    views(30, t('Panne : on ne revient pas', 'Failure: no return to track'))
    with b.group('translate(30 0)'):
        arc = [(radius * math.sin(turn * i / 6), radius * (1 - math.cos(turn * i / 6))) for i in range(7)]
        aside, between, down, plane, tip = route + five, cleared + gap / 2, parallel + 90, 484, 556
        b.poly([(10, route)] + [(leave + x, route + y) for x, y in arc] + [(parallel - x, aside - y) for x, y in arc[::-1]], stroke=CYAN, width=8, closed=False)
        b.arrow(parallel, aside, tip, aside, CYAN, 8, size=26)
        b.line(10, cleared, parallel, cleared, CYAN, 8)
        b.poly(shift(parallel, cleared, down, between), stroke=AMBER, width=8, closed=False)
        b.arrow(down, between, tip, between, CYAN, 8, size=26)
        b.aeroplane(plane - 40, route, .32, 90, GHOST)
        ghost(plane - 6, cleared)
        ghost(plane - 6, cleared + gap)
        for x, y, level in ((56, route, cleared), (plane - 6, aside, between)):
            b.aeroplane(x, y, .36, 90, INK)
            airliner(b, x, level, .36)
        b.text(430, aside + 54, t('Route décalée', 'Offset track'), 30, CYAN, weight=700)
        b.text(186, between + 1, t('Entre deux niveaux', 'Between two levels'), 30, CYAN, weight=700)

    left = 607
    views(left, t('Orage : on revient', 'Thunderstorm: back to track'))
    with b.group(f'translate({left} 0)'):
        far, higher = 110, .3 * gap   # 300 ft out of the 1,000 ft between two levels
        out = shift(96, route, 246, route + far) + shift(330, route + far, 480, route)
        beyond = [x for x, y in out if y >= route + five]
        first, last = beyond[0], beyond[-1]   # the level changes only while the aeroplane is that far from its track
        up, back = first + 50, last - 50
        climb, descent = shift(first, cleared, up, cleared - higher), shift(back, cleared - higher, last, cleared)
        b.cloud(292, route + 14, 1.1, STORM)
        b.poly([(296, route - 40), (268, route + 6), (286, route + 6), (274, route + 40), (312, route - 8), (293, route - 8), (308, route - 40)], AMBER)
        b.poly([(10, route)] + out, stroke=CYAN, width=8, closed=False)
        b.arrow(480, route, 556, route, CYAN, 8, size=26)
        b.poly(climb + descent, AMBER, opacity=.45)
        b.line(10, cleared, first, cleared, CYAN, 8)
        b.line(up, cleared - higher, back, cleared - higher, CYAN, 8)
        b.arrow(last, cleared, 556, cleared, CYAN, 8, size=26)
        for part in (climb, descent):
            b.poly(part, stroke=AMBER, width=8, closed=False)
        b.aeroplane(56, route, .36, 90, INK)
        b.aeroplane(288, route + far, .36, 90, INK)
        airliner(b, 56, cleared, .36)
        airliner(b, 288, cleared - higher, .36)
        b.text(18, 206, t('Route autorisée', 'Cleared track'), 28, INK, 'start', 700)
        b.text(288, cleared + 42, t('Petit décalage', 'Small offset'), 30, AMBER, weight=700)


@diagram('ATPL_070_112')
def pro_070_112(b, t):
    """The route turns orange exactly where it leaves the first circle, and the critical point is halfway through that part."""
    first, second, route, reach = 180, 1020, 410, 262
    entry, leave, middle = first + reach, second - reach, (first + second) / 2
    frame = b.clip('<rect x="30" y="130" width="1140" height="570" rx="14"/>')
    with b.group(clip=frame):
        b.rect(30, 130, 1140, 570, SEA)
        for coast in ([(20, 120), (196, 120), (222, 190), (196, 262), (252, 330), (270, 420), (236, 500), (258, 580), (214, 650), (226, 710), (20, 710)],
                      [(1180, 120), (1046, 120), (1062, 200), (1040, 290), (946, 350), (926, 430), (962, 500), (944, 570), (980, 640), (966, 710), (1180, 710)]):
            b.poly(coast, '#4d6b45', SAND, 4)
        for x in (first, second):
            b.circle(x, route, reach, GREEN, opacity=.2)
            b.circle(x, route, reach, stroke=GREEN, width=7)
    b.line(first, route, entry, route, INK, 8)
    b.line(leave, route, second, route, INK, 8)
    b.line(entry, route, leave, route, ORANGE, 14, cap='butt')
    for x in (first, second):
        b.rect(x - 52, route - 14, 104, 28, DARK, INK, 4, 3)
        b.line(x - 40, route, x + 40, route, INK, 4, '12 9', 'butt')

    # Same curve mirrored: both ways out are equally long
    for side in (-1, 1):
        bend = [(middle + side * (12 + 372 * i / 20), route + 14 + 340 * i / 20 * (1 - i / 20)) for i in range(21)]
        b.curve([(x, y + 12 * i / 20) for i, (x, y) in enumerate(bend)], PURPLE, 8, 30, '18 11')
    b.poly([(middle, route - 27), (middle + 27, route), (middle, route + 27), (middle - 27, route)], PURPLE, INK, 4)
    b.circle(entry, route, 17, INK, DARK, 4)
    with b.group(f'translate({entry - 92} {route}) rotate(90) scale(.62)'):   # twin-jet
        for side in (-1, 1):
            b.rect(side * 32 - 7, -26, 14, 30, METAL, DARK, 2, 6)
        b.aeroplane(0, 0)

    b.text(478, 196, t('Point d’entrée', 'Entry point'), 32, INK, weight=700)
    b.line(entry + 10, 224, entry + 3, route - 20, INK, 3)
    b.text(middle + 12, route - 66, t('Partie ETOPS', 'ETOPS part'), 34, ORANGE, weight=700)
    b.text(middle, 570, t('Point critique', 'Critical point'), 34, '#d3c8ff', weight=700)
    b.line(middle, route + 34, middle, 546, PURPLE, 3)
    b.measure(second, route - 22, second, route - reach + 6, '', INK)
    b.lines(second - 16, 262, t(('Distance', 'de seuil'), ('Threshold', 'distance')), 30, INK, 'end', 700, 1.2)
    b.lines(142, 504, t(('Aérodrome', 'adéquat'), ('Adequate', 'aerodrome')), 30, INK, weight=700, gap=1.2)


@diagram('ATPL_070_113')
def pro_070_113(b, t):
    """Two limits cut the departure into three; the tug keeps the aeroplane on the MEL side of the first one."""
    begin, roll, ground = 420, 790, 590
    b.rect(30, ground, 1140, 14, GROUND)
    b.rect(roll, ground - 3, 380, 12, INK)
    for x, color, rows in ((begin, GREEN, t(('L’avion roule', 'par ses propres moyens'), ('Moving under', 'its own power'))), (roll, INK, t(('Début du', 'décollage'), ('Start of', 'take-off')))):
        b.lines(x, 158, rows, 30, color, weight=700, gap=1.15)
        b.line(x, 206, x, 700, color, 8, cap='butt')
    zones = ((30 + begin) / 2, (begin + roll) / 2, (roll + 1170) / 2)

    # Decision tools
    x = zones[0]
    sheet(b, x, 286, 104, 132, GREEN)
    b.lines(x, 398, t(('La MEL', 's’applique'), ('The MEL', 'applies')), 32, GREEN, weight=700, gap=1.15)
    x = zones[1]
    captain(b, x - 30, 354, 1)
    sheet(b, x + 66, 310, 58, 76, GREEN)
    b.lines(x, 398, t(('Le commandant', 'juge'), ('The commander', 'judges')), 32, AMBER, weight=700, gap=1.15)
    x = zones[2]
    b.rect(x - 52, 220, 104, 132, RED, INK, 4, 8)
    b.rect(x - 52, 220, 24, 132, '#a83246', INK, 4, 6)
    b.poly([(x + 13, 246), (x + 42, 298), (x - 16, 298)], INK)
    b.line(x + 13, 264, x + 13, 280, RED, 7)
    b.circle(x + 13, 290, 4, RED)
    b.lines(x, 398, t(('Procédures anormales', 'et d’urgence'), ('Abnormal and', 'emergency procedures')), 30, '#ff9aa6', weight=700, gap=1.15)

    # Pushed by a tug, then taxiing, then climbing
    parked(b, 172, ground, .82)
    b.line(240, ground - 9, 292, ground - 14, METAL, 6)
    b.path(f'M288 {ground - 10}V{ground - 34}H322V{ground - 56}H350V{ground - 34}H362V{ground - 10}Z', ORANGE, DARK, 2)
    for wheel in (304, 346):
        b.circle(wheel, ground - 10, 10, DARK, INK, 3)
    walker(b, 390, ground, 78, INK, -1)
    parked(b, 590, ground, .82)
    b.arrow(700, ground - 40, 768, ground - 40, INK, 8, size=26)
    b.curve([(roll + 20, ground - 12), (900, ground - 14), (960, ground - 30), (1012, ground - 62)], CYAN, 6, 0, '14 10')
    airliner(b, 1076, ground - 92, .74, 24)
    for x, name in zip(zones, (t('Au poste', 'At the stand'), t('Roulage', 'Taxi'), t('En vol', 'In flight'))):
        b.text(x, 654, name, 34, INK, weight=700)
