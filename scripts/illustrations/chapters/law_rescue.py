"""Law and rescue: freedoms of the air, licences, right of way, interception, alerting, security and survivors' code."""
import math

from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, EDGE, GREEN, GROUND, INK, MUTED, ORANGE, PANEL, PURPLE, RED, SKY
from .clouds_airspace import clock
from .radar_planning import airliner
from .reports_radio import facing_left

METAL, GLASS, PALE_BLUE, SEA = '#9db2c8', '#2b4a6b', '#8db9f7', '#1d4f80'
JET = 'M0-80C-12-74-13-45-10-20L-85 17-85 30-10 15-6 58-30 75-30 83 0 74 30 83 30 75 6 58 10 15 85 30 85 17 10-20C13-45 12-74 0-80Z'
FIGHTER = 'M0-88L10-46L15-14L66 42V54L14 50L34 74V84L0 78L-34 84V74L-14 50L-66 54V42L-15-14L-10-46Z'


def walker(b, x, ground, tall, color=INK, way=1, bag=False):
    """Walking figure seen from the side; way is 1 to the right, -1 to the left."""
    with b.group(f'translate({x:.1f} {ground:.1f}) scale({way * tall / 100:.3f} {tall / 100:.3f})'):
        b.circle(1, -88, 12, color)
        b.path('M-1-68V-40', stroke=color, width=23)
        b.path('M0-38L13-5M-1-38L-14-5', stroke=color, width=10)
        b.path('M4-64L19-42', stroke=color, width=8)
        if bag:
            b.path('M-6-62L-24-40V-32', stroke=color, width=6)
            b.rect(-38, -32, 26, 28, AMBER, DARK, 2, 4)


def rocking(b, x, y, half):
    """Airliner seen from behind, rocking its wings: solid on one side, outlined on the other, with the two movements."""
    scale = half / 170
    for bank, body, edge, opacity in ((18, 'none', METAL, .75), (-18, INK, DARK, 1)):
        with b.group(f'translate({x} {y}) rotate({bank}) scale({scale:.3f})'):
            b.path('M-170-10L-30 6H30L170-10V-2L30 26H-30L-170-2Z', body, edge, 3, opacity=opacity)
            for side in (-1, 1):
                b.circle(side * 74, 26, 17, METAL if body != 'none' else 'none', edge, 3, opacity)
            b.path('M-5-104H5L9-28H-9Z', body, edge, 3, opacity=opacity)
            b.path('M-62-34H62V-27H-62Z', body, edge, 3, opacity=opacity)
            b.circle(0, 0, 33, '#dfe8f2' if body != 'none' else 'none', edge, 3, opacity)
    reach = half * 1.17
    for side in (-1, 1):
        arc = [(x + side * reach * math.cos(math.radians(a)), y - reach * math.sin(math.radians(a))) for a in range(-24, 25, 6)]
        b.curve(arc, CYAN, 6, 22)
        b.curve(arc[:3][::-1], CYAN, 6, 22)


