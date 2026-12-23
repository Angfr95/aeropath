"""Class A take-off: speeds, stop or go at V1, hydroplaning, climb with one engine inoperative and increased V2."""
import math

from . import diagram
from .aero_performance import METAL, STEEL
from .board import AMBER, BLUE, CYAN, DARK, GREEN, GROUND, INK, MUTED, ORANGE, PURPLE, RED, polar
from .drag_runways import runway_side
from .radar_planning import airliner

WATER = '#8fd0ff'


def jet(b, x, y, scale, turn=0, gear=True, failed=False):
    """Twin-jet whose main wheels touch the point (x, y), or would if they were down; a failed engine is red and crossed out."""
    a = math.radians(turn)
    centre = x - scale * (48 * math.sin(a) - 14 * math.cos(a)), y - scale * (48 * math.cos(a) + 14 * math.sin(a))
    if gear:
        with b.group(f'translate({centre[0]:.1f} {centre[1]:.1f}) rotate({-turn:.1f}) scale({scale})'):
            for wheel in (-14, 88):
                b.line(wheel, 12, wheel, 38, METAL, 5)
                b.circle(wheel, 39, 9, DARK, INK, 3)
    airliner(b, *centre, scale, turn)
    if failed:
        with b.group(f'translate({centre[0]:.1f} {centre[1]:.1f}) rotate({-turn:.1f}) scale({scale})'):
            b.rect(0, 13, 48, 24, RED, DARK, 2, 9)
            for side in (-1, 1):
                b.line(16, 25 - 7 * side, 32, 25 + 7 * side, INK, 4.5)


def climb_from(off, ground, slope, bend):
    """Height of the wheels on the sheet: level until lift-off, a rounded start, then a straight climb."""
    def path(x):
        run = max(0, x - off)
        return ground - (slope * run * run / (2 * bend) if run < bend else slope * (run - bend / 2))
    return path


def trace(path, start, end):
    return [(start + (end - start) * i / 24, path(start + (end - start) * i / 24)) for i in range(25)]


@diagram('ATPL_032_110')
def pro_032_110(b, t):
    """Five marks in runway order: the nose rises at VR, the wheels leave at VLOF, V2 is reached by 35 ft."""
    ground, size, vlof, screen = 474, .66, 832, 1070
    path = climb_from(vlof, ground, .76, 130)
    high = path(screen)
    marks = (('VMCG', 250, INK), ('VEF', 372, RED), ('V1', 532, AMBER), ('VR', 654, INK), ('VLOF', vlof, INK))
    runway_side(b, 30, 1170, ground)
    b.curve(trace(path, vlof, 1160), BLUE, 6, dash='4 13')
    b.line(screen, ground, screen, high, INK, 5)
    b.line(962, high, 1166, high, INK, 3, '10 8')
    for name, x, color in marks:
        thick = name == 'V1'
        b.line(x, ground - (190 if thick else 0), x, ground + 74, color, 11 if thick else 5)
        b.text(x, ground + 108, name, 46 if thick else 38, color, weight=700)

    jet(b, 114, ground, size)
    jet(b, 654, ground, size, 3, failed=True)
    jet(b, vlof, ground, size, 10, failed=True)
    jet(b, screen, high, size, 13, failed=True)

    left, right, top = 376, 522, ground - 46
    middle = (left + right) / 2
    b.path(f'M{left} {top + 24}Q{left} {top} {left + 22} {top}H{middle - 20}Q{middle} {top} {middle} {top - 22}Q{middle} {top} {middle + 20} {top}H{right - 22}Q{right} {top} {right} {top + 24}', stroke=ORANGE, width=5)
    b.lines(middle - 24, top - 70, t(('Reconnaître', 'et réagir'), ('Recognise', 'and react')), 32, ORANGE, weight=700)
    b.text(screen + 18, (high + ground) / 2 + 6, '35 ft', 36, INK, 'start', 700)
    b.text(screen, high - 108, 'V2', 46, BLUE, weight=700)


