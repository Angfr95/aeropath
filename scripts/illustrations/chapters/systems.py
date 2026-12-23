"""Aeroplane systems: structure, controls, fuel, brakes, electricity, carburettor, ignition and power levers."""
import math
from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, GREEN, GREY, INK, MUTED, ORANGE, PANEL, PURPLE, RED, polar, section

METAL, FUEL = '#9db2c8', '#3f86e8'


@diagram('PPL_AC_001')
def ppl_ac_001(b, t):
    """A wing with its middle skin removed: what bends, what shapes, what twists."""
    def at(span, chord, up=0.):
        front, back = (150 + 850 * span, 520 - 120 * span), (330 + 780 * span, 366 - 84 * span)
        return front[0] + chord * (back[0] - front[0]), front[1] + chord * (back[1] - front[1]) - up * (250 - 90 * span)
    cuts = [i / 20 for i in range(21)]
    height = lambda c: section(c, .03, .2)[1] + .1
    top = lambda first, last, colour: b.poly([at(first, c, height(c)) for c in cuts] + [at(last, c, height(c)) for c in cuts[::-1]], colour, INK, 2.5)
    b.poly([(40, 360), (150, 330), (330, 300), (330, 560), (150, 600), (40, 600)], '#33506f', INK, 3)
    b.poly([at(0, 0), at(1, 0), at(1, 0, .1), at(0, 0, .1)], '#7f95ab')
    top(0, .3, METAL)
    b.poly([at(.3, 0, .1), at(.76, 0, .1), at(.76, 1, .06), at(.3, 1, .06)], '#122238')
    for span in (.36, .45, .54, .63, .72):
        b.poly([at(span, c, height(c)) for c in cuts] + [at(span, c, .02) for c in cuts[::-1]], '#58718c', CYAN, 3)
    for chord in (.14, .58, .78):
        b.line(*at(.3, chord, height(chord)), *at(.76, chord, height(chord)), GREEN, 5)
    b.poly([at(.02, .34, .02), at(.76, .34, .02), at(.76, .34, height(.34)), at(.02, .34, height(.34))], AMBER, DARK, 2)
    top(.76, 1, METAL)
    for span in (.12, .36, .6, .84):
        x, y = at(span, 0)
        b.arrow(x, y + 104, x, y + 14, BLUE, 11, size=34)
    b.text(640, 584, t('portance', 'lift'), 32, '#8fc0ff', weight=700)
    b.callout(330, 170, t('longeron : flexion', 'spar: bending'), at(.33, .34, height(.34)), AMBER, 32)
    b.callout(620, 216, t('nervure : forme', 'rib: shape'), at(.54, .7, height(.7)), CYAN, 32)
    b.callout(840, 160, t('lisse : raidit la peau', 'stringer: stiffens the skin'), at(.7, .78, height(.78)), GREEN, 32)
    b.text(1010, 560, t('revêtement : torsion', 'skin: torsion'), 32, INK, weight=700)
    b.line(1010, 538, *at(.9, .3, height(.3)), INK, 2.5)
    b.lines(150, 656, t(('emplanture :', 'effort maximal'), ('root: greatest', 'load')), 32, RED, weight=700)
    b.line(150, 612, 150, 540, RED, 3)
    b.curve([(1116, 392), (1160, 350), (1156, 280), (1110, 246)], PURPLE, 7, 28)
    b.text(1090, 222, t('torsion', 'twist'), 30, PURPLE, weight=700)
    b.text(700, 664, t('longeron : dessus comprimé, dessous tendu', 'spar: top compressed, bottom stretched'), 28, AMBER)


