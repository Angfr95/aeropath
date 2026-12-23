"""Flight mechanics: propeller blade angles, propeller effects, climb and descent forces, coordinated turn, one engine stopped."""
import math

from . import diagram
from .aero_performance import METAL, STEEL
from .board import AMBER, BLUE, CYAN, DARK, GREEN, INK, MUTED, ORANGE, PURPLE, RED, polar


def dashed_arrow(b, x1, y1, x2, y2, color):
    """Component of a force: same arrowhead as a force, dashed shaft."""
    angle = math.atan2(y2 - y1, x2 - x1)
    b.line(x1, y1, x2 - 18 * math.cos(angle), y2 - 18 * math.sin(angle), color, 7, '13 7', 'butt')
    b.poly([(x2, y2)] + [(x2 - 26 * math.cos(angle + side), y2 - 26 * math.sin(angle + side)) for side in (.42, -.42)], color)


def inclinometer(b, x, y, half, shift):
    """Curved tube seen by the pilot; shift is the distance from the middle to the ball, in ball diameters, positive to the right."""
    ball, bend = 21, 560
    at = lambda along: (x + along, y - along * along / (2 * bend))
    tube = [at(half * i / 10) for i in range(-10, 11)]
    b.curve(tube, METAL, 2 * ball + 14)
    b.curve(tube, DARK, 2 * ball + 6)
    b.circle(*at(shift * 2 * ball), ball, INK)
    for side in (-1, 1):
        px, py = at(side * (ball + 5))
        b.line(px, py - ball - 3, px, py + ball + 3, AMBER, 5, cap='butt')


@diagram('ATPL_081_120')
def pro_081_120(b, t):
    """The air received by the blade forms a triangle in front of the leading edge: advance angle, then angle of attack, make the blade angle."""
    x, y, advance, attack, chord, wind, reach = 375, 468, 20, 13, 395, 450, 600
    pitch = advance + attack
    at = lambda distance, angle: (x + distance * math.cos(math.radians(angle)), y - distance * math.sin(math.radians(angle)))
    arc = lambda radius, start, end: [at(radius, start + (end - start) * i / 8) for i in range(9)]

    b.line(30, y, 1030, y, MUTED, 4, '14 10')
    # The section of the board has its nose to the left: it is mirrored to move to the right.
    with b.group(f'translate({x} {y}) rotate({-pitch}) scale(-1 1)'):
        b.aerofoil(chord / 4, 0, chord, 0, STEEL, .05, .15)
    b.line(*at(-chord, pitch), *at(reach + 30, pitch), INK, 4, '14 10')

    start = at(wind, advance)
    for radius, low, high, color, width in ((185, 0, advance, PURPLE, 9), (185, advance, pitch, CYAN, 9), (reach, 0, pitch, AMBER, 11)):
        b.curve(arc(radius, low, high), color, width)
    b.arrow(start[0], y, x + 4, y, BLUE, 12, size=36)
    b.arrow(*start, start[0], y - 2, GREEN, 12, size=36)
    b.arrow(*start, x + 3, y - 2, ORANGE, 14, size=42)

    b.text(30, y - 34, t('Plan de rotation', 'Plane of rotation'), 32, MUTED, 'start', 700)
    b.callout(420, 640, t('Corde', 'Chord line'), at(-230, pitch), INK, 32, 'start', 700)
    b.text(612, y + 42, t('Vitesse de rotation', 'Rotational velocity'), 32, BLUE, weight=700)
    b.lines(start[0] + 20, 390, t(('Vitesse', 'propre'), ('True', 'airspeed')), 32, GREEN, 'start', 700)
    b.text(start[0] + 10, start[1] - 27, t('Vent relatif', 'Relative airflow'), 32, ORANGE, weight=700)
    b.text(x + 196, y - 31, t('Angle d’avance', 'Advance angle'), 28, PURPLE, 'start', 700)
    b.callout(360, 260, t('Angle d’attaque α', 'Angle of attack α'), at(185, advance + attack / 2), CYAN, 34, weight=700)
    b.text(at(reach, 24)[0] + 24, at(reach, 24)[1], t('Calage', 'Blade angle'), 36, AMBER, 'start', 700)