@diagram('ATPL_032_111')
def pro_032_111(b, t):
    """One scale, one start, one V1: the two seconds follow V1 above, the climb to 35 ft uses the clearway below."""
    start, vef, v1, brake, stop, end, off, screen, toda, size = 100, 589, 629, 686, 985, 1052, 900, 1086, 1112, .5
    first, second = 284, 562
    path = climb_from(off, second, .6, 90)
    for ground in (first, second):
        runway_side(b, 60, end, ground)

    def strip(ground, pieces):
        for left, right, color, name in pieces:
            b.rect(left, ground + 38, right - left, 44, color, DARK, 2)
            b.text((max(left, v1) + right) / 2 if color == ORANGE else (left + right) / 2, ground + 60, name, 32, DARK, weight=700)

    speed_up = (start, vef, GREEN, t('Accélérer', 'Accelerate'))
    strip(first, (speed_up, (vef, v1, ORANGE, ''), (v1, brake, PURPLE, ''), (brake, stop, CYAN, t('Freiner', 'Brake'))))
    strip(second, (speed_up, (vef, screen, ORANGE, t('Poursuivre sur un moteur', 'Continue on one engine'))))
    b.curve(trace(path, off, 1150), BLUE, 6, dash='4 13')
    b.line(screen, second, screen, path(screen), INK, 5)

    b.line(vef, 206, vef, second + 82, RED, 4, '10 8')
    b.line(v1, 184, v1, second + 82, AMBER, 9)
    b.text(v1, 156, 'V1', 44, AMBER, weight=700)
    b.text(vef - 14, 212, 'VEF', 32, RED, 'end', 700)
    for x, ground, name in ((end, first, 'ASDA'), (toda, second, 'TODA')):
        b.line(x, ground - 4, x, ground + 92, INK, 5)
        b.text(x, ground + 116, name, 34, INK, weight=700)

    jet(b, start, first, size)
    jet(b, stop, first, size, failed=True)
    jet(b, start, second, size)
    jet(b, off, second, size, 9, failed=True)
    jet(b, screen, path(screen), size, 12, failed=True)
    b.text(v1 + 16, first + 112, t('2 s à V1', '2 s at V1'), 34, PURPLE, 'start', 700)
    b.text(screen + 10, (second + path(screen)) / 2 + 4, '35 ft', 30, INK, 'start', 700)


