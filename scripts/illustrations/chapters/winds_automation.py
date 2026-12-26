"""Local winds, jet stream, water and stability, then the gyro compass, the autopilot modes and the FMS."""
import math

from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, GREEN, GREY, GROUND, INK, MUTED, PANEL, RED, polar

SKY, SEA, SOIL = '#2f6d9f', '#1d4f80', '#6b5a35'
WARM, COOL = '#ffb3bc', '#a9ccff'
METAL, CASE, GLASS = '#9db2c8', '#2a3b50', '#0b1220'
PINK, ARMED = '#ff8ae0', '#6fb1ff'


@diagram('ATPL_050_106')
def pro_050_106(b, t):
    """Cool sea air slides under the warm land air: their limit is the front, the loop closes aloft."""
    ground, lid, coast = 585, 395, 560
    b.rect(30, 130, 1140, ground - 130, SKY)
    b.rect(30, ground, coast - 30, 700 - ground, SEA)
    b.poly([(coast - 30, 700), (coast, ground), (1170, ground), (1170, 700)], SOIL)
    front = [(900, ground), (880, 520), (846, 452), (795, lid)]
    b.poly([(30, ground), (30, lid)] + front[::-1], BLUE, opacity=.5)
    b.curve([(70, 490), (70, lid + 2)], CYAN, 5, 20)
    b.curve([(70, 490), (70, ground - 2)], CYAN, 5, 20)
    b.lines(92, 490, t(('1 000 à', '2 000 ft'), ('1,000 to', '2,000 ft')), 30, CYAN, 'start', 700)
    b.arrow(255, 535, 850, 535, COOL, 26, size=60)
    b.text(540, 460, t('Brise de mer, 10 à 15 kt', 'Sea breeze, 10 to 15 kt'), 32, INK, weight=700)
    for x in (0, 68):
        b.curve([(945 + x, 565), (925 + x, 490), (872 + x, 392)], RED, 12, 36)
    b.lines(1160, 450, t(('Air chaud', 'ascendant'), ('Rising', 'warm air')), 30, WARM, 'end', 700)
    b.cloud(880, 335, 1.6, '#dfe8f2')
    b.curve(front, INK, 8)
    b.callout(600, 335, t('Front de brise', 'Sea-breeze front'), (822, 422), INK, 30, weight=700)
    b.curve([(760, 262), (640, 245), (300, 245), (190, 262), (128, 310), (112, 380)], COOL, 5, 24)
    b.curve([(330, 247), (260, 268), (222, 315), (212, 380)], COOL, 5, 24)
    b.text(500, 205, t('Courant de retour', 'Return flow'), 30, COOL, weight=700)
    for angle in range(0, 360, 45):
        (x1, y1), (x2, y2) = polar(50, angle), polar(66, angle)
        b.line(1085 + x1, 210 + y1, 1085 + x2, 210 + y2, AMBER, 6)
    b.circle(1085, 210, 40, AMBER)
    b.text(290, 645, t('Mer fraîche', 'Cool sea'), 36, COOL, weight=700)
    b.text(870, 645, t('Terre chaude', 'Warm land'), 36, AMBER, weight=700)