@diagram('ATPL_010_101')
def pro_010_101(b, t):
    """One line per freedom; the airline always comes from A, and only the green lines carry paying passengers."""
    a, c = 170, 790
    stop, tall = (a + c) / 2, 60

    def hop(start, end, ground, color):
        steps = [i / 20 for i in range(19)] + [1]
        b.curve([(start + (end - start) * s, ground - 6 - tall * math.sin(math.pi * s) ** .8) for s in steps], color, 6, 22)

    for x, name in ((a, 'A'), (stop, 'B'), (c, 'C')):
        b.text(x, 160, t(f'État {name}', f'State {name}'), 34, INK, weight=700)
    b.line(a + 72, 182, a + 72, 142, METAL, 5)
    b.path(f'M{a + 74} 142H{a + 116}L{a + 104} 154L{a + 116} 166H{a + 74}Z', PURPLE)
    grounds = [270 + 103 * i for i in range(5)]
    names = (('Survol', 'Overfly'), ('Escale technique', 'Technical stop'), ('Déposer', 'Put down'), ('Ramener', 'Bring back'), ('Entre B et C', 'Between B and C'))
    for i, (ground, name) in enumerate(zip(grounds, names)):
        color = PALE_BLUE if i < 2 else GREEN
        b.line(84, ground + 15, 876, ground + 15, SEA, 7)
        for x in (a, stop, c):
            b.path(f'M{x - 92} {ground + 18}Q{x - 80} {ground} {x - 60} {ground}H{x + 60}Q{x + 80} {ground} {x + 92} {ground + 18}Z', '#6d8450')
        b.circle(52, ground - 24, 25, color)
        b.text(52, ground - 24, i + 1, 32, DARK, weight=700)
        b.text(904, ground - 24, t(*name), 32, color, 'start', 700)
    first, second, third, fourth, fifth = grounds
    hop(a, c, first, PALE_BLUE)
    airliner(b, stop, first - 6 - tall, .36)
    hop(a, stop - 46, second, PALE_BLUE)
    hop(stop + 46, c, second, PALE_BLUE)
    airliner(b, (a + stop - 46) / 2, second - 6 - tall, .36)
    # Fuel pump
    b.rect(stop - 19, second - 46, 28, 46, INK, DARK, 2, 4)
    b.rect(stop - 14, second - 40, 18, 13, GLASS)
    b.path(f'M{stop + 9} {second - 14}H{stop + 17}V{second - 36}L{stop + 11} {second - 44}', stroke=INK, width=4)
    hop(a, stop - 46, third, GREEN)
    airliner(b, (a + stop - 46) / 2, third - 6 - tall, .36)
    hop(stop - 46, a, fourth, GREEN)
    facing_left(b, (a + stop - 46) / 2, fourth - 6 - tall, .36)
    hop(a, stop - 46, fifth, METAL)
    hop(stop + 46, c, fifth, GREEN)
    airliner(b, (stop + 46 + c) / 2, fifth - 6 - tall, .36)
    for ground, way, shift in ((third, 1, 8), (fourth, -1, 8), (fifth, 1, 0)):
        for k in (-1, 0, 1):
            walker(b, stop + shift + 26 * k, ground, 50, GREEN, way)


@diagram('ATPL_010_102')
def pro_010_102(b, t):
    """Two equal ways up, CPL or MPL, to the ATPL; seats seen from behind, so the commander sits on the left."""
    low, high, base = 468, 392, 622

    def cockpit(x, foot, scale, seat, color):
        """Airliner cockpit seen from behind with one seat taken: -1 on the left, 1 on the right."""
        with b.group(f'translate({x} {foot}) scale({scale})'):
            b.path('M-150 0V-120Q-140-214 0-214Q140-214 150-120V0Z', '#1a2d45', METAL, 4)
            for side in (-1, 1):
                b.poly([(side * 5, -192), (side * 88, -178), (side * 124, -112), (side * 5, -112)], '#6fa9d8', DARK, 2)
            b.rect(-134, -106, 268, 30, '#2a3b50', DARK, 2, 6)
            b.rect(-13, -78, 26, 78, '#2a3b50', DARK, 2, 4)
            for side in (-1, 1):
                taken = side == seat
                if taken:
                    b.circle(side * 72, -122, 23, '#f0b48c', DARK, 2)
                    b.path(f'M{side * 72 - 29}-128Q{side * 72}-160 {side * 72 + 29}-128Z', DARK, INK, 2)
                    b.path(f'M{side * 72 - 45}-54Q{side * 72 - 45}-98 {side * 72}-98Q{side * 72 + 45}-98 {side * 72 + 45}-54Z', INK, DARK, 2)
                b.rect(side * 72 - 34, -84, 68, 84, color if taken else '#1a2d45', DARK if taken else MUTED, 3, 12)

    def logbook(x, foot, thick):
        b.rect(x - 34, foot - thick, 68, thick, INK, AMBER, 5, 4)
        for y in range(int(foot - thick) + 11, int(foot) - 6, 9):
            b.line(x - 24, y, x + 28, y, METAL, 2)

    b.rect(30, low, 370, base - low, '#17414c', CYAN, 4, 6)
    b.rect(800, low, 370, base - low, '#322b59', PURPLE, 4, 6)
    b.rect(400, high, 400, base - high, '#1d4a38', GREEN, 4, 6)
    b.rect(30, base + 6, 1140, 68, PANEL, MUTED, 3, 6)
    b.text(600, base + 41, t('Classe 1', 'Class 1'), 34, INK, weight=700)
    years = t('ans', 'years')
    for x, name, color in ((215, 'CPL', CYAN), (985, 'MPL', PURPLE)):
        b.text(x, low + 42, name, 48, color, weight=700)
    b.text(215, low + 98, f'18 {years}', 32)
    b.text(985, low + 86, f'18 {years}', 32)
    b.text(985, low + 126, t('copilote', 'co-pilot'), 30, PURPLE, weight=700)
    b.text(600, high + 58, 'ATPL', 60, GREEN, weight=700)
    b.text(600, high + 118, f'21 {years}', 36)
    b.text(600, high + 172, t('commandant de bord', 'commander'), 34, GREEN, weight=700)
    # Light twin with one pilot, nose to the right
    with b.group(f'translate(184 {low - 60})'):
        b.path('M82-56Q88-40 84-14', stroke=CYAN, width=5)
        b.path('M-126-8L-146-66H-122L-88-20Z', METAL, DARK, 2)
        b.path('M-142-10C-90-24-60-28-42-32C-26-60 26-62 48-30C84-26 112-18 126-2C116 14 76 20 40 20H-30C-70 18-110 2-142-2Z', INK, DARK, 1.5)
        b.path('M-30-30C-18-52 22-52 38-29Z', GLASS)
        b.circle(12, -36, 8, '#f0b48c')
        b.path('M2-24Q12-34 22-24Z', CYAN)
        b.path('M-150-10H-108L-114-4H-154Z', METAL, DARK, 1.5)
        for wheel in (92, -4):
            b.line(wheel, 14, wheel, 44, METAL, 6)
            b.circle(wheel, 49, 10, DARK, INK, 3)
        b.path('M-44 6H34V13H-52Z', METAL, DARK, 1.5)
        b.path('M-20-2H52Q66 4 52 18H-8Q-22 10-20-2Z', METAL, DARK, 2)
        b.path('M66-24Q71 6 66 38', stroke=CYAN, width=5)
    cockpit(945, low - 2, .82, 1, PURPLE)
    cockpit(560, high - 2, 1, -1, GREEN)
    logbook(356, low - 4, 20)
    logbook(1126, low - 4, 20)
    logbook(756, high - 4, 128)
    b.callout(970, 172, t('heures de vol', 'flight hours'), (770, high - 122), AMBER, 32, weight=700)


