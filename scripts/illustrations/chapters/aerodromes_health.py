"""Aerodromes, aeronautical information and pilot health: publications, runway, lights, signs, ear, incapacitation, perception."""
import math

from figures.aerodrome import ASPHALT, GRASS, PAINT, STOP_RED, YELLOW

from . import diagram
from .board import AMBER, CYAN, DARK, GREEN, INK, MUTED, ORANGE, PANEL, PURPLE, RED

STEEL, PALE_BLUE = '#9db2c8', '#8db9f7'
FLESH, SKIN, BONE, AIR = '#c98f74', '#f0b48c', '#f3ead2', '#bcd9ea'


def label(b, x, y, rows, to, color=INK, size=30):
    """Label on several rows, joined to the thing it names from the row nearest to it."""
    b.lines(x, y, rows, size, color, weight=700, gap=1.2)
    reach = (len(rows) - 1) * size * .6 + size * .8
    b.line(x, y + math.copysign(reach, to[1] - y), *to, color, 2.5)
    b.circle(*to, 6, color)


@diagram('ATPL_010_122')
def pro_010_122(b, t):
    """Three branches lead to three sheets; a long text sends the NOTAM back to the supplement."""
    left, middle, right, top, bottom = 200, 555, 1010, 356, 560
    for x in (left, middle, right):
        b.line(x, 212, x, 234, MUTED, 6)
        b.arrow(x, 312, x, top - 6, MUTED, 6, size=24)
    b.poly([(middle, 180), (middle, 212), (left, 212), (right, 212)], stroke=MUTED, width=6, closed=False)
    b.tag(middle, 164, t('Un changement', 'A change'), INK, 34)
    b.text(left, 270, 'Permanent', 32, INK, weight=700)
    b.lines(middle, 270, t(('Temporaire,', '3 mois ou plus'), ('Temporary,', '3 months or longer')), 32, INK, weight=700, gap=1.15)
    b.text(right, 270, t('Court et urgent', 'Short and urgent'), 32, INK, weight=700)
    # Binder page
    b.rect(left - 140, top, 280, bottom - top, '#f8f9fb', STEEL, 3, 8)
    for y in (top + 38, (top + bottom) / 2, bottom - 38):
        b.circle(left - 116, y, 10, DARK)
        b.path(f'M{left - 116} {y - 5:.0f}C{left - 126} {y - 26:.0f} {left - 162} {y - 22:.0f} {left - 160} {y:.0f}', stroke=STEEL, width=6)
    b.lines(left + 14, top + 70, t(('Amendement', 'd’AIP'), ('AIP', 'amendment')), 34, DARK, weight=700, gap=1.15)
    # Yellow page
    b.rect(middle - 120, top, 240, bottom - top, YELLOW, '#a8871a', 3, 8)
    b.lines(middle, top + 70, t(('Supplément', 'd’AIP'), ('AIP', 'supplement')), 34, DARK, weight=700, gap=1.15)
    for x, width in ((left - 80, 190), (middle - 95, 190)):
        for row, share in enumerate((1, .8, .92)):
            b.line(x, top + 130 + row * 24, x + width * share, top + 130 + row * 24, '#7c8794' if x < 300 else '#a8871a', 5)
    # Telex message: torn strip of paper with sprocket holes
    edge, half = [], 145
    for i in range(13):
        edge.append((right - half + i * 2 * half / 12, bottom - (12 if i % 2 else 0)))
    b.poly([(right + half, top), (right - half, top)] + edge, '#e4f3ea', STEEL, 3)
    for y in range(top + 20, bottom - 20, 28):
        b.circle(right - half + 14, y, 5, DARK)
        b.circle(right + half - 14, y, 5, DARK)
    b.text(right, top + 56, 'NOTAM', 46, DARK, weight=700)
    for row, share in enumerate((1, .72, .9)):
        b.path(f'M{right - 100} {top + 108 + row * 28}h{200 * share:.0f}', stroke='#4f6b5b', width=7, dash='22 9 34 9 14 9', cap='butt')
    # Exception: the supplement also takes long texts and charts
    b.arrow(right - half - 8, 496, middle + 128, 496, AMBER, 8, size=28)
    b.lines(770, 392, t(('Long texte', 'ou carte'), ('Extensive', 'text or chart')), 27, AMBER, weight=700, gap=1.15)
    b.poly([(736, 442), (759, 432), (782, 442), (805, 432), (805, 474), (782, 484), (759, 474), (736, 484)], PAINT, DARK, 2)
    b.line(759, 432, 759, 474, STEEL, 2)
    b.line(782, 442, 782, 484, STEEL, 2)
    b.curve([(742, 474), (760, 458), (778, 464), (799, 442)], RED, 4)
    b.rect(middle - 270, 606, 540, 82, PANEL, STEEL, 3, 14)
    b.text(middle, 647, t('AIC : prévoir, expliquer', 'AIC: forecast, explain'), 34, INK, weight=700)


