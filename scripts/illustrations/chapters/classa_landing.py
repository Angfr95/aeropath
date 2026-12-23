"""Class A en route and landing: climb schedule, drift-down, required landing distance, mass limits, cruise to wheel stop."""
import math

from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, GREEN, GROUND, INK, MUTED, ORANGE, PURPLE, RED, polar
from .classa_takeoff import METAL, WATER, climb_from, jet, trace
from .drag_runways import runway_side
from .winds_automation import drop


def aloft(b, x, y, scale, turn=0, failed=False):
    """Twin-jet with its gear up, centred on a point of its path."""
    a = math.radians(turn)
    jet(b, x + scale * (48 * math.sin(a) - 14 * math.cos(a)), y + scale * (48 * math.cos(a) + 14 * math.sin(a)), scale, turn, False, failed)


def drift(start, level, floor, reach):
    """Height on the sheet after a failure: level while the speed falls, then a descent that flattens towards the floor."""
    return lambda x: level + (floor - level) * (1 - math.exp(-max(0, x - start) / reach))


def hot_brake(b, x, y, radius=32):
    b.circle(x, y, radius, ORANGE, INK, 3)
    b.circle(x, y, radius * .36, DARK, INK, 3)
    for hole in range(0, 360, 45):
        dx, dy = polar(radius * .69, hole)
        b.circle(x + dx, y + dy, radius * .1, DARK)


@diagram('ATPL_032_115')
def pro_032_115(b, t):
    """The speed that is held gives its colour to its half of the climb; the arrows tell what the other two do."""
    top, crossover, bottom, middle = 172, 420, 670, 350
    path = lambda x: crossover - .53 * (x - middle) + .00016 * (x - middle) ** 2
    b.rect(30, top, 1140, crossover - top, PURPLE, opacity=.1)
    b.rect(30, crossover, 1140, bottom - crossover, CYAN, opacity=.1)
    b.line(30, top, 1170, top, MUTED, 3, '4 10')
    b.line(30, crossover, 1170, crossover, AMBER, 6)
    b.curve(trace(path, 44, middle), CYAN, 9)
    b.curve(trace(path, middle, 640), PURPLE, 9, 32)
    aloft(b, middle, crossover, .72, 28)

    b.text(44, 146, 'Tropopause', 28, MUTED, 'start', 700)
    b.lines(44, crossover - 56, t(('Altitude de', 'conjonction'), ('Crossover', 'altitude')), 34, AMBER, 'start', 700)
    b.text(300, 232, t('Mach constant', 'Constant Mach'), 38, PURPLE, weight=700)
    b.text(440, 540, t('IAS constante', 'Constant IAS'), 38, CYAN, weight=700)

    high, low = 325, 545
    for x, name, color, above, below in ((780, 'IAS', CYAN, 1, 0), (935, 'TAS', INK, 1, -1), (1090, 'Mach', PURPLE, 0, -1)):
        b.text(x, 214, name, 42, color, weight=700)
        for y, way in ((high, above), (low, below)):
            if way:
                b.arrow(x, y - 62 * way, x, y + 62 * way, color, 18, size=54)
            else:
                for side in (-1, 1):
                    b.line(x - 38, y + 15 * side, x + 38, y + 15 * side, color, 15, cap='butt')