@diagram('ATPL_010_106')
def pro_010_106(b, t):
    """Whoever manoeuvres is orange and has a curved arrow; whoever keeps going is blue and has a straight one."""
    lefts = 30, 412, 794

    def turn(*corners):
        """Orange arrow along the cubic curve of four control points."""
        steps = [i / 12 for i in range(13)]
        b.curve([tuple(sum(k * (1 - s) ** (3 - i) * s ** i * c[axis] for i, (k, c) in enumerate(zip((1, 3, 3, 1), corners))) for axis in (0, 1)) for s in steps], ORANGE, 9, 32)

    names = (('Face à face', 'Head-on'), ('Convergence', 'Converging'), ('Dépassement', 'Overtaking'))
    for left, name in zip(lefts, names):
        b.rect(left, 130, 376, 398, SKY, EDGE, 2, 14)
        b.text(left + 188, 498, t(*name), 34, INK, weight=700)
    # Head-on: each one turns to its own right
    x = lefts[0] + 188
    b.line(x, 236, x, 374, MUTED, 3, '4 10')
    b.aeroplane(x, 194, .58, 180, ORANGE)
    b.aeroplane(x, 416, .58, 0, ORANGE)
    turn((x, 362), (x, 290), (x + 60, 270), (x + 142, 262))
    turn((x, 248), (x, 320), (x - 60, 340), (x - 142, 348))
    # Converging: the orange pilot, flying up the sheet, has the blue one on the right and passes behind
    left = lefts[1]
    b.line(left + 92, 356, left + 92, 244, MUTED, 3, '4 10')
    b.aeroplane(left + 212, 232, .58, 270, PALE_BLUE)
    b.arrow(left + 158, 232, left + 26, 232, PALE_BLUE, 9, size=32)
    b.aeroplane(left + 92, 410, .58, 0, ORANGE)
    turn((left + 92, 356), (left + 92, 300), (left + 328, 370), (left + 328, 152))
    # Overtaking: the faster one leaves the slower one on its left
    left = lefts[2]
    b.aeroplane(left + 138, 268, .58, 0, PALE_BLUE)
    b.arrow(left + 138, 214, left + 138, 156, PALE_BLUE, 9, size=32)
    b.aeroplane(left + 138, 410, .58, 0, ORANGE)
    turn((left + 138, 356), (left + 138, 310), (left + 268, 350), (left + 268, 146))
    # Hierarchy
    b.rect(30, 542, 1140, 158, PANEL, EDGE, 2, 14)
    b.text(48, 598, t('Priorité', 'Priority'), 32, AMBER, 'start', 700)
    spots = 292, 552, 804, 1054
    for x, name in zip(spots, (('ballon', 'balloon'), ('planeur', 'sailplane'), ('dirigeable', 'airship'), ('avion', 'aeroplane'))):
        b.text(x, 674, t(*name), 32)
    for i, x in enumerate((172, 414, 672, 932)):
        b.path(f'M{x} 578L{x + 18} 598L{x} 618' if i else f'M{x} 598H{x + 1}', stroke=AMBER if i else 'none', width=9)
    x = spots[0]
    b.path(f'M{x} 552C{x + 44} 552 {x + 42} 596 {x + 12} 622H{x - 12}C{x - 42} 596 {x - 44} 552 {x} 552Z', INK)
    b.path(f'M{x} 552C{x + 14} 566 {x + 12} 600 {x + 4} 622H{x - 4}C{x - 12} 600 {x - 14} 566 {x} 552Z', METAL)
    b.path(f'M{x - 9} 622L{x - 7} 634M{x + 9} 622L{x + 7} 634', stroke=INK, width=2)
    b.rect(x - 11, 633, 22, 15, INK, radius=3)
    x = spots[1]
    b.path(f'M{x + 14} 586L{x + 88} 554L{x + 84} 550L{x - 4} 582Z', METAL, DARK, 1.5)
    b.path(f'M{x - 86} 596L{x - 84} 562H{x - 72}L{x - 62} 594C{x - 20} 584 {x + 10} 576 {x + 34} 580C{x + 56} 584 {x + 68} 592 {x + 72} 600C{x + 48} 612 {x + 10} 608 {x - 86} 600Z', INK)
    b.path(f'M{x - 98} 560H{x - 66}', stroke=INK, width=6)
    b.path(f'M{x + 22} 581Q{x + 48} 578 {x + 58} 592L{x + 28} 592Z', GLASS)
    b.path(f'M{x + 18} 596L{x - 96} 638L{x - 100} 632L{x - 6} 592Z', METAL, DARK, 1.5)
    x = spots[2]
    b.path(f'M{x - 56} 584L{x - 84} 560V628L{x - 56} 606Z', METAL)
    b.path(f'M{x - 80} 594C{x - 44} 556 {x + 56} 554 {x + 82} 594C{x + 56} 634 {x - 44} 632 {x - 80} 594Z', INK)
    b.path(f'M{x - 14} 624H{x + 38}L{x + 28} 642H{x - 6}Z', METAL, DARK, 1.5)
    b.side_aeroplane(spots[3], 602, .7, 0, gear=False)


