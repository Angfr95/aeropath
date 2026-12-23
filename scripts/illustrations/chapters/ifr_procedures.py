"""Air law for instrument flight: privileges, radio failure, IFR levels, obstacle clearance, approach segments and holding."""
import math

from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, GREEN, GREY, GROUND, INK, MUTED, ORANGE, PURPLE, RED, polar

PINK, CLOUD = '#ffb3bc', '#5d7894'


def barrier(b, x, y, raised):
    """Road barrier hinged at (x, y): a raised green arm lets the path through, a level red arm stops it."""
    b.rect(x - 9, y - 12, 18, 46, MUTED, radius=3)
    with b.group(f'rotate({-76 if raised else 0} {x} {y})'):
        b.rect(x - 12, y - 7, 90, 14, GREEN if raised else RED, radius=5)
        for stripe in (26, 56):
            b.rect(x + stripe - 8, y - 7, 14, 14, INK)
    b.circle(x, y, 8, INK, DARK, 2)


@diagram('ATPL_010_103')
def pro_010_103(b, t):
    """Five barriers on one path: all must be raised before the aeroplane may leave."""
    path, rows = 150, [196 + 86 * i for i in range(5)]
    b.line(path, 136, path, 616, '#2c6b52', 26, cap='butt')
    b.poly([(path - 32, 602), (path + 32, 602), (path, 632)], '#2c6b52')
    checks = ((t('Licence', 'Licence'), t('sans échéance', 'no expiry date')),
              (t('Qualification', 'Rating'), t('IR : 1 an', 'IR: 1 year')),
              (t('Certificat médical', 'Medical certificate'), t('classe 1 : 12 mois', 'class 1: 12 months')),
              (t('Expérience récente', 'Recent experience'), t('3 cycles en 90 jours', '3 cycles in 90 days')),
              (t('Forme du jour', 'Fitness today'), ''))
    for y, (name, value) in zip(rows, checks):
        barrier(b, path - 48, y + 8, True)
        b.text(250, y, name, 34, INK, 'start', 700)
        b.text(610, y, value, 32, AMBER, 'start', 700)
    barrier(b, 622, rows[4], False)
    b.lines(734, rows[4], t(('Un doute : avis', 'aéromédical d’abord'), ('Any doubt: aero-medical', 'advice first')), 30, PINK, 'start', 700, 1.2)
    # One briefcase for the two documents carried on board.
    for y in (rows[0], rows[2]):
        b.poly([(950, y), (1072, y), (1072, rows[1] + (52 if y > rows[1] else -46))], stroke=CYAN, width=4, closed=False)
    b.path(f'M1052 {rows[1] - 22}V{rows[1] - 38}H1092V{rows[1] - 22}', stroke=CYAN, width=6)
    b.rect(1026, rows[1] - 22, 92, 60, CYAN, radius=8)
    b.line(1026, rows[1] + 4, 1118, rows[1] + 4, DARK, 3)
    b.rect(1064, rows[1] - 3, 16, 14, DARK, radius=2)
    b.text(1008, rows[1], t('À bord', 'On board'), 30, CYAN, 'end', 700)
    b.rect(40, 690, 1120, 10, GREY)
    b.side_aeroplane(300, 654, .8, 0, INK)
    b.arrow(412, 656, 540, 656, GREEN, 10, size=32)
    b.text(560, 656, t('Départ', 'Departure'), 34, GREEN, 'start', 700)