@diagram('ATPL_032_116')
def pro_032_116(b, t):
    """The aeroplane flies the upper path; the margin above the summit is taken from the lower one."""
    level, fail, leave, size, peak = 226, 170, 400, .62, 720
    gross, net = drift(leave, level, 350, 210), drift(leave, level, 440, 210)
    top = net(peak) + 94
    b.terrain([(30, 668), (110, 640), (190, 652), (290, 588), (350, 606), (470, 520), (520, 540), (610, 506), (650, 518), (peak, top),
               (780, 524), (815, 512), (900, 586), (960, 556), (1060, 628), (1110, 610), (1170, 650)])
    b.poly(trace(gross, leave, 1130) + trace(net, leave, 1130)[::-1], AMBER, opacity=.12)
    b.curve(trace(net, leave, 1130), AMBER, 8, dash='18 16')
    b.line(30, level, leave, level, BLUE, 8)
    b.curve(trace(gross, leave, 1130), BLUE, 8)
    aloft(b, fail, level, size, failed=True)
    aloft(b, 860, gross(860), size, -4, failed=True)

    b.text(fail, level - 66, t('Panne', 'Failure'), 36, RED, weight=700)
    b.line(fail, level + 40, fail, level + 84, MUTED, 3)
    b.line(leave, level + 14, leave, level + 84, MUTED, 3)
    b.measure(fail, level + 66, leave, level + 66, '', INK)
    b.lines((fail + leave) / 2, level + 126, t(('Décélération', 'en palier'), ('Level', 'deceleration')), 34, INK, weight=700)
    b.measure(peak, top - 2, peak, net(peak) + 6, '', INK)
    b.text(peak + 18, top - 32, t('Marge exigée', 'Required margin'), 34, INK, 'start', 700)
    b.callout(560, 190, t('Trajectoire brute', 'Gross flight path'), (560, gross(560) - 4), BLUE, 36, weight=700)
    b.callout(500, 440, t('Trajectoire nette', 'Net flight path'), (540, net(540) + 4), AMBER, 36, weight=700)
    b.lines(1040, 200, t(('Altitudes de', 'stabilisation'), ('Level-off', 'altitudes')), 34, INK, weight=700)
    b.line(1130, 250, 1130, net(1130), MUTED, 3)
    b.circle(1130, gross(1130), 9, BLUE, INK, 3)
    b.circle(1130, net(1130), 9, AMBER, INK, 3)


@diagram('ATPL_032_117')
def pro_032_117(b, t):
    """Three lengths from the same threshold, 6, 10 and 11.5 units long; the aeroplane stops at the end of the first."""
    ground, threshold, unit, height, slope, tall, size = 372, 226, 80, 84, .44, 62, .62
    bars = (440, 526, 612)
    stop, dry, wet = (threshold + unit * units for units in (6, 10, 11.5))
    runway_side(b, threshold, 1170, ground)
    approach = [(x, ground - height + slope * (x - threshold)) for x in (40, threshold, threshold + 120)]
    b.curve(approach + [(threshold + 180, ground - 9), (threshold + 240, ground - 5), (stop, ground - 5)], BLUE, 6, dash='4 13')
    for y, end, color, name in ((bars[0], stop, CYAN, t('Distance démontrée', 'Demonstrated distance')),
                                (bars[1], dry, AMBER, t('LDA exigée, piste sèche', 'Required LDA, dry')),
                                (bars[2], wet, BLUE, t('LDA exigée, piste mouillée', 'Required LDA, wet'))):
        b.rect(threshold, y, end - threshold, tall, color, DARK, 2)
        b.text(threshold + 22, y + tall / 2, name, 34, DARK, 'start', 700)
    for x in (745, 807, 869, 931, 993, 1086):
        drop(b, x, bars[2] + 34, 11, WATER)
    b.line(threshold, ground - height, threshold, bars[2] + tall, INK, 4)
    # Where a shorter length ends, a mark crosses the longer ones
    b.line(stop, ground, stop, bars[0], CYAN, 4, '10 8')
    for x, first in ((stop, 1), (dry, 2)):
        for y in bars[first:]:
            b.line(x, y + 2, x, y + tall - 2, DARK, 4, '10 8', 'butt')

    jet(b, threshold, ground - height, size, 2)
    jet(b, stop, ground, size)
    b.text(threshold - 16, ground - 34, '50 ft', 36, INK, 'end', 700)
    b.text(threshold - 16, 420, t('Seuil', 'Threshold'), 34, INK, 'end', 700)
    b.text(stop, ground - 98, t('Arrêt', 'Stop'), 34, INK, weight=700)


