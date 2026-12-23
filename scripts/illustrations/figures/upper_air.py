"""Upper-air charts: contour lines of a pressure level and high-level significant weather."""
import math
from .pen import DARK, GREY, INK, MUTED
from .weather import BLUE, CHART, _symbol, barb, front_symbols

UNIT, TOP = 10, -277   # drawing size of one unit of the contract, the same across and down; upper edge of the map
SLATE, BROWN, WHITE = '#4a5f73', '#a8480a', '#ffffff'


class _Chart:
    """Light map, 100 units across and 60 down, under its title. It knows what is drawn, so that a label finds a free place."""

    def __init__(self, pen, left, title, legend):
        self.pen, self.left, self.taken = pen, left, []
        pen.text(left + 4, TOP - 25, title, 33, INK, 'start', 700)
        pen.text(left + 26 + len(title) * 17.3, TOP - 25, legend, 26, MUTED, 'start')
        pen.text(left + 100 * UNIT - 34, TOP - 25, 'N', 30, INK, weight=700)
        pen.arrow(left + 100 * UNIT - 10, TOP - 8, left + 100 * UNIT - 10, TOP - 44, INK, 4, size=17)
        pen.rect(left, TOP, 100 * UNIT, 60 * UNIT, CHART, GREY, 3, 14)
        self.clip = pen.clip(f'<rect x="{left}" y="{TOP}" width="{100 * UNIT}" height="{60 * UNIT}" rx="14"/>')

    def place(self, x, y):
        return self.left + x * UNIT, TOP + y * UNIT

    def holds(self, x, y, margin=0):
        return self.left + margin <= x <= self.left + 100 * UNIT - margin and TOP + margin <= y <= TOP + 60 * UNIT - margin

    def reserve(self, spots, half_w, half_h, enough=9, but=None, optional=False):
        """First spot where a box of this size has enough room, otherwise the least crowded one; the box is then taken.

        `but` is a line that the box may cover. None when no spot is on the map, or when an optional label would be crowded.
        """
        others = [spot for group in self.taken if group is not but for spot in group]
        fitting = ((x, y) for x, y in spots if self.holds(x - half_w, y - half_h, 6) and self.holds(x + half_w, y + half_h, 6))
        best, room = clearest(fitting, half_w, half_h, others, enough)
        if best is None or optional and room < enough:
            return None
        self.taken.append(box_points(*best, half_w, half_h))
        return best

    def points(self, points):
        """Lettered points of the question, drawn where they are."""
        for letter, spot in points.items():
            self.pen.marker(*self.place(*spot), letter, r=24)


def clearest(spots, half_w, half_h, others, enough):
    """First spot where a box keeps `enough` room from the other points, otherwise the least crowded one, with its room."""
    best, room = None, -math.inf
    for x, y in spots:
        gaps = [math.hypot(max(0, abs(a - x) - half_w), max(0, abs(b - y) - half_h)) for a, b in others]
        free = min(gaps, default=enough) or -gaps.count(0)
        if free > room:
            best, room = (x, y), free
        if free >= enough:
            break
    return best, room


def box_points(x, y, half_w, half_h):
    """Points that stand for a box when other labels look for a place."""
    return [(x + i * half_w / 3, y + j * half_h / 2) for i in range(-3, 4) for j in range(-2, 3)]


def around(x, y, reach=100, step=8):
    """Places around a point, the nearest first."""
    steps = range(-reach, reach + 1, step)
    return [(x + a, y + b) for a, b in sorted(((a, b) for a in steps for b in steps), key=lambda shift: math.hypot(*shift))]