@diagram('ATPL_010_104')
def pro_010_104(b, t):
    """Radio failure drawn against time: 20 minutes as assigned, then as filed, down at the expected time."""
    minute, failure, expected = 11.5, 190, 785
    climb, landing = failure + 20 * minute, expected + 30 * minute
    assigned, filed, ground = 372, 222, 590
    b.poly([(30, ground), (30, 566), (110, 548), (210, 556), (330, 532), (430, 552), (520, 540), (650, 558), (730, 512), (768, 492), (822, 528), (890, 566), (980, ground)], '#8796a8')
    b.rect(30, ground, 1140, 6, GROUND)
    b.rect(1030, ground - 5, 136, 9, INK)
    for x, top in ((failure, assigned), (climb, assigned), (expected, filed), (landing, ground)):
        b.line(x, top + 10, x, 604, MUTED, 2.5, '3 9')
    b.poly([(40, 482), (696, 482), (696, 442), (expected - 10, 442)], stroke=PINK, width=4, closed=False, dash='14 10')
    b.text(434, 456, t('Altitude minimale', 'Minimum altitude'), 28, PINK, 'start', 700)
    b.line(40, assigned, failure, assigned, MUTED, 7)
    b.line(failure, assigned, climb, assigned, AMBER, 8)
    # A stretched coil stands for the turns of the holding pattern.
    loops = [2 * math.pi * i / 24 for i in range(49)]
    coil = [(672 + (expected - 672) * a / loops[-1] + 30 * math.sin(a), filed + 15 * (1 - math.cos(a))) for a in loops]
    b.curve([(climb, assigned), (climb + 16, assigned - 14), (520, filed + 14), (540, filed), (600, filed)] + coil, CYAN, 7)
    b.curve([(expected, filed), (830, filed + 22), (900, 340), (985, 462), (1065, ground - 30), (landing, ground - 8)], GREEN, 8, 28)
    b.side_aeroplane(96, assigned - 4, .5, 0, INK, gear=False)
    b.line(failure, assigned - 22, failure, 286, INK, 6)
    for reach in (20, 36):
        for side in (90, -90):
            b.curve([(failure + dx, 286 + dy) for dx, dy in (polar(reach, side + a) for a in range(-42, 43, 12))], INK, 5)
    b.line(failure - 40, 330, failure + 40, 246, RED, 9)
    b.tag(failure, 208, '7600', RED, 32)
    b.text(236, assigned - 32, t('Niveau assigné', 'Assigned level'), 28, AMBER, 'start', 700)
    b.text(660, filed - 38, t('Plan de vol déposé', 'Filed flight plan'), 28, CYAN, 'end', 700)
    b.text(712, filed - 38, t('Repère de destination', 'Destination fix'), 28, INK, 'start', 700)
    b.rect(30, 622, 1140, 4, MUTED)
    for x, width, color, value in ((failure, climb - failure, AMBER, '20 min'), (expected, landing - expected, GREEN, '30 min')):
        b.rect(x, 604, width, 42, color, radius=6)
        b.text(x + width / 2, 625, value, 32, DARK, weight=700)
    b.text(expected, 676, t('Heure d’approche prévue', 'Expected approach time'), 28, INK, weight=700)
    b.text(1166, 676, t('Atterrissage', 'Landing'), 28, GREEN, 'end', 700)


@diagram('ATPL_010_105')
def pro_010_105(b, t):
    """State altitude, then the highest obstacle within 8 km, then odd or even by magnetic track."""
    thousand, centre, reach = 78, 545, 205
    summit, hill = 478, 606
    floor = summit - 2 * thousand

    def step(x, y, number):
        b.circle(x, y, 22, AMBER)
        b.text(x, y, number, 30, DARK, weight=700)

    b.poly([(690, 700), (742, 560), (775, 470), (802, 398), (832, 452), (868, 560), (900, 700)], '#6d7a8a')
    b.terrain([(30, 660), (90, 650), (128, hill + 10), (150, hill), (176, hill + 12), (230, 652), (330, 640), (400, 560), (446, 520), (490, summit), (530, 516), (590, 556), (650, 610), (720, 660), (900, 676)])
    b.add(f'<ellipse cx="{centre}" cy="{floor}" rx="{reach}" ry="34" fill="{GREEN}" fill-opacity=".28" stroke="{GREEN}" stroke-width="5"/>')
    b.cloud(centre, floor - 48, 1.45, CLOUD)
    b.side_aeroplane(centre + 6, floor - 52, .66, 0, INK, gear=False)
    b.line(centre, floor, centre + reach, floor, INK, 4)
    b.circle(centre, floor, 6, INK)
    b.text(centre + reach + 16, floor, '8 km', 32, INK, 'start', 700)
    b.measure(490, summit - 2, 490, floor + 2, '')
    b.text(508, (summit + floor) / 2 + 24, t('+ 2 000 ft', '+ 2,000 ft'), 32, AMBER, 'start', 700)
    b.text(490, 634, t('montagne', 'mountains'), 28, INK, weight=600)
    b.line(60, hill - thousand, 240, hill - thousand, GREEN, 6)
    b.measure(150, hill - 2, 150, hill - thousand + 2, '')
    b.text(168, hill - thousand / 2, t('+ 1 000 ft', '+ 1,000 ft'), 32, AMBER, 'start', 700)
    b.text(150, 680, t('ailleurs', 'elsewhere'), 28, INK, weight=600)
    b.text(806, 612, t('trop loin', 'too far'), 28, INK, weight=600)
    step(58, 160, '1')
    b.text(94, 160, t('D’abord l’altitude de l’État', 'State altitude first'), 34, INK, 'start', 700)
    step(58, 330, '2')
    b.lines(94, 346, t(('Sinon, l’obstacle', 'le plus haut'), ('Otherwise, the', 'highest obstacle')), 28, INK, 'start', 700, 1.2)
    x, y, r = 1030, 420, 128
    for side, color in ((1, ORANGE), (0, PURPLE)):
        b.path(f'M{x} {y - r}A{r} {r} 0 0 {side} {x} {y + r}Z', color)
    b.circle(x, y, r, stroke=INK, width=5)
    b.line(x, y - r - 12, x, y + r + 12, INK, 5)
    b.text(x + 60, y, t('Impair', 'Odd'), 32, DARK, weight=700)
    b.text(x - 60, y, t('Pair', 'Even'), 32, DARK, weight=700)
    b.text(x, y - r - 32, '000°', 28, INK, weight=700)
    b.text(x, y + r + 34, '180°', 28, INK, weight=700)
    step(882, 212, '3')
    b.text(914, 212, t('Route magnétique', 'Magnetic track'), 28, INK, 'start', 700)


