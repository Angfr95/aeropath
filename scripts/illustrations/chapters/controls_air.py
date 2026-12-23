"""Controls and air: brakes, flight controls, air conditioning, pressurisation, ice, engine fire and oxygen."""
import math

from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, EDGE, GREEN, GREY, INK, ORANGE, PANEL, PURPLE, RED, polar

STEEL, PALE = '#9db2c8', '#dfe8f2'
SOFT_BLUE = '#8db9f7'
SMOKE = '#aab4bf'
RUBBER = '#2a3542'


def shut_valve(b, x, y, colour):
    """Valve on a vertical pipe; its bar lies across the pipe, as in the exam figures."""
    b.circle(x, y, 27, PANEL, colour, 6)
    b.line(x - 15, y, x + 15, y, colour, 9)


def turbofan(b, x, y, scale):
    """Engine cut along its axis, nose to the left: 400 × 256 at scale 1, core 100 high, compressor from -100 to -10."""
    with b.group(f'translate({x} {y}) scale({scale})'):
        b.poly([(-100, -50), (-10, -40), (50, -44), (112, -54), (165, -36), (165, 36), (112, 54), (50, 44), (-10, 40), (-100, 50)], '#0b1a2e', STEEL, 4)
        b.poly([(112, -24), (196, 0), (112, 24)], GREY)
        b.line(-140, 0, 112, 0, GREY, 10)
        for i in range(6):
            half = 42 - 1.6 * i
            b.line(-90 + 14 * i, -half, -90 + 14 * i, half, PALE, 5)
        for side in (-1, 1):
            b.rect(4, side * 25 - 9, 40, 18, ORANGE, radius=9)
            b.path(f'M-196 {112 * side}Q-200 {98 * side} -176 {95 * side}L70 {92 * side}L92 {98 * side}Q-20 {134 * side} -150 {128 * side}Q-190 {124 * side} -196 {112 * side}Z', STEEL, DARK, 2)
            b.poly([(-146, side * 14), (-134, side * 14), (-130, side * 90), (-148, side * 90)], PALE, DARK, 1.5)
        for i in range(3):
            b.line(66 + 16 * i, -36 - 3 * i, 66 + 16 * i, 36 + 3 * i, PALE, 6)
        b.path('M-134 -18Q-172 -14 -178 0Q-172 14 -134 18Z', GREY, DARK, 2)


