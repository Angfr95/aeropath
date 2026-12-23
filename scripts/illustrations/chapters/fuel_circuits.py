"""Fuel and electrical circuits: path of the fuel, series and parallel, relay, connection of batteries."""
from . import diagram
from .board import AMBER, CYAN, DARK, EDGE, GREEN, INK, MUTED, ORANGE, PANEL, RED
from .controls_air import PALE, SOFT_BLUE, STEEL, turbofan

FUEL, SURFACE = '#2a6db5', '#9fd4ff'   # same fuel as in 022_101
COPPER = '#e08a4a'


def battery(b, x, y, w, h, values=(), plus=-1):
    """Battery centred on (x, y), one terminal at each end; plus is -1 when the + is on the left, 1 on the right."""
    for side in (-1, 1):
        b.rect(x + side * (w / 2 + 5) - 7, y - 15, 14, 30, STEEL, DARK, 2, 3)
    b.rect(x - w / 2, y - h / 2, w, h, PANEL, INK, 4, 10)
    level, size, drop = (y - h / 2 + 20, 38, 16) if len(values) > 1 else (y, 44, 0)
    b.text(x + plus * (w / 2 - 22), level, '+', size, RED, weight=700)
    b.text(x - plus * (w / 2 - 22), level, '−', size, SOFT_BLUE, weight=700)
    b.lines(x, y + drop, values, 32, INK, weight=700, gap=1.1)


@diagram('ATPL_021_113')
def pro_021_113(b, t):
    """Fuel floats on the water of the sump; the submerged pump pushes it through the open valve to the burner."""
    level, water, line = 312, 570, 470
    pump, valve, burner = 560, 815, 1005
    b.poly([(60, level), (700, level), (700, 520), (290, 556), (290, 620), (170, 620), (170, 546), (60, 536)], FUEL)
    b.rect(170, water, 120, 620 - water, CYAN)
    b.line(60, level, 700, level, SURFACE, 5)
    b.rect(pump - 24, line + 30, 48, 32, STEEL)
    # Walls: one outline, open at the top of the vent
    b.poly([(143, 176), (143, 250), (700, 250), (700, 520), (290, 556), (290, 620), (170, 620), (170, 546), (60, 536), (60, 250), (117, 250), (117, 176)], stroke=STEEL, width=10, closed=False)
    for end in (164, 262):
        b.arrow(130, 213, 130, end, INK, 5, size=18)
    # Drain cock, closed: its bar lies across the pipe, that of the open valve lies along it
    b.line(230, 624, 230, 696, STEEL, 16, cap='butt')
    b.circle(230, 660, 21, PANEL, INK, 5)
    b.line(218, 660, 242, 660, INK, 8)

    turbofan(b, 985, 300, .85)
    for colour, width in ((STEEL, 26), (FUEL, 15)):
        b.poly([(pump, line), (burner, line), (burner, 338)], stroke=colour, width=width, closed=False)
    for x in (650, 742, 925):
        b.arrow(x - 26, line, x + 26, line, INK, 5, size=20)
    b.arrow(burner, 440, burner, 338, INK, 5, size=20)
    b.circle(pump, line, 42, PANEL, INK, 6)
    b.poly([(pump + 34, line), (pump - 16, line - 26), (pump - 16, line + 26)], INK)
    b.circle(valve, line, 32, PANEL, AMBER, 7)
    b.line(valve - 18, line, valve + 18, line, AMBER, 10)

    b.text(168, 196, t('Mise à l’air libre', 'Vent'), 32, INK, 'start', 700)
    b.text(385, 281, t('Volume d’expansion : au moins 2 %', 'Expansion space: at least 2%'), 30, INK, weight=600)
    b.text(250, 440, t('Carburant', 'Fuel'), 36, INK, weight=700)
    b.text(pump - 20, 392, t('Pompe de gavage', 'Booster pump'), 32, INK, weight=700)
    b.callout(330, 612, t('Eau au puisard', 'Water in the sump'), (272, 598), CYAN, 32, 'start', 700)
    b.text(272, 666, t('Purge', 'Drain'), 32, INK, 'start', 700)
    b.lines(valve, 546, t(('Vanne', 'coupe-feu'), ('Fire shut-off', 'valve')), 32, AMBER, weight=700, gap=1.15)
    b.text(985, 160, t('Moteur', 'Engine'), 34, INK, weight=700)


