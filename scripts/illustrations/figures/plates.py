"""Course plates: a part, an organ or a situation that words alone do not show.

plate(pen, {'name': …}, t) draws one of PLATES on a sheet of 1140 × 646 units centred on the origin,
which the standard canvas shows at full size: a text of 26 units is 26 pixels high.
"""
import math

from .pen import AMBER, CYAN, DARK, GREEN, GREY, INK, MUTED, PURPLE, RED, polar, smooth

BLUE, PALE_BLUE, ORANGE = '#4a8ff0', '#8fc0ff', '#ff9f5a'
PANEL, EDGE, GROUND, SEA = '#14253b', '#4b688a', '#4a5a37', '#1d4e86'
SKIN, GLASS = '#c3cfdc', '#5f86ad'
SHEET, BACK = (1140, 646), '#0d1b30'   # natural size; colour of the canvas behind a label that crosses a line


# Labels

def _callout(pen, x, y, value, to, color=INK, size=28, anchor='middle', weight=700):
    """Label joined to the thing it names by a thin line ending in a dot."""
    width = len(value) * size * .54
    left = x - (width / 2 if anchor == 'middle' else width if anchor == 'end' else 0)
    dx, dy = to[0] - x, to[1] - y
    if abs(dy) > size * .8:
        start = min(max(to[0], left + 10), left + width - 10), y + math.copysign(size * .75, dy)
    else:
        start = (left + width + 8 if dx > 0 else left - 8), y
    pen.line(*start, *to, color, 2.5)
    pen.circle(*to, 5, color, DARK, 1)
    pen.text(x, y, value, size, color, anchor, weight)


def _measure(pen, x1, y1, x2, y2, color=AMBER, width=4):
    """Double arrow between two points."""
    middle = (x1 + x2) / 2, (y1 + y2) / 2
    pen.arrow(*middle, x1, y1, color, width, size=16)
    pen.arrow(*middle, x2, y2, color, width, size=16)


def _curve(pen, points, color, width=5, head=0, dash=None):
    """Smooth line through the points; head is the size of the arrowhead on the last one, if any."""
    points = list(points)
    if head:
        (x1, y1), (x2, y2) = points[-2:]
        angle = math.atan2(y2 - y1, x2 - x1)
        points[-1] = x2 - .7 * head * math.cos(angle), y2 - .7 * head * math.sin(angle)
        pen.poly([(x2, y2)] + [(x2 - head * math.cos(angle + side), y2 - head * math.sin(angle + side)) for side in (.42, -.42)], color)
    pen.path(f'M{points[0][0]:.1f} {points[0][1]:.1f}' + smooth(points), stroke=color, width=width, dash=dash, cap='butt' if head else 'round')


def _side_aeroplane(pen, x, y, scale=1, turn=0, color=INK):
    """Light aeroplane seen from the side, nose to the right, wheels 40 below (x, y); positive turn = nose up."""
    with pen.group(f'translate({x:.1f} {y:.1f}) rotate({-turn}) scale({scale})'):
        for wheel, top in ((62, 12), (4, 16)):
            pen.line(wheel, top, wheel, 32, color, 4)
            pen.circle(wheel, 33, 7, DARK, color, 3)
        pen.path('M-108-10C-70-16-46-18-30-20C-20-38 18-40 34-19C54-17 78-15 88-8Q93 1 88 9C76 17 40 20 10 20C-20 20-70 6-108-3Z', color)
        pen.path('M-108-8L-120-46Q-110-50-100-46L-78-13Z', color)
        pen.path('M-20-20C-12-33 12-34 24-19Z', '#2b4a6b')
        pen.path('M-34 12Q4 4 44 13Q10 22-34 12Z', '#9db2c8', DARK, 1.5)


# Solids: x forward, y to the left, z up, in metres; a face is (points, colour, a point inside the solid)

def _dot(a, b):
    return sum(p * q for p, q in zip(a, b))


def _minus(a, b):
    return tuple(p - q for p, q in zip(a, b))


def _unit(v):
    length = math.hypot(*v) or 1
    return tuple(c / length for c in v)


def _between(a, b, share):
    return tuple(p + (q - p) * share for p, q in zip(a, b))


class _View:
    """Solids seen from far away: the canvas shows `origin` at `centre`, turned by the azimuth and seen from above."""

    def __init__(self, azimuth, elevation, scale, origin=(0, 0, 0), centre=(0, 0)):
        a, e = math.radians(azimuth), math.radians(elevation)
        self.right = math.cos(a), math.sin(a), 0
        self.up = -math.sin(a) * math.sin(e), math.cos(a) * math.sin(e), math.cos(e)
        self.away = -math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), -math.sin(e)
        self.light = _unit(tuple(.8 * u - .6 * w - .35 * r for r, u, w in zip(self.right, self.up, self.away)))
        self.scale, self.origin, self.centre = scale, origin, centre

    def at(self, *point):
        """Canvas position of a point of the solid."""
        shift = _minus(point, self.origin)
        return self.centre[0] + self.scale * _dot(shift, self.right), self.centre[1] - self.scale * _dot(shift, self.up)

    def draw(self, pen, faces):
        """Paint the faces turned towards the reader, the farthest first, darker when they turn away from the light."""
        shown = []
        for points, color, inside in faces:
            middle = tuple(sum(axis) / len(points) for axis in zip(*points))
            a, b = _minus(points[2], points[0]), _minus(points[3 % len(points)], points[1])
            normal = _unit((a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]))
            if _dot(normal, _minus(middle, inside)) < 0:
                normal = tuple(-c for c in normal)
            if _dot(normal, self.away) < .02:
                shown.append((_dot(middle, self.away), points, _shaded(color, .58 + .42 * max(0, _dot(normal, self.light)))))
        for _, points, color in sorted(shown, key=lambda face: -face[0]):
            outline = 'L'.join('%.1f %.1f' % self.at(*point) for point in points)
            pen.add(f'<path d="M{outline}Z" fill="{color}" stroke="{color}" stroke-width=".8"/>')


def _shaded(color, light):
    return '#' + ''.join(f'{int(int(color[i:i + 2], 16) * light):02x}' for i in (1, 3, 5))


