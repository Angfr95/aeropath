"""Danger labels of packages, redrawn from the public models (RID/ADR 5.2.2.2, 49 CFR 172 subpart E).

A label is drawn from -100 to 100 in both directions. It carries no word: on a real one, the word may name the danger.
"""
import math
from .graphs import PLOT
from .pen import INK

# Printing colours of 49 CFR 172.407(d)(5): these colours are the information, the palette of the site does not apply.
RED, ORANGE, YELLOW, GREEN, BLUE, WHITE, BLACK = '#c8102e', '#ff8200', '#ffd100', '#007b5f', '#0072ce', '#ffffff', '#000000'
FRAME = 90   # half-diagonal of the line that runs 5 mm inside the edge
TONGUES = 'M2-84C-2-72-13-66-12-51C-17-55-19-61-17-69C-27-59-34-46-31-33C-29-21-20-13-9-12L10-12C23-14 32-24 32-37C32-49 25-56 21-65C21-58 19-53 13-50C15-62 9-75 2-84Z'   # outline of a flame that stands on y = -12
NAMES = {RED: ('rouge', 'red'), ORANGE: ('orange', 'orange'), YELLOW: ('jaune', 'yellow'), GREEN: ('vert', 'green'), BLUE: ('bleu', 'blue'), WHITE: ('blanc', 'white'), BLACK: ('noir', 'black')}


def _flame(pen, ink, ground):
    with pen.group('translate(0 -1) scale(.93)'):
        pen.path(TONGUES, ink)
        pen.path('M0-12C-12-15-16-25-11-37C-9-32-7-30-4-29C-5-38 0-44 4-51C4-42 14-36 13-25C12-18 7-14 0-12Z', ground)
    pen.line(-27, -5.5, 27, -5.5, ink, 4.5, cap='butt')


def _flame_on_circle(pen, ink, ground):
    with pen.group('translate(0 -19) scale(.76)'):
        pen.path(TONGUES, ink)
    pen.circle(0, -25, 14, ground, ink, 5)
    pen.line(-24, -5.5, 24, -5.5, ink, 4.5, cap='butt')


def _burst(pen, ink, ground):
    """A ball that bursts: uneven jets, longer to the right, and pieces thrown out."""
    x, y = -4, -34
    for degrees, reach, wide in ((-100, 40, 6), (-78, 34, 5), (-56, 34, 7), (-32, 32, 5), (-10, 42, 7), (12, 40, 5), (32, 34, 8), (56, 34, 6), (76, 44, 8), (94, 56, 6), (112, 50, 8), (-122, 36, 6)):
        a = math.radians(degrees)
        out, side = (math.sin(a), -math.cos(a)), (math.cos(a), math.sin(a))
        pen.poly([(x + out[0] * r + side[0] * w, y + out[1] * r + side[1] * w) for r, w in ((5, -3), (reach - 5, -wide / 2), (reach, 0), (reach - 8, wide / 2), (5, 3))], ink)
    for cx, cy, size in ((20, -59, 4), (62, -16, 4), (-52, -24, 4), (18, -8, 4), (-18, -8, 3.5), (52, -28, 3)):
        pen.poly([(cx - size, cy + size * .3), (cx - size * .2, cy - size), (cx + size, cy - size * .4), (cx + size * .5, cy + size)], ink)
    pen.circle(x, y, 17, ink, ground, 3)
    pen.poly([(x + 19, y - 13), (x + 9, y - 8), (x + 11, y - 2), (x - 1, y - 4), (x + 5, y + 3), (x - 4, y + 8), (x + 9, y + 7), (x + 12, y + 14), (x + 21, y + 5)], ground)


def _cylinder(pen, ink, ground):
    with pen.group('translate(-5 -34) rotate(-8)'):
        pen.path('M-38-9C-43-9-46-5-46 0C-46 5-43 9-38 9L20 9C28 9 30 4 36 4L36-4C30-4 28-9 20-9Z', ink)
        pen.rect(37.5, -6, 9, 12, ink, radius=2)