@diagram('ATPL_021_106')
def pro_021_106(b, t):
    """Upper half of the wheel cut along its axle: orange discs reach the rim, blue ones reach the axle."""
    axle, tube, key, rim = 612, 566, 356, 326
    left, right, thick, first = 262, 716, 30, 356
    # Tyre: carcass round an empty chamber, three grooves on the tread
    b.path(f'M{left + 22} {rim - 14}C{left - 40} 250 {left - 30} 148 {left + 70} 144H{right - 70}C{right + 30} 148 {right + 40} 250 {right - 22} {rim - 14}Z', RUBBER, STEEL, 4)
    b.path(f'M{left + 62} {rim - 14}C{left + 10} 262 {left + 12} 186 {left + 84} 184H{right - 84}C{right - 12} 186 {right - 10} 262 {right - 62} {rim - 14}Z', '#0d1b2e', STEEL, 2)
    for x in (420, 489, 558):
        b.rect(x - 7, 141, 14, 20, '#0d1b2e')
    # Rim, its web and its hub: one part that turns on the axle
    b.poly([(left, 262), (left + 18, 262), (left + 24, rim - 16), (right - 24, rim - 16), (right - 18, 262), (right, 262), (right, rim + 8), (690, rim + 8), (690, 566), (712, 566), (712, axle - 14), (640, axle - 14), (640, 566), (660, 566), (660, rim + 8), (left, rim + 8)], ORANGE, DARK, 3)
    b.rect(first - 6, rim + 6, 7 * thick + 4, key - rim, ORANGE, DARK, 2)
    # Axle and the parts bolted to it
    b.rect(40, axle, 700, 78, BLUE, DARK, 3)
    b.rect(first - 34, tube, 7 * thick + 80, axle - tube + 3, BLUE, DARK, 3)
    b.poly([(176, axle + 2), (176, 392), (300, 392), (300, 440), (232, 440), (232, 520), (300, 520), (300, axle + 2)], BLUE, DARK, 3)
    b.rect(first + 7 * thick + 4, 386, 24, tube - 384, BLUE, DARK, 3)
    b.rect(658, axle - 15, 40, 16, PALE, DARK, 2)
    # Piston, pressure plate and wear pin move together
    b.rect(234, 442, 22, 76, RED)
    b.rect(254, 442, 70, 76, PALE, DARK, 2)
    b.arrow(262, 480, 318, 480, DARK, 10, size=26)
    b.line(120, 412, 330, 412, DARK, 14)
    b.line(120, 412, 330, 412, AMBER, 9)
    b.rect(324, 384, 26, 176, PALE, DARK, 2)
    # The stack: rotors keyed to the rim, stators keyed to the torque tube
    for i in range(7):
        x = first - 4 + i * thick
        if i % 2:
            b.rect(x, 386, thick, tube - 380, BLUE, DARK, 2.5)
        else:
            b.rect(x, rim + 14, thick, 540 - rim - 14, ORANGE, DARK, 2.5)
    b.text(489, 234, t('Pneu', 'Tyre'), 34, INK, weight=700)
    b.text(400, axle + 40, t('Essieu', 'Axle'), 34, DARK, weight=700)
    b.callout(148, 286, t('Jante', 'Rim'), (left + 9, 300), ORANGE, 32, weight=700)
    b.callout(120, 352, t('Tige témoin', 'Wear pin'), (140, 408), AMBER, 32, weight=700)
    b.callout(96, 548, 'Pistons', (268, 505), PALE, 32, weight=700)
    # The same parts seen along the axle; a quarter of the rotor is removed
    x, y = 972, 414
    b.circle(x, y, 148, RUBBER, STEEL, 4)
    b.circle(x, y, 108, '#0d1b2e', ORANGE, 12)
    for turn in range(0, 360, 45):
        (x1, y1), (x2, y2) = polar(30, turn), polar(56, turn)
        b.line(x + x1, y + y1, x + x2, y + y2, BLUE, 16, cap='butt')
    b.circle(x, y, 68, 'none', BLUE, 34)
    b.circle(x, y, 32, BLUE, DARK, 3)
    ring = [polar(93, a) for a in range(110, 361, 5)] + [polar(56, a) for a in range(360, 109, -5)]
    for turn in (135, 180, 225, 270, 315):
        (x1, y1), (x2, y2) = polar(88, turn), polar(105, turn)
        b.line(x + x1, y + y1, x + x2, y + y2, ORANGE, 20, cap='butt')
    b.poly([(x + dx, y + dy) for dx, dy in ring], ORANGE, DARK, 3)
    b.curve([(x + dx, y + dy) for dx, dy in (polar(174, a) for a in range(-62, 63, 8))], ORANGE, 10, 34)
    b.callout(900, 648, 'Rotors', (x - 40, y + 66), ORANGE, 34, weight=700)
    b.callout(1086, 648, 'Stators', (x + 74, y + 8), SOFT_BLUE, 34, weight=700)