@diagram('ATPL_050_107')
def pro_050_107(b, t):
    """The stable layer lifted by the mountain falls behind it, then oscillates at fixed places."""
    peak, wave, first, ground = 480, 270, 790, 660

    def flow(base, lift, swing):
        """Height of a streamline: rise to the peak, then damped waves whose crests stay one wavelength apart."""
        nodes = [(250, base), (peak, base - lift)] + [
            (first - wave / 2 + i * wave / 2, base + (-1) ** i * swing * .94 ** i) for i in range(5)]
        points = []
        for (x1, y1), (x2, y2) in zip(nodes, nodes[1:]):
            points += [(x1 + (x2 - x1) * i / 12, y1 + (y2 - y1) * (1 - math.cos(math.pi * i / 12)) / 2) for i in range(12)]
        return [p for p in points if p[0] <= 1165]

    b.rect(30, 130, 1140, ground - 130, '#24557f')
    low, middle, high = flow(440, 75, 50), flow(345, 60, 50), flow(245, 40, 34)
    b.poly([(30, 345)] + middle + low[::-1] + [(30, 440)], INK, opacity=.2)
    b.poly([(262, ground), (330, 590), (410, 480), (455, 424), (peak, 408), (505, 424), (545, 470), (620, 585), (690, ground)], '#1a2432')
    b.rect(30, ground, 1140, 40, GROUND)
    for line in (low, middle, high):
        b.curve(line, COOL, 6, 26)
    b.path('M392 424C420 384 470 372 510 380C552 388 584 416 592 440C560 424 520 420 480 422C440 424 410 428 392 424Z', '#e6eef7')
    b.path('M712 268C744 226 836 226 868 268C832 290 748 290 712 268Z', '#e6eef7')
    for y, length in ((440, 75), (345, 130), (245, 190)):
        b.arrow(44, y, 44 + length, y, INK, 9, size=28)
    b.text(40, 393, t('Couche stable', 'Stable layer'), 28, INK, 'start', 700)
    b.lines(40, 515, t(('Vent croissant', 'avec l’altitude'), ('Wind increasing', 'with altitude')), 28, INK, 'start', 700)
    b.callout(326, 472, t('Chapeau', 'Cap cloud'), (408, 418), INK, 28, weight=700)
    b.callout(880, 165, t('Lenticulaire', 'Lenticular cloud'), (800, 250), INK, 30, weight=700)
    b.arrow(572, 192, 572, 478, RED, 16, size=44)
    b.text(572, 163, t('Descente', 'Sinking air'), 30, WARM, weight=700)
    b.arrow(722, 535, 722, 318, GREEN, 16, size=44)
    b.text(708, 565, t('Montée', 'Rising air'), 30, GREEN, weight=700)
    for x in (first, first + wave):
        b.line(x, 412, x, 562, AMBER, 3, '8 8')
    b.measure(first, 545, first + wave, 545, '', AMBER)
    b.lines(first + wave / 2, 600, (t('Longueur d’onde', 'Wavelength'), t('3 à 15 NM', '3 to 15 NM')), 30, AMBER, weight=700)


@diagram('ATPL_050_108')
def pro_050_108(b, t):
    """A flat tube of wind swept along a wavy path, seen in perspective with its cut end."""
    across, up = (125, -84), (0, 26)
    path = [(235 + 640 * i / 40, 478 + 22 * math.sin(2 * math.pi * i / 40)) for i in range(41)]

    def edge(share, side, away=0):
        """Outline of the swept section: its farthest point on one side of the local direction of the path."""
        points = []
        for i, (x, y) in enumerate(path):
            (x1, y1), (x2, y2) = path[max(0, i - 1)], path[min(40, i + 1)]
            normal = y2 - y1, x1 - x2
            a, c = (v[0] * normal[0] + v[1] * normal[1] for v in (across, up))
            size = side * share / math.hypot(a, c)
            points.append((x + size * (a * across[0] + c * up[0]), y + size * (a * across[1] + c * up[1]) + away))
        return points

    b.poly([(70, 322), (900, 322), (1130, 168), (300, 168)], '#dfe8f2', INK, 3, opacity=.38)
    b.text(600, 245, 'Tropopause', 34, INK, weight=700)
    for share, color, opacity in ((1, BLUE, .4), (.66, '#6fa8f5', .5), (.33, '#d5e8ff', .75)):
        b.poly(edge(share, 1) + edge(share, -1)[::-1], color, opacity=opacity)
    x, y = path[-1]
    for share, color in ((1, '#2c5fa8'), (.66, '#6fa8f5'), (.33, '#e8f3ff')):
        turns = [math.radians(a) for a in range(0, 360, 8)]
        b.poly([(x + share * across[0] * math.cos(a), y + share * (across[1] * math.cos(a) + up[1] * math.sin(a))) for a in turns],
               color, INK if share == 1 else 'none', 2.5)
    b.curve(path[3:38], '#10203a', 10, 36)
    with b.group('translate(560 362)'):
        b.path('M-46-4L-54-22L-42-22L-28-7L34-7Q48-6 52 1Q46 7 34 7L-30 6Z', INK)
        b.path('M4 1L-22 15L-12 15L20 3Z', METAL)
    b.callout(1018, 344, t('Cœur : vent maximal', 'Core: maximum wind'), (752, 458), '#d5e8ff', 30, weight=700)
    b.line(1012, 446, 962, 426, '#8fbcff', 2.5)
    b.circle(962, 426, 5, '#8fbcff')
    b.lines(1022, 458, t(('Au moins', '60 kt'), ('At least', '60 kt')), 28, '#8fbcff', 'start', 700)
    b.measure(82, 546, 324, 383, '', AMBER)
    b.lines(36, 392, t(('Largeur :', 'centaines de NM'), ('Width:', 'hundreds of NM')), 28, AMBER, 'start', 700)
    along = edge(1, -1, 34)
    b.curve(along[20::-1], AMBER, 3.5, 16)
    b.curve(along[20:], AMBER, 3.5, 16)
    b.text(430, 652, t('Longueur : milliers de NM', 'Length: thousands of NM'), 30, AMBER, weight=700)
    b.arrow(x, y - 92, x, y - up[1] - 3, AMBER, 5, size=18)
    b.arrow(x, y + 106, x, y + up[1] + 3, AMBER, 5, size=18)
    b.lines(x + 22, y + 88, t(('Épaisseur :', 'milliers de pieds'), ('Depth:', 'thousands of feet')), 28, AMBER, 'start', 700)


