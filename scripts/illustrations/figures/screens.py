"""Cockpit displays used in instrument flight: HSI, ILS indicator, PFD, ND and traffic display."""
import math
from .instruments import FACE, YELLOW, _card, _case, _index
from .navigation import number
from .pen import AMBER, CYAN, DARK, GREEN, INK, MUTED, PURPLE, fit, polar

EDGE, BUG, FLAG, ACTIVE, OWN = '#5a7086', '#ff8a3c', '#d7263d', '#ff86e1', '#8fa6bd'
RED = '#ff3b4e'  # the red of a limit or of a resolution advisory
SKY, EARTH = '#2f8fd8', '#8a5a33'
MARKERS = {'OM': '#4da3ff', 'MM': AMBER, 'IM': '#ffffff'}


def _within(kind, p, name, low, high, unit='dots'):
    """A value off the scale is an author's slip: say so rather than draw a needle against its stop."""
    if not low <= p[name] <= high:
        raise ValueError(f'{kind}: {name} is given in {unit}, {low} to +{high} (got {p[name]})')


def _one_of(kind, name, value, allowed):
    if value not in allowed:
        raise ValueError(f'{kind}: {name} must be one of {", ".join(filter(None, allowed))} (got {value!r})')


def _three(angle):
    """Direction in three figures: north is 360."""
    return f'{round(angle) % 360 or 360:03d}'


def _flag(pen, x, y, word):
    """Red warning flag, drawn over the needles."""
    half = len(word) * 11 + 14
    pen.rect(x - half, y - 24, 2 * half, 48, FLAG, INK, 3, 4)
    pen.text(x, y, word, 32, INK, weight=700)


def _window(pen, x, y, label, value):
    """Counter of an instrument: what it is in small, its value in large."""
    pen.rect(x - 84, y - 44, 168, 88, FACE, EDGE, 3, 8)
    pen.text(x, y - 23, label, 26, MUTED, weight=600)
    pen.text(x, y + 14, value, 44, INK, weight=700)


def _course(pen, angle, dev, to, reach, dot):
    """Course arrow turned to an angle, with its deviation bar, its dots and the TO/FROM triangle.

    All of it is drawn in the frame of the arrow: a positive deviation is on the right of someone looking along it.
    """
    gap, side = reach * .56, -1 if dev > 0 else 1  # the triangle stands on the free side of the bar
    with pen.group(f'rotate({angle:.1f})'):
        for i in (-2, -1, 1, 2):
            pen.circle(i * dot, 0, 10, INK)
        if to in ('TO', 'FROM'):
            way = -1 if to == 'TO' else 1
            pen.poly([(side * dot * .8, way * dot * 1.95), (side * dot * .8 - 19, way * dot * 1.12), (side * dot * .8 + 19, way * dot * 1.12)], INK)
        pen.line(0, 36 - reach, 0, -gap, YELLOW, 11, cap='butt')
        pen.poly([(0, -reach), (-23, 46 - reach), (23, 46 - reach)], YELLOW)
        pen.line(0, gap, 0, reach, YELLOW, 11, cap='butt')
        pen.line(-15, reach - 3, 15, reach - 3, YELLOW, 6, cap='butt')
        pen.line(dev * dot, 8 - gap, dev * dot, gap - 8, YELLOW, 11, cap='butt')
    if to == 'OFF':
        _flag(pen, *polar(dot * 2.05, angle + side * 46), 'OFF')


def _glide(pen, x, dots, dot):
    """Vertical scale on the right of a display: the pointer is above the centre when the beam is above."""
    pen.rect(x - 36, -2 * dot - 34, 72, 4 * dot + 68, FACE, EDGE, 3, 10)
    pen.line(x - 4, 0, x + 28, 0, INK, 5, cap='butt')
    for i in (-2, -1, 1, 2):
        pen.circle(x + 12, i * dot, 8.5, INK)
    pen.poly([(x, -dots * dot), (x - 30, -dots * dot - 14), (x - 30, -dots * dot + 14)], YELLOW)
    pen.text(x, 2 * dot + 58, 'GS', 30, MUTED, weight=700)


def hsi(pen, p, t):
    """Horizontal situation indicator, heading up."""
    _within('hsi', p, 'dev', -2, 2)
    _one_of('hsi', 'to', p['to'], ('TO', 'FROM', 'OFF'))
    _case(pen, 288)
    _card(pen, p['hdg'], 282, size=40)
    if p.get('bug') is not None:  # its notch leaves the exact graduation in sight
        with pen.group(f'rotate({p["bug"] - p["hdg"]:.1f})'):
            pen.poly([(-25, -287), (25, -287), (25, -260), (11, -260), (0, -277), (-11, -260), (-25, -260)], BUG)
    _index(pen, 288)
    pen.aeroplane(0, 0, .46, 0, OWN)
    _course(pen, p['crs'] - p['hdg'], p['dev'], p['to'], 206, 57)
    _window(pen, 290, -274, 'CRS', f'{_three(p["crs"])}°')
    if p.get('dme') is not None:
        _window(pen, -290, -274, 'DME (NM)', number(p['dme'], t))
    if p.get('src'):
        _window(pen, -290, 274, 'NAV', p['src'])
    if p.get('gs') is None:
        return 760, 644
    _within('hsi', p, 'gs', -2, 2)
    _glide(pen, 362, p['gs'], 57)
    return 810, 644


