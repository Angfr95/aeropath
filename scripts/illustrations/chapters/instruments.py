"""Flight and engine instruments: pressures, gauge marks, speeds, compass and gyroscope."""
import math
from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, EDGE, GREEN, GREY, INK, MUTED, ORANGE, PANEL, PURPLE, RED, polar

STATIC, TOTAL = '#4a8ff0', AMBER


@diagram('PPL_AC_004')
def ppl_ac_004(b, t):
    """Three cases on one static line; only one capsule receives the total pressure."""
    y, r, line = 330, 122, 570
    names = t(('Altimètre', 'Variomètre', 'Anémomètre'), ('Altimeter', 'VSI', 'ASI'))
    b.poly([(76, line), (880, line)], stroke=STATIC, width=16, closed=False)
    for x, name in zip((250, 565, 880), names):
        b.line(x, line, x, y + r - 6, STATIC, 16, cap='butt')
        b.circle(x, y, r, '#1c4377', INK, 6)
        b.text(x, 172, name, 36, INK, weight=700)
    b.circle(565, line, 9, STATIC)
    b.line(565, y + r + 8, 565, y + 20, STATIC, 14, cap='butt')
    b.poly([(565, 500), (640, 500), (640, y + 92)], stroke='#9cc4ff', width=4, closed=False)
    b.text(656, 500, t('capillaire', 'capillary'), 30, '#9cc4ff', 'start', 700)
    for x, colour in ((250, GREY), (565, STATIC), (880, TOTAL)):
        for dy in (-13, 13):
            b.rect(x - 74, y + dy - 15, 148, 30, colour, INK, 3, 15)
        b.rect(x - 60, y - 12, 120, 24, colour)
    b.text(250, y, t('vide', 'vacuum'), 30, INK, weight=700)
    b.rect(52, line - 74, 24, 148, '#8fa3b8', INK, 3)
    b.rect(50, line - 8, 28, 16, '#0d1a2e')
    b.text(96, 634, t('prise statique, sur le fuselage', 'static port, on the fuselage'), 30, INK, 'start', 600)
    b.lines(96, 512, t(('pression', 'statique'), ('static', 'pressure')), 30, '#8fc0ff', 'start', 700, 1.15)
    b.poly([(1040, 612), (1060, 612)], stroke=TOTAL, width=16, closed=False)
    b.poly([(952, y), (1052, y), (1052, 612)], stroke=TOTAL, width=16, closed=False)
    b.path('M1044 594H1110Q1132 594 1132 612Q1132 630 1110 630H1044Z', '#8fa3b8', INK, 3)
    b.rect(1108, 605, 26, 14, TOTAL)
    for dy in (-14, 0, 14):
        b.arrow(1184, 612 + dy, 1142, 612 + dy, CYAN, 4, size=13)
    b.text(1150, 668, t('tube de Pitot, face au vent', 'Pitot tube, facing the airflow'), 30, INK, 'end', 600)
    b.lines(1034, 502, t(('pression', 'totale'), ('total', 'pressure')), 30, TOTAL, 'end', 700, 1.15)