@diagram('ATPL_010_107')
def pro_010_107(b, t):
    """Seen from behind and above: the fighter is ahead, slightly higher, on the left; the walls show its height."""
    lefts, width = (30, 412, 794), 376
    names = (('Suivez-moi', 'Follow me'), ('Vous pouvez continuer', 'You may proceed'), ('Posez-vous ici', 'Land here'))

    def flat(x, y, z=0):
        """Direction on the canvas of a vector (right, ahead, up)."""
        return x, -.75 * y - .66 * z

    def aloft(shape, at, scale, color, heading=0, bank=0, climb=0, fin=0, opacity=1):
        """Plan shape drawn in space: heading clockwise from straight ahead, bank positive to the right."""
        h, k, p = (math.radians(a) for a in (heading, bank, climb))
        ahead = math.sin(h) * math.cos(p), math.cos(h) * math.cos(p), math.sin(p)
        level = math.cos(h), -math.sin(h), 0
        above = -math.sin(h) * math.sin(p), -math.cos(h) * math.sin(p), math.cos(p)
        wing = [r * math.cos(k) - n * math.sin(k) for r, n in zip(level, above)]
        up = [n * math.cos(k) + r * math.sin(k) for r, n in zip(level, above)]
        (a, c), (d, e), (f, g) = flat(*wing), flat(*(-v for v in ahead)), flat(*up)
        with b.group(f'matrix({scale * a:.4f} {scale * c:.4f} {scale * d:.4f} {scale * e:.4f} {at[0]:.1f} {at[1]:.1f})'):
            b.path(shape, color, DARK, 2.5, opacity=opacity)
        if fin:
            b.poly([(at[0] + scale * (d * back + f * high), at[1] + scale * (e * back + g * high)) for back, high in ((34, 0), (76, 0), (84, fin), (66, fin))], METAL, DARK, 1.5, opacity=opacity)

    for left, name in zip(lefts, names):
        b.rect(left, 130, width, 366, SKY, EDGE, 2, 14)
        b.text(left + width / 2, 466, t(*name), 32, INK, weight=700)
    radius, lead, over = 75, 70, 26
    for left, spot, side, turn, climb in ((lefts[0], 262, 118, 100, 0), (lefts[1], 292, 102, 150, 75)):
        plane = left + spot, 374

        def track(degrees, height):
            """Canvas point of the left turn, after so many degrees, at a height above the airliner."""
            dx, dy = flat(radius * (math.cos(math.radians(degrees)) - 1) - side, lead + radius * math.sin(math.radians(degrees)), height)
            return plane[0] + dx, plane[1] + dy

        cuts = [turn * i / 12 for i in range(13)]
        path = [track(a, over + climb * math.sin(math.radians(90 * a / turn))) for a in cuts]
        b.poly(path + [track(a, 0) for a in cuts[::-1]], CYAN, opacity=.22)
        if climb:
            b.arrow(plane[0], 296, plane[0], 152, INK, 7, size=30)
            b.curve(path[:-1], CYAN, 8)
            aloft(FIGHTER, path[0], .5, METAL, bank=-25, opacity=.45)
            aloft(FIGHTER, path[-1], .72, METAL, -turn, -40, 8, 34)
        else:
            b.curve([(plane[0], 296), (plane[0] - 4, 236), (plane[0] - 40, 186), (plane[0] - 100, 166), (plane[0] - 176, 162)], INK, 7, 30, '16 12')
            b.curve(path, CYAN, 8, 30)
            aloft(FIGHTER, path[0], .8, METAL, bank=-24, fin=34)
            for way in (-1, 1):
                x, y = path[0]
                b.curve([(x + way * reach, y + 30 + rise) for reach, rise in ((62, -26), (67, -8), (67, 10), (62, 28))], CYAN, 5, 17)
                b.curve([(x + way * reach, y + 30 + rise) for reach, rise in ((67, 10), (67, -8), (62, -26))], CYAN, 5, 17)
        aloft(JET, plane, .82, INK, fin=44)
    # Low pass over the runway, wheels down and lamps on
    left = lefts[2]
    b.rect(left + 2, 366, width - 4, 62, GROUND)
    b.poly([(left + 40, 376), (left + width - 40, 376), (left + width - 14, 418), (left + 14, 418)], '#2c323a', INK, 3)
    b.line(left + 60, 397, left + width - 40, 397, INK, 6, '34 24', 'butt')
    with b.group(f'translate({left + 160} 250)'):
        b.poly([(66, 26), (208, 40), (208, 92)], AMBER, opacity=.55)
        b.path('M-88-8L-112-62H-86L-42-14Z', METAL, DARK, 2)
        b.path('M-116-8C-60-18-10-20 18-22C34-40 62-38 78-16C100-12 118-4 128 4C110 12 60 18 10 18H-90L-116 10Z', '#c3cfdc', DARK, 2)
        b.path('M24-22C38-36 60-34 72-17Z', GLASS)
        b.path('M30 4L-52 22H-86L-30 2Z', METAL, DARK, 2)
        for wheel in (62, -28):
            b.line(wheel, 14, wheel, 40, INK, 6)
            b.circle(wheel, 46, 11, DARK, INK, 3)
        b.circle(66, 26, 9, AMBER, DARK, 2)
    # Replies: rocking wings for the first two signals, wheels and lamps for the third
    b.rect(lefts[0], 510, 758, 190, PANEL, GREEN, 3, 14)
    b.rect(lefts[2], 510, width, 190, PANEL, GREEN, 3, 14)
    b.text(lefts[0] + 28, 548, t('Réponse', 'Reply'), 34, GREEN, 'start', 700)
    b.text(lefts[2] + 28, 548, t('Réponse', 'Reply'), 34, GREEN, 'start', 700)
    rocking(b, 409, 618, 150)
    plane = lefts[2] + 186, 632
    b.poly([(plane[0] + 60, 654), (lefts[2] + width - 12, 642), (lefts[2] + width - 12, 690)], AMBER, opacity=.55)
    for wheel in (76, -8):
        b.line(plane[0] + wheel, 646, plane[0] + wheel, 668, METAL, 6)
        b.circle(plane[0] + wheel, 674, 9, DARK, INK, 3)
    airliner(b, *plane, 1.05)
    b.circle(plane[0] + 60, 653, 8, AMBER, DARK, 2)