@diagram('ATPL_010_123')
def pro_010_123(b, t):
    """Every surface starts where it really starts: stopway and clearway at the runway end, RESA at the strip end."""
    axis, begin, end, stop, clear = 408, 150, 800, 890, 1125
    strip, half, resa = (115, 925), 23, 80
    b.rect(strip[0], axis - 140, strip[1] - strip[0], 280, '#4f8a55', radius=2)
    b.rect(end, axis - 75, clear - end, 150, '#bfe6ff', opacity=.28)
    for x in (strip[0] - resa, strip[1]):
        b.rect(x, axis - 52, resa, 104, '#d39a40')
        b.text(x + resa / 2, axis, 'RESA', 34, DARK, weight=700, turn=-90)
    # Rapid exit at 30 degrees, drawn before the runway so that it opens into its edge
    slope = math.tan(math.radians(30))
    way = [(420, axis), (480, axis + 6), (530, axis + 23), (580, axis + 23 + 50 * slope), (1010, axis + 23 + 480 * slope)]
    with b.group(clip=b.clip('<rect x="30" y="130" width="1140" height="560"/>')):
        b.curve(way, ASPHALT, 34)
        b.curve(way, YELLOW, 4)
    b.rect(begin, axis - half, end - begin, 2 * half, '#2c323a', PAINT, 2)
    b.path(f'M{begin + 80} {axis}H{end - 20}', stroke=PAINT, width=4, dash='34 22', cap='butt')
    for i in range(6):
        b.rect(begin + 8, axis - 19 + i * 7 + (2 if i > 2 else 0), 46, 3.5, PAINT)
    b.rect(end, axis - half, stop - end, 2 * half, '#8a939d', PAINT, 2)
    b.rect(end, axis - half, stop - end, 2 * half, b.hatch('#4b5158', 5, 15))
    b.path(f'M{end} {axis - 75}H{clear}V{axis + 75}H{end}Z', stroke='#bfe6ff', width=4, dash='14 9', cap='butt')
    b.aeroplane(1056, axis + 26, .5, 90, '#0a1626')
    b.aeroplane(1066, axis - 6, .56, 90, INK)
    b.text(330, axis - 96, t('Bande de piste', 'Runway strip'), 32, INK, weight=700)
    b.callout(200, 200, t('Aire de sécurité', 'Safety area'), (75, axis - 46), '#f0b95c', 30, weight=700)
    b.callout(660, 200, t('Prolongement d’arrêt', 'Stopway'), (845, axis - 14), '#d5dce4', 30, weight=700)
    b.callout(1000, 200, t('Prolongement dégagé', 'Clearway'), (1040, axis - 68), '#bfe6ff', 30, weight=700)
    b.callout(175, 618, t('Seuil', 'Threshold'), (begin + 24, axis + 18), INK, 32, weight=700)
    b.callout(570, 640, t('Sortie rapide', 'Rapid exit'), (694, axis + 23 + 164 * slope + 12), YELLOW, 32, weight=700)


def lamp(b, x, y, color, r=8):
    b.circle(x, y, 2.1 * r, color, opacity=.22)
    b.circle(x, y, r, color)


@diagram('ATPL_010_124')
def pro_010_124(b, t):
    """Lights stand 60 m apart at 55 pixels: crossbar 300 m before the threshold, PAPI 300 m after it."""
    white, green, red, blue = '#ffffff', '#35e07a', '#ff3b4e', '#4f8dff'
    axis, half, step, threshold, end = 410, 62, 55, 600, 1095
    b.rect(30, 130, 1140, 570, '#050b18', radius=14)
    taxi = threshold + 6.5 * step
    b.path(f'M{taxi - 66} {axis + half}Q{taxi - 36} {axis + half} {taxi - 36} {axis + half + 40}V700H{taxi + 36}V{axis + half + 40}Q{taxi + 36} {axis + half} {taxi + 66} {axis + half}Z', '#1b232e')
    b.rect(threshold, axis - half, end - threshold, 2 * half, '#232b36')
    for i in range(1, 8):
        lamp(b, threshold - i * step, axis, white)
    for k in (-3, -2, -1, 1, 2, 3):
        lamp(b, threshold - 5 * step, axis + k * 21, white)
    for i in range(1, 9):
        for side in (-1, 1):
            if side < 0 or abs(threshold + i * step - taxi) > step:
                lamp(b, threshold + i * step, axis + side * half, white)
    for k in range(-3, 4):
        lamp(b, threshold, axis + k * half / 3, green)
        lamp(b, end, axis + k * half / 3, red)
    papi = threshold + 5 * step
    for k in range(4):   # on the slope: the two units nearest to the runway show red
        lamp(b, papi, axis - half - 40 - k * 27, red if k < 2 else white, 10)
    for i in range(6):   # the centre line leaves the runway axis on a curve
        s = i / 5
        lamp(b, taxi - 130 * (1 - s) ** 2, axis + 4 + 126 * s * s, green, 6)
    for y in range(axis + 162, 700, 32):
        lamp(b, taxi, y, green, 6)
    for y in range(axis + half + 62, 700, 50):
        for side in (-1, 1):
            lamp(b, taxi + side * 38, y, blue, 7)
    b.aeroplane(112, axis, .62, 90, STEEL)
    b.callout(250, 560, t('Ligne axiale', 'Centre line'), (threshold - 6 * step, axis + 12), INK, 32, weight=700)
    b.callout(300, 230, t('Barre transversale', 'Crossbar'), (threshold - 5 * step, axis - 76), INK, 32, weight=700)
    b.callout(610, 230, t('Seuil', 'Threshold'), (threshold, axis - half - 14), green, 32, weight=700)
    b.text(papi, 174, 'PAPI', 34, INK, weight=700)
    b.callout(670, 560, t('Bord de piste', 'Runway edge'), (threshold + 2 * step, axis + half + 12), INK, 32, weight=700)
    b.callout(1060, 262, t('Extrémité', 'Runway end'), (end, axis - half - 14), red, 32, weight=700)
    b.lines(1090, 600, t(('Voie de', 'circulation'), ('Taxiway',)), 30, '#8fb6ff', weight=700, gap=1.15)


