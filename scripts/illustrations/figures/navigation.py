"""Graphs, airspace sections, wind triangles, geographic grids and fictitious charts."""
import math
from .pen import AMBER, CYAN, DARK, GREEN, GREY, INK, MUTED, PAPER, PURPLE, RED, fit, polar, smooth, words

COLOURS = [CYAN, AMBER, PURPLE, GREEN, RED, INK]
BLUE, MAGENTA = '#1f5fbf', '#b0307a'


def number(value, t, decimals=None):
    """Number written as in the text of the question, in French or in English."""
    if decimals is None:
        decimals = next(d for d in range(5) if abs(value - round(value, d)) < 1e-9 or d == 4)
    text = f'{value:,.{decimals}f}'.replace('-', '−')
    return t(text.replace(',', ' ').replace('.', ','), text)


def _smooth(points):
    """Catmull-Rom curve through measured points; short lists stay straight lines.

    A vertex between two straight runs is a real corner (an inversion top on a sounding),
    so the curve stops there instead of rounding it off.
    """
    d = f'M{points[0][0]:.1f} {points[0][1]:.1f}'
    if len(points) < 8:
        return d + ''.join(f'L{x:.1f} {y:.1f}' for x, y in points[1:])
    turns = [0] + [_turn(*points[i - 1:i + 2]) for i in range(1, len(points) - 1)] + [0]
    corners = [i for i in range(1, len(points) - 1) if turns[i] > 5 and max(turns[i - 1], turns[i + 1]) < 2]
    for start, end in zip([0] + corners, corners + [len(points) - 1]):
        d += smooth(points[start:end + 1])
    return d


def _turn(a, b, c):
    """Change of direction at b, in degrees."""
    before, after = math.atan2(b[1] - a[1], b[0] - a[0]), math.atan2(c[1] - b[1], c[0] - b[0])
    return abs(math.degrees((after - before + math.pi) % (2 * math.pi) - math.pi))


def _to_line(spot, line):
    """Shortest distance from a spot to a broken line."""
    best = math.inf
    for (x1, y1), (x2, y2) in zip(line, line[1:]):
        length = math.hypot(x2 - x1, y2 - y1) or 1
        u = min(1, max(0, ((spot[0] - x1) * (x2 - x1) + (spot[1] - y1) * (y2 - y1)) / length ** 2))
        best = min(best, math.dist(spot, (x1 + u * (x2 - x1), y1 + u * (y2 - y1))))
    return best


def _label_spot(dot, lines, taken, box):
    """Where to put the letter of a point: beside it, inside the plot, and off every curve."""
    x1, y1, x2, y2 = box
    best, room = None, -math.inf
    for dx, dy in ((34, -30), (34, 30), (-34, -30), (-34, 30), (44, 0), (-44, 0), (0, -44), (0, 44)):
        x, y = dot[0] + dx, dot[1] + dy
        if not (x1 + 26 <= x <= x2 - 26 and y1 + 26 <= y <= y2 - 26):
            continue
        clear = min([_to_line((x, y), line) for line in lines] + [math.dist((x, y), other) - 20 for other in taken])
        if clear >= 28:
            return x, y
        if clear > room:
            best, room = (x, y), clear
    return best or (dot[0] + 34, dot[1] - 30)


def _number_spot(line, others, taken, box):
    """Point of a curve where its number stands clearest of the other curves, of the points and of the frame."""
    x1, y1, x2, y2 = box
    spots = line[1:-1]
    if len(line) < 8:
        spots = [(a[0] + (b[0] - a[0]) * i / 12, a[1] + (b[1] - a[1]) * i / 12) for a, b in zip(line, line[1:]) for i in range(1, 13)]
    clear = lambda spot: min([_to_line(spot, other) for other in others] + [math.dist(spot, other) - 20 for other in taken]
                             + [spot[0] - x1, x2 - spot[0], spot[1] - y1, y2 - spot[1]])
    return max(spots, key=clear)