def ils(pen, p, t):
    """Crossed pointers: the needles stand where the beams are, five dots on each side."""
    for name in ('loc', 'gs'):
        _within('ils', p, name, -5, 5)
    radius, dot = 288, 40
    _case(pen, radius)
    for i in range(1, 6):
        for x, y in ((i, 0), (-i, 0), (0, i), (0, -i)):
            pen.circle(x * dot, y * dot, 9, INK)
    pen.circle(0, 0, 16, 'none', INK, 4)
    x, y = 0 if p.get('flag_loc') else p['loc'] * dot, 0 if p.get('flag_gs') else -p['gs'] * dot  # no signal: back to rest
    pen.line(-204, y, 204, y, YELLOW, 10, cap='butt')
    pen.line(x, -204, x, 204, YELLOW, 10, cap='butt')
    if p.get('flag_loc'):
        _flag(pen, 0, -238, 'LOC')
    if p.get('flag_gs'):
        _flag(pen, -249, 0, 'GS')
    if not p.get('marker'):
        return 640, 644
    _one_of('ils', 'marker', p['marker'], MARKERS)
    for row, (name, colour) in enumerate(MARKERS.items()):
        lit, spot = name == p['marker'], (378, (row - 1) * 118)
        if lit:
            pen.circle(*spot, 55, colour, opacity=.3)
        pen.circle(*spot, 44, colour if lit else FACE, INK if lit else EDGE, 4)
        pen.text(*spot, name, 34, FACE if lit else EDGE, weight=700)
    return 880, 644


# ------------------------------------------------------------- primary flight display
AXIS, TALL = -58, 172        # middle of the attitude and heading; half height of the tapes
KNOT, FOOT, PITCH = 4.1, .4, 8  # pixels per knot, per foot, per degree of pitch


def _tape(pen, x, inner, c, value, unit, tick, box):
    """Rolling scale read against a fixed box; `inner` is the side of the attitude (1 = right)."""
    pen.rect(x, c - TALL, 124, 2 * TALL, '#1b2837', EDGE, 2)
    edge = x + 124 if inner > 0 else x
    first = math.ceil((value - TALL / unit) / tick) * tick
    for mark in range(max(0, first), int(value + TALL / unit) + 1, tick):
        y = c - (mark - value) * unit
        pen.line(edge, y, edge - inner * (18 if mark % (2 * tick) == 0 else 12), y, INK, 3, cap='butt')
        if mark % (2 * tick) == 0 and 44 < abs(y - c) < TALL - 14:
            pen.text(x + 62 - inner * 12, y, mark, 30, INK, weight=600)
    left = x - 4 if inner > 0 else x + 128 - box
    pen.rect(left, c - 28, box, 56, FACE, INK, 4, 4)
    pen.text(left + box / 2, c, value, 40, INK, weight=700)


def _speed_marks(pen, p, c):
    """Limits, reference speeds, target and trend, on the inner side of the speed tape."""
    edge, spd = -436, p['spd']
    at = lambda knots: c - (knots - spd) * KNOT
    if p.get('vmax') is not None and at(p['vmax']) > c - TALL:
        pen.rect(edge + 2, c - TALL, 11, at(p['vmax']) - c + TALL, RED)
    if p.get('vmin') is not None and at(p['vmin']) < c + TALL:
        pen.rect(edge + 2, at(p['vmin']), 11, c + TALL - at(p['vmin']), RED)
    if p.get('trend'):
        pen.arrow(edge - 12, c, edge - 12, at(spd + p['trend']), YELLOW, 6, size=20)
    if p.get('spd_sel') is not None:
        if abs(at(p['spd_sel']) - c) < TALL:
            pen.poly([(edge, at(p['spd_sel'])), (edge + 20, at(p['spd_sel']) - 14), (edge + 20, at(p['spd_sel']) + 14)], CYAN, FACE, 2)
        pen.text(-498, c - TALL - 24, p['spd_sel'], 34, CYAN, weight=700)
    bugs = sorted((p.get('bugs') or {}).items(), key=lambda bug: bug[1])
    for name, knots in bugs:
        if abs(at(knots) - c) > TALL:
            raise ValueError(f'pfd: {name} at {knots} kt is off the speed tape ({TALL / KNOT:.0f} kt on each side of spd)')
    rows = []
    for _, knots in bugs:  # names pushed apart from the lowest speed upwards, then moved back around their marks
        rows.append(min([at(knots)] + [rows[-1] - 32] if rows else [at(knots)]))
    shift = sum(at(knots) - y for (_, knots), y in zip(bugs, rows)) / max(1, len(bugs))
    for (name, knots), y in zip(bugs, rows):
        pen.line(edge, at(knots), edge + 18, at(knots), GREEN, 5, cap='butt')
        pen.line(edge + 18, at(knots), edge + 28, y + shift, MUTED, 2)
        pen.text(edge + 32, y + shift, name, fit(name, 50, 30), GREEN, 'start', 700)


