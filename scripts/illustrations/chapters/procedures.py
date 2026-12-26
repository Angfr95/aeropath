"""Operational procedures: walk-around, taxi, approach, traffic pattern, engine failure, water, fire, wake and runway state."""
import math
from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, GREEN, GROUND, INK, MUTED, ORANGE, PANEL, RED, polar

TARMAC, SEA = '#3c4a5c', '#1a5288'


def cross(b, x, y, size, color=RED):
    for side in (-1, 1):
        b.line(x - size, y - side * size, x + size, y + side * size, color, 9)


def tick(b, x, y, size, color=GREEN):
    b.poly([(x - size, y), (x - size * .25, y + size * .75), (x + size, y - size * .8)], stroke=color, width=9, closed=False)


@diagram('PPL_OP_001')
def ppl_op_001(b, t):
    """One clockwise lap round the aeroplane, with what each stop checks."""
    x, y = 600, 410
    b.aeroplane(x, y, 2.5, 0, '#c9d8e8')
    b.path(f'M{x - 40} {y - 60}Q{x - 250} {y - 90} {x - 236} {y + 40}', stroke=AMBER, width=5, dash='12 9')
    b.curve([(x - 236, y + 40), (x - 226, y - 90), (x - 60, y - 226), (x + 60, y - 226), (x + 226, y - 90), (x + 236, y + 60), (x + 110, y + 130), (x + 96, y + 220), (x - 60, y + 234)], AMBER, 5, 28, '12 9')
    stops = ((1, x - 34, y - 56, 36, 236, 'Cabine', 'Cockpit', 'contact coupé, sélecteur', 'ignition off, selector'),
             (2, x - 236, y + 36, 36, 366, 'Aile gauche', 'Left wing', 'bouchon, purge, givre', 'cap, drain, frost'),
             (3, x, y - 236, 846, 176, 'Nez', 'Nose', 'huile, hélice', 'oil, propeller'),
             (4, x + 236, y + 36, 866, 330, 'Aile droite', 'Right wing', 'bouchon, purge, aileron', 'cap, drain, aileron'),
             (5, x + 60, y + 120, 846, 484, 'Fuselage', 'Fuselage', 'prise statique', 'static port'),
             (6, x + 96, y + 216, 846, 610, 'Empennage', 'Tail', 'gouvernes, verrous', 'controls, locks'),
             (7, x - 60, y + 104, 36, 516, 'Roues', 'Wheels', 'repère pneu-jante', 'tyre-to-rim mark'))
    for number, px, py, tx, ty, french, english, check, english_check in stops:
        b.marker(px, py, str(number), AMBER, r=25)
        b.marker(tx + 24, ty, str(number), AMBER, r=21)
        b.text(tx + 58, ty, t(french, english), 32, INK, 'start', 700)
        b.text(tx, ty + 42, t(check, english_check), 27, INK, 'start')
    b.path('M52 604H92L86 672H58Z', '#dff4ff', INK, 3)
    b.lines(112, 640, t(('100LL incolore', '= eau'), ('colourless 100LL', '= water')), 28, RED, 'start', 700)


