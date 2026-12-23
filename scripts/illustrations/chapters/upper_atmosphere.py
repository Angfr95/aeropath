"""Atmosphere, altimetry and wind, then the magnetic and gyroscopic instruments that share their physics."""
import math

from . import diagram
from .board import AMBER, BLUE, CYAN, GREEN, GROUND, INK, MUTED, ORANGE, RED, polar

AIR = '#dfe8f2'
CRAFT = '#2f4d70'


@diagram('ATPL_050_101')
def pro_050_101(b, t):
    """The bend of the temperature curve is the tropopause, the lid of the clouds."""
    left, right, ground = 160, 1160, 668
    y = lambda level: ground - level * .8
    x = lambda celsius: 1110 + (celsius - 15) * 4.6
    lid = y(361)
    b.rect(left, y(650), right - left, lid - y(650), '#2b2f63')
    b.rect(left, lid, right - left, ground - lid, '#1f5580')
    for level, name in ((0, t('Sol', 'Ground')), (180, 'FL 180'), (361, 'FL 361'), (650, 'FL 650')):
        b.line(left - 12, y(level), left, y(level), MUTED, 3)
        b.text(left - 20, y(level), name, 28, MUTED, 'end')
    base, top = y(35), lid + 9
    b.path(f'M500 {base}C462 {base} 456 {base - 52} 494 {base - 60}C468 {base - 92} 494 {base - 128} 524 {base - 122}C508 {base - 160} 530 {top + 62} 520 {top + 50}'
           f'C505 {top + 26} 460 {top + 12} 425 {top}L765 {top}C725 {top + 12} 676 {top + 26} 660 {top + 52}C652 {top + 76} 694 {base - 160} 664 {base - 128}'
           f'C704 {base - 124} 714 {base - 84} 690 {base - 64}C728 {base - 54} 722 {base} 684 {base}Z', '#c3d2e2')
    b.line(500, base, 684, base, '#8ea3bb', 8)
    b.line(left, lid, right, lid, AMBER, 8, cap='butt')
    b.line(left, ground, right, ground, '#8a9a5b', 8, cap='butt')
    with b.group(f'translate(250 {y(325):.1f})'):
        b.path('M-46-4L-54-22L-42-22L-28-7L34-7Q48-6 52 1Q46 7 34 7L-30 6Z', INK)
        b.path('M4 1L-22 15L-12 15L20 3Z', '#9db2c8')
    b.text(left + 24, y(520), t('Stratosphère', 'Stratosphere'), 34, INK, 'start', 700)
    b.text(left + 24, lid - 32, 'Tropopause', 34, AMBER, 'start', 700)
    b.text(left + 24, y(215), t('Troposphère', 'Troposphere'), 34, INK, 'start', 700)
    b.lines(left + 24, y(80), t(('Presque tous', 'les nuages'), ('Almost all', 'the clouds')), 28, AIR, 'start', 600)
    b.poly([(x(15), ground), (x(-56.5), lid), (x(-56.5), y(650))], stroke=RED, width=8, closed=False)
    slope = math.degrees(math.atan2(ground - lid, x(15) - x(-56.5)))
    away = polar(30, slope)
    b.text((x(15) + x(-56.5)) / 2 + away[0], (ground + lid) / 2 + away[1], t('−2 °C par 1 000 ft', '−2 °C per 1,000 ft'), 30, '#ffb3bc', weight=700, turn=slope)
    b.lines(x(-56.5) + 24, y(530), t(('Température', 'constante'), ('Constant', 'temperature')), 30, '#ffb3bc', 'start', 700)
    b.text(x(-56.5) + 24, lid - 32, t('−56,5 °C', '−56.5 °C'), 30, INK, 'start', 700)
    b.text(x(15) - 50, ground - 28, '+15 °C', 30, INK, 'end', 700)


def balance(b, x, y, gain, loss):
    """Scales comparing the heat received (left pan) with the heat lost (right pan), as disc radii."""
    tilt = 13 if loss > gain else -13
    b.poly([(x, y), (x - 20, y + 84), (x + 20, y + 84)], MUTED)
    for side, radius, color in ((-1, gain, AMBER), (1, loss, RED)):
        dx, dy = side * 78 * math.cos(math.radians(tilt)), side * 78 * math.sin(math.radians(tilt))
        b.line(x, y, x + dx, y + dy, INK, 6)
        b.line(x + dx, y + dy, x + dx, y + dy + 44, MUTED, 3)
        b.line(x + dx - 32, y + dy + 46, x + dx + 32, y + dy + 46, INK, 6)
        if radius:
            b.circle(x + dx, y + dy + 43 - radius, radius, color)
    b.circle(x, y, 8, INK)