@diagram('PPL_AC_007')
def ppl_ac_007(b, t):
    """The stick pulls one cable; the elevator goes up and pushes the tail down."""
    b.side_aeroplane(650, 420, 4, 0, '#27405f', '#3d648d')
    stick, hinge = (716, 500), (252, 384)
    b.line(hinge[0] + 74, hinge[1], *hinge, METAL, 13)
    tip = hinge[0] - 122 * math.cos(math.radians(20)), hinge[1] - 122 * math.sin(math.radians(20))
    b.line(*hinge, *tip, INK, 15)
    end = tip[0] - 34 * math.cos(math.radians(-4)), tip[1] + 5
    b.line(*tip, *end, GREEN, 11)
    b.line(hinge[0], hinge[1] - 30, hinge[0], hinge[1] + 30, INK, 7)
    b.circle(*hinge, 9, DARK, INK, 3)
    b.poly([(stick[0] - 12, stick[1] - 34), (500, 452), (hinge[0], hinge[1] + 30)], stroke=MUTED, width=3.5, closed=False)
    b.poly([(stick[0] + 12, stick[1] + 32), (500, 486), (hinge[0], hinge[1] - 30)], stroke=AMBER, width=9, closed=False)
    b.arrow(560, 497, 640, 513, AMBER, 9, size=36)
    b.circle(500, 469, 19, '#0f2036', INK, 5)
    b.line(stick[0] + 12, stick[1] + 32, stick[0] - 36, stick[1] - 104, INK, 13)
    b.circle(stick[0] - 38, stick[1] - 110, 16, RED)
    b.circle(*stick, 9, DARK, INK, 3)
    b.arrow(stick[0] - 64, stick[1] - 112, stick[0] - 150, stick[1] - 112, RED, 9, size=32)
    b.text(stick[0] - 160, stick[1] - 112, t('tirer', 'pull'), 34, RED, 'end', 700)
    b.text(612, 560, t('câble qui tire', 'pulling cable'), 32, AMBER, weight=700)
    b.callout(470, 254, t('câble de retour', 'return cable'), (462, 446), MUTED, 30)
    b.callout(470, 610, t('poulie', 'pulley'), (496, 488), INK, 30)
    b.text(40, 262, t('compensateur (tab)', 'trim tab'), 30, GREEN, 'start', 700)
    b.line(112, 284, end[0] + 8, end[1] - 10, GREEN, 3)
    b.text(196, 214, t('profondeur levée', 'elevator up'), 30, INK, 'start', 700)
    b.line(230, 234, hinge[0] - 60, hinge[1] - 32, INK, 2.5)
    b.arrow(176, 420, 176, 540, BLUE, 17, size=50)
    b.lines(176, 588, t(('la queue', 'descend'), ('tail', 'goes down')), 32, '#8fc0ff', weight=700)
    b.curve([(1070, 400), (1112, 340), (1100, 270), (1050, 226)], GREEN, 10, 38)
    b.text(990, 184, t('le nez monte', 'nose goes up'), 34, GREEN, weight=700)


@diagram('PPL_AC_013')
def ppl_ac_013(b, t):
    """Same pressure on both pistons; five times the area gives five times the force."""
    y, fluid = 372, '#e0485a'
    b.rect(250, y - 26, 200, 52, 'none', INK, 5)
    b.rect(330, y - 21, 118, 42, fluid)
    b.rect(450, y - 9, 322, 18, fluid)
    b.rect(300, y - 21, 30, 42, METAL)
    b.rect(770, y - 110, 130, 220, 'none', INK, 5)
    b.rect(773, y - 105, 78, 210, fluid)
    b.rect(851, y - 105, 34, 210, METAL)
    b.rect(912, y - 105, 24, 210, ORANGE)
    b.rect(946, y - 165, 34, 330, '#c9d8e8', INK, 3)
    b.rect(990, y - 105, 24, 210, ORANGE)
    b.line(300, y, 236, y, METAL, 11)
    b.line(214, y - 90, 214, y + 60, INK, 13)
    b.line(214, y - 90, 184, y - 120, INK, 8)
    b.arrow(60, y, 196, y, CYAN, 7, size=28)
    b.text(116, y - 40, '100 N', 38, CYAN, weight=700)
    b.arrow(1024, y, 1164, y, AMBER, 35, size=72)
    b.text(1096, y - 66, '500 N', 38, AMBER, weight=700)
    b.lines(350, y - 92, t(('maître-cylindre', '2 cm²'), ('master cylinder', '2 cm²')), 32, INK, weight=700)
    b.text(835, y - 178, t('étrier', 'caliper'), 32, INK, weight=700)
    b.text(835, y - 140, '10 cm²', 32, INK, weight=700)
    b.text(963, y + 194, t('disque', 'disc'), 30, INK, weight=700)
    b.lines(610, y - 72, t(('même pression', 'partout : 5 bar'), ('same pressure', 'everywhere: 5 bar')), 34, '#ff8f9c', weight=700)
    b.measure(300, y + 62, 390, y + 62, '', MUTED)
    b.text(345, y + 98, '15 mm', 32, INK, weight=700)
    b.measure(859, y + 132, 877, y + 132, '', MUTED)
    b.text(868, y + 160, '3 mm', 32, INK, weight=700)
    b.text(600, 654, t('force × 5, course ÷ 5', 'force × 5, travel ÷ 5'), 46, INK, weight=700)


