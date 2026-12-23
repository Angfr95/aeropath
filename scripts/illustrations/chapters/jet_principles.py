"""Jet engine principles: two spools and two flows, one axial stage, the combustion chamber, the accessory drive."""
import math

from . import diagram
from .board import AMBER, BLUE, DARK, GREEN, GREY, INK, ORANGE, PURPLE, section, smooth
from .controls_air import PALE, STEEL
from .jet_operation import COLD, HOLLOW, HOT

LOW, HIGH = GREEN, PURPLE   # low and high pressure spools, in every engine of this file


def two_spool_engine(b, x, y, scale, fan, nacelle=True):
    """Turbofan cut along its axis, air from the left; (x, y) is the axis in the plane of the intake lip.

    Stations at scale 1: fan 128 to 158 (its radius is the parameter), low pressure compressor 225 to 288, high
    pressure compressor 344 to 470, chamber 492 to 562, high pressure turbine 594 to 614, low pressure turbine 640 to
    728, hot nozzle 808, tip of the cone 835. The low pressure shaft (radius 10) runs inside the hollow high pressure
    one (16 to 28). Without a nacelle, a plain casing surrounds the fan from 70 to 340.
    Returns place(along, height): canvas point of a station, height counted upwards from the axis.
    """
    path = [(212, 97), (300, 97), (345, 94), (470, 86), (490, 101), (562, 101), (590, 93), (620, 94), (735, 112), (808, 70)]
    height = lambda at: next(h1 + (h2 - h1) * (at - u1) / (u2 - u1) for (u1, h1), (u2, h2) in zip(path, path[1:]) if u1 <= at <= u2)
    with b.group(f'translate({x} {y}) scale({scale})'):
        for side in (-1, 1):
            half = lambda points: [(along, side * up) for along, up in points]
            if nacelle:
                b.poly(half([(4, 0), (4, fan - 2), (25, fan - 10), (125, fan + 3), (480, fan - 1), (650, fan - 24), (650, 117), (212, 97), (212, 0)]), COLD)
            else:
                b.poly(half([(70, 0), (70, fan + 3), (340, fan + 3), (340, 117), (212, 97), (212, 0)]), COLD)
            # Core: cold up to the chamber, hot behind it, then what lies under the flow
            b.poly(half([(200, 0)] + path[:5] + [(530, 101), (530, 0)]), COLD)
            b.poly(half([(490, 0)] + path[4:] + [(808, 0)]), HOT)
            b.poly(half([(205, 0), (205, 42), (288, 54), (345, 58), (470, 66), (490, 55), (565, 55), (592, 62), (640, 58), (735, 50), (735, 0)]), HOLLOW)
            b.poly(half([(288, 50), (345, 54), (345, 58), (288, 54)]), GREY)
            b.poly(half([(470, 62), (490, 51), (565, 51), (590, 58), (590, 62), (565, 55), (490, 55), (470, 66)]), GREY)
            b.rect(492, side * 78 - 14, 70, 28, ORANGE, INK, 2, 14)
            # Rotors, each in the colour of its spool
            b.poly(half([(128, 38), (158, 41), (152, fan), (124, fan)]), LOW, DARK, 2)
            for colour, hub, rows in ((LOW, lambda at: 48 + .09 * (at - 225), (232, 255, 278)),
                                      (HIGH, lambda at: 58 + .064 * (at - 345), (356, 377, 398, 419, 440, 461)),
                                      (HIGH, lambda at: 62, (604,)), (LOW, lambda at: 58 - .07 * (at - 640), (650, 684, 718))):
                for at in rows:
                    b.line(at, side * hub(at), at, side * (height(at) - 3), colour, 9 if at < 500 else 13, cap='butt')
            b.poly(half([(344, 16), (344, 32), (352, 58), (468, 66), (468, 50), (484, 28), (586, 28), (594, 63), (614, 63), (614, 16)]), HIGH, DARK, 2)
            b.poly(half(path + [(740, 121), (560, 122), (330, 119), (260, 113)]), STEEL, DARK, 2)
            if nacelle:
                lip = half([(125, fan + 3), (25, fan - 10), (0, fan + 3), (22, fan + 23), (80, fan + 34), (160, fan + 38)])
                rear = half([(420, fan + 35), (520, fan + 18), (650, fan - 24), (480, fan - 1), (330, fan + 3)])
                b.path(f'M{lip[0][0]} {lip[0][1]}' + smooth(lip) + ''.join(f'L{u} {v}' for u, v in rear) + 'Z', STEEL, DARK, 2)
            else:
                b.poly(half([(70, fan + 3), (340, fan + 3), (340, fan + 14), (70, fan + 14)]), STEEL, DARK, 2)
        # Low pressure shaft in one piece, from the spinner to the last turbine disc
        profile = [(128, 40), (165, 40), (225, 48), (288, 54), (288, 40), (294, 10), (632, 10), (640, 58), (728, 52), (728, 0)]
        b.poly([(736, -50), (770, -38), (835, 0), (770, 38), (736, 50)], GREY, DARK, 2)
        b.path('M128 -40Q82 -30 74 0Q82 30 128 40Z', LOW, DARK, 2)
        b.poly(profile + [(u, -v) for u, v in profile[::-1]], LOW, DARK, 2)
    return lambda along, up: (x + scale * along, y - scale * up)