def _horizon(pen, p, c):
    """Attitude: the sky and the pitch scale move behind a fixed aeroplane."""
    pitch, bank = p['pitch'], p['bank']
    cos, sin = math.cos(math.radians(bank)), math.sin(math.radians(bank))
    clip = pen.clip(f'<rect x="{AXIS - 294}" y="{c - 200}" width="588" height="400" rx="16"/>')
    with pen.group(clip=clip):
        with pen.group(f'translate({AXIS} {c}) rotate({-bank}) translate(0 {pitch * PITCH:.1f})'):
            pen.rect(-900, -1200, 1800, 1200, SKY)
            pen.rect(-900, 0, 1800, 1200, EARTH)
            pen.line(-900, 0, 900, 0, INK, 5)
            for degree in range(-90, 95, 5):
                half, y, seen = 66 if degree % 10 == 0 else 34, -degree * PITCH, (pitch - degree) * PITCH
                if degree and abs(seen) < 118:
                    pen.line(-half, y, half, y, INK, 4)
                    for x in (-half - 30, half + 30) if degree % 10 == 0 else ():
                        across, down = x * cos + seen * sin, seen * cos - x * sin
                        if not (abs(down) < 28 and abs(across) < 190):  # the wings hide it
                            pen.text(x, y, abs(degree), 28, INK, weight=600)
        with pen.group(f'translate({AXIS} {c}) rotate({-bank})'):
            pen.poly([(0, -172), (-15, -146), (15, -146)], INK)
        for degree in (-60, -45, -30, -20, -10, 0, 10, 20, 30, 45, 60):
            (x1, y1), (x2, y2) = polar(176, degree), polar(196 if degree % 30 == 0 else 187, degree)
            pen.line(AXIS + x1, c + y1, AXIS + x2, c + y2, INK, 6 if degree == 0 else 4, cap='butt')
    for colour, width in ((DARK, 19), (AMBER, 11)):
        for side in (-1, 1):
            pen.poly([(AXIS + side * 176, c), (AXIS + side * 78, c), (AXIS + side * 78, c + 24)], 'none', colour, width, closed=False)
    if p.get('fd'):
        up = max(-120, min(120, (p['fd']['pitch'] - pitch) * PITCH))
        right = max(-120, min(120, (p['fd']['bank'] - bank) * 4))
        pen.line(AXIS - 100, c - up, AXIS + 100, c - up, ACTIVE, 8)
        pen.line(AXIS + right, c - 100, AXIS + right, c + 100, ACTIVE, 8)
    pen.circle(AXIS, c, 9, AMBER, DARK, 3)


def _beams(pen, p, c):
    """Localizer below the attitude, glide path on its right: the diamond stands where the beam is."""
    for name, place in (('loc', lambda dots: (AXIS + dots * 52, c + 224)), ('gs', lambda dots: (263, c - dots * 52))):
        if p.get(name) is None:
            continue
        _within('pfd', p, name, -2, 2)
        x, y = place(0)
        pen.line(*((x, y - 15, x, y + 15) if name == 'loc' else (x - 15, y, x + 15, y)), AMBER, 5, cap='butt')
        for i in (-2, -1, 1, 2):
            pen.circle(*place(i), 8, 'none', INK, 3)
        x, y = place(p[name])
        pen.poly([(x, y - 16), (x + 16, y), (x, y + 16), (x - 16, y)], ACTIVE, FACE, 2)


