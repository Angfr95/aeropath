"""Sensors and inertial systems: fuel gauging, thrust parameters, angle-of-attack sensors, INS and IRS."""
import math

from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, GREEN, GREY, INK, MUTED, ORANGE, PANEL, PURPLE, RED, polar
from .earth_loading import jet

STEEL, PALE, HOLLOW = '#9db2c8', '#dfe8f2', '#0b1a2e'
SOFT_BLUE = '#8db9f7'


@diagram('ATPL_022_101')
def pro_022_101(b, t):
    """Same tank, same level: a float follows the surface, fixed probes are wetted over half their height."""
    top, bottom, level = 316, 604, 460
    fuel, surface = '#2a6db5', '#9fd4ff'

    def dial(x, y, unit):
        """Gauge at mid-scale, for a tank that is half full."""
        b.circle(x, y, 68, HOLLOW, STEEL, 6)
        for tick in range(-120, 121, 40):
            (x1, y1), (x2, y2) = polar(48, tick), polar(58, tick)
            b.line(x + x1, y + y1, x + x2, y + y2, INK, 4)
        b.arrow(x, y, x, y - 46, INK, 7, size=22)
        b.circle(x, y, 8, INK)
        b.text(x, y + 35, unit, 28, INK, weight=700)

    for left, right in ((40, 550), (590, 1160)):
        b.rect(left, top, right - left, bottom - top, HOLLOW, radius=16)
        b.path(f'M{left} {level}H{right}V{bottom - 16}Q{right} {bottom} {right - 16} {bottom}H{left + 16}Q{left} {bottom} {left} {bottom - 16}Z', fuel)
        b.line(left, level, right, level, surface, 5)
        b.rect(left, top, right - left, bottom - top, 'none', STEEL, 10, 16)

    # Float: arm and wiper are one lever that turns about the pivot
    px, py, arm, wiper = 220, 396, 252, 80
    dip = math.asin((level - py) / arm)
    lever = lambda length, angle: (px + length * math.cos(angle), py + length * math.sin(angle))
    empty, full = math.asin((bottom - 28 - py) / arm), math.asin((top + 28 - py) / arm)
    for start, end in ((dip + .16, empty), (dip - .16, full)):
        b.curve([lever(arm, start + (end - start) * i / 8) for i in range(9)], MUTED, 4, 20)
    b.poly([(px, py), (px, 202), (372, 202)], stroke=INK, width=5, closed=False)
    dial(440, 202, 'litres')
    track = [lever(-wiper + (12 if i % 2 else -12), empty + (full - empty) * i / 11) for i in range(12)]
    b.poly(track, stroke=AMBER, width=6, closed=False)
    b.line(*lever(-wiper, dip), *lever(arm, dip), DARK, 15)
    b.line(*lever(-wiper, dip), *lever(arm, dip), INK, 9)
    fx, fy = lever(arm, dip)
    b.rect(fx - 40, fy - 22, 80, 44, ORANGE, DARK, 3, 20)
    b.circle(px, py, 13, DARK, INK, 5)
    b.lines(44, 206, t(('Résistance', 'variable'), ('Variable', 'resistor')), 32, AMBER, 'start', 700, 1.15)
    b.line(120, 250, *track[2], AMBER, 2.5)
    b.callout(262, 548, t('Flotteur', 'Float'), (fx - 34, fy + 12), '#ffc08f', 34, weight=700)

    # Probes: two tubes one inside the other, open at the bottom, fuel at the same level between them
    def probe(x, high, colour):
        foot = bottom - 14
        wet = max(level, high)
        b.rect(x - 23, high, 46, foot - high, HOLLOW)
        b.rect(x - 23, wet, 46, foot - wet, fuel)
        if wet == level:
            b.line(x - 20, level, x + 20, level, surface, 5)
        for side in (-23, 23):
            b.line(x + side, high, x + side, foot, colour, 7, cap='butt')
        b.line(x, high - 4, x, foot, colour, 11, cap='butt')

    bus, probes = 292, (650, 884, 1118)
    b.line(probes[0], bus, probes[-1], bus, INK, 5)
    b.line(934, bus, 934, 268, INK, 5)
    for x in probes:
        b.line(x, bus, x, top + 14, INK, 5)
        probe(x, top + 12, AMBER)
    b.line(978, bottom - 66, 978, 202, PURPLE, 5)
    probe(978, bottom - 66, PURPLE)
    dial(934, 202, 'kg')
    b.lines(594, 186, t(('Sonde', 'capacitive'), ('Capacitance', 'probe')), 32, AMBER, 'start', 700, 1.15)
    b.line(624, 230, probes[0] - 24, 350, AMBER, 2.5)
    b.text(767, 388, 'Air', 32, INK, weight=700)
    b.text(767, 532, t('Carburant', 'Fuel'), 32, INK, weight=700)
    b.callout(1160, 654, t('Sonde de compensation', 'Compensator probe'), (978, bottom - 22), PURPLE, 32, 'end', 700)
    b.text(44, 660, 'Volume', 46, INK, 'start', 700)
    b.text(594, 660, t('Masse', 'Mass'), 46, INK, 'start', 700)