@diagram('ATPL_010_116')
def pro_010_116(b, t):
    """Same story three times, worse each time; the sign, the word and the frame tell the phases apart without colour."""
    lefts, width, field = (30, 420, 810), 360, 470
    phases = (('INCERFA', ('doute', 'doubt'), AMBER, '16 12', 5), ('ALERFA', ('crainte', 'apprehension'), ORANGE, None, 5), ('DETRESFA', ('danger grave', 'grave danger'), RED, None, 12))

    def controller(x, foot):
        """Controller at the desk, seen from the side, looking to the right."""
        b.path(f'M{x - 48} {foot}Q{x - 48} {foot - 66} {x - 8} {foot - 70}Q{x + 30} {foot - 66} {x + 30} {foot}Z', BLUE, DARK, 2)
        b.circle(x - 4, foot - 96, 27, '#f0b48c', DARK, 2)
        b.path(f'M{x - 31} {foot - 92}C{x - 40} {foot - 138} {x + 18} {foot - 136} {x + 20} {foot - 110}Q{x - 8} {foot - 116} {x - 12} {foot - 88}Z', '#5a3a22', DARK, 1.5)

    for left, (word, sense, color, dash, thick) in zip(lefts, phases):
        edge = thick / 2
        b.poly([(left + edge, 134 + edge), (left + width - edge, 134 + edge), (left + width - edge, 526 - edge), (left + edge, 526 - edge)], PANEL, color, thick, dash=dash)
        b.text(left + width / 2, 176, word, 44, color, weight=700)
        b.text(left + width / 2, 224, t(*sense), 32)
    for left, color in ((390, ORANGE), (780, RED)):
        b.poly([(left + 4, 304), (left + 27, 332), (left + 4, 360)], color)
    # Doubt: nobody knows where the aircraft is
    x = lefts[0]
    with b.group(f'translate({x + 142} 306) scale(.9)'):
        for shape in ('M-84-10L-122-58H-100L-52-14', 'M-120-6C-96-16-80-16-60-16H78C98-16 116-6 120 2C116 12 98 16 78 16H-40C-70 16-100 6-120-6Z', 'M34 6L-34 30H-50L-8 6'):
            b.path(shape, 'none', INK, 5, '11 9')
    b.text(x + 306, 296, '?', 84, AMBER, weight=700)
    controller(x + 110, 510)
    b.path(f'M{x + 78} 408Q{x + 84} 379 {x + 108} 379M{x + 94} 426Q{x + 110} 440 {x + 128} 436', stroke=INK, width=5)
    b.rect(x + 86, 404, 17, 27, INK, DARK, 2, 7)
    clock(b, x + 246, 432, 48, AMBER)
    # Apprehension: calls and enquiries
    x = lefts[1]
    airliner(b, x + 142, 306, .98)
    b.text(x + 306, 296, '!', 84, ORANGE, weight=700)
    controller(x + 130, 510)
    b.path(f'M{x + 152} 462L{x + 178} 474L{x + 152} 408', stroke=BLUE, width=17)
    b.path(f'M{x + 134} 396Q{x + 156} 414 {x + 160} 440', stroke=INK, width=14)
    for reach in (34, 54, 74):
        b.path(f'M{x + 176 + reach * .87:.1f} {424 - reach * .5:.1f}A{reach} {reach} 0 0 1 {x + 176 + reach * .87:.1f} {424 + reach * .5:.1f}', stroke=ORANGE, width=7)
    # Grave danger: on the ground, help takes off
    x = lefts[2]
    b.rect(x + 12, field, width - 24, 44, GROUND)
    airliner(b, x + 122, field - 4, .84, -5)
    b.path(f'M{x + 12} {field + 14}Q{x + 60} {field - 4} {x + 122} {field + 12}T{x + 236} {field + 14}V{field + 28}H{x + 12}Z', GROUND)
    with b.group(f'translate({x + 206} 330) rotate(5)'):
        b.path('M-34-14L-122-26V-16L-34 14Z', INK, DARK, 1.5)
        b.path('M-118-28L-136-58H-120L-98-24Z', RED, DARK, 1.5)
        b.line(-137, -36, -115, -10, METAL, 5)
        b.path('M-44-18Q-34-36 4-36Q50-34 60 4Q56 24 26 26H-22Q-44 18-44-18Z', INK, DARK, 1.5)
        b.path('M14-28Q44-24 52 0H14Z', GLASS)
        b.path('M-44 6H58L56 14H-40Z', RED)
        b.path('M-12 26V42M26 26V42M-34 42H46Q54 42 58 35', stroke=METAL, width=5)
        b.line(0, -36, 0, -50, METAL, 7)
        b.line(-104, -52, 104, -52, METAL, 7)
    b.arrow(x + 312, 440, x + 312, 372, GREEN, 9, size=30)
    # Who talks to whom: the ATS centre tells the other two
    ground = 652
    b.line(60, ground, 1140, ground, EDGE, 5)
    for middle, name in ((210, t('Exploitant', 'Operator')), (600, t('Centre ATS', 'ATS centre')), (990, 'RCC')):
        b.text(middle, 682, name, 32, INK, weight=700)
    b.rect(145, 588, 130, 64, METAL, DARK, 2, 4)
    b.rect(163, 560, 60, 30, METAL, DARK, 2, 4)
    b.rect(530, 604, 140, 48, METAL, DARK, 2, 4)
    b.poly([(588, 604), (582, 574), (618, 574), (612, 604)], METAL)
    b.poly([(568, 546), (632, 546), (622, 576), (578, 576)], INK, DARK, 2)
    b.rect(925, 588, 130, 64, METAL, DARK, 2, 4)
    b.line(960, 588, 960, 552, INK, 5)
    b.path('M940 552Q960 578 980 552Z', INK)
    for x in (162, 190, 218, 246, 544, 572, 614, 642, 942, 970, 998, 1026):
        b.rect(x - 8, 616, 18, 16, GLASS)
    b.arrow(510, 610, 300, 610, CYAN, 8, size=28)
    b.arrow(690, 610, 900, 610, CYAN, 8, size=28)