@diagram('ATPL_021_124')
def pro_021_124(b, t):
    """Two flows and two spools: the wide cold stream goes round the core, the thin one through it."""
    axis = 410
    place = two_spool_engine(b, 176, axis, .96, 200)
    for side in (1, -1):
        stream = lambda *points: [place(along, side * up) for along, up in points]
        b.arrow(*place(-150, side * 122), *place(112, side * 122), BLUE, 30, size=62)
        b.curve(stream((178, 160), (330, 160), (480, 159), (650, 148), (805, 144)), BLUE, 30, 62)
        b.curve(stream((178, 74), (260, 74), (345, 76), (484, 76)), BLUE, 9, 26)
        b.curve(stream((572, 78), (620, 78), (720, 80), (790, 50), (880, 34)), ORANGE, 9, 30)

    top, bottom = 158, 676
    b.callout(30, top, t('Entrée d’air', 'Inlet'), place(8, 206), PALE, 32, 'start', 700)
    b.callout(place(140, 0)[0], top, t('Soufflante', 'Fan'), place(140, 188), LOW, 32, weight=700)
    b.callout(t(517, 480), top, t('Compresseurs', 'Compressors'), place(320, 90), INK, 32, weight=700)
    b.callout(t(728, 757), top, t('Chambre', 'Combustion chamber'), place(540, 84), ORANGE, 32, weight=700)
    b.callout(t(906, 1005), top, 'Turbines', place(630, 90), INK, 32, weight=700)
    b.lines(1085, place(0, 140)[1], t(('Flux', 'secondaire'), ('Secondary', 'flow')), 34, BLUE, weight=700, gap=1.1)
    b.lines(1105, axis, t(('Flux', 'primaire'), ('Primary', 'flow')), 34, ORANGE, weight=700, gap=1.1)
    b.callout(1085, 590, t('Tuyère', 'Nozzle'), place(800, -76), PALE, 32, weight=700)
    for x, colour, name in ((250, LOW, t('Corps BP', 'LP spool')), (520, HIGH, t('Corps HP', 'HP spool'))):
        b.rect(x, bottom - 15, 44, 30, colour, INK, 2, 6)
        b.text(x + 58, bottom, name, 34, colour, 'start', 700)


def blade(b, x, y, chord, slopes, colour):
    """Compressor blade seen from its tip; (x, y) is its leading edge, chord its length along the axis.

    slopes are those of the mean line at both edges, positive downwards. Returns its upper and lower faces.
    """
    first, last = slopes
    upper, lower = [], []
    for i in range(41):
        along = i / 40
        lean = first + (last - first) * along
        thick = 1.2 * chord * section(along, 0, .1)[1] / math.hypot(1, lean)
        u, v = x + chord * along, y + chord * along * (first + (last - first) * along / 2)
        upper.append((u + thick * lean, v - thick))
        lower.append((u - thick * lean, v + thick))
    b.poly(upper + lower[::-1], colour, DARK, 2)
    return upper, lower


