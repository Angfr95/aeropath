"""Cabin and ocean: safety equipment on board, airline pilot training, crew day, oceanic contingency."""
import math

from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, EDGE, GREEN, GREY, GROUND, INK, MUTED, ORANGE, PANEL, PURPLE, RED
from .law_rescue import walker
from .operator_rules import seats
from .pbn_radio import parked
from .radar_planning import airliner
from .reports_radio import facing_left, sheet
from .sleep_climates import pilot

METAL, GLASS, NAVY, STORM, NIGHT, GHOST = '#9db2c8', '#2b4a6b', '#1a2d45', '#6f8298', '#24377a', '#8d9db0'


def extinguisher(b, x, y, scale=1):
    """Hand fire extinguisher centred on its point, about 26 × 48 at scale 1."""
    with b.group(f'translate({x} {y}) scale({scale})'):
        b.rect(-10, -12, 20, 36, RED, INK, 2, 6)
        b.rect(-4, -19, 8, 8, INK)
        b.path('M-9-22H8', stroke=INK, width=5)
        b.path('M6-17Q17-14 15 4', stroke=INK, width=3.5)


def simulator(b, x, y, scale=1):
    """Flight simulator on its hydraulic legs, about 130 × 100 at scale 1."""
    with b.group(f'translate({x} {y}) scale({scale})'):
        for foot, top in ((-46, -18), (-46, -50), (0, -18), (0, 18), (46, 50), (46, 18)):
            b.line(foot, 48, top, 12, METAL, 6)
        b.rect(-62, 46, 124, 8, METAL)
        b.path('M-60 12V-30Q-60-46-44-46H28Q62-40 62-10V12Z', PURPLE, DARK, 2)
        b.path('M22-34Q50-30 51-8H22Z', NAVY, INK, 2.5)
        b.rect(-46, -28, 24, 40, NAVY, INK, 2.5)


def clipboard(b, x, y, scale=1):
    """Check form with its tick, about 76 × 100 at scale 1."""
    with b.group(f'translate({x} {y}) scale({scale})'):
        b.rect(-38, -44, 76, 94, INK, AMBER, 6, 8)
        b.rect(-16, -52, 32, 17, AMBER, radius=5)
        b.path('M-20 6L-5 22L22-14', stroke=DARK, width=10)