@diagram('ATPL_021_107')
def pro_021_107(b, t):
    """Same stick, same deflection: only the origin of the force changes, and the last stick is linked to a valve."""
    line, floor, tilt = 420, 520, math.radians(10)
    names = (t(('Manuelle',), ('Manual',)), t(('Partiellement', 'assistée'), ('Partially', 'powered')), t(('Entièrement', 'assistée'), ('Fully', 'powered')))
    for left, name, pilot in zip((30, 420, 810), names, (100, 20, 0)):
        powered = pilot < 100
        b.rect(left, 130, 360, 566, PANEL, EDGE, 3, 18)
        b.lines(left + 180, 178, name, 33, INK, weight=700, gap=1.1)
        pulley, stick, hinge = left + 42, left + 100, left + 242
        # Closed loop of cable: the stick is fixed to the lower run, so pulling lifts the trailing edge
        end = hinge if pilot else left + 196
        for side in (-1, 1):
            b.line(pulley, line + side * 18, end, line + side * (32 if pilot else 18), CYAN, 6)
        b.circle(pulley, line, 18, GREY, CYAN, 5)
        b.circle(pulley, line, 5, INK)
        # Tail surface, trailing edge up 20 degrees
        with b.group(f'translate({hinge} {line}) rotate(-20)'):
            b.path('M0 -21L100 -3V3L0 21A21 21 0 0 1 0 -21Z', PALE, DARK, 2)
            if powered:
                b.poly([(-10, 10), (10, 10), (7, 122), (-7, 122)], PALE, DARK, 2)
            if pilot:
                b.circle(0, 0, 32, 'none', CYAN, 6)
        b.circle(hinge, line, 7, DARK, INK, 3)
        if powered:
            tip = hinge + 114 * math.sin(math.radians(20)), line + 114 * math.cos(math.radians(20))
            b.line(left + 240, tip[1], *tip, INK, 10)
            b.poly([(left + 136, 562), (left + 150, tip[1] - 12), (left + 164, 562)], GREY, DARK, 2)
            b.rect(left + 146, tip[1] - 19, 100, 38, ORANGE, DARK, 2, 5)
            b.circle(*tip, 7, DARK, INK, 3)
        b.line(left + 60, 562, left + 300, 562, GREY, 8)
        b.poly([(stick - 14, 562), (stick, floor), (stick + 14, 562)], GREY, DARK, 2)
        # Stick, pulled back 10 degrees about its pivot on the floor
        with b.group(f'translate({stick} {floor}) rotate(10)'):
            b.line(0, 0, 0, -238, INK, 12)
            b.rect(-13, -284, 26, 62, GREY, INK, 3, 10)
        b.circle(stick, floor, 11, DARK, INK, 4)
        b.circle(stick + (floor - line - 20) * math.tan(tilt), line + 20, 9, CYAN, DARK, 2)
        if not pilot:
            # The loop ends here: two pipes carry the order on to the actuator
            for x in (left + 172, left + 206):
                b.line(x, line + 26, x, tip[1] - 18, ORANGE, 7, cap='butt')
            b.rect(left + 158, line - 32, 62, 64, PURPLE, DARK, 3, 6)
            b.line(left + 322, 232, left + 322, 276, GREY, 10)
            b.poly([(left + 156 + 16 * i, 254 + (0 if i in (0, 1, 9, 10) else 14 * (-1) ** i)) for i in range(11)], stroke=AMBER, width=5, closed=False)
        # Force on the surface: the tail of the arrow is shared between the pilot and the actuator
        top, low, tail = 604, 668, left + 60
        shape = ((tail, top), (tail + 170, top), (tail + 170, top - 18), (tail + 250, 636), (tail + 170, low + 18), (tail + 170, low), (tail, low))
        with b.group(clip=b.clip(f'<polygon points="{" ".join(f"{x},{y}" for x, y in shape)}"/>')):
            b.rect(tail, top - 18, 250, 100, ORANGE)
            if pilot:
                b.rect(tail, top - 18, 250, 18 + 64 * pilot / 100 if powered else 100, CYAN)
        b.text(tail + 95, 636 if pilot != 20 else 644, t('Vérin', 'Actuator') if powered else t('Pilote', 'Pilot'), 34, DARK, weight=700)
    b.callout(268, 520, t('Câble', 'Cable'), (218, line + 28), CYAN, 32, weight=700)
    b.lines(1062, 306, t(('Ressort', 'de sensation'), ('Feel', 'spring')), 28, AMBER, weight=700, gap=1.1)
    b.text(966, 366, t('Distributeur', 'Control valve'), 28, PURPLE, 'start', 700)


