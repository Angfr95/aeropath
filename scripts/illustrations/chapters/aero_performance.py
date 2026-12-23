"""Principles of flight and performance: venturi, sections, wings, streamlines, induced drag, margins, climb and power."""
import cmath
import math

from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, GREEN, GROUND, INK, MUTED, ORANGE, PURPLE, RED, polar, section
from .clouds_airspace import clock

METAL, STEEL = '#9db2c8', '#27415f'


@diagram('ATPL_081_101')
def pro_081_101(b, t):
    """Throat half as high as the inlet: speed doubles, dynamic pressure is four times larger, the total stays level."""
    axis, wide, narrow, floor, total = 270, 96, 48, 640, 180
    inlet, throat, outlet = 200, 600, 1000

    def half(x):
        """Half-height of the duct, with smooth transitions between the three straight parts."""
        away = min(1, max(0, (abs(x - throat) - 90) / 230))
        return narrow + (wide - narrow) * (1 - math.cos(math.pi * away)) / 2

    xs = range(40, 1161, 20)
    for side in (-1, 1):
        wall = [(x, axis + side * half(x)) for x in xs]
        b.poly(wall + [(1160, axis + side * (wide + 26)), (40, axis + side * (wide + 26))], STEEL)
        b.curve(wall, INK, 5)
    for level in (-.8, -.4, 0, .4, .8):
        b.curve([(x, axis + level * half(x)) for x in xs], '#5f7f9f', 3)
    for x, speed in ((inlet, 1), (throat, 2), (outlet, 1)):
        for level in (-.4, .4):
            y = axis + level * half(x)
            b.arrow(x - 40 * speed, y, x + 40 * speed, y, CYAN, 8, size=24)

    b.line(inlet - 60, floor - total, outlet + 60, floor - total, INK, 3, '12 8')
    for x, share, name in ((inlet, .2, t('Entrée', 'Inlet')), (throat, .8, t('Col', 'Throat')), (outlet, .2, t('Sortie', 'Outlet'))):
        b.rect(x - 48, floor - total, 96, total * share, CYAN)
        b.rect(x - 48, floor - total * (1 - share), 96, total * (1 - share), AMBER)
        b.rect(x - 48, floor - total, 96, total, 'none', INK, 3)
        b.text(x, 672, name, 32, INK, weight=700)
    b.text(throat, 184, t('Débit constant : A × V', 'Constant flow: A × V'), 30, INK, weight=700)
    b.text(400, 432, t('Pression totale constante', 'Constant total pressure'), 30, INK, weight=700)
    b.lines(400, 566, t(('Pression', 'statique'), ('Static', 'pressure')), 30, AMBER, weight=700)
    b.lines(800, 566, t(('Pression', 'dynamique'), ('Dynamic', 'pressure')), 30, CYAN, weight=700)
    b.line(312, 590, 256, 590, AMBER, 3)
    b.line(712, 550, 656, 550, CYAN, 3)