def xy(pen, p, t):
    x_axis, y_axis = p['x'], p['y']
    curves = p['curves']
    named = [c for c in curves if c.get('label')]
    right = 270 if named else 30
    figures_wide = max(len(number(y_axis[end], t)) for end in ('min', 'max')) * 27 * .54
    left, top, bottom = max(128, 54 + figures_wide), 44 if p.get('bands') else 20, 100 + (44 if p.get('note') else 0)
    width, height = 1130 - left - right, 640 - top - bottom
    x0, y0 = -565 + left, -320 + top
    px = lambda value: x0 + (value - x_axis['min']) / (x_axis['max'] - x_axis['min']) * width
    py = lambda value: y0 + height - (value - y_axis['min']) / (y_axis['max'] - y_axis['min']) * height
    pen.rect(x0, y0, width, height, '#0d1a2b', '#4a6480', 2)
    for i, band in enumerate(p.get('bands') or []):
        a, b = px(band['from']), px(band['to'])
        pen.rect(a, y0, b - a, height, COLOURS[(i + 1) % len(COLOURS)], opacity=.14)
        label = t(band.get('label', ''), band.get('label_en', band.get('label', '')))
        pen.text((a + b) / 2, y0 - 22, label, fit(label, b - a + 20, 26), COLOURS[(i + 1) % len(COLOURS)], weight=600)
    for axis, place, vertical in ((x_axis, px, True), (y_axis, py, False)):
        steps = round((axis['max'] - axis['min']) / axis['step'])
        decimals = max(0, -math.floor(math.log10(axis['step']) + 1e-9)) if axis['step'] < 1 else 0 if float(axis['step']).is_integer() and float(axis['min']).is_integer() else 1
        every = -(-steps // 12) if vertical else 1
        for i in range(steps + 1):
            value = axis['min'] + i * axis['step']
            spot = place(value)
            if vertical:
                pen.line(spot, y0, spot, y0 + height, '#2c4058', 2, cap='butt')
                if i % every == 0:
                    pen.text(spot, y0 + height + 28, number(round(value, 6), t, decimals), 27, INK)
            else:
                pen.line(x0, spot, x0 + width, spot, '#2c4058', 2, cap='butt')
                pen.text(x0 - 14, spot, number(round(value, 6), t, decimals), 27, INK, 'end')
    for axis, zero, vertical in ((x_axis, px, True), (y_axis, py, False)):
        if axis['min'] < 0 < axis['max']:
            spot = zero(0)
            pen.line(*((spot, y0, spot, y0 + height) if vertical else (x0, spot, x0 + width, spot)), '#8fa6bd', 3, cap='butt')
    pen.text(x0 + width / 2, y0 + height + 68, t(x_axis['label'], x_axis.get('label_en', x_axis['label'])), 28, MUTED)
    y_label = t(y_axis['label'], y_axis.get('label_en', y_axis['label']))
    pen.text(-565 + 20, y0 + height / 2, y_label, fit(y_label, height, 28), MUTED, turn=-90)
    clip = pen.clip(f'<rect x="{x0 - 5:.1f}" y="{y0 - 5:.1f}" width="{width + 10:.1f}" height="{height + 10:.1f}"/>')
    with pen.group(clip=clip):
        if p.get('area'):
            pen.poly([(px(x), py(y)) for x, y in p['area']], CYAN, 'none', opacity=.2)
            pen.poly([(px(x), py(y)) for x, y in p['area']], 'none', MUTED if curves else CYAN, 5)
        for i, curve in enumerate(curves):
            pen.path(_smooth([(px(x), py(y)) for x, y in curve['pts']]), stroke=COLOURS[i % len(COLOURS)], width=6)
    legend = []
    for curve in named:
        lines = ['']
        for word in words(t(curve['label'], curve.get('label_en', curve['label']))):
            if lines[-1] and len(lines[-1]) + len(word) > 11:
                lines.append('')
            lines[-1] = f'{lines[-1]} {word}'.strip()
        legend.append((COLOURS[curves.index(curve) % len(COLOURS)], lines, min(26, min(fit(line, right - 88, 26) for line in lines))))
    gap = min(66, (height - 26 - sum(len(lines) * size * 1.15 for _, lines, size in legend)) / max(1, len(named)))
    y = y0 + 26
    for colour, lines, size in legend:
        pen.line(x0 + width + 24, y, x0 + width + 66, y, colour, 7, cap='butt')
        for j, line in enumerate(lines):
            pen.text(x0 + width + 78, y + j * size * 1.15, line, size, colour, 'start', 600)
        y += len(lines) * size * 1.15 + gap
    dots = {letter: (px(x), py(y)) for letter, (x, y) in (p.get('points') or {}).items()}
    lines = [[(px(x), py(y)) for x, y in curve['pts']] for curve in curves]
    if p.get('area'):
        lines.append([(px(x), py(y)) for x, y in [*p['area'], p['area'][0]]])
    box = (x0, y0, x0 + width, y0 + height)
    numbers = []
    for i, curve in enumerate(curves):
        name = (curve.get('label') or '').split()[-1:]
        if name and name[0].isdigit():
            others = [line for j, line in enumerate(lines) if j != i]
            numbers.append((_number_spot(lines[i], others, [*dots.values(), *(spot for spot, *_ in numbers)], box), name[0], COLOURS[i % len(COLOURS)]))
    for spot, name, colour in numbers:
        pen.marker(*spot, name, colour)
    badges = []
    for letter, dot in dots.items():
        others = [other for name, other in dots.items() if name != letter] + [spot for spot, *_ in numbers]
        badges.append((letter, _label_spot(dot, lines, others + [spot for _, spot in badges], box)))
    for dot in dots.values():
        pen.circle(*dot, 8, INK, DARK, 2)
    for letter, spot in badges:
        pen.marker(*spot, letter)
    if p.get('note'):
        note = t(p['note'], p.get('note_en', p['note']))
        pen.text(0, 298, note, fit(note, 1090, 26), AMBER)
    return 1130, 640


def airspace(pen, p, t):
    x0, y0, width, height = -430, -300, 980, 560
    top = p['max_ft']
    px, py = (lambda value: x0 + value / 100 * width), (lambda feet: y0 + height - min(feet, top) / top * height)
    pen.rect(x0, y0, width, height, '#12304c', '#4a6480', 2)
    step = next(s for s in (500, 1000, 2000, 2500, 5000, 10000) if top / s <= 9)
    pen.text(-560, y0 + height / 2, 'ft AMSL', 27, MUTED, turn=-90)
    ground = p.get('terrain_ft') or 0
    tints = [CYAN, AMBER, PURPLE, GREEN, RED]
    frames, labels = [], []  # drawn over the grid lines; a label is (x, y, text, size, colour, weight)
    for i, zone in enumerate(p['zones']):
        colour = tints[i % len(tints)]
        a, b, high, low = px(zone['from']), px(zone['to']), py(zone['top']), py(max(zone['floor'], ground))
        pen.rect(a, high, b - a, low - high, colour, opacity=.17)
        frames.append((a, high, b - a, low - high, 'none', colour, 4))
        name = t(zone['name'], zone.get('name_en', zone['name']))
        cls = t(f'Classe {zone["cls"]}', f'Class {zone["cls"]}') if len(str(zone.get('cls', ''))) == 1 else str(zone.get('cls', ''))
        lines = [(name, 29, 700)] + ([(cls, 27, 600)] if cls else [])
        room, tall = b - a - 16, low - high
        spots = [(px(x), py(feet)) for x, feet in (p.get('points') or {}).values()]
        inside = [x for x, y in spots if a - 30 < x < b + 30 and high < y < low]
        centre = (a + b) / 2
        if inside and room > 250:  # keep the name clear of the lettered points
            choices = [a + 115, centre, b - 115]
            centre = max(choices, key=lambda x: (min(120, min(abs(x - spot) for spot in inside)), x == choices[1]))
            room = min(room, 220)
        if tall > 96 and room > 150:  # limits written along the inner edges
            for y, limit in ((high + 19, zone.get('top_label', '')), (low - 19, zone.get('floor_label', ''))):
                labels.append(((a + b) / 2, y, limit, fit(limit, b - a - 16, 23), INK, 400))
            shown = lines if tall > 130 else [(f'{name} · {cls}' if cls else name, 27, 700)]
        else:
            limits = f'{zone.get("floor_label", "")} – {zone.get("top_label", "")}'
            shown = [(name, 25, 700), (cls, 22, 600), (limits, 20, 400)] if tall > 96 else [(f'{name} {cls}', 27, 700), (limits, 22, 400)] if tall > 62 else [(f'{name} {cls}', 22, 700)]
        if tall > 26:
            for j, (value, size, weight) in enumerate(shown):
                labels.append((centre, (high + low) / 2 + (j - (len(shown) - 1) / 2) * size * 1.25, value, fit(value, room, size, 13), colour, weight))
    for feet in range(0, int(top) + 1, step):
        pen.text(x0 - 14, py(feet), number(feet, t), 26, INK, 'end')
        gaps = sorted((x - len(value) * size * .3 - 8, x + len(value) * size * .3 + 8)
                      for x, y, value, size, _, _ in labels if value and abs(y - py(feet)) < size * .6)
        start = x0
        for left, right in gaps + [(x0 + width, 0)]:
            if left > start:
                pen.line(start, py(feet), left, py(feet), '#27455f', 2, dash='6 10', cap='butt')
            start = max(start, right)
    for frame in frames:
        pen.rect(*frame)
    for x, y, value, size, colour, weight in labels:
        pen.text(x, y, value, size, colour, weight=weight)
    if ground:
        band = py(0) - py(ground)
        pen.rect(x0, py(ground), width, band, '#5a6b43')
        thin = band < 32  # no room for a readable text inside: it stands on the ground
        pen.text(x0 + 16, py(ground) - 17 if thin else py(0) - band / 2, t(f'Relief {number(ground, t)} ft', f'Terrain {number(ground, t)} ft'), 23, '#b9cc9a' if thin else INK, 'start')
    else:
        pen.line(x0, py(0), x0 + width, py(0), '#7d9160', 9, cap='butt')
    for letter, (x, feet) in (p.get('points') or {}).items():
        pen.marker(px(x), py(feet), letter, r=22)
    return 1150, 640


def triangle(pen, p, t):
    """1 = ground vector, 2 = air vector, 3 = wind vector; conventional one, two and three arrowheads."""
    track, heading, wind_from = p['track'], p['heading'], p['wind_from']
    drift = math.radians((track - heading + 180) % 360 - 180)
    beta = math.radians((wind_from + 180 - track + 180) % 360 - 180)  # wind direction relative to track
    tas = p.get('tas') or 100
    if p.get('wind_kt') is not None:
        wind = p['wind_kt']
    else:
        wind = abs(tas * math.sin(drift) / math.sin(beta)) if abs(math.sin(beta)) > .02 else abs((p.get('gs') or tas) - tas)
    vector = lambda size, course: (size * math.sin(math.radians(course)), -size * math.cos(math.radians(course)))
    ax, ay = vector(tas, heading)
    wx, wy = vector(wind, wind_from + 180)
    points = [(0, 0), (ax, ay), (ax + wx, ay + wy)]
    span_x = max(x for x, _ in points) - min(x for x, _ in points)
    span_y = max(y for _, y in points) - min(y for _, y in points)
    scale = min(820 / max(span_x, 1), 430 / max(span_y, 1))
    middle = [(max(v) + min(v)) / 2 for v in zip(*points)]
    start, air, ground = [((x - middle[0]) * scale, (y - middle[1]) * scale) for x, y in points]
    inner = [sum(values) / 3 for values in zip(start, air, ground)]
    for a, b, colour, heads, label in ((start, ground, AMBER, 2, '1'), (start, air, INK, 1, '2'), (air, ground, CYAN, 3, '3')):
        pen.arrow(*a, *b, colour, 7, heads=heads, at_end=False, size=25)
        x, y = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        length = math.dist(a, b) or 1
        nx, ny = (b[1] - a[1]) / length, -(b[0] - a[0]) / length
        if nx * (x - inner[0]) + ny * (y - inner[1]) < 0:
            nx, ny = -nx, -ny
        pen.marker(x + nx * 52, y + ny * 52, label, colour, r=25)
    pen.circle(*start, 9, INK)
    pen.arrow(-520, -170, -520, -262, MUTED, 5, size=20)
    pen.text(-520, -286, 'N', 30, MUTED, weight=700)
    return 1120, 620


def _degrees(value, positive, negative, fine=True):
    whole, minutes = int(abs(value) + 1e-9), round((abs(value) - int(abs(value) + 1e-9)) * 60)
    side = '' if abs(value) < 1e-9 and positive == 'E' else (positive if value >= 0 else negative)
    return f'{whole:0{3 if positive == "E" else 2}d}°' + (f'{minutes:02d}′' if fine else '') + side


def grid(pen, p, t):
    (south, north), (west, east) = p['lat'], p['lon']
    ratio = math.cos(math.radians((south + north) / 2))
    unit = min(900 / ((east - west) * ratio), 520 / (north - south))
    width, height = (east - west) * ratio * unit, (north - south) * unit
    px, py = (lambda lon: -width / 2 + 50 + (lon - west) * ratio * unit), (lambda lat: height / 2 - 30 - (lat - south) * unit)
    pen.rect(-560, -310, 1120, 620, PAPER, GREY, 3, 14)
    fine, steps = 5 if unit > 200 else 10, p.get('step')   # steps in degrees of latitude and longitude, for an ocean
    for low, high, place, vertical in ((west, east, px, True), (south, north, py, False)):
        apart = steps[vertical] * 60 if steps else fine
        for i in range(int((high - low) * 60 / apart) + 1):
            value = low + i * apart / 60
            minutes = round(i * apart) % 60
            weight, colour = (4, '#33424f') if minutes == 0 else (2.4, '#8a99a8') if minutes == 30 else (1.4, '#c3ccd6')
            spot = place(value)
            pen.line(*((spot, py(north), spot, py(south)) if vertical else (px(west), spot, px(east), spot)), colour, weight, cap='butt')
            if minutes == 0 or (minutes == 30 and unit * (ratio if vertical else 1) > (330 if vertical else 150)):
                if vertical:
                    pen.text(spot, py(south) + 28, _degrees(value, 'E', 'W', not steps), 25, DARK, weight=600)
                else:
                    pen.text(px(west) - 12, spot, _degrees(value, 'N', 'S', not steps), 25, DARK, 'end', 600)
    for letter, (lat, lon) in p['points'].items():
        x, y = px(lon), py(lat)
        pen.circle(x, y, 7, DARK)
        pen.marker(x + 26, y - 26, letter, r=20)
    return 1120, 620


# ------------------------------------------------------------- fictitious VFR chart
EDGE = 336   # half the height of a chart 1120 wide: 60 units up measure the same as 60 units across


def _obstacle(pen, x, y, group=False):
    for dx in ((-11, 11) if group else (0,)):
        pen.poly([(x + dx - 13, y + 16), (x + dx, y - 20), (x + dx + 13, y + 16)], 'none', DARK, 4, closed=False)
    pen.circle(x, y + 16, 3.5, DARK)


def _aerodrome(pen, x, y, paved):
    """Civil aerodrome of the French 1/500 000 chart: a circle with four ticks."""
    for across, down in ((0, -1), (1, 0), (0, 1), (-1, 0)):
        pen.line(x + 19 * across, y + 19 * down, x + 31 * across, y + 31 * down, BLUE, 5, cap='butt')
    pen.circle(x, y, 19, '#ffffff', BLUE, 5)
    if paved:
        pen.poly([(x - 21, y + 12), (x + 21, y - 12)], 'none', BLUE, 9)


def map(pen, p, t):  # noqa: A001 - the figure kind is called "map" in the chapter files
    place = lambda x, y: (-560 + x * 11.2, EDGE - y * 11.2)
    pen.rect(-560, -EDGE, 1120, 2 * EDGE, '#f7f3e3', GREY, 3, 14)
    clip = pen.clip(f'<rect x="-560" y="{-EDGE}" width="1120" height="{2 * EDGE}" rx="14"/>')
    order = ['coast', 'lake', 'forest', 'river', 'road', 'motorway', 'railway', 'power_line', 'airspace', 'restricted']
    features = sorted(p['features'], key=lambda f: order.index(f['t']) if f['t'] in order else 99)
    captions = []
    with pen.group(clip=clip):
        for feature in features:
            kind, label = feature['t'], feature.get('label') or ''
            points = [place(*point) for point in feature.get('pts') or []]
            x, y = place(feature['x'], feature['y']) if 'x' in feature else (0, 0)
            if kind == 'coast':
                beyond = math.copysign(EDGE + 20, points[-1][1])
                pen.poly(points + [(points[-1][0], beyond), (points[0][0], beyond)], '#a9d3ea', 'none')
                pen.path(_smooth(points), stroke=BLUE, width=4)
            elif kind in ('lake', 'forest'):
                radius = feature.get('r', 4) * 11.2
                fill, edge = ('#a9d3ea', BLUE) if kind == 'lake' else ('#bfdcae', '#5c8f4a')
                if points:
                    pen.poly(points, fill, edge, 3)
                    x, y = sum(a for a, _ in points) / len(points), sum(b for _, b in points) / len(points)
                else:
                    pen.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{radius:.1f}" ry="{radius * .72:.1f}" fill="{fill}" stroke="{edge}" stroke-width="3"/>')
                captions.append((x, y, label, 23, '#1f5fbf' if kind == 'lake' else '#3f6b30', 'middle'))
            elif kind == 'river':
                pen.path(_smooth(points), stroke='#4d9fd1', width=6)
            elif kind == 'road':
                pen.path(_smooth(points), stroke='#b0563a', width=4)
            elif kind == 'motorway':
                pen.path(_smooth(points), stroke='#b0563a', width=13); pen.path(_smooth(points), stroke='#f4c64f', width=6)
            elif kind == 'railway':
                pen.path(_smooth(points), stroke=DARK, width=4); pen.path(_smooth(points), stroke=DARK, width=16, dash='3 26', cap='butt')
            elif kind == 'power_line':
                pen.path(_smooth(points), stroke='#6b7480', width=3, dash='22 8')
                for a, b in points:
                    pen.poly([(a - 8, b + 8), (a, b - 10), (a + 8, b + 8)], '#f7f3e3', '#6b7480', 3)
            elif kind in ('airspace', 'restricted'):
                colour = BLUE if kind == 'airspace' else '#c2183c'
                pen.poly(points, pen.hatch(colour, 3, 18) if kind == 'restricted' else colour, 'none', opacity=.35 if kind == 'restricted' else .08)
                pen.poly(points, 'none', colour, 6)
                rows = label.split('\n')
                x, y, room = _inside_top(points, 28 + 14 * len(rows))
                longest = max(len(row) for row in rows)
                size = fit('0' * longest, room - 34, 24, 19) if longest * 24 * .52 < room else 24
                if kind == 'restricted' and label:
                    half = longest * size * .27 + 6
                    pen.rect(x - half, y - 15 * len(rows) - 2, 2 * half, 30 * len(rows) + 4, '#f7f3e3', opacity=.85, radius=4)
                for i, row in enumerate(rows):
                    captions.append((x, y + (i - (len(rows) - 1) / 2) * 29, row, size, colour, 'middle'))
            elif kind == 'town':
                pen.path(f'M{x-30} {y+6}l10 -24 26 -6 22 14 6 20 -26 14 -28 -2Z', '#f0a83c', '#8a5a1a', 3)
                captions.append((x, y + 42, label, 25, DARK, 'middle'))
            elif kind in ('obstacle', 'obstacle_group'):
                _obstacle(pen, x, y - 16, kind == 'obstacle_group')   # the foot marks the position
                captions.append((x + 34, y - 16, label, 24, DARK, 'start'))
            elif kind in ('aerodrome', 'aerodrome_grass'):
                _aerodrome(pen, x, y, kind == 'aerodrome')
                rows = label.split('\n')
                for i, row in enumerate(rows):
                    captions.append((x, y + 48 + i * 26, row, 24, BLUE, 'middle'))
            elif kind == 'vor':
                with pen.group(f'translate({x:.1f} {y:.1f})'):
                    pen.poly([polar(24, angle) for angle in range(30, 390, 60)], '#f7f3e3', BLUE, 4)
                pen.circle(x, y, 5, BLUE)
                captions.append((x, y + 46, label, 24, BLUE, 'middle'))
            elif kind == 'ndb':
                for radius in (10, 18, 26):
                    pen.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{radius}" fill="none" stroke="{MAGENTA}" stroke-width="4" stroke-dasharray="2 7" stroke-linecap="round"/>')
                pen.circle(x, y, 4, MAGENTA)
                captions.append((x, y + 48, label, 24, MAGENTA, 'middle'))
            elif kind == 'spot_height':
                pen.circle(x, y, 5, DARK); captions.append((x + 14, y, label, 24, DARK, 'start'))
            elif kind == 'summit':
                pen.poly([(x - 16, y + 12), (x, y - 16), (x + 16, y + 12)], '#8a5a33', DARK, 2); captions.append((x + 24, y, label, 24, DARK, 'start'))
            elif kind == 'vfr_point':
                pen.poly([(x - 17, y + 14), (x, y - 18), (x + 17, y + 14)], BLUE, '#ffffff', 2); captions.append((x, y + 36, label, 24, BLUE, 'middle'))
        for x, y, label, size, colour, anchor in captions:
            if label:
                pen.text(x, y, label, size, colour, anchor, 700, halo='#f7f3e3')
        for letter, spot in (p.get('points') or {}).items():
            pen.marker(*place(*spot), letter)
    _scale(pen, p['width_nm'])
    pen.arrow(524, 88 - EDGE, 524, 34 - EDGE, DARK, 4, size=18)
    pen.text(524, 18 - EDGE, 'N', 24, DARK, weight=700, halo='#f7f3e3')
    return 1120, 2 * EDGE


def _inside_top(points, depth):
    """Middle of an area just under its northern limit, on the chart itself, and the width there."""
    top, bottom = max(-EDGE, min(b for _, b in points)), min(EDGE, max(b for _, b in points))
    y = top + min(depth, (bottom - top) / 2)
    crossings = sorted(x1 + (y - y1) * (x2 - x1) / (y2 - y1) for (x1, y1), (x2, y2) in zip(points, points[1:] + points[:1]) if (y1 > y) != (y2 > y))
    if len(crossings) < 2:
        return sum(a for a, _ in points) / len(points), sum(b for _, b in points) / len(points), 0
    left, right = max(-560, crossings[0]), min(560, crossings[1])
    return (left + right) / 2, y, right - left


def _scale(pen, width_nm):
    length = next(n for n in (50, 20, 10, 5, 2, 1) if n <= width_nm / 3)
    pixels = length / width_nm * 1120
    pen.rect(-540, EDGE - 48, pixels + 110, 40, '#f7f3e3', GREY, 2, 6)
    pen.line(-528, EDGE - 28, -528 + pixels, EDGE - 28, DARK, 5, cap='butt')
    for x in (-528, -528 + pixels):
        pen.line(x, EDGE - 38, x, EDGE - 18, DARK, 4, cap='butt')
    pen.text(-528 + pixels + 14, EDGE - 28, f'{length} NM', 23, DARK, 'start', 600)