@diagram('PPL_AC_003')
def ppl_ac_003(b, t):
    """One pipe from two tanks, and the three places where the flow can stop."""
    x = 420
    b.poly([(230, 566), (230, 494), (x - 34, 494)], stroke=FUEL, width=12, closed=False)
    b.poly([(610, 566), (610, 494), (x + 34, 494)], stroke=GREY, width=12, closed=False)
    b.line(x, 460, x, 170, FUEL, 14)
    for left, level, name in ((100, .67, t('gauche', 'left')), (480, .1, t('droit', 'right'))):
        b.rect(left, 560 + 112 * (1 - level), 260, 112 * level, FUEL, radius=6)
        b.rect(left, 560, 260, 112, 'none', INK, 5, 12)
        b.text(left + 130, 590, name, 32, INK, weight=700)
    for x1, x2 in ((100, 56), (740, 784)):
        b.poly([(x1 + (24 if x1 == 100 else -24), 560), (x1 + (24 if x1 == 100 else -24), 536), (x2, 536), (x2, 604)], stroke=METAL, width=7, closed=False)
    b.circle(x, 494, 38, PANEL, INK, 5)
    b.arrow(x + 24, 494, x - 30, 494, AMBER, 8, size=26)
    b.text(x - 56, 440, t('sélecteur', 'selector'), 30, INK, 'end', 700)
    for y, name, colour in ((400, t('filtre', 'filter'), METAL), (316, t('pompe électrique', 'electric pump'), GREEN), (232, t('pompe du moteur', 'engine pump'), AMBER)):
        b.circle(x, y, 30, PANEL, colour, 6)
        b.text(x - 56, y, name, 30, colour if colour != METAL else INK, 'end', 700)
    b.path(f'M{x} 218L{x + 13} 242H{x - 13}Z', AMBER)
    b.path(f'M{x} 302L{x + 13} 326H{x - 13}Z', GREEN)
    b.line(x - 18, 400, x + 18, 400, METAL, 4, '4 6')
    b.rect(x - 110, 132, 220, 56, '#33506f', INK, 3, 10)
    b.text(x, 160, t('moteur', 'engine'), 32, INK, weight=700)
    for number, y, px, py, head, body in ((3, 232, x, 232, t('pompe en panne', 'pump failed'), t('la pompe électrique prend le relais', 'the electric pump takes over')),
                                          (2, 392, 640, 640, t('réservoir vide', 'tank empty'), t('la pompe aspire de l’air', 'the pump sucks air')),
                                          (1, 536, 784, 560, t('mise à l’air bouchée', 'vent blocked'), t('dépression : le débit s’arrête', 'suction: the flow stops'))):
        if number != 3:
            b.marker(px, py, str(number), RED, r=22)
        else:
            b.marker(x + 52, y, '3', RED, r=22)
        b.marker(842, y, str(number), RED, r=22)
        b.text(878, y, head, 31, RED, 'start', 700)
        b.wrap(842, y + 46, body, 320, 28)


