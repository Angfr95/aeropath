"""Electrical power and piston engine: brushless generator, source or busbar failure, three combustions, carburettor ice."""
import math

from . import diagram
from .board import AMBER, BLUE, DARK, EDGE, GREEN, GREY, INK, MUTED, ORANGE, PANEL, RED, polar
from .controls_air import PALE, SOFT_BLUE, STEEL
from .fuel_circuits import FUEL, SURFACE

HOLLOW, ICE, DEAD = '#0b1a2e', '#e4f5ff', '#7d8b9b'


@diagram('ATPL_021_117')
def pro_021_117(b, t):
    """One white path: wires inside the fixed or the turning parts, wide arrows where a field crosses the air gap."""
    axis, gap = 430, 44
    magnets, exciter, diodes, main = 165, 400, 612, 880

    b.rect(40, axis - 16, 1120, 32, ORANGE, DARK, 3, 6)
    for side in (-1, 1):
        b.line(exciter, axis + side * 36, main, axis + side * 36, INK, 7)
    # Stage: half-width, height of the rotor above the axis, thickness of the stator, way of the energy (1 = outwards)
    for x, half, rotor, stator, way in ((magnets, 70, 56, 46, 1), (exciter, 70, 56, 46, -1), (main, 145, 80, 56, 1)):
        b.rect(x - half, axis - rotor, 2 * half, 2 * rotor, ORANGE, DARK, 3, 6)
        for side in (-1, 1):
            inner = axis + side * (rotor + gap)
            b.rect(x - half, min(inner, inner + side * stator), 2 * half, stator, BLUE, DARK, 3, 6)
            coils = [inner + side * stator / 2]
            if x != magnets:
                coils.append(axis + side * (rotor - 22))
            for y in coils:
                for i in range(-((half - 14) // 34), (half - 14) // 34 + 1):
                    b.circle(x + 34 * i, y, 10, DARK, INK, 3)
            for shift in (-.5, .5):
                ends = [axis + side * (rotor + 1), axis + side * (rotor + gap - 1)][::way]
                b.arrow(x + shift * half, ends[0], x + shift * half, ends[1], INK, 13, size=30)
    for y, pole in ((axis - 29, 'N'), (axis + 29, 'S')):
        b.text(magnets, y, pole, 40, DARK, weight=700)
    b.line(magnets - 68, axis, magnets + 68, axis, DARK, 3)

    b.rect(diodes - 50, axis - 66, 100, 132, ORANGE, DARK, 3, 6)
    for y in (axis - 36, axis + 36):
        b.line(diodes - 48, y, diodes + 48, y, DARK, 6, cap='butt')
        b.poly([(diodes - 19, y - 20), (diodes - 19, y + 20), (diodes + 15, y)], DARK)
        b.line(diodes + 19, y - 21, diodes + 19, y + 21, DARK, 7, cap='butt')

    top, box = 192, (exciter + magnets) / 2
    b.poly([(magnets - 56, axis - 146), (magnets - 56, top), (box - 120, top)], stroke=INK, width=7, closed=False)
    b.arrow(box - 130, top, box - 101, top, INK, 7, size=26)
    b.line(box + 101, top, exciter + 56, top, INK, 7)
    b.arrow(exciter + 56, top, exciter + 56, axis - 146, INK, 7, size=26)
    b.rect(box - 101, top - 37, 202, 74, PANEL, BLUE, 5, 10)
    for shift in (-70, 0, 70):
        b.arrow(main + shift, axis - 180, main + shift, 150, INK, 7, size=28)

    b.curve([(1100 + 24 * math.cos(a), axis + 58 * math.sin(a)) for a in (math.radians(d) for d in range(130, -131, -20))], ORANGE, 8, 26)

    b.text(box, top, t('Régulateur', 'Regulator'), 33, INK, weight=700)
    for x, name in ((magnets, t(('Aimants', 'permanents'), ('Permanent', 'magnets'))), (exciter, t(('Excitatrice', ''), ('Exciter', ''))),
                    (diodes, t(('Diodes', 'tournantes'), ('Rotating', 'diodes'))), (main, t(('Alternateur', 'principal'), ('Main', 'generator')))):
        b.lines(x, 654, name, 33, INK, weight=700, gap=1.12)
    b.lines(612, 240, t(('Sans', 'contact'), ('No', 'contact')), 33, INK, weight=700, gap=1.12)
    b.lines(1072, 190, t(('Sortie', 'triphasée'), ('Three-phase', 'output')), 33, INK, weight=700, gap=1.12)
    b.line(544, 276, 462, 348, INK, 3)
    b.circle(462, 348, 5, INK)
    b.text(1094, 526, t('Tournant', 'Rotating'), 33, ORANGE, weight=700)
    b.callout(1100, 591, t('Fixe', 'Fixed'), (1008, 604), SOFT_BLUE, 33, weight=700)


@diagram('ATPL_021_118')
def pro_021_118(b, t):
    """Dead source on a sound busbar: tie closed. Sound source, faulty busbar: tie open. Amber is alive, grey is dead."""
    reach, source, rail, load = 160, 236, 440, 590
    b.line(600, 150, 600, 690, EDGE, 3)

    def contactor(ends, closed, colour):
        """Two studs and their blade, hinged on the first one."""
        (x1, y1), (x2, y2) = ends
        turn = 0 if closed else math.radians(-38)
        dx, dy = x2 - x1, y2 - y1
        b.line(x1, y1, x1 + dx * math.cos(turn) - dy * math.sin(turn), y1 + dx * math.sin(turn) + dy * math.cos(turn), colour, 13)
        for x, y in ends:
            b.circle(x, y, 11, DARK, INK, 5)

    for middle, fault, name, tie in ((300, False, t('Source en panne', 'Source failed'), t(('Couplage', 'fermé'), ('Tie', 'closed'))),
                                     (900, True, t('Barre en défaut', 'Bus fault'), t(('Couplage', 'ouvert'), ('Tie', 'open')))):
        left, right = middle - reach, middle + reach
        b.line(middle - 80, rail, middle - 42, rail, AMBER, 13, cap='butt')
        b.line(middle + 42, rail, middle + 80, rail, DEAD if fault else AMBER, 13, cap='butt')
        contactor(((middle - 42, rail), (middle + 42, rail)), not fault, INK if fault else AMBER)
        for x, fed, running in ((left, True, True), (right, not fault, fault)):
            alive = AMBER if running else DEAD
            b.line(x, source, x, 316, alive, 13, cap='butt')
            b.line(x, 380, x, rail, AMBER if x == left else DEAD, 13, cap='butt')
            contactor(((x, 316), (x, 380)), x == left, AMBER if x == left else INK)
            b.line(x, rail, x, load, AMBER if fed else DEAD, 13, cap='butt')
            b.circle(x, source, 46, PANEL, alive, 8)
            b.text(x, source - 8, 'G', 42, INK if running else MUTED, weight=700)
            b.path(f'M{x - 17} {source + 24}q8.5 -14 17 0t17 0', stroke=INK if running else MUTED, width=5)
            if fed:
                b.circle(x, load, 70, AMBER, opacity=.2)
                b.circle(x, load, 57, AMBER, opacity=.35)
            b.circle(x, load, 42, '#ffe08a' if fed else '#2b3646', INK if fed else DEAD, 5)
            for side in (-1, 1):
                b.line(x - 29, load - side * 29, x + 29, load + side * 29, DARK if fed else DEAD, 5, cap='butt')
            b.rect(x - 90, rail - 23, 180, 46, AMBER if fed else DEAD, INK if fed else RED, 4, 6)
            b.text(x - (0 if fed else 36), rail, t('Barre', 'Bus'), 32, DARK, weight=700)
        if fault:
            b.poly([(right + 74, 388), (right + 14, 452), (right + 44, 452), (right + 26, 510), (right + 88, 432), (right + 56, 432)], RED, INK, 4)
        else:
            for ink, width in ((DARK, 18), (INK, 8)):
                b.line(right - 42, source + 42, right + 42, source - 42, ink, width)
            b.arrow(middle - 46, rail - 40, middle + 50, rail - 40, AMBER, 11, size=34)
        b.text(middle, 158, name, 40, INK, weight=700)
        b.lines(middle, 520, tie, 36, INK, weight=700, gap=1.12)


@diagram('ATPL_021_119')
def pro_021_119(b, t):
    """Same flame from the plug in the first two; in the third it starts from a hot spot while the piston still rises."""
    top, bore, rod, crank, centre = 256, 122, 112, 42, 577
    flame = ((1, ORANGE), (.7, '#ffb870'), (.4, '#ffe9a8'))
    for x, turn, name, cause, colour in ((215, 25, t('Normale', 'Normal'), t('La bougie allume', 'The plug ignites'), AMBER),
                                         (600, 25, t('Détonation', 'Detonation'), t('Le reste explose', 'The rest explodes'), RED),
                                         (985, -70, t('Auto-allumage', 'Pre-ignition'), t('Point chaud, trop tôt', 'Hot spot, too early'), ORANGE)):
        early, burst = turn < 0, colour == RED
        dx, dy = polar(crank, turn)
        pin = centre + dy - math.sqrt(rod ** 2 - dx ** 2)
        crown, plug = pin - 48, x - 80
        # Charge, then what burns
        b.rect(x - bore, top, 2 * bore, crown - top, '#1f4f80')
        start = (x + bore, top + 74) if early else (plug, top + 16)
        with b.group(clip=b.clip(f'<rect x="{x - bore}" y="{top}" width="{2 * bore}" height="{crown - top:.1f}"/>')):
            for part, shade in flame:
                b.circle(*start, (142 if early else 134) * part, shade, DARK, 3)
        if burst:
            spot = x + 69, crown - 54
            b.poly([(spot[0] + px, spot[1] + py) for px, py in (polar(50 if i % 2 == 0 else 24, 22.5 * i) for i in range(16))], RED, INK, 4)
        # Head, closed valves, plug
        b.rect(x - bore - 22, top - 56, 2 * bore + 44, 56, STEEL, DARK, 3, 6)
        for valve in (x + 4, x + 80):
            b.rect(valve - 20, top - 55, 40, 45, HOLLOW)
            b.line(valve, top - 72, valve, top - 8, PALE, 8, cap='butt')
            b.poly([(valve - 20, top - 16), (valve + 20, top - 16), (valve + 33, top), (valve - 33, top)], PALE, DARK, 2)
        b.rect(plug - 8, top - 80, 16, 32, PALE, DARK, 2, 4)
        b.rect(plug - 18, top - 62, 36, 18, GREY, DARK, 2, 3)
        b.rect(plug - 12, top - 44, 24, 48, GREY, DARK, 2)
        b.poly([(plug + 9, top + 3), (plug + 9, top + 26), (plug - 5, top + 26)], stroke=GREY if early else DARK, width=5, closed=False)
        if not early:
            b.poly([(plug + px, top + 15 + py) for px, py in (polar(24 if i % 2 == 0 else 9, 45 * i) for i in range(8))], INK, DARK, 2)
        # Walls, piston, rod and crank
        for side in (-1, 1):
            b.rect(x + side * (bore + 11) - 11, top, 22, 254, STEEL, DARK, 3)
        if early:
            b.path(f'M{x + bore} {top + 44}C{x + bore - 38} {top + 46} {x + bore - 38} {top + 102} {x + bore} {top + 104}Z', '#ff5a26', DARK, 3)
        b.circle(x, centre, crank + 14, PANEL, EDGE, 4)
        b.line(x, centre, x + dx, centre + dy, STEEL, 26)
        b.rect(x - bore + 3, crown, 2 * bore - 6, 80, PALE, DARK, 3, 6)
        for groove in (13, 25):
            b.line(x - bore + 5, crown + groove, x + bore - 5, crown + groove, DARK, 4, cap='butt')
        b.line(x, pin, x + dx, centre + dy, DARK, 26)
        b.line(x, pin, x + dx, centre + dy, INK, 19)
        for y, at in ((pin, x), (centre + dy, x + dx)):
            b.circle(at, y, 9, DARK)
        b.circle(x, centre, 9, INK, DARK, 2)
        for side in (-94, 94):
            b.arrow(x + side, 520 if not early else 622, x + side, 622 if not early else 520, INK, 14, size=40)

        b.text(x, 147, name, 38, INK, weight=700)
        b.text(x, 674, cause, 34, colour, weight=700)


@diagram('ATPL_021_120')
def pro_021_120(b, t):
    """Heat costs the same small step on both sides; only an iced engine then climbs back, to the level of the clean one."""
    axis, wide, throat = 292, 80, 42
    full, heat_loss, iced = 516, 36, 88

    def done(x, start, end):
        """Share of a change completed at x, from 0 to 1."""
        return min(1, max(0, (x - start) / (end - start)))

    b.line(600, 150, 600, 690, EDGE, 3)
    for left, ice, name in ((0, False, t('Sans glace', 'No ice')), (600, True, t('Avec glace', 'Ice'))):
        jet, plate = left + 215, left + 420
        b.rect(left + 50, axis - wide, 500, 2 * wide, HOLLOW)
        profile = [(left + 50, wide), (left + 100, wide), (left + 150, 62), (jet, throat), (left + 285, 56), (left + 350, wide), (left + 550, wide)]
        if ice:   # it grows from the walls behind the throat and on both faces of the plate, drawn over it
            for side, bumps in ((-1, (34, 18, 25, 16, 28, 24, 42, 72)), (1, (30, 22, 31, 19, 32, 30, 48, 74))):
                b.poly([(jet - 14, axis + side * 90)] + [(jet - 14 + 21 * i, axis + side * height) for i, height in enumerate(bumps)] + [(jet + 142, axis + side * 90)], ICE, SOFT_BLUE, 3)
            for face, bumps in ((-1, (14, 25, 19, 31, 23, 33, 22, 27, 12)), (1, (12, 21, 27, 18, 28, 19, 25, 20, 12))):
                (ux, uy), (vx, vy) = polar(1, 48), polar(face, 138)
                along = lambda i, out: (plate + (19 * i - 76) * ux + out * vx, axis + (19 * i - 76) * uy + out * vy)
                b.poly([along(0, 0)] + [along(i, out) for i, out in enumerate(bumps)] + [along(8, 0)], ICE, SOFT_BLUE, 3)
        for side in (-1, 1):
            edge = [(x, axis + side * half) for x, half in profile]
            b.poly([(left + 50, axis + side * (wide + 18))] + edge + [(left + 550, axis + side * (wide + 18))], STEEL, DARK, 2)
        # Jet and its spray
        b.rect(jet - 11, axis + 6, 22, 128, STEEL, DARK, 2)
        b.rect(jet - 5, axis + 8, 10, 126, FUEL)
        for dx, dy in ((22, -2), (42, 9), (46, -13), (66, 1), (84, 15), (90, -12)):
            b.circle(jet + dx, axis + dy, 6, FUEL, SURFACE, 2)
        # Throttle plate
        px, py = polar(76, 48)
        b.line(plate - px, axis - py, plate + px, axis + py, DARK, 20)
        b.line(plate - px, axis - py, plate + px, axis + py, STEEL, 13)
        b.circle(plate, axis, 13, GREY, DARK, 3)
        # Air
        for dy in (0,) if ice else (-42, 0, 42):
            b.arrow(left + 60, axis + dy, left + 140, axis + dy, INK, 7, size=26)
        # Power
        mark, end = left + 300, left + 540
        b.poly([(left + 60, 480), (left + 60, 684), (end + 10, 684)], stroke=MUTED, width=4, closed=False)
        b.line(left + 60, full, end, full, MUTED, 3, '4 10')
        b.line(mark, 482, mark, 684, ORANGE, 5, '14 8')
        growth = iced if ice else 0
        fall = lambda x: done(x, left + 100, mark) ** 1.4   # the ice keeps growing until heat is applied
        rise = lambda x: (1 - math.cos(math.pi * done(x, mark + 56, end - 30))) / 2
        level = lambda x: full + growth * (fall(x) - rise(x)) + heat_loss * done(x, mark, mark + 24)
        b.poly([(x, level(x)) for x in range(left + 62, end + 1, 6)], stroke=GREEN, width=9, closed=False)

        b.text(left + 300, 160, name, 40, INK, weight=700)
        b.text(end, 656, t('Temps', 'Time'), 28, MUTED, 'end', 600)
        b.text(left + 60, 456, t('Puissance', 'Power'), 32, GREEN, 'start', 700)
        b.text(mark, 456, t('Réchauffe', 'Heat on'), 32, ORANGE, 'start', 700)