@diagram('ATPL_022_102')
def pro_022_102(b, t):
    """Blue low-pressure spool inside the orange high-pressure one; green pressures make EPR, blue teeth make N1."""
    axis = 430
    casing = lambda x: next(h1 + (h2 - h1) * (x - x1) / (x2 - x1) for (x1, h1), (x2, h2) in zip(core, core[1:]) if x1 <= x <= x2)
    core = ((262, 92), (400, 96), (560, 62), (600, 78), (690, 78), (730, 80), (870, 104), (970, 78))
    for side in (-1, 1):
        # Casing open at both ends, fan cowl, burner
        b.poly([(x, axis + side * h) for x, h in core], stroke=STEEL, width=7, closed=False)
        b.path(f'M96 {axis + 172 * side}Q92 {axis + 158 * side} 116 {axis + 156 * side}L540 {axis + 148 * side}L610 {axis + 142 * side}Q450 {axis + 190 * side} 210 {axis + 190 * side}Q110 {axis + 188 * side} 96 {axis + 172 * side}Z', STEEL, DARK, 2)
        b.rect(590, axis + side * 52 - 15, 82, 30, GREY, INK, 3, 14)
        b.path(f'M600 {axis + side * 52}Q620 {axis + side * 52 - 13} 662 {axis + side * 52}Q620 {axis + side * 52 + 13} 600 {axis + side * 52}Z', RED)
        # High-pressure spool: hollow shaft, compressor and first turbine
        for x in (*range(412, 549, 27), 706):
            b.rect(x - 8, axis + min(side * 20, side * (casing(x) - 7)), 16, casing(x) - 27, ORANGE, DARK, 1.5)
        b.rect(404, axis + side * 24 - 7, 310, 14, ORANGE, DARK, 1.5)
        # Low-pressure turbine, on the thin shaft
        for x in (770, 808, 846):
            b.rect(x - 9, axis + min(0, side * (casing(x) - 7)), 18, casing(x) - 7, BLUE, DARK, 1.5)
    b.poly([(866, axis - 40), (956, axis), (866, axis + 40)], GREY, DARK, 2)
    b.poly([(170, axis - 40), (166, axis - 150), (200, axis - 150), (208, axis - 40), (208, axis + 40), (200, axis + 150), (166, axis + 150), (170, axis + 40)], BLUE, DARK, 2)
    b.rect(190, axis - 7, 670, 14, BLUE)
    b.path(f'M172 {axis - 42}Q128 {axis - 30} 122 {axis}Q128 {axis + 30} 172 {axis + 42}Z', BLUE, DARK, 2)
    # Toothed wheel on the thin shaft and its probe
    wheel = 312
    b.rect(wheel - 19, axis - 42, 38, 84, BLUE, DARK, 2, 4)
    for i in range(6):
        b.line(wheel - 19, axis - 33 + 13.2 * i, wheel + 19, axis - 33 + 13.2 * i, DARK, 5, cap='butt')
    b.poly([(wheel, axis + 66), (wheel, 652), (608, 652)], stroke=SOFT_BLUE, width=5, closed=False)
    b.rect(wheel - 11, axis + 48, 22, 32, INK, DARK, 2, 4)
    b.circle(666, 636, 62, HOLLOW, SOFT_BLUE, 6)
    for tick in range(-90, 91, 30):
        (x1, y1), (x2, y2) = polar(40, tick), polar(50, tick)
        b.line(666 + x1, 636 + y1, 666 + x2, 636 + y2, INK, 4)
    dx, dy = polar(38, 45)
    b.arrow(666, 636, 666 + dx, 636 + dy, INK, 6, size=18)
    b.text(666, 662, 'N1 (%)', 24, INK, weight=700)
    # Air
    for y in (axis - 96, axis + 96):
        b.arrow(34, y, 98, y, MUTED, 8, size=26)
    for y in (axis - 124, axis + 124):
        b.arrow(500, y, 606, y, MUTED, 8, size=26)
    for y in (axis - 40, axis + 40):
        b.arrow(980, y, 1090, y, MUTED, 8, size=26)
    # Two pressures and their quotient
    for x, tip, edge in ((140, axis - 60, 390), (932, axis - 46, 810)):
        b.poly([(x, tip), (x, 184), (edge, 184)], stroke=GREEN, width=6, closed=False)
        b.path(f'M{x} {tip}H{x - 22}', stroke=GREEN, width=9)
    b.rect(390, 148, 420, 72, PANEL, GREEN, 5, 14)
    b.text(600, 184, t('EPR = sortie ÷ entrée', 'EPR = outlet ÷ inlet'), 36, GREEN, weight=700)
    b.text(374, 150, t('Pression d’entrée', 'Inlet pressure'), 32, GREEN, 'end', 700)
    b.text(826, 150, t('Pression de sortie', 'Outlet pressure'), 32, GREEN, 'start', 700)
    b.callout(170, 666, t('Soufflante', 'Fan'), (184, axis + 130), SOFT_BLUE, 34, weight=700)
    b.lines(802, 270, t(('Corps haute', 'pression (N2)'), ('High-pressure', 'spool (N2)')), 32, ORANGE, weight=700, gap=1.15)
    b.line(726, 308, 706, axis - 62, ORANGE, 2.5)
    b.circle(706, axis - 62, 5, INK)
    b.lines(860, 624, t(('Corps basse', 'pression (N1)'), ('Low-pressure', 'spool (N1)')), 32, SOFT_BLUE, weight=700, gap=1.15)
    b.line(846, 586, 846, axis + 84, SOFT_BLUE, 2.5)
    b.circle(846, axis + 84, 5, INK)