@diagram('ATPL_050_102')
def pro_050_102(b, t):
    """The ground always radiates; only the day brings something in exchange."""
    ground = 540
    b.rect(30, 130, 565, ground - 130, '#2f6d9f')
    b.rect(605, 130, 565, ground - 130, '#0b1530')
    for left in (30, 605):
        b.rect(left, ground, 565, 160, GROUND)
    b.rect(605, ground - 46, 565, 46, BLUE, opacity=.75)
    for dx, dy in ((40, 60), (120, 130), (70, 210), (190, 40), (240, 170), (320, 70), (450, 120), (520, 150), (160, 260), (500, 260)):
        b.circle(605 + dx, 130 + dy, 3.5, INK)
    for angle in range(0, 360, 45):
        (x1, y1), (x2, y2) = polar(50, angle), polar(66, angle)
        b.line(106 + x1, 208 + y1, 106 + x2, 208 + y2, AMBER, 6)
    b.circle(106, 208, 40, AMBER)
    b.arrow(158, 262, 276, ground - 4, AMBER, 34, size=66)
    for x in (375, 950):
        rise = [(x + 13 * math.sin(i * math.pi / 4), ground - 6 - i * 8.4) for i in range(29)] + [(x, 288), (x, 262)]
        b.curve(rise, RED, 8, 30)
        b.text(x, 238, t('Infrarouge', 'Infrared'), 32, '#ffb3bc', weight=700)
    for side in (-1, 1):
        b.curve([(504 + side * dx, dy) for dx, dy in ((9, 534), (9, 490), (12, 456), (28, 430), (52, 430), (64, 454), (64, 492))], AIR, 7, 24)
    b.text(504, 392, 'Convection', 30, AIR, weight=700)
    b.text(192, 178, t('Ondes courtes', 'Short waves'), 32, AMBER, 'start', 700)
    b.text(570, 160, t('Jour', 'Day'), 38, INK, 'end', 700)
    b.text(1145, 160, t('Nuit', 'Night'), 38, INK, 'end', 700)
    b.text(630, ground - 72, t('Air refroidi', 'Cooled air'), 32, '#a9ccff', 'start', 700)
    balance(b, 156, 590, 21, 11)
    balance(b, 731, 590, 0, 11)
    b.lines(292, 622, t(('Le sol', 'se réchauffe'), ('The ground', 'warms')), 34, AMBER, 'start', 700)
    b.lines(867, 622, t(('Le sol', 'se refroidit'), ('The ground', 'cools')), 34, '#a9ccff', 'start', 700)