def passage(b, above, under):
    """Channel between two neighbouring blades, with its width where it begins and where it ends."""
    roof, floor = above[1], under[0]
    across = lambda edge, face: min(range(len(face)), key=lambda i: math.dist(edge, face[i]))
    ends = []
    for at in (0, -1):
        one, other = across(roof[at], floor), across(floor[at], roof)
        ends.append((at % 41, one) if math.dist(roof[at], floor[one]) < math.dist(floor[at], roof[other]) else (other, at % 41))
    (r1, f1), (r2, f2) = ends
    b.poly(roof[r1:r2 + 1] + floor[f1:f2 + 1][::-1], AMBER, opacity=.35)
    for r, f in ends:
        b.measure(*floor[f], *roof[r], '', AMBER)
    return (roof[(r1 + r2) // 2][0] + floor[(f1 + f2) // 2][0]) / 2, (roof[(r1 + r2) // 2][1] + floor[(f1 + f2) // 2][1]) / 2


@diagram('ATPL_021_125')
def pro_021_125(b, t):
    """Rotor blades and stator vanes are curved in opposite ways: the air is dragged along, then straightened."""
    pitch, chord, first, second = 98, 165, 340, 675
    # Velocity triangle: blades going down at 1.19 times the axial speed turn the relative flow from 50° to 18°
    entry, leave = math.tan(math.radians(50)), math.tan(math.radians(18))
    swirl = entry - leave
    rotor = [blade(b, first, 305 + pitch * i, chord, (-entry, -leave), GREEN) for i in range(5)]
    stator = [blade(b, second, 229 + pitch * i, chord, (swirl, 0), STEEL) for i in range(5)]
    left, right = passage(b, *rotor[:2]), passage(b, *stator[:2])

    # Path of the air as seen from the casing: along the axis, dragged down by the rotor, straight again.
    # The three arrows have the same length: they show directions, and leave the change of speed to the questions.
    out, into = first + chord + 6, second
    reach = into - 34 - out
    length = reach * math.hypot(1, swirl)
    vane = [(into + chord * k / 8, 572 + chord * swirl * (k / 8 - k * k / 128)) for k in range(9)]
    level, leaving = vane[-1][1], 1012 - length / 2
    b.curve(vane + [(leaving, level)], BLUE, 6, dash='14 10')
    b.arrow(first - 14 - length, 354, first - 14, 354, BLUE, 16, size=42)
    b.arrow(out, 428, out + reach, 428 + swirl * reach, BLUE, 16, size=42)
    b.arrow(leaving, level, leaving + length, level, BLUE, 16, size=42)
    b.arrow(285, 420, 285, 690, GREEN, 30, size=66)

    b.text(first - 14 - length / 2, 306, 'Air', 36, BLUE, weight=700)
    b.text(first + chord / 2, 150, t('Rotor (tourne)', 'Rotor (rotates)'), 34, GREEN, weight=700)
    b.text(second + chord / 2, 150, t('Stator (fixe)', 'Stator (fixed)'), 34, STEEL, weight=700)
    b.lines(135, 555, t(('Sens de', 'rotation'), ('Direction', 'of rotation')), 34, GREEN, weight=700, gap=1.15)
    b.lines(590, 215, t(('Passage', 'divergent'), ('Divergent', 'passage')), 30, AMBER, weight=700, gap=1.15)
    for x, to in ((555, left), (625, right)):
        b.line(x, 252, *to, AMBER, 2.5)
        b.circle(*to, 5, AMBER)
    b.text(1012, level - 48, t('Vers l’étage suivant', 'To the next stage'), 30, BLUE, weight=700)


@diagram('ATPL_021_126')
def pro_021_126(b, t):
    """A thin stream enters by the nose and burns; four times as much air goes round the tube, then in by its holes."""
    axis, nose, dome, valve = 400, 292, 384, 610
    holes = (690, 780, 870)
    both = lambda points: [(x, axis + v) for x, v in points] + [(x, axis - v) for x, v in points[::-1]]
    case = [(30, 80), (150, 84), (272, 182), (900, 182), (978, 116), (1030, 108)]
    b.poly(both(case), COLD)
    b.add('<defs><linearGradient id="gases"><stop offset="0" stop-color="#ffc04a"/><stop offset=".35" stop-color="#ff9f5a"/><stop offset=".7" stop-color="#c9682f"/><stop offset="1" stop-color="#a8552a"/></linearGradient></defs>')
    b.poly(both([(dome, 112), (890, 112), (978, 104), (1030, 100)]), 'url(#gases)')
    for colour, reach, wide in (('#ffe066', 190, 74), ('#fffbe6', 120, 40)):
        b.path(f'M{dome + 8} {axis}C{dome + 40} {axis - 1.5 * wide} {dome + .7 * reach} {axis - 1.2 * wide} {dome + reach} {axis}C{dome + .7 * reach} {axis + 1.2 * wide} {dome + 40} {axis + 1.5 * wide} {dome + 8} {axis}Z', colour)
    for side in (1, -1):
        line = lambda points, colour, width: b.poly([(x, axis + side * v) for x, v in points], stroke=colour, width=width, closed=False)
        line(case, DARK, 20)
        line(case, STEEL, 15)
        line([(nose, 42), (dome, 116)], PALE, 9)
        edges = [dome - 4] + [x + dx for x in holes for dx in (-17, 17)] + [900]
        for x1, x2 in zip(edges[::2], edges[1::2]):
            b.line(x1, axis + side * 116, x2, axis + side * 116, PALE, 9, cap='butt')
        line([(898, 116), (978, 108), (1030, 104)], PALE, 9)
        line([(dome, 116), (dome, 66)], PALE, 9)
        # Secondary air: twice 36 wide against 18 for the primary air, a third of each stream through each hole
        for i, x in enumerate(holes):
            start, lane, level = 57 + 12 * (i - 1), 149 + 12 * (i - 1), lambda v: axis + side * v
            b.path(f'M112 {level(start)}C200 {level(start)} 205 {level(lane)} 300 {level(lane)}L{x - 24} {level(lane)}Q{x} {level(lane)} {x} {level(lane - 24)}L{x} {level(84)}', stroke=BLUE, width=12.4, cap='butt')
            b.poly([(x, level(56)), (x - 14, level(87)), (x + 14, level(87))], BLUE)
        # Primary air on either side of the injector, up to the swirl vanes
        b.curve([(40, axis + side * 4.5), (230, axis + side * 4.5), (290, axis + side * 18), (326, axis + side * 34), (362, axis + side * 36)], BLUE, 9, 28)
        for i in range(3):
            b.line(dome - 14, axis + side * (22 + 15 * i), dome + 14, axis + side * (31 + 15 * i), INK, 7)
        # Hot gases going back to the injector along the axis
        b.curve([(dome + x, axis + side * v) for x, v in ((52, 58), (92, 76), (140, 62), (148, 36), (112, 19), (44, 16))], '#8a3410', 7, 24)
    # Injector: its stem comes through the casing and the nose
    b.path(f'M334 {axis - 206}V{axis - 8}Q334 {axis} 344 {axis}H{dome - 6}', stroke=DARK, width=24, cap='butt')
    b.path(f'M334 {axis - 206}V{axis - 8}Q334 {axis} 344 {axis}H{dome - 8}', stroke=AMBER, width=18, cap='butt')
    b.poly([(dome - 12, axis - 13), (dome + 8, axis - 6), (dome + 8, axis + 6), (dome - 12, axis + 13)], AMBER, DARK, 2)
    # Drain valve at the lowest point of the casing, shut
    b.rect(valve - 13, axis + 170, 26, 76, COLD)
    for x in (valve - 15, valve + 15):
        b.line(x, axis + 180, x, axis + 246, STEEL, 5, cap='butt')
    b.poly([(valve - 24, axis + 198), (valve + 24, axis + 198), (valve - 24, axis + 236), (valve + 24, axis + 236)], INK, DARK, 2)
    b.arrow(930, axis, 1150, axis, ORANGE, 30, size=66)

    b.lines(30, 188, t(('Air secondaire', 'environ 80 %'), ('Secondary air', 'about 80 %')), 32, BLUE, 'start', 700, 1.15)
    b.line(170, 228, 170, 332, BLUE, 2.5)
    b.lines(30, 598, t(('Air primaire', 'environ 20 %'), ('Primary air', 'about 20 %')), 32, BLUE, 'start', 700, 1.15)
    b.line(76, 560, 76, axis + 8, BLUE, 2.5)
    b.callout(t(360, 370), 156, t('Injecteur', 'Fuel nozzle'), (334, axis - 200), AMBER, 32, weight=700)
    b.callout(740, 156, t('Tube à flamme', 'Flame tube'), (735, axis - 116), PALE, 32, weight=700)
    b.text(390, 668, t('Aubes de turbulence', 'Swirl vanes'), 32, INK, weight=700)
    b.line(330, 644, dome - 18, axis + 58, INK, 2.5)
    b.circle(dome - 18, axis + 58, 5, INK)
    b.callout(790, 668, t('Vanne de purge', 'Drain valve'), (valve + 14, axis + 226), INK, 32, weight=700)
    b.lines(1112, 262, t(('Vers la', 'turbine'), ('To the', 'turbine')), 34, ORANGE, weight=700, gap=1.15)


@diagram('ATPL_021_127')
def pro_021_127(b, t):
    """The high pressure spool turns the radial shaft, the gearbox and the accessories; the starter pushes the other way."""
    axis, drive, tooth, box = 332, 314, '#e9e2ff', 556
    place = two_spool_engine(b, 30, axis, 1.22, 150, nacelle=False)
    at = lambda points: [place(drive + along, up) for along, up in points]
    x = place(drive, 0)[0]
    # Gearbox cut open, and hollow strut that leads to it across both flows
    b.rect(290, box - 25, 640, 50, HOLLOW, STEEL, 6, 14)
    b.poly(at([(-14, -48), (14, -48), (14, -162), (-14, -162)]), HOLLOW)
    for side in (-14, 14):
        b.line(*place(drive + side, -48), *place(drive + side, -164), STEEL, 5, cap='butt')
    # Bevel gears: both cones have their apex on the axis, at the drive station
    for side in (1, -1):
        b.poly(at([(9, side * 16), (9, side * 23), (16, side * 41), (29, side * 41), (29, side * 30), (42, side * 30), (42, side * 16)]), tooth, DARK, 2)
    b.poly(at([(-9, -23), (9, -23), (16, -41), (16, -50), (-16, -50), (-16, -41)]), tooth, DARK, 2)
    for lean in (-.55, 0, .55):
        b.line(*place(drive + 9 * lean, -24), *place(drive + 16 * lean, -40), DARK, 3)
    # Power: down the shaft, along the box, out to the pumps and the generator; the starter is on the way in
    pumps, generator, starter = (530, 640, 750), 870, 345
    for along, colour in [(p, STEEL) for p in pumps + (generator,)] + [(starter, AMBER)]:
        b.rect(along - 40, 596, 80, 56, colour, DARK, 2, 12)
        b.rect(along - 11, 581, 22, 17, colour)
    b.path(f'M{x} {place(0, -50)[1]}V{box - 20}Q{x} {box} {x + 20} {box}H{generator - 20}Q{generator} {box} {generator} {box + 20}', stroke=HIGH, width=13, cap='butt')
    for along in pumps + (generator,):
        b.arrow(along, box + 5, along, 634, HIGH, 13, size=36)
    b.path(f'M{starter} 640V{box + 14}Q{starter} {box} {starter + 14} {box}H{x - 40}', stroke=AMBER, width=11, cap='butt')
    b.poly([(x - 12, box), (x - 42, box - 14), (x - 42, box + 14)], AMBER)

    b.callout(478, 158, t('Pignons coniques', 'Bevel gears'), place(drive + 21, 34), tooth, 30, 'start', 700)
    b.callout(775, 158, t('Corps haute pression', 'High-pressure spool'), place(604, 50), HIGH, 30, 'start', 700)
    b.callout(1170, 222, t('Corps BP', 'LP spool'), place(700, 40), LOW, 30, 'end', 700)
    b.callout(570, 504, t('Arbre radial', 'Radial shaft'), (x, 504), HIGH, 30, 'start', 700)
    b.lines(952, box, t(('Boîtier', 'd’accessoires'), ('Accessory', 'gearbox')), 30, STEEL, 'start', 700, 1.15)
    for along, colour, name in ((starter, AMBER, t('Démarreur', 'Starter')), (pumps[1], INK, t('Pompes', 'Pumps')), (generator, INK, t('Alternateur', 'Generator'))):
        b.text(along, 680, name, 30, colour, weight=700)