@diagram('ATPL_021_108')
def pro_021_108(b, t):
    """Aeroplane from above, nose up: one drive in the middle, the same chain to the left and to the right."""
    axis, shaft, trailing = 600, 408, 448
    for side in (-1, 1):
        at = lambda out: axis + side * out
        b.poly([(at(60), 236), (at(548), 366), (at(560), trailing), (at(60), trailing)], '#1c3450', STEEL, 3)
        # Flap run out behind the wing, pushed by two screws
        b.poly([(at(84), 502), (at(420), 502), (at(420), 552), (at(84), 566)], PALE, DARK, 2)
        for out in (142, 366):
            b.line(at(out), shaft, at(out), 522, DARK, 18, cap='butt')
            b.line(at(out), shaft, at(out), 522, AMBER, 12, cap='butt')
            for y in range(shaft + 18, 512, 10):
                b.line(at(out) - 8, y + 3, at(out) + 8, y - 3, DARK, 3)
            b.rect(at(out) - 15, 508, 30, 22, AMBER, DARK, 2, 4)
        b.line(at(50), shaft, at(490), shaft, DARK, 20, cap='butt')
        b.line(at(50), shaft, at(490), shaft, CYAN, 14, cap='butt')
        for out in (142, 366):
            b.rect(at(out) - 14, shaft - 14, 28, 28, CYAN, DARK, 2, 4)
        # Brake jaws round the shaft, then the sensor on its very end
        for up in (-1, 1):
            b.rect(at(446) - 17, shaft + up * 17 - 8, 34, 16, RED, DARK, 2, 3)
        b.circle(at(502), shaft, 17, GREEN, DARK, 3)
    b.path('M538 700V230C538 172 566 134 600 134C634 134 662 172 662 230V700', '#14253b', STEEL, 3)
    # Two motors on one gearbox
    b.rect(552, shaft - 26, 96, 52, ORANGE, DARK, 3, 8)
    for x in (576, 624):
        b.rect(x - 17, shaft - 82, 34, 58, ORANGE, DARK, 3, 8)
    b.callout(300, 176, t('Moteurs et réducteur', 'Motors and gearbox'), (570, shaft - 60), ORANGE, 32, weight=700)
    b.text(axis + 252, 362, t('Arbre de transmission', 'Torque tube'), 30, CYAN, weight=700)
    b.text(axis - 254, 476, t('Vis', 'Screw jacks'), 30, AMBER, weight=700)
    b.text(axis + 254, 531, t('Volet', 'Flap'), 34, DARK, weight=700)
    b.callout(210, 640, t('Capteur de position', 'Position sensor'), (98, shaft + 6), GREEN, 32, weight=700)
    b.callout(1046, 640, t('Frein', 'Brake'), (1046, shaft + 18), RED, 32, weight=700)


@diagram('ATPL_021_109')
def pro_021_109(b, t):
    """Going down the steps, the protective bubble opens, then vanishes, while the work grows."""
    names = t(('Loi normale', 'Loi dégradée', 'Loi directe'), ('Normal law', 'Downgraded law', 'Direct law'))
    b.poly([(30, 420), (410, 420), (410, 486), (790, 486), (790, 552), (1170, 552), (1170, 616), (30, 616)], PANEL, STEEL, 4)
    for i, name in enumerate(names):
        x, y = 220 + 380 * i, 290 + 66 * i
        b.text(x, 456 + 66 * i, name, 34, INK, weight=700)
        rim = lambda a: (x + 164 * math.sin(math.radians(a)), y - 106 * math.cos(math.radians(a)))
        if i == 0:
            b.poly([rim(a) for a in range(0, 360, 5)], '#17405a', CYAN, 8)
        elif i == 1:
            for start in (72, 252):
                b.poly([rim(a) for a in range(start, start + 129, 4)], stroke=CYAN, width=8, closed=False, dash='20 16')
            for middle in (46, 226):
                gap_x, gap_y = rim(middle)
                out = math.atan2(gap_y - y, gap_x - x)
                dx, dy = 44 * math.cos(out), 44 * math.sin(out)
                b.arrow(gap_x - dx, gap_y - dy, gap_x + dx, gap_y + dy, ORANGE, 12, size=34)
        # Airliner seen from the front
        for side in (-1, 1):
            b.poly([(x + side * 20, y + 8), (x + side * 128, y - 14), (x + side * 128, y - 8), (x + side * 20, y + 26)], STEEL, DARK, 2)
            b.poly([(x + side * 10, y - 22), (x + side * 48, y - 30), (x + side * 48, y - 25), (x + side * 10, y - 12)], STEEL, DARK, 1.5)
            b.circle(x + side * 56, y + 24, 14, DARK, STEEL, 5)
        b.poly([(x - 4, y - 74), (x + 4, y - 74), (x + 7, y - 26), (x - 7, y - 26)], STEEL, DARK, 1.5)
        b.circle(x, y, 32, PALE, DARK, 3)
        b.poly([(x - 20, y - 6), (x - 14, y - 17), (x + 14, y - 17), (x + 20, y - 6)], '#2b4a6b')
    b.text(220, 158, t('Domaine protégé', 'Protected envelope'), 32, CYAN, weight=700)
    # Only warnings are left
    b.poly([(980, 224), (1022, 296), (938, 296)], AMBER, AMBER, 10)
    b.line(980, 246, 980, 270, DARK, 8)
    b.circle(980, 287, 5, DARK)
    b.text(980, 186, t('Alarmes', 'Warnings'), 32, AMBER, weight=700)
    b.poly([(40, 660), (1080, 634), (1080, 624), (1168, 663), (1080, 702), (1080, 692), (40, 666)], PURPLE)
    b.text(930, 664, t('Charge de travail', 'Workload'), 32, DARK, weight=700)