@diagram('ATPL_032_112')
def pro_032_112(b, t):
    """Same tyre, three supports: a wedge of deep water, a thin film on a smooth surface, a cushion of steam."""
    floor, radius = 520, 118

    def tyre(x, bottom, flat):
        """Wheel whose tread is flattened over the given half-width at the bottom; returns the height of its hub."""
        cut = math.degrees(math.asin(flat / radius))
        centre = bottom - radius * math.cos(math.radians(cut))
        b.poly([(x + dx, centre + dy) for dx, dy in (polar(radius, 180 + cut + (360 - 2 * cut) * i / 60) for i in range(61))], '#2a3542', INK, 4)
        b.circle(x, centre, 62, METAL, DARK, 3)
        for hole in range(0, 360, 60):
            dx, dy = polar(40, hole)
            b.circle(x + dx, centre + dy, 9, STEEL)
        return centre

    for x in (410, 790):
        b.line(x, 140, x, 590, MUTED, 3, '4 10')
    for x, name in ((220, t('Dynamique', 'Dynamic')), (600, t('Visqueux', 'Viscous')), (980, t('Dévulcanisation', 'Reverted rubber'))):
        b.text(x, 160, name, 38, INK, weight=700)
        b.rect(x - 175, floor, 350, 26, METAL)

    def spin(x, centre):
        b.curve([(x + dx, centre + dy) for dx, dy in (polar(radius + 24, a) for a in range(-50, 51, 10))], GREEN, 7, 28)

    # Dynamic: the tyre rides on a wedge that enters from the front
    x, bottom, level = 220, floor - 26, floor - 48
    b.path(f'M{x - 175} {floor}V{level + 14}H{x - 40}L{x + 40} {bottom}L{x + 96} {level - 26}Q{x + 122} {level - 34} {x + 134} {level - 8}Q{x + 142} {level} {x + 175} {level}V{floor}Z', WATER)
    centre = tyre(x, bottom, 20)
    b.poly([(x - 20, bottom + 3), (x + 20, bottom + 3)] + [(x + dx, centre + dy + 3) for dx, dy in (polar(radius, a) for a in range(168, 131, -6))] + [(x + 124, floor), (x - 72, floor)], BLUE)
    b.arrow(x + 30, floor - 6, x + 30, floor - 70, INK, 9, size=28)
    spin(x, centre)

    # Viscous: the film is all that separates the tread from the smooth deposits
    x = 600
    b.rect(x - 135, floor - 2, 270, 16, '#05080d', MUTED, 2, 4)
    b.rect(x - 175, floor - 11, 350, 9, WATER)
    spin(x, tyre(x, floor - 11, 44))

    # Reverted rubber: locked wheel on its own steam
    x = 980
    b.rect(x - 175, floor - 7, 350, 7, WATER)
    for dx, dy, r in ((-150, -30, 24), (-118, -20, 26), (-84, -14, 22), (80, -14, 18), (104, -10, 11)):
        b.circle(x + dx, floor + dy, r, '#dfe8f2')
    b.rect(x - 90, floor - 24, 176, 28, '#dfe8f2', radius=10)
    centre = tyre(x, floor - 20, 52)
    b.line(x - 50, floor - 20, x + 50, floor - 20, ORANGE, 9)
    for dx in (-160, -130):
        b.curve([(x + dx + 9 * math.sin(i * 1.3), floor - 62 - 15 * i) for i in range(7)], '#dfe8f2', 6)
    b.path(f'M{x - 14} {centre - 4}V{centre - 18}Q{x} {centre - 40} {x + 14} {centre - 18}V{centre - 4}', stroke=DARK, width=7)
    b.rect(x - 24, centre - 6, 48, 36, RED, DARK, 3, 5)

    b.callout(220, 592, t('Coin d’eau', 'Water wedge'), (306, floor - 12), BLUE, 34, weight=700)
    b.callout(600, 592, t('Dépôts de caoutchouc', 'Rubber deposits'), (600, floor + 8), INK, 32, weight=700)
    b.callout(890, 592, t('Vapeur', 'Steam'), (862, floor - 22), '#dfe8f2', 34, weight=700)
    b.text(980, 226, t('Roue bloquée', 'Locked wheel'), 32, RED, weight=700)
    b.text(600, 646, t('Sens du roulement', 'Direction of travel'), 30, MUTED, weight=700)
    b.arrow(60, 682, 1140, 682, MUTED, 9, size=34)