@diagram('ATPL_081_121')
def pro_081_121(b, t):
    """Single-engine aeroplane in space, from behind, above and slightly left: blade, slipstream and left wheel all turn the nose to the left."""
    cx, cy, size = 590, 452, 335
    view, aside = math.radians(40), math.radians(8)
    disc, blade, tube = .8, .44, .25

    def see(ahead, right, up):
        """Canvas position of a point of the aeroplane, in half-spans from the wing."""
        far = ahead * math.cos(aside) - right * math.sin(aside)
        return cx + size * (right * math.cos(aside) + ahead * math.sin(aside)), cy - size * (far * math.sin(view) + up * math.cos(view))

    def plate(points, fill=STEEL):
        b.poly([see(*p) for p in points], fill, INK, 2.5)

    def round_the_axis(ahead, radius, angle):
        """Point at an angle counted clockwise from the top, as the pilot sees it."""
        right, down = polar(radius, angle)
        return ahead, right, -down

    # The last turn ends just left of the top, where the air moves to the right: into the left side of the fin.
    slipstream = [round_the_axis(disc - .05 - 1.62 * i / 100, tube, 90 + 625 * i / 100) for i in range(101)]

    def wind(above):
        """The parts of the spiral that pass above the fuselage, or those that pass below it."""
        start = 0
        for i in range(1, 101):
            if i == 100 or (slipstream[i + 1][2] > 0) != (slipstream[start + 1][2] > 0):
                if (slipstream[start + 1][2] > 0) == above:
                    b.curve([see(*p) for p in slipstream[start:i + 1]], BLUE, 9, 34 if i == 100 else 0)
                start = i

    circle = [see(*round_the_axis(disc, blade, a)) for a in range(0, 361, 10)]
    b.poly(circle, '#1b3350', MUTED, 3)
    b.poly(circle[:19], ORANGE, opacity=.55)
    b.line(*see(*round_the_axis(disc, blade, 100)), *see(*round_the_axis(disc, blade, 280)), INK, 11)
    for side, pull in ((-1, .27), (1, .56)):
        b.arrow(*see(disc, side * .3, 0), *see(disc + pull, side * .3, 0), GREEN, 15, size=38)
    b.curve([see(*round_the_axis(disc, blade + .08, a)) for a in range(84, 155, 7)], ORANGE, 9, 32)

    for side, load in ((-1, 112), (1, 52)):
        wheel = see(-.1, side * .5, -.32)
        b.line(*see(-.05, side * .47, -.08), *wheel, INK, 7)
        b.rect(wheel[0] - 12, wheel[1] - 22, 24, 44, DARK, INK, 3, 9)
        b.arrow(wheel[0], wheel[1] + 26, wheel[0], wheel[1] + 26 + load, AMBER, 16, size=38)
    wind(False)
    plate([(.16, -.98, .02), (.2, 0, -.05), (.16, .98, .02), (-.1, .98, .02), (-.2, 0, -.05), (-.1, -.98, .02)])
    for grow, color in ((3, INK), (0, STEEL)):
        for i in range(90):
            radius = .105 * min(1, (i + 1) / 10) ** .5 * min(1, (100 - i) / 60) ** .8
            b.circle(*see(disc + .06 - .02 * i, 0, .02), size * radius + grow, color)
    plate([(.2, -.06, .1), (.2, .06, .1), (.02, .075, .1), (.02, -.075, .1)], '#2b4a6b')
    plate([(-.74, -.26, .03), (-.7, 0, .03), (-.74, .26, .03), (-.9, .26, .03), (-.92, 0, .03), (-.9, -.26, .03)])
    plate([(-.6, 0, .08), (-.84, 0, .5), (-1.02, 0, .5), (-.98, 0, .04)], CYAN)
    wind(True)
    b.curve([see(1.36 * math.cos(math.radians(a)), 1.36 * math.sin(math.radians(a)), 0) for a in range(-10, -60, -7)], INK, 15, 50)

    b.text(36, 196, t('Nez à gauche', 'Nose left'), 38, INK, 'start', 700)
    b.text(806, 160, t('Traction plus forte', 'Stronger thrust'), 32, GREEN, 'start', 700)
    b.callout(970, 238, t('Pale descendante', 'Descending blade'), see(disc, .4, -.02), ORANGE, 32, weight=700)
    b.text(846, 326, t('Sens horaire', 'Clockwise'), 32, ORANGE, 'start', 700)
    b.callout(180, 338, t('Souffle en spirale', 'Spiral slipstream'), see(*slipstream[34]), BLUE, 32, weight=700)
    b.callout(700, 676, t('Dérive', 'Fin'), see(-.9, 0, .3), CYAN, 32, 'start', 700)
    b.lines(270, 610, t(('Roue', 'plus chargée'), ('More heavily', 'loaded wheel')), 32, AMBER, weight=700)