@diagram('ATPL_021_110')
def pro_021_110(b, t):
    """One ribbon of air, from red to blue, leaves the compressor and ends at the outflow valve."""
    scale, engine, tap, high = .94, 548, 196, 214
    pack, cabin, floor = (596, 884), (640, 1166), 588
    # Ribbon: compressor, pre-cooler, manifold, pack, cabin
    b.line(470, high, 470, 436, GREY, 22, cap='butt')
    b.poly([(tap, 318), (tap, high), (pack[0] - 4, high)], stroke=ORANGE, width=26, closed=False)
    b.poly([(pack[1] + 4, high), (1010, high), (1010, 400)], stroke=BLUE, width=26, closed=False)
    b.rect(cabin[0], 388, cabin[1] - cabin[0], 232, '#bcd8f5', STEEL, 8, 40)
    b.arrow(1010, 370, 1010, 440, BLUE, 26, size=54)
    turbofan(b, 226, engine, scale)
    b.line(tap, engine - 40, tap, 342, RED, 26, cap='butt')
    # Pre-cooler: air from the fan crosses it without mixing
    b.rect(tap - 58, 300, 116, 66, PANEL, INK, 4, 8)
    b.poly([(tap, 372), (tap, 350), (tap - 24, 342), (tap + 24, 326), (tap, 318), (tap, 296)], stroke=ORANGE, width=9, closed=False)
    b.curve([(110, engine - 74), (92, 420), (84, 366), (104, 333), (tap - 60, 333)], CYAN, 9, 26)
    b.arrow(tap + 60, 333, tap + 112, 333, CYAN, 9, size=26)
    shut_valve(b, 470, 326, ORANGE)
    for x in (400, 566):
        b.poly([(x + 14, high), (x - 10, high - 10), (x - 10, high + 10)], DARK)
    b.rect(pack[0], 154, pack[1] - pack[0], 120, PANEL, INK, 4, 14)
    b.lines(740, high, t(('Groupe de', 'conditionnement'), ('Air-conditioning', 'pack')), 30, INK, weight=700, gap=1.15)
    # Cabin, nose to the left: three seats and the outflow valve at the back
    b.line(cabin[0] + 4, floor, 1076, floor, STEEL, 8, cap='butt')
    for x in (716, 800, 884):
        b.poly([(x + 24, 500), (x + 18, 560), (x - 20, 560)], stroke='#2b4a6b', width=13, closed=False)
        b.line(x, 562, x, floor - 4, '#2b4a6b', 8)
        b.poly([(x + 4, 514), (x, 546), (x - 32, 546), (x - 34, floor - 6)], stroke=DARK, width=15, closed=False)
        b.circle(x + 4, 488, 15, DARK)
    b.rect(1080, 615, 52, 10, '#0d1b2e')
    b.line(1132, 620, 1158, 660, STEEL, 9)
    b.arrow(1106, 560, 1106, 690, BLUE, 24, size=46)
    b.text(790, 428, t('Cabine', 'Cabin'), 34, DARK, weight=700)
    b.text(226, 694, t('Moteur', 'Engine'), 32, INK, weight=700)
    b.text(300, 172, t('environ 200 °C', 'about 200 °C'), 30, ORANGE, weight=700)
    b.text(330, 384, t('Prérefroidisseur', 'Pre-cooler'), 30, INK, weight=700)
    b.lines(510, 326, t(('Vanne', 'd’isolement'), ('Isolation', 'valve')), 30, ORANGE, 'start', 700, 1.15)
    b.text(1074, 668, t('Vanne d’échappement', 'Outflow valve'), 32, SOFT_BLUE, 'end', 700)