@diagram('ATPL_081_102')
def pro_081_102(b, t):
    """Section to scale, 14 % thick and 4 % cambered: every reference line has its own colour."""
    chord, thick = 800, .14
    place = b.aerofoil(480, 408, chord, 5, STEEL, thick=thick, edge=INK)
    mean = lambda along: sum(section(along, thick=thick)) / 2
    b.line(*place(0), *place(1), AMBER, 4, '16 9')
    b.curve([place(i / 24, mean(i / 24)) for i in range(25)], CYAN, 5)

    low, high = section(.3, thick=thick)
    middle = place(.3, (low + high) / 2)
    for end in (low, high):
        b.arrow(*middle, *place(.3, end), GREEN, 6, size=20)
    for end in (0, mean(.46)):
        b.arrow(*place(.46, mean(.46) / 2), *place(.46, end), PURPLE, 5, size=13)
    radius, lean = 1.1019 * thick ** 2, math.atan(.2)
    centre = place(radius * math.cos(lean), radius * math.sin(lean))
    b.circle(*centre, radius * chord, 'none', ORANGE, 5)

    for y in (340, 400, 460):
        b.arrow(40, y, 190, y, BLUE, 7, size=24)
    b.lines(40, 270, t(('Écoulement', 'libre'), ('Free', 'stream')), 30, BLUE, 'start', 700)
    b.callout(260, 200, t('Bord d’attaque', 'Leading edge'), place(0), INK, 30)
    b.callout(1030, 372, t('Bord de fuite', 'Trailing edge'), place(1), INK, 30)
    b.callout(575, 236, t('Épaisseur maximale', 'Maximum thickness'), place(.3, high - .004), GREEN, 30)
    b.callout(885, 300, t('Ligne moyenne', 'Camber line'), place(.68, mean(.68)), CYAN, 30)
    b.callout(300, 570, t('Rayon de bord d’attaque', 'Nose radius'), (centre[0], centre[1] + radius * chord), ORANGE, 30)
    b.callout(655, 610, t('Cambrure', 'Camber'), place(.46, -.008), PURPLE, 30)
    b.callout(930, 580, t('Corde', 'Chord line'), place(.8), AMBER, 30)


@diagram('ATPL_081_103')
def pro_081_103(b, t):
    """The same half-spans in both views: sweep is only seen from above, dihedral only from the front."""
    middle, half, root, tip = 600, 430, 170, 68
    quarter, sweep, dihedral = 236, math.radians(22), math.radians(8)
    back = half * math.tan(sweep)
    front, rise = 652, half * math.tan(dihedral)
    left, right = middle - half, middle + half

    b.path(f'M{middle} 132C{middle - 24} 142 {middle - 30} 172 {middle - 30} 210V400C{middle - 30} 440 {middle - 14} 462 {middle} 474C{middle + 14} 462 {middle + 30} 440 {middle + 30} 400V210C{middle + 30} 172 {middle + 24} 142 {middle} 132Z', STEEL, METAL, 3)
    wing = [(middle, quarter - root / 4), (right, quarter + back - tip / 4), (right, quarter + back + tip * .75), (middle, quarter + root * .75),
            (left, quarter + back + tip * .75), (left, quarter + back - tip / 4)]
    b.poly(wing, BLUE, opacity=.35)
    b.poly(wing, stroke=INK, width=4)
    b.poly([(left, quarter + back), (middle, quarter), (right, quarter + back)], stroke=AMBER, width=4, closed=False, dash='14 9')
    b.line(middle, quarter - root / 4, middle, quarter + root * .75, GREEN, 8)
    b.line(left, quarter + back - tip / 4, left, quarter + back + tip * .75, PURPLE, 8)

    b.line(middle, quarter, 1080, quarter, MUTED, 3, '4 9')
    b.curve([(middle + dx, quarter + dy) for dx, dy in (polar(400, 90 + 22 * i / 8) for i in range(9))], AMBER, 5)

    gauge = 512
    for x in (left, right):
        b.line(x, quarter + back + tip * .75 + 8, x, front - rise - 8, MUTED, 2.5, '4 8')
    b.measure(left, gauge, right, gauge, t('Envergure b', 'Span b'), INK, 30)

    b.line(120, front, 1080, front, MUTED, 3, '4 9')
    b.poly([(middle - 5, front - 120), (middle + 5, front - 120), (middle + 8, front - 30), (middle - 8, front - 30)], METAL)
    for side in (-1, 1):
        b.poly([(middle, front - 7), (middle + side * half, front - rise - 3), (middle + side * half, front - rise + 3), (middle, front + 7)], INK)
    b.circle(middle, front - 12, 34, STEEL, METAL, 3)
    b.curve([(middle + dx, front + dy) for dx, dy in (polar(330, 90 - 8 * i / 4) for i in range(5))], RED, 6)

    b.callout(880, 168, t('Corde d’emplanture', 'Root chord'), (middle + 4, quarter - 28), GREEN, 28)
    b.callout(170, 270, t('Corde d’extrémité', 'Tip chord'), (left, quarter + back - tip / 4), PURPLE, 28)
    b.callout(330, 200, t('Quart de corde', 'Quarter chord'), (middle - 200, quarter + 200 * math.tan(sweep)), AMBER, 28)
    b.text(1010, 312, t('Flèche', 'Sweep'), 32, AMBER, 'start', 700)
    b.text(1092, 236, t('Axe', 'Lateral'), 26, MUTED, 'start', 600)
    b.text(1092, 268, t('latéral', 'axis'), 26, MUTED, 'start', 600)
    b.text(458, 352, t('Surface alaire S', 'Wing area S'), 27, '#b5d0fa', weight=700)
    b.text(middle + 346, front - 23, t('Dièdre', 'Dihedral'), 32, RED, 'start', 700)