@diagram('PPL_AC_008')
def ppl_ac_008(b, t):
    """Tachometer with its four kinds of marks, told apart by texture as well as by colour."""
    cx, cy, r = 400, 428, 256
    at = lambda rpm: -135 + rpm * .09
    spot = lambda rpm, radius: (cx + polar(radius, at(rpm))[0], cy + polar(radius, at(rpm))[1])
    b.circle(cx, cy, r + 14, '#0b1524', '#8fa3b8', 7)
    with b.group(f'translate({cx} {cy})'):
        b.arc(r - 16, at(1900), at(2100), GREEN, 26)
        b.arc(r - 16, at(2300), at(2500), GREEN, 26)
        b.arc(r - 16, at(2100), at(2300), '#5c1d2a', 26)
    for rpm in range(2110, 2300, 28):
        b.line(*spot(rpm - 12, r - 28), *spot(rpm + 14, r - 4), RED, 6, cap='butt')
    for rpm in range(2530, 2690, 48):
        b.circle(*spot(rpm, r - 16), 9, AMBER)
    for rpm in range(0, 3001, 100):
        big = rpm % 500 == 0
        b.line(*spot(rpm, r - 32), *spot(rpm, r - (62 if big else 46)), INK, 5 if big else 2.5)
        if big:
            b.text(*spot(rpm, r - 100), t(f'{rpm:,}'.replace(',', '\u202f'), f'{rpm:,}'), 30, INK, weight=600)
    b.line(*spot(2700, r - 66), *spot(2700, r + 6), RED, 12, cap='butt')
    b.text(cx, cy + 96, t('tr/min', 'rpm'), 32, MUTED, weight=600)
    tip, tail = spot(2400, r - 40), spot(2400, -46)
    b.line(*tail, *tip, '#ffffff', 9)
    b.circle(cx, cy, 20, '#8fa3b8', INK, 3)
    for rpm, y, colour, head, body in (
            (2000, 196, GREEN, t('Arc vert', 'Green arc'), t('plage normale', 'normal range')),
            (2200, 312, RED, t('Arc rouge', 'Red arc'), t('traverser sans rester', 'pass through, do not stay')),
            (2600, 456, AMBER, t('Arc jaune', 'Yellow arc'), t('durée limitée', 'limited time')),
            (2700, 588, RED, t('Trait rouge', 'Red line'), t('limite à ne pas dépasser', 'limit, never exceeded'))):
        px, py = spot(rpm, r + 10 if rpm == 2700 else r - 2)
        b.line(746, y, px, py, colour, 3)
        b.circle(px, py, 6, colour)
        b.text(760, y - 4, head, 40, colour, 'start', 700)
        b.text(760, y + 40, body, 32, INK, 'start')


@diagram('PPL_INS_001')
def ppl_ins_001(b, t):
    """Five speeds in true proportion, with the single correction between two neighbours."""
    base, scale, half = 606, 3.35, 62
    names = t(('Vi', 'Vc', 'EV', 'Vp', 'Vs'), ('IAS', 'CAS', 'EAS', 'TAS', 'GS'))
    uses = t(('piloter', '', '', 'naviguer', 'chronométrer'), ('fly', '', '', 'navigate', 'time'))
    colours = (GREEN, '#5f7894', '#5f7894', CYAN, PURPLE)
    centres = [128 + 236 * i for i in range(5)]
    for x, name, use, speed, colour in zip(centres, names, uses, (88, 90, 90, 99, 84), colours):
        top = base - speed * scale
        b.rect(x - half, top, 2 * half, speed * scale, colour, radius=8)
        b.text(x, top + 34, f'{speed} kt', 36, DARK if colour != '#5f7894' else INK, weight=700)
        b.text(x, base - 40, name, 44, DARK if colour != '#5f7894' else INK, weight=700)
        if use:
            b.text(x, base + 44, use, 32, colour, weight=700)
    b.line(40, base, 1160, base, MUTED, 4)
    steps = (('+2', t(('instrument', 'et position'), ('instrument', 'and position'))), ('0', t(('compressi-', 'bilité'), ('compress-', 'ibility'))),
             ('+9', t(('densité', 'à 5\u202f000 ft'), ('density', 'at 5,000 ft'))), ('−15', t(('vent', 'de face'), ('', 'headwind'))))
    for x, (value, words) in zip(centres, steps):
        middle = x + 118
        b.lines(middle, 162, [w for w in words if w], 30, INK, weight=600)
        b.text(middle, 226, value, 42, AMBER, weight=700)
        b.arrow(middle - 46, 258, middle + 46, 258, AMBER, 7, size=24)