def _heading_strip(pen, p, c):
    hdg, y0, unit = p['hdg'], c + 252, 9
    pen.rect(AXIS - 294, y0, 588, 78, '#1b2837', EDGE, 2)
    for degree in range(math.ceil((hdg - 32) / 5) * 5, int(hdg + 32) + 1, 5):
        x = AXIS + (degree - hdg) * unit
        pen.line(x, y0, x, y0 + (18 if degree % 10 == 0 else 11), INK, 3, cap='butt')
        if degree % 10 == 0 and 72 < abs(x - AXIS) < 272:
            pen.text(x, y0 + 46, degree % 360 // 10, 32, INK, weight=600)
    pen.rect(AXIS - 48, y0 + 20, 96, 54, FACE, INK, 4, 4)
    pen.text(AXIS, y0 + 47, _three(hdg), 40, INK, weight=700)
    pen.poly([(AXIS, y0 + 18), (AXIS - 13, y0 - 6), (AXIS + 13, y0 - 6)], AMBER, FACE, 2)
    if p.get('hdg_sel') is None:
        return
    gap = (p['hdg_sel'] - hdg + 180) % 360 - 180
    side = 1 if gap > 0 else -1
    if abs(gap) <= 32:
        x = AXIS + gap * unit
        pen.poly([(x - 18, y0 - 10), (x + 18, y0 - 10), (x + 18, y0 + 12), (x, y0), (x - 18, y0 + 12)], CYAN, FACE, 2)
    else:  # off the strip: its value on the shorter way round
        x, y = AXIS + side * 306, y0 + 46
        pen.poly([(x + side * 20, y), (x, y - 14), (x, y + 14)], CYAN)
        pen.text(x + side * 30, y, _three(p['hdg_sel']), 34, CYAN, 'start' if side > 0 else 'end', 700)


def _climb_rate(pen, vs, c):
    """Vertical speed on the far right: small rates are spread out, the figure is on the side of the change."""
    def at(rate):
        size = abs(rate)
        reach = size * .068 if size <= 1000 else 68 + (size - 1000) * .046 if size <= 2000 else 114 + (size - 2000) * .01
        return c - math.copysign(reach, rate)
    pen.rect(440, c - TALL, 120, 2 * TALL, '#1b2837', EDGE, 2)
    for rate in (0, 500, 1000, 1500, 2000, 4000, 6000):
        for y in {at(rate), at(-rate)}:
            pen.line(480, y, 498 if rate in (0, 1000, 2000, 6000) else 490, y, INK, 3, cap='butt')
            if rate in (1000, 2000, 6000):
                pen.text(461, y, rate // 1000, 30, INK, weight=600)
    pen.line(502, at(vs), 558, c, INK, 9, cap='butt')
    if vs:
        pen.text(500, c - math.copysign(TALL + 24, vs), f'{vs:+d}'.replace('-', '−'), 32, INK, weight=700)


def pfd(pen, p, t):
    """Primary flight display, basic T: speed, attitude, altitude, heading below; modes at the top."""
    _within('pfd', p, 'vs', -6000, 6000, 'ft/min')
    qnh, columns = p.get('qnh'), p.get('fma') or []
    if qnh not in (None, 'STD') and not 850 <= qnh <= 1100:
        raise ValueError(f'pfd: qnh is in hPa or "STD" (got {qnh})')
    if len(columns) > 5:
        raise ValueError(f'pfd: fma has 5 columns at most (got {len(columns)})')
    c = -14 if columns else -65
    for i, (engaged, *armed) in enumerate(columns):
        width = 1120 / len(columns)
        x = -560 + (i + .5) * width
        pen.rect(x - width / 2, -319, width, 90, FACE, EDGE, 2)
        pen.text(x, -296, engaged, fit(engaged, width - 20, 36), GREEN, weight=700)
        for mode in filter(None, armed):
            pen.text(x, -253, mode, fit(mode, width - 20, 32), CYAN, weight=600)
    _tape(pen, -560, 1, c, p['spd'], KNOT, 10, 100)
    _speed_marks(pen, p, c)
    _horizon(pen, p, c)
    _beams(pen, p, c)
    _tape(pen, 300, -1, c, p['alt'], FOOT, 100, 132)
    if p.get('alt_sel') is not None:
        y = c - (p['alt_sel'] - p['alt']) * FOOT
        if abs(y - c) < TALL:
            pen.poly([(300, y), (280, y - 14), (280, y + 14)], CYAN, FACE, 2)
        pen.text(362, c - TALL - 24, p['alt_sel'], 34, CYAN, weight=700)
    _climb_rate(pen, p['vs'], c)
    _heading_strip(pen, p, c)
    if p.get('mach') is not None:
        pen.text(-498, c + TALL + 26, f'M {number(p["mach"], t, 3 if round(p["mach"] * 1000) % 10 else 2)}', 32, INK, weight=700)
    if qnh is not None:
        pen.text(362, c + TALL + 26, 'STD' if qnh == 'STD' else f'QNH {qnh}', 32 if qnh == 'STD' else 28, INK, weight=700)
    return 1128, 646 if columns else 560


# ------------------------------------------------------------- navigation display
_MAP, _RADIO = ('wpts', 'wind', 'gs', 'tas'), ('crs', 'dev', 'to', 'trk', 'wind', 'gs', 'tas', 'ptr')
ND_SHOWS = {'ARC': (*_MAP, 'trk', 'ptr'), 'ROSE': (*_MAP, 'trk', 'ptr'), 'VOR': _RADIO, 'ILS': _RADIO, 'PLAN': _MAP}
POINTERS = ('VOR1', 'VOR2', 'ADF1', 'ADF2')
HALF_W, HALF_H = 500, 320


def _box(x, y, text, size, anchor='middle'):
    """Room taken by a text in bold capitals: left, top, right, bottom."""
    width = len(text) * size * .68
    left = x - {'start': 0, 'middle': width / 2, 'end': width}[anchor]
    return left, y - size * .45, left + width, y + size * .45


def _clearest(choices, taken):
    """First (box, …) that stays clear of every point already taken, else the least crowded one."""
    def room(choice):
        x1, y1, x2, y2 = choice[0]
        return min((math.hypot(max(x1 - x, 0, x - x2), max(y1 - y, 0, y - y2)) for x, y in taken), default=99)
    return next((choice for choice in choices if room(choice) >= 12), None) or max(choices, key=room)


def _along(a, b, step=6):
    """Points spread along a segment."""
    count = max(1, int(math.dist(a, b) / step))
    return [(a[0] + (b[0] - a[0]) * k / count, a[1] + (b[1] - a[1]) * k / count) for k in range(count + 1)]


def _frame(box, step=12):
    x1, y1, x2, y2 = box
    corners = [(x1, y1), (x2, y1), (x2, y2), (x1, y2), (x1, y1)]
    return [point for a, b in zip(corners, corners[1:]) for point in _along(a, b, step)]


def _compass(pen, cy, radius, top, wide):
    """Graduated ring with its figures outside, so that the map inside stays free. Returns the room they take."""
    taken = []
    pen.circle(0, cy, radius, 'none', INK, 3)
    every = 30 if wide else 10
    for degree in range(0, 360, 5):
        angle = degree - top
        if not wide and math.cos(math.radians(angle)) < 0:
            continue
        (x1, y1), (x2, y2) = polar(radius, angle), polar(radius + (15 if degree % 10 == 0 else 8), angle)
        pen.line(x1, cy + y1, x2, cy + y2, INK, 3 if degree % 10 == 0 else 2, cap='butt')
        x, y = polar(radius + 34, angle)
        if degree % every == 0 and abs(x) < HALF_W - 26:
            pen.text(x, cy + y, degree // 10, 32, INK, weight=700, turn=angle % 360)
            taken += _frame((x - 18, cy + y - 16, x + 18, cy + y + 16))
    pen.poly([(0, cy - radius + 3), (-15, cy - radius + 30), (15, cy - radius + 30)], AMBER)
    return taken


def _pointers(pen, cy, radius, top, pointers, start):
    """Radio pointers near the ring only: the head shows the station, one bar for set 1 and two for set 2."""
    drawn, rows = [], {'1': 0, '2': 0}
    for name, bearing in pointers.items():
        _one_of('nd', 'ptr', name, POINTERS)
        colour, bars = CYAN if name.startswith('VOR') else PURPLE, (0,) if name.endswith('1') else (-7, 7)
        with pen.group(f'translate(0 {cy}) rotate({bearing - top:.1f})'):
            for x in bars:
                pen.line(x, -start, x, 40 - radius, colour, 5, cap='butt')
                pen.line(x, start, x, radius - 6, colour, 5, cap='butt')
            pen.poly([(0, 4 - radius), (-20, 44 - radius), (20, 44 - radius)], colour)
        for way in (0, 180):
            drawn += [(x, cy + y) for x, y in _along(polar(start, bearing - top + way), polar(radius, bearing - top + way))]
        side, y = -1 if name.endswith('1') else 1, HALF_H - 34 - rows[name[-1]] * 42
        rows[name[-1]] += 1
        pen.text(side * 478, y, name, 32, colour, 'start' if side < 0 else 'end', 700)
        for offset in (bar * .8 for bar in bars):
            pen.line(side * 376, y + offset, side * 340, y + offset, colour, 5, cap='butt')
    return drawn


def _corner(pen, row, label, value):
    """Data line in the upper right corner: small label, large value."""
    y = 36 - HALF_H + row * 44
    pen.text(478, y, value, 40, INK, 'end', 700)
    pen.text(478 - len(value) * 22 - 14, y, label, 27, MUTED, 'end', 600)


def _air_data(pen, p, top):
    """Speeds on one line and wind below, in the upper left corner: the arc rises just beside them."""
    x, y = -478, 36 - HALF_H
    for name in ('gs', 'tas'):
        if p.get(name) is not None:
            label, value = name.upper(), str(p[name])
            pen.text(x, y, label, 27, MUTED, 'start', 600)
            x += len(label) * 17 + 8
            pen.text(x, y, value, 34, INK, 'start', 700)
            x += len(value) * 20 + 22
    if p.get('wind'):
        y, (dx, dy) = y + (46 if x > -478 else 8), polar(30, p['wind']['dir'] + 180 - top)
        pen.arrow(-450 - dx, y - dy, -450 + dx, y + dy, GREEN, 6, size=22)
        pen.text(-414, y, f'{_three(p["wind"]["dir"])}/{p["wind"]["kt"]:02d}', 30, INK, 'start', 700)


def _on_screen(spot, cy, radius):
    return abs(spot[0]) < HALF_W - 24 and abs(spot[1]) < HALF_H - 24 and math.dist(spot, (0, cy)) <= radius + 1


def _route(pen, points, spots, cy, radius, taken, inside, own):
    """Legs, symbols and names; a point beyond the range is not shown, but its leg runs to the edge."""
    legs = [(a, b, point.get('active')) for a, b, point in zip(spots, spots[1:], points[1:])]
    if own and points[0].get('active'):  # no previous point: direct from the present position
        legs.append(((0, cy), spots[0], True))
    with pen.group(clip=inside):
        for a, b, active in sorted(legs, key=lambda leg: bool(leg[2])):
            pen.line(*a, *b, ACTIVE if active else INK, 6 if active else 4)
    shown = [(point, spot) for point, spot in zip(points, spots) if _on_screen(spot, cy, radius)]
    for point, (x, y) in sorted(shown, key=lambda item: bool(item[0].get('active'))):
        star = [polar(22 if k % 2 == 0 else 8, k * 45) for k in range(8)]
        pen.poly([(x + a, y + b) for a, b in star], ACTIVE if point.get('active') else FACE, ACTIVE if point.get('active') else INK, 4)
        taken += [(x + a, y + b) for a, b in star]
    for a, b, _ in legs:
        taken += _along(a, b)
    return shown


def _names(pen, shown, cy, radius, taken):
    """Names beside their points: inside the ring if there is room, over its line otherwise."""
    for point, (x, y) in shown:
        choices = []
        for dx, dy, anchor in ((28, 0, 'start'), (-28, 0, 'end'), (22, -26, 'start'), (22, 26, 'start'), (-22, -26, 'end'), (-22, 26, 'end'), (0, -42, 'middle'), (0, 42, 'middle'),
                               (22, -48, 'start'), (22, 48, 'start'), (-22, -48, 'end'), (-22, 48, 'end')):
            box = _box(x + dx, y + dy, point['name'], 32, anchor)
            choices.append((box, x + dx, y + dy, anchor))
        choices = [choice for choice in choices if all(_on_screen(corner, cy, math.inf) for corner in _frame(choice[0], 999))]
        choices.sort(key=lambda choice: any(math.dist(corner, (0, cy)) > radius - 4 for corner in _frame(choice[0], 999)))
        box, x, y, anchor = _clearest(choices, taken)
        pen.text(x, y, point['name'], 32, ACTIVE if point.get('active') else INK, anchor, 700, halo=FACE)
        taken += _frame(box)


def _ranges(pen, cy, radius, range_nm, angles, taken, t):
    """Half and full range, written where the map is free."""
    for share in (.5, 1):
        text, choices = f'{number(range_nm * share, t)} NM', []
        for angle in angles:
            reach = radius * share
            while True:
                x, y = polar(reach, angle)
                box = _box(x, y + cy, text, 28)
                if share < 1 or max(math.dist(corner, (0, cy)) for corner in _frame(box, 999)) < radius - 6:
                    break
                reach -= 4
            choices.append((box, x, y + cy))
        box, x, y = _clearest(choices, taken)
        pen.text(x, y, text, 28, MUTED, weight=600, halo=FACE)
        taken += _frame(box)


def nd(pen, p, t):
    """Navigation display: heading up around the aeroplane, or true north up around the central point of a plan."""
    mode, range_nm = p['mode'], p['range_nm']
    _one_of('nd', 'mode', mode, ND_SHOWS)
    for name in p:
        if name not in ('mode', 'hdg', 'range_nm', 'source', 'source_en', *ND_SHOWS[mode]):
            raise ValueError(f'nd: {mode} mode does not show {name}')
    radio, plan = ND_SHOWS[mode] is _RADIO, mode == 'PLAN'
    cy, radius = {'ARC': (240, 484), 'PLAN': (0, 276)}.get(mode, (0, 264))
    top = 0 if plan else p['hdg']
    pen.rect(-HALF_W, -HALF_H, 2 * HALF_W, 2 * HALF_H, FACE, EDGE, 3, 18)
    screen = pen.clip(f'<rect x="{-HALF_W}" y="{-HALF_H}" width="{2 * HALF_W}" height="{2 * HALF_H}" rx="18"/>')
    inside = pen.clip(f'<circle cx="0" cy="{cy}" r="{radius}"/>')
    points = p.get('wpts') or []
    spots = [(x, y + cy) for x, y in (polar(point['dist'] / range_nm * radius, point['brg'] - top) for point in points)]
    for point, spot in zip(points, spots):
        if point.get('active') and not _on_screen(spot, cy, radius):
            raise ValueError(f'nd: {point["name"]} is off the screen ({point["dist"]} NM on bearing {point["brg"]}, range {range_nm} NM)')
    taken = [] if plan else [(x, y + cy) for x in (-40, 0, 40) for y in (-36, 0, 30)]
    with pen.group(clip=screen):
        if plan:
            pen.circle(0, 0, radius, 'none', INK, 3)
            for letter, angle in (('N', 0), ('E', 90), ('S', 180), ('W', 270)):
                pen.line(*polar(radius, angle), *polar(radius - 16, angle), INK, 4, cap='butt')
                pen.text(*polar(radius + 24, angle), letter, 34, INK, weight=700)
                taken += _frame(_box(*polar(radius + 24, angle), letter, 34))
            pen.path('M-9 0H9M0 -9V9', stroke=MUTED, width=3)
        else:
            taken += _compass(pen, cy, radius, top, mode != 'ARC')
        if p.get('trk') is not None:
            x, y = polar(radius - 6, p['trk'] - top)
            pen.line(0, cy, x, cy + y, GREEN, 4, dash='16 10', cap='butt')
            pen.poly([(x, cy + y - 17), (x + 13, cy + y), (x, cy + y + 17), (x - 13, cy + y)], FACE, GREEN, 5)
            taken += _along((0, cy), (x, cy + y))
        taken += _pointers(pen, cy, radius, top, p.get('ptr') or {}, 198 if radio else radius * .72)
        if not radio:
            pen.path(f'M{-radius / 2:.1f} {cy}a{radius / 2:.1f} {radius / 2:.1f} 0 1 1 {radius:.1f} 0a{radius / 2:.1f} {radius / 2:.1f} 0 1 1 {-radius:.1f} 0', stroke=EDGE, width=3, dash='10 10')
            shown = _route(pen, points, spots, cy, radius, taken, inside, not plan) if points else []
            _names(pen, shown, cy, radius, taken)
            sides = [side * angle for angle in (60, 45, 75, 30, 90, 120, 135, 150, 105, 15) for side in (-1, 1) if mode != 'ARC' or angle < 80]
            _ranges(pen, cy, radius, range_nm, sides, taken, t)
    if radio:
        for name in ('crs', 'dev'):
            if p.get(name) is None:
                raise ValueError(f'nd: {mode} mode needs {name}')
        _within('nd', p, 'dev', -2, 2)
        to = p.get('to')
        _one_of('nd', 'to', to, (None, 'TO', 'FROM', 'OFF'))
        pen.aeroplane(0, 0, .46, 0, OWN)
        _course(pen, p['crs'] - top, p['dev'], to if mode == 'VOR' or to == 'OFF' else None, 190, 56)
        _corner(pen, 1, 'CRS', f'{_three(p["crs"])}°')
        pen.text(478, 124 - HALF_H, mode, 34, YELLOW, 'end', 700)
    elif not plan:
        pen.aeroplane(0, cy, .5, 0, AMBER)
    if not plan:
        _corner(pen, 0, 'HDG', f'{_three(p["hdg"])}°')
    _air_data(pen, p, top)
    return 2 * HALF_W, 2 * HALF_H + 4


# ------------------------------------------------------------- traffic display
TRAFFIC = {'other': CYAN, 'proximate': CYAN, 'TA': AMBER, 'RA': RED}
_RATES = ((0, 0), (500, 27), (1000, 52), (2000, 92), (4000, 132), (6000, 164))  # ft/min -> degrees from the zero


def _rate_angle(fpm):
    """Angle of a vertical speed on the dial: zero at nine o'clock, climbs above, small rates spread out."""
    rate = min(abs(fpm), 6000)
    (r1, a1), (r2, a2) = next(pair for pair in zip(_RATES, _RATES[1:]) if rate <= pair[1][0])
    return 270 + math.copysign(a1 + (a2 - a1) * (rate - r1) / (r2 - r1), fpm)


def _advisory_dial(pen, cx, vsi, t):
    """Vertical speed indicator with the arcs of a resolution advisory: red to avoid, green to fly."""
    _within('tcas', vsi, 'fpm', -6000, 6000, 'ft/min')
    with pen.group(f'translate({cx} 0)'):
        _case(pen, 252)
        for colour, width in (('red', 20), ('green', 34)):
            for low, high in map(sorted, vsi.get(colour) or []):
                pen.arc(250 - width / 2, _rate_angle(low), _rate_angle(high), RED if colour == 'red' else GREEN, width)
        for rate in (0, 500, 1000, 1500, 2000, 3000, 4000, 5000, 6000):
            for angle in {_rate_angle(rate), _rate_angle(-rate)}:
                pen.line(*polar(248, angle), *polar(210 if rate in (0, 1000, 2000, 4000, 6000) else 224, angle), INK, 5, cap='butt')
        with pen.group(f'rotate({_rate_angle(vsi["fpm"]):.2f})'):
            pen.poly([(-9, 44), (9, 44), (7, -160), (0, -200), (-7, -160)], INK)
        pen.circle(0, 0, 20, '#2b3846', INK, 3)
    for rate in (0, 1000, 2000, 4000, 6000):
        for angle in {_rate_angle(rate), _rate_angle(-rate)}:
            x, y = polar(180, angle)
            pen.text(cx + x, y, rate // 1000, 42, INK, weight=700, halo=FACE)
    pen.lines(cx + 126, 0, [t('× 1 000', '× 1,000'), 'ft/min'], 28, MUTED, gap=1.15)


def _traffic(pen, x, y, item):
    """Standard symbol, relative altitude in hundreds of feet on the side of the traffic, arrow beyond 500 ft/min."""
    kind, colour, rel, trend = item['type'], TRAFFIC[item['type']], item.get('rel'), item.get('trend')
    if kind == 'TA':
        pen.circle(x, y, 23, colour)
    elif kind == 'RA':
        pen.rect(x - 22, y - 22, 44, 44, colour)
    else:
        pen.poly([(x, y - 27), (x + 21, y), (x, y + 27), (x - 21, y)], colour if kind == 'proximate' else FACE, colour, 5)
    if rel is not None:
        pen.text(x, y + (-48 if rel > 0 else 48), f'{rel:+03d}'.replace('-', '−') if rel else '00', 38, colour, weight=700, halo=FACE)
    if trend:
        way = -1 if trend == 'up' else 1
        pen.arrow(x + 42, y - way * 25, x + 42, y + way * 25, colour, 6, size=20)


def tcas(pen, p, t):
    """Traffic around the aeroplane, nose up, alone or beside the vertical speed indicator."""
    range_nm, vsi = p['range_nm'], p.get('vsi')
    cx, half, cy = (287, 278, 107) if vsi else (0, 400, 107)
    unit = 360 / range_nm
    if vsi:
        _advisory_dial(pen, -286, vsi, t)
    pen.rect(cx - half, -320, 2 * half, 640, FACE, EDGE, 3, 18)
    screen = pen.clip(f'<rect x="{cx - half}" y="-320" width="{2 * half}" height="640" rx="18"/>')
    spots, taken = [], _frame((cx - 40, cy - 40, cx + 40, cy + 40))
    for item in p['traffic']:
        _one_of('tcas', 'type', item['type'], TRAFFIC)
        _one_of('tcas', 'trend', item.get('trend'), ('up', 'down', '', None))
        if item.get('rel') is not None:
            _within('tcas', item, 'rel', -99, 99, 'hundreds of feet')
        x, y = polar(item['dist'] * unit, item['brg'])
        if abs(x) > half - 44 or not -366 <= y <= 153:
            raise ValueError(f'tcas: the traffic at bearing {item["brg"]}, {item["dist"]} NM is off the screen (range {range_nm} NM ahead, {153 / unit:.1f} behind, {(half - 44) / unit:.1f} abeam)')
        spots.append((cx + x, cy + y))
        taken += _frame((cx + x - 40, cy + y - 66, cx + x + 54, cy + y + 66))
    rings = [range_nm] + ([range_nm / 2] if range_nm > 8 else []) + ([2] if 2 * unit > 52 else [])
    with pen.group(clip=screen):
        for reach in rings:
            if reach == 2:
                for hour in range(12):
                    x, y = polar(2 * unit, hour * 30)
                    pen.circle(cx + x, cy + y, 5, INK)
            else:
                pen.circle(cx, cy, reach * unit, 'none', EDGE, 3)
        for reach in rings:
            text, choices = f'{number(reach, t)} NM', []
            for angle in (-45, 45, -30, 30, -15, 15, 135, -135, 165, 195, 90, -90, 180):
                clear = 20 + 32 * abs(math.sin(math.radians(angle))) if reach == 2 else 0  # beside the dots, on the line of a plain ring
                x, y = polar(reach * unit + clear, angle)
                box = _box(cx + x, cy + y, text, 28)
                if cx - half + 8 < box[0] and box[2] < cx + half - 8 and box[3] < 312:
                    choices.append((box, cx + x, cy + y))
            box, x, y = _clearest(choices, taken)
            pen.text(x, y, text, 28, MUTED, weight=600, halo=FACE)
            taken += _frame(box)
    pen.aeroplane(cx, cy, .42, 0, INK)
    for item, spot in sorted(zip(p['traffic'], spots), key=lambda pair: list(TRAFFIC).index(pair[0]['type'])):
        _traffic(pen, *spot, item)
    return (1134, 644) if vsi else (806, 644)