def crystal(b, x, y, radius, color=INK):
    """Six-armed snow crystal."""
    for turn in range(0, 360, 60):
        tip, fork = polar(radius, turn), polar(radius * .58, turn)
        b.line(x, y, x + tip[0], y + tip[1], color, radius * .13)
        for side in (-40, 40):
            twig = polar(radius * .34, turn + side)
            b.line(x + fork[0], y + fork[1], x + fork[0] + twig[0], y + fork[1] + twig[1], color, radius * .11)


def drop(b, x, y, radius, color=BLUE):
    """Water drop centred on its round part."""
    b.path(f'M{x} {y - 1.9 * radius}C{x + .5 * radius} {y - radius} {x + radius} {y - .6 * radius} {x + radius} {y}'
           f'A{radius} {radius} 0 0 1 {x - radius} {y}C{x - radius} {y - .6 * radius} {x - .5 * radius} {y - radius} {x} {y - 1.9 * radius}Z', color, INK, 2.5)


@diagram('ATPL_050_109')
def pro_050_109(b, t):
    """Three states, and an arrow each way between any two of them."""
    states = ice, water, vapour = (180, 588), (1020, 588), (600, 235)
    radius, gap = 104, 17
    for start, end in ((ice, vapour), (vapour, ice), (water, vapour), (vapour, water), (ice, water), (water, ice)):
        angle = math.atan2(end[1] - start[1], end[0] - start[0])
        away, reach = (-gap * math.sin(angle), gap * math.cos(angle)), radius + 14
        b.arrow(start[0] + reach * math.cos(angle) - away[0], start[1] + reach * math.sin(angle) - away[1],
                end[0] - reach * math.cos(angle) - away[0], end[1] - reach * math.sin(angle) - away[1], METAL, 9, size=30)
    for x, y in states:
        b.circle(x, y, radius, '#1b3a5c', INK, 4)
    crystal(b, ice[0], ice[1] - 26, 50)
    drop(b, water[0], water[1] - 24, 30)
    for dx, dy in ((-62, -14), (-30, -58), (4, -20), (34, -66), (64, -22), (-24, 62), (30, 66)):
        b.circle(vapour[0] + dx, vapour[1] + dy, 8, CYAN)
    b.text(ice[0], ice[1] + 56, t('Glace', 'Ice'), 32, INK, weight=700)
    b.text(water[0], water[1] + 38, t('Eau liquide', 'Liquid water'), 28, INK, weight=700)
    b.text(vapour[0], vapour[1] + 24, t('Vapeur', 'Vapour'), 32, INK, weight=700)
    for x, y, anchor, name in ((340, 362, 'end', 'Sublimation'), (398, 456, 'start', t('Dépôt', 'Deposition')), (860, 362, 'start', 'Condensation'),
                               (802, 456, 'end', t('Évaporation', 'Evaporation')), (600, 535, 'middle', t('Fusion', 'Melting')), (600, 650, 'middle', t('Congélation', 'Freezing'))):
        b.text(x, y, name, 32, AMBER, anchor, 700)

    # One everyday example beside each change: snow in the sun, hoar frost, cloud, drying puddle, icicles, frozen drop.
    b.circle(110, 215, 26, AMBER)
    for turn in range(0, 360, 45):
        (x1, y1), (x2, y2) = polar(34, turn), polar(46, turn)
        b.line(110 + x1, 215 + y1, 110 + x2, 215 + y2, AMBER, 5)
    b.path('M150 315Q180 272 215 278Q240 248 272 272Q312 278 330 315Z', INK)
    b.path('M480 420Q512 356 588 364Q580 426 480 420Z', '#4f8a5b', INK, 2.5)
    for x, y in ((512, 405), (539, 390), (566, 378)):
        crystal(b, x, y, 13)
    b.cloud(1000, 275, 1.15, '#dfe8f2')
    b.path('M622 414Q612 400 650 398Q690 390 712 400Q736 410 706 420Q654 430 622 414Z', BLUE, INK, 2.5)
    for x in (644, 670, 696):
        b.curve([(x, 388), (x + 5, 378), (x - 5, 366), (x, 354)], CYAN, 4)
    b.path('M430 500H520L510 524L500 502L486 542L472 502L460 530L450 502L440 516Z', '#d5e8ff')
    drop(b, 486, 556, 6)
    drop(b, 470, 660, 24, '#d5e8ff')
    crystal(b, 470, 660, 18, BLUE)