def _skull(pen, ink, ground):
    for side in (-1, 1):
        pen.line(-32 * side, -31, 32 * side, -9, ink, 6)
        for x, y in ((-33, -35), (-36, -29), (33, -5), (36, -11)):
            pen.circle(x * side, y, 4.4, ink)
    pen.path('M-20-57C-20-83 20-83 20-57C20-49 16-46 13-43L12-29C6-25-6-25-12-29L-13-43C-16-46-20-49-20-57Z', ink, ground, 2.5)
    for side in (-1, 1):
        pen.path(f'M{3.5 * side} -51C{4 * side} -60 {15 * side} -61 {14.5 * side} -52C{14 * side} -45 {5 * side} -45 {3.5 * side} -51Z', ground)
    pen.path('M0-47L-3.5-40L3.5-40Z', ground)
    for x in (-6, 0, 6):
        pen.line(x, -35, x, -29, ground, 1.8, cap='butt')


def _crescents(pen, ink, ground):
    turns = [math.radians(a) for a in (0, 120, 240)]
    at = lambda a, r: (r * math.sin(a), -r * math.cos(a))
    with pen.group('translate(0 -41) scale(1.32)'):
        for a in turns:
            pen.circle(*at(a, 11), 15, ink)
        for a in turns:
            pen.circle(*at(a, 15), 10.5, ground)
        clip = pen.clip(''.join('<circle cx="{:.2f}" cy="{:.2f}" r="9.4"/>'.format(*at(a, 15)) for a in turns))
        with pen.group(clip=clip):
            pen.circle(0, 0, 11, stroke=ink, width=3.6)
        for a in turns:
            pen.line(*at(a, 22), *at(a, 28), ground, 4, cap='butt')
            pen.line(*at(a + math.pi, 0), *at(a, 6), ground, 1.2, cap='butt')
        pen.circle(0, 0, 3, ground)


def _trefoil(pen, ink, ground):
    x, y, near, far = 0, -42, 9.5, 31
    for a in (30, 150, 270):
        p, q, r, s = ((x + d * math.sin(math.radians(b)), y - d * math.cos(math.radians(b))) for d, b in ((near, a), (far, a), (far, a + 60), (near, a + 60)))
        pen.path(f'M{p[0]:.1f} {p[1]:.1f}L{q[0]:.1f} {q[1]:.1f}A{far} {far} 0 0 1 {r[0]:.1f} {r[1]:.1f}L{s[0]:.1f} {s[1]:.1f}A{near} {near} 0 0 0 {p[0]:.1f} {p[1]:.1f}Z', ink)
    pen.circle(x, y, 6.2, ink)


def _spill(pen, ink, ground):
    """Two tubes pour a liquid on a bar of metal, on the left, and on a hand, on the right."""
    for side in (-1, 1):
        pen.line(7 * side, -66, 29 * side, -53, ink, 12)
        pen.line(8 * side, -65.4, 33 * side, -50.6, ground, 6.5, cap='butt')
        pen.line(20 * side, -56, 33 * side, -48.4, ink, 4, cap='butt')
        x, y = 33 * side, -38
        pen.path(f'M{x} {y - 7}C{x + 3} {y - 1} {x + 5} {y + 1} {x + 5} {y + 3}A5 5 0 0 1 {x - 5} {y + 3}C{x - 5} {y + 1} {x - 3} {y - 1} {x} {y - 7}Z', ink)
    for x, y in ((-49, -24), (-19, -24), (43, -29), (20, -28)):
        pen.path(f'M{x} {y}c-4-3 4-6 0-10', stroke=ink, width=2.6)
    pen.rect(-70, -18, 56, 12, ink)
    pen.path('M-44-19C-42-9-37-14-34-10C-31-14-26-9-23-19Z', ground)
    pen.path('M77-5L77-19L66-24C58-30 50-28 44-25C41-14 37-20 33-16C30-20 27-17 25-24L14-23.5C8-23 8-17 14-17L10-17C4-16.5 4-11 10-11L14-11C9-10 10-5 15-5Z', ink)
    for x, y in ((13, -17), (13, -11)):
        pen.line(x, y, 44, y, ground, 1.8, cap='butt')