@diagram('ATPL_070_106')
def pro_070_106(b, t):
    """Each kind of equipment has one colour, and appears wherever it sits on board."""
    top, floor, bottom, ground = 300, 430, 490, 590
    front, rear, aisle = 400, 948, (296, 1024)
    b.rect(30, ground, 1140, 16, GROUND)
    for x, r in ((275, 13), (722, 17)):
        b.line(x, bottom - 6, x, ground - r, METAL, 9)
        b.circle(x, ground - r, r - 3, DARK, INK, 5)

    # Hull, cut open
    b.path('M925 304L1052 168H1116L1156 352Z', METAL, DARK, 2)
    b.path(f'M34 412C42 392 70 376 98 360L142 320Q166 {top} 210 {top}H900C1010 {top} 1090 322 1158 346L1166 366C1110 420 1010 {bottom} 880 {bottom}H200C110 {bottom} 38 458 34 412Z', NAVY, INK, 7)
    b.path('M112 356L145 326H176V356Z', '#6fa9d8', INK, 3)
    b.line(92, floor, 1040, floor, METAL, 4)
    b.path(f'M92 {floor - 2}V384H116L122 {floor - 2}Z', METAL)
    b.path(f'M1040 316Q1052 372 1040 {floor + 10}', stroke=METAL, width=5)
    b.path('M1078 342L1176 334V346L1090 356Z', METAL, DARK, 2)
    b.rect(536, 314, 330, 30, '#3c5069', METAL, 2, 6)

    # Seats: pilot, passengers, cabin crew
    with b.group('scale(-1 1)'):
        seats(b, -160, floor, .85, 1, METAL)
        seats(b, -690, floor, .9, 6, STORM)
        seats(b, -1006, floor, .7, 1, METAL)
    seats(b, 334, floor, .7, 1, METAL)

    # Exits, with the slide down at the front
    for x in (front, rear):
        b.rect(x - 27, 324, 54, floor - 326, '#dfe8f2' if x == front else GLASS, INK, 3, 9)
    b.line(aisle[0] + 8, floor, aisle[1], floor, GREEN, 9, '14 9', 'butt')

    b.path(f'M538 470Q660 456 792 474L752 524H704Z', METAL, DARK, 2)
    b.rect(500, 492, 104, 46, METAL, DARK, 2, 18)
    b.poly([(front - 26, floor), (front + 26, floor), (front + 54, ground), (front - 54, ground)], BLUE)
    for side in (-1, 1):
        b.line(front + 26 * side, floor + 3, front + 54 * side, ground - 4, INK, 13)
        b.line(front + 7 * side, floor + 8, front + 15 * side, ground - 8, '#1f56a8', 3)

    # Lockable door between the flight deck and the cabin
    b.line(290, top + 4, 290, floor, PURPLE, 13, cap='butt')
    b.path('M282 366V354A8 8 0 0 1 298 354V366', stroke=INK, width=5)
    b.rect(275, 364, 30, 26, PURPLE, INK, 3, 5)
    b.circle(290, 377, 4, INK)

    for x, y in ((238, 402), (464, 402), (900, 402)):
        extinguisher(b, x, y)
    # Smoke hood with its visor
    for x, y in ((252, 340), (336, 340), (1006, 352)):
        b.path(f'M{x - 17} {y + 20}V{y - 4}A17 17 0 0 1 {x + 17} {y - 4}V{y + 20}Q{x} {y + 27} {x - 17} {y + 20}Z', CYAN, DARK, 2)
        b.rect(x - 12, y - 8, 24, 14, DARK, radius=5)
    # Megaphones
    for x, y in ((496, 330), (896, 330)):
        b.poly([(x - 20, y - 15), (x + 6, y - 6), (x + 6, y + 6), (x - 20, y + 15)], AMBER, DARK, 2)
        b.rect(x + 6, y - 7, 14, 14, AMBER, DARK, 2, 3)
        b.line(x + 9, y + 8, x + 6, y + 20, AMBER, 6)
    b.line(213, 322, 213, 392, METAL, 7)
    b.path('M218 325L208 325L191 312Q179 333 191 354L208 341L218 341L229 333Z', INK, DARK, 1.5)
    b.rect(1062, 372, 46, 28, ORANGE, INK, 2.5, 5)
    b.line(1070, 372, 1070, 358, INK, 3)

    b.callout(128, 236, t('Hache', 'Crash axe'), (193, 330), INK, 30, weight=700)
    b.lines(316, 200, t(('Porte', 'verrouillable'), ('Lockable', 'door')), 30, PURPLE, weight=700, gap=1.2)
    b.line(300, 242, 291, top, PURPLE, 2.5)
    b.lines(592, 200, t(('PBE : équipement de', 'protection respiratoire'), ('PBE: protective', 'breathing equipment')), 30, CYAN, weight=700, gap=1.2)
    b.line(462, 242, 344, 326, CYAN, 2.5)
    b.callout(876, 236, t('Mégaphone', 'Megaphone'), (884, 314), AMBER, 30, weight=700)
    b.callout(168, 654, t('Extincteur', 'Fire extinguisher'), (236, 420), RED, 30, weight=700)
    b.callout(front, 654, t('Toboggan', 'Slide'), (front, ground + 2), BLUE, 30, weight=700)
    b.callout(750, 654, t('Marquage au plancher', 'Floor path marking'), (846, floor + 1), GREEN, 30, weight=700)
    b.callout(1084, 654, 'ELT', (1084, 390), ORANGE, 30, weight=700)


