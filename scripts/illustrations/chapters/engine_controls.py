"""Piston engine: magneto, propeller lever, two ways to drive a compressor."""
from . import diagram
from .board import AMBER, BLUE, DARK, EDGE, GREEN, GREY, INK, MUTED, ORANGE, PANEL, PURPLE, RED, polar
from .controls_air import PALE, STEEL
from .power_piston import HOLLOW


@diagram('ATPL_021_121')
def pro_021_121(b, t):
    """Purple field in the iron, orange primary loop just opened by the cam, blue high voltage up to the plug."""
    mx, my, limb = 186, 392, 456
    # Iron core: two shoes around the magnet, joined by the limb that carries both windings
    b.path(f'M{mx - 77} 224H{limb + 30}V560H{mx - 77}V{my + 64}A100 100 0 0 0 {mx + 77} {my + 64}V512H{limb - 30}V272H{mx + 77}V{my - 64}A100 100 0 0 0 {mx - 77} {my - 64}Z', GREY, DARK, 3)
    with b.group(f'rotate(24 {mx} {my})'):
        b.path(f'M{mx - 88} {my}A88 88 0 0 1 {mx + 88} {my}Z', RED, DARK, 3)
        b.path(f'M{mx - 88} {my}A88 88 0 0 0 {mx + 88} {my}Z', PALE, DARK, 3)
        for side, pole in ((-1, 'N'), (1, 'S')):
            b.text(mx, my + side * 42, pole, 42, DARK, weight=700)
    b.circle(mx, my, 11, GREY, DARK, 3)
    b.curve([(mx + dx, my + dy) for dx, dy in (polar(122, a) for a in range(238, 306, 8))], INK, 9, 32)
    b.line(mx, 294, mx, 248, PURPLE, 8, '16 11', 'butt')
    b.line(mx, 248, limb, 248, PURPLE, 8, '16 11', 'butt')
    b.line(limb, 248, limb, 536, PURPLE, 8, '16 11', 'butt')
    b.arrow(limb, 536, mx + 46, 536, PURPLE, 8, size=30)

    # Windings, seen from the front: thin and many, thick and few
    for i in range(14):
        b.line(limb - 38, 289 + 9 * i, limb + 38, 285 + 9 * i, BLUE, 5.5)
    for i in range(4):
        b.line(limb - 40, 441 + 20 * i, limb + 40, 433 + 20 * i, ORANGE, 13)

    # Primary loop through the points; the lobe of the cam lifts the arm
    pivot, tip, cam = (556, 612), (690, 584), (616, 657)
    b.poly([(limb + 40, 433), (720, 433), (720, 622), (704, 622)], stroke=ORANGE, width=8, closed=False)
    b.poly([(limb + 40, 493), (556, 493), pivot], stroke=ORANGE, width=8, closed=False)
    b.path(f'M{cam[0] - 30} {cam[1]}A30 30 0 1 0 {cam[0] + 30} {cam[1]}C{cam[0] + 28} {cam[1] - 24} {cam[0] + 12} {cam[1] - 48} {cam[0]} {cam[1] - 48}C{cam[0] - 12} {cam[1] - 48} {cam[0] - 28} {cam[1] - 24} {cam[0] - 30} {cam[1]}Z', STEEL, DARK, 3)
    b.circle(*cam, 8, DARK)
    b.line(*pivot, *tip, ORANGE, 13)
    b.circle(*pivot, 10, DARK, INK, 4)
    b.rect(tip[0] - 15, tip[1] + 2, 30, 13, INK, DARK, 2, 3)
    b.rect(tip[0] - 15, 622, 30, 13, INK, DARK, 2, 3)

    # High voltage: distributor, cable, plug
    dx, dy, plug = 826, 292, 1062
    for angle in (135, 225, 315):
        (x1, y1), (x2, y2) = polar(66, angle), polar(116, angle)
        b.line(dx + x1, dy + y1, dx + x2, dy + y2, EDGE, 16)
    b.circle(dx, dy, 92, PANEL, STEEL, 6)
    b.line(limb + 38, dy, dx, dy, BLUE, 8)
    px, py = polar(62, 45)
    b.path(f'M{dx + px:.1f} {dy + py:.1f}C{dx + 130} {dy - 128} {plug} {dy - 118} {plug} 330', stroke=BLUE, width=18)
    for angle in (45, 135, 225, 315):
        x, y = polar(64, angle)
        b.circle(dx + x, dy + y, 15, BLUE if angle == 45 else GREY, INK, 3)
    b.line(dx, dy, dx + px * .72, dy + py * .72, INK, 14)
    b.circle(dx, dy, 14, BLUE, INK, 4)

    b.rect(plug - 13, 322, 26, 34, STEEL, DARK, 2, 5)
    b.poly([(plug - 20, 354), (plug + 20, 354), (plug + 28, 424), (plug - 28, 424)], INK, DARK, 2)
    b.rect(plug - 42, 422, 84, 36, STEEL, DARK, 2, 5)
    b.rect(plug - 28, 458, 56, 62, GREY, DARK, 2)
    for y in (472, 488, 504):
        b.line(plug - 27, y + 4, plug + 27, y - 4, DARK, 3)
    b.rect(plug - 6, 520, 12, 16, INK)
    b.poly([(plug + 22, 520), (plug + 22, 584), (plug - 10, 584)], stroke=GREY, width=11, closed=False)
    b.poly([(plug + x, 559 + y) for x, y in (polar(46 if i % 2 == 0 else 15, 45 * i) for i in range(8))], AMBER, DARK, 2)

    b.callout(mx, 616, t('Aimant', 'Magnet'), (mx, my + 82), INK, 34, weight=700)
    b.text(343, my, t('Champ', 'Field'), 32, PURPLE, weight=700)
    b.text(limb + 56, 348, t('Secondaire', 'Secondary'), 32, BLUE, 'start', 700)
    b.text(limb + 56, 463, t('Primaire', 'Primary'), 32, ORANGE, 'start', 700)
    b.text(740, 604, t('Rupteur', 'Points'), 34, ORANGE, 'start', 700)
    b.text(dx, 426, t('Distributeur', 'Distributor'), 32, INK, weight=700)
    b.text(1000, 158, t('Câble haute tension', 'HT cable'), 32, BLUE, weight=700)
    b.text(plug, 644, t('Bougie', 'Spark plug'), 34, AMBER, weight=700)