@diagram('PPL_OP_002')
def ppl_op_002(b, t):
    """Dive away from a tail wind, climb into a head wind: stick position by quarter."""
    x, y, r = 600, 396, 236
    b.circle(x, y, r, '#13263d', '#35506f', 3)
    for angle in (0, 90):
        dx, dy = polar(r, angle)
        b.line(x - dx, y - dy, x + dx, y + dy, MUTED, 3, '8 9')
    b.aeroplane(x, y, 1.35, 0, INK)
    corners = ((315, 40, 'start', 180, t('Avant gauche', 'Ahead left'), t('manche à gauche,', 'stick left,'), t('profondeur neutre', 'elevator neutral'), (-1, 0), CYAN),
               (45, 1160, 'end', 180, t('Avant droit', 'Ahead right'), t('manche à droite,', 'stick right,'), t('profondeur neutre', 'elevator neutral'), (1, 0), CYAN),
               (225, 40, 'start', 500, t('Arrière gauche', 'Behind left'), t('manche à droite', 'stick right'), t('et en avant', 'and forward'), (1, -1), ORANGE),
               (135, 1160, 'end', 500, t('Arrière droit', 'Behind right'), t('manche à gauche', 'stick left'), t('et en avant', 'and forward'), (-1, -1), ORANGE))
    for angle, tx, anchor, ty, quarter, first, second, (sx, sy), colour in corners:
        (ax, ay), (bx, by) = polar(r + 34, angle), polar(134, angle)
        b.arrow(x + ax, y + ay, x + bx, y + by, colour, 15, size=44)
        b.text(tx, ty, quarter, 32, colour, anchor, 700)
        b.lines(tx, ty + 62, (first, second), 29, INK, anchor)
        cx = tx + (50 if anchor == 'start' else -50)
        b.rect(cx - 46, ty + 112, 92, 92, PANEL, MUTED, 3, 12)
        b.line(cx, ty + 158, cx + 26 * sx, ty + 158 + 26 * sy, MUTED, 9)
        b.circle(cx + 26 * sx, ty + 158 + 26 * sy, 15, colour)
    b.text(600, 672, t('Train classique, vent de l’avant : manche en arrière', 'Tailwheel, wind from ahead: stick back'), 29, AMBER, weight=700)


@diagram('PPL_OP_003')
def ppl_op_003(b, t):
    """The gate at three hundred feet has two exits only."""
    ground, threshold, mile = 604, 940, 262
    height = lambda miles: ground - 108 * miles
    b.rect(30, ground, 1140, 12, GROUND)
    b.rect(threshold, ground - 4, 230, 16, '#c3cedb')
    b.line(threshold - 3.3 * mile, height(3.3), threshold, ground - 4, CYAN, 7)
    for miles, feet in ((3, 900), (2, 600), (1, 300)):
        px = threshold - miles * mile
        b.line(px, height(miles) + 8, px, ground, MUTED, 3, '6 9')
        b.text(px, ground + 40, f'{miles} NM', 32, INK, weight=700)
        if miles > 1:
            b.text(px + 14, height(miles) + 58, f'{feet} ft', 32, INK, 'start', 700)
    b.text(threshold - 2.45 * mile, height(2.45) - 58, t('plan de 3°, 5 %', '3° path, 5%'), 32, CYAN, 'start', 700)
    gate = threshold - mile
    b.line(gate, height(1) - 74, gate, height(1) + 74, AMBER, 13)
    b.lines(gate - 16, height(1) - 138, t(('300 ft :', 'stabilisé ?'), ('300 ft:', 'stabilised?')), 34, AMBER, weight=700)
    b.curve([(gate + 12, height(1) - 2), (gate + 90, height(1) - 6), (gate + 180, height(1) - 66), (gate + 270, height(1) - 142)], RED, 10, 36)
    b.text(gate + 160, height(1) + 26, t('oui : poursuivre', 'yes: continue'), 30, GREEN, 'start', 700)
    b.arrow(gate + 20, height(1) + 8, threshold - 40, ground - 20, GREEN, 9, size=32)
    b.text(776, 156, t('non : remise de gaz', 'no: go around'), 36, RED, 'start', 700)
    for i, (french, english) in enumerate((('puissance et assiette', 'power and attitude'), ('réchauffe sur froid', 'carb heat cold'), ('volets par crans', 'flaps in stages'), ('radio', 'radio'))):
        b.marker(796, 204 + i * 44, str(i + 1), RED, r=18)
        b.text(828, 204 + i * 44, t(french, english), 29, INK, 'start')
    b.line(threshold + 90, ground - 4, threshold + 90, ground - 70, INK, 5)
    b.poly([(threshold + 92, ground - 70), (threshold + 140, ground - 54), (threshold + 92, ground - 38)], ORANGE)
    b.lines(threshold + 90, ground + 58, t(('dernier point', 'de toucher'), ('latest', 'touchdown point')), 28, ORANGE, weight=700)