def thermometer(b, x, y, level, color):
    """Bulb thermometer 120 pixels high, filled up to a level between 0 and 1."""
    b.rect(x - 11, y - 60, 22, 104, '#10203a', INK, 3, 11)
    b.circle(x, y + 46, 18, color, INK, 3)
    b.rect(x - 6, y + 38 - 88 * level, 12, 88 * level, color, radius=5)


@diagram('ATPL_050_110')
def pro_050_110(b, t):
    """The lifted parcel is compared with the air at its own level: colder sinks, warmer rises."""
    start, lifted, outside, width = 595, 385, .5, 330
    b.arrow(62, 660, 62, 215, MUTED, 5, size=22)
    b.text(36, 185, 'Altitude', 28, MUTED, 'start', 700)
    for column, (name, level, color, words) in enumerate((
            ('Stable', .08, BLUE, COOL), (t('Indifférent', 'Indifferent'), outside, METAL, INK), (t('Instable', 'Unstable'), .94, RED, WARM))):
        left = 178 + column * (width + 6)
        x, beside = left + 116, left + 246
        b.rect(left, 135, width - 6, 560, '#1c4263', radius=14)
        b.text(left + width / 2, 172, name, 38, words, weight=700)
        b.line(left, start, left + width - 6, start, MUTED, 3, '10 9')
        b.circle(x, start, 50, '#1c4263', color, 4)
        b.line(x, start - 54, x, lifted + 84, MUTED, 4, '3 11')
        b.circle(x, lifted, 78, color, INK, 4)
        thermometer(b, x, lifted, level, AMBER)
        thermometer(b, beside, lifted, outside, AMBER)
        b.text(left + 12, lifted - 98, t('Bulle', 'Parcel'), 26, INK, 'start', 600)
        b.text(beside - 8, lifted - 98, t('Air voisin', 'Surroundings'), 26, INK, weight=600)
        if color == BLUE:
            b.arrow(x, lifted + 82, x, start - 56, INK, 16, size=44)
        if color == RED:
            b.arrow(x, lifted - 82, x, 205, INK, 16, size=44)
    b.text(166, start, t('Départ', 'Start'), 28, INK, 'end', 700)