@diagram('ATPL_081_122')
def pro_081_122(b, t):
    """One scale and the same drag everywhere: thrust pays for the climb, weight pulls in the descent, weight alone balances drag in the glide."""
    weight, drag, level = 218, 82, 398

    def vignette(x, name, slope, formula):
        a = math.radians(slope)
        path = lambda along, up=0: (x + along * math.cos(a) - up * math.sin(a), level - along * math.sin(a) - up * math.cos(a))
        lift, thrust = weight * math.cos(a), drag + weight * math.sin(a)
        b.line(*path(-165), *path(150), MUTED, 4, '3 11')
        b.line(x, level, x + 150, level, INK, 2.5)
        b.curve([(x + dx, level + dy) for dx, dy in (polar(142, 90 - slope * i / 6) for i in range(7))], PURPLE, 6)
        b.text(x + 170 * math.cos(a / 2), level - 170 * math.sin(a / 2), 'γ', 34, PURPLE, weight=700)
        b.side_aeroplane(x, level, .72, slope, '#8fa3b8', gear=False)
        b.arrow(x, level, *path(0, lift), CYAN, 12, size=34)
        dashed_arrow(b, x, level, *path(0, -lift), '#ffe3ae')
        dashed_arrow(b, *path(0, -lift), x, level + weight, ORANGE)
        b.arrow(x, level, x, level + weight, AMBER, 12, size=34)
        b.arrow(x, level, *path(-drag), RED, 12, size=30)
        if thrust > 1:
            b.arrow(x, level, *path(thrust), GREEN, 12, size=30)
        b.circle(x, level, 11, INK, DARK, 3)
        b.text(x, 160, name, 38, INK, weight=700)
        for shift, word, color in formula:
            b.text(x + shift, 676, word, 38, color, weight=700)

    glide = -math.degrees(math.asin(drag / weight))
    for x in (405, 795):
        b.line(x, 150, x, 690, MUTED, 3, '4 10')
    vignette(210, t('Montée', 'Climb'), 13, ((-126, 'T', GREEN), (-88, '=', INK), (-48, 'D', RED), (-8, '+', INK), (84, 'W sin γ', ORANGE)))
    vignette(600, t('Descente', 'Descent'), -9, ((-126, 'T', GREEN), (-88, '=', INK), (-48, 'D', RED), (-8, '−', INK), (84, 'W sin γ', ORANGE)))
    vignette(990, t('Plané', 'Glide'), glide, ((-98, 'D', RED), (-56, '=', INK), (38, 'W sin γ', ORANGE)))

    b.text(192, 208, t('Portance L', 'Lift L'), 32, CYAN, 'start', 700)
    b.text(300, 332, t('Traction T', 'Thrust T'), 32, GREEN, weight=700)
    b.text(36, 462, t('Traînée D', 'Drag D'), 32, RED, 'start', 700)
    b.text(188, 540, t('Poids W', 'Weight W'), 32, AMBER, 'end', 700)
    for x, y, letter, color in ((658, 208, 'L', CYAN), (656, 358, 'T', GREEN), (530, 424, 'D', RED), (636, 540, 'W', AMBER),
                                (1088, 226, 'L', CYAN), (926, 412, 'D', RED), (1026, 540, 'W', AMBER)):
        b.text(x, y, letter, 34, color, weight=700)