@diagram('ATPL_010_127')
def pro_010_127(b, t):
    """Section of the terminal: two amber barriers, the screening and the locked door, on the way to the cockpit."""
    roof, floor, gate, hall = 256, 560, 440, 736
    b.rect(30, roof, 236, floor - roof, '#56616e')
    b.rect(266, roof, gate - 266, floor - roof, '#6b5a2c')
    b.rect(gate, roof, hall - gate, floor - roof, '#1f4f8a')
    b.rect(30, roof - 16, hall - 30, 16, METAL)
    b.rect(30, floor, hall - 30, 14, METAL)
    # Jet bridge, then the aircraft cut open
    b.poly([(hall, 366), (830, 366), (830, floor), (hall, floor)], '#1f4f8a', METAL, 5)
    b.path(f'M822 340H1040C1110 344 1160 420 1168 470C1160 520 1090 {floor + 12} 1030 {floor + 12}H822Z', '#1a3c66', INK, 9)
    b.path('M1090 372Q1130 400 1148 438L1106 442Z', '#6fa9d8', DARK, 2)
    b.path(f'M832 {floor + 1}H1066', stroke=METAL, width=12)
    for x in (884, 944):
        b.path(f'M{x} {floor - 8}V{floor - 42}M{x} {floor - 42}L{x - 14} {floor - 104}M{x} {floor - 42}H{x + 34}', stroke=PALE_BLUE, width=13)
    # Locked cockpit door
    b.rect(1034, 384, 26, floor - 389, AMBER, DARK, 2, 3)
    b.path('M1033 452V436A14 14 0 0 1 1061 436V452', stroke=INK, width=7)
    b.rect(1021, 450, 52, 42, INK, DARK, 3, 6)
    b.circle(1047, 467, 6, DARK)
    b.line(1047, 468, 1047, 480, DARK, 5)
    # Screening: X-ray machine on its belt and walk-through arch
    b.rect(276, floor - 58, 84, 10, DARK)
    b.rect(284, floor - 48, 8, 48, DARK)
    b.rect(342, floor - 48, 8, 48, DARK)
    b.rect(296, floor - 126, 56, 68, AMBER, DARK, 3, 6)
    b.rect(308, floor - 92, 32, 32, DARK)
    b.rect(314, floor - 82, 20, 20, INK, radius=3)
    b.path(f'M374 {floor}V{floor - 176}H432V{floor}', stroke=AMBER, width=14, cap='butt')
    walker(b, 403, floor, 128)
    for x in (92, 192):
        walker(b, x, floor, 128, bag=True)
    for x in (510, 598, 686, 784):
        walker(b, x, floor, 128)
    # Names
    b.callout(353, 190, t('Inspection-filtrage', 'Screening'), (403, floor - 184), AMBER, 32, weight=700)
    b.lines(600, 300, t(('Zone à accès', 'réglementé'), ('Restricted', 'area')), 32, INK, weight=700, gap=1.15)
    b.callout(1016, 218, t('Porte verrouillée', 'Locked door'), (1047, 396), AMBER, 32, weight=700)
    for left, right, name, color in ((34, gate - 6, t('Côté ville', 'Landside'), MUTED), (gate + 6, 1166, t('Côté piste', 'Airside'), PALE_BLUE)):
        middle = (left + right) / 2
        b.path(f'M{left} 596Q{left} 618 {left + 22} 618H{middle - 20}Q{middle} 618 {middle} 638Q{middle} 618 {middle + 20} 618H{right - 22}Q{right} 618 {right} 596', stroke=color, width=6)
        b.text(middle, 666, name, 36, color, weight=700)