@diagram('ATPL_070_107')
def pro_070_107(b, t):
    """Five steps lead to line flying; then the same two checks come round, the OPC twice as often: its loop is half as long."""
    wide, step, top, high = 200, 235, 135, 212
    names = (t(('Cours', 'au sol'), ('Ground', 'course')), t(('Urgence', 'et sécurité'), ('Emergency', 'and safety')), t(('Simulateur', 'et OPC'), ('Simulator', 'and OPC')),
             t(('Vol en ligne', 'supervisé'), ('Supervised', 'line flying')), t(('Contrôle', 'en ligne'), ('Line', 'check')))
    colors = (INK, INK, PURPLE, INK, AMBER)
    middles = [30 + wide / 2 + i * step for i in range(5)]
    for i, (x, color, rows) in enumerate(zip(middles, colors, names)):
        b.rect(x - wide / 2, top, wide, high, PANEL, color if color != INK else EDGE, 4, 14)
        b.lines(x, 302, rows, 30, color, weight=700, gap=1.15)
        if i:
            b.arrow(x - wide / 2 - 33, 236, x - wide / 2 - 3, 236, INK, 7, size=22)
    board, safety, device, line, check = middles

    b.rect(board - 66, 152, 132, 84, INK, METAL, 6, 5)
    b.aeroplane(board - 24, 194, .38, 90, GLASS)
    for y in (174, 194, 214):
        b.line(board + 22, y, board + 52, y, GREY, 5)
    b.path(f'M{board - 40} 240L{board - 52} 268M{board + 40} 240L{board + 52} 268', stroke=METAL, width=6)
    extinguisher(b, safety - 44, 206, 2)
    # Life jacket
    for color, thick in ((DARK, 34), (ORANGE, 30)):
        b.path(f'M{safety + 18} 236V186A22 22 0 0 1 {safety + 62} 186V236', stroke=color, width=thick)
    b.line(safety + 3, 224, safety + 77, 224, INK, 7, cap='butt')
    b.rect(safety + 32, 215, 16, 18, METAL, DARK, 2, 3)
    simulator(b, device, 206)
    for side, stripes in ((-1, 4), (1, 3)):
        with b.group(f'translate({line + 44 * side} 266) scale(.62)'):
            pilot(b, 0, 0, stripes)
    clipboard(b, check, 206)

    # The new pilot walks in on the left, flies the line on the right
    walker(b, 116, 676, 190, INK, 1, True)
    b.path('M96 496L89 474Q112 458 146 470L141 496Z', GLASS, INK, 2.5)
    b.path('M95 488L142 488L164 499Q150 504 138 497H96Z', DARK, INK, 2)
    b.circle(133, 478, 5, AMBER)
    b.arrow(board, 440, board, top + high + 6, INK, 8, size=26)
    b.arrow(check, top + high + 4, check, 500, INK, 8, size=26)

    right, level, outer, inner = 1000, 560, 236, 150
    length = 770
    short = ((2 * (length - outer) + math.pi * outer) / 2 - math.pi * inner) / 2 + inner
    for size, tall, color, heads in ((length, outer, AMBER, (.42, .3)), (short, inner, PURPLE, (.5, .5))):
        b.rect(right - size, level - tall / 2, size, tall, 'none', color, 9, tall / 2)
        for share, side, way in ((heads[0], -1, -1), (heads[1], 1, 1)):
            x, y = right - size * share, level + side * tall / 2
            b.poly([(x + 20 * way, y), (x - 16 * way, y - 17), (x - 16 * way, y + 17)], color)
    facing_left(b, 1074, level, .78)
    b.text(1084, 622, t('En ligne', 'On the line'), 30, INK, weight=700)

    clipboard(b, 310, level, .9)
    b.lines(480, level, t(('Contrôle en ligne', 'périodique'), ('Recurrent', 'line check')), 30, AMBER, weight=700)
    simulator(b, 712, level, .78)
    b.lines(862, level, t(('OPC', 'périodique'), ('Recurrent', 'OPC')), 30, PURPLE, weight=700)


@diagram('ATPL_070_108')
def pro_070_108(b, t):
    """Four marks, and bars that start and stop exactly on them."""
    report, off, stop, free, right, ground = 130, 330, 800, 966, 1170, 340
    marks = ((report, t(('Présentation',), ('Reporting',))), (off, t(('Départ', 'du parking'), ('Off-blocks',))), (stop, t(('Moteurs', 'arrêtés'), ('Engines', 'off'))), (free, t(('Fin', 'des tâches'), ('End', 'of duties'))))
    bars = ((off, stop, BLUE, t('Temps de vol', 'Flight time')), (report, stop, AMBER, t('Service de vol (FDP)', 'Flight duty period (FDP)')), (report, free, GREEN, t('Service', 'Duty period')))
    tops = (384, 484, 584)
    b.rect(30, ground, 1140, 10, METAL)
    for x, rows in marks:
        b.lines(x, 172, rows, 30, INK, weight=700, gap=1.15)

    walker(b, report, ground, 116, INK, 1, True)
    parked(b, off, ground, .62)
    parked(b, stop, ground, .62)
    b.curve([(off + 84, 300), (off + 130, 270), ((off + stop) / 2, 236), (stop - 130, 262), (stop - 84, 290)], BLUE, 6, 24, '14 10')
    # Chocks
    for wheel in (-5, 52):
        for side in (-1, 1):
            b.poly([(stop + wheel + 7 * side, ground), (stop + wheel + 21 * side, ground), (stop + wheel + 21 * side, ground - 11)], AMBER)
    sheet(b, free, 284, 74, 96, GREEN)
    b.path('M1096 236A34 34 0 1 0 1120 294A28 28 0 0 1 1096 236Z', AMBER)

    for x, _ in marks:
        b.line(x, ground + 5, x, 688, INK, 5, cap='butt')
    for (start, end, color, name), top in zip(bars, tops):
        b.rect(start, top, end - start, 80, color)
        b.text((off + stop) / 2, top + 41, name, 36, DARK, weight=700)
    b.poly([(free, tops[2]), (right - 30, tops[2]), (right, tops[2] + 40), (right - 30, tops[2] + 80), (free, tops[2] + 80)], NIGHT)
    b.text((free + right - 20) / 2, tops[2] + 41, t('Repos', 'Rest'), 36, INK, weight=700)