@diagram('ATPL_021_122')
def pro_021_122(b, t):
    """The aeroplane flies to the left: a lever pushed to the left is forward, and the blade moves up, leading edge first."""
    chord, hub = 330, 432
    b.line(600, 136, 600, 690, EDGE, 3)
    for left, forward, pitch, spin, needle, words in (
            (0, True, 14, 210, 88, (t('En avant', 'Forward'), t('Petit pas', 'Fine pitch'), t('Régime élevé', 'High rpm'))),
            (600, False, 42, 120, -62, (t('En arrière', 'Back'), t('Grand pas', 'Coarse pitch'), t('Régime bas', 'Low rpm')))):
        side = -1 if forward else 1
        # Lever on its quadrant
        x, base = left + 146, 366
        b.path(f'M{x - 92} {base}A92 92 0 0 1 {x + 92} {base}Z', PANEL, STEEL, 5)
        dx, dy = polar(150, side * 29)
        b.line(x, base - 8, x + dx, base + dy, INK, 14)
        b.circle(x, base - 8, 11, STEEL, DARK, 3)
        with b.group(f'translate({x + dx:.1f} {base + dy:.1f}) rotate({side * 29})'):
            b.rect(-26, -26, 52, 46, BLUE, INK, 4, 12)
        b.curve([(x + px, base + py) for px, py in (polar(132, side * a) for a in range(-29, 12, 8))], INK, 8, 30)

        # Rev counter
        y = 534
        b.circle(x, y, 88, PANEL, STEEL, 6)
        for angle in range(-130, 131, 26):
            (x1, y1), (x2, y2) = polar(64, angle), polar(78, angle)
            b.line(x + x1, y + y1, x + x2, y + y2, MUTED, 5, cap='butt')
        dx, dy = polar(66, needle)
        b.line(x, y, x + dx, y + dy, BLUE, 12)
        b.circle(x, y, 12, INK)

        # Blade seen from its tip: pitch from the plane of rotation, chord line drawn past the leading edge
        axis, reach = left + 428, 216
        ray = lambda radius, angle: (axis + polar(radius, -angle)[0], hub + polar(radius, -angle)[1])
        b.poly([(axis, hub)] + [ray(reach, pitch * i / 8) for i in range(9)], AMBER, opacity=.3)
        b.line(axis, 190, axis, 690, MUTED, 4, '14 10')
        with b.group(f'translate({axis} {hub}) rotate({90 - pitch}) scale(1 -1)'):
            b.aerofoil(-.1 * chord, 0, chord, 0, STEEL, .05, .15)
        b.line(*ray(-.65 * chord, pitch), *ray(reach + 14, pitch), INK, 4, '14 10')
        b.curve([ray(reach, pitch * i / 8) for i in range(9)], AMBER, 11)
        b.arrow(axis + 82, hub - 10, axis + 82, hub - 10 - spin, BLUE, 15, size=42)
        b.arrow(axis - 42, hub + 70, axis - 158, hub + 70, GREEN, 15, size=42)

        b.text(x, 158, words[0], 38, INK, weight=700)
        b.text(axis, 158, words[1], 38, AMBER, weight=700)
        b.text(x, 660, words[2], 34, BLUE, weight=700)
    b.text(462, hub + 26, 'Rotation', 30, BLUE, 'start', 700)
    b.text(328, hub + 116, t('Vol', 'Flight'), 30, GREEN, weight=700)