@diagram('PPL_OP_004')
def ppl_op_004(b, t):
    """Left-hand circuit of runway 23, landing towards the left of the sheet, and one message cut into its parts."""
    runway = 262
    b.rect(380, runway - 20, 460, 40, TARMAC, INK, 3)
    b.text(812, runway, '23', 28, INK, turn=-90, weight=700)
    b.text(408, runway, '05', 28, INK, turn=90, weight=700)
    b.rect(520, 140, 190, 58, '#2b3a4d', MUTED, 2, 8)
    b.poly([(700, 198), (700, 216), (800, 216), (800, 242)], stroke=MUTED, width=6, closed=False)
    b.poly([(440, 242), (440, 216), (560, 216), (560, 198)], stroke=MUTED, width=6, closed=False)
    b.poly([(380, runway), (190, runway), (190, 480), (1110, 480), (1110, runway), (850, runway)], stroke=MUTED, width=4, closed=False, dash='14 10')
    b.arrow(290, 480, 400, 480, ORANGE, 6, size=26)
    b.arrow(1110, 420, 1110, 330, ORANGE, 6, size=26)
    b.arrow(1010, runway, 900, runway, ORANGE, 6, size=26)
    b.arrow(340, runway, 236, runway, BLUE, 6, size=26)
    b.arrow(60, 190, 160, 190, INK, 9, size=30)
    b.text(110, 158, t('Vent', 'Wind'), 28, INK, weight=700)
    for number, x, y in ((1, 548, 169), (2, 800, 206), (3, 764, runway), (4, 190, 330)):
        b.marker(x, y, str(number), '#7fb2ff')
    for number, x, y in ((1, 100, 436), (2, 600, 480), (3, 1110, 372), (4, 960, runway), (5, 440, 206), (6, 682, 169)):
        b.marker(x, y, str(number), ORANGE)
    b.arrow(124, 446, 184, 474, ORANGE, 6, size=24)
    b.text(240, 312, t('Départ', 'Departure'), 29, '#7fb2ff', 'start', 700)
    b.lines(240, 396, t(('1 parking', '2 point d’attente', '3 aligné', '4 sortie du circuit'), ('1 apron', '2 holding point', '3 lined up', '4 leaving the circuit')), 26, INK, 'start')
    b.text(560, 312, t('Arrivée', 'Arrival'), 29, ORANGE, 'start', 700)
    b.lines(560, 380, t(('1 avant l’intégration', '2 vent arrière', '3 base'), ('1 before joining', '2 downwind', '3 base')), 26, INK, 'start')
    b.lines(860, 380, t(('4 finale', '5 piste dégagée', '6 parking'), ('4 final', '5 runway vacated', '6 apron')), 26, INK, 'start')
    x = 30
    for width, words, role in ((150, 'Belval,', t('aérodrome', 'aerodrome')), (190, 'F-GABC,', t('indicatif', 'call sign')), (380, t('vent arrière main gauche', 'left-hand downwind'), 'position'),
                               (190, t('piste 23,', 'runway 23,'), t('piste', 'runway')), (206, t('pour un complet', 'full stop'), t('intention', 'intention'))):
        b.rect(x, 552, width, 74, PANEL, CYAN, 3, 12)
        b.text(x + width / 2, 589, words, 28 if len(words) < 14 or width > 300 else 25, INK, weight=700)
        b.text(x + width / 2, 660, role, 26, CYAN)
        x += width + 6