@diagram('ATPL_021_114')
def pro_021_114(b, t):
    """Equal lamps on equal batteries: arrows are as wide as the current, 1 in series, 2 per branch and 4 in all in parallel."""
    source, half, r = 540, 215, 42

    def lamp(x, y, bright):
        for reach, veil in ((68, .2), (56, .35)) if bright else ((52, .14),):
            b.circle(x, y, reach, AMBER, opacity=veil)
        b.circle(x, y, r, '#ffe08a' if bright else '#7d652f', INK, 5)
        d = r * .707
        for side in (-1, 1):
            b.line(x - d, y - side * d, x + d, y + side * d, DARK if bright else INK, 5, cap='butt')

    def current(x1, y1, x2, y2, amount):
        b.arrow(x1, y1, x2, y2, AMBER, 5 * amount, size=18 + 7 * amount)

    def wire(points):
        b.poly(points, stroke=STEEL, width=6, closed=False)

    b.line(600, 150, 600, 690, EDGE, 3)
    for x, rails in ((300, (320,)), (900, (265, 405))):
        for y in rails:
            wire([(x - half, source), (x - half, y), (x + half, y), (x + half, source)])
        wire([(x - half, source), (x + half, source)])
        battery(b, x, source, 210, 92, ('24 V',))
    for x in (210, 390):
        lamp(x, 320, False)
    for y in (265, 405):
        lamp(900, y, True)
        current(715, y, 800, y, 2)
        current(1000, y, 1085, y, 2)
    for x in (900 - half, 900 + half):
        b.circle(x, 405, 9, INK)
    current(300 - half, 480, 300 - half, 390, 1)
    current(300 + half, 390, 300 + half, 480, 1)
    current(900 - half, 520, 900 - half, 425, 4)
    current(900 + half, 425, 900 + half, 520, 4)
    b.text(300 - half + 26, 436, t('Courant', 'Current'), 30, AMBER, 'start', 700)
    b.text(300, 160, t('Série', 'Series'), 42, INK, weight=700)
    b.text(900, 160, t('Parallèle', 'Parallel'), 42, INK, weight=700)
    b.text(300, 650, t('Résistance totale plus grande', 'Higher total resistance'), 33, INK, weight=600)
    b.text(900, 650, t('Résistance totale plus petite', 'Lower total resistance'), 33, INK, weight=600)