@diagram('ATPL_010_128')
def pro_010_128(b, t):
    """Two signs on the snow, and in the sky the answer: rocking wings."""
    snow, cloth = '#e9f0f7', '#e2561a'
    b.rect(30, 130, 1140, 570, '#2f5a45', radius=14)
    b.path('M96 262C170 206 420 214 640 206C700 206 716 262 730 330C748 420 830 436 960 434C1090 432 1126 500 1112 580C1096 660 960 660 760 654C520 662 230 676 130 636C70 600 74 520 82 440C88 360 64 310 96 262Z', snow)

    def fir(x, y, size):
        b.rect(x - .06 * size, y, .12 * size, .2 * size, '#5a3a22')
        for low, wide in ((0, .42), (-.28, .34), (-.56, .25)):
            b.poly([(x - wide * size, y + low * size), (x, y + (low - .52) * size), (x + wide * size, y + low * size)], '#1f4634', '#86a797', 2)

    for x, y in ((66, 232), (140, 222), (226, 214), (316, 210), (408, 212), (500, 208), (592, 206), (680, 214), (64, 338), (62, 440), (64, 540), (76, 640), (738, 300), (1136, 480), (1140, 580), (1124, 676)):
        fir(x, y, 62)
    for x in range(170, 1080, 90):
        fir(x, 690, 58)
    # Cloth on the snow
    b.path('M150 306L238 508L326 306', stroke=cloth, width=36, cap='butt')
    b.path('M690 538H930', stroke=cloth, width=34, cap='butt')
    b.path('M872 470L950 538L872 606', stroke=cloth, width=34, cap='butt')
    b.text(238, 566, 'Assistance', 34, DARK, weight=700)
    b.lines(560, 538, t(('Nous allons', 'par là'), ('We are going', 'this way')), 34, DARK, weight=700, gap=1.15)
    # Survivors and their smoke
    b.path('M520 420C486 376 548 352 516 306C500 276 540 262 530 232C574 254 566 288 562 312C584 352 540 376 552 420Z', '#8593a3', opacity=.85)
    b.path('M536 384Q560 404 556 430H516Q512 408 536 384Z', AMBER, ORANGE, 4)
    b.path('M504 432H568', stroke='#5a3a22', width=11)
    for x, way in ((408, 1), (458, 1)):
        walker(b, x, 436, 84, '#24507f', way)
        b.line(x - 2, 380, x - 17, 346, '#24507f', 7)
    # Reply from the sky
    b.rect(776, 130, 394, 268, SKY, INK, 5, 14)
    rocking(b, 973, 262, 140)
    b.text(973, 362, t('Compris', 'Understood'), 36, INK, weight=700)