@diagram('ATPL_021_123')
def pro_021_123(b, t):
    """Same engine and same blue wheel; only what turns the shaft differs: orange gas on a turbine, or green gears on the crankshaft."""
    head, port, crank, shaft = 234, 264, 476, 572

    def turn(x, y, radius, angle, view=.42):
        """Point of a wheel on a horizontal shaft, seen at three quarters."""
        dx, dy = polar(radius, angle)
        return x + view * dx, y + dy

    def wheel(x, colour):
        for shift, fill in ((-9, DARK), (0, colour)):
            b.poly([turn(x + shift, shaft, 78, a) for a in range(0, 360, 10)], fill, INK, 3)
        for a in range(0, 360, 36):
            b.curve([turn(x, shaft, 18 + 12 * i, a + 8 * i) for i in range(6)], DARK, 5)
        b.poly([turn(x, shaft, 20, a) for a in range(0, 360, 20)], INK, DARK, 2)

    def gear(x, y, radius, teeth, first):
        """The middle of a tooth is at the angle first."""
        rim = [(radius + (7 if i % 4 < 2 else -7), first + 90 * (i - .5) / teeth) for i in range(4 * teeth)]
        for shift, fill in ((-12, '#2f7d50'), (0, GREEN)):
            b.poly([turn(x + shift, y, r, a, .5) for r, a in rim], fill, DARK, 2)
        b.poly([turn(x, y, .3 * radius, a, .5) for a in range(0, 360, 20)], DARK)

    b.line(600, 136, 600, 690, EDGE, 3)
    for left, turbo in ((0, True), (600, False)):
        x, turbine, compressor, drive = left + 285, left + 112, left + 494, PALE if turbo else GREEN
        # Engine, opened on one cylinder
        b.rect(x - 76, head, 152, 60, STEEL, DARK, 3, 6)
        b.rect(x - 76, head + 60, 152, 228, STEEL, DARK, 3, 6)
        b.path(f'M{x - 44} {head + 62}H{x + 44}V{crank - 72}H{x + 58}V{crank + 32}H{x - 58}V{crank - 72}H{x - 44}Z', HOLLOW)
        b.rect(x - 42, crank - 146, 84, 50, PALE, DARK, 2, 5)
        b.line(x - 40, crank - 134, x + 40, crank - 134, DARK, 4, cap='butt')
        b.line(x, crank - 112, x, crank - 36, INK, 14)
        b.path(f'M{x - 94} {crank}H{x - 24}V{crank - 36}H{x + 24}V{crank}H{x + (94 if turbo else 128)}', stroke=drive, width=17, cap='butt')
        b.text(x, head + 31, t('Moteur', 'Engine'), 34, DARK, weight=700)

        # Exhaust, then what turns the shaft
        if turbo:
            b.line(turbine, shaft, compressor, shaft, INK, 16)
            b.path(f'M{x - 77} {port}H{turbine}V{shaft - 120}', stroke=ORANGE, width=24, cap='butt')
            b.arrow(turbine, shaft - 122, turbine, shaft - 80, ORANGE, 24, size=54)
            wheel(turbine, ORANGE)
            b.arrow(turbine - 40, shaft, turbine - 82, shaft, ORANGE, 9, size=28)
        else:
            b.arrow(x - 77, port, x - 225, port, ORANGE, 24, size=54)
            b.line(x + 128, shaft, compressor, shaft, INK, 16)
            gear(x + 128, shaft, 35.4, 7, 180 / 7)
            gear(x + 128, crank, 60.6, 12, 0)
        # Air
        b.arrow(compressor + 78, shaft, compressor + 36, shaft, BLUE, 9, size=28)
        wheel(compressor, BLUE)
        b.path(f'M{compressor} {shaft - 82}V{port}H{x + 134}', stroke=BLUE, width=24, cap='butt')
        b.arrow(x + 136, port, x + 80, port, BLUE, 24, size=54)
        b.text(left + 572, 204, t('Air comprimé', 'Compressed air'), 32, BLUE, 'end', 700)
    b.text(300, 150, t('Turbocompresseur', 'Turbocharger'), 38, INK, weight=700)
    b.text(900, 150, t('Compresseur mécanique', 'Supercharger'), 38, INK, weight=700)
    b.text(30, 204, t('Gaz d’échappement', 'Exhaust gas'), 32, ORANGE, 'start', 700)
    b.text(782, crank, t('Vilebrequin', 'Crankshaft'), 30, GREEN, 'end', 700)