def _loft(sections, color, sides=12):
    """Rounded body through sections (x, half width, bottom, top), closed at both ends."""
    def rim(x, half, low, high):
        return [(x, half * math.sin(2 * math.pi * i / sides), (low + high) / 2 + (high - low) / 2 * math.cos(2 * math.pi * i / sides)) for i in range(sides)]
    axis = [(x, 0, (low + high) / 2) for x, _, low, high in sections]
    rims, faces = [rim(*section) for section in sections], []
    for k in range(len(rims) - 1):
        a, b, inside = rims[k], rims[k + 1], _between(axis[k], axis[k + 1], .5)
        faces += [([a[i], a[(i + 1) % sides], b[(i + 1) % sides], b[i]], color, inside) for i in range(sides)]
    return faces + [(rims[0], color, axis[1]), (rims[-1], color, axis[-2])]


def _surface(root, tip, thickness, up, color, spans, chords=(0, .06, .3, .62, .8, 1)):
    """Wing, tailplane or fin from its (leading, trailing) edges at root and tip; color(span, chord) paints each part."""
    def skin(span, chord, side):
        lead, trail = _between(root[0], tip[0], span), _between(root[1], tip[1], span)
        height = side * thickness * 3.2 * (math.sqrt(chord) - chord) * math.dist(lead, trail)
        return tuple(p + height * u for p, u in zip(_between(lead, trail, chord), up))
    faces = []
    for s1, s2 in zip(spans, spans[1:]):
        for c1, c2 in zip(chords, chords[1:]):
            inside = skin((s1 + s2) / 2, (c1 + c2) / 2, 0)
            faces += [([skin(s1, c1, side), skin(s2, c1, side), skin(s2, c2, side), skin(s1, c2, side)], color((s1 + s2) / 2, (c1 + c2) / 2), inside) for side in (1, -1)]
    end = [skin(1, c, 1) for c in chords] + [skin(1, c, -1) for c in chords[::-1]]
    return faces + [(end, color(1, 0), skin(.5, .5, 0))]


def _rod(start, end, radius, color):
    """Square bar between two points."""
    along = _unit(_minus(end, start))
    side = _unit((-along[2], 0, along[0])) if abs(along[1]) < .9 else (1, 0, 0)
    other = along[1] * side[2] - along[2] * side[1], along[2] * side[0] - along[0] * side[2], along[0] * side[1] - along[1] * side[0]
    corners = [tuple(radius * (p * m + q * n) for p, q in zip(side, other)) for m, n in ((1, 1), (1, -1), (-1, -1), (-1, 1))]
    shift = lambda point, by: tuple(p + b for p, b in zip(point, by))
    middle = _between(start, end, .5)
    ends = [([shift(point, c) for c in corners], color, middle) for point in (start, end)]
    return ends + [([shift(start, corners[i]), shift(end, corners[i]), shift(end, corners[i - 1]), shift(start, corners[i - 1])], color, middle) for i in range(4)]


def _wheel(x, y, z, radius, color='#39434f', half=.07, sides=14):
    rim = [(x + radius * math.sin(2 * math.pi * i / sides), z + radius * math.cos(2 * math.pi * i / sides)) for i in range(sides)]
    sidewalls = [([(px, y + shift, pz) for px, pz in rim], '#8a97a5', (x, y, z)) for shift in (-half, half)]
    return sidewalls + [([(*rim[i][:1], y - half, rim[i][1]), (rim[i][0], y + half, rim[i][1]), (rim[i - 1][0], y + half, rim[i - 1][1]), (rim[i - 1][0], y - half, rim[i - 1][1])], color, (x, y, z)) for i in range(sides)]


BODY = [(2.0, .3, -.3, .3), (1.75, .46, -.46, .42), (.9, .54, -.55, .5), (.1, .58, -.58, .55), (-.6, .58, -.56, .56), (-1.3, .56, -.52, .55), (-1.8, .48, -.42, .51), (-2.4, .38, -.3, .46), (-3.7, .22, -.06, .4), (-5.0, .07, .14, .36)]


def _tail(kind, fixed, moving, tab=None):
    """Tail unit of a light aeroplane: 'classic', 'all_moving', 't' or 'v'."""
    hinge = lambda span, chord: moving if chord > .62 else fixed
    trimmed = lambda span, chord: tab if tab and chord > .8 and .25 < span < .62 else hinge(span, chord)
    paint = (lambda span, chord: moving) if kind == 'all_moving' else trimmed
    height, gap, faces = 1.8 if kind == 't' else .28, 0 if kind == 't' else .09, []
    for side in (1, -1):
        root, tip = [(-4.05, gap * side, height), (-5.15, gap * side, height)], [(-4.35, 1.75 * side, height), (-5.15, 1.75 * side, height)]
        up = 0, 0, 1
        if kind == 'v':
            tip = [(x, 1.32 * side, height + 1.15) for x, *_ in tip]
            up = _unit((0, -1.15 * side, 1.32))
        faces += _surface(root, tip, .1, up, paint if side == 1 or kind == 'all_moving' else hinge, (0, .25, .45, .62, .82, 1))
    if kind != 'v':
        faces += _surface([(-3.75, 0, .3), (-5.1, 0, .3)], [(-4.45, 0, 1.8), (-5.1, 0, 1.8)], .09, (0, 1, 0), hinge, (0, .2, .45, .7, 1))
    return faces


# Plates