def _batteries(pen, ink):
    """In the lower half: whole batteries, and a broken one that burns."""
    pen.rect(-37, 14, 13, 31, ink)
    pen.rect(-33.5, 10, 6, 4, ink)
    pen.rect(-22, 23, 10, 22, ink)
    pen.rect(-19.5, 19.5, 5, 4, ink)
    pen.rect(-10, 21, 14, 24, ink)
    pen.rect(-8, 17.5, 3.5, 4, ink)
    pen.rect(-1.5, 17.5, 3.5, 4, ink)
    pen.path('M7 32L21 32L17 36L22 39L18 45L7 45Z', ink)
    pen.path('M25 32L38 32L38 45L22 45L26 39L21 36Z', ink)
    with pen.group('translate(23 37) scale(.3)'):
        pen.path(TONGUES, ink)


FLAME, SKULL, TREFOIL = (_flame, 'une flamme', 'a flame'), (_skull, 'une tête de mort sur deux os croisés', 'a skull and crossbones'), (_trefoil, 'un trèfle à trois pales', 'a three-bladed trefoil')
STRIPES = None, 'sept rayures verticales noires en haut', 'seven vertical black stripes at the top'
# code: background above, below, colour of the symbol, symbol with its description, figure at the bottom
LABELS = {
    '1': (ORANGE, ORANGE, BLACK, (_burst, 'une boule qui vole en éclats', 'a ball flying to pieces'), '1'),
    '2.1': (RED, RED, WHITE, FLAME, '2'), '2.2': (GREEN, GREEN, WHITE, (_cylinder, 'une bouteille à col étroit, couchée', 'a narrow-necked bottle lying down'), '2'), '2.3': (WHITE, WHITE, BLACK, SKULL, '2'),
    '3': (RED, RED, WHITE, FLAME, '3'),
    '4.1': (WHITE, WHITE, BLACK, (_flame, 'une flamme, sur sept rayures verticales rouges', 'a flame, over seven vertical red stripes'), '4'), '4.2': (WHITE, RED, BLACK, FLAME, '4'), '4.3': (BLUE, BLUE, WHITE, FLAME, '4'),
    '5.1': (YELLOW, YELLOW, BLACK, (_flame_on_circle, 'une flamme au-dessus d’un cercle', 'a flame over a circle'), '5.1'), '5.2': (RED, YELLOW, WHITE, FLAME, '5.2'),
    '6.1': (WHITE, WHITE, BLACK, SKULL, '6'), '6.2': (WHITE, WHITE, BLACK, (_crescents, 'trois croissants sur un cercle', 'three crescents over a circle'), '6'),
    '7I': (WHITE, WHITE, BLACK, TREFOIL, '7'), '7II': (YELLOW, WHITE, BLACK, TREFOIL, '7'), '7III': (YELLOW, WHITE, BLACK, TREFOIL, '7'),
    '8': (WHITE, BLACK, BLACK, (_spill, 'deux tubes qui versent un liquide sur une barre et sur une main', 'two tubes pouring a liquid onto a bar and onto a hand'), '8'),
    '9': (WHITE, WHITE, BLACK, STRIPES, '9'),
    '9A': (WHITE, WHITE, BLACK, (None, STRIPES[1] + ', un groupe de piles en bas, dont une cassée qui brûle', STRIPES[2] + ', a group of batteries below, one of them broken and burning'), '9'),
}
TWINS = {'2.1', '3'}, {'2.3', '6.1'}   # the same label but for the figure
CARGO = 'cargo_only'


def _stripes(pen, colour, places, half, below):
    """Vertical stripes cut by the edges of the label, down to the middle or to the lower edges."""
    for middle in places:
        xs = [middle - half, *([0] if middle == 0 else []), middle + half]
        top = [(x, abs(x) - 100) for x in xs]
        pen.poly(top + ([(x, 100 - abs(x)) for x in reversed(xs)] if below else [(xs[-1], 0), (xs[0], 0)]), colour)