@diagram('ATPL_021_111')
def pro_021_111(b, t):
    """Inlet and outlet arrows are alike; both relief valves stay shut and the wall is pushed outwards."""
    top, bottom, inlet, outlet = 268, 600, 326, 900
    # Pressure hull, nose to the left; the tail cone behind the bulkhead is open to the outside pressure
    b.poly([(1000, top - 6), (1168, top - 6), (1168, 492), (1000, bottom + 6)], '#22344b', STEEL, 4)
    b.path(f'M290 {top}H1000Q1040 {(top + bottom) / 2} 1000 {bottom}H250C120 {bottom} 52 556 46 500C50 460 96 434 132 408L206 308Q240 {top} 290 {top}Z', '#bcd8f5', STEEL, 16)
    b.poly([(146, 408), (207, 326), (250, 326), (250, 408)], '#2b4a6b')
    # Inlet and outlet: two openings, two equal arrows
    for x in (inlet, outlet):
        b.rect(x - 34, bottom - 8.5, 68, 17, '#0d1b2e')
    b.arrow(inlet, 698, inlet, 500, BLUE, 32, size=62)
    b.arrow(outlet, 512, outlet, 710, BLUE, 32, size=62)
    b.line(outlet + 38, bottom, outlet + 80, bottom + 50, STEEL, 14)
    # Relief valves, shut: one lid lies outside its hole, the other inside
    for x, colour, side in ((420, AMBER, -1), (740, PURPLE, 1)):
        b.rect(x - 30, top - 8.5, 60, 17, '#0d1b2e')
        b.rect(x - 46, top + side * 17 - 8, 92, 16, colour, DARK, 2, 4)
    # Pressure pushes the wall from the inside
    for x in (330, 510, 580, 650, 830, 920):
        b.arrow(x, top + 62, x, top + 12, DARK, 7, size=22)
    for x in (150, 220, 430, 510, 590, 670, 750, 830):
        b.arrow(x, bottom - 62, x, bottom - 12, DARK, 7, size=22)
    for y in (380, 440, 500):
        b.arrow(960, y, 1008, y, DARK, 7, size=22)
    b.text(580, 392, t('Pression cabine', 'Cabin pressure'), 40, DARK, weight=700)
    b.text(580, 456, '782 hPa', 56, DARK, weight=700)
    b.lines(420, 180, t(('Soupape', 'de décharge'), ('Excess', 'relief valve')), 30, AMBER, weight=700, gap=1.12)
    b.lines(740, 180, t(('Soupape', 'de dépression'), ('Negative', 'relief valve')), 30, PURPLE, weight=700, gap=1.12)
    b.text(1026, 150, t('Pression extérieure', 'Outside pressure'), 28, SOFT_BLUE, weight=600)
    b.text(1026, 194, '217 hPa', 38, SOFT_BLUE, weight=700)
    b.text(292, 662, t('Air des groupes', 'Air from the packs'), 30, SOFT_BLUE, 'end', 700)
    b.text(860, 662, t('Vanne d’échappement', 'Outflow valve'), 32, INK, 'end', 700)


