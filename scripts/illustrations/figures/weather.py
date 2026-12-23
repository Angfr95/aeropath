"""Weather charts and symbols (symbols follow the Météo-France aviation guide legend)."""
import math
from .pen import CYAN, DARK, GREY, INK, fit, polar

BLUE, WARM, VIOLET, CHART = '#1f5fbf', '#d8412f', '#9b3fa8', '#eef4f7'


# ---------------------------------------------------------------- isobars
def pressure_field(centres):
    """Smooth pressure field: every centre is an extreme of it, with the given value; 1013 hPa far away.

    Mean of the centres weighted by the inverse square of the distance, so it never overshoots them.
    """
    far = (1 / 330 ** 2, 1013)

    def field(x, y):
        pulls = [(1 / ((x - c['px']) ** 2 + (y - c['py']) ** 2 + 1e-6), c['hpa']) for c in centres] + [far]
        return sum(weight * hpa for weight, hpa in pulls) / sum(weight for weight, _ in pulls)
    return field


def _contours(field, level, half_w, half_h, cell=14):
    """Marching squares, joined into polylines."""
    columns, rows = int(2 * half_w / cell), int(2 * half_h / cell)
    x0, y0 = -columns * cell / 2, -rows * cell / 2
    grid = [[field(x0 + c * cell, y0 + r * cell) - level for c in range(columns + 1)] for r in range(rows + 1)]
    links = {}

    def crossing(r1, c1, r2, c2):
        a, b = grid[r1][c1], grid[r2][c2]
        k = a / (a - b)
        return (r1, c1, r2, c2), (x0 + (c1 + (c2 - c1) * k) * cell, y0 + (r1 + (r2 - r1) * k) * cell)
    places = {}
    for r in range(rows):
        for c in range(columns):
            found = []
            for edge in ((r, c, r, c + 1), (r, c + 1, r + 1, c + 1), (r + 1, c, r + 1, c + 1), (r, c, r + 1, c)):
                if (grid[edge[0]][edge[1]] > 0) != (grid[edge[2]][edge[3]] > 0):
                    key, place = crossing(*edge)
                    places[key] = place
                    found.append(key)
            for a, b in zip(found[::2], found[1::2]):
                links.setdefault(a, []).append(b)
                links.setdefault(b, []).append(a)
    lines, seen = [], set()
    for start in sorted(links, key=lambda key: len(links[key])):  # open lines first, then loops
        if start in seen:
            continue
        chain, key = [], start
        while key is not None and key not in seen:
            seen.add(key)
            chain.append(places[key])
            key = next((other for other in links[key] if other not in seen), None)
        if len(chain) > 3:
            loop = start in links.get(next(k for k, v in places.items() if v == chain[-1]), [])
            lines.append((chain, loop))
    return lines