def _diamond(pen, code, numbers):
    upper, lower, ink, (symbol, *_), figure = LABELS[code]
    foot = WHITE if lower in (GREEN, BLUE, BLACK) or lower == upper == RED else BLACK   # colour of the figure and of the line around it
    pen.poly([(0, -100), (100, 0), (0, 100), (-100, 0)], WHITE, INK, 6)
    if lower != BLACK:   # one piece where both halves have the same colour: two would show a seam
        pen.poly([(0, -100), (100, 0), (0, 100), (-100, 0)], lower)
    else:
        pen.poly([(FRAME, 0), (0, FRAME), (-FRAME, 0)], lower)
    if upper != lower:
        edge = FRAME if code in ('7II', '7III') else 100   # the colour stops at the inner line where the rules ask for a white border
        pen.poly([(-edge, 0), (0, -edge), (edge, 0)], upper)
    if code == '4.1':
        _stripes(pen, RED, [i * 400 / 15 for i in range(-3, 4)], 100 / 15, True)
    if code in ('9', '9A'):
        _stripes(pen, BLACK, [i * 400 / 13 for i in range(-3, 4)], 100 / 13, False)
    pen.poly([(-FRAME, 0), (0, -FRAME), (FRAME, 0)], stroke=ink, width=2.2, closed=False)
    pen.poly([(FRAME, 0), (0, FRAME), (-FRAME, 0)], stroke=foot, width=2.2, closed=False)
    if symbol:
        symbol(pen, ink, upper)
    if code == '9A':
        _batteries(pen, ink)
    if code[0] == '7':
        _category(pen, len(code) - 1)
    if numbers:
        pen.text(0, 65 if len(figure) == 1 else 57, figure, 26, foot, weight=700, halo=WHITE if code == '4.1' else None)
        if figure == '9':
            pen.line(-8, 78, 8, 78, foot, 2.2, cap='butt')


def _category(pen, bars):
    """Lower half of a class 7 label: red bars of the category, lines to fill in, and the box of the transport index on yellow labels."""
    pen.line(-FRAME, 0, FRAME, 0, BLACK, 2.2, cap='butt')
    for i in range(bars):
        x = (i - (bars - 1) / 2) * 11
        pen.poly([(x - 2.8, 6), (x + 2.8, 6), (x + 2.8, 23), (x - 2.8, 23)], RED)
    for y in (29, 35):
        pen.line(-48, y, 48, y, BLACK, 1.2, dash='2 2', cap='butt')
    if bars > 1:
        pen.rect(-20, 39, 40, 13, stroke=BLACK, width=1.8)


def _cargo(pen):
    """Rectangular handling label: packages in front of a freighter with its nose open; bars stand for the two lines of text."""
    box = lambda x, y: [(-x, -y), (x, -y), (x, y), (-x, y)]
    pen.poly(box(85, 78), ORANGE, INK, 6)
    pen.poly(box(79, 72), stroke=BLACK, width=4)
    # freighter seen from the side: fuselage, fin, wing, nose hinged upwards
    pen.path('M-24-24C-24-32-20-36-12-36L44-36L60-62L73-62L69-30L73-22C62-12 48-8 30-8L-12-8C-20-8-24-14-24-24Z', BLACK)
    pen.path('M-26-38C-30-52-46-60-58-56C-56-46-44-36-28-34Z', BLACK)
    pen.path('M-23-24C-23-31-20-34-16-34L-16-10C-20-10-23-15-23-24Z', ORANGE)
    pen.path('M8-14L30-14L58 6L48 6Z', BLACK, ORANGE, 2.5)
    pen.circle(24, 1, 6, BLACK, ORANGE, 2)
    for x in range(-6, 50, 9):
        pen.rect(x, -28, 4, 5, ORANGE)
    for x in (-8, 40):
        pen.line(x, -8, x, 3, BLACK, 3)
        pen.circle(x, 5, 4.5, BLACK)
    # packages on a trolley
    for x, y, w, h in ((-68, 6, 26, 24), (-41, 6, 26, 24), (-56, -19, 28, 24)):
        pen.rect(x, y, w, h, ORANGE, BLACK, 3.4)
        cx, cy = x + w / 2, y + h / 2
        pen.poly([(cx, cy - 7), (cx + 7, cy), (cx, cy + 7), (cx - 7, cy)], BLACK)
    pen.line(-72, 34, -6, 34, BLACK, 5)
    for x in (-60, -22):
        pen.circle(x, 41, 5, BLACK)
    pen.rect(-79, 50, 158, 22, BLACK)
    for x, w in ((-66, 38), (-22, 12), (-4, 40), (42, 24)):
        pen.rect(x, 57.5, w, 7, ORANGE)