@diagram('PPL_INS_003')
def ppl_ins_003(b, t):
    """Compass rose with the two sectors where the turn must stop early or late."""
    cx, cy, r = 600, 424, 236
    at = lambda degrees, radius: (cx + polar(radius, degrees)[0], cy + polar(radius, degrees)[1])
    b.circle(cx, cy, r, '#0b1524', '#8fa3b8', 6)
    for start, colour in ((-30, BLUE), (150, ORANGE)):
        rim = [at(start + 3 * i, r - 6) for i in range(21)]
        b.poly([(cx, cy)] + rim, colour, opacity=.62)
    for degrees in range(0, 360, 10):
        b.line(*at(degrees, r - 6), *at(degrees, r - (30 if degrees % 30 == 0 else 18)), INK, 5 if degrees % 30 == 0 else 2)
    for degrees, letter in ((0, 'N'), (90, 'E'), (180, 'S'), (270, 'W')):
        b.text(*at(degrees, r - 62), letter, 48, INK, weight=700)
    b.circle(cx, cy + 52, 30, '#c9d8e8', DARK, 3)
    b.line(cx, cy, cx, cy + 52, '#c9d8e8', 8)
    b.circle(cx, cy, 11, AMBER, DARK, 3)
    b.text(852, 176, t('EN RETARD', 'LAGS'), 42, '#8fc0ff', 'start', 700)
    b.lines(852, 246, t(('arrêter AVANT', 'le cap voulu'), ('stop BEFORE', 'the heading')), 34, INK, 'start', 600)
    b.line(842, 186, at(20, r - 2)[0], at(20, r - 2)[1], '#8fc0ff', 3)
    b.text(852, 590, t('EN AVANCE', 'LEADS'), 42, ORANGE, 'start', 700)
    b.lines(852, 654, t(('DÉPASSER', 'le cap voulu'), ('go PAST', 'the heading')), 34, INK, 'start', 600)
    b.line(842, 594, at(160, r - 2)[0], at(160, r - 2)[1], ORANGE, 3)
    for x, anchor in ((854, 'start'), (346, 'end')):
        b.lines(x, cy, t(('erreur', 'de virage : 0'), ('turning', 'error: 0')), 32, MUTED, anchor, 600)
    b.text(330, 214, 'pivot', 34, AMBER, 'end', 700)
    b.line(342, 220, cx - 10, cy - 6, AMBER, 3)
    b.lines(330, 594, t(('centre de gravité,', 'décalé au sud'), ('centre of gravity,', 'offset south')), 32, '#c9d8e8', 'end', 700)
    b.line(342, 580, cx - 28, cy + 62, '#c9d8e8', 3)


@diagram('PPL_INS_004')
def ppl_ins_004(b, t):
    """A thick rotor lying flat: pushed down at the front, it goes down on the right."""
    cx, cy, rx, ry, deep = 600, 396, 350, 132, 74
    rim = lambda degrees, share=1., drop=0.: (cx + share * rx * math.sin(math.radians(degrees)), cy - share * ry * math.cos(math.radians(degrees)) + drop)
    b.line(cx, cy + 40, cx, 676, MUTED, 4, '10 12')
    b.poly([rim(90 + 5 * i, 1, deep) for i in range(37)] + [rim(270 - 5 * i) for i in range(37)], '#5d7590', INK, 3)
    b.poly([rim(5 * i) for i in range(72)], '#9db2c8', INK, 3)
    b.poly([rim(5 * i, .16) for i in range(72)], '#33506f', INK, 3)
    b.line(cx, cy, cx, 214, MUTED, 4, '10 12')
    b.curve([rim(108 + 9 * i, 1, deep / 2) for i in range(17)], CYAN, 11, 40)
    b.text(cx + 24, 650, t('sens de rotation', 'direction of rotation'), 36, CYAN, 'start', 700)
    b.line(cx + 160, 628, *rim(152, 1, deep / 2 + 8), CYAN, 3)
    b.poly([(cx, cy)] + [rim(5 * i, .62) for i in range(19)], AMBER, opacity=.45)
    b.curve([rim(5 * i, .62) for i in range(1, 18)], '#7a4a00', 7, 30)
    b.text(*rim(46, .4), '90°', 42, DARK, weight=700)
    b.arrow(cx - 44, 158, cx - 44, 276, RED, 17, size=48)
    b.text(cx - 84, 196, t('1. force appliquée', '1. applied force'), 38, RED, 'end', 700)
    b.arrow(cx + rx - 12, 272, cx + rx - 12, 404, BLUE, 17, size=48)
    b.lines(cx + rx - 12, 206, t(('2. effet :', 'ce bord s’abaisse'), ('2. effect:', 'this edge goes down')), 38, '#8fc0ff', weight=700)
    b.text(cx + 24, 240, t('avant', 'front'), 34, INK, 'start', 600)
    b.text(cx + rx + 26, cy + 30, t('droite', 'right'), 34, INK, 'start', 600)