@diagram('ATPL_010_125')
def pro_010_125(b, t):
    """True perspective from 15 m above the taxiway: black is here, yellow is there, red is stop."""
    horizon, focal, height = 236, 760, 15

    def at(x, z, up=0):
        """Point x metres right of the axis, z metres ahead and up metres above the ground."""
        return 600 + focal * x / z, horizon + focal * (height - up) / z

    surface = lambda points, colour: b.poly([at(*p) for p in points], colour)
    with b.group(clip=b.clip('<rect x="30" y="130" width="1140" height="570" rx="14"/>')):
        b.rect(30, 130, 1140, horizon - 130, '#2a4a70')
        b.rect(30, horizon, 1140, 470, GRASS)
        near, hold, edge, far = 20, 60, 84, 152
        surface([(-300, edge), (300, edge), (300, far), (-300, far)], '#2c323a')
        for z in (edge + 1.5, far - 4):
            surface([(-300, z), (300, z), (300, z * 1.02), (-300, z * 1.02)], PAINT)
        for x in range(-150, 151, 25):
            surface([(x - 7, 109), (x + 7, 109), (x + 7, 115), (x - 7, 115)], PAINT)
        surface([(-8, near), (8, near), (8, edge), (-8, edge)], ASPHALT)
        surface([(8, 41), (300, 41), (300, 51), (8, 51)], ASPHALT)
        surface([(8, 36), (13, 41), (8, 41)], ASPHALT)
        surface([(-.25, near), (.25, near), (.25, hold - 5), (-.25, hold - 5)], YELLOW)
        surface([(-.25, hold + 3.5), (.25, hold + 3.5), (.25, edge), (-.25, edge)], YELLOW)
        b.curve([at(0, 35), at(.6, 39), at(2.4, 43), at(5.5, 45.6), at(9, 46)], YELLOW, 5)
        b.line(*at(9, 46), *at(300, 46), YELLOW, 5)
        # Holding position, pattern A: solid lines on the taxiway side, broken ones on the runway side
        for z in (hold - 4.5, hold - 2.5):
            surface([(-8, z), (8, z), (8, z + 1), (-8, z + 1)], YELLOW)
        for z in (hold - .5, hold + 1.5):
            for x in range(-8, 8, 2):
                surface([(x + .4, z), (x + 1.6, z), (x + 1.6, z + 1), (x + .4, z + 1)], YELLOW)
        # Mast striped in red and white, dark ends, steady red light
        base, top, foot = horizon + 2, 152, 1010
        for i in range(5):
            upper, lower = top + (base - top) * i / 5, top + (base - top) * (i + 1) / 5
            wide = lambda y: 3 + 13 * (y - top) / (base - top)
            b.poly([(foot - wide(upper), upper), (foot + wide(upper), upper), (foot + wide(lower), lower), (foot - wide(lower), lower)], PAINT if i % 2 else STOP_RED)
        lamp(b, foot, top - 4, '#ff3b4e', 8)
        # Aeroplane on the axis
        x, y = 600, 596
        for side in (-1, 1):
            b.line(x + side * 14, y + 12, x + side * 36, y + 46, STEEL, 7)
            b.rect(x + side * 38 - 7, y + 34, 14, 28, DARK, STEEL, 2, 5)
        b.from_behind(x, y, 0, 172)
    b.figure('sign', {'items': [{'type': 'location', 'text': 'A'}]}, 104, 612, 300, 160, t)
    for side in (-1, 1):
        b.figure('sign', {'items': [{'type': 'mandatory', 'text': '04-22'}]}, 600 + side * 214, 404, 400, 116, t)
    b.figure('sign', {'items': [{'type': 'direction', 'text': 'C →'}]}, 250, 474, 400, 134, t)
    b.text(158, 624, t('Où je suis', 'Where I am'), 32, INK, 'start', 700)
    b.text(250, 548, t('Où je peux aller', 'Where I can go'), 32, YELLOW, weight=700)
    b.text(894, 402, t('Je m’arrête', 'I stop'), 32, '#ffc4cb', 'start', 700)
    b.callout(960, 610, t('Point d’attente', 'Holding position'), at(6.5, hold - 3), INK, 32, weight=700)
    b.callout(330, 270, t('Piste', 'Runway'), at(-36, 100), INK, 32, weight=700)
    b.text(1030, 180, 'Obstacle', 30, INK, 'start', 700)