@diagram('ATPL_070_109')
def pro_070_109(b, t):
    """One horizontal scale for both views: the descent starts below the point where the path becomes parallel."""
    left, right, track, leave = 40, 1160, 232, 300
    turn, radius, straight = math.radians(30), 150, 160
    bend_x, bend_y = radius * math.sin(turn), radius * (1 - math.cos(turn))
    parallel = leave + 2 * bend_x + straight * math.cos(turn)
    offset = track + 2 * bend_y + straight * math.sin(turn)
    cleared, gap = 490, 54
    between, down = cleared + 2.5 * gap, parallel + 300
    own, traffic = (150, 1082), (508, 946)
    top_fill, side_fill = '#174a70', '#1d3350'
    b.rect(30, 130, 1140, 270, top_fill, radius=14)
    b.rect(30, 412, 1140, 288, side_fill, radius=14)

    # Normal levels, and the gap between two of them
    b.rect(left, cleared + 2 * gap, right - left, gap, '#2a4a70')
    for i in range(4):
        b.line(left, cleared + i * gap, right, cleared + i * gap, MUTED, 2.5, None if i else '14 10')
    b.line(left, track, right, track, MUTED, 3, '14 10')
    b.line(parallel, offset, parallel, cleared, INK, 3, '4 9')

    arc = [(radius * math.sin(turn * i / 6), radius * (1 - math.cos(turn * i / 6))) for i in range(7)]
    aside = [(left, track)] + [(leave + x, track + y) for x, y in arc] + [(parallel - x, offset - y) for x, y in arc[::-1]]
    slope = [(parallel + (down - parallel) * i / 20, cleared + (between - cleared) * (3 - 2 * i / 20) * (i / 20) ** 2) for i in range(21)]
    b.poly(aside, stroke=CYAN, width=8, closed=False)
    b.line(left, cleared, parallel, cleared, CYAN, 8)
    b.line(down, offset, right, offset, CYAN, 8)
    b.line(down, between, right, between, CYAN, 8)
    b.line(parallel, offset, down, offset, AMBER, 8)
    b.poly(slope, stroke=AMBER, width=8, closed=False)
    for y in (offset, cleared):
        b.circle(parallel, y, 11, INK, DARK, 3)

    for x in traffic:
        b.aeroplane(x, track, .4, 90, GHOST)
        with b.group(f'translate({x} {cleared + gap}) scale(.42)'):
            b.path('M-84-10L-122-58H-100L-52-14ZM-120-6C-96-16-80-16-60-16H78C98-16 116-6 120 2C116 12 98 16 78 16H-40C-70 16-100 6-120-6Z', GHOST)
            b.path('M34 6L-34 30H-50L-8 6Z', GHOST, side_fill, 4)
    for x, y, level in zip(own, (track, offset), (cleared, between)):
        b.aeroplane(x, y, .45, 90, INK)
        airliner(b, x, level, .46)

    b.text(56, 162, t('Vue de dessus', 'From above'), 28, MUTED, 'start', 700)
    b.text(56, 438, t('Vue de côté', 'From the side'), 28, MUTED, 'start', 700)
    b.text(730, track - 26, t('Route autorisée', 'Cleared track'), 30, INK, weight=700)
    for y in (track + 52, cleared + gap + 33):
        b.text(traffic[1], y, t('Trafic', 'Traffic'), 30, MUTED, weight=700)
    b.text(770, offset - 30, t('Route décalée', 'Offset track'), 30, CYAN, weight=700)
    b.text(800, cleared - 28, t('Niveau autorisé', 'Cleared level'), 30, INK, weight=700)
    b.text(694, cleared + 1.5 * gap, t('Descente', 'Descent'), 30, AMBER, 'end', 700)
    b.text(480, between, t('Entre deux niveaux habituels', 'Between normal levels'), 30, CYAN, weight=700)