@diagram('ATPL_022_109')
def pro_022_109(b, t):
    """The gyro drives the card; only its slow correction comes from the wing tip."""
    top, low, error, gyro, card = 250, 510, 500, 785, 1060
    b.aeroplane(190, 550, 1.7, 0, '#2f4d70')
    tip = 190 - 80 * 1.7, 550 + 22 * 1.7
    b.circle(*tip, 11, stroke=CYAN, width=4)
    b.line(tip[0] - 10, tip[1] - 6, 58, top + 22, CYAN, 2.5)
    b.line(tip[0] + 10, tip[1] - 6, 140, top + 44, CYAN, 2.5)
    b.circle(110, top, 54, '#10203a', CYAN, 8)
    for turn in (0, 120, 240):
        (x1, y1), (x2, y2) = polar(8, turn), polar(42, turn)
        b.line(110 + x1, top + y1, 110 + x2, top + y2, CYAN, 10)
    b.text(36, 160, t('Vanne de flux', 'Flux valve'), 28, CYAN, 'start', 700)
    # Switch closed on SLAVE.
    b.line(168, top, 250, top, CYAN, 7)
    b.line(250, top, 336, top, INK, 9)
    b.arrow(340, top, error - 60, top, CYAN, 7, size=26)
    for x, y in ((250, top), (340, top), (326, top + 52)):
        b.circle(x, y, 9, DARK, INK, 4)
    b.text(300, top - 34, 'SLAVE', 28, INK, weight=700)
    b.text(346, top + 54, 'DG', 28, MUTED, 'start', 700)

    b.circle(error, top, 56, '#10203a', INK, 5)
    for turn, color in ((-4, GREEN), (32, CYAN)):
        (x1, y1), (x2, y2) = polar(-30, turn), polar(44, turn)
        b.arrow(error + x1, top + y1, error + x2, top + y2, color, 6, size=20)
    b.text(error, 160, t('Écart', 'Difference'), 30, INK, weight=700)
    b.arrow(error + 60, top, 632, top, AMBER, 7, size=26)
    b.poly([(636, top - 52), (636, top + 52), (728, top)], AMBER)
    b.curve([(732, top), (765, top + 10), (gyro - 4, top + 42), (gyro, top + 90), (gyro, low - 90)], AMBER, 7, 26)
    b.text(790, 160, t('Amplificateur de précession', 'Precession amplifier'), 28, AMBER, weight=700)

    # Rotor on a level axis: its edge is a band between two ellipses.
    b.line(gyro - 88, low, gyro + 88, low, GREEN, 10)
    b.path(f'M{gyro - 20} {low - 74}H{gyro + 20}A26 74 0 0 1 {gyro + 20} {low + 74}H{gyro - 20}Z', '#7d93ab', DARK, 3)
    b.add(f'<ellipse cx="{gyro - 20}" cy="{low}" rx="26" ry="74" fill="#c9d8e8" stroke="{DARK}" stroke-width="3"/>')
    b.line(gyro - 88, low, gyro - 20, low, GREEN, 10)
    b.text(gyro, low + 118, t('Gyroscope', 'Gyro unit'), 30, GREEN, weight=700)
    b.curve([(gyro - 100, low), (error + 60, low), (error + 14, low - 14), (error, low - 60), (error, top + 60)], GREEN, 7, 26)
    b.arrow(gyro + 100, low, card - 96, low, GREEN, 7, size=26)
    b.figure('heading', {'hdg': 40}, card, low, 180, 180, t)
    b.text(card, low + 118, t('Rose de cap', 'Compass card'), 30, INK, weight=700)
    b.arrow(card, low - 96, card, 352, GREEN, 7, size=26)
    b.lines(card - 24, 304, ('RMI', t('Pilote automatique', 'Autopilot')), 28, INK, weight=700)

    b.line(error + 40, top + 40, 580, 338, MUTED, 3)
    b.rect(580, 330, 100, 46, '#0b1220', INK, 3, 8)
    b.line(630, 368, 646, 338, INK, 5)
    b.text(630, 405, t('Synchronisation', 'Annunciator'), 28, INK, weight=600)