@diagram('ATPL_032_113')
def pro_032_113(b, t):
    """Both paths start 35 ft above the end of the take-off distance; the lower one still clears the mast by the same 35 ft."""
    ground, end, margin, size = 612, 262, 60, .6
    gross, net = (lambda x, slope=slope: ground - margin - slope * (x - end) for slope in (.54, .36))
    mast, right = 740, 1150
    top = net(mast) + margin
    b.rect(30, ground, 1140, 22, GROUND)
    b.rect(30, ground, end - 30, 22, METAL)
    b.path(f'M{mast - 250} {ground + 2}C{mast - 150} {ground - 10} {mast - 90} {top + 62} {mast} {top + 58}C{mast + 90} {top + 62} {mast + 150} {ground - 10} {mast + 270} {ground + 2}Z', GROUND)

    b.poly([(end, gross(end)), (1010, gross(1010)), (1010, net(1010))], AMBER, opacity=.12)
    b.line(end, gross(end), 1010, gross(1010), BLUE, 8)
    b.line(end, net(end), right, net(right), AMBER, 8, '20 14', 'butt')
    b.poly([(mast - 17, top + 62), (mast, top), (mast + 17, top + 62)], 'none', RED, 6)
    b.line(mast - 9, top + 34, mast + 9, top + 34, RED, 4)

    b.measure(mast, top - 1, mast, net(mast) + 5, '', INK)
    b.measure(end, ground, end, ground - margin, '', INK)
    b.line(end, ground, end, 694, INK, 4)
    b.arrow(60, 672, end - 4, 672, INK, 6, size=24)
    jet(b, end, ground - margin, size, 12, failed=True)
    jet(b, 916, gross(916), size, 20, gear=False, failed=True)

    b.text(end + 18, 672, t('Fin de la distance de décollage', 'End of take-off distance'), 32, INK, 'start', 700)
    b.text(end - 18, ground - 28, '35 ft', 34, INK, 'end', 700)
    b.text(mast + 20, net(mast) + 36, '35 ft', 36, INK, 'start', 700)
    b.text(mast + 34, top + 32, 'Obstacle', 32, RED, 'start', 700)
    b.callout(420, 262, t('Trajectoire brute', 'Gross flight path'), (540, gross(540) - 4), BLUE, 36, weight=700)
    b.callout(1020, 392, t('Trajectoire nette', 'Net flight path'), (1050, net(1050) + 4), AMBER, 36, weight=700)


@diagram('ATPL_032_114')
def pro_032_114(b, t):
    """Same runway and scale twice: the lower aeroplane rolls further, then climbs at more than twice the angle."""
    left, right, start, size = 60, 1010, 110, .62
    for ground, off, angle, color, name, slope_name in (
            (306, 535, 9, BLUE, t('V2 normale', 'Normal V2'), t('Pente faible', 'Shallow climb')),
            (560, 822, 20, AMBER, t('V2 augmentée', 'Increased V2'), t('Pente plus forte', 'Steeper climb'))):
        path = climb_from(off, ground, math.tan(math.radians(angle)), 60)
        used = next(x for x in range(off, right) if path(x) < ground - 16)
        runway_side(b, left, right, ground)
        b.rect(used, ground, right - used, 22, DARK)
        b.rect(used, ground, right - used, 22, b.hatch(PURPLE, 7, 16), PURPLE, 3)
        b.line(start, ground - 3, off, ground - 3, GREEN, 6)
        b.line(off + 30, ground - 3, 1165, ground - 3, MUTED, 2.5, '4 8')
        b.curve(trace(path, off, 1166), color, 8)
        jet(b, start, ground, size)
        jet(b, off, ground, size, 9)
        jet(b, 1080, path(1080), size, angle, gear=False)
        b.text(60, ground - 128, name, 38, color, 'start', 700)
        b.text(800, ground - 128, slope_name, 32, color, weight=700)
    b.text(800, 364, t('Piste inutilisée', 'Unused runway'), 34, PURPLE, weight=700)

    # The two wheel limits that the higher speeds bring closer
    for x in (560, 822):
        b.line(x, 582, x, 612, MUTED, 3)
    b.circle(560, 648, 36, ORANGE, INK, 3)
    b.circle(560, 648, 13, DARK, INK, 3)
    for hole in range(0, 360, 45):
        dx, dy = polar(25, hole)
        b.circle(560 + dx, 648 + dy, 3.5, DARK)
    b.circle(822, 648, 36, '#2a3542', INK, 4)
    b.circle(822, 648, 17, METAL, DARK, 3)
    b.text(610, 650, 'VMBE', 36, ORANGE, 'start', 700)
    b.text(872, 650, t('Pneus', 'Tyres'), 36, INK, 'start', 700)