def _airframe(pen, t):
    """One light aeroplane, one colour for each group of parts."""
    wing, tail, gear = BLUE, PURPLE, GREEN
    view = _View(148, 27, 92, (-1.2, 0, 0), (-110, -10))
    faces = _loft(BODY, SKIN) + _loft([(.75, .2, .42, .52), (.2, .42, .4, .95), (-.8, .44, .4, 1.0), (-1.7, .3, .4, .62)], GLASS)
    faces += _loft([(2.35, .02, -.02, .02), (2.2, .16, -.16, .16), (2.0, .22, -.22, .22)], SKIN)
    aileron = lambda span, chord: AMBER if chord > .8 and .6 < span < .96 else wing
    for side in (1, -1):
        faces += _surface([(.55, .46 * side, -.42), (-1.05, .46 * side, -.42)], [(.3, 4.7 * side, .02), (-.85, 4.7 * side, .02)], .13, (0, 0, 1), aileron, (0, .15, .3, .45, .6, .78, .96, 1))
        faces += _rod((-.6, 1.25 * side, -.4), (-.7, 1.25 * side, -1.05), .05, gear) + _wheel(-.7, 1.25 * side, -1.15, .24, gear)
    faces += _rod((1.45, 0, -.4), (1.5, 0, -1.05), .05, gear) + _wheel(1.5, 0, -1.15, .22, gear) + _tail('classic', tail, AMBER)
    faces += _rod((2.12, .1, .1), (2.12, .75, .72), .05, SKIN) + _rod((2.12, -.1, -.1), (2.12, -.75, -.72), .05, SKIN)
    view.draw(pen, faces)
    _callout(pen, 60, 278, t('voilure', 'wings'), view.at(-.1, 2.7, -.08), PALE_BLUE, 34)
    _callout(pen, -80, -220, 'fuselage', view.at(-2.5, 0, .45), SKIN, 34)
    _callout(pen, 80, -285, t('empennage', 'tail unit'), view.at(-4.3, 0, 1.3), PURPLE, 34)
    _callout(pen, -390, 262, t('train', 'landing gear'), view.at(1.5, 0, -1.15), GREEN, 34)
    for y, value, to in ((-150, t('gouverne de direction', 'rudder'), (-4.98, 0, 1.1)), (0, t('gouverne de profondeur', 'elevator'), (-4.95, 1.3, .28)), (180, t('aileron', 'aileron'), (-.85, 3.7, -.05))):
        _callout(pen, 560, y, value, view.at(*to), AMBER, 28, 'end')
    pen.text(560, 285, t('En jaune : les gouvernes', 'In yellow: the control surfaces'), 28, AMBER, 'end')
    return SHEET


def _tail_unit(pen, t):
    """Fixed surfaces in blue, moving ones in yellow: first the usual tail, then its three variants."""
    def show(kind, scale, centre, tab=None):
        view = _View(-72 if kind == 'v' else -58, 14 if kind == 'v' else 24, scale, (-4.3, 0, .5), centre)
        view.draw(pen, _loft([section for section in BODY if section[0] < (-1.5 if tab else -2)], SKIN) + _tail(kind, BLUE, AMBER, tab))
        return view
    view = show('classic', 172, (-235, 20), GREEN)
    _callout(pen, -90, -210, t('dérive', 'fin'), view.at(-4.55, 0, 1.4), PALE_BLUE, 32)
    _callout(pen, -548, -160, t('plan fixe', 'tailplane'), view.at(-4.45, 1.2, .33), PALE_BLUE, 32, 'start')
    _callout(pen, -548, 285, t('compensateur', 'trim tab'), view.at(-5.08, .8, .28), GREEN, 32, 'start')
    _callout(pen, -130, 235, t('gouverne de profondeur', 'elevator'), view.at(-4.95, -.6, .28), AMBER, 32)
    _callout(pen, -548, -235, t('gouverne de direction', 'rudder'), view.at(-5.0, 0, 1.2), AMBER, 32, 'start')
    pen.line(150, -300, 150, 300, EDGE, 2)
    for kind, y, name, detail in (
            ('all_moving', -205, t('monobloc', 'all-moving'), t(('tout le plan', 'pivote'), ('the whole', 'surface pivots'))),
            ('t', 25, t('en T', 'T-tail'), t(('plan en haut', 'de la dérive'), ('tailplane on', 'top of the fin'))),
            ('v', 225, t('en V', 'V-tail'), t(('deux plans', 'inclinés'), ('two inclined', 'surfaces')))):
        show(kind, 62, (285, y))
        pen.text(400, y - 45, name, 32, INK, 'start', 700)
        for i, line in enumerate(detail):
            pen.text(400, y - 8 + 32 * i, line, 25, MUTED, 'start')
    return SHEET


def _semi_monocoque(pen, t):
    """Rear fuselage half stripped of its skin: frames across, stringers and longerons along."""
    view = _View(-38, 20, 150, (2.6, 0, 0), (0, -10))
    sides, length = 16, 5.2
    radius = lambda x: 1.35 - .11 * x
    spot = lambda x, i, grow=1: view.at(x, grow * radius(x) * math.sin(2 * math.pi * i / sides), grow * radius(x) * math.cos(2 * math.pi * i / sides))
    longerons, covered = (2, 6, 10, 14), 3
    stations = [length * i / 6 for i in range(7)]
    far = [i for i in range(sides) if _dot((0, math.sin(2 * math.pi * i / sides), math.cos(2 * math.pi * i / sides)), view.away) > 0]

    def bars(k, wanted):
        for i in wanted:
            thick = i in longerons
            pen.line(*spot(stations[k], i), *spot(stations[k + 1], i), AMBER if thick else GREEN, 11 if thick else 5, cap='butt')

    def frame(k):
        ring = [spot(stations[k], i / 2, .95) for i in range(2 * sides)]
        pen.poly(ring, stroke=DARK, width=20)
        pen.poly(ring, stroke=CYAN, width=15)

    for k in reversed(range(len(stations) - 1)):
        frame(k + 1)
        if k >= covered:
            continue
        bars(k, far)
        bars(k, [i for i in range(sides) if i not in far])
    frame(0)
    skin = [([(x, 1.03 * radius(x) * math.sin(2 * math.pi * i / 24), 1.03 * radius(x) * math.cos(2 * math.pi * i / 24)) for x, i in ((a, j), (b, j), (b, j + 1), (a, j + 1))], SKIN, ((a + b) / 2, 0, 0))
            for a, b in zip(stations[covered:], stations[covered + 1:]) for j in range(24)]
    view.draw(pen, skin)
    pen.text(-548, -235, t('couple (cadre)', 'frame'), 34, CYAN, 'start', 700)
    _callout(pen, -548, -195, t('donne la forme', 'gives the shape'), spot(0, 14.6, .95), CYAN, 27, 'start', 400)
    pen.text(170, -290, t('revêtement travaillant', 'stressed skin'), 34, SKIN, 'start', 700)
    _callout(pen, 170, -250, t('prend sa part de l’effort', 'takes its share of the load'), spot(4.4, 1, 1.03), SKIN, 27, 'start', 400)
    _callout(pen, 60, 225, t('longeron', 'longeron'), spot(stations[2] + .5, 10), AMBER, 34, 'start')
    _callout(pen, 350, 225, t('lisse', 'stringer'), spot(stations[2] + .45, 11), GREEN, 34, 'start')
    pen.text(60, 270, t('empêchent la peau de se plisser', 'keep the skin from buckling'), 27, INK, 'start')
    return SHEET