@diagram('PPL_OP_005')
def ppl_op_005(b, t):
    """Coming back takes 210 degrees one way and 30 the other; going ahead takes none."""
    x, y, r = 330, 330, 72
    b.rect(x - 26, 588, 52, 104, TARMAC, INK, 3)
    b.line(x, 584, x, y, MUTED, 4, '12 9')
    b.poly([(x, y)] + [(x + dx, y + dy) for dx, dy in (polar(190, a) for a in range(-30, 31, 5))], GREEN, opacity=.25)
    b.arrow(x, y, x, 176, GREEN, 9, size=32)
    b.lines(40, 196, t(('Devant :', 'face au vent'), ('Ahead:', 'into wind')), 32, GREEN, 'start', 700)
    turn = [(x + r - r * math.cos(math.radians(a)), y - r * math.sin(math.radians(a))) for a in range(0, 211, 15)]
    small = 60
    joint = x + small * (1 - math.cos(math.radians(30)))
    span = turn[-1][0] - joint
    low = turn[-1][1] + span / math.tan(math.radians(30))
    b.curve(turn + [(joint, low)] + [(x + small - small * math.cos(math.radians(a)), low + small * (.5 - math.sin(math.radians(a)))) for a in (20, 10, 0)] + [(x, low + 58)], RED, 8, 30)
    b.circle(x, y, 13, RED, INK, 3)
    b.text(x - 26, y + 4, t('Panne', 'Engine failure'), 30, RED, 'end', 700)
    b.text(x + 2 * r + 18, y - 34, '210°', 40, RED, 'start', 700)
    b.text(joint + 44, low + 22, '30°', 36, RED, 'start', 700)
    b.lines(x + 150, 474, t(('vent', 'arrière'), ('tailwind',)), 30, RED, 'start', 700)
    b.arrow(720, 142, 720, 256, INK, 12, size=38)
    b.text(750, 196, t('Vent', 'Wind'), 34, INK, 'start', 700)
    b.rect(690, 330, 470, 330, PANEL, '#35506f', 2, 16)
    for row, value, colour in ((0, '210° + 30° = 240°', INK), (1, t('à 10° par seconde : 24 s', 'at 10° per second: 24 s'), INK), (2, t('+ 4 s de réaction : 28 s', '+ 4 s to react: 28 s'), INK), (3, t('à 900 ft/min :', 'at 900 ft/min:'), INK), (4, t('420 ft perdus', '420 ft lost'), RED)):
        b.text(925, 374 + row * 60, value, 44 if row == 4 else 33, colour, weight=700 if row in (0, 4) else 400)


@diagram('PPL_OP_007')
def ppl_op_007(b, t):
    """Beyond gliding distance the single needs jackets; far out every aeroplane does."""
    sea, coast, glide, far = 410, 300, 690, 920
    b.rect(coast - 60, sea, 1170 - coast + 60, 110, '#1b5a94')
    b.poly([(30, 520), (30, 330), (150, 344), (230, 392), (coast, sea), (coast + 30, 520)], GROUND)
    b.line(glide, 206, coast, sea - 2, GREEN, 6, '16 10')
    b.line(glide, 236, glide, 600, MUTED, 3, '6 9')
    b.side_aeroplane(glide, 190, .8, 0, INK)
    b.text(430, 256, t('portée de plané', 'gliding distance'), 32, GREEN, weight=700)
    b.line(far, 330, far, 600, INK, 5)
    b.text(far, 302, t('50 NM ou 30 min', '50 NM or 30 min'), 32, INK, weight=700)
    for left, right, colour, head, body in ((coast, glide, GREEN, t('Monomoteur', 'Single-engine'), t(('gilet non exigé',), ('no life-jacket', 'required'))),
                                            (glide, far, AMBER, t('Monomoteur', 'Single-engine'), t(('1 gilet', 'par personne'), ('1 life-jacket', 'per person'))),
                                            (far, 1170, RED, t('Tout avion', 'Any aeroplane'), t(('gilets, et risque', 'à évaluer'), ('life-jackets, and', 'risk assessed')))):
        b.rect(left + 3, 534, right - left - 6, 26, colour, radius=6)
        b.text((left + right) / 2, 592, head, 29, colour, weight=700)
        b.lines((left + right) / 2, 652 if len(body) > 1 else 634, body, 28, INK)
    b.text(120, 470, t('côte', 'coast'), 30, INK, weight=700)
    b.text(500, 466, t('mer', 'sea'), 30, INK, weight=700)