@diagram('ATPL_021_112')
def pro_021_112(b, t):
    """The same nose three times: hot skin, wet skin, swollen skin."""
    y, deep, half, reach = 366, 262, 132, 58
    names = t(('Fondre', 'Empêcher le gel', 'Casser'), ('Melt', 'Prevent freezing', 'Break'))
    for i, (left, name, colour) in enumerate(zip((30, 420, 810), names, (ORANGE, GREEN, CYAN))):
        centre = left + 360

        def skin(angle, away=0):
            """Point of the nose, an ellipse; the angle goes from -90 (top) through 0 (nose) to 90 (bottom)."""
            a = math.radians(angle)
            u, v = -math.cos(a) / deep, math.sin(a) / half
            size = math.hypot(u, v)
            return centre - deep * math.cos(a) + away * u / size, y + half * math.sin(a) + away * v / size

        b.rect(left, 130, 360, 566, PANEL, EDGE, 3, 18)
        with b.group(clip=b.clip(f'<rect x="{left}" y="130" width="358" height="566"/>')):
            wall = [skin(a) for a in range(-90, 91, 3)]
            b.poly(wall, '#0b1a2e')
            b.poly(wall, stroke=STEEL, width=14, closed=False)
            if i == 0:
                b.poly([skin(a) for a in range(-reach, reach + 1, 2)], stroke=ORANGE, width=14, closed=False)
                hub = left + 196
                b.circle(hub, y, 30, STEEL, DARK, 3)
                for turn in (-150, -120, -90, -60, -30):
                    (x1, y1), (x2, y2) = polar(34, turn), polar(74, turn)
                    b.arrow(hub + x1, y + y1, hub + x2, y + y2, ORANGE, 8, size=24)
                    b.circle(hub + .7 * x1, y + .7 * y1, 5, DARK)
            elif i == 1:
                b.poly([skin(a) for a in range(-reach, reach + 1, 2)] + [skin(a, -30) for a in range(reach, -reach - 1, -2)], GREEN, DARK, 2)
                b.poly([skin(a) for a in range(-reach, reach + 1, 2)], stroke=STEEL, width=14, closed=False)
                for a in range(-reach + 4, reach, 9):
                    b.line(*skin(a, -8), *skin(a, 9), GREEN, 5, cap='butt')
                b.poly([skin(a, 13) for a in range(-90, 91, 3)], stroke=GREEN, width=10, closed=False)
            else:
                # Five chambers side by side, blown up
                swollen = [skin(a, 7 + 30 * abs(math.sin(math.radians(7.5 * (a + 60))))) for a in range(-60, 61, 2)]
                b.poly(swollen + [skin(a, -7) for a in range(60, -61, -3)], '#46586c', CYAN, 5)
        # Drops carried by the air
        for x, up in ((18, -96), (44, -48), (20, 0), (44, 48), (18, 96)):
            b.path(f'M{left + x} {y + up}Q{left + x + 14} {y + up - 9} {left + x + 22} {y + up - 9}A9 9 0 0 1 {left + x + 22} {y + up + 9}Q{left + x + 14} {y + up + 9} {left + x} {y + up}Z', BLUE)
        b.text(left + 180, 640, name, 38, colour, weight=700)
    b.text(308, 296, t('Air chaud', 'Hot air'), 30, ORANGE, weight=700)
    b.lines(320, 366, t(('Tube', 'percé'), ('Piccolo', 'tube')), 30, STEEL, weight=700, gap=1.1)
    b.text(660, 196, t('Liquide', 'Fluid'), 32, GREEN, weight=700)
    b.lines(690, y, t(('Panneau', 'poreux'), ('Porous', 'panel')), 32, STEEL, weight=700, gap=1.1)
    b.text(1086, y, t('Boudin', 'Boot'), 34, CYAN, weight=700)
    # Splinters of ice blown off the boot
    for x, z, turn in ((896, 262, -50), (938, 216, -35), (1000, 188, -10), (896, 470, 50), (938, 516, 35), (1000, 544, 10)):
        with b.group(f'translate({x} {z}) rotate({turn})'):
            b.poly([(-24, -8), (-4, -15), (22, -5), (12, 12), (-16, 11)], '#d9f1ff', BLUE, 3)
    b.text(1016, 588, t('Glace cassée', 'Broken ice'), 32, '#d9f1ff', weight=700)


@diagram('ATPL_021_131')
def pro_021_131(b, t):
    """Clockwise from the left: the loops warn, the handle shuts three valves, two bottles feed the fire zone."""
    x, y, order, elbow = 610, 530, 288, 356
    # Pylon; each pipe is empty beyond its shut valve: the engine gives air and receives the rest
    b.poly([(372, 230), (842, 230), (780, 396), (440, 396)], '#1c3450', STEEL, 3)
    hydraulic, air, fuel = 432, 584, 742
    for valve_x, end_x, end_y in ((hydraulic, 512, 474), (fuel, 640, 492)):
        b.poly([(valve_x, order), (valve_x, elbow), (end_x, elbow), (end_x, end_y)], stroke=GREY, width=14, closed=False)
        b.line(valve_x, 232, valve_x, order, AMBER, 14, cap='butt')
    b.line(air, 232, air, order, GREY, 14, cap='butt')
    b.line(air, order, air, 490, AMBER, 14, cap='butt')
    b.line(190, order, fuel, order, INK, 5, '14 9', cap='butt')
    turbofan(b, x, y, 1.3)
    for valve_x, name in ((hydraulic, t('Hydraulique', 'Hydraulics')), (air, 'Air'), (fuel, t('Carburant', 'Fuel'))):
        shut_valve(b, valve_x, order, AMBER)
        b.text(valve_x, 206, name, 30, AMBER, weight=700)
    # Two loops side by side round the core, inside the cowling
    for wide, high in ((246, 148), (274, 176)):
        b.rect(x - 22 - wide / 2, y - high / 2, wide, high, 'none', RED, 6, 22)
    # Fire handle
    b.rect(64, order - 48, 126, 96, PANEL, INK, 4, 12)
    b.rect(87, order - 32, 80, 28, RED, DARK, 2, 8)
    b.rect(118, order - 6, 18, 42, RED, DARK, 2)
    # Bottles, whose agent enters between the core and the cowling
    b.poly([(1096, 470), (1096, 634), (742, 634)], stroke=GREEN, width=12, closed=False)
    b.line(960, 470, 960, 634, GREEN, 12)
    b.arrow(745, 634, 660, 634, GREEN, 12, size=32)
    for bottle, number in ((960, '1'), (1096, '2')):
        b.rect(bottle - 13, 488, 26, 24, GREY, DARK, 2)
        b.circle(bottle, 446, 52, PALE, GREEN, 6)
        b.text(bottle, 446, number, 44, DARK, weight=700)
    b.tag(136, 470, t('1 Détecter', '1 Detect'), RED, 34)
    b.tag(air, 154, t('2 Isoler', '2 Isolate'), AMBER, 34)
    b.tag(1028, 300, t('3 Éteindre', '3 Extinguish'), GREEN, 34)
    b.text(127, 374, t('Poignée feu', 'Fire handle'), 30, INK, weight=700)
    b.callout(142, 540, t('Boucles A et B', 'Loops A and B'), (451, 540), RED, 30, weight=700)
    b.text(1028, 362, t('Deux bouteilles', 'Two bottles'), 30, GREEN, weight=700)