def cross(b, x, y, half=22):
    """Red cross on a blocked opening."""
    b.line(x - half, y - half, x + half, y + half, RED, 9)
    b.line(x - half, y + half, x + half, y - half, RED, 9)


@diagram('PPL_AC_005')
def ppl_ac_005(b, t):
    """A two-way switch decides which receiver moves the HSI needle and the autopilot."""
    cx, cy, r = 722, 412, 174
    for top, colour, name, body in ((196, GREEN, 'GNSS', t('écart en NM', 'deviation in NM')), (516, '#7d8da0', 'VOR (VLOC)', t('écart en degrés', 'deviation in degrees'))):
        b.rect(30, top, 316, 116, PANEL, colour, 5, 14)
        b.text(188, top + 40, name, 38, colour if colour == GREEN else INK, weight=700)
        b.text(188, top + 84, body, 30, INK)
    b.poly([(346, 254), (416, 254), (416, 352)], stroke=GREEN, width=9, closed=False)
    b.poly([(346, 574), (416, 574), (416, 530)], stroke='#7d8da0', width=9, closed=False)
    b.line(416, 500, 416, 472, '#7d8da0', 9)
    b.line(478, cy, 420, 362, GREEN, 13)
    for x, y, colour in ((416, 356, GREEN), (416, 468, '#7d8da0'), (478, cy, INK)):
        b.circle(x, y, 13, colour, DARK, 3)
    b.text(434, 306, 'source', 34, INK, 'start', 700)
    b.arrow(478, cy, cx - r - 4, cy, GREEN, 9, size=28)
    b.circle(cx, cy, r, '#0b1524', '#8fa3b8', 6)
    at = lambda degrees, radius: (cx + polar(radius, degrees)[0], cy + polar(radius, degrees)[1])
    for i in range(36):
        b.line(*at(10 * i, r - 4), *at(10 * i, r - (24 if i % 3 == 0 else 14)), INK, 4 if i % 3 == 0 else 2)
    for i, name in enumerate(('090', '12', '15', 'S', '21', '24', 'W', '30', '33', 'N', '3', '6')):
        if i % 3 == 0:
            b.text(*at(30 * i, r - 46), name, 32, INK, weight=700)
    for dot in (-70, -35, 35, 70):
        b.circle(cx + dot, cy, 6, 'none', INK, 3)
    b.line(cx, cy + 100, cx, cy + 66, GREEN, 8)
    b.arrow(cx, cy - 64, cx, cy - 106, GREEN, 8, size=26)
    b.line(cx + 38, cy - 58, cx + 38, cy + 58, GREEN, 9)
    b.aeroplane(cx, cy + 4, .34, 0, AMBER)
    b.text(cx, 196, 'HSI', 38, INK, weight=700)
    b.arrow(cx + r + 6, cy, 960, cy, GREEN, 9, size=30)
    b.rect(962, cy - 92, 208, 184, PANEL, GREEN, 5, 14)
    b.lines(1066, cy, t(('pilote', 'automatique,', 'mode NAV'), ('autopilot,', 'NAV mode')), 29, INK, weight=700)