@diagram('PPL_OP_008')
def ppl_op_008(b, t):
    """Take one side away and the triangle no longer holds."""
    top, left, right = (600, 158), (376, 546), (824, 546)
    b.poly([top, left, right], '#1a2c45')
    for start, end, colour in ((left, top, AMBER), (top, right, CYAN), (left, right, RED)):
        b.line(*start, *end, colour, 20)
    b.path('M600 262C626 306 664 336 652 392C646 432 624 446 600 446C574 446 552 430 548 394C544 362 566 350 570 318C584 330 588 340 590 352C604 328 606 296 600 262Z', ORANGE)
    b.path('M604 350C618 372 634 386 628 412C624 432 614 438 602 438C588 438 576 428 576 410C576 392 592 384 604 350Z', AMBER)
    b.text(600, 480, t('Halon, remplaçant', 'Halon, substitute'), 27, INK, weight=700)
    b.text(600, 514, t('bloque la réaction', 'blocks the reaction'), 26, INK)
    b.arrow(478, 346, 386, 293, AMBER, 13, size=40)
    b.arrow(722, 346, 814, 293, CYAN, 13, size=40)
    b.arrow(600, 562, 600, 628, RED, 13, size=40)
    b.text(210, 238, t('Combustible', 'Fuel'), 42, AMBER, weight=700)
    b.text(210, 290, t('essence fermée', 'fuel off'), 32, INK)
    b.text(990, 238, t('Oxygène', 'Oxygen'), 42, CYAN, weight=700)
    b.lines(990, 308, t(('aérations fermées,', 'CO₂'), ('vents closed,', 'CO₂')), 32, INK)
    b.text(580, 662, t('Chaleur', 'Heat'), 42, RED, 'end', 700)
    b.text(620, 664, t('eau, courant coupé', 'water, power off'), 32, INK, 'start')


@diagram('PPL_OP_009')
def ppl_op_009(b, t):
    """Lift off before the heavy aircraft rotated, then stay above its path."""
    ground, metre = 590, .37
    at = lambda metres: 50 + metres * metre
    b.rect(30, ground, 1140, 10, GROUND)
    b.rect(at(0), ground - 4, 2250 * metre, 16, '#c3cedb')
    rotation = at(1500)
    b.line(rotation, 268, rotation, ground, INK, 4, '12 9')
    b.curve([(at(0), ground - 14), (rotation - 60, ground - 14), (rotation, ground - 16), (rotation + 120, ground - 62), (1150, 386)], RED, 9, 34)
    b.curve([(at(0), ground - 26), (at(330), ground - 26), (at(400), ground - 32), (at(700), ground - 118), (rotation + 40, 262), (1040, 158)], CYAN, 9, 34)
    for x, y, radius in ((744, 562, 17), (836, 536, 24), (938, 510, 30), (1050, 486, 36)):
        b.swirl(x, y, radius, 2, 60, True, RED, 5, 16)
    b.text(at(400) + 6, 436, t('envol avant', 'lift off before'), 34, CYAN, weight=700)
    b.line(at(400) + 6, 458, at(400) + 2, ground - 42, CYAN, 3)
    b.lines(430, 230, t(('rester au-dessus,', 's’écarter au vent'), ('stay above,', 'turn upwind')), 34, CYAN, weight=700)
    b.lines(rotation + 16, 350, t(('rotation', 'du lourd'), ('heavy', 'rotates')), 30, INK, 'start', 700)
    b.text(at(400), 632, '400 m', 30, CYAN, weight=700)
    b.text(rotation, 632, t('1 500 m', '1,500 m'), 30, INK, weight=700)
    b.text(330, 674, t('ici, pas de tourbillon', 'no vortex here'), 32, GREEN, weight=700)
    b.text(936, 660, t('le sillage commence ici', 'the wake starts here'), 32, RED, weight=700)
    b.text(936, 696, t('et descend', 'and sinks'), 32, RED, weight=700)