@diagram('PPL_AC_009')
def ppl_ac_009(b, t):
    """The battery wire carries current one way or the other: the ammeter shows which."""
    for y, title, volts, failed in ((236, t('en marche', 'running'), '14 V', False), (524, t('alternateur en panne', 'alternator failed'), '12 V', True)):
        b.rect(30, y - 100, 1140, 264, PANEL, '#35506f', 2, 16)
        b.text(56, y - 68, title, 34, RED if failed else GREEN, 'start', 700)
        b.rect(400, y - 13, 360, 26, AMBER, radius=5)
        b.text(560, y - 44, t('barre bus', 'bus bar') + f' : {volts}'.replace(' :', t(' :', ':')), 32, AMBER, weight=700)
        for x, name in ((440, 'Radio'), (580, t('phare', 'light')), (720, 'Pitot')):
            b.arrow(x, y + 14, x, y + 88, CYAN if not failed else ORANGE, 6, size=24)
            b.text(x, y + 118, name, 30, INK, weight=600)
        b.circle(190, y + 24, 58, '#33506f' if not failed else '#2a3440', INK if not failed else GREY, 5)
        b.text(190, y + 24, 'ALT', 36, INK if not failed else GREY, weight=700)
        b.text(190, y + 118, t('alternateur', 'alternator'), 30, INK if not failed else GREY, weight=600)
        b.rect(960, y - 14, 170, 80, '#33506f', INK, 5, 8)
        b.text(1045, y + 26, '−     +', 38, INK, weight=700)
        b.text(1045, y + 118, t('batterie', 'battery'), 30, INK, weight=600)
        dial = (858, y + 60)
        if failed:
            for side in (-1, 1):
                b.line(150, y + 24 - side * 40, 230, y + 24 + side * 40, RED, 9)
            b.arrow(956, y, 768, y, ORANGE, 15, size=42)
        else:
            b.arrow(256, y, 394, y, CYAN, 15, size=42)
            b.arrow(766, y, 954, y, CYAN, 6, size=24)
        b.circle(*dial, 46, '#0e1c31', INK, 4)
        dx, dy = polar(38, -52 if failed else 20)
        b.line(*dial, dial[0] + dx, dial[1] + dy, RED if failed else GREEN, 7)
        b.text(dial[0] - 62, dial[1] - 6, '−', 36, INK, weight=700)
        b.text(dial[0] + 64, dial[1] - 6, '+', 34, INK, weight=700)
        b.text(dial[0], dial[1] + 22, '0', 24, MUTED)


@diagram('PPL_AC_002')
def ppl_ac_002(b, t):
    """The four strokes: which valve is open, where the piston goes, two crank turns in all."""
    crank, rod, head, axis = 52, 150, 330, 590
    strokes = ((t('Admission', 'Intake'), t('admission ouverte', 'intake valve open'), CYAN, 85, -1),
               (t('Compression', 'Compression'), t('soupapes fermées', 'valves closed'), AMBER, 300, 0),
               (t('Détente', 'Power'), t('soupapes fermées', 'valves closed'), RED, 62, 0),
               (t('Échappement', 'Exhaust'), t('échappement ouvert', 'exhaust valve open'), PURPLE, 275, 1))
    for i, (name, state, colour, angle, opened) in enumerate(strokes):
        x = 178 + 282 * i
        b.text(x, 160, name, 37, colour, weight=700)
        b.text(x, 200, state, 27, INK)
        dx, dy = polar(crank, angle)
        pin = axis + dy - math.sqrt(rod ** 2 - dx ** 2)
        b.rect(x - 80, head, 160, pin - 28 - head, colour, opacity=.55)
        for side in (-1, 1):
            seat, lift = x + side * 42, 24 if side == opened else 0
            duct = [(seat + side * 25, head), (seat + side * 25, head - 24), (x + side * 112, head - 24), (x + side * 112, head - 66), (seat - side * 25, head - 66), (seat - side * 25, head)]
            b.poly(duct, colour if lift else '#0f1c30', opacity=.55 if lift else 1)
            b.poly(duct[:3], stroke=METAL, width=7, closed=False)
            b.poly(duct[3:], stroke=METAL, width=7, closed=False)
            b.line(seat, head - 90 + lift, seat, head + lift, INK, 7)
            b.poly([(seat - 25, head + 6 + lift), (seat + 25, head + 6 + lift), (seat + 7, head - 10 + lift), (seat - 7, head - 10 + lift)], INK)
            if lift:
                b.arrow(*((x - 146, head - 45, x - 64, head - 45) if side < 0 else (x + 64, head - 45, x + 146, head - 45)), INK, 9, size=28)
            b.line(x + side * 86, head, x + side * 86, 530, METAL, 12)
        b.circle(x, axis, crank + 14, '#22364f', METAL, 4)
        b.line(x, axis, x + dx, axis + dy, METAL, 22)
        b.line(x, pin, x + dx, axis + dy, INK, 14)
        b.rect(x - 78, pin - 28, 156, 58, METAL, INK, 3, 8)
        for px, py in ((x, pin), (x + dx, axis + dy)):
            b.circle(px, py, 8, DARK)
        ends = (396, 512) if angle < 180 else (512, 396)
        b.arrow(x + 122, ends[0], x + 122, ends[1], colour, 13, size=38)
    for x, turn in ((319, t('1er tour de vilebrequin', '1st crankshaft turn')), (883, t('2e tour', '2nd turn'))):
        b.line(x - 220, 672, x + 220, 672, MUTED, 4)
        b.text(x, 696, turn, 28, MUTED, weight=600)