@diagram('PPL_INS_002')
def ppl_ins_002(b, t):
    """Four sources on the left, six instruments on the right: wrong together means one source."""
    sources = ((t('Pitot', 'Pitot tube'), AMBER, 176, (0,)), (t('prise statique', 'static port'), BLUE, 292, (0, 1, 2)),
               (t('dépression', 'vacuum'), CYAN, 420, (3, 4)), (t('électricité', 'electricity'), GREEN, 540, (5,)))
    dials = t(('anémomètre', 'altimètre', 'variomètre', 'horizon', 'conservateur de cap', 'coordinateur de virage'),
              ('airspeed indicator', 'altimeter', 'vertical speed', 'attitude indicator', 'heading indicator', 'turn coordinator'))
    row = lambda i: 162 + 78 * i
    for name, colour, y, targets in sources:
        for i in targets:
            shift = 9 if name == sources[1][0] and i == 0 else -7 if i == 0 else 0
            b.path(f'M330 {y}C470 {y} 520 {row(i) + shift} 688 {row(i) + shift}', stroke=colour, width=7)
        b.rect(30, y - 38, 300, 76, PANEL, colour, 5, 14)
        b.text(180, y, name, 36, colour if colour != BLUE else '#8fc0ff', weight=700)
    for i, name in enumerate(dials):
        b.circle(720, row(i), 32, '#0b1524', INK, 5)
        b.line(720, row(i), *(p + q for p, q in zip((720, row(i)), polar(22, 50 + 40 * i))), INK, 5)
        b.text(772, row(i), name, 34, INK, 'start', 600)
    b.line(30, 604, 1170, 604, EDGE, 4, '14 12')
    b.text(180, 654, t('sans source', 'no source'), 36, MUTED, weight=700)
    b.circle(720, 654, 32, '#0b1524', MUTED, 5)
    b.text(720, 654, 'N', 30, INK, weight=700)
    b.text(772, 654, t('compas', 'compass'), 34, INK, 'start', 600)
    b.rect(950, 634, 92, 40, '#0b1524', MUTED, 5, 20)
    b.circle(996, 654, 13, INK)
    b.text(1060, 654, t('bille', 'ball'), 34, INK, 'start', 600)


@diagram('PPL_INS_005')
def ppl_ins_005(b, t):
    """Three blockages during the same 300 ft climb at 90 kt, and what the airspeed indicator shows."""
    b.side_aeroplane(330, 178, .62, 14, INK, gear=False)
    b.arrow(424, 192, 520, 160, CYAN, 6, size=22)
    b.text(548, 164, '+300 ft', 36, CYAN, 'start', 700)
    b.text(700, 164, t('vitesse réelle : 90 kt', 'real speed: 90 kt'), 36, GREEN, 'start', 700)
    heads = t((('statique bouchée',), ('Pitot et drain', 'bouchés'), ('Pitot bouché,', 'drain libre')), (('static blocked',), ('Pitot and drain', 'blocked'), ('Pitot blocked,', 'drain clear')))
    for i, (x, head, reading) in enumerate(zip((210, 600, 990), heads, (44, 120, 0))):
        b.rect(x - 180, 216, 360, 484, PANEL, EDGE, 2, 14)
        b.lines(x, 266, head, 34, INK, weight=700, gap=1.15)
        tube, y = x - 118, 356
        b.path(f'M{tube} {y - 20}H{tube + 150}V{y + 20}H{tube}Q{tube - 14} {y} {tube} {y - 20}Z', AMBER, INK, 3)
        b.rect(tube - 8, y - 9, 80, 18, '#7a5200')
        b.rect(tube + 92, y + 8, 14, 16, '#0d1a2e')
        b.rect(x + 92, y - 32, 18, 64, BLUE, INK, 3)
        b.circle(x + 92, y, 8, '#0d1a2e')
        if i == 0:
            cross(b, x + 98, y)
        else:
            cross(b, tube, y)
        if i == 1:
            cross(b, tube + 99, y + 20, 15)
        if i == 2:
            for dx in (-14, 0, 14):
                b.arrow(tube + 99 + dx * .4, y + 24, tube + 99 + dx, y + 62, CYAN, 4, size=13)
        cx, cy, r = x, 562, 112
        angle = lambda speed: -140 + speed * 280 / 160
        b.circle(cx, cy, r, '#0b1524', '#8fa3b8', 6)
        for speed in range(0, 161, 20):
            dx, dy = polar(1, angle(speed))
            b.line(cx + dx * (r - 6), cy + dy * (r - 6), cx + dx * (r - 24), cy + dy * (r - 24), INK, 4)
        dx, dy = polar(1, angle(90))
        b.line(cx + dx * (r + 12), cy + dy * (r + 12), cx + dx * (r - 28), cy + dy * (r - 28), GREEN, 9, cap='butt')
        dx, dy = polar(1, angle(reading))
        b.line(cx, cy, cx + dx * (r - 24), cy + dy * (r - 24), RED, 9)
        b.circle(cx, cy, 12, '#8fa3b8', INK, 3)
        b.text(cx + (0 if reading else 30), cy + 52, f'{reading} kt', 34, '#ff9aa6', weight=700)
        if reading:
            top, low = (cy - 44, cy + 44) if reading < 90 else (cy + 44, cy - 44)
            b.arrow(cx + 148, top, cx + 148, low, RED, 9, size=30)