def front_symbols(pen, points, kind, toward=None):
    """Front line with its triangles or half-circles on the side of the movement."""
    colour = {'cold': BLUE, 'warm': WARM}.get(kind, VIOLET)
    lengths = [math.dist(a, b) for a, b in zip(points, points[1:])]
    total, step = sum(lengths), 74
    count = max(2, int(total // step))

    def along(reach):
        """Place on the line and its direction, at a distance from the start."""
        index = 0
        while index < len(lengths) - 1 and reach > lengths[index]:
            reach -= lengths[index]
            index += 1
        (x1, y1), (x2, y2) = points[index], points[index + 1]
        ux, uy = (x2 - x1) / lengths[index], (y2 - y1) / lengths[index]
        return (x1 + ux * reach, y1 + uy * reach), (ux, uy)

    if kind == 'stationary':  # red and blue in turn: one colour would make it an occlusion
        for i in range(count):
            pen.poly([along((i + part / 8) * total / count)[0] for part in range(9)], 'none', BLUE if i % 2 else WARM, 7, closed=False)
    else:
        pen.poly(points, 'none', colour, 7, closed=False)
    for i in range(count):
        (x, y), (ux, uy) = along((i + .5) * total / count)
        nx, ny = uy, -ux
        push = toward or {'cold': (1, .35), 'warm': (.6, -.8)}.get(kind, (.9, -.4))
        if nx * push[0] + ny * push[1] < 0:
            nx, ny = -nx, -ny
        triangle = kind == 'cold' or (kind in ('occlusion', 'stationary') and i % 2)
        fill = (BLUE if triangle else WARM) if kind == 'stationary' else colour
        if kind == 'stationary' and triangle:
            nx, ny = -nx, -ny
        if triangle:
            pen.poly([(x - ux * 17, y - uy * 17), (x + ux * 17, y + uy * 17), (x + nx * 27, y + ny * 27)], fill)
        else:
            a, b = (x - ux * 17, y - uy * 17), (x + ux * 17, y + uy * 17)
            sweep = int(ux * ny - uy * nx < 0)
            pen.path(f'M{a[0]:.1f} {a[1]:.1f}A17 17 0 0 {sweep} {b[0]:.1f} {b[1]:.1f}Z', fill)


def isobars(pen, p, t):
    half_w, half_h = 560, 310
    place = lambda x, y: (-half_w + x * half_w / 50, half_h - y * half_h / 50)
    pen.rect(-half_w, -half_h, 2 * half_w, 2 * half_h, CHART, GREY, 3, 14)
    centres = []
    for centre in p['centres']:
        x, y = place(centre['x'], centre['y'])
        centres.append(dict(centre, px=x, py=y))
    field, step = pressure_field(centres), p.get('step', 5)
    values = [field(x, y) for x in range(-half_w, half_w + 1, 40) for y in range(-half_h, half_h + 1, 40)] + [c['hpa'] for c in centres]
    clip = pen.clip(f'<rect x="{-half_w}" y="{-half_h}" width="{2 * half_w}" height="{2 * half_h}" rx="14"/>')
    taken = [(c['px'], c['py']) for c in centres] + [place(*spot) for spot in (p.get('points') or {}).values()]
    labels = []
    with pen.group(clip=clip):
        level = math.ceil(min(values) / step) * step
        while level < max(values):
            for chain, loop in _contours(field, level + .01, half_w, half_h):
                pen.poly(chain, 'none', '#5d6f80', 3, closed=loop)
                inside = [q for q in chain[::3] if abs(q[0]) < half_w - 60 and abs(q[1]) < half_h - 34]
                if inside:
                    spot = max(inside, key=lambda q: min([math.dist(q, other) for other in taken] or [1]))
                    if min(math.dist(spot, other) for other in taken) > 52:
                        labels.append((spot, level))
                        taken.append(spot)
            level += step
        for front in p.get('fronts') or []:
            front_symbols(pen, [place(*point) for point in front['pts']], front['type'])
        for (x, y), value in labels:
            pen.text(x, y, value, 25, '#33424f', weight=600, halo=CHART)
    for centre in centres:
        high = centre['t'] == 'A'
        colour = BLUE if high else WARM
        pen.text(centre['px'], centre['py'] - 12, t(centre['t'], 'H' if high else 'L'), 66, colour, weight=700, halo=CHART)
        pen.rect(centre['px'] - 34, centre['py'] + 17, 68, 30, CHART)  # no isobar through the figure
        pen.text(centre['px'], centre['py'] + 32, centre['hpa'], 26, colour, weight=700)
    for letter, spot in (p.get('points') or {}).items():
        pen.marker(*place(*spot), letter, r=25)
    pen.arrow(half_w - 42, -half_h + 92, half_w - 42, -half_h + 44, DARK, 4, size=18)
    pen.text(half_w - 42, -half_h + 24, 'N', 26, DARK, weight=700)
    return 1120, 620


# ------------------------------------------------- vertical section of a front
def _cumulus(pen, x, base, scale, colour):
    with pen.group(f'translate({x} {base}) scale({scale})'):
        pen.path('M-60 0C-92-8-84-44-54-42C-56-78-6-84 6-58C34-82 68-58 60-34C90-32 92-4 64 0Z', colour)


def front(pen, p, t):
    ground, kind = 196, p['type']
    pen.rect(-560, -300, 1120, 600, '#17395c', radius=14)
    dark, light, veil, cold = '#8d9bab', '#c3ceda', '#dfe7ef', '#2c6aa8'
    rain = lambda x1, x2, y: [pen.line(x, y, x - 14, ground - 8, '#8fc4f2', 3, dash='14 12') for x in range(x1, x2, 26)]
    if kind == 'warm':
        pen.path(f'M-150 {ground}Q120 60 560 -150V{ground}Z', cold, opacity=.75)
        pen.path('M-250 60Q-150 -120 60 -150L190 -60Q40 -10 -70 92Q-190 110 -250 60Z', dark)
        rain(-150, 60, 96)
        pen.path('M60 -96Q180 -150 330 -160L352 -112Q220 -84 150 -34Z', light)
        pen.path('M312 -176Q400 -206 470 -206L474 -186Q400 -178 330 -150Z', veil, opacity=.85)
        for x in (478, 508, 538):
            pen.path(f'M{x} -214q-22 -6 -26 -24', stroke=veil, width=5)
        pen.path(f'M-150 {ground}Q120 60 560 -150', stroke=WARM, width=7)
        labels = [(-420, -40, t('Air chaud', 'Warm air'), '#ffd9c7'), (330, 100, t('Air froid', 'Cold air'), '#d6ebff')]
    elif kind == 'cold':
        pen.path(f'M20 {ground}Q-10 60 -90 -10Q-260 -120 -560 -190V{ground}Z', cold, opacity=.75)
        pen.path(f'M-60 {60}C-90 0 -70 -70 -20 -90C-40 -170 -100 -196 -150 -226H190C150 -196 116 -170 110 -110C160 -70 170 10 130 60Z', dark)
        rain(-30, 130, 66)
        _cumulus(pen, -300, 40, .72, light)
        _cumulus(pen, -440, 60, .52, light)
        pen.path(f'M20 {ground}Q-10 60 -90 -10Q-260 -120 -560 -190', stroke=BLUE, width=7)
        labels = [(330, 60, t('Air chaud', 'Warm air'), '#ffd9c7'), (-420, 130, t('Air froid', 'Cold air'), '#d6ebff')]
    else:
        pen.path(f'M10 {ground}L-30 70Q-240 -80 -560 -150V{ground}Z', cold, opacity=.85)
        pen.path(f'M10 {ground}L-30 70Q200 -20 560 -150V{ground}Z', '#3f86c6', opacity=.6)
        pen.path('M-190 34Q-220 -70 -90 -150Q60 -190 240 -160L300 -84Q120 -30 20 74Q-110 100 -190 34Z', dark)
        rain(-140, 110, 88)
        pen.path('M280 -156Q400 -196 480 -196L484 -172Q400 -166 320 -118Z', veil, opacity=.85)
        pen.line(10, ground, -30, 70, VIOLET, 7)
        pen.path('M-30 70Q-240 -80 -560 -150M-30 70Q200 -20 560 -150', stroke=VIOLET, width=4, dash='14 10')
        labels = [(-30, -240, t('Air chaud rejeté en altitude', 'Warm air lifted aloft'), '#ffd9c7'), (-420, 120, t('Air froid', 'Cold air'), '#d6ebff'), (380, 120, t('Air froid', 'Cold air'), '#d6ebff')]
    pen.path(f'M-560 {ground}H560V286Q560 300 546 300H-546Q-560 300 -560 286Z', '#4d5b3c')
    for x, y, text, colour in labels:
        pen.text(x, y, text, 32, colour, weight=600)
    for letter, position in p['points'].items():
        pen.marker(-540 + position * 10.8, ground + 40, letter, r=25)
    pen.arrow(-110, 276, 110, 276, INK, 5, size=20)
    pen.text(-126, 276, t('Déplacement', 'Movement'), 26, INK, 'end')
    return 1120, 600


# ------------------------------------------------------------ chart symbols
def _symbol(pen, code):
    ink, w = DARK, 6
    line = lambda d, width=w, dash=None: pen.path(d, stroke=ink, width=width, dash=dash)
    if code == 'rain':
        for i in (-28, 0, 28):
            line(f'M{i - 12} 34L{i + 12} -34')
    elif code == 'drizzle':
        pen.circle(0, -8, 15, ink); line('M12 -4Q14 20 -10 34', 7)
    elif code == 'freezing_rain':
        line('M-60 22Q-74 -32 -34 -32Q-8 -32 8 0Q22 30 42 28Q70 24 60 -22'); pen.circle(-34, 0, 13, ink)
    elif code == 'snow':
        for angle in (0, 60, 120):
            x, y = 40 * math.cos(math.radians(angle)), 40 * math.sin(math.radians(angle))
            line(f'M{x:.1f} {y:.1f}L{-x:.1f} {-y:.1f}')
    elif code == 'shower':
        line('M-38 -32H38L0 38Z')
    elif code == 'hail':
        line('M-38 34H38L0 -38Z')
    elif code in ('icing_moderate', 'icing_severe'):
        line('M-64 -36Q-44 12 0 12Q44 12 64 -36')
        for x in ((-13, 13) if code == 'icing_moderate' else (-26, 0, 26)):
            line(f'M{x} -28V46')
    elif code == 'turbulence_moderate':
        line('M-64 26H-32L0 -24L32 26H64')
    elif code == 'turbulence_severe':
        line('M-64 40H-32L0 -8L32 40H64M-32 2L0 -46L32 2')
    elif code == 'mountain_waves':
        pen.add(f'<ellipse rx="64" ry="20" fill="none" stroke="{ink}" stroke-width="{w}"/>')
    elif code == 'thunderstorm':
        line('M-34 42V-42H34L-8 -2L26 32'); pen.poly([(38, 44), (10, 34), (28, 16)], ink)
    elif code == 'fog':
        for y in (-26, 0, 26):
            line(f'M-58 {y}H58')
    elif code == 'haze':
        line('M0 0C22 -34 62 -30 62 0C62 30 22 34 0 0C-22 -34 -62 -30 -62 0C-62 30 -22 34 0 0')
    elif code == 'squall_line':
        line('M-76 0H-52M-20 0H20M52 0H76'); line('M-46 -16L-36 14L-26 -16M26 -16L36 14L46 -16')
    elif code == 'volcano':
        line('M-46 40L-20 -6H20L46 40'); line('M-46 40H46', 6, '16 10'); line('M0 -18V-52M-14 -18L-34 -46M14 -18L34 -46')
    elif code == 'tropical_cyclone':
        pen.circle(0, 0, 25, 'none', ink, w); line('M-25 0Q-26 -44 24 -56M25 0Q26 44 -24 56')
    elif code == 'sand_storm':
        line('M22 -34Q0 -52 -18 -34Q-32 -12 0 0Q32 12 18 34Q0 52 -22 34'); line('M-54 0H40'); pen.poly([(58, 0), (36, -11), (36, 11)], ink)
    elif code in ('cold_front', 'warm_front', 'occlusion', 'stationary_front'):
        kind = {'cold_front': 'cold', 'warm_front': 'warm', 'stationary_front': 'stationary'}.get(code, code)
        front_symbols(pen, [(-78, 14), (0, 14), (78, 14)], kind, toward=(0, -1))
    else:
        raise ValueError(f'unknown chart symbol: {code}')


def sigwx(pen, p, t):
    codes, size, gap = p['codes'], 210, 26
    columns = len(codes) if len(codes) <= 5 else -(-len(codes) // 2)
    rows = -(-len(codes) // columns)
    for i, code in enumerate(codes):
        x = (i % columns - (columns - 1) / 2) * (size + gap)
        y = (i // columns - (rows - 1) / 2) * (size + 78)
        pen.rect(x - size / 2, y - size / 2 - 28, size, size, CHART, GREY, 3, 14)
        with pen.group(f'translate({x} {y - 28})'):
            _symbol(pen, code)
        if len(codes) > 1:
            pen.marker(x, y + size / 2 + 4, 'PQRSTUVWXY'[i], r=24)
    return columns * (size + gap) + 10, rows * (size + 78) + 10


def _scallop(x, y, w, h, bump=17):
    """Closed festoon, the usual outline of a cloud area."""
    d, right, down = f'M{x} {y}', max(1, round(w / (2 * bump))), max(1, round(h / (2 * bump)))
    for count, dx, dy in ((right, w / right, 0), (down, 0, h / down), (right, -w / right, 0), (down, 0, -h / down)):
        for _ in range(count):
            d += f'a{bump} {bump} 0 0 1 {dx:.2f} {dy:.2f}'
    return d + 'Z'


def temsi(pen, p, t):
    zones = p['zones']
    pen.rect(-560, -310, 1120, 620, CHART, GREY, 3, 14)
    title = t('TEMSI France — extrait simplifié fictif', 'TEMSI France — simplified fictitious extract')
    if p.get('valid'):
        title += t(f' — VALIDE {p["valid"]}', f' — VALID {p["valid"]}')
    pen.text(-530, -278, title, 27, DARK, 'start', 700)
    if p.get('zero_ft') is not None:
        pen.rect(396, -302, 142, 46, '#ffffff', DARK, 3)
        pen.line(462, -302, 462, -256, DARK, 3)
        pen.text(429, -279, '0°', 27, DARK, weight=700)
        pen.text(500, -279, f'{round(p["zero_ft"] / 100):03d}', 27, DARK, weight=700)
    columns = len(zones) if len(zones) <= 3 else 2
    rows = -(-len(zones) // columns)
    width, height = 1080 / columns, 540 / rows
    for i, zone in enumerate(zones):
        x = -540 + (i % columns) * width
        y = -238 + (i // columns) * height
        pen.path(_scallop(x + 24, y + 24, width - 48, height - 48), '#ffffff', BLUE, 4)
        lines = zone['lines'] if t(1, 0) else zone.get('lines_en') or zone['lines']
        size = min(36, min(fit(line, width - 100, 36) for line in lines), (height - 130) / (len(lines) * 1.35))
        pen.marker(x + 74, y + 74, zone['id'], CYAN)
        pen.lines(x + width / 2, y + height / 2 + 24, lines, size, DARK, weight=600, gap=1.4)
    return 1120, 620


def barb(pen, direction, knots, length=150, colour=DARK, width=6):
    """Wind barb from its station point: the shaft points to where the wind comes from."""
    pen.circle(0, 0, 9, colour)
    knots = round(knots / 5) * 5
    with pen.group(f'rotate({direction})'):
        pen.line(0, 0, 0, -length, colour, width, cap='butt')
        y, long = -length, length * .36
        for _ in range(knots // 50):
            pen.poly([(0, y), (long, y - long * .25), (0, y + long * .55)], colour)
            y += long * .62
        for _ in range(knots % 50 // 10):
            pen.line(0, y, long, y - long * .42, colour, width)
            y += long * .36
        if knots % 10:
            if knots == 5:
                y += long * .36
            pen.line(0, y, long * .55, y - long * .23, colour, width)


def wind_barb(pen, p, t):
    pen.rect(-280, -270, 560, 540, CHART, GREY, 3, 14)
    x, y = polar(115, p["dir"])
    with pen.group(f'translate({-x:.1f} {-y:.1f})'):
        barb(pen, p['dir'], p['kt'], 230, width=9)
    pen.arrow(-236, -160, -236, -226, GREY, 5, size=20)
    pen.text(-236, -248, 'N', 28, GREY, weight=700)
    return 560, 540


def wintem(pen, p, t):
    cells = p['cells']
    rows, columns = len(cells), max(len(row) for row in cells)
    width, height = 1060 / columns, 460 / rows
    pen.rect(-560, -310, 1120, 620, CHART, GREY, 3, 14)
    for r, row in enumerate(cells):
        for c, cell in enumerate(row):
            x, y = -530 + (c + .5) * width, -286 + (r + .5) * height
            pen.rect(x - width / 2, y - height / 2, width, height, 'none', '#b9c6d3', 2)
            dx, dy = polar(38, cell['dir'])
            with pen.group(f'translate({x - 40 - dx:.1f} {y - dy:.1f})'):
                barb(pen, cell['dir'], cell['kt'], min(118, height * .42), width=5)
            value = f'+{cell["t"]:02d}' if cell['t'] > 0 else f'{abs(cell["t"]):02d}'
            pen.text(x + width * .27, y + height * .22, value, 38, BLUE, weight=700)
            if cell.get('id'):
                pen.marker(x - width / 2 + 34, y - height / 2 + 34, cell['id'], r=22)
    pen.text(-530, 206, f'WINTEM  {p["level"]}', 32, DARK, 'start', 700)
    pen.text(-530, 256, t('Température en °C, négative sauf si elle est précédée de « + »', 'Temperature in °C, negative unless prefixed by “+”'), 26, DARK, 'start')
    pen.arrow(520, 262, 520, 206, GREY, 4, size=18)
    pen.text(520, 188, 'N', 24, GREY, weight=700)
    return 1120, 620