@diagram('ATPL_050_103')
def pro_050_103(b, t):
    """Pressure at a level is the weight of what lies above; each dot is the same weight of air."""
    left, right, top, sea = 330, 640, 140, 660
    y = lambda feet: sea - feet * .0131
    ratio = lambda feet: (1 - feet / 145442) ** 5.2559
    fade = b.uid('fade')
    b.add(f'<defs><linearGradient id="{fade}" x2="0" y2="1"><stop stop-color="{BLUE}" stop-opacity=".06"/><stop offset="1" stop-color="{BLUE}" stop-opacity=".62"/></linearGradient></defs>')
    b.rect(left, top, right - left, sea - top, f'url(#{fade})')
    middle, thin, dense, count = (left + right) / 2, 172, 600, 420
    summit = ratio((sea - top) / .0131)
    for i in range(count):
        feet = 145442 * (1 - (1 - (i + .5) / count * (1 - summit)) ** (1 / 5.2559))
        x = left + 8 + (i * .618034) % 1 * (right - left - 16)
        if all(abs(x - middle) > 92 or abs(y(feet) - label) > 24 for label in (thin, dense)):
            b.circle(x, y(feet), 3.6, AIR)
    b.text(middle, thin, t('Air raréfié', 'Thin air'), 32, INK, weight=700)
    b.text(middle, dense, t('Air dense', 'Dense air'), 32, INK, weight=700)
    levels = ((30000, t('30 000 ft', '30,000 ft'), '300 hPa'), (10000, t('10 000 ft', '10,000 ft'), '700 hPa'),
              (0, t('Niveau de la mer', 'Sea level'), t('1 013 hPa', '1,013 hPa')))
    for feet, name, pressure in levels:
        b.line(left - 60, y(feet), right + 16, y(feet), CYAN, 5)
        b.lines(right + 30, y(feet) - (12 if feet == 0 else 0), (name, pressure), 30, CYAN, 'start', 700, 1.15)
    b.arrow(left - 30, top, left - 30, y(10000) - 3, AMBER, 16, size=40)
    b.lines(left - 62, 340, t(('Poids', 'de l’air', 'au-dessus'), ('Weight', 'of the air', 'above')), 34, AMBER, 'end', 700)
    # Aneroid movement: the capsule pushes a rod that turns the pointer.
    b.circle(1030, 370, 128, '#14253b', '#9db2c8', 8)
    for degrees in range(-60, 61, 20):
        (x1, y1), (x2, y2) = polar(96, degrees), polar(112, degrees)
        b.line(1030 + x1, 370 + y1, 1030 + x2, 370 + y2, INK, 4)
    tip = polar(88, 28)
    b.line(1030, 420, 1030, 370, MUTED, 7)
    b.line(1030, 370, 1030 + tip[0], 370 + tip[1], INK, 7)
    b.circle(1030, 370, 10, INK)
    b.path('M954 444Q1030 398 1106 444Q1030 490 954 444Z', GREEN, INK, 4)
    for wave in (-8, 8):
        b.path(f'M986 {444 + wave}Q1030 {444 + 2.6 * wave} 1074 {444 + wave}', stroke='#10203a', width=3)
    b.line(958, 444, 1102, 444, '#10203a', 3)
    b.text(1030, 214, t('Altimètre', 'Altimeter'), 32, INK, weight=700)
    b.callout(1030, 548, t('Capsule anéroïde', 'Aneroid capsule'), (1030, 468), GREEN, 30, weight=700)


@diagram('ATPL_050_104')
def pro_050_104(b, t):
    """One height of flight, three zeros: the sea, the runway and the 1 013 hPa surface."""
    flight, field, sea, standard = 212, 452, 572, 640
    b.rect(30, sea, 1140, 700 - sea, '#1d4f80')
    b.poly([(368, 700), (385, sea), (400, field), (790, field), (805, sea), (822, 700)], GROUND)
    b.line(30, sea, 385, sea, BLUE, 5)
    b.line(805, sea, 1170, sea, BLUE, 5)
    b.line(30, standard, 1170, standard, AMBER, 5, '16 12')
    b.rect(415, field - 7, 360, 12, '#c9d8e8')
    b.line(150, flight, 1090, flight, MUTED, 3, '4 10')
    b.side_aeroplane(595, flight, 1.25, gear=False)
    for x, end, color, setting, value in (
            (200, standard, AMBER, t('1 013 hPa', '1,013 hPa'), t('niveau de vol', 'flight level')),
            (595, field - 8, GREEN, 'QFE', t('hauteur', 'height')),
            (960, sea, CYAN, 'QNH', 'altitude')):
        b.arrow(x, flight + (34 if x == 595 else 0), x, end - 2, color, 10, size=32)
        b.text(x + 22, 316, setting, 40, color, 'start', 700)
        b.text(x + 22, 360, value, 34, color, 'start', 600)
    b.text(430, field + 32, t('Aérodrome', 'Aerodrome'), 28, INK, 'start', 700)
    b.arrow(762, 512, 762, field + 8, INK, 5)
    b.arrow(762, 512, 762, sea, INK, 5)
    b.line(742, sea, 805, sea, INK, 3, '6 6')
    b.text(744, 532, t('Altitude topographique', 'Elevation'), 28, INK, 'end', 600)
    b.text(1160, sea + 32, t('Niveau moyen de la mer', 'Mean sea level'), 28, '#a9ccff', 'end', 600)
    b.text(44, standard + 32, t('Surface 1 013 hPa', '1,013 hPa surface'), 28, AMBER, 'start', 700)