@diagram('ATPL_081_104')
def pro_081_104(b, t):
    """Exact plane flow around a Joukowski section with the Kutta condition: lines, stagnation point and pressure zones."""
    centre, alpha, unit, left, right = -.09 + .08j, math.radians(6), 122, 30, 1170
    radius = abs(1 - centre)
    circulation = 2 * radius * math.sin(alpha + math.asin(centre.imag / radius))
    canvas = lambda zeta: (lambda z: (590 + unit * z.real, 418 - unit * z.imag))((zeta + 1 / zeta) * cmath.exp(-1j * alpha))

    def speed(zeta):
        """Complex velocity of the air, in units of the free stream."""
        s = zeta - centre
        flow = cmath.exp(-1j * alpha) - radius ** 2 * cmath.exp(1j * alpha) / s ** 2 + 1j * circulation / s
        return (flow / (1 - 1 / zeta ** 2)).conjugate()

    def follow(zeta, way=1):
        """Streamline from a point to the edge of the sheet, downstream or upstream (way = -1)."""
        def slope(at):
            v = speed(at)
            return way * .03 * v / abs(v) / (1 - 1 / at ** 2)
        track = [canvas(zeta)]
        while left < track[-1][0] < right or len(track) == 1:
            zeta += slope(zeta + slope(zeta) / 2)
            track.append(canvas(zeta))
        return track

    def outside(x, y):
        """Point of the circle plane that lands on a canvas point."""
        z = complex(x - 590, 418 - y) / unit * cmath.exp(1j * alpha)
        root = cmath.sqrt(z * z - 4)
        return max((z + root) / 2, (z - root) / 2, key=abs)

    def isobar(level, start, end):
        """Zone where the pressure change exceeds a level, searched inwards on rays between two angles in degrees."""
        inner, outer, skin = [], [], radius * 1.001
        for degrees in range(start, end + 1, 2):
            ray = cmath.exp(1j * math.radians(degrees))
            beyond = lambda reach: (1 - abs(speed(centre + reach * ray)) ** 2) / level > 1
            far = 3.2
            while far > skin and not beyond(far):
                far -= .05
            near, far = max(skin, far), max(skin, far) + .05
            for _ in range(7):
                half = (near + far) / 2
                near, far = (half, far) if beyond(half) else (near, half)
            inner.append(canvas(centre + skin * ray))
            outer.append(canvas(centre + near * ray))
        return outer + inner[::-1]

    for level in (-.6, -.9, -1.4):
        b.poly(isobar(level, 3, 190), BLUE, opacity=.3)
    for level in (.26, .4, .6):
        b.poly(isobar(level, 180, 351), ORANGE, opacity=.24)

    stop = centre - radius * cmath.exp(1j * (2 * alpha + math.asin(centre.imag / radius)))
    dividing = follow(centre + (stop - centre) * 1.004, -1)
    tracks = {step: follow(outside(left + 1, dividing[-1][1] - 46 * step)) for step in (-3, -2, -1, 1, 2, 3, 4)}
    b.curve(dividing[::4] + dividing[-1:], CYAN, 4)
    for track in tracks.values():
        b.curve(track[::4], CYAN, 4)
        for goal in (60, 1150):
            i = min(range(4, len(track)), key=lambda n: abs(track[n][0] - goal))
            b.arrow(*track[i - 4], *track[i], CYAN, 4, size=16)

    wake = follow(1.02 + 0j)
    spread = lambda x: 3 + 11 * (x - wake[0][0]) / (right - wake[0][0])
    ribbon = wake[::6] + wake[-1:]
    b.poly([(x, y - spread(x)) for x, y in ribbon] + [(x, y + spread(x)) for x, y in ribbon[::-1]], '#8793a3', opacity=.85)
    skin = [canvas(centre + radius * cmath.exp(1j * math.radians(a))) for a in range(-5, 356, 3)]
    b.poly(skin, '#c9d8e8', INK, 3)

    marks = {}
    for name, x, step in (('up', 262, 2), ('down', 1000, 2)):
        track = tracks[step]
        i = min(range(len(track)), key=lambda n: abs(track[n][0] - x))
        piece = track[i - 18:i + 19:4]
        b.curve(piece, GREEN, 9, 28)
        marks[name] = piece[4]
    b.circle(*canvas(stop), 11, RED, INK, 3)

    b.callout(170, 168, t('Déflexion amont', 'Upwash'), marks['up'], GREEN, 29)
    b.callout(1015, 168, t('Déflexion aval', 'Downwash'), marks['down'], GREEN, 29)
    b.callout(585, 168, t('Air rapide, pression basse', 'Fast air, low pressure'), (440, 351), '#8fb8f7', 29)
    b.callout(150, 672, t('Point d’arrêt', 'Stagnation point'), canvas(stop), RED, 29)
    b.callout(590, 672, t('Air plus lent, pression plus forte', 'Slower air, higher pressure'), (520, 445), ORANGE, 29)
    b.callout(1040, 672, t('Sillage', 'Wake'), wake[-45], '#b9c3cf', 29)