@diagram('ATPL_022_106')
def pro_022_106(b, t):
    """Both sensors turn by the same angle: the vane lies along the air, the two slots face it symmetrically."""
    skin, wind, turned, pressure = '#d3deea', '#1a57b0', '#b83a00', '#7db4f5'
    axis, rise, reach = 438, math.radians(18), 215
    b.rect(30, 134, 1140, 562, skin, STEEL, 4, 18)
    b.line(30, axis, 1170, axis, DARK, 4, '18 12', 'butt')

    def along(x, forward, up=0):
        """Point of the sheet from a sensor centre, along the air and square to it."""
        return x + forward * math.cos(rise) - up * math.sin(rise), axis - forward * math.sin(rise) - up * math.cos(rise)

    # Air past the vane: straight and parallel
    vane, probe, radius = 220, 770, 122
    for up in (-62, 62):
        b.curve([along(vane, u, up) for u in (.32 * up - 177, 0, 165)], wind, 6, 26)
    b.curve([along(vane, u) for u in (-176, -120, -62)], wind, 6, 26)
    # Air past the probe: potential flow round a cylinder
    for far in (-34, 34):
        line = []
        for u in range(-240, 31, 10):
            up = math.copysign(radius * 1.3, far)
            for _ in range(60):
                up = (up + far + up * radius ** 2 / (u * u + up * up)) / 2
            line.append(along(probe, u, up))
        b.curve(line, wind, 6, 26)
    b.curve([along(probe, u) for u in (-240, -190, -radius - 6)], wind, 6, 26)

    for x, inner in ((vane, 0), (probe, radius)):
        b.line(*along(x, inner), *along(x, reach + 30), turned, 4, '4 8')
        b.curve([(x + dx, axis + dy) for dx, dy in (polar(reach, 90 - 18 * i / 6) for i in range(7))], turned, 9, 26)
        b.lines(x + reach + 26, axis - 84, t(('Angle', 'mesuré'), ('Measured', 'angle')), 32, turned, 'start', 700, 1.1)
    # Vane, hinged ahead of its middle so that the air swings it
    b.circle(vane, axis, 40, STEEL, DARK, 3)
    b.aerofoil(*along(vane, 30), 200, -18, '#f7f9fc', 0, .17, DARK)
    b.circle(vane, axis, 9, DARK)
    # Probe in section: each slot opens into its own chamber, the paddle parts them
    b.circle(probe, axis, radius, '#5b6f87', DARK, 4)
    b.circle(probe, axis, 66, pressure, DARK, 3)
    slot = {}
    for side in (-1, 1):
        a = math.radians(40)
        slot[side] = along(probe, -math.cos(a) * (radius + 3), side * math.sin(a) * (radius + 3))
        b.line(*slot[side], *along(probe, -math.cos(a) * 58, side * math.sin(a) * 58), pressure, 20, cap='butt')
    b.line(*along(probe, -66), *along(probe, 66), DARK, 16, cap='butt')
    b.line(*along(probe, -66), *along(probe, 66), AMBER, 9, cap='butt')
    b.circle(probe, axis, 11, AMBER, DARK, 3)
    b.text(220, 176, t('Girouette', 'Vane'), 40, DARK, weight=700)
    b.text(770, 176, t('Sonde à fentes', 'Slotted probe'), 40, DARK, weight=700)
    b.lines(56, 624, t(('Vent', 'relatif'), ('Relative', 'airflow')), 34, wind, 'start', 700, 1.1)
    b.text(1156, axis + 34, t('Axe du fuselage', 'Fuselage axis'), 32, DARK, 'end', 700)
    # Where the sensors sit, nose to the left
    b.rect(290, 572, 262, 106, HOLLOW, STEEL, 3, 12)
    jet(b, 424, 638, .22)
    b.circle(338, 636, 10, turned, INK, 3)
    b.callout(574, 280, t('Fente haute', 'Upper slot'), slot[1], DARK, 32, weight=700)
    b.callout(690, 644, t('Fente basse', 'Lower slot'), slot[-1], DARK, 32, weight=700)
    b.callout(910, 644, t('Palette', 'Paddle'), along(probe, 40, -4), DARK, 32, weight=700)