@diagram('ATPL_021_132')
def pro_021_132(b, t):
    """The same head three times: what goes into the mask, then what leaves it round the seal."""
    names = (('NORMAL', t('Économise', 'Saves oxygen')), (t('100 %', '100%'), t('Fumée possible', 'Possible smoke')), ('EMERGENCY', t('Chasse la fumée', 'Drives smoke out')))
    for i, (left, (mode, use)) in enumerate(zip((30, 420, 810), names)):
        b.rect(left, 130, 360, 566, PANEL, EDGE, 3, 18)
        b.text(left + 180, 172, mode, 38, INK, weight=700)
        b.text(left + 180, 654, use, 34, AMBER, weight=700)
        with b.group(f'translate({left + 238} 390) scale(1.2)'):
            b.path('M74 128C64 96 70 70 82 40C104-16 82-108 4-112C-48-114-74-78-72-40C-72-28-78-18-90 2C-94 10-88 14-76 16L-74 58C-72 80-56 86-28 84L-20 128Z', '#e2b796', DARK, 3)
            b.path('M84 34C106-18 82-110 4-114C-44-116-66-90-70-62C-40-76-8-70 10-48C20-34 22-16 34-10C46 4 40 30 58 44Z', '#3a2d28', DARK, 2)
            b.path('M22-6C40-16 48 4 36 18C28 26 20 20 20 10Z', '#d3a382', DARK, 2.5)
            b.path('M-64-30Q-54-38-44-30', stroke=DARK, width=4)
            b.circle(-54, -20, 5, DARK)
            # Harness, seal and mask
            b.line(-52, 14, 84, -34, STEEL, 9)
            b.line(-46, 62, 78, 40, STEEL, 9)
            b.path('M-82-16C-60-6-46 20-40 50C-38 66-40 80-48 92', stroke=INK, width=13)
            b.path('M-84-18C-112-8-134 14-134 38C-134 62-112 84-52 94C-40 60-52 10-84-18Z', '#4f6378', DARK, 3)
        inlet = left + 238 - 134 * 1.2, 390 + 38 * 1.2
        # Hose from below; in the last mode the flow is large and never stops
        strong = mode == 'EMERGENCY'
        b.arrow(inlet[0], 612, inlet[0], inlet[1] + 16, GREEN, 30 if strong else 12, size=58 if strong else 34)
        if strong:
            b.cloud(left + 90, 272, 1, SMOKE)
            b.cloud(left + 262, 584, .8, SMOKE)
            for x1, y1, x2, y2 in ((136, 364, 104, 312), (152, 352, 134, 300), (170, 512, 178, 562), (190, 506, 210, 552)):
                b.arrow(left + x1, y1, left + x2, y2, GREEN, 7, size=22)
        elif i:
            b.arrow(left + 56, 262, left + 65, 338, BLUE, 12, size=34)
            for side in (-1, 1):
                b.line(left + 46, 362 - side * 21, left + 88, 362 + side * 21, RED, 11)
        else:
            b.arrow(left + 56, 262, left + 72, inlet[1] - 14, BLUE, 12, size=34)
        b.circle(*inlet, 24, STEEL, DARK, 3)
    b.text(160, 228, t('Air du poste', 'Flight deck air'), 30, SOFT_BLUE, weight=700)
    b.text(134, 588, t('Oxygène', 'Oxygen'), 30, GREEN, 'start', 700)
    b.text(902, 270, t('Fumée', 'Smoke'), 28, DARK, weight=700)