@diagram('ATPL_081_105')
def pro_081_105(b, t):
    """The local force is square to the local airflow, so it leans back by the induced angle."""
    induced, reach, high = math.radians(13), 370, 330
    x, y, start, level = 790, 520, 50, 440
    b.aerofoil(x, y, 440, 17, '#c9d8e8')

    b.arrow(start, level, start + reach, level, BLUE, 10, size=32)
    b.arrow(start, level, start + reach * math.cos(induced), level + reach * math.sin(induced), ORANGE, 10, size=32)
    b.curve([(start + dx, level + dy) for dx, dy in (polar(reach + 16, 90 + 13 * i / 4) for i in range(5))], PURPLE, 6)
    b.text(start, level - 40, t('Écoulement libre', 'Free stream'), 32, BLUE, 'start', 700)
    b.text(start, level + 118, t('Écoulement local', 'Local airflow'), 32, ORANGE, 'start', 700)
    b.lines(start + reach + 34, level + 40, t(('Angle', 'induit'), ('Induced', 'angle')), 32, PURPLE, 'start', 700)

    b.line(x - 170 * math.cos(induced), y - 170 * math.sin(induced), x + 110 * math.cos(induced), y + 110 * math.sin(induced), ORANGE, 5, '12 9')
    tip = x + high * math.tan(induced)
    b.line(x, y, x, y - high + 20, CYAN, 6, '16 10', 'butt')
    b.poly([(x, y - high), (x - 11, y - high + 26), (x + 11, y - high + 26)], CYAN)
    b.arrow(x, y, tip, y - high, ORANGE, 12, size=38)
    b.arrow(x, y - high - 14, tip, y - high - 14, RED, 11, size=30)
    corner = 34
    b.poly([(x + corner * math.sin(induced), y - corner * math.cos(induced)),
            (x + corner * (math.sin(induced) + math.cos(induced)), y - corner * (math.cos(induced) - math.sin(induced))),
            (x + corner * math.cos(induced), y + corner * math.sin(induced))], stroke=ORANGE, width=4, closed=False)
    b.circle(x, y, 10, INK, DARK, 3)
    b.text(x - 24, 330, t('Portance', 'Lift'), 34, CYAN, 'end', 700)
    b.text(x + 82, 330, t('Force locale', 'Local force'), 34, ORANGE, 'start', 700)
    b.text(tip + 20, y - high - 14, t('Traînée induite', 'Induced drag'), 34, RED, 'start', 700)