@diagram('ATPL_050_105')
def pro_050_105(b, t):
    """Coriolis grows with the speed and turns the parcel right until it balances the pressure force."""
    for i, value in enumerate((t('1 000', '1,000'), t('1 005', '1,005'), t('1 010', '1,010'), t('1 015', '1,015'))):
        y = 192 + 150 * i
        b.line(150, y, 1165, y, MUTED, 3)
        b.text(136, y, value, 28, MUTED, 'end')
    b.text(136, 154, 'hPa', 26, MUTED, 'end')
    b.text(657, 156, t('Basses pressions', 'Low pressure'), 32, INK, weight=700)
    b.text(657, 676, t('Hautes pressions', 'High pressure'), 32, INK, weight=700)
    # Quarter of an ellipse: the heading, clockwise from the top, runs from 0 to 90 degrees.
    wide, high, level = 500, 212, 416
    place = lambda a: (220 + wide * (1 - math.cos(a)), level + high * (1 - math.sin(a)))
    path = [place(math.radians(a)) for a in range(0, 91, 5)]
    b.curve(path + [(800, level), (1000, level), (1150, level)], INK, 7, 30)
    b.circle(*path[0], 9, INK)
    balanced = 110
    for x, y, heading, share in [(*place(a), math.atan2(wide * math.sin(a), high * math.cos(a)), share) for a, share in ((.2, .4), (.9, .72))] + [(830, level, math.pi / 2, 1)]:
        b.arrow(x, y, x, y - balanced, BLUE, 10, size=24)
        b.arrow(x, y, x + share * balanced * math.cos(heading), y + share * balanced * math.sin(heading), ORANGE, 10, size=24)
        b.circle(x, y, 13, AIR, '#152a44', 3)
    b.text(854, 312, t('Force de pression', 'Pressure gradient force'), t(30, 28), '#8fbcff', 'start', 700)
    b.text(854, 455, t('Force de Coriolis', 'Coriolis force'), 30, ORANGE, 'start', 700)
    b.text(804, 385, t('Vent géostrophique', 'Geostrophic wind'), 30, INK, 'end', 700)


@diagram('ATPL_022_107')
def pro_022_107(b, t):
    """The field lies flat at the magnetic equator and dives at the pole: H fades while Z grows."""
    cx, cy, radius, tilt = 430, 432, 190, 11

    def place(latitude, reach=1.0):
        """Point at a magnetic latitude, counted from the right-hand equator, at a distance in Earth radii."""
        x, y = polar(reach * radius, 90 - latitude + tilt)
        return cx + x, cy + y

    def dip(latitude):
        """Dip of a dipole field: tan(dip) = 2 tan(latitude)."""
        angle = math.radians(latitude)
        return math.degrees(math.atan2(2 * math.sin(angle), math.cos(angle)))

    with b.group(clip=b.clip('<rect x="30" y="130" width="900" height="570"/>')):
        for shell in (1.45, 2.06, 6):
            foot = math.degrees(math.acos(math.sqrt(1 / shell)))
            south_to_north = [(-foot + foot * i / 20, shell * math.cos(math.radians(-foot + foot * i / 20)) ** 2) for i in range(41)]
            for east in (True, False):
                line = [place(latitude if east else 180 - latitude, reach) for latitude, reach in south_to_north]
                b.curve(line, '#6f8fb5', 4)
                for i in (20,) if shell < 6 else (1, 39):
                    b.arrow(*line[i - 1], *line[i], '#6f8fb5', 4, size=26)
    b.circle(cx, cy, radius, '#1d4a70', '#6fa3cf', 4)
    b.line(cx, cy - radius - 56, cx, cy + radius + 40, MUTED, 4, '14 10')
    b.line(*place(90), *place(-90, 1.2), INK, 4)

    x, y = place(45, 1.03)
    level, vertical = (polar(150 * part, turn) for part, turn in (
        (math.cos(math.radians(dip(45))), tilt - 45), (math.sin(math.radians(dip(45))), tilt - 45 - 90)))
    corner = x + level[0] + vertical[0], y + level[1] + vertical[1]
    for part in (level, vertical):
        b.line(x + part[0], y + part[1], *corner, MUTED, 3, '6 7')
    for latitude, reach in ((0, 1.09), (45, 1.03), (90, 1.27)):
        with b.group('translate({:.1f} {:.1f}) rotate({:.1f})'.format(*place(latitude, reach), tilt - latitude - dip(latitude))):
            b.rect(-12, -46, 24, 46, RED)
            b.rect(-12, 0, 24, 46, INK)
            b.rect(-12, -46, 24, 92, stroke='#10203a', width=3)
    b.arrow(x, y, x + level[0], y + level[1], CYAN, 9, size=26)
    b.arrow(x, y, x + vertical[0], y + vertical[1], AMBER, 9, size=26)

    b.text(300, 160, t('Pôle géographique', 'Geographic pole'), 30, MUTED, 'end', 700)
    b.line(310, 162, cx - 8, 188, MUTED, 2.5)
    for heading, value, top, latitude, reach in (
            (t('Pôle magnétique', 'Magnetic pole'), t('inclinaison 90°', 'dip 90°'), 158, 90, 1.27),
            (t('Équateur magnétique', 'Magnetic equator'), t('inclinaison 0°', 'dip 0°'), 470, 0, 1.09)):
        b.text(844, top, heading, 30, INK, 'start', 700)
        b.text(844, top + 38, value, 30, INK, 'start', 600)
        to = place(latitude, reach)
        b.line(834, top, to[0] + 18, to[1], INK, 2.5)
    b.text(844, 300, t('H horizontale', 'H horizontal'), 32, CYAN, 'start', 700)
    b.line(834, 300, x + level[0] + 10, y + level[1] + 6, CYAN, 2.5)
    b.text(534, 446, t('Z verticale', 'Z vertical'), 30, AMBER, weight=700)