@diagram('PPL_OP_010')
def ppl_op_010(b, t):
    """With a light wind, land along the swell and never across its face."""
    b.rect(30, 134, 1140, 470, SEA, radius=14)
    for i in range(6):
        b.rect(90 + i * 190, 134, 76, 470, '#6fa9d8', opacity=.55)
    b.text(218, 168, t('crêtes de la houle', 'swell crests'), 30, INK, weight=700, halo=SEA)
    b.arrow(70, 214, 330, 214, INK, 20, size=56)
    b.text(200, 262, t('sens de la houle', 'swell direction'), 30, INK, weight=700, halo=SEA)
    b.arrow(70, 540, 180, 540, AMBER, 9, size=30)
    b.text(200, 540, t('vent faible', 'light wind'), 30, AMBER, 'start', 700, halo=SEA)
    b.line(508, 590, 508, 470, GREEN, 8)
    b.aeroplane(508, 390, .95, 0, '#8ff0b4')
    tick(b, 636, 340, 24)
    b.lines(606, 420, t(('parallèle', 'aux crêtes'), ('parallel', 'to the crests')), 32, INK, 'start', 700, halo=SEA)
    b.line(1160, 330, 1010, 330, RED, 8, '16 10')
    b.aeroplane(930, 330, .95, 270, '#ff8f9c')
    cross(b, 826, 222, 20)
    b.lines(960, 466, t(('face aux crêtes :', 'choc'), ('facing the crests:', 'impact')), 32, INK, weight=700, halo=SEA)
    b.text(600, 656, t('Vent fort : on se pose face au vent', 'Strong wind: land into wind'), 36, AMBER, weight=700)


@diagram('PPL_OP_011')
def ppl_op_011(b, t):
    """One code for each third of the runway, read in the landing direction."""
    b.arrow(60, 164, 330, 164, INK, 10, size=36)
    b.text(352, 164, t('Atterrissage', 'Landing'), 34, INK, 'start', 700)
    colours = ('#2f9e5b', '#7fbf4d', '#c9cf4a', '#f2c14e', '#f29a4a', '#ea6a4f', '#d13b4b')   # code 6 down to code 0
    for i, (code, colour, name, english, grip, english_grip) in enumerate(((5, colours[1], 'Eau, 3 mm au plus', 'Water, 3 mm at most', 'bon', 'good'), (3, colours[3], 'Neige', 'Snow', 'moyen', 'medium'), (2, colours[4], 'Neige fondante', 'Slush', 'moyen à faible', 'medium to poor'))):
        x = 60 + i * 360
        b.rect(x, 208, 360, 170, colour, INK, 3)
        b.text(x + 180, 293, str(code), 120, DARK, weight=700)
        b.text(x + 180, 414, t(name, english), 32, INK, weight=700)
        b.text(x + 180, 456, t(grip, english_grip), 32, colour, weight=700)
    for i, colour in enumerate(colours):
        b.rect(190 + i * 110, 540, 106, 70, colour, radius=8)
        b.text(243 + i * 110, 575, str(6 - i), 42, DARK, weight=700)
    b.text(172, 575, t('sèche', 'dry'), 32, INK, 'end', 700)
    b.lines(972, 575, t(('presque aucun', 'freinage'), ('almost no', 'braking')), 28, INK, 'start', 700)


@diagram('PPL_EMG_001')
def ppl_emg_001(b, t):
    """One aeroplane between two fields, distances to scale: the wind makes the farther one quicker."""
    x, y, mile = 540, 400, 16.4
    for start in (60, 270, 750, 960):
        b.arrow(start, 214, start + 180, 214, BLUE, 8, size=28)
    b.text(600, 214, t('vent 20 kt', 'wind 20 kt'), 44, BLUE, weight=700)
    for miles, side, color, speed, minutes, wind in ((24, -1, ORANGE, 80, 18, t('vent de face', 'headwind')), (30, 1, GREEN, 120, 15, t('vent arrière', 'tailwind'))):
        field = x + side * miles * mile
        b.line(x + side * 74, y, field - side * 58, y, color, 7)
        b.rect(field - 54, y - 13, 108, 26, '#c3cedb', DARK, 3)
        b.line(field - 40, y, field + 40, y, DARK, 4, '14 10')
        middle = (x + side * 74 + field - side * 58) / 2
        b.text(middle, y - 40, f'{miles} NM', 42, color, weight=700)
        b.lines(middle, y + 56, (wind, t(f'vitesse sol {speed} kt', f'ground speed {speed} kt')), 30, INK, weight=600)
        b.text(middle, y + 186, f'{minutes} min', 84, color, weight=700)
    b.aeroplane(x, y, .8, 0, INK)
    b.text(600, 664, t('temps = 60 × distance ÷ vitesse sol', 'time = 60 × distance ÷ ground speed'), 34, MUTED, weight=600)