@diagram('ATPL_010_126')
def pro_010_126(b, t):
    """All surfaces and arrows share one scale; an arrow takes the colour of what changes its length."""
    begin, threshold, end, stop, clear, axis, half = 140, 310, 820, 920, 1150, 286, 42
    b.rect(end, axis - 76, clear - end, 152, CYAN, opacity=.12)
    b.path(f'M{end} {axis - 76}H{clear}V{axis + 76}H{end}Z', stroke=CYAN, width=4, dash='4 11')
    b.rect(end, axis - half, stop - end, 2 * half, '#a9b3bd', ORANGE, 3)
    b.rect(begin, axis - half, end - begin, 2 * half, '#2c323a', PAINT, 2)
    b.rect(threshold, axis - half + 3, 8, 2 * half - 6, PAINT)
    for i in range(8):
        b.rect(threshold + 16, axis - 35 + i * 9 + (2 if i > 3 else 0), 54, 4.5, PAINT)
    b.path(f'M{threshold + 100} {axis}H{end - 16}', stroke=PAINT, width=5, dash='40 26', cap='butt')
    for x in (222, 264):
        b.arrow(x, axis, x + 34, axis, PAINT, 5, size=16)
    b.aeroplane(180, axis, .44, 90, INK)
    rows = (('LDA', threshold, end, GREEN), ('TORA', begin, end, INK), ('ASDA', begin, stop, ORANGE), ('TODA', begin, clear, CYAN))
    levels = [418 + 78 * i for i in range(4)]
    for x, first, last in ((begin, axis + half, levels[3]), (threshold, axis + half, levels[0]), (end, axis + 76, levels[1]), (stop, axis + half, levels[2]), (clear, axis + 76, levels[3])):
        b.line(x, first + 6, x, last, MUTED, 2.5, '2 9')
    for y, (name, start, finish, colour) in zip(levels, rows):
        b.line(start, y - 18, start, y + 18, colour, 6, cap='butt')
        b.line(finish, y - 18, finish, y + 18, colour, 6, cap='butt')
        b.arrow(start, y, finish - 3, y, colour, 11, size=34)
        b.text(start - 18, y, name, 36, colour, 'end', 700)
    b.callout(300, 176, t('Seuil décalé', 'Displaced threshold'), (threshold + 4, axis - half + 8), GREEN, 32, weight=700)
    b.callout(690, 176, t('Prolongement d’arrêt', 'Stopway'), (870, axis - half + 14), ORANGE, 29, weight=700)
    b.callout(1015, 176, t('Prolongement dégagé', 'Clearway'), (1030, axis - 64), CYAN, 29, weight=700)