def _eye(pen, t):
    """Right eye cut level and seen from above, 19 units per millimetre: the blind spot sits where the 15° ray lands."""
    mm, left = 19, -235
    at = lambda x, y=0: (left + x * mm, y * mm)
    centre, radius, node = 12.5, 11.5, 7.0
    rim = lambda angle, grow=0: at(centre + (radius + grow) * math.cos(math.radians(angle)), (radius + grow) * math.sin(math.radians(angle)))
    slope = math.radians(15)
    near = node - centre   # the ray leaves the nodal point 15° downwards and meets the retina at `reach`
    reach = -near * math.cos(slope) + math.sqrt((near * math.cos(slope)) ** 2 - near ** 2 + radius ** 2)
    disc = node + reach * math.cos(slope), reach * math.sin(slope)
    place = math.degrees(math.atan2(disc[1], disc[0] - centre))
    beyond = lambda along, away=0: at(centre + (radius + along) * math.cos(math.radians(place)) - away * math.sin(math.radians(place)), (radius + along) * math.sin(math.radians(place)) + away * math.cos(math.radians(place)))

    pen.poly([beyond(0, -1.5), beyond(4, -1.3), beyond(4, 1.3), beyond(0, 1.5)], ORANGE, DARK, 2)
    pen.poly([rim(a) for a in range(-146, 147, 4)], '#22456b')
    front, back = at(3, -6.4), at(3, 6.4)
    bulge = f'M{front[0]:.1f} {front[1]:.1f}C{at(-1)[0]:.1f} {at(0, -3.4)[1]:.1f} {at(-1)[0]:.1f} {at(0, 3.4)[1]:.1f} {back[0]:.1f} {back[1]:.1f}'
    pen.path(bulge, '#2f6b8f')
    pen.path(bulge, stroke=PALE_BLUE, width=9)
    pen.poly([rim(a, .25) for a in range(-146, 147, 4)], stroke=INK, width=9, closed=False)
    pen.poly([rim(a, -.35) for a in range(-112, 113, 4)], stroke=RED, width=10, closed=False)
    lens = at(5.9)
    pen.add(f'<ellipse cx="{lens[0]:.1f}" cy="0" rx="{1.9 * mm:.1f}" ry="{4.6 * mm:.1f}" fill="#bfe3f2" stroke="{INK}" stroke-width="3"/>')
    for side in (-1, 1):
        pen.line(*at(3.6, 6.6 * side), *at(3.6, 1.9 * side), GREEN, 13, cap='butt')
    fovea = at(24 - .35)
    pen.line(-560, 0, fovea[0] - 8, 0, CYAN, 4)
    start = -545, -(at(node)[0] + 545) * math.tan(slope)
    pen.line(*start, *at(*disc), AMBER, 4, '14 9')
    pen.circle(*fovea, 11, CYAN, DARK, 2)
    pen.circle(*at(*disc), 15, DARK, AMBER, 5)
    pen.aeroplane(-500, start[1] + 45 * math.tan(slope), .32, 60, AMBER)
    arc = 215
    pen.poly([(at(node)[0] - arc * math.cos(math.radians(a)), -arc * math.sin(math.radians(a))) for a in (0, 5, 10, 15)], stroke=INK, width=3, closed=False)
    pen.text(at(node)[0] - arc - 40, -29, '15°', 28, INK, weight=700)
    pen.text(-548, 30, t('point fixé', 'point looked at'), 26, CYAN, 'start', 700)
    pen.text(-548, start[1] - 38, t('trafic non vu', 'traffic not seen'), 26, AMBER, 'start', 700)
    _callout(pen, -300, 190, t('cornée', 'cornea'), at(.9, 3.0), PALE_BLUE, 30)
    _callout(pen, -250, 262, t('iris, pupille au centre', 'iris, with the pupil inside'), at(3.6, 5), GREEN, 30)
    _callout(pen, -190, -268, t('cristallin', 'lens'), at(5.9, -3.6), INK, 30)
    for y, name, details, to, color in (
            (-190, t('rétine', 'retina'), t(('bords : bâtonnets,', 'mouvement'), ('edges: rods,', 'movement')), rim(-56, -.35), RED),
            (-20, t('fovéa', 'fovea'), t(('cônes, netteté',), ('cones, sharpness',)), fovea, CYAN),
            (92, t('tache aveugle', 'blind spot'), t(('pas de capteurs',), ('no sensors',)), at(*disc), AMBER),
            (232, t('nerf optique', 'optic nerve'), (), beyond(3), ORANGE)):
        _callout(pen, 316, y, name, to, color, 32, 'start')
        for i, line in enumerate(details):
            pen.text(316, y + 38 + 32 * i, line, 26, INK, 'start')
    pen.text(560, 305, t('œil droit, vu de dessus', 'right eye, seen from above'), 24, MUTED, 'end')
    return SHEET