@diagram('ATPL_021_115')
def pro_021_115(b, t):
    """Two closed loops without a common wire: the field pulls the blade to the left, against its spring."""
    axis, top, source = 385, 230, 610
    hinge = (680, 270)
    # Blade at rest, contact open
    b.line(*hinge, 722, 500, MUTED, 5, dash='4 12')
    # Field of the coil, closing through the blade
    for reach, rise in ((132, 48), (150, 72)):
        for side in (-1, 1):
            y = axis + side * rise
            b.path(f'M{540 - reach} {y}A{reach} {rise} 0 0 1 {540 + reach} {y}A{reach} {rise} 0 0 1 {540 - reach} {y}', stroke=SOFT_BLUE, width=3.5, dash='10 9')
    # Control circuit: thin wire, closed switch, coil on its iron core
    b.poly([(125, source), (60, source), (60, top), (450, top), (450, axis - 46)], stroke=AMBER, width=5, closed=False)
    b.poly([(375, source), (560, source), (560, axis + 46)], stroke=AMBER, width=5, closed=False)
    b.arrow(60, 480, 60, 400, AMBER, 5, size=26)
    b.arrow(510, source, 430, source, AMBER, 5, size=26)
    b.rect(424, axis - 26, 214, 52, STEEL, DARK, 3, 4)
    for x in range(455, 556, 20):
        b.line(x - 5, axis - 46, x + 5, axis + 46, COPPER, 13)
    b.line(178, top, 282, top, INK, 10, cap='butt')
    for x in (170, 290):
        b.circle(x, top, 10, DARK, INK, 5)
    battery(b, 250, source, 230, 88, (t('Batterie', 'Battery'),))
    # Power circuit: thick wire through the blade, pressed on the fixed stud
    b.poly([(775, source), (608, source), (608, 484)], stroke=ORANGE, width=20, closed=False)
    b.rect(616, 470, 20, 28, PALE, DARK, 2, 3)
    b.poly([hinge, (680, top), (1080, top), (1080, source), (1030, source)], stroke=ORANGE, width=20, closed=False)
    b.line(*hinge, 640, 500, DARK, 24)
    b.line(*hinge, 640, 500, INK, 17)
    b.circle(*hinge, 14, DARK, INK, 5)
    b.arrow(850, top, 930, top, DARK, 6, size=20)
    b.arrow(1080, 510, 1080, 580, DARK, 6, size=20)
    b.arrow(700, source, 640, source, DARK, 6, size=20)
    battery(b, 900, source, 230, 88, (t('Batterie', 'Battery'),))
    b.circle(1080, 400, 62, PANEL, ORANGE, 8)
    b.text(1080, 400, 'M', 52, INK, weight=700)
    # Stretched spring, fixed to the case on the right
    b.poly([(662, axis), (694, axis)] + [(702 + 12 * i, axis + (15 if i % 2 else -15)) for i in range(7)] + [(782, axis), (800, axis)], stroke=GREEN, width=6, closed=False)
    b.line(802, axis - 30, 802, axis + 30, STEEL, 12)

    b.text(230, 188, t('Interrupteur fermé', 'Switch closed'), 32, INK, weight=700)
    b.text(84, 300, t('moins de 1 A', 'less than 1 A'), 36, AMBER, 'start', 700)
    b.callout(250, 480, t('Bobine', 'Coil'), (458, 418), COPPER, 34, weight=700)
    b.text(560, 206, t('Champ', 'Field'), 34, SOFT_BLUE, weight=700)
    b.callout(736, 296, 'Contact', (676, 296), INK, 32, 'start', 700)
    b.text(784, 446, t('Ressort', 'Spring'), 32, GREEN, weight=700)
    b.text(880, 186, '400 A', 44, ORANGE, weight=700)
    b.text(1002, 400, t('Démarreur', 'Starter'), 32, INK, 'end', 700)


@diagram('ATPL_021_116')
def pro_021_116(b, t):
    """Three equal batteries: end to end the free terminals are 36 V apart, side by side they stay 12 V apart."""
    w, h, out, span = 126, 112, 580, 524
    one = ('12 V', '20 Ah')
    b.line(600, 150, 600, 690, EDGE, 3)
    # Series: a single chain
    row, step = 340, 180
    b.line(300 - step, row, 300 + step, row, INK, 9)
    b.poly([(300 - step, row), (38, row), (38, out)], stroke=SOFT_BLUE, width=9, closed=False)
    b.poly([(300 + step, row), (562, row), (562, out)], stroke=RED, width=9, closed=False)
    for i in (-1, 0, 1):
        battery(b, 300 + i * step, row, w, h, one, 1)
    # Parallel: one rail for every +, one for every -
    for y in (258, 380, 502):
        b.line(900, y, 638, y, SOFT_BLUE, 9)
        b.line(900, y, 1162, y, RED, 9)
        battery(b, 900, y, w, h, one, 1)
    b.line(638, 258, 638, out, SOFT_BLUE, 9)
    b.line(1162, 258, 1162, out, RED, 9)
    # Between the free terminals: what is gained is large and amber
    for left, name, volts, hours in ((38, t('Série', 'Series'), 36, 20), (638, t('Parallèle', 'Parallel'), 12, 60)):
        middle = left + span / 2
        b.text(middle, 160, name, 42, INK, weight=700)
        for x, sign, colour in ((left, '−', SOFT_BLUE), (left + span, '+', RED)):
            b.circle(x, out, 11, DARK, colour, 6)
            b.arrow(middle, out, x + (22 if x < middle else -22), out, INK, 4, size=18)
            b.text(x, 634, sign, 50, colour, weight=700)
        for x, value, gained in ((middle - 105, f'{volts} V', volts > 12), (middle + 105, f'{hours} Ah', hours > 20)):
            b.text(x, 640, value, 62 if gained else 44, AMBER if gained else INK, weight=700)