@diagram('ATPL_040_106')
def pro_040_106(b, t):
    """Air in the first two stages, fluid in the third; hearing in cyan, balance in purple."""
    for x, width, colour, name in ((36, 372, '#3d3a3c', ('Externe', 'Outer')), (412, 272, '#1b4652', ('Moyenne', 'Middle')), (688, 476, '#1d3f80', ('Interne', 'Inner'))):
        b.rect(x, 130, width, 570, colour, radius=12)
        b.text(x + width / 2, 162, t(*name), 34, INK, weight=700)
    # Pinna and canal
    b.path('M232 360C240 262 184 206 126 230C60 258 58 372 86 446C104 500 98 596 156 602C212 606 214 532 234 482Z', FLESH, '#8a5a45', 4)
    b.path('M196 352C196 286 156 262 128 286C100 314 112 384 138 440C146 466 144 500 156 520', stroke='#8a5a45', width=8)
    b.path('M222 346C290 372 350 376 440 376V482C350 486 290 494 222 512Z', FLESH)
    b.path('M206 398C280 402 350 404 420 398L442 466C350 460 280 462 206 470C176 456 176 412 206 398Z', AIR)
    # Eustachian tube, then the cavity
    b.path('M606 470C622 540 632 610 640 690', stroke=FLESH, width=56, cap='butt')
    b.path('M434 384C440 312 640 316 676 372C694 410 692 462 664 486C610 520 480 512 446 474Z', AIR, FLESH, 13)
    b.path('M604 462C621 540 631 610 639 690', stroke=AIR, width=26, cap='butt')
    b.line(420, 390, 444, 474, RED, 12)
    # Hammer, anvil, stirrup
    for shapes in ((DARK, 6), (BONE, 0)):
        colour, extra = shapes
        b.path('M438 442L476 384', stroke=colour, width=13 + extra)
        b.circle(484, 374, 19 + extra / 2, colour)
        b.path('M518 378C546 376 556 392 558 436L574 440', stroke=colour, width=13 + extra)
        b.circle(520, 380, 16 + extra / 2, colour)
        b.path('M580 440C600 412 640 410 668 420M580 440C600 464 640 466 668 456', stroke=colour, width=7 + extra)
        b.path('M672 408V470', stroke=colour, width=11 + extra)
    # Inner ear: three loops at right angles, utricle, saccule and cochlea
    for x, y, rx, ry, turn in ((764, 326, 40, 92, -20), (862, 324, 40, 92, 26), (884, 418, 82, 25, 6)):
        for colour, width in ((DARK, 30), (PURPLE, 22)):
            b.add(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" transform="rotate({turn} {x} {y})" fill="none" stroke="{colour}" stroke-width="{width}"/>')
    b.path('M690 404C730 384 850 380 862 424C870 462 880 486 862 512C830 530 760 520 720 486C700 474 690 464 690 404Z', '#5d8fe0', DARK, 4)
    spin = lambda i, r: (974 + r * math.cos(math.radians(212 + i * 15)), 566 + r * math.sin(math.radians(212 + i * 15)))
    coil = [spin(i, 86 - 74 * i / 60) for i in range(61)]
    b.circle(974, 566, 98, '#17606c', DARK, 4)
    b.curve([(846, 488), (866, 506), *coil], CYAN, 20)
    b.add(f'<ellipse cx="800" cy="424" rx="44" ry="24" fill="{PURPLE}" stroke="{DARK}" stroke-width="3"/>')
    b.add(f'<ellipse cx="800" cy="478" rx="28" ry="20" fill="{PURPLE}" stroke="{DARK}" stroke-width="3"/>')
    b.callout(326, 570, t('Tympan', 'Eardrum'), (438, 456), '#ff9aa6', 32, weight=700)
    b.callout(548, 262, t('Osselets', 'Ossicles'), (522, 372), BONE, 32, weight=700)
    label(b, 506, 604, t(('Trompe', 'd’Eustache'), ('Eustachian', 'tube')), (617, 540), AIR, 30)
    b.lines(1050, 246, t(('Canaux semi-', 'circulaires'), ('Semicircular', 'canals')), 32, '#d2c6ff', weight=700, gap=1.15)
    b.line(944, 256, 906, 268, '#d2c6ff', 2.5)
    label(b, 776, 604, t(('Utricule', 'et saccule'), ('Utricle', 'and saccule')), (794, 484), '#d2c6ff', 28)
    b.line(794, 484, 792, 430, '#d2c6ff', 2.5)
    b.circle(792, 430, 6, '#d2c6ff')
    b.callout(1088, 420, t('Cochlée', 'Cochlea'), (1036, 520), CYAN, 32, weight=700)


def dotted_plane(b, x, y, scale, turn, colour):
    """Outline of the side view of the sheet aeroplane, dotted."""
    with b.group(f'translate({x} {y}) rotate({-turn}) scale({scale})'):
        b.path('M-108-10C-70-16-46-18-30-20C-20-38 18-40 34-19C54-17 78-15 88-8Q93 1 88 9C76 17 40 20 10 20C-20 20-70 6-108-3ZM-108-8L-120-46Q-110-50-100-46L-78-13M-34 12Q4 4 44 13', stroke=colour, width=5, dash='3 9')


@diagram('ATPL_040_107')
def pro_040_107(b, t):
    """Real attitude 8 degrees, felt attitude 25 degrees: the difference is the angle whose tangent is 0.3 g."""
    sea, real, felt = 596, 8, 8 + math.degrees(math.atan(.3))
    b.rect(30, sea, 1140, 104, '#02060d')
    b.line(30, sea, 1170, sea, '#1d3450', 3)
    x, y = 500, 440
    nose = x + 116 * math.cos(math.radians(real)), y - 116 * math.sin(math.radians(real))
    end = 1140
    b.arrow(*nose, end, nose[1] - (end - nose[0]) * math.tan(math.radians(real)), GREEN, 8, size=34)
    b.curve([nose, (690, 408), (764, 414), (836, 448), (894, 508), (940, 590)], RED, 8, 34)
    b.side_aeroplane(x, y, 1.15, real, INK, gear=False)
    b.arrow(350, 522, 650, 522, AMBER, 16, size=46)
    b.text(500, 566, t('Accélération', 'Acceleration'), 34, AMBER, weight=700)
    # What the pilot feels: a thought bubble with a head and an aeroplane tipped back by the same angle
    b.rect(250, 142, 420, 178, '#1b3350', PURPLE, 4, 60)
    b.circle(478, 342, 13, '#1b3350', PURPLE, 4)
    b.circle(486, 372, 8, '#1b3350', PURPLE, 4)
    dotted_plane(b, 530, 240, .95, felt, INK)
    with b.group(f'translate(338 234) rotate({-felt:.1f})'):
        b.path('M-34 58V30C-50 8-46-44 2-46C38-46 46-22 42-4L54 14L42 18C44 38 32 42 14 40V58', stroke=INK, width=5, dash='3 9')
        b.circle(-4, -2, 9, 'none', INK, 4)
    b.text(690, 190, t('Sensation : nez haut', 'Feeling: nose up'), 34, PURPLE, 'start', 700)
    # Otolith: a weight on a cushion of gel, hairs bent towards the tail
    cx, cy = 134, 440
    b.line(cx + 60, cy - 78, 492, 402, PURPLE, 3)
    b.circle(492, 402, 6, PURPLE)
    b.circle(cx, cy, 98, PANEL, PURPLE, 4)
    b.path(f'M{cx - 70} {cy + 46}H{cx + 70}', stroke=FLESH, width=26)
    for dx in range(-48, 64, 24):
        b.curve([(cx + dx, cy + 36), (cx + dx - 5, cy + 20), (cx + dx - 20, cy + 6)], BONE, 5)
    b.path(f'M{cx - 80} {cy + 8}Q{cx - 84} {cy - 20} {cx - 58} {cy - 22}H{cx + 32}Q{cx + 46} {cy - 20} {cx + 58} {cy + 10}Z', PURPLE, opacity=.6)
    for i in range(5):
        b.rect(cx - 66 + i * 21, cy - 38, 18, 18, PAINT, DARK, 2, 4)
    b.arrow(cx + 44, cy - 64, cx - 48, cy - 64, AMBER, 9, size=28)
    b.text(cx, 566, t('Otolithe', 'Otolith'), 34, PURPLE, weight=700)
    # Control column pushed forward
    b.line(996, 578, 1018, 520, STEEL, 11)
    b.rect(1000, 504, 42, 17, STEEL, radius=6)
    b.arrow(1054, 522, 1116, 522, RED, 10, size=30)
    b.text(960, 306, t('Horizon artificiel suivi', 'Attitude indicator followed'), 30, GREEN, weight=700)
    b.text(1030, 470, t('Pilote qui pousse', 'Pilot pushes'), 32, '#ff8e9b', weight=700)
    b.text(600, 654, t('Mer sans repère', 'Featureless sea'), 32, MUTED, weight=700)


def face(b, x, y, mouth):
    """Front view of a face with closed eyes, for the small pictograms."""
    b.circle(x, y, 35, SKIN, DARK, 3)
    for side in (-1, 1):
        b.path(f'M{x + side * 14 - 7} {y - 10}q7 6 14 0', stroke=DARK, width=4)
    b.path(mouth, DARK, DARK, 4)


def air(b, left, right, top, bottom, gap):
    """Staggered dots: the closer they are, the higher the pressure."""
    for row in range(int((bottom - top) / (gap * .8)) + 1):
        for column in range(int((right - left - row % 2 * gap / 2) / gap) + 1):
            b.circle(left + (column + row % 2 / 2) * gap, top + row * gap * .8, 4.5, '#2f5f86')


@diagram('ATPL_040_109')
def pro_040_109(b, t):
    """Dots are air pressure: the fuller side pushes the eardrum, and the tube only opens towards the throat."""
    few, many, y = 52, 27, 356
    for shift, climb in ((0, True), (580, False)):
        colour, drum, bow = GREEN if climb else RED, 190 + shift, -66 if climb else 66
        inside, outside = (many, few) if climb else (few, many)
        b.rect(30 + shift, 130, 560, 570, PANEL, colour, 4, 16)
        b.text(60 + shift, 172, t('Montée', 'Climb') if climb else t('Descente', 'Descent'), 38, colour, 'start', 700)
        b.side_aeroplane(340 + shift, 190, .62, 14 if climb else -14, gear=False)
        tube = [(shift + 340, 396), (shift + 372, 436), (shift + 410, 474), (shift + 450, 502), (shift + 496, 526)]
        with b.group(clip=b.clip(f'<rect x="{32 + shift}" y="132" width="556" height="452"/>')):
            # Flesh first, then every space filled with air
            b.path(f'M{shift + 478} 620V498Q{shift + 478} 466 {shift + 510} 466H{shift + 548}Q{shift + 580} 466 {shift + 580} 498V620Z', FLESH)
            b.curve(tube[:-1] + [(shift + 484, 520)], FLESH, 62)
            b.path(f'M{shift + 20} {y - 71}H{drum + 10}V{y + 71}H{shift + 20}Z', FLESH)
            b.path(f'M{shift + 20} {y - 52}H{drum}Q{drum + bow} {y} {drum} {y + 52}H{shift + 20}Z', AIR)
            b.path(f'M{drum} {y - 52}C{drum + 20} {y - 116} {drum + 200} {y - 110} {drum + 210} {y - 20}C{drum + 212} {y + 50} {drum + 190} {y + 76} {drum + 130} {y + 80}C{drum + 60} {y + 84} {drum + 10} {y + 84} {drum} {y + 52}Q{drum + bow} {y} {drum} {y - 52}Z', AIR, FLESH, 14)
            b.path(f'M{shift + 492} 620V500Q{shift + 492} 480 {shift + 512} 480H{shift + 546}Q{shift + 566} 480 {shift + 566} 500V620Z', AIR)
            if climb:
                b.curve(tube, AIR, 32)
            else:   # soft walls pressed together, still open at both ends
                b.poly([(shift + 336, 408), (shift + 352, 388), (shift + 392, 456)], AIR)
                b.curve(tube[1:], DARK, 4)
            b.path(f'M{drum} {y - 54}Q{drum + bow} {y} {drum} {y + 54}', stroke='#d9304a', width=11)
            air(b, shift + 48, drum - (54 if climb else 14), y - 38, y + 40, outside)
            air(b, drum + (24 if climb else 62), drum + 176, y - 62, y + 50, inside)
            air(b, shift + 504, shift + 558, 496, 566, outside)
        if climb:
            b.curve(tube + [(shift + 552, 548)], '#12894a', 13, 38)
        else:
            b.arrow(shift + 570, 562, shift + 500, 528, '#d9304a', 14, size=36)
    b.callout(134, 246, t('Tympan', 'Eardrum'), (160, 340), '#ff9aa6', 32, weight=700)
    label(b, 250, 536, t(('Trompe', 'd’Eustache'), ('Eustachian', 'tube')), (392, 482), '#eab79f', 30)
    b.text(526, 436, t('Gorge', 'Throat'), 32, AIR, weight=700)
    b.text(310, 650, t('L’air sort tout seul', 'Air leaves by itself'), 32, GREEN, weight=700)
    # What opens the tube in the descent: a drink, a yawn, a gentle blow with the nose pinched
    level = 606
    for x in (690, 790, 1010):
        b.circle(x, level, 35, SKIN, DARK, 3)
        for side in (-1, 1):
            b.path(f'M{x + side * 14 - 7} {level - 12}q7 6 14 0', stroke=DARK, width=4)
    b.path(f'M676 {level + 12}h12', stroke=DARK, width=5)
    with b.group(f'translate(712 {level + 14}) rotate(-62)'):
        b.poly([(-14, -20), (14, -20), (10, 22), (-10, 22)], '#e6f2fa', DARK, 3)
        b.poly([(-12, -4), (12, 4), (9, 20), (-9, 20)], '#3fb9d6')
    b.add(f'<ellipse cx="790" cy="{level + 14}" rx="11" ry="16" fill="{DARK}"/>')
    for side in (-1, 1):
        b.circle(1010 + side * 28, level + 12, 13, SKIN, DARK, 3)
        b.line(1010 + side * 11, level + 36, 1010 + side * 8, level + 4, DARK, 16)
    b.rect(988, level + 28, 44, 24, '#e09a68', DARK, 3, 11)
    for side in (-1, 1):
        b.line(1010 + side * 11, level + 36, 1010 + side * 8, level + 4, '#e09a68', 11)
    b.text(740, 672, t('Avaler, bâiller', 'Swallow, yawn'), 30, INK, weight=700)
    b.text(1010, 672, t('Souffler doucement', 'Blow gently'), 29, INK, weight=700)


@diagram('ATPL_040_110')
def pro_040_110(b, t):
    """Flight deck from above, nose up: grey pilot moved away, coloured pilot flying, then the four steps in order."""
    b.path('M330 508C330 330 400 134 600 134C800 134 870 330 870 508Z', '#22344b', STEEL, 6)
    b.path('M424 236C470 176 530 156 592 154V214C530 214 480 226 446 250ZM776 236C730 176 670 156 608 154V214C670 214 720 226 754 250Z', '#8fc3e6', DARK, 3)
    b.path('M404 292Q600 214 796 292V318Q600 250 404 318Z', '#0c1726', STEEL, 3)
    b.rect(572, 304, 56, 172, '#0c1726', STEEL, 3, 8)
    for x in (588, 612):
        b.line(x, 372, x, 344, STEEL, 6)
        b.rect(x - 9, 334, 18, 12, INK, radius=4)

    def pilot(x, y, shirt, skin, hair, able):
        b.rect(x - 58, y - 24, 116, 92, '#0c1726', STEEL, 3, 14)
        b.rect(x - 62, y + 38, 124, 34, '#35506f', STEEL, 3, 14)
        for side in (-1, 1):
            b.line(x + side * 22, y + 4, x + side * 24, y - 50, '#3b4a5e', 26)
        if able:
            b.path(f'M{x + 44} {y + 14}Q{x + 72} {y - 30} {x + 24} {y - 74}', stroke=shirt, width=20)
            b.path(f'M{x - 44} {y + 14}Q{x - 72} {y - 8} {x - 76} {y - 36}', stroke=shirt, width=20)
            b.circle(x + 24, y - 76, 11, skin, DARK, 2)
            b.circle(x - 78, y - 42, 11, skin, DARK, 2)
        else:
            for side in (-1, 1):
                b.path(f'M{x + side * 46} {y + 16}Q{x + side * 74} {y + 24} {x + side * 72} {y + 56}', stroke=shirt, width=20)
                b.circle(x + side * 72, y + 62, 11, skin, DARK, 2)
        b.path(f'M{x - 56} {y + 22}Q{x - 54} {y - 10} {x} {y - 10}Q{x + 54} {y - 10} {x + 56} {y + 22}Q{x + 52} {y + 44} {x} {y + 44}Q{x - 52} {y + 44} {x - 56} {y + 22}Z', shirt, DARK, 3)

    def yoke(x, y, scale=1):
        b.path(f'M{x - 30 * scale} {y - 14 * scale}V{y + 8 * scale}H{x + 30 * scale}V{y - 14 * scale}', stroke=INK, width=9 * scale)

    yoke(480, 322)
    yoke(720, 322)
    pilot(480, 432, '#8b95a1', '#b9c0c9', '#5b6672', False)
    for side in (-1, 1):
        b.line(480 + side * 14, 468, 480 + side * 26, 426, AMBER, 9)
    b.circle(502, 408, 27, '#5b6672', DARK, 3)
    b.path('M502 381Q520 382 526 398', stroke='#b9c0c9', width=7)
    pilot(720, 398, '#3f86e8', SKIN, '#5a3a22', True)
    b.circle(720, 388, 27, '#5a3a22', DARK, 3)
    b.path('M694 388H746', stroke=DARK, width=8)
    b.arrow(376, 412, 376, 492, INK, 10, size=30)
    b.lines(170, 446, t(('Siège', 'reculé'), ('Seat', 'back')), 32, INK, weight=700, gap=1.15)
    b.line(238, 450, 358, 450, INK, 2.5)
    b.lines(170, 270, t(('Harnais', 'bloqué'), ('Harness', 'locked')), 32, AMBER, weight=700, gap=1.15)
    b.line(250, 278, 457, 440, AMBER, 2.5)
    b.circle(457, 440, 6, AMBER)
    b.poly([(900, 330), (806, 398), (940, 344)], INK)
    b.rect(884, 244, 282, 104, INK, radius=22)
    b.lines(1025, 296, t(('« J’ai les', 'commandes »'), ('“I have', 'control”')), 32, DARK, weight=700, gap=1.15)
    # Four steps
    spots, y = (150, 450, 750, 1050), 572
    rows = ((('1 Prendre', 'les commandes'), ('1 Take', 'control')), (('2 Pilote', 'automatique'), ('2 Engage', 'autopilot')), (('3 Écarter', 'et soigner'), ('3 Move away', 'and treat')), (('4 Urgence,', 'atterrir'), ('4 Emergency,', 'land')))
    for x, words in zip(spots, rows):
        b.circle(x, y, 42, PANEL, CYAN, 5)
        b.lines(x, 662, t(*words), 30, INK, weight=700, gap=1.12)
    for x in spots[:3]:
        b.arrow(x + 56, y, x + 244, y, CYAN, 8, size=30)
    yoke(150, y + 2, .85)
    b.rect(422, y - 18, 56, 36, GREEN, DARK, 2, 8)
    b.text(450, y, 'AP', 28, DARK, weight=700)
    b.path(f'M736 {y - 24}L742 {y + 14}H770', stroke=INK, width=11)
    b.line(756, y + 14, 756, y + 28, INK, 6)
    b.arrow(764, y - 10, 722, y - 10, AMBER, 6, size=17)
    with b.group(f'translate(1050 {y - 72}) scale(.15)'):
        b.tower(0)


@diagram('ATPL_040_111')
def pro_040_111(b, t):
    """Blue data rise and draw what is there; orange expectations come down and complete the rest."""
    data, idea, x = PALE_BLUE, ORANGE, 600
    # Memory: brain and three small pictures
    b.path('M536 246C500 246 488 214 506 196C494 170 520 148 544 156C558 134 596 132 612 148C640 134 676 150 680 176C704 190 700 226 672 232C664 250 636 252 626 244L618 262H602L598 246C580 256 552 256 536 246Z', idea, DARK, 3)
    b.path('M544 156Q560 164 556 182M612 148Q600 166 612 184M506 196Q526 190 540 204M680 176Q656 178 652 196M598 246Q592 224 570 222M626 244Q636 226 656 224', stroke='#8a4a1c', width=5)
    for cx in (800, 910, 1020):
        b.rect(cx - 44, 148, 88, 88, PANEL, idea, 4, 12)
    b.line(696, 192, 752, 192, idea, 4, '2 9')
    b.poly([(772, 220), (796, 178), (812, 202), (820, 192), (832, 220)], idea)
    b.circle(822, 172, 7, idea)
    b.circle(910, 192, 28, 'none', idea, 5)
    b.poly([(910, 174), (910, 192), (924, 200)], stroke=idea, width=5, closed=False)
    b.path('M1020 220C980 196 988 164 1008 166Q1018 168 1020 180Q1022 168 1032 166C1052 164 1060 196 1020 220Z', idea)
    b.lines(300, 192, t(('Expérience', 'et attentes'), ('Experience', 'and expectations')), 34, idea, weight=700, gap=1.15)
    # Perception: blue dots seen, orange part completed
    b.rect(380, 334, 440, 160, '#0b1a2e', INK, 5, 14)
    outline = 'M-108-10C-70-16-46-18-30-20C-20-38 18-40 34-19C54-17 78-15 88-8Q93 1 88 9C76 17 40 20 10 20C-20 20-70 6-108-3ZM-108-8L-120-46Q-110-50-100-46L-78-13M-34 12Q4 4 44 13'
    for left, width, colour, dash in ((380, 236, data, '1 11'), (616, 204, idea, '14 10')):
        with b.group(clip=b.clip(f'<rect x="{left}" y="334" width="{width}" height="160"/>')):
            with b.group('translate(610 428) scale(1.7)'):
                b.path(outline, stroke=colour, width=4.5, dash=dash)
    b.text(230, 414, 'Perception', 36, INK, weight=700)
    b.arrow(x, 270, x, 328, idea, 26, size=44)
    b.arrow(x, 574, x, 500, data, 26, size=44)
    b.text(650, 296, t('Descendant', 'Top-down'), 34, idea, 'start', 700)
    b.text(650, 536, t('Ascendant', 'Bottom-up'), 34, data, 'start', 700)
    # Senses fed by scattered dots
    b.path('M470 636Q530 580 590 636Q530 688 470 636Z', INK, DARK, 3)
    b.circle(530, 635, 25, '#3f86e8', DARK, 3)
    b.circle(530, 635, 11, DARK)
    b.path('M648 634C640 586 712 576 716 622C718 648 690 652 686 672C682 698 650 696 652 672', SKIN, '#8a5a45', 5)
    b.path('M666 632C666 604 700 606 698 626C696 640 680 638 680 650', stroke='#8a5a45', width=5)
    for i in range(26):
        b.circle(60 + i * 15.4, 606 + (i * 47) % 78, 5, data)
    b.text(230, 574, 'Stimulus', 34, data, weight=700)
    b.text(760, 640, t('Sens', 'Senses'), 34, INK, 'start', 700)