def _curve(points, closed=False):
    """Smooth line through the points, as a list of close points.

    Directions come from a centripetal Catmull-Rom curve, and lengths from a circle: uneven points make no loop, and four points make a round one.
    """
    points = [point for i, point in enumerate(points) if not i or point != points[i - 1]]
    if len(points) < 2:
        raise ValueError(f'a line needs at least two different points, not {len(points)}')
    if closed:
        ring = points[:-1] if points[0] == points[-1] else points
        padded = [ring[-1], *ring, ring[0], ring[1]]
    else:
        mirror = lambda a, b: (2 * a[0] - b[0], 2 * a[1] - b[1])
        padded = [mirror(points[0], points[1]), *points, mirror(points[-1], points[-2])]
    ways = []
    for a, b, c in zip(padded, padded[1:], padded[2:]):
        before, after = math.sqrt(math.dist(a, b)), math.sqrt(math.dist(b, c))
        way = [(q - p) / before - (r - p) / (before + after) + (r - q) / after for p, q, r in zip(a, b, c)]
        size = math.hypot(*way) or 1
        ways.append((way[0] / size, way[1] / size))
    line = [padded[1]]
    for b, c, leave, reach in zip(padded[1:], padded[2:], ways, ways[1:]):
        length = math.dist(b, c)
        pull = lambda way: length * 2 / 3 / max(1, 1 + (way[0] * (c[0] - b[0]) + way[1] * (c[1] - b[1])) / length)
        m, n = [b[k] + leave[k] * pull(leave) for k in (0, 1)], [c[k] - reach[k] * pull(reach) for k in (0, 1)]
        steps = max(2, round(length / 10))
        for u in (i / steps for i in range(1, steps + 1)):
            line.append(tuple((1 - u) ** 3 * b[k] + 3 * u * (1 - u) ** 2 * m[k] + 3 * u * u * (1 - u) * n[k] + u ** 3 * c[k] for k in (0, 1)))
    return line