def _ear(pen, t):
    """Right ear cut from top to bottom and seen from the front: three regions, from the air to the fluid."""
    for x, width, color, name in ((-560, 398, '#1b3350', t('oreille externe', 'outer ear')), (-158, 250, '#173f4a', t('oreille moyenne', 'middle ear')), (96, 464, '#2b2c55', t('oreille interne', 'inner ear'))):
        pen.rect(x, -312, width, 624, color, radius=14)
        pen.text(x + width / 2, -284, name, 29, INK, weight=700)
    flesh, air = '#c98f74', '#0c1a2b'
    pen.path('M-392 -66C-300 -60-240 -44-150 -44L-150 44C-240 44-300 62-392 62Z', flesh)
    pen.path('M-398 -30C-310 -26-240 -22-146 -28L-146 26C-240 24-310 32-398 34Z', air)
    pen.path('M-392 -60C-392 -190-452 -216-500 -170C-548 -116-528 -10-500 50C-484 96-480 150-440 150C-396 150-398 96-392 58L-400 30C-424 34-440 14-430 -8C-424 -26-410 -30-398 -30Z', flesh, '#8a5a45', 3)
    pen.path('M-410 -78C-424 -150-468 -160-490 -120C-510 -76-494 -20-474 26', stroke='#8a5a45', width=7)
    # Middle ear: an air-filled cavity with its tube to the throat.
    pen.path('M34 60C80 130 130 190 268 272', stroke=flesh, width=50, cap='butt')
    pen.path('M20 40C76 130 126 184 266 271', stroke=air, width=24, cap='butt')
    pen.path('M-140 -40C-130 -120 60 -128 78 -50C92 0 82 66 30 82C-40 98-128 80-140 30Z', air, flesh, 12)
    pen.line(-150, -46, -128, 46, RED, 11)
    bone = '#f3ead2'
    pen.path('M-134 14L-92 -52', stroke=bone, width=13)
    pen.circle(-86, -62, 18, bone, DARK, 2)
    pen.path('M-70 -60C-40 -72-20 -50-18 -30L-14 8', stroke=bone, width=14)
    pen.path('M-10 10L56 -8M-10 10L56 26', stroke=bone, width=7)
    pen.line(60, -16, 60, 34, bone, 9)
    # Inner ear: canals above, cochlea towards the middle of the head.
    for x, y, rx, ry, turn in ((196, -112, 34, 74, -24), (262, -96, 34, 74, 34), (232, -26, 66, 22, 8)):
        pen.add(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" transform="rotate({turn} {x} {y})" fill="none" stroke="{DARK}" stroke-width="22"/>')
        pen.add(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" transform="rotate({turn} {x} {y})" fill="none" stroke="{PURPLE}" stroke-width="16"/>')
    pen.path('M76 8C110 -40 210 -50 262 -10C290 30 250 60 190 50C140 60 96 50 76 8Z', PURPLE, DARK, 3)
    turns, steps = 2.4, 60
    spiral = [(344 + (76 - 64 * i / steps) * math.cos(math.radians(200 + 360 * turns * i / steps)), 72 + (76 - 64 * i / steps) * math.sin(math.radians(200 + 360 * turns * i / steps))) for i in range(steps + 1)]
    pen.path('M230 26C250 60 262 60 272 48', stroke=CYAN, width=30)
    pen.circle(344, 72, 84, '#17686f')
    pen.path(f'M{spiral[0][0]:.1f} {spiral[0][1]:.1f}' + smooth(spiral), stroke=CYAN, width=17)
    _callout(pen, -450, 218, t('pavillon', 'auricle'), (-452, 110), '#ebbda8', 29)
    _callout(pen, -285, -150, t('conduit', 'ear canal'), (-285, 0), INK, 29)
    _callout(pen, -240, 150, t('tympan', 'eardrum'), (-140, 4), RED, 29)
    _callout(pen, -34, -190, t('osselets', 'ossicles'), (-40, -62), bone, 29)
    _callout(pen, -36, 178, t('trompe d’Eustache', 'Eustachian tube'), (64, 96), PALE_BLUE, 27)
    pen.text(296, 276, t('vers la gorge', 'to the throat'), 26, INK, 'start')
    for i, line in enumerate(t(('canaux', 'semi-circulaires'), ('semicircular', 'canals'))):
        pen.text(338, -196 + 34 * i, line, 28, PURPLE, 'start', 700)
    pen.text(338, -126, t('équilibre', 'balance'), 26, INK, 'start')
    pen.text(440, 54, t('cochlée', 'cochlea'), 29, CYAN, 'start', 700)
    pen.text(440, 90, t('audition', 'hearing'), 26, INK, 'start')
    return SHEET


def _traffic_clock(pen, t):
    """The clock lies flat around the aeroplane: 12 is the nose, whatever the heading."""
    x, y, r = -265, 0, 300
    at = lambda hour, radius: (x + polar(radius, 30 * hour)[0], y + polar(radius, 30 * hour)[1])
    pen.circle(x, y, r, PANEL, EDGE, 4)
    pen.poly([(x, y)] + [at(i / 5, r - 4) for i in range(11)], AMBER, opacity=.22)
    for hour in range(1, 13):
        pen.line(*at(hour, r), *at(hour, r - 16), INK, 4)
        main = hour % 3 == 0
        pen.text(*at(hour, r - 44), hour, 40 if main else 30, AMBER if hour == 2 else INK if main else MUTED, weight=700)
    pen.line(x, y, *at(12, r - 76), INK, 3, '10 9')
    pen.line(x, y, *at(2, 156), AMBER, 4, '14 9')
    pen.aeroplane(x, y, .95, 0, INK)
    pen.aeroplane(*at(2, 184), .42, 285, AMBER)
    pen.text(*at(.95, 130), '60°', 30, AMBER, weight=700)
    pen.text(75, -240, t('« Trafic à 2 heures, 3 NM. »', '“Traffic 2 o’clock, 3 NM.”'), 34, AMBER, 'start', 700)
    for i, (hour, words) in enumerate(((12, t('le nez', 'the nose')), (3, t('à droite', 'to the right')), (6, t('derrière', 'behind')), (9, t('à gauche', 'to the left')))):
        pen.text(130, -150 + 52 * i, hour, 36, INK, 'end', 700)
        pen.text(152, -150 + 52 * i, words, 30, INK, 'start')
    pen.line(75, 62, 560, 62, EDGE, 2)
    pen.text(75, 104, t('1 heure = 30°', '1 hour = 30°'), 32, INK, 'start', 700)
    pen.text(75, 170, t('Avion au cap 090° :', 'Aeroplane heading 090°:'), 30, INK, 'start')
    pen.text(75, 216, '090 + 2 × 30 = 150°', 34, AMBER, 'start', 700)
    pen.text(75, 262, t('direction du trafic', 'direction of the traffic'), 30, INK, 'start')
    return SHEET


def _vor_quadrants(pen, t):
    """OBS 360: four aeroplanes turned like the OBS, each beside the display it reads."""
    half, spot, r = 292, 150, 88
    for top, color in ((-half, '#1f5f4c'), (0, '#54401f')):
        pen.rect(-half, top, 2 * half, half, color)
    pen.line(-half, 0, half, 0, INK, 3, '12 9')
    pen.line(0, half, 0, 0, AMBER, 5, '16 9')
    pen.arrow(0, 0, 0, -half - 20, AMBER, 6, size=26)
    pen.text(18, -half + 22, 'OBS 360', 30, AMBER, 'start', 700)
    pen.poly([polar(26, 60 * i + 30) for i in range(6)], '#2d62ad', INK, 3)
    pen.text(38, 30, 'VOR', 26, INK, 'start', 700)
    for north, east, place in ((1, -1, t('nord-ouest', 'north-west')), (1, 1, t('nord-est', 'north-east')), (-1, -1, t('sud-ouest', 'south-west')), (-1, 1, t('sud-est', 'south-east'))):
        x, y, dial, level = east * spot, -north * spot - 14, east * 440, -north * 160 - 24
        pen.line(x + east * 55, y, dial - east * (r + 6), level, MUTED, 2.5, '4 8')
        pen.aeroplane(x, y, .62, 0, INK)
        pen.text(x, y + 78, place, 27, INK, weight=700)
        pen.circle(dial, level, r, '#0b1016', '#7d93aa', 6)
        for dot in range(-5, 6):
            pen.circle(dial + 13 * dot, level, 3.6 if dot else 6, INK)
        needle = -east * 65   # beyond 10° the needle rests on its stop, on the side of the course
        pen.line(dial + needle, level - 46, dial + needle, level + 46, '#ffd84d', 8)
        flag = 'FROM' if north > 0 else 'TO'
        pen.text(dial + east * 6, level + 42, flag, 27, INK, weight=700)
        pen.text(dial, level + r + 30, t('aiguille à droite', 'needle right') if east < 0 else t('aiguille à gauche', 'needle left'), 27, '#ffd84d', weight=700)
    pen.text(half - 14, -26, t('côté FROM', 'FROM side'), 26, GREEN, 'end', 700)
    pen.text(half - 14, 26, t('côté TO', 'TO side'), 26, AMBER, 'end', 700)
    return SHEET


def _gnss_page(pen, t):
    """Four figures and the same four things on the map: the 5° between DTK and BRG are drawn at 5°."""
    fields = (('DTK', '090°', AMBER, t('route prévue', 'desired track')), ('TRK', '090°', GREEN, t('route suivie', 'track made good')),
              ('BRG', '095°', CYAN, t('direction du point', 'direction of point')), ('XTK', t('1,0 NM', '1.0 NM'), PURPLE, t('écart latéral', 'lateral offset')))
    pen.rect(-566, -312, 1132, 250, '#2b3846', '#5a7086', 3, 26)
    pen.rect(-546, -292, 1092, 210, '#0b1016', radius=12)
    for i, (name, value, color, words) in enumerate(fields):
        x = -409.5 + 273 * i
        if i:
            pen.line(x - 136.5, -276, x - 136.5, -98, '#33485c', 2)
        pen.text(x, -258, name, 36, color, weight=700)
        pen.text(x, -194, value, 58, color, weight=700)
        pen.text(x, -124, words, 27, INK)
    left, point, course = -390, (440, 160), 160
    high = course - (point[0] - left) * math.tan(math.radians(5))
    pen.line(-560, course, point[0], course, AMBER, 5, '18 10')
    pen.line(left, high, *point, CYAN, 5)
    pen.arrow(left, high, 250, high, GREEN, 6, size=24)
    pen.line(left - 84, high, left, high, MUTED, 2.5, '4 7')
    _measure(pen, left - 70, high + 2, left - 70, course - 4, PURPLE, 5)
    pen.text(left - 86, (high + course) / 2, 'XTK', 30, PURPLE, 'end', 700)
    pen.aeroplane(left, high, .5, 90, INK)
    pen.poly([(point[0] + dx, point[1] + dy) for dx, dy in ((0, -26), (24, 16), (-24, 16))], INK, DARK, 3)
    pen.text(point[0], point[1] + 44, t('point', 'point'), 28, INK, weight=700)
    pen.text(270, high, 'TRK', 30, GREEN, 'start', 700)
    pen.text(120, 191, 'DTK', 30, AMBER, weight=700)
    pen.text(-215, high + 45, 'BRG', 30, CYAN, weight=700)
    pen.text(0, 272, t('BRG supérieur à DTK : l’avion est à gauche de sa route', 'BRG greater than DTK: the aeroplane is left of its track'), 32, INK, weight=700)
    return SHEET


def _polar(pen, t):
    """The four angles of the course on one curve; its tangent from the origin touches it at 4°, where the ratio is 12."""
    left, foot, wide, tall = -470, 250, 2700, 335
    at = lambda cd, cl: (left + wide * cd, foot - tall * cl)
    number = lambda value: t(str(value).replace('.', ','), str(value))
    for cd in (.1, .2, .3):
        pen.line(*at(cd, 0), *at(cd, 1.5), '#2b4460', 2)
        pen.text(at(cd, 0)[0], foot + 26, number(cd), 26, MUTED)
    for cl in (.5, 1.0, 1.5):
        pen.line(*at(0, cl), *at(.345, cl), '#2b4460', 2)
        pen.text(left - 14, at(0, cl)[1], number(cl), 26, MUTED, 'end')
    pen.text(left - 14, foot + 18, '0', 26, MUTED, 'end')
    pen.arrow(*at(0, 0), *at(.36, 0), INK, 4, size=18)
    pen.arrow(*at(0, 0), *at(0, 1.68), INK, 4, size=18)
    pen.text(at(.36, 0)[0] + 12, foot, t('Cx', 'CD'), 32, INK, 'start', 700)
    pen.text(left + 20, at(0, 1.66)[1], t('Cz', 'CL'), 32, INK, 'start', 700)
    pen.line(*at(0, 0), *at(1.5 / 12, 1.5), AMBER, 5)
    bends = ' '.join('C' + ' '.join('%.1f %.1f' % at(*point) for point in piece) for piece in _POLAR)
    pen.path('M%.1f %.1f' % at(*_POLAR_START) + bends, stroke=CYAN, width=8)
    bends = ' '.join('%.1f %.1f' % at(*point) for point in _STALL)
    pen.path('M%.1f %.1f' % at(.25, 1.5) + 'C' + bends, stroke=RED, width=8, dash='16 12')
    for cl, y, words, color in ((.6, 49, t('4° : finesse maximale', '4°: maximum lift/drag ratio'), AMBER), (.4, 140, t('2° : Cx minimal', '2°: minimum CD'), INK)):
        x = at(.05 if cl == .6 else .04, cl)[0]
        pen.line(x, at(0, cl)[1], -182, y, color, 2.5)
        pen.text(-170, y, words, 32, color, 'start', 700, halo=BACK)
    pen.text(-112, 92, t('0,60 ÷ 0,050 = 12', '0.60 ÷ 0.050 = 12'), 30, AMBER, 'start', 700, halo=BACK)
    for cd, cl, color in ((.04, .4, INK), (.05, .6, AMBER), (.1, 1.0, INK), (.25, 1.5, INK)):
        pen.circle(*at(cd, cl), 11, color, DARK, 2)
    pen.text(at(.1, 1)[0] + 34, at(0, 1)[1] + 20, '8°', 30, INK, weight=700, halo=BACK)
    pen.text(at(.118, 1.5)[0] - 16, at(0, 1.58)[1], t('tangente', 'tangent'), 30, AMBER, weight=700)
    pen.text(at(.25, 1.5)[0], at(0, 1.5)[1] - 34, t('16° : Cz max', '16°: CL max'), 32, INK, weight=700)
    pen.text(at(.3, 1)[0] + 30, at(0, 1.13)[1], t('décrochage', 'stall'), 30, RED, 'end', 700)
    return SHEET


# Polar (drag, lift) of the lesson as Bézier pieces: 2° is the leftmost point, 4° the tangent point, 16° the top.
_POLAR_START = .052, 0
_POLAR = (((.046, .13), (.04, .26), (.04, .4)), ((.04, .47), (.0445, .534), (.05, .6)), ((.0625, .75), (.078, .89), (.1, 1.0)), ((.14, 1.2), (.19, 1.5), (.25, 1.5)))
_STALL = (.28, 1.5), (.305, 1.44), (.32, 1.2)


def _pressure_settings(pen, t):
    """One aeroplane, three reference levels; heights drawn to scale from the figures of the lesson."""
    sea, foot = 252, .23   # canvas units per foot
    level = lambda feet: sea - foot * feet
    pen.rect(-570, sea, 1140, 66, SEA)
    pen.poly([(-570, 318), (-570, level(800)), (-235, level(800)), (-120, sea), (-60, 318)], GROUND)
    pen.rect(-520, level(800) - 5, 240, 10, '#c9d3dd')
    pen.text(-400, level(800) + 34, t('aérodrome 800 ft', 'aerodrome 800 ft'), 26, INK)
    pen.line(-160, level(189), 570, level(189), PURPLE, 4, '16 10')
    pen.text(-140, level(189) - 22, t('1 013,25 hPa', '1,013.25 hPa'), 26, PURPLE, 'start', 700)
    pen.text(-60, sea + 32, t('niveau moyen de la mer, QNH 1 020 hPa', 'mean sea level, QNH 1,020 hPa'), 26, PALE_BLUE, 'start', 700)
    pen.line(-570, level(2000), 570, level(2000), MUTED, 3, '4 9')
    _side_aeroplane(pen, -190, level(2000), .95)
    for x, base, color, setting, value, kind in (
            (-400, 800, GREEN, 'QFE', t('1 200 ft', '1,200 ft'), t('hauteur', 'height')),
            (80, 0, CYAN, 'QNH', t('2 000 ft', '2,000 ft'), 'altitude'),
            (330, 189, PURPLE, t('1 013', '1,013'), t('1 811 ft', '1,811 ft'), t('altitude-pression', 'pressure altitude'))):
        _measure(pen, x, level(2000) + 3, x, level(base) - 5, color, 6)
        pen.text(x + 18, level(1500), setting, 36, color, 'start', 700)
        pen.text(x + 18, level(1500) + 46, value, 36, INK, 'start', 700)
        pen.text(x + 18, level(1500) + 86, kind, 26, INK, 'start')
    pen.text(-570, -300, t('Même avion, trois calages, trois indications', 'Same aeroplane, three settings, three readings'), 30, INK, 'start', 700)
    return SHEET


def _foehn(pen, t):
    """The air of the lesson over a 9,000 ft crest, heights to scale: 12 °C before, 18 °C after at 2,000 ft."""
    foot = .052
    level = lambda feet: 300 - foot * feet
    for feet, words in ((2000, t('2 000 ft', '2,000 ft')), (4000, t('4 000 ft', '4,000 ft')), (9000, t('9 000 ft', '9,000 ft'))):
        pen.line(-570, level(feet), 570, level(feet), '#35506f', 2, '6 9')
        pen.text(-566, level(feet) - 19, words, 25, MUTED, 'start')
    pen.path(f'M-350 {level(4000):.1f}C-370 {level(5200):.1f} -330 {level(5900):.1f} -280 {level(6000):.1f}C-270 {level(7600):.1f} -190 {level(8200):.1f} -140 {level(8400):.1f}C-120 {level(10000):.1f} -30 {level(11000):.1f} 30 {level(10400):.1f}'
             f'C70 {level(9900):.1f} 70 {level(9000):.1f} 46 {level(8300):.1f}L0 {level(8600):.1f}L-215 {level(4000):.1f}Z', '#9fb7d0', opacity=.75)
    for i in range(6):
        for row in range(2):
            x, y = -345 + 24 * i + 8 * row, level(3700) + 34 * row
            pen.line(x, y, x - 7, y + 20, BLUE, 4)
    pen.poly([(-570, 318), (-570, level(900)), (-385, level(1000)), (-215, level(3700)), (-90, level(6400)), (0, level(8600)), (90, level(6400)), (215, level(3700)), (385, level(1000)), (570, level(900)), (570, 318)], GROUND)
    _curve(pen, [(-410, level(2000)), (-350, level(2500)), (-275, level(4000)), (-130, level(6800)), (-45, level(8500)), (0, level(9000))], CYAN, 8)
    _curve(pen, [(0, level(9000)), (45, level(8500)), (130, level(6800)), (275, level(4000)), (375, level(2250)), (450, level(2000)), (564, level(2000))], ORANGE, 8, 28)
    for x, feet, value, color in ((-410, 2000, '12 °C', CYAN), (-275, 4000, '6 °C', CYAN), (0, 9000, '−3 °C', INK), (440, 2000, '18 °C', ORANGE)):
        pen.rect(x - 52, level(feet) - 24, 104, 48, color, DARK, 3, 24)
        pen.text(x, level(feet), value, 32, DARK, weight=700)
    _callout(pen, 215, level(10900), t('mur de foehn', 'foehn wall'), (50, level(9900)), '#c3d3e4', 28)
    per = t(' / 1 000 ft', ' / 1,000 ft')
    pen.text(-560, 286, t('air sec : −3 °C', 'dry air: −3 °C') + per, 26, INK, 'start', 700)
    pen.text(-566, level(7300), t('air saturé :', 'saturated air:'), 27, INK, 'start', 700)
    pen.text(-566, level(7300) + 35, t('−1,8 °C', '−1.8 °C') + per, 27, INK, 'start', 700)
    pen.text(230, level(7300), t('sans nuage :', 'without cloud:'), 27, ORANGE, 'start', 700)
    pen.text(230, level(7300) + 35, '+3 °C' + per, 27, ORANGE, 'start', 700)
    pen.text(-566, level(10600), t('au vent', 'windward'), 32, CYAN, 'start', 700)
    pen.text(566, level(10600), t('sous le vent', 'lee side'), 32, ORANGE, 'end', 700)
    pen.text(560, 286, t('plus chaud, plus sec', 'warmer, drier'), 28, ORANGE, 'end', 700)
    return SHEET


def _flight_time(pen, t):
    """The example of the lesson on a true time scale: one minute is 11.5 units."""
    at = lambda minutes: -460 + 11.5 * minutes   # counted from 10:05
    ground, cruise = 60, -92
    stops = ((0, t('10 h 05', '10:05'), t(('premier', 'mouvement'), ('first', 'movement')), -1, GREEN), (10, t('10 h 15', '10:15'), t(('décollage',), ('take-off',)), 1, INK),
             (75, t('11 h 20', '11:20'), t(('atterrissage',), ('landing',)), 1, INK), (80, t('11 h 25', '11:25'), t(('arrêt', 'final'), ('final', 'stop')), -1, GREEN))
    pen.rect(-570, ground, 1140, 12, GROUND)
    _curve(pen, [(at(10), ground - 6), (at(13), ground - 30), (at(20), cruise), (at(26), cruise - 8), (at(60), cruise - 8), (at(66), cruise), (at(72), ground - 30), (at(75), ground - 6)], MUTED, 5, dash='4 11')
    pen.line(at(0), ground - 6, at(10), ground - 6, GREEN, 8, cap='butt')
    pen.line(at(75), ground - 6, at(80), ground - 6, GREEN, 8, cap='butt')
    _side_aeroplane(pen, at(43), cruise - 8, .95)
    for minutes, hour, words, side, color in stops:
        x, inward, anchor = at(minutes), *((1, 'start') if minutes < 40 else (-1, 'end'))
        pen.line(x, ground + 6, x, -190 if side < 0 else 118, color, 4)
        for i, line in enumerate((*words, hour) if side < 0 else (hour, *words)):
            pen.text(x + 15 * inward, (-152 if side < 0 else 100) + 34 * i, line, 30 if line == hour else 27, color, anchor, 700 if line == hour else 400)
    for y, start, end, color, words, ink in ((-240, 0, 80, GREEN, t('temps de vol : 1 h 20', 'flight time: 1 h 20'), DARK), (208, 10, 75, GREY, t('en l’air : 1 h 05', 'airborne: 1 h 05'), INK)):
        pen.rect(at(start), y - 34, at(end) - at(start), 68, color, radius=12)
        pen.text((at(start) + at(end)) / 2, y, words, 40, ink, weight=700)
    pen.text(0, 284, t('Le roulage compte, l’attente avant de bouger ne compte pas.', 'Taxiing counts, waiting before moving does not.'), 30, INK, weight=700)
    return SHEET


def _radio_failure(pen, t):
    """Seen from above: the numbered steps lie along the route really flown, not along the planned one."""
    def step(number, x, y, *lines):
        pen.circle(x, y, 25, GREEN, DARK, 2)
        pen.text(x, y, number, 30, DARK, weight=700)
        for i, line in enumerate(lines):
            pen.text(x + 40, y + 36 * i, line, 30 if i == 0 or number == 4 else 26, INK, 'start', 700 if i == 0 or number == 4 else 400)

    pen.line(-430, -50, 440, -50, MUTED, 4, '5 12')
    pen.circle(120, -50, 118, '#4a2330', RED, 6)
    pen.lines(120, -50, t(('classes C et D,', 'RMZ'), ('Classes C and D,', 'RMZ')), 27, INK, weight=700)
    pen.text(120, -196, t('ne pas entrer', 'do not enter'), 30, RED, weight=700)
    _curve(pen, [(-430, -50), (-330, -50), (-235, -5), (-155, 100), (-85, 196), (-12, 226)], GREEN, 9, 28)
    pen.aeroplane(-440, -50, .55, 90, INK)
    for x, y, half, color in ((60, 232, 66, INK), (496, -50, 50, MUTED)):
        pen.rect(x - half, y - 12, 2 * half, 24, GREY, color, 3)
        pen.line(x - half + 14, y, x + half - 14, y, color, 3, '14 10')
    pen.text(560, -96, 'destination', 28, MUTED, 'end')
    step(1, -540, -284, t('Chercher un contact', 'Try to make contact'), t('fréquence précédente, puis une autre,', 'previous frequency, then another,'), t('autre avion, téléphone', 'another aeroplane, telephone'))
    step(2, -540, 70, t('Afficher', 'Select'))
    pen.rect(-505, 100, 150, 64, '#0b1016', '#7d93aa', 4, 10)
    pen.text(-430, 132, '7600', 46, ORANGE, weight=700)
    step(3, -540, 226, t('Rester en VMC', 'Stay in VMC'))
    step(4, 185, 150, t('Aérodrome approprié', 'Nearest suitable'), t('le plus proche', 'aerodrome'))
    step(5, 185, 270, t('Signaler l’arrivée', 'Report the arrival'))
    return SHEET


PLATES = {'airframe': _airframe, 'tail_unit': _tail_unit, 'semi_monocoque': _semi_monocoque, 'eye': _eye, 'ear': _ear, 'traffic_clock': _traffic_clock,
          'vor_quadrants': _vor_quadrants, 'gnss_page': _gnss_page, 'polar': _polar, 'pressure_settings': _pressure_settings, 'foehn': _foehn,
          'flight_time': _flight_time, 'radio_failure': _radio_failure}


def plate(pen, p, t):
    name = p.get('name')
    if name not in PLATES:
        raise ValueError(f'unknown plate "{name}"; choose one of: {", ".join(sorted(PLATES))}')
    return PLATES[name](pen, t)