@diagram('ATPL_032_101')
def pro_032_101(b, t):
    """Bell curve to scale: half of the take-offs exceed the gross distance, almost none exceed the net one."""
    ground, high, spread = 560, 270, 72
    at = lambda metres: 160 + (metres - 800) * 1.55
    bell = lambda metres: ground - high * math.exp(-((metres - 1000) / spread) ** 2 / 2)
    below, above = range(800, 1001, 10), range(1000, 1401, 10)
    b.poly([(at(800), ground)] + [(at(m), bell(m)) for m in below] + [(at(1000), ground)], CYAN, opacity=.3)
    b.poly([(at(1000), ground)] + [(at(m), bell(m)) for m in above] + [(at(1400), ground)], CYAN, opacity=.62)
    b.curve([(at(m), bell(m)) for m in range(800, 1401, 10)], CYAN, 5)

    b.rect(30, ground, 1140, 18, METAL)
    for x in range(170, 1160, 50):
        b.rect(x, ground + 7, 24, 4, DARK)
    b.poly([(126, ground - 6), (140, ground - 6), (130, ground + 24), (116, ground + 24)], '#0d1b30')
    b.side_aeroplane(72, ground - 17, .4)
    for x in (126, 140):
        b.line(x, ground - 8, x - 10, ground + 26, INK, 3)
    for metres in range(800, 1401, 100):
        b.line(at(metres), ground + 18, at(metres), ground + 32, INK, 3)
        b.text(at(metres), ground + 54, t(f'{metres:,}'.replace(',', ' '), f'{metres:,}'), 26, INK)
    b.text(600, 666, t('Distance de décollage (m)', 'Take-off distance (m)'), 30, INK, weight=600)

    gross, net = at(1000), at(1250)
    b.line(gross, 236, gross, ground, INK, 6)
    b.line(net, 236, net, ground, AMBER, 6)
    b.measure(gross + 4, 262, net - 4, 262, t('Marge', 'Margin'), AMBER, 34, 28)
    b.text(gross, 160, t('Brute', 'Gross'), 36, INK, weight=700)
    b.text(gross, 198, t('moyenne de la flotte', 'fleet average'), 28, INK)
    b.text(net, 200, t('Nette', 'Net'), 36, AMBER, weight=700)
    b.lines(725, 372, t(('une fois', 'sur deux'), ('one time', 'in two')), 32, CYAN, weight=700)
    b.line(648, 394, 536, 466, CYAN, 3)
    b.lines(980, 420, t(('très', 'improbable'), ('very', 'unlikely')), 32, AMBER, weight=700)
    b.arrow(980, 470, 980, 540, AMBER, 5, size=20)