def _read(p):
    """Codes, letters and choice of the figures; every slip of an author is refused here."""
    if unknown := set(p) - {'labels', 'names', 'numbers', 'source', 'source_en'}:
        raise ValueError(f'hazard: unknown key {", ".join(sorted(unknown))}; allowed: labels, names, numbers')
    codes, names, numbers = p.get('labels'), p.get('names'), p.get('numbers', True)
    if not isinstance(codes, list) or not 1 <= len(codes) <= 4:
        raise ValueError('hazard: "labels" is a list of one to four labels')
    if wrong := [code for code in codes if code not in (*LABELS, CARGO)]:
        raise ValueError(f'hazard: unknown label {wrong[0]!r}; allowed: {", ".join((*LABELS, CARGO))}')
    if len(set(codes)) < len(codes):
        raise ValueError('hazard: the same label is given twice')
    if names is not None:
        if not isinstance(names, list) or len(names) != len(codes):
            raise ValueError('hazard: give as many names as labels')
        if wrong := [name for name in names if not (isinstance(name, str) and len(name) == 1 and name.isalpha())]:
            raise ValueError(f'hazard: a name is one letter, never the danger (got {wrong[0]!r})')
        if len(set(names)) < len(names):
            raise ValueError('hazard: every label needs its own letter')
    if type(numbers) is not bool:
        raise ValueError(f'hazard: "numbers" is true or false (got {numbers!r})')
    if not numbers and (pair := next((sorted(pair) for pair in TWINS if pair <= set(codes)), None)):
        raise ValueError(f'hazard: only their figures tell the labels {" and ".join(pair)} apart: keep the numbers')
    return codes, names, numbers


def describe(p, lang='fr'):
    """Replacement text of the figure: colours and symbols, never the danger."""
    codes, names, numbers = _read(p)
    english = lang != 'fr'
    said = []
    for code in codes:
        if code == CARGO:
            said.append('orange and black rectangle, an aircraft with its nose open and packages on a trolley' if english else 'rectangle orange et noir, un avion au nez ouvert et des colis sur un chariot')
            continue
        upper, lower, ink, symbol, figure = LABELS[code]
        above, below, colour = NAMES[upper][english], NAMES[lower][english], NAMES[ink][english]
        ground = above if upper == lower else f'{above} at the top and {below} at the bottom' if english else f'{above} en haut et {below} en bas'
        bars = len(code) - 1 if code[0] == '7' else 0
        shape = (f'{ground} diamond' if upper == lower else f'diamond, {ground}') if english else f'losange {ground}'
        mark = '' if code[0] == '9' else f'{colour} symbol: ' if english else f'symbole {colour} : '   # stripes tell their own colour
        said.append(f'{shape}, {mark}{symbol[1 + english]}')
        if bars:
            said[-1] += (f', {bars} red bar{"s" * (bars > 1)}' if english else f', {bars} barre{"s" * (bars > 1)} rouge{"s" * (bars > 1)}')
        if numbers:
            said[-1] += f', number {figure} at the bottom' if english else f', chiffre {figure} en bas'
    if names:
        return ('Appendix: ' if english else 'Annexe : ') + ('; ' if english else ' ; ').join(f'{name}, {text}' for name, text in zip(names, said))
    return ('Appendix: ' if english else 'Annexe : ') + ('; ' if english else ' ; ').join(said)


def hazard(pen, p, t):
    """One to three labels in a row, or two rows of two, each with its letter below; the same picture in both languages."""
    codes, names, numbers = _read(p)
    columns = 2 if len(codes) == 4 else len(codes)
    rows = -(-len(codes) // columns)
    high = 243 if names else 214
    width, height = columns * 226 + 14, rows * high + 10
    pen.rect(-width / 2, -height / 2, width, height, PLOT, radius=8)
    for i, code in enumerate(codes):
        x, y = (i % columns - (columns - 1) / 2) * 226, (i // columns - (rows - 1) / 2) * high - (17 if names else 0)
        with pen.group(f'translate({x:.1f} {y:.1f})'):
            _cargo(pen) if code == CARGO else _diamond(pen, code, numbers)
        if names:
            pen.marker(x, y + 119, names[i], r=15)
    return width, height