@diagram('ATPL_022_110')
def pro_022_110(b, t):
    """Green is level: the horizon, the INS platform and the one the IRS computes; the IRS box banks with the wings."""
    horizon, bank, ins, irs, hull = 392, 25, 300, 900, 132
    b.line(30, horizon, 1170, horizon, GREEN, 6, '20 12', 'butt')

    def spring_mass(x, y):
        """Accelerometer: a mass between two springs."""
        b.rect(x - 24, y - 13, 48, 26, DARK, CYAN, 4, 4)
        b.line(x - 20, y, x + 20, y, CYAN, 3)
        b.rect(x - 8, y - 8, 16, 16, CYAN)

    for x in (ins, irs):
        with b.group(f'rotate({bank} {x} {horizon})'):
            b.poly([(x - 9, horizon - 215), (x + 9, horizon - 215), (x + 14, horizon - 120), (x - 14, horizon - 120)], STEEL, DARK, 2)
            for side in (-1, 1):
                b.circle(x + side * 178, horizon + 66, 27, GREY, DARK, 3)
                b.poly([(x + side * 100, horizon + 26), (x + side * 262, horizon + 26), (x + side * 262, horizon + 36), (x + side * 100, horizon + 62)], PALE, DARK, 2)
            b.circle(x, horizon, hull, HOLLOW, PALE, 11)
    # INS: gimbals and platform stay level inside the banked aeroplane
    for radius, width in ((104, 11), (76, 9)):
        b.circle(ins, horizon, radius, 'none', PURPLE, width)
    for side in (-1, 1):
        b.line(ins + side * 76, horizon, ins + side * 104, horizon, INK, 12)
    b.rect(ins - 66, horizon - 7, 132, 14, GREEN, DARK, 2, 3)
    for side in (-1, 1):
        spring_mass(ins + side * 32, horizon - 22)
    # IRS: the box is bolted to the structure
    with b.group(f'rotate({bank} {irs} {horizon})'):
        for side in (-1, 1):
            b.line(irs + side * 88, horizon + 30, irs + side * 122, horizon + 30, PALE, 12, cap='butt')
        b.rect(irs - 92, horizon - 48, 184, 96, PANEL, AMBER, 7, 8)
        b.poly([(irs - 78, horizon + 26), (irs - 6, horizon + 26), (irs - 42, horizon - 34)], stroke=RED, width=6)
        spring_mass(irs + 48, horizon)
    b.text(60, 176, 'INS', 56, INK, 'start', 700)
    b.text(660, 176, 'IRS', 56, INK, 'start', 700)
    b.text(600, horizon + 36, t('Horizontale', 'Horizontal'), 32, GREEN, weight=700)
    b.callout(120, 590, t('Cardans', 'Gimbals'), (ins - 74, horizon + 74), PURPLE, 34, weight=700)
    b.callout(300, 650, t('Plateforme', 'Platform'), (ins, horizon + 6), GREEN, 34, weight=700)
    # The computer keeps the platform, as numbers only
    b.rect(590, 556, 250, 134, PANEL, INK, 4, 12)
    b.text(715, 584, t('Calculateur', 'Computer'), 34, INK, weight=700)
    b.line(631, 662, 799, 662, GREEN, 9, '18 12', 'butt')
    for x in (675, 755):
        b.poly([(x - 24, 625), (x + 24, 625), (x + 24, 651), (x - 24, 651)], stroke=CYAN, width=3, dash='8 6')
    b.arrow(833, 420, 768, 550, AMBER, 9, size=30)
    b.callout(960, 666, t('Gyrolaser', 'Laser gyro'), (irs - 42, horizon + 10), '#ff9aa6', 34, weight=700)
    b.callout(1042, 604, t('Accéléromètre', 'Accelerometer'), (irs + 40, horizon + 34), CYAN, 34, weight=700)