@diagram('ATPL_032_102')
def pro_032_102(b, t):
    """Same height, base shortened by a third by the headwind: the path over the ground is the steeper one."""
    start, ground, high, air = 130, 540, 290, 870
    over = air * 2 / 3
    b.rect(30, ground, 1140, 10, GROUND)
    b.poly([(start, ground), (start + air, ground), (start + air, ground - high)], BLUE, opacity=.16)
    b.poly([(start, ground), (start + over, ground), (start + over, ground - high)], ORANGE, opacity=.2)
    b.line(start + over, ground, start + over, ground - high, ORANGE, 3, '10 8')

    trunk = start + over
    b.rect(trunk - 7, ground - 60, 14, 60, '#8a6b4a')
    for low, wide in ((-50, 46), (-105, 38), (-160, 28)):
        b.poly([(trunk - wide, ground + low), (trunk + wide, ground + low), (trunk, ground + low - 75)], '#3f8f5f', DARK, 2)

    b.arrow(start, ground, start + air, ground - high, BLUE, 8, size=30)
    b.arrow(start, ground, start + over, ground - high, ORANGE, 8, size=30)
    for reach, base, color in ((300, over, ORANGE), (370, air, BLUE)):
        slope = math.degrees(math.atan2(high, base))
        b.curve([(start + dx, ground + dy) for dx, dy in (polar(reach, 90 - slope * i / 8) for i in range(9))], color, 6)
    b.side_aeroplane(start - 14, ground - 26, .72, 14, INK)

    b.measure(start, ground + 34, start + over, ground + 34, '', ORANGE)
    b.text(start + over / 2, ground + 64, t('Distance sol (GS)', 'Ground distance (GS)'), 30, ORANGE, weight=700)
    b.measure(start, ground + 102, start + air, ground + 102, '', BLUE)
    b.text(start + air / 2, ground + 132, t('Distance air (TAS)', 'Air distance (TAS)'), 30, BLUE, weight=700)
    b.line(start + over, ground - high, start + air + 60, ground - high, MUTED, 3, '4 8')
    b.measure(start + air + 40, ground, start + air + 40, ground - high, '', INK)
    b.lines(start + air + 58, ground - high / 2, t(('Hauteur', 'gagnée'), ('Height', 'gained')), 28, INK, 'start', 700)

    b.callout(330, 300, t('Trajectoire sol', 'Path over the ground'), (start + 330, ground - 330 * high / over), ORANGE, 32, weight=700)
    b.line(870, 376, 870, ground - 740 * high / air + 8, BLUE, 3)
    b.lines(876, 416, t(('Trajectoire', 'dans l’air'), ('Path through', 'the air')), 32, BLUE, weight=700)
    b.callout(850, 500, 'Obstacle', (trunk + 36, ground - 56), '#7fd19c', 30)
    b.arrow(1090, 176, 800, 176, CYAN, 14, size=44)
    b.text(780, 176, t('Vent de face', 'Headwind'), 34, CYAN, 'end', 700)


@diagram('ATPL_032_103')
def pro_032_103(b, t):
    """Power = (V³ + 1/V) / 2 with VMD as the unit: the minimum is at 0.76 VMD and the tangent touches at VMD."""
    left, floor, wide, high = 110, 590, 640, 215
    power = lambda v: (v ** 3 + 1 / v) / 2
    at = lambda v, p=None: (left + wide * v, floor - high * (power(v) if p is None else p))
    slowest = 3 ** -.25
    sweep = lambda start, end: [at(start + (end - start) * i / 40) for i in range(41)]

    b.arrow(left, floor, 1160, floor, INK, 4, size=20)
    b.arrow(left, floor, left, 150, INK, 4, size=20)
    b.line(left, floor, *at(1.42, 1.42), GREEN, 5)
    b.curve(sweep(1, 1.5), CYAN, 9)
    b.curve(sweep(.27, 1), RED, 9, dash='4 17')
    for v, color in ((slowest, AMBER), (1, GREEN)):
        b.line(*at(v), at(v)[0], floor, color, 3, '4 9')
        b.circle(*at(v), 15, color, DARK, 3)

    x = at(slowest)[0]
    clock(b, x, floor + 34, 24, AMBER)
    post = at(1)[0]
    b.path(f'M{post - 22} {floor + 60}V{floor + 30}Q{post - 22} {floor + 10} {post} {floor + 10}Q{post + 22} {floor + 10} {post + 22} {floor + 30}V{floor + 60}Z', INK, GREEN, 4)
    b.rect(post - 22, floor + 24, 44, 9, GREEN)

    b.lines(left + 20, 146, t(('Puissance nécessaire',), ('Power required',)), 30, INK, 'start', 600)
    b.text(1164, floor + 34, t('Vitesse propre', 'True airspeed'), 30, INK, 'end', 600)
    b.text(left, floor + 34, t('Sans vent', 'Still air'), 28, MUTED, 'start')
    b.callout(x, 250, 'VMP', (x, at(slowest)[1] - 16), AMBER, 36, weight=700)
    b.text(x, 210, t('autonomie maximale', 'maximum endurance'), 32, AMBER, weight=600)
    b.callout(972, 462, 'VMD', (post + 12, at(1)[1] + 10), GREEN, 36, weight=700)
    b.text(972, 508, t('rayon d’action maximal', 'maximum range'), 32, GREEN, weight=600)
    b.lines(left + 24, 372, t(('Vitesse', 'instable'), ('Unstable', 'speed')), 32, RED, 'start', 700)
    b.line(left + 172, 346, at(.4)[0] - 14, at(.4)[1] + 6, RED, 3)