@diagram('ATPL_022_111')
def pro_022_111(b, t):
    """The heading mode flies the aeroplane until the armed localiser mode takes over in the turn."""
    axis, slope, radius, meet = 270, math.radians(35), 330, 690
    back = radius * math.tan(slope / 2)
    entry = meet - back * math.cos(slope), axis + back * math.sin(slope)
    turn = [(entry[0] + radius * (math.sin(slope) - math.sin(a)), axis + radius * (1 - math.cos(a)))
            for a in (slope * (1 - i / 14) for i in range(15))]
    on_heading = lambda run: (entry[0] - run * math.cos(slope), entry[1] + run * math.sin(slope))
    b.line(40, axis, 960, axis, CYAN, 4, '22 14')
    b.rect(965, axis - 30, 200, 60, GREY, INK, 3)
    for i in range(4):
        b.line(976, axis - 21 + i * 14, 1000, axis - 21 + i * 14, INK, 5, cap='butt')
    b.line(1020, axis, 1150, axis, INK, 4, '20 14', 'butt')
    b.line(*on_heading(520), *entry, AMBER, 6)
    b.curve(turn, AMBER, 6)
    b.line(*turn[-1], 955, axis, AMBER, 6)
    for number, (x, y), heading, card, engaged, armed in (
            (1, on_heading(300), 55, (590, 570), 'HDG', 'LOC'), (2, turn[7], 72.5, (725, 415), 'LOC', ''), (3, (865, axis), 90, (980, 415), 'LOC', '')):
        b.line(x, y, *card, MUTED, 3)
        b.aeroplane(x, y, .5, heading)
        b.rect(card[0] - 75, card[1] - 52, 150, 104, GLASS, METAL, 3, 8)
        b.text(card[0], card[1] - 24, engaged, 36, GREEN, weight=700)
        b.text(card[0], card[1] + 26, armed, 32, ARMED, weight=600)
        b.marker(card[0] - 75, card[1] - 52, str(number))
    b.text(680, 546, t('Engagé', 'Engaged'), 32, GREEN, 'start', 700)
    b.text(680, 596, t('Armé', 'Armed'), 32, ARMED, 'start', 700)
    b.text(725, 492, 'Capture', 30, INK, weight=700)
    b.text(980, 492, t('Maintien', 'Hold'), 30, INK, weight=700)
    b.callout(200, 420, t('Cap d’interception', 'Intercept heading'), on_heading(430), AMBER, 30, weight=700)
    b.text(1065, axis - 58, t('Piste', 'Runway'), 30, INK, weight=700)
    b.text(60, axis - 34, t('Axe du LOC', 'Localiser course'), 30, CYAN, 'start', 700)


@diagram('ATPL_022_112')
def pro_022_112(b, t):
    """The top strip says which modes fly; the crossed bars say where to put the nose and the wings."""
    left, right, top, strip, bottom = 220, 980, 205, 325, 690
    x, y, cell = (left + right) / 2, 515, (right - left) / 4
    b.rect(left - 14, top - 14, right - left + 28, bottom - top + 24, CASE, METAL, 3, 20)
    b.rect(left, strip, right - left, y - strip, '#2f7fc4')
    b.rect(left, y, right - left, bottom - y, '#7a5230')
    b.line(left, y, right, y, INK, 4, cap='butt')
    for step in (-2, -1, 1, 2):
        half = 34 if step % 2 else 58
        b.line(x - half, y + step * 58, x + half, y + step * 58, INK, 3)
    b.rect(left, top, right - left, strip - top, GLASS)
    for i in range(1, 4):
        b.line(left + i * cell, top + 8, left + i * cell, strip - 8, METAL, 3)
    for side in (-1, 1):
        b.poly([(x + side * 165, y - 8), (x + side * 300, y - 8), (x + side * 300, y + 8), (x + side * 181, y + 8), (x + side * 181, y + 30), (x + side * 165, y + 30)], '#ffd21f', DARK, 3)
    b.rect(x - 10, y - 10, 20, 20, '#ffd21f', DARK, 3)
    b.line(x - 140, y, x + 140, y, PINK, 9)
    b.line(x, y - 140, x, y + 140, PINK, 9)

    for i, (label, at) in enumerate(((t('Poussée', 'Thrust'), 290), (t('Mode latéral', 'Lateral mode'), 478),
                                     (t('Mode vertical', 'Vertical mode'), 700), (t('PA et directeur de vol', 'AP and flight director'), 990))):
        middle = left + (i + .5) * cell
        b.text(at, 152, label, 28, INK, weight=700)
        b.line(middle, 172, middle, top + 14, INK, 2.5)
        b.circle(middle, top + 14, 5, INK)
        if i != 1:
            b.line(middle - 45, top + 46, middle + 45, top + 46, GREEN, 13)
    b.line(left + cell + 16, top + 46, left + cell + 58, top + 46, GREEN, 13)
    b.text(left + cell + 70, top + 46, t('Engagé', 'Engaged'), 27, GREEN, 'start', 700)
    b.line(left + cell + 16, top + 90, left + cell + 58, top + 90, ARMED, 5)
    b.text(left + cell + 70, top + 90, t('Armé', 'Armed'), 27, ARMED, 'start', 700)
    b.line(left + 2 * cell + 50, top + 90, left + 3 * cell - 50, top + 90, ARMED, 5)
    for at, label, start, to in ((112, t('Tangage', 'Pitch'), (182, 404), (x - 120, y - 3)), (1085, t('Roulis', 'Roll'), (1028, 404), (x + 3, y - 130))):
        b.text(at, 400, label, 32, PINK, weight=700)
        b.line(*start, *to, INK, 2.5)
        b.circle(*to, 5, INK)