@diagram('ATPL_010_108')
def pro_010_108(b, t):
    """The designer adds the MOC to the obstacle, the operator adds a little more, the pilot stays above."""
    mast, top, oca, mda = 450, 556, 356, 240
    b.terrain([(30, 662), (150, 650), (270, 636), (370, 616), (mast, 606), (530, 622), (640, 656), (780, 682), (1170, 684)])
    b.rect(860, 676, 280, 9, INK)
    b.poly([(mast - 15, 608), (mast, top), (mast + 15, 608)], stroke=INK, width=5, closed=False)
    b.line(mast - 9, 588, mast + 9, 588, INK, 4)
    b.line(mast - 60, top, mast + 60, top, MUTED, 3, '8 8')
    b.line(40, oca, 1160, oca, CYAN, 5)
    b.line(40, mda, 1160, mda, AMBER, 11)
    for tip in (top, oca + 3):
        b.arrow(mast, (top + oca) / 2, mast, tip, CYAN, 11, size=32)
    b.arrow(mast, oca - 3, mast, mda + 6, AMBER, 4, size=20)
    b.side_aeroplane(1000, mda - 28, 1.1, 0, INK, gear=False)
    for y, color, name, who in ((mda, AMBER, 'MDA/H', t('Exploitant, pilote', 'Operator, pilot')), (oca, CYAN, 'OCA/H', t('Concepteur', 'Designer'))):
        b.text(44, y - 34, name, 38, color, 'start', 700)
        b.text(198, y - 33, who, 30, INK, 'start', 600)
    b.text(mast + 30, 432, 'MOC', 42, CYAN, 'start', 700)
    b.text(mast + 30, 480, '75 m (246 ft)', 34, INK, 'start', 700)
    b.text(mast + 30, 522, t('avec FAF', 'with FAF'), 28, INK, 'start')
    b.text(mast + 26, (oca + mda) / 2, t('Facteurs d’exploitation', 'Operational factors'), 30, AMBER, 'start', 700)
    b.callout(180, 566, 'Obstacle', (mast - 8, 580), INK, 32, weight=700)
    # Equipment, crew, weather.
    y = (oca + mda) / 2 + 4
    b.poly([(892, y + 28), (906, y - 10), (920, y + 28)], stroke=INK, width=5, closed=False)
    for reach in (16, 29):
        for side in (90, -90):
            b.curve([(906 + dx, y - 14 + dy) for dx, dy in (polar(reach, side + a) for a in range(-40, 41, 10))], INK, 4)
    for x in (990, 1030):
        b.circle(x, y - 14, 12, INK)
        b.path(f'M{x - 18} {y + 28}V{y + 18}Q{x - 18} {y + 3} {x} {y + 3}Q{x + 18} {y + 3} {x + 18} {y + 18}V{y + 28}Z', INK)
    b.cloud(1116, y - 2, .5, INK)
    for x in (1096, 1114, 1132):
        b.line(x, y + 16, x - 6, y + 30, INK, 4)