@diagram('ATPL_032_118')
def pro_032_118(b, t):
    """Each limit stands below the place where it arises; the mass to use is the top of the shortest bar."""
    ground, foot, lift, half, size = 316, 612, 600, 56, .6
    path = climb_from(lift, ground, .34, 60)
    runway_side(b, 30, 760, ground)
    b.path(f'M880 {ground + 2}C960 {ground - 6} 1000 {ground - 44} 1050 {ground - 46}C1100 {ground - 44} 1130 {ground - 10} 1170 {ground - 6}V{ground + 2}Z', GROUND)
    b.poly([(1035, ground - 42), (1050, ground - 92), (1065, ground - 42)], 'none', RED, 6)
    b.curve(trace(path, lift, 1160), BLUE, 6, dash='4 13')
    jet(b, 150, ground, size)
    jet(b, lift, ground, size, 9, failed=True)
    aloft(b, 825, path(825), size, 19, failed=True)

    used = foot - 88
    for x, start, high, name in ((150, 94, 172, t(('Énergie', 'des freins'), ('Brake', 'energy'))), (375, 26, 142, t(('Longueur', 'de piste'), ('Field', 'length'))),
                                 (lift, 94, 88, t(('Pneus',), ('Tyres',))), (825, 26, 160, t(('Montée',), ('Climb',))), (1050, 26, 126, t(('Obstacle',), ('Obstacle',)))):
        shortest = x == lift
        b.line(x, ground + start, x, foot - high - (64 if shortest else 4), MUTED, 3, '4 9')
        b.rect(x - half, foot - high, 2 * half, high, METAL, opacity=.35)
        b.rect(x - half, used, 2 * half, foot - used, AMBER if shortest else METAL)
        b.lines(x, foot + 30 + 20 * (len(name) - 1), name, 32, AMBER if shortest else INK, weight=700, gap=1.15)
    b.line(30, foot, 1170, foot, INK, 4)
    b.line(30, used, 1170, used, AMBER, 7)
    b.text(lift, used - 32, t('Masse à retenir', 'Mass to use'), 38, AMBER, weight=700)

    for x in (150, lift):
        b.line(x, ground + 23, x, ground + 34, INK, 3)
    hot_brake(b, 150, ground + 64, 30)
    b.circle(lift, ground + 64, 30, '#2a3542', INK, 4)
    b.circle(lift, ground + 64, 14, METAL, DARK, 3)
    for end in (34, 756):
        b.arrow(375, ground + 11, end, ground + 11, DARK, 5, size=22)


@diagram('ATPL_032_119')
def pro_032_119(b, t):
    """One flight from left to right: failure, drift-down, level-off, approach or go-around, landing, hot brakes."""
    level, fail, leave, leaving, ground, threshold, stop, peak, size = 212, 120, 210, 560, 540, 790, 1080, 400, .58
    net = drift(leave, level, 350, 100)
    top = net(peak) + 74
    runway_side(b, threshold, 1170, ground)
    b.poly([(30, ground + 2), (90, 506), (150, 516), (240, 446), (285, 458), (peak, top), (450, 452), (485, 444), (580, 512), (650, ground + 2)], GROUND)
    b.line(30, level, leave, level, BLUE, 7)
    b.curve(trace(net, leave, leaving), AMBER, 8, dash='18 16')
    slope = .74
    glide = [(x, ground - 34 + slope * (x - threshold)) for x in (620, 680, 735, threshold)]
    b.curve([(leaving, net(leaving))] + glide + [(threshold + 44, ground - 10), (threshold + 90, ground - 5), (stop, ground - 5)], BLUE, 7)
    b.curve([glide[1], (716, glide[1][1] + slope * 36), (766, 474), (824, 460), (930, 372)], GREEN, 9, 32)
    aloft(b, fail, level, size, failed=True)
    jet(b, stop, ground, size, failed=True)

    b.text(36, level - 62, t('Panne de moteur', 'Engine failure'), 34, RED, 'start', 700)
    b.text(258, 208, t('Descente progressive', 'Drift-down'), 34, AMBER, 'start', 700)
    b.lines(640, 286, t(('Altitude nette', 'de stabilisation'), ('Net level-off', 'altitude')), 32, AMBER, weight=700, gap=1.2)
    b.line(546, 324, 546, net(546) - 6, AMBER, 2.5)
    b.circle(546, net(546) - 4, 5, AMBER)
    b.measure(peak, top - 2, peak, net(peak) + 6, '', INK)
    b.text(peak + 16, top - 30, t('Marge', 'Margin'), 34, INK, 'start', 700)
    b.text(930, 340, t('Remise de gaz', 'Go-around'), 34, GREEN, weight=700)
    for x in (threshold, stop):
        b.line(x, ground, x, ground + 56, INK, 4)
    b.measure(threshold, ground + 44, stop, ground + 44, '', INK)
    b.text(threshold + 66, ground + 80, t('Distance d’atterrissage', 'Landing distance'), 32, INK, weight=700)
    hot_brake(b, stop, ground + 80)
    b.text(stop - 50, ground + 134, t('Freins à refroidir', 'Brakes to cool'), 32, ORANGE, weight=700)