@diagram('PPL_AC_010')
def ppl_ac_010(b, t):
    """Air speeds up, fuel evaporates, and the frost settles on the throttle valve."""
    x = 560
    wall = [(-92, 690), (-92, 560), (-80, 500), (-42, 440), (-42, 410), (-80, 350), (-92, 300), (-92, 140)]
    b.poly([(x + dx, y) for dx, y in wall] + [(x - dx, y) for dx, y in wall[::-1]], '#16324f')
    for side in (1, -1):
        b.curve([(x + side * dx, y) for dx, y in wall], METAL, 13)
    b.rect(190, 370, 200, 170, '#0f2036', METAL, 9, 10)
    b.rect(198, 440, 184, 92, FUEL, radius=4)
    b.rect(232, 414, 116, 44, '#e6c07a', DARK, 2, 16)
    b.poly([(390, 508), (430, 508), (430, 426), (x - 8, 426)], stroke=METAL, width=13, closed=False)
    b.poly([(390, 508), (430, 508), (430, 426), (x - 10, 426)], stroke=FUEL, width=6, closed=False)
    for dx, dy in ((14, -8), (22, -32), (4, -44), (30, -58), (-12, -66), (12, -86)):
        b.circle(x + dx, 420 + dy, 5, '#8fc0ff')
    b.line(x - 82, 268, x + 82, 236, INK, 13)
    b.circle(x, 252, 10, DARK, INK, 4)
    for px, py, size in ((x - 62, 288, 17), (x - 26, 280, 13), (x + 28, 272, 15), (x + 66, 262, 17), (x - 78, 322, 13), (x + 78, 304, 14), (x + 80, 212, 12), (x - 78, 240, 12)):
        for angle in (0, 60, 120):
            dx, dy = polar(size, angle)
            b.line(px - dx, py - dy, px + dx, py + dy, INK, 4)
    b.arrow(x, 680, x, 580, ORANGE, 15, size=44)
    b.text(x + 124, 640, t('air humide +15 °C', 'humid air +15 °C'), 34, ORANGE, 'start', 700)
    b.arrow(x, 222, x, 142, CYAN, 15, size=44)
    b.text(x + 124, 170, '−8 °C', 44, CYAN, 'start', 700)
    b.callout(x + 330, 262, t('papillon : la glace s’y dépose', 'throttle valve: ice builds here'), (x + 92, 262), INK, 32)
    b.callout(x + 320, 426, t('venturi : l’air accélère', 'venturi: air speeds up'), (x + 52, 426), INK, 32)
    b.callout(x + 330, 506, t('l’essence s’évapore : froid', 'fuel evaporates: cooling'), (x + 34, 388), '#8fc0ff', 32)
    b.text(290, 330, t('cuve et flotteur', 'float chamber'), 32, INK, weight=700)
    b.callout(300, 610, t('gicleur', 'nozzle'), (430, 470), INK, 32)