@diagram('ATPL_010_109')
def pro_010_109(b, t):
    """Five coloured segments cut by four points, above a clearance that shrinks towards the runway."""
    foot, ground = .115, 606
    y = lambda feet: ground - feet * foot
    points = [(34, 3850), (216, 3350), (440, 2250), (690, 2050), (950, 400)]
    # The missed approach climbs at 2.5 %, against 5.2 % down the final segment.
    ahead = 1166 - 950
    out = 400 + (2050 - 400) / (950 - 690) * ahead * 2.5 / 5.2
    b.poly([(30, ground), (30, y(700)), (90, y(1000)), (150, y(900)), (260, y(1100)), (330, y(960)), (420, y(620)), (500, y(700)), (585, y(900)), (640, y(640)), (690, y(130)),
            (790, y(130)), (880, y(50)), (930, ground), (1170, ground)], GROUND)
    b.rect(30, ground, 1140, 6, GROUND)
    for left, right, obstacle, margin, value in ((30, 440, 1100, 1000, t('Marge : 1 000 ft', 'Clearance: 1,000 ft')), (440, 690, 900, 492, '492 ft'), (690, 950, 130, 246, '246 ft')):
        b.rect(left, y(obstacle + margin), right - left, margin * foot, INK, opacity=.3)
        b.text((left + right) / 2, y(obstacle + margin / 2) if margin > 300 else y(obstacle + margin) - 22, value, 30, INK, weight=700)
    b.rect(966, ground - 6, 190, 10, INK)
    names = ((MUTED, t('Arrivée', 'Arrival'), t('Rejoindre', 'Join')), (CYAN, t('Initiale', 'Initial'), t('Manœuvrer', 'Manoeuvre')),
             (PURPLE, t('Intermédiaire', 'Intermediate'), t('Ralentir', 'Slow down')), (AMBER, t('Finale', 'Final'), t('S’aligner, descendre', 'Align, descend')),
             (ORANGE, t('Interrompue', 'Missed'), t('Monter', 'Climb')))
    for (color, name, task), (x1, h1), (x2, h2) in zip(names, points, points[1:] + [(1166, out)]):
        if color == ORANGE:
            b.arrow(x1, y(h1), x2, y(h2), color, 9, size=30)
        else:
            b.line(x1, y(h1), x2, y(h2), color, 9)
        b.rect(x1 + 3, 622, x2 - x1 - 6, 7, color)
        b.text((x1 + x2) / 2, 650, name, 28, color, weight=700)
        b.text((x1 + x2) / 2, 684, task, 26, INK)
    for (x, height), name in zip(points[1:], ('IAF', 'IF', 'FAF / FAP', 'MAPt')):
        b.circle(x, y(height), 11, INK, DARK, 3)
        b.text(x + (18 if name == 'MAPt' else 6), y(height) + (20 if name == 'MAPt' else -34), name, 32, INK, 'start', 700)
    b.side_aeroplane(575, y(2142) - 18, .6, -5, INK, gear=False)
    b.text(1166, 156, t('Hauteurs exagérées', 'Heights exaggerated'), 24, MUTED, 'end')


@diagram('ATPL_010_110')
def pro_010_110(b, t):
    """Right-hand racetrack: inbound to the fix, turn, abeam, outbound; two protections around it."""
    back, fix, top, r = 304, 696, 286, 139
    bottom, middle = top + 2 * r, top + r
    for grown, fill, edge in ((132, '#3d5a7c', '#9fb7d0'), (54, '#1c5fae', BLUE)):
        b.rect(back - r - grown, top - grown, fix - back + 2 * (r + grown), 2 * (r + grown), fill, edge, 4, r + grown)
    b.path(f'M{fix} {top}A{r} {r} 0 0 1 {fix} {bottom}', stroke=INK, width=8)
    b.path(f'M{back} {bottom}A{r} {r} 0 0 1 {back} {top}', stroke=INK, width=8)
    b.line(fix, top + 24, fix, bottom, INK, 4, '10 9')
    b.poly([(fix - 42, bottom), (fix - 42, bottom - 42), (fix, bottom - 42)], stroke=INK, width=3, closed=False)
    b.arrow(back, top, 520, top, CYAN, 9, size=30)
    b.line(515, top, fix, top, CYAN, 9)
    b.line(fix, bottom, back, bottom, AMBER, 9)
    b.aeroplane(352, bottom, .5, -90, INK)
    b.poly([(fix, top - 24), (fix + 23, top + 16), (fix - 23, top + 16)], INK, DARK, 3)
    b.circle(fix, bottom, 25, INK, DARK, 3)
    b.rect(fix - 5, bottom - 36, 10, 11, INK)
    b.line(fix, bottom, fix, bottom - 15, DARK, 4)
    b.line(fix, bottom, fix + 9, bottom + 5, DARK, 4)
    b.text(500, top + 40, t('Rapprochement', 'Inbound'), 32, CYAN, weight=700)
    b.text(510, bottom - 40, t('Éloignement', 'Outbound'), 32, AMBER, weight=700)
    b.callout(994, 190, t('Repère', 'Fix'), (fix + 17, top - 2), INK, 34, 'start', 700)
    b.callout(994, 624, t('Travers', 'Abeam'), (fix + 29, bottom + 3), INK, 34, 'start', 700)
    b.text(500, top - 30, t('Aire d’attente', 'Holding area'), 30, INK, weight=700)
    b.text(500, top - 94, t('Zone tampon : 5 NM', 'Buffer area: 5 NM'), 30, INK, weight=700)
    b.measure(690, top - 130, 690, top - 56, '', INK)
    b.line(980, middle, fix + r + 6, middle, INK, 3)
    b.circle(fix + r, middle, 7, INK)
    b.lines(994, middle, t(('Virage :', '25°', 'ou 3°/s'), ('Turn:', '25°', 'or 3°/s')), 34, INK, 'start', 700, 1.2)
    b.text(1166, 684, t('Non à l’échelle', 'Not to scale'), 24, MUTED, 'end')