@diagram('ATPL_081_123')
def pro_081_123(b, t):
    """Right turn drawn to scale: the vertical part of the lift is as long as the weight, the horizontal part points to the inside."""
    x, y, bank, weight = 340, 424, 32, 218
    side = weight * math.tan(math.radians(bank))
    with b.group(f'translate({x} {y}) scale(1.6)'):
        b.from_behind(0, 0, bank, 150)
    for start, end in (((x, y - weight), (x + side, y - weight)), ((x + side, y), (x + side, y - weight))):
        b.line(*start, *end, MUTED, 3, '3 9')
    dashed_arrow(b, x, y, x, y - weight, CYAN)
    dashed_arrow(b, x, y, x + side, y, ORANGE)
    b.arrow(x, y, x + side, y - weight, CYAN, 14, size=40)
    b.arrow(x, y, x, y + weight, AMBER, 14, size=40)
    b.curve([(x + dx, y + dy) for dx, dy in (polar(132, bank * i / 6) for i in range(7))], PURPLE, 6)
    b.circle(x, y, 12, INK, DARK, 3)
    dx, dy = polar(160, bank * .47)
    b.text(x + dx, y + dy, 'φ', 38, PURPLE, weight=700)

    b.text(x + side + 24, y - weight + 6, t('Portance L', 'Lift L'), 36, CYAN, 'start', 700)
    b.text(x - 24, y - weight + 22, 'L cos φ = W', 34, CYAN, 'end', 700)
    b.text(x - 26, y + weight - 30, t('Poids W', 'Weight W'), 36, AMBER, 'end', 700)
    b.lines(x + side + 20, y - 24, t(('Force', 'centripète'), ('Centripetal', 'force')), 34, ORANGE, 'start', 700)

    b.line(730, 150, 730, 690, MUTED, 3, '4 10')
    b.text(950, 164, t('Virage à droite', 'Right turn'), 38, INK, weight=700)
    for level, shift, name in ((262, 0, t('Coordonné', 'Coordinated')), (430, 1.7, t('Glissade : bille dedans', 'Slip: ball inside')), (598, -1.7, t('Dérapage : bille dehors', 'Skid: ball outside'))):
        inclinometer(b, 950, level, 140, shift)
        b.text(950, level + 66, name, 32, INK, weight=700)