@diagram('PPL_AC_011')
def ppl_ac_011(b, t):
    """Two independent circuits; the switch grounds a magneto to silence it."""
    x = 600
    b.rect(x - 76, 140, 152, 300, '#33506f', INK, 4, 12)
    b.arrow(x, 196, x, 152, MUTED, 5, size=22)
    b.text(x, 218, t('avant', 'front'), 26, MUTED)
    cylinders = ((1, 1, 196), (2, -1, 196), (3, 1, 350), (4, -1, 350))
    left, right = (190, 560), (1010, 560)
    for (mx, my), colour, offset, side in ((left, '#69a5ff', -30, -1), (right, ORANGE, 30, 1)):
        for number, wing, y in cylinders:
            plug = x + wing * 250, y + offset
            if wing == side:
                rail = x + side * (330 + (20 if y > 300 else 0))
                points = [(rail, my - 50), (rail, plug[1]), plug]
            else:
                low = 466 + (16 if side == 1 else 0) + (32 if y > 300 else 0)
                rail = x + wing * (290 + (18 if y > 300 else 0) + (6 if side == 1 else 0))
                points = [(mx - side * 60, my - 50), (mx - side * 60, low), (rail, low), (rail, plug[1]), plug]
            b.poly(points, stroke=colour, width=5, closed=False)
    for number, wing, y in cylinders:
        b.rect(x + (76 if wing == 1 else -226), y - 56, 150, 112, METAL, INK, 3, 8)
        b.text(x + wing * 150, y, str(number), 48, DARK, weight=700)
        for colour, offset in (('#69a5ff', -30), (ORANGE, 30)):
            b.line(x + wing * 226, y + offset, x + wing * 250, y + offset, INK, 9)
            b.circle(x + wing * 254, y + offset, 11, colour, INK, 3)
    for (mx, my), colour, name in ((left, '#69a5ff', t('magnéto gauche', 'left magneto')), (right, ORANGE, t('magnéto droite', 'right magneto'))):
        b.rect(mx - 130, my - 50, 260, 76, '#132641', colour, 5, 10)
        b.text(mx, my - 12, name, 31, colour, weight=700)
    b.circle(x, 588, 40, PANEL, INK, 5)
    b.line(x, 588, x, 556, AMBER, 9)
    b.text(x, 588 + 62, t('sélecteur', 'switch'), 28, INK, weight=700)
    for mx in (left[0] + 130, right[0] - 130):
        b.line(mx, 574, x + (-42 if mx < x else 42), 574, MUTED, 5)
    b.line(x + 28, 616, x + 100, 650, MUTED, 5)
    for i, half in enumerate((24, 15, 6)):
        b.line(x + 112 - half, 652 + i * 10, x + 112 + half, 652 + i * 10, MUTED, 5)
    b.text(x + 150, 664, t('masse', 'ground'), 28, MUTED, 'start', 700)
    b.text(230, 650, t('fil de masse coupé :', 'ground wire broken:'), 30, RED, weight=700)
    b.text(230, 688, t('magnéto toujours active', 'magneto always live'), 30, RED, weight=700)


@diagram('PPL_AC_012')
def ppl_ac_012(b, t):
    """Mixture, propeller, throttle on the way up; throttle, propeller, mixture on the way down."""
    b.rect(130, 500, 940, 70, '#33506f', INK, 3, 14)
    names = ((280, '#0c1420', t('gaz', 'throttle'), t(('pression', 'd’admission'), ('manifold', 'pressure')), '3', '1'), (600, '#4a8ff0', t('hélice', 'propeller'), t(('régime',), ('rpm',)), '2', '2'), (920, RED, t('mélange', 'mixture'), t(('température', 'EGT'), ('EGT',)), '1', '3'))
    b.arrow(1100, 164, 110, 164, GREEN, 17, size=50)
    b.arrow(100, 618, 1090, 618, ORANGE, 17, size=50)
    for x, knob, name, gauge, up, down in names:
        b.line(x, 520, x, 404, METAL, 17)
        b.circle(x, 392, 40, knob, INK, 5)
        b.text(x, 536, name, 36, INK, weight=700)
        b.circle(x, 292, 46, '#0e1c31', INK, 4)
        dx, dy = polar(36, 40)
        b.line(x, 292, x + dx, 292 + dy, AMBER, 6)
        b.lines(x + 60, 292, gauge, 27, MUTED, 'start')
        b.marker(x, 164, up, GREEN, r=32)
        b.marker(x, 618, down, ORANGE, r=32)
    b.text(440, 214, t('augmenter la puissance', 'increase power'), 34, GREEN, weight=700)
    b.text(600, 676, t('réduire la puissance', 'reduce power'), 34, ORANGE, weight=700)