@diagram('ATPL_032_104')
def pro_032_104(b, t):
    """Balanced forces drawn to scale at 15 degrees: weight = L / cos, thrust = drag + weight x sine."""
    x, y, climb, weight, drag = 610, 412, math.radians(15), 280, 185
    path = lambda along, up=0: (x + along * math.cos(climb) - up * math.sin(climb), y - along * math.sin(climb) - up * math.cos(climb))
    across, back = weight * math.cos(climb), weight * math.sin(climb)

    b.line(*path(-480), *path(540), MUTED, 4, '3 11')
    corner = path(-480)
    b.line(*corner, corner[0] + 330, corner[1], INK, 3)
    b.curve([(corner[0] + dx, corner[1] + dy) for dx, dy in (polar(220, 90 - 15 * i / 6) for i in range(7))], PURPLE, 6)
    b.side_aeroplane(x, y, .95, 15, '#8fa3b8', gear=False)

    b.arrow(x, y, *path(0, across), CYAN, 12, size=36)
    b.arrow(x, y, *path(drag + back), GREEN, 12, size=36)
    b.arrow(x, y, *path(-drag), RED, 12, size=36)
    for (x1, y1), (x2, y2), color in (((x, y), path(0, -across), '#ffe3ae'), (path(0, -across), (x, y + weight), ORANGE)):
        angle = math.atan2(y2 - y1, x2 - x1)
        b.line(x1, y1, x2 - 18 * math.cos(angle), y2 - 18 * math.sin(angle), color, 7, '14 8', 'butt')
        b.poly([(x2, y2)] + [(x2 - 26 * math.cos(angle + side), y2 - 26 * math.sin(angle + side)) for side in (.42, -.42)], color)
    b.arrow(x, y, x, y + weight, AMBER, 12, size=36)
    b.circle(x, y, 12, INK, DARK, 3)

    b.text(path(0, across)[0] + 34, 162, t('Portance', 'Lift'), 36, CYAN, 'start', 700)
    b.text(path(drag + back)[0] - 20, path(drag + back)[1] - 44, t('Poussée', 'Thrust'), 36, GREEN, weight=700)
    b.text(path(-drag)[0] - 10, path(-drag)[1] - 52, t('Traînée', 'Drag'), 36, RED, weight=700)
    b.text(x - 24, 600, t('Poids', 'Weight'), 36, AMBER, 'end', 700)
    b.text(x + 78, 588, t('Poids × cosinus', 'Weight × cosine'), 32, '#ffe3ae', 'start', 700)
    b.text(x + 88, 676, t('Poids × sinus', 'Weight × sine'), 32, ORANGE, 'start', 700)
    b.text(corner[0] - 10, corner[1] + 36, t('Angle de montée', 'Climb angle'), 32, PURPLE, 'start', 700)