@diagram('PPL_INS_006')
def ppl_ins_006(b, t):
    """One screen fed by two units: attitude and heading in blue, speed and altitude in orange."""
    b.rect(312, 172, 576, 412, '#05090f', '#8fa3b8', 7, 18)
    cx = 600
    window = b.clip('<rect x="444" y="190" width="312" height="196"/>')
    with b.group(clip=window):
        b.rect(444, 190, 312, 110, '#2f7fd6')
        b.rect(444, 296, 312, 92, '#8a5a2b')
        b.line(444, 296, 756, 296, INK, 4)
        for i, half in ((-2, 46), (-1, 26), (1, 26), (2, 46)):
            b.line(cx - half, 296 + 28 * i, cx + half, 296 + 28 * i, INK, 3)
    b.poly([(cx - 70, 300), (cx - 26, 300), (cx - 14, 314)], stroke=AMBER, width=8, closed=False)
    b.poly([(cx + 70, 300), (cx + 26, 300), (cx + 14, 314)], stroke=AMBER, width=8, closed=False)
    b.circle(cx, 300, 6, AMBER)
    rose = b.clip('<rect x="444" y="392" width="312" height="176"/>')
    with b.group(clip=rose):
        b.circle(cx, 528, 108, '#111c2b', INK, 4)
        for i in range(36):
            (x1, y1), (x2, y2) = polar(104, 10 * i), polar(84 if i % 3 == 0 else 94, 10 * i)
            b.line(cx + x1, 528 + y1, cx + x2, 528 + y2, INK, 3)
        b.aeroplane(cx, 534, .4, 0, INK)
    b.text(cx, 470, '270', 34, INK, weight=700)
    for x, values, value in ((378, ('110', '100', '90', '80'), '95'), (822, ('2500', '2400', '2200', '2100'), '2300')):
        b.rect(x - 54, 190, 108, 230, '#1b2a3d', ORANGE, 6, 6)
        for y, label in zip((216, 262, 348, 394), t([v if len(v) < 4 else v[0] + '\u202f' + v[1:] for v in values], [v if len(v) < 4 else v[0] + ',' + v[1:] for v in values])):
            b.text(x, y, label, 26, MUTED)
        b.rect(x - 54, 282, 108, 46, '#05090f', INK, 3)
        b.text(x, 305, value if len(value) < 4 else t('2\u202f300', '2,300'), 32, INK, weight=700)
    b.rect(441, 187, 318, 384, 'none', BLUE, 7, 6)
    b.rect(30, 428, 236, 150, PANEL, BLUE, 5, 14)
    b.lines(148, 503, t(('AHRS :', 'assiette', 'et cap'), ('AHRS:', 'attitude', 'and heading')), 34, '#8fc0ff', weight=700, gap=1.2)
    b.line(266, 503, 440, 503, BLUE, 8)
    b.rect(934, 230, 236, 150, PANEL, ORANGE, 5, 14)
    b.lines(1052, 305, t(('ADC :', 'vitesse', 'et altitude'), ('ADC:', 'airspeed', 'and altitude')), 34, ORANGE, weight=700, gap=1.2)
    b.line(934, 305, 880, 305, ORANGE, 8)
    b.poly([(1052, 230), (1052, 146), (378, 146), (378, 186)], stroke=ORANGE, width=8, closed=False)
    b.text(600, 646, t('croix rouges sur une couleur : cette centrale est en panne', 'red crosses on one colour: that unit has failed'), 36, '#ff9aa6', weight=700)