@diagram('ATPL_022_117')
def pro_022_117(b, t):
    """Everything the computer needs comes from the left and from the pilot; its orders leave to the right."""
    rows, source, user, left, right = (205, 355, 505), 150, 1040, 395, 805
    middle = (left + right) / 2
    b.rect(left, 140, right - left, 420, PANEL, INK, 4, 26)
    b.text(middle, 174, 'FMC', 36, INK, weight=700)
    for y, words in ((290, t(('Base de', 'navigation'), ('Navigation', 'database'))), (455, t(('Base de', 'performances'), ('Performance', 'database')))):
        b.path(f'M{left + 28} {y - 58}V{y + 58}A177 18 0 0 0 {right - 28} {y + 58}V{y - 58}Z', '#2f4d70', INK, 3)
        b.add(f'<ellipse cx="{middle}" cy="{y - 58}" rx="177" ry="18" fill="#47698f" stroke="{INK}" stroke-width="3"/>')
        b.lines(left + 150, y + 14, words, 30, INK, 'start', 700, 1.2)
    # Calendar on the navigation database, engine fan on the performance database.
    x, y = left + 92, 304
    b.rect(x - 34, y - 30, 68, 64, INK, radius=6)
    b.rect(x - 34, y - 30, 68, 18, RED, radius=6)
    for i in range(6):
        b.rect(x - 25 + i % 3 * 19, y - 4 + i // 3 * 17, 12, 11, GREY)
    y = 469
    b.circle(x, y, 38, DARK, INK, 6)
    for turn in range(0, 360, 45):
        (x1, y1), (x2, y2) = polar(9, turn), polar(31, turn + 14)
        b.line(x + x1, y + y1, x + x2, y + y2, METAL, 7)
    b.circle(x, y, 10, INK)

    for y, inward, outward in zip(rows, (t('Position', 'Position'), t('Données air', 'Air data'), t('Carburant', 'Fuel')),
                                  (t('Écrans', 'Displays'), t('Pilote automatique', 'Autopilot'), t('Automanette', 'Autothrust'))):
        b.arrow(source + 90, y, left - 8, y, CYAN, 10, size=32)
        b.arrow(right + 8, y, user - 90, y, AMBER, 10, size=32)
        b.text(source, y + 66, inward, 28, CYAN, weight=700)
        b.text(user, y + 66, outward, 28, AMBER, weight=700)

    with b.group(f'translate({source} {rows[0]}) rotate(-25)'):
        b.line(-60, 0, 60, 0, METAL, 5)
        for side in (-66, 24):
            b.rect(side, -17, 42, 34, BLUE, INK, 2.5)
            b.line(side + 21, -17, side + 21, 17, INK, 2)
        b.rect(-15, -20, 30, 40, INK, radius=4)
        b.path('M-14 27Q0 44 14 27Z', METAL)
    y = rows[1]
    b.path(f'M{source - 58} {y - 42}Q{source} {y - 30} {source + 58} {y - 42}L{source + 58} {y - 28}Q{source} {y - 16} {source - 58} {y - 28}Z', METAL)
    b.path(f'M{source + 4} {y - 24}L{source + 34} {y - 24}L{source + 16} {y + 14}H{source - 56}V{y + 4}H{source - 6}Z', INK)
    b.line(source - 56, y + 9, source - 48, y + 9, DARK, 5)
    y = rows[2] + 18
    b.path(f'M{source - 56} {y}A56 56 0 0 1 {source + 56} {y}Z', GLASS, INK, 4)
    for turn in (-60, -30, 0, 30, 60):
        (x1, y1), (x2, y2) = polar(38, turn), polar(48, turn)
        b.line(source + x1, y + y1, source + x2, y + y2, INK, 4)
    b.line(source, y - 3, source + 22, y - 33, AMBER, 6)
    b.circle(source, y - 4, 7, AMBER)

    y = rows[0]
    b.rect(user - 60, y - 46, 120, 84, GLASS, INK, 4, 8)
    b.poly([(user, y + 14), (user, y - 8), (user + 34, y - 32)], stroke=PINK, width=5, closed=False)
    b.aeroplane(user, y + 18, .16, 0, INK)
    y = rows[1]
    b.curve([(user - 66, y + 30), (user - 30, y + 26), (user + 6, y + 6), (user + 34, y - 20), (user + 52, y - 46)], PINK, 5)
    b.aeroplane(user + 4, y + 6, .42, 50, INK)
    y = rows[2]
    b.path(f'M{user - 58} {y + 34}A58 46 0 0 1 {user + 58} {y + 34}Z', CASE, INK, 4)
    for base, knob in ((-18, 4), (14, 36)):
        b.line(user + base, y + 6, user + knob, y - 32, METAL, 8)
        b.line(user + knob - 10, y - 36, user + knob + 12, y - 28, INK, 14)

    b.arrow(middle - 24, 616, middle - 24, 564, CYAN, 9, size=26)
    b.arrow(middle + 24, 564, middle + 24, 616, AMBER, 9, size=26)
    b.rect(middle - 62, 620, 124, 80, CASE, INK, 3, 8)
    b.rect(middle - 46, 627, 92, 32, GLASS, METAL, 2)
    b.line(middle - 38, 638, middle + 10, 638, GREEN, 4)
    b.line(middle - 38, 649, middle - 8, 649, GREEN, 4)
    for i in range(12):
        b.rect(middle - 47 + i % 6 * 16.5, 666 + i // 6 * 15, 11, 10, INK, radius=2)
    b.text(middle + 80, 662, t('CDU : saisies du pilote', 'CDU: pilot inputs'), 30, CYAN, 'start', 700)


@diagram('ATPL_022_118')
def pro_022_118(b, t):
    """What is typed waits at the bottom of the screen until a line key sends it to its line."""
    left, right, row = 385, 815, lambda i: 216 + 28 * i
    b.rect(left, 130, right - left, 570, CASE, METAL, 4, 22)
    b.rect(left + 72, 146, 286, 286, GLASS, INK, 3, 6)
    b.line(540, 170, 660, 170, INK, 7)
    for i in range(6):
        y = row(i)
        for x in (left + 16, right - 60):
            b.rect(x, y - 9, 44, 18, AMBER, DARK, 2, 4)
        if i != 2:
            b.line(476, y, 476 + (62, 88, 0, 74, 56, 80)[i], y, GREEN, 6)
        b.line(724, y, 724 - (70, 52, 84, 60, 78, 50)[i], y, GREEN, 6)
    b.rect(467, 387, 266, 34, '#1d3350', INK, 3, 4)
    b.line(480, 404, 570, 404, CYAN, 9)
    b.line(480, row(2), 570, row(2), CYAN, 9)
    for i in range(10):
        b.rect(left + 28 + i % 5 * 76, 448 + i // 5 * 36, 68, 28, METAL, DARK, 2, 5)
    for i in range(40):
        b.rect(left + 32 + i % 10 * 37.5, 530 + i // 10 * 40, 30, 30, INK, DARK, 2, 6)

    b.curve([(right - 30, 610), (right + 60, 590), (right + 86, 500), (right + 50, 420), (738, 404)], PINK, 9, 32)
    b.marker(right + 84, 500, '1', PINK, r=26)
    b.curve([(590, 390), (640, 350), (636, 292), (580, row(2) + 2)], PINK, 9, 32)
    b.marker(634, 328, '2', PINK, r=24)
    for y, label, color, to in ((180, t('Écran', 'Screen'), INK, (left + 76, 180)), (row(2), t('Touches de ligne', 'Line select keys'), AMBER, (left + 22, row(2))),
                                (404, t('Brouillon', 'Scratchpad'), CYAN, (468, 404)), (466, t('Touches de menu', 'Menu select keys'), METAL, (left + 32, 466)),
                                (606, t('Lettres et chiffres', 'Letters and figures'), INK, (left + 36, 606))):
        b.text(330, y, label, 30, color, 'end', 700)
        b.line(338, y, *to, color, 3)
        b.circle(*to, 5, color)
    b.text(940, 500, t('Taper', 'Type'), 34, PINK, 'start', 700)
    b.marker(right + 84, row(2), '2', PINK, r=26)
    b.text(940, row(2), t('Transférer', 'Transfer'), 34, PINK, 'start', 700)