def _crossing(a, b):
    """First place where two lines cross or touch, or None."""
    side = lambda p, q, r: (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
    a, b = a[::3] + a[-1:], b[::3] + b[-1:]
    for p, q in zip(a, a[1:]):
        for r, s in zip(b, b[1:]):
            near = all(min(p[k], q[k]) <= max(r[k], s[k]) and min(r[k], s[k]) <= max(p[k], q[k]) for k in (0, 1))
            if near and side(p, q, r) * side(p, q, s) <= 0 and side(r, s, p) * side(r, s, q) <= 0:
                return p
    return None


# ------------------------------------------------------------------ contour lines of a pressure level
SHAFT, FLAG = 112, 40   # wind barb: length of the shaft, width of a pennant (`barb` makes it .36 of the shaft)


def _barb_room(wind, x, y):
    """Points covered by the shaft, and by the pennants and barbs, of a station."""
    speed, turn = round(wind['kt'] / 5) * 5, math.radians(wind['dir'])
    strokes = speed % 50 // 10 + (speed % 10 > 0)
    inner = SHAFT - FLAG * (speed // 50 * .62 + max(0, strokes - 1) * .36)   # foot of the last barb
    if inner < 6:
        raise ValueError(f'wind of {wind["kt"]} kt at x={wind["x"]}, y={wind["y"]}: too many barbs for one shaft (180 kt at most)')
    turned = lambda across, reach: (x + across * math.cos(turn) + reach * math.sin(turn), y + across * math.sin(turn) - reach * math.cos(turn))
    return ([turned(0, reach) for reach in range(0, SHAFT + 1, 8)],
            [turned(across, reach + across * .4) for across in (4, 14, 27, FLAG) for reach in range(round(inner), SHAFT + 4, 8)])


def contour(pen, p, t):
    winds, letters = p.get('winds') or [], p.get('points') or {}
    legend = [t('Hauteurs en dam', 'Heights in dam')] + [t('vent en kt', 'wind in kt')] * bool(winds) + [t('température en °C', 'temperature in °C')] * any('t' in wind for wind in winds)
    chart = _Chart(pen, -50 * UNIT, p['level'], ' · '.join(legend))
    lines = []
    for line in p['lines']:
        points = [chart.place(*point) for point in line['pts']]
        lines.append((line['h'], _curve(points, closed=points[0] == points[-1])))
    for i, (height, line) in enumerate(lines):
        for other, second in lines[i + 1:]:
            if height != other and (spot := _crossing(line, second)):
                raise ValueError(f'contour lines {height} and {other} cross near x={(spot[0] - chart.left) / UNIT:.0f}, y={(spot[1] - TOP) / UNIT:.0f}')
    with pen.group(clip=chart.clip):
        for _, line in lines:
            pen.poly(line, 'none', SLATE, 4, closed=False)
    chart.taken += [line for _, line in lines] + [box_points(*chart.place(*spot), 24, 24) for spot in letters.values()]
    rooms = []
    for wind in winds:
        name, (x, y) = f'wind at x={wind["x"]}, y={wind["y"]}', chart.place(wind['x'], wind['y'])
        shaft, barbs = _barb_room(wind, x, y)
        if not all(chart.holds(*spot, 4) for spot in shaft + barbs):
            raise ValueError(f'{name}: its barb would leave the chart, move it away from the edge')
        for letter, spot in letters.items():
            if min(math.dist(chart.place(*spot), place) for place in barbs) < 25:
                raise ValueError(f'point {letter} hides the barbs of the {name}')
        for other, *room in rooms:
            if min(math.dist(a, b) for mine, theirs in ((barbs, room[0] + room[1]), (shaft, room[1])) for a in mine for b in theirs) < 9:
                raise ValueError(f'the barbs of the {name} and of the {other} overlap')
        rooms.append((name, shaft, barbs))
        chart.taken.append(shaft + barbs)
        with pen.group(f'translate({x:.1f} {y:.1f})'):
            barb(pen, wind['dir'], wind['kt'], SHAFT, DARK, 5)
    for wind in winds:
        if 't' in wind:
            spot = chart.reserve(around(*chart.place(wind['x'], wind['y'])), 30, 11, 11)
            pen.text(*spot, f'{wind["t"]:{"+" if wind["t"] else ""}}°'.replace('-', '−'), 27, BLUE, weight=700, halo=CHART)
    for height, line in lines:
        first = None
        for column in (chart.left + 160, chart.left + 840):   # figures of neighbouring lines stand one above the other, as on a real chart
            spots = [spot for spot in line[::2] if not first or math.dist(spot, first) > 330]
            spot = chart.reserve(sorted(spots, key=lambda spot: abs(spot[0] - column)), len(str(height)) * 8, 13, but=line, optional=first is not None)
            if spot:
                pen.text(*spot, height, 27, DARK, weight=600, halo=CHART)
            first = first or spot
        if not first:
            raise ValueError(f'contour line {height} is too close to the edge of the chart to carry its height')
    chart.points(letters)
    return 100 * UNIT, 646


# ------------------------------------------------------------------ high-level significant weather
FEATHER = 44   # width of a pennant on a jet


def _along(line, reach):
    """Point of a line at a distance from its start, and the direction there."""
    for a, b in zip(line, line[1:]):
        length = math.dist(a, b)
        if reach <= length or b is line[-1]:
            ux, uy = (b[0] - a[0]) / length, (b[1] - a[1]) / length
            return (a[0] + ux * reach, a[1] + uy * reach), (ux, uy)
        reach -= length


def _length(line):
    return sum(math.dist(a, b) for a, b in zip(line, line[1:]))


def _area(points, radius=30):
    """Outline of an area: the straight sides of the author, with rounded corners, as a list of close points."""
    points = points[:-1] if points[0] == points[-1] else points
    toward = lambda a, b, reach: tuple(p + (q - p) * reach for p, q in zip(a, b))
    outline = []
    for a, b, c in zip(points[-1:] + points, points, points[1:] + points[:1]):
        start, end = toward(b, a, min(.5, radius / math.dist(a, b))), toward(b, c, min(.5, radius / math.dist(b, c)))
        outline += [toward(toward(start, b, u), toward(b, end, u), u) for u in (0, .25, .5, .75, 1)]
    outline.append(outline[0])
    total = _length(outline)
    count = round(total / 10)
    return [_along(outline, total * i / count)[0] for i in range(count)] + outline[:1]


def _inside(x, y, outline):
    return sum((y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1) for (x1, y1), (x2, y2) in zip(outline, outline[1:])) % 2 == 1


def _festoon(outline):
    """Scalloped edge of a cloud area; the bumps are always outside."""
    turn = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(outline, outline[1:]))
    total = _length(outline)
    count = max(6, round(total / 36))
    size = total / count * .56
    feet = [_along(outline, total * i / count)[0] for i in range(count)]
    return f'M{feet[0][0]:.1f} {feet[0][1]:.1f}' + ''.join(f'A{size:.1f} {size:.1f} 0 0 {int(turn > 0)} {x:.1f} {y:.1f}' for x, y in feet[1:] + feet[:1]) + 'Z'


def _flight_level(value):
    """Bare figures of a level written 340, "340" or "FL 340"."""
    return str(value).upper().replace('FL', '').strip()


def _layer(levels):
    """Top then base of a layer given as "base/top": the chart writes the top above the base. XXX is a limit outside the chart."""
    base, top = (_flight_level(level) for level in str(levels).split('/'))
    return [base, top] if base.isdigit() and top.isdigit() and int(base) > int(top) else [top, base]


def _feathers(line, start, kt):
    """Pennants, barbs and half-barb of a jet from a distance along its axis: on the left of the flow, the strongest upstream."""
    speed, drawn = round(kt / 5) * 5, []
    side = lambda reach, across, back: (lambda spot, way: (spot[0] + way[1] * across - way[0] * back, spot[1] - way[0] * across - way[1] * back))(*_along(line, reach))
    for _ in range(speed // 50):
        drawn.append([_along(line, start)[0], side(start, FEATHER, 10), _along(line, start + 27)[0]])
        start += 32
    for size in [1] * (speed % 50 // 10) + [.55] * (speed % 10 > 0):
        drawn.append([_along(line, start)[0], side(start, FEATHER * size, 18 * size)])
        start += 17
    return drawn


def _jets(chart, jets):
    """Jet streams. A jet that starts where the previous one ends is its next part: a double bar shows the change."""
    pen, streams = chart.pen, []
    for jet in jets:
        if streams and streams[-1][-1]['pts'][-1] == jet['pts'][0]:
            streams[-1].append(jet)
        else:
            streams.append([jet])
    labels = []
    for parts in streams:
        line = [spot for spot in _curve([chart.place(*point) for i, part in enumerate(parts) for point in part['pts'][i > 0:]]) if chart.holds(*spot, 6)]
        total = _length(line) if len(line) > 1 else 0
        if total < 60:
            raise ValueError(f'the jet of {parts[0]["kt"]} kt is too short or outside the chart')
        stop, tip = _along(line, total - 30)[0], line[-1]
        back = ((stop[0] - tip[0]) / 30, (stop[1] - tip[1]) / 30)
        axis = [spot for spot in line if math.dist(spot, tip) > 24]
        pen.poly(axis, 'none', DARK, 9, closed=False)
        pen.poly([tip, (stop[0] - back[1] * 18, stop[1] + back[0] * 18), (stop[0] + back[1] * 18, stop[1] - back[0] * 18)], DARK)
        chart.taken.append(line)
        limits = [0]
        for part in parts[:-1]:
            joint = chart.place(*part['pts'][-1])
            nearest = min(range(len(line)), key=lambda i: math.dist(line[i], joint))
            limits.append(_length(line[:nearest + 1]))
            (x, y), (ux, uy) = _along(line, limits[-1])
            for shift in (-6, 6):
                x1, y1 = x + ux * shift, y + uy * shift
                pen.line(x1 + uy * 24, y1 - ux * 24, x1 - uy * 24, y1 + ux * 24, DARK, 5, cap='butt')
            chart.taken.append([(x + uy * k, y - ux * k) for k in range(-26, 27, 4)])
        for part, low, high in zip(parts, limits, limits[1:] + [total - 30]):
            labels.append((part, line, low + 16, high - 10))
    for part, line, low, high in labels:
        speed = round(part['kt'] / 5) * 5
        depth = speed // 50 * 32 + (speed % 50 // 10 + (speed % 10 > 0)) * 17
        if high - low < depth:
            raise ValueError(f'the jet of {part["kt"]} kt is too short to carry its pennants and barbs: draw it at least {math.ceil((depth + 60) / UNIT)} units long')
        others = [spot for group in chart.taken if group is not line for spot in group]
        middle, best = (low + high - depth) / 2, None
        for shift in sorted(range(-round((high - low - depth) / 2), round((high - low - depth) / 2) + 1, 8), key=abs) or [0]:
            drawn = _feathers(line, middle + shift, part['kt'])
            covered = [tuple(p + (q - p) * k / 4 for p, q in zip(stroke[0], stroke[1])) for stroke in drawn for k in range(5)]
            room = min((math.dist(a, b) for a in covered for b in others), default=99)
            if not best or room > best[0]:
                best = room, drawn, covered, middle + shift + depth / 2
            if room > 12:
                break
        for stroke in best[1]:
            pen.poly(stroke, DARK) if len(stroke) == 3 else pen.line(*stroke[0], *stroke[1], DARK, 6)
        chart.taken.append(best[2])
        rows = [f'FL {_flight_level(part["fl"])}', *([part['depth']] if part.get('depth') else [])]
        (x, y), (ux, uy) = _along(line, best[3])
        half_w, half_h = max(len(row) for row in rows) * 7.6, 15 * len(rows)
        gap = 14 + abs(uy) * half_w + abs(ux) * half_h
        yield rows, half_w, half_h, (x - uy * gap, y + ux * gap)


def _tropopause(pen, x, y, level, hl):
    """Level of the tropopause; the box of a high points up, the box of a low points down."""
    if hl not in ('H', 'L', '', None):
        raise ValueError(f'tropopause {level}: hl is H, L or empty, not {hl!r}')
    if not hl:
        pen.rect(x - 34, y - 20, 68, 40, WHITE, DARK, 4)
        return pen.text(x, y, level, 28, DARK, weight=700)
    up = 1 if hl == 'H' else -1
    pen.poly([(x, y - 54 * up), (x + 34, y - 28 * up), (x + 34, y + 38 * up), (x - 34, y + 38 * up), (x - 34, y - 28 * up)], WHITE, DARK, 4)
    pen.text(x, y - 19 * up, hl, 28, DARK, weight=700)
    pen.text(x, y + 16 * up, level, 28, DARK, weight=700)


def _cloud_label(chart, area, outline):
    """Name and levels of a cloud area, inside it when they fit, otherwise beside it with a line to it."""
    text = area['text'].split()
    names = [' '.join(text[:-1]), text[-1]] if len(area['text']) > 8 and len(text) > 1 else [area['text']]
    rows = names + _layer(area['fl'])
    half_w, half_h = max(len(row) for row in rows) * 7.8, 14 * len(rows)
    x, y = (sum(values) / len(outline) for values in zip(*outline))
    grid = around(x, y, 360, 12)
    fits = [(a, b) for a, b in grid if all(_inside(a + i * half_w, b + j * half_h, outline) for i in (-1, 0, 1) for j in (-1, 0, 1))]
    spot = chart.reserve(fits, half_w, half_h, 5, optional=True)
    if not spot:
        beside = [(a, b) for a, b in grid if not _inside(a, b, outline)]
        spot = chart.reserve(beside, half_w, half_h, 28)
        if not spot:
            raise ValueError(f'no room on the chart for the text of the cloud area {area["text"]}')
        near = min(outline, key=lambda edge: math.dist(edge, spot))
        along = min((half_w + 4) / (abs(near[0] - spot[0]) or 1e-6), (half_h + 2) / (abs(near[1] - spot[1]) or 1e-6), .6)
        far = 1 - 14 / math.dist(near, spot)   # up to the bumps, not through them
        chart.pen.line(*(spot[k] + (near[k] - spot[k]) * end for end in (along, far) for k in (0, 1)), DARK, 4)
    chart.pen.lines(*spot, rows, 26, DARK, weight=600, gap=1.08, halo=CHART)


def _turbulence_key(pen, x, areas):
    """Legend of the numbered areas of clear-air turbulence."""
    pen.text(x + 66, TOP - 25, 'CAT', 30, INK, weight=700)
    for i, area in enumerate(areas):
        y = TOP + i * 121
        pen.rect(x, y, 132, 112, CHART, GREY, 3, 10)
        _number(pen, x + 28, y + 27, area['id'])
        with pen.group(f'translate({x + 90} {y + 27}) scale(.5)'):
            _symbol(pen, {'MOD': 'turbulence_moderate', 'SEV': 'turbulence_severe'}[area['sev']])
        top, base = _layer(area['fl'])
        pen.text(x + 66, y + 64, top, 27, DARK, weight=700)
        pen.text(x + 66, y + 92, base, 27, DARK, weight=700)


def _number(pen, x, y, number):
    pen.rect(x - 19, y - 19, 38, 38, WHITE, BROWN, 4)
    pen.text(x, y, number, 27, DARK, weight=700)


def swhigh(pen, p, t):
    turbulence, clouds, letters = p.get('cat') or [], p.get('cb') or [], p.get('points') or {}
    for area in turbulence:
        if area['sev'] not in ('MOD', 'SEV'):
            raise ValueError(f'turbulence area {area["id"]}: sev is MOD or SEV, not {area["sev"]!r}')
    if len(turbulence) > 5:
        raise ValueError(f'{len(turbulence)} turbulence areas: the legend holds five')
    left = -(100 * UNIT + 140 * bool(turbulence)) / 2
    valid = f' · {t("VALIDE", "VALID")} {p["valid"]}' if p.get('valid') else ''
    chart = _Chart(pen, left, t('TEMSI haute altitude', 'High-level SIGWX'), p['fl'] + valid)
    fixed = [(f'the tropopause {_flight_level(box["fl"])}', *chart.place(box['x'], box['y']), 36, 46 if box.get('hl') else 22) for box in p.get('tropo') or []]
    fixed += [(f'point {letter}', *chart.place(*spot), 24, 24) for letter, spot in letters.items()]
    for i, (name, x, y, half_w, half_h) in enumerate(fixed):
        for other, a, b, wide, high in fixed[:i]:
            if abs(x - a) < half_w + wide and abs(y - b) < half_h + high:
                raise ValueError(f'{name} hides {other}: move one of them')
        chart.taken.append(box_points(x, y, half_w, half_h))
    outlines = [_area([chart.place(*point) for point in area['pts']]) for area in clouds + turbulence]
    chart.taken += outlines
    with pen.group(clip=chart.clip):
        for outline in outlines[:len(clouds)]:
            pen.path(_festoon(outline), WHITE, BLUE, 5)
        for outline in outlines[len(clouds):]:
            pen.poly(outline, 'none', BROWN, 6, dash='20 15')
        for front in p.get('fronts') or []:
            if front['type'] not in ('cold', 'warm', 'occlusion', 'stationary'):
                raise ValueError(f'front type is cold, warm, occlusion or stationary, not {front["type"]}')
            line = _curve([chart.place(*point) for point in front['pts']])
            chart.taken.append(line)
            front_symbols(pen, line, front['type'])
        levels = list(_jets(chart, p.get('jets') or []))
    for box in p.get('tropo') or []:
        _tropopause(pen, *chart.place(box['x'], box['y']), _flight_level(box['fl']), box.get('hl'))
    for rows, half_w, half_h, (x, y) in levels:
        spot = chart.reserve(around(x, y, 60, 6), half_w, half_h, 6) or (x, y)
        pen.lines(*spot, rows, 27, DARK, weight=700, gap=1.1, halo=CHART)
    for area, outline in zip(turbulence, outlines[len(clouds):]):
        spot = chart.reserve(outline, 20, 20, 8, but=outline)
        if not spot:
            raise ValueError(f'turbulence area {area["id"]} is outside the chart')
        _number(pen, *spot, area['id'])
    for area, outline in zip(clouds, outlines):
        _cloud_label(chart, area, outline)
    chart.points(letters)
    if turbulence:
        _turbulence_key(pen, left + 100 * UNIT + 12, turbulence)
    return -2 * left, 646