@diagram('ATPL_081_124')
def pro_081_124(b, t):
    """Thrust times its arm equals the fin force times its arm; the same side force to the left comes from the fuselage, then from the lift."""
    engine, tail, thrust, bank = 95, 205, 156, 15
    fin = thrust * engine / tail
    y, prop, rear = 440, 352, 512

    def forces(x, name, wind, banked):
        b.text(x + 115, 156, name, 34, INK, weight=700)
        b.poly([(x - 150, y - 32), (x, y - 50), (x + 150, y - 32), (x + 150, y + 6), (x, y + 32), (x - 150, y + 6)], STEEL, INK, 2.5)
        b.poly([(x - 58, y + 188), (x + 58, y + 188), (x + 52, y + 216), (x - 52, y + 216)], STEEL, INK, 2.5)
        b.path(f'M{x} {y - 132}C{x - 17} {y - 128} {x - 20} {y - 80} {x - 20} {y}C{x - 19} {y + 90} {x - 9} {y + 170} {x - 3} {y + 226}H{x + 3}C{x + 9} {y + 170} {x + 19} {y + 90} {x + 20} {y}C{x + 20} {y - 80} {x + 17} {y - 128} {x} {y - 132}Z', STEEL, INK, 2.5)
        for side, fill in ((-1, STEEL), (1, '#3b4552')):
            hub = x + side * engine
            b.path(f'M{hub - 15} {y - 6}V{prop + 22}Q{hub} {prop - 8} {hub + 15} {prop + 22}V{y - 6}Z', fill, INK if side < 0 else MUTED, 2.5)
        b.line(x - engine - 38, prop + 4, x - engine + 38, prop + 4, INK, 6)
        b.line(x + engine, prop - 14, x + engine, prop + 22, MUTED, 6)
        for side in (-1, 1):
            b.line(x + engine - 17 * side, prop + 32, x + engine + 17 * side, prop + 66, RED, 6)
        b.arrow(x - engine, prop, x - engine, prop - thrust, GREEN, 14, size=38)
        b.arrow(x, y + tail, x + fin, y + tail, PURPLE, 14, size=34)
        b.poly([(x - 5, y + 186), (x, y + 178), (x + 5, y + 186), (x + 4, y + 222), (x - 4, y + 222)], INK, DARK, 1.5)
        b.line(x, y + 222, x - 16, y + 250, INK, 8)
        for shift in (-34, 0, 34):
            (x1, y1), (x2, y2) = polar(118, wind), polar(12, wind)
            cx, cy = x + shift + (76 if wind else 0), y - 146
            b.arrow(cx + x1, cy + y1, cx + x2, cy + y2, BLUE, 6, size=24)

        px, tall = x + 290, fin / math.tan(math.radians(bank))
        with b.group(f'translate({px} {rear}) scale(1.15)'):
            with b.group(f'rotate({-bank if banked else 0})'):
                for side in (-1, 1):
                    b.circle(side * 40, 8, 13, STEEL if side < 0 else '#3b4552', INK, 2)
            b.from_behind(0, 0, -bank if banked else 0, 92)
        if banked:
            b.line(px, rear, px, rear - tall, MUTED, 3, '3 9')
            b.arrow(px, rear, px - fin, rear - tall, CYAN, 12, size=34)
            dashed_arrow(b, px, rear - tall, px - fin, rear - tall, ORANGE)
        else:
            b.arrow(px, rear, px, rear - tall, CYAN, 12, size=34)
            b.arrow(x, y + 14, x - fin, y + 14, ORANGE, 14, size=34)
        inclinometer(b, px, 640, 82, -.5 if banked else 0)

    b.line(600, 150, 600, 690, MUTED, 3, '4 10')
    forces(185, t('Ailes horizontales', 'Wings level'), 16, False)
    forces(775, t('Inclinaison vers le moteur vif', 'Bank towards the live engine'), 0, True)

    b.lines(106, 268, t(('Moteur', 'vif'), ('Live', 'engine')), 30, GREEN, 'start', 700)
    b.lines(340, 220, t(('Vent', 'relatif'), ('Relative', 'wind')), 30, BLUE, 'start', 700)
    b.line(338, 338, 300, 372, INK, 2.5)
    b.lines(342, 330, t(('Moteur', 'arrêté'), ('Stopped', 'engine')), 30, INK, 'start', 700)
    b.lines(34, 548, t(('Force', 'sur le', 'fuselage'), ('Force', 'on the', 'fuselage')), 30, ORANGE, 'start', 700)
    b.lines(212, 566, t(('Force sur', 'la dérive'), ('Force on', 'the fin')), 30, PURPLE, 'start', 700)
    b.text(1020, 206, t('Composante latérale', 'Side component'), 30, ORANGE, weight=700)
    b.text(988, 304, t('Portance', 'Lift'), 30, CYAN, 'end', 700)