def gyroscope(b, x, y, turn):
    """Rotor in its two gimbals; the spin axis is upright on the sheet when turn is zero, and the outer ring is seen almost edge-on."""
    with b.group(f'translate({x} {y}) rotate({turn})'):
        b.path('M-150 0A150 40 0 0 1 150 0', stroke=GREEN, width=11, cap='butt')
        b.circle(0, 0, 122, stroke=CYAN, width=11)
        b.line(0, 20, 0, 122, AMBER, 10)
        b.path('M-88-10V12A88 26 0 0 0 88 12V-10Z', '#7d93ab', '#10203a', 3)
        b.path('M-88-10A88 26 0 0 1 88-10A88 26 0 0 1-88-10Z', '#c9d8e8', '#10203a', 3)
        spin = [(44 * math.sin(math.radians(a)), -72 + 13 * math.cos(math.radians(a))) for a in range(-205, 126, 15)]
        b.curve(spin[:4], INK, 6)
        b.line(0, -122, 0, -10, AMBER, 10)
        b.curve(spin[3:], INK, 6, 22)
        b.path('M-150 0A150 40 0 0 0 150 0', stroke=GREEN, width=11, cap='butt')
        for side in (-1, 1):
            b.line(side * 118, 0, side * 152, 0, INK, 12)


@diagram('ATPL_022_108')
def pro_022_108(b, t):
    """The aeroplane moves around a rotor that keeps its axis: upright for attitude, level for heading."""
    left, right, y = 250, 950, 385
    with b.group(f'translate({left} {y}) rotate(20)'):
        b.poly([(-212, -8), (0, -26), (212, -8), (212, 8), (0, 30), (-212, 8)], CRAFT)
        b.poly([(-13, -188), (13, -188), (22, 0), (-22, 0)], CRAFT)
        b.circle(0, 0, 100, CRAFT)
    b.aeroplane(right, y, 2.4, 35, CRAFT)
    for x, start, end in ((left, -18, 14), (right, -4, 28)):
        b.curve([(x + dx, y + dy) for dx, dy in (polar(208, a) for a in range(start, end + 1, 4))], '#8fb0d6', 7, 26)
    gyroscope(b, left, y, 0)
    gyroscope(b, right, y, 90)

    for row, value, color, end in (
            (205, t('Axe du rotor', 'Spin axis'), AMBER, (left + 8, y - 126)),
            (290, t('Cardan intérieur', 'Inner gimbal'), CYAN, (left + 98, y - 78)),
            (375, t('Cardan extérieur', 'Outer gimbal'), GREEN, (left + 156, y)),
            (460, 'Rotor', INK, (left + 78, y + 14))):
        b.text(600, row, value, 30, color, weight=700)
        half = len(value) * 8.3 + 10
        b.line(600 - half, row, *end, color, 2.5)
        if color == AMBER:
            b.line(600 + half, row, right - 130, y - 6, color, 2.5)
    for x, name, use in ((left, t('Horizon', 'Attitude indicator'), t('tangage et roulis', 'pitch and roll')),
                         (right, t('Directionnel', 'Directional gyro'), t('cap', 'heading'))):
        b.text(x, 632, name, 36, INK, weight=700)
        b.text(x, 674, use, 32, INK)
