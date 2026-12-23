"""Instrument procedures and charts: holding pattern, approach profile, approach chart, en-route chart, SID and STAR.

Symbols, line styles and altitude bars follow ICAO Annex 4, appendix 2; entry sectors follow Doc 8168, volume I, II-6-2.
"""
import math
import re
from .navigation import BLUE, MAGENTA, _aerodrome, number
from .pen import DARK, GREY, PAPER, Pen, fit, polar, words

APPROACH, MISSED, ARRIVAL, WIND, OBSTACLE = DARK, '#b3262e', BLUE, '#b4530a', '#8a6a4a'
AIRWAY, LIMIT, PALE = BLUE, '#7a4fa3', '#b3bda6'
TRACK_WIDTH = 7
SECTORS = ('#f4c6bd', '#fae0a0', '#cfe5cd')   # 1 parallel, 2 offset, 3 direct


# ------------------------------------------------------- labels and symbols of every chart
class _Space:
    """What a chart already shows, to give every new label the clearest place around its object."""

    def __init__(self, left, top, right, bottom):
        self.frame, self.lines, self.boxes = (left, top, right, bottom), [], []
        self.crowding = 0   # how much the labels placed so far disturb each other or the lines

    def line(self, *points):
        self.lines += zip(points, points[1:])

    def box(self, x, y, half_w, half_h):
        self.boxes.append((x - half_w, y - half_h, x + half_w, y + half_h))

    def place(self, spots, half_w, half_h):
        """First of the spots where a box of this size touches nothing, or else the least crowded one."""
        cost, _, (x, y) = min((self._crowd(x - half_w, y - half_h, x + half_w, y + half_h), rank, (x, y)) for rank, (x, y) in enumerate(spots))
        self.crowding += cost
        self.box(x, y, half_w, half_h)
        return x, y

    def _crowd(self, left, top, right, bottom):
        cost = 40 * max(0, self.frame[0] - left, self.frame[1] - top, right - self.frame[2], bottom - self.frame[3])
        for a, b, c, d in self.boxes:
            cost += 4 * math.sqrt(max(0, min(right, c) - max(left, a)) * max(0, min(bottom, d) - max(top, b)))
        for line in self.lines:
            if inside := _crossing(*line, left, top, right, bottom):
                cost += 20 + inside
        return cost


def _crossing(start, end, left, top, right, bottom):
    """Length of a segment inside a rectangle."""
    enter, leave = 0, 1
    for origin, move, low, high in ((start[0], end[0] - start[0], left, right), (start[1], end[1] - start[1], top, bottom)):
        if abs(move) < 1e-9:
            if not low < origin < high:
                return 0
            continue
        first, last = sorted(((low - origin) / move, (high - origin) / move))
        enter, leave = max(enter, first), min(leave, last)
    return max(0, leave - enter) * math.dist(start, end)


def _half(text, size, margin=5):
    """Half width and half height of a line of text, with a margin."""
    ems = sum(.58 if c.isdigit() else .7 if c.isupper() else .3 if c in ' .,:/|()’' else .54 for c in text)
    return ems * size / 2 + margin, size * .42 + margin


def _around(spot, radius, half_w, half_h):
    """Centres of a box that stands around a symbol: right, left, below, above, then shifted along each side."""
    (x, y), across, down = spot, radius + half_w, radius + half_h
    return ([(x + across, y), (x - across, y), (x, y + down), (x, y - down)]
            + [(x + i * half_w, y + j * down) for j in (1, -1) for i in (1, -1)] + [(x + i * across, y + j * half_h) for i in (1, -1) for j in (1, -1, .5, -.5)])


def _beside(start, end, half_w, half_h, parts=(.5, .4, .6, .3, .7, .2, .8), sides=(1, -1), gap=3):
    """Centres of a box that leans against a segment; side 1 is on the right when flying from start to end."""
    length = math.dist(start, end) or 1
    ux, uy = (end[0] - start[0]) / length, (end[1] - start[1]) / length
    reach = abs(uy) * half_w + abs(ux) * half_h + gap
    return [(start[0] + (end[0] - start[0]) * part - side * uy * reach, start[1] + (end[1] - start[1]) * part + side * ux * reach)
            for part in parts for side in sides]


def _corners(space, half_w, half_h):
    """Centres of a box in each corner of a chart."""
    left, top, right, bottom = space.frame
    return [(x, y) for y in (top + half_h + 12, bottom - half_h - 12) for x in (right - half_w - 12, left + half_w + 12)]


def _course(degrees):
    return f'{round(degrees) % 360 or 360:03d}°'


def _sheet(pen, width, height):
    pen.rect(-width / 2, -height / 2, width, height, PAPER, GREY, 3, 14)
    return _Space(-width / 2 + 8, -height / 2 + 8, width / 2 - 8, height / 2 - 8)


def _north(pen, space):
    x, y = space.place(_corners(space, 20, 46), 20, 46)
    pen.arrow(x, y + 44, x, y - 14, DARK, 4, size=20)
    pen.text(x, y - 30, 'N', 28, DARK, weight=700)


def _symbol(pen, kind, x, y, r=20):
    """Annex 4 symbols 100 to 103 and 121: a filled triangle is a compulsory reporting point."""
    if kind in ('vor', 'vordme'):
        if kind == 'vordme':
            pen.rect(x - r, y - r * .87, 2 * r, r * 1.74, '#ffffff', BLUE, 3.5)
        pen.poly([(x + dx, y + dy) for dx, dy in (polar(r, angle) for angle in range(30, 390, 60))], '#ffffff', BLUE, 3.5)
        pen.circle(x, y, r * .16, BLUE)
    elif kind == 'ndb':
        pen.circle(x, y, r * 1.1, PAPER)
        for radius in (.42, .75, 1.08):
            pen.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{radius * r:.1f}" fill="none" stroke="{MAGENTA}" stroke-width="{r * .17:.1f}" stroke-dasharray="1 {r * .3:.1f}" stroke-linecap="round"/>')
        pen.circle(x, y, r * .16, MAGENTA)
    elif kind in ('wpt', 'wpt_compulsory'):
        pen.poly([(x, y - r), (x + r * .95, y + r * .65), (x - r * .95, y + r * .65)], DARK if kind == 'wpt_compulsory' else '#ffffff', DARK, 4)
    elif kind == 'ad':
        _aerodrome(pen, x, y, True)
    else:
        raise ValueError(f'unknown type of point: {kind!r} (vordme, vor, ndb, wpt, wpt_compulsory or ad)')


# ----------------------------------------------------------------------- holding pattern
def _aid(name):
    """Symbol of a fix described in words: "VOR KLR", "NDB BO", "KOLIV"."""
    name = name.upper()
    return 'vordme' if 'VOR' in name and 'DME' in name else 'vor' if 'VOR' in name else 'ndb' if 'NDB' in name else 'wpt'


def holding(pen, p, t):
    if p['turn'] not in ('R', 'L'):
        raise ValueError(f'holding: turn must be "R" or "L", not {p["turn"]!r}')
    side, inbound, wide = (1 if p['turn'] == 'R' else -1), p['inbound'], .6   # lengths in units of the inbound leg
    ahead, abeam = polar(1, inbound), polar(1, inbound + side * 90)
    local = lambda along, across: (ahead[0] * along + abeam[0] * across, ahead[1] * along + abeam[1] * across)
    arrivals = [(arrival['id'], arrival['track'], polar(1.22, arrival['track'] + 180)) for arrival in p.get('arrivals') or []]
    disc = 1.15 if p.get('sectors') else 0
    spread = [(*local(along, wide / 2), wide / 2) for along in (0, -1)] + [(0, 0, disc)] + [(*start, 0) for *_, start in arrivals]
    left, right = min(x - r for x, _, r in spread), max(x + r for x, _, r in spread)
    top, bottom = min(y - r for _, y, r in spread), max(y + r for _, y, r in spread)
    scale = min(380, 860 / (right - left), (520 if arrivals or disc else 470) / (bottom - top))
    place = lambda point: ((point[0] - (left + right) / 2) * scale, (point[1] - (top + bottom) / 2) * scale)
    start, fix, turning, end = (place(local(*corner)) for corner in ((-1, 0), (0, 0), (0, wide), (-1, wide)))
    space = _sheet(pen, 1120, 620)

    if disc:
        _entry_sectors(pen, fix, disc * scale, inbound, side)
    _racetrack(pen, start, fix, turning, end, side, 8)
    for a, b in ((start, fix), (turning, end)):
        pen.arrow(*a, *b, DARK, 8, at_end=False, size=36)
        space.line(a, b)
        space.box((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 20, 20)
    for along, way in ((0, 1), (-1, -1)):
        space.line(*(place(local(along + way * math.sin(angle) * wide / 2, (1 - math.cos(angle)) * wide / 2)) for angle in (k * math.pi / 8 for k in range(9))))
    outer = {name: place(origin) for name, _, origin in arrivals}
    for origin in outer.values():
        pen.arrow(*origin, *fix, ARRIVAL, 6, at_end=False, size=30)
        space.line(origin, fix)
        space.box(*origin, 28, 28)
    _symbol(pen, _aid(p['fix']), *fix, 24)
    space.box(*fix, 28, 26)

    def write(value, size, spots, color=DARK):
        half = _half(value, size)
        pen.text(*space.place(spots(*half), *half), value, size, color, weight=700, halo=PAPER)
    write(_course(inbound), 40 if arrivals or disc else 46, lambda w, h: _beside(start, fix, w, h, (.5, .4, .3, .6, .2), (-side, side), 16))
    if p.get('leg'):
        limit = p['leg'].upper().startswith('D')   # a DME distance ends the outbound leg
        if limit:
            pen.line(end[0] - abeam[0] * 18, end[1] - abeam[1] * 18, end[0] + abeam[0] * 18, end[1] + abeam[1] * 18, DARK, 6, cap='butt')
        write(p['leg'], 38, lambda w, h: _beside(turning, end, w, h, (1, .9, .8) if limit else (.5, .6, .4, .7, .3), (-side, side), 20 if limit else 16))
    for name, track, _ in arrivals:
        write(_course(track), 34, lambda w, h: _beside(outer[name], fix, w, h, (.24, .3, .36, .42, .5), gap=6), ARRIVAL)
        pen.marker(*outer[name], name, r=26)
    write(p['fix'], 36 if arrivals or disc else 40, lambda w, h: _around(fix, 30, w, h) + _around(fix, 54, w, h))
    if disc:
        for number, angles in ((1, (55, 70, 40, 85, 25)), (2, (-35, -45, -25)), (3, (-125, -110, -140, 140, 155))):
            spots = [(fix[0] + x, fix[1] + y) for reach in (.66, .8, .5) for x, y in (polar(disc * scale * reach, inbound + side * angle) for angle in angles)]
            x, y = space.place(spots, 34, 34)
            pen.circle(x, y, 32, '#ffffff', DARK, 3)
            pen.text(x, y, number, 42, DARK, weight=700)
    _north(pen, space)
    if p.get('wind'):
        _wind(pen, space, p['wind'], t)
    return 1120, 620


def _racetrack(pen, start, fix, turning, end, side, width):
    """Closed pattern: inbound leg, turn over the fix, outbound leg, turn back; side 1 turns right."""
    turn = f'A{math.dist(fix, turning) / 2:.1f} {math.dist(fix, turning) / 2:.1f} 0 0 {int(side > 0)}'
    pen.path(f'M{start[0]:.1f} {start[1]:.1f}L{fix[0]:.1f} {fix[1]:.1f}{turn} {turning[0]:.1f} {turning[1]:.1f}L{end[0]:.1f} {end[1]:.1f}{turn} {start[0]:.1f} {start[1]:.1f}Z', stroke=DARK, width=width)


def _entry_sectors(pen, fix, radius, inbound, side):
    """Areas from which an arrival enters by sector 1, 2 or 3, seen from the fix."""
    for color, first, last in zip(SECTORS, (0, -70, 110), (110, 0, 290)):
        first, last = sorted((inbound + side * first, inbound + side * last))
        (x1, y1), (x2, y2) = polar(radius, first), polar(radius, last)
        pen.path(f'M{fix[0]:.1f} {fix[1]:.1f}L{fix[0] + x1:.1f} {fix[1] + y1:.1f}A{radius:.1f} {radius:.1f} 0 0 1 {fix[0] + x2:.1f} {fix[1] + y2:.1f}Z', color, GREY, 3)


def _wind(pen, space, wind, t):
    label = t('Vent', 'Wind') + f' {_course(wind["dir"])}/{wind["kt"]} kt'
    half_w, _ = _half(label, 32)
    x, y = space.place(_corners(space, half_w, 66), half_w, 66)
    dx, dy = polar(44, wind['dir'])
    pen.arrow(x + dx, y - 18 + dy, x - dx, y - 18 - dy, WIND, 9, size=30)
    pen.text(x, y + 48, label, 32, WIND, weight=700)


# --------------------------------------------------------------------- vertical profile
FEET_PER_NM, CROSSING_HEIGHT = 6076.1, 50   # the glide path crosses the threshold at 50 ft


def _descent(p):
    """Flight path as (distance to threshold, altitude) points, down to the start of the missed approach.

    After a fix the aircraft descends at about 3 degrees, then flies level to the next one. The final descent follows
    the glide path, or else ends level at the minimum altitude until the missed approach point.
    """
    fixes, elevation, low = sorted(p['fixes'], key=lambda fix: -fix['dist']), p['thr_elev'], p['min']['alt']
    threshold, label = elevation + CROSSING_HEIGHT, p['min'].get('label', 'min')
    if low <= elevation:
        raise ValueError(f'profile: {label} {low} ft is not above the threshold ({elevation} ft)')
    for fix, following in zip(fixes, fixes[1:]):
        if following['alt'] > fix['alt']:
            raise ValueError(f'profile: {following["name"]} ({following["alt"]} ft) is higher than {fix["name"]} ({fix["alt"]} ft) before it')
    mapt = _mapt(p)
    if p.get('gp'):
        slope = FEET_PER_NM * math.tan(math.radians(p['gp']))
        before, final = [], None
        for fix in (fix for fix in fixes if fix['dist'] > max(0, mapt or 0)):
            glide = threshold + fix['dist'] * slope
            if final or fix['alt'] > glide - 75:
                if abs(fix['alt'] - glide) > 75:
                    raise ValueError(f'profile: {fix["name"]} at {fix["dist"]} NM: the {p["gp"]}° glide path is at {glide:.0f} ft there, not {fix["alt"]} ft'
                                     f' ({fix["alt"]} ft is reached at {(fix["alt"] - threshold) / slope:.1f} NM)')
                final = final or (fix['dist'], fix['alt'])
            else:
                before.append((fix['dist'], fix['alt']))
        final = final or ((before[-1][1] - threshold) / slope, before[-1][1])
        end = final[0] * (low - threshold) / (final[1] - threshold)
        return _steps(before + [final]) + [(max(0, end), low if end > 0 else threshold)]
    if mapt is None:
        raise ValueError('profile: give gp (glide path) or mapt (distance of the missed approach point)')
    before = [(fix['dist'], fix['alt']) for fix in fixes if fix['dist'] > mapt and fix['alt'] > low]
    if not before:
        raise ValueError(f'profile: no fix stands above {label} {low} ft before the missed approach point')
    far, high = before[-1]
    level = max(far * (low - threshold) / (high - threshold), mapt + .3 * (far - mapt))
    return _steps(before) + [(level, low), (mapt, low)]


def _mapt(p):
    named = [fix['dist'] for fix in p['fixes'] if fix['name'].upper().startswith('MAPT')]
    return p['mapt'] if p.get('mapt') is not None else named[0] if named else None


def _steps(fixes):
    path = fixes[:1]
    for (far, high), (near, low) in zip(fixes, fixes[1:]):
        level = far - (high - low) / 318
        path += [(level, low), (near, low)] if near < level < far else [(near, low)]
    return path


def _dashed_arrow(pen, points, color, width, size):
    """Missed approach track, symbol 174."""
    (x1, y1), (x2, y2) = points[-2:]
    pen.poly(points, 'none', color, width, closed=False, dash=f'{size * .9:.0f} {size * .65:.0f}')
    angle = math.atan2(y2 - y1, x2 - x1)
    pen.poly([(x2 - size * math.cos(angle + turn), y2 - size * math.sin(angle + turn)) if turn else (x2, y2) for turn in (.45, 0, -.45)], 'none', color, width, closed=False)


def _draw_profile(pen, p, t, left, top, right, bottom, size, compact=False):
    """Section of an approach inside a rectangle; every text is proportional to size. Compact: headers on one line, no caption."""
    path, mapt, elevation = _descent(p), _mapt(p), p['thr_elev']
    space = _Space(left, top, right, bottom)
    fixes = [dict(fix) for fix in sorted(p['fixes'], key=lambda fix: -fix['dist']) if fix['dist'] > 0]
    marks = [(fix['name'], fix['dist']) for fix in fixes if not (mapt is not None and fix['name'].upper().startswith('MAPT'))]
    if mapt is not None:
        marks.append(('MAPt', mapt))
    farthest = max([path[0][0]] + [distance for _, distance in marks])
    zero, first = right - 7.6 * size, left + max(1.4 * size, _half(marks[0][0], size)[0])
    px = lambda distance: zero - distance * (zero - first) / farthest

    rows, headers = [], []   # names above the section, on as many rows as they need
    for name, distance in marks:
        lines = (f'{name} {number(distance, t)} NM',) if compact else (name, f'{number(distance, t)} NM')
        half = max(_half(lines[0], size)[0], _half(lines[-1], size * .85)[0])
        x = max(left + half, min(right - half, px(distance)))
        row = next((i for i, taken in enumerate(rows) if x - half > taken), len(rows))
        rows[row:row + 1] = [x + half]
        headers.append((x, px(distance), row, lines))
    tall = 1.25 if compact else 2.3
    ceiling, base = top + (.4 + tall * len(rows)) * size, bottom - (1.6 if compact else 2.7) * size
    highest = max([altitude for _, altitude in path] + [o['alt'] for o in p.get('obstacles') or []] + [altitude for _, altitude in (p.get('points') or {}).values()])
    py = lambda feet: base - (feet - elevation) / (highest - elevation) * (base - ceiling - 1.7 * size)

    for x, line, row, lines in headers:
        head = top + (.4 + tall * row) * size
        pen.line(line, base, line, head + tall * size, GREY, 2.5, dash='9 7', cap='butt')
        space.line((line, base), (line, head + tall * size))
        pen.text(x, head + .55 * size, lines[0], size, DARK, weight=700, halo=PAPER)
        if not compact:
            pen.text(x, head + 1.6 * size, lines[1], size * .85, DARK, halo=PAPER)
        space.box(x, head + tall * size / 2, _half(lines[0], size)[0], tall * size / 2)
    pen.line(left, base, right, base, DARK, 3, cap='butt')
    pen.rect(zero, base, 4.6 * size, .3 * size, DARK)
    space.box(zero + 2.3 * size, base + size, 4 * size, size)
    unit = (zero - first) / farthest
    step = next(n for n in (1, 2, 5, 10, 20, 50) if n * unit > 1.7 * size)
    for distance in range(int((zero - left - size) / unit) + 1):
        pen.line(px(distance), base, px(distance), base + (.45 if distance % step == 0 else .28) * size, DARK, 2.5, cap='butt')
        if distance % step == 0:
            pen.text(px(distance), base + .98 * size, distance, size * .85, DARK)
    caption = t('Distance au seuil (NM)', 'Distance to threshold (NM)')
    if not compact:
        pen.text((first + zero) / 2, base + 2.1 * size, caption, size * .8, GREY)
    pen.text(zero + .7 * size, base + .98 * size, f'THR {number(elevation, t)} ft', size * .85, DARK, 'start', 700)

    obstacles = [(px(o['dist']), py(o['alt']), o['alt']) for o in p.get('obstacles') or []]
    for x, y, _ in obstacles:
        pen.poly([(x - .55 * size, base), (x, y), (x + .55 * size, base)], OBSTACLE, 'none')
        space.box(x, (y + base) / 2, .4 * size, (base - y) / 2)
    track = [(px(distance), py(feet)) for distance, feet in path]
    end, heavy = track[-1], TRACK_WIDTH * size / 32
    if p.get('gp'):
        pen.line(*end, zero, py(elevation + CROSSING_HEIGHT), APPROACH, 2.5, cap='butt')
    climb = [end, (right - 1.1 * size, ceiling + 1.2 * size)]
    _dashed_arrow(pen, climb, MISSED, heavy * .85, size * .85)
    pen.poly(track, 'none', APPROACH, heavy, closed=False)
    middle = max(zip(track, track[1:]), key=lambda part: math.dist(*part))
    pen.arrow(*middle[0], *middle[1], APPROACH, heavy, at_end=False, size=size)
    pen.line(*end, right - .3 * size, end[1], GREY, 2.5, dash='4 6', cap='butt')
    space.line(*track)
    space.line(*climb)
    space.line(end, (right, end[1]))
    space.line((left, base), (right, base))

    def write(value, spots, color=DARK, scale=1):
        half = _half(value, size * scale)
        pen.text(*space.place(spots(*half), *half), value, size * scale, color, weight=700, halo=PAPER)
    least = f'{p["min"].get("label", "")} {number(p["min"]["alt"], t)} ft'.strip()
    write(least, lambda w, h: [(right - w - .2 * size, end[1] - h - 2), (right - w - .2 * size, end[1] + h + 2)])
    dots = {name: (px(distance), py(feet)) for name, (distance, feet) in (p.get('points') or {}).items()}
    for dot in dots.values():
        space.box(*dot, 12, 12)
    for fix in fixes:
        if fix['alt'] > p['min']['alt']:
            spot = px(fix['dist']), py(fix['alt'])
            room = min((spot[0] - px(other['dist']) for other in fixes if other['dist'] > fix['dist']), default=0)
            # on the left only when the line of the previous fix is far, or the altitude would seem to be its own
            write(f'{number(fix["alt"], t)} ft', lambda w, h: [(spot[0] + i * (w + .15 * size), spot[1] + j * (h + .3 * size)) for i in ((1, -1) if room > 4 * w else (1,))
                                                               for j in (-1, -1.6, -2.4, -3.2, -4, -5, -6, -7, -8, -9, 1, 1.6)], scale=.92)
    if p.get('gp'):
        glide = track[-2], end
        write(t('Pente', 'GP') + f' {number(p["gp"], t, 2 if round(p["gp"] * 10) != p["gp"] * 10 else 1)}°', lambda w, h: _beside(*glide, w, h, (.4, .3, .5, .6, .2), (-1, 1), .3 * size))
    for x, y, feet in obstacles:
        write(f'{number(feet, t)} ft', lambda w, h: [(x, y - h), (x + w + 8, y), (x - w - 8, y), (x + w + 12, y + h), (x - w - 12, y + h)], OBSTACLE, .85)
    for name, dot in dots.items():
        pen.circle(*dot, 9, DARK, '#ffffff', 2.5)
        pen.marker(*space.place(_around(dot, 14, 25, 25), 25, 25), name, r=.75 * size)


def profile(pen, p, t):
    _sheet(pen, 1120, 620)
    _draw_profile(pen, p, t, -545, -300, 545, 300, 32)
    return 1120, 620


# ------------------------------------------------- routes between points: en-route chart, SID, STAR
def _rows(text, width, size):
    """Lines of a text (or of a list of texts) that fit a width."""
    rows = []
    for paragraph in [text] if isinstance(text, str) else text or []:
        line = ''
        for word in words(paragraph):
            longer = f'{line} {word}'.strip()
            if line and 2 * _half(longer, size, 0)[0] > width:
                rows.append(line)
                longer = word
            line = longer
        rows.append(line)
    return rows


def _notes(p, t):
    return t(p.get('notes'), p.get('notes_en') or p.get('notes'))


def _ends(kind, route, places, tolerance):
    """Both ends of a route on the chart, once its track agrees with the drawing."""
    name = f'{kind}: {route.get("name", "leg")} {route["from"]} → {route["to"]}'
    for end in (route['from'], route['to']):
        if end not in places:
            raise ValueError(f'{name}: no point is called {end!r}')
    (x1, y1), (x2, y2) = places[route['from']], places[route['to']]
    if math.dist((x1, y1), (x2, y2)) < 1:
        raise ValueError(f'{name}: both points stand at the same place')
    drawn = math.degrees(math.atan2(x2 - x1, y1 - y2)) % 360
    if route.get('track') is not None and abs((drawn - route['track'] + 180) % 360 - 180) > tolerance:
        raise ValueError(f'{name}: track {_course(route["track"])}, but the points are drawn on {_course(drawn)}')
    return (x1, y1), (x2, y2)


def _off_scale(routes, places, tolerance):
    """Routes whose distance does not match their length, with the distance expected from the others."""
    measured = [(route, math.dist(places[route['from']], places[route['to']])) for route in routes if route.get('dist')]
    ratios = sorted(route['dist'] / length for route, length in measured)
    usual = ratios[(len(ratios) - 1) // 2] if ratios else 1
    return [(route, usual * length) for route, length in measured if abs(route['dist'] / (usual * length) - 1) > tolerance]


def _altitude(value, t):
    """Bars and text of a level: "+5000" at or above, "-FL 120" at or below, "@4000" at."""
    value = str(value).strip()
    sign, rest = (value[0], value[1:].strip()) if value[0] in '+-@' else ('', value)
    return sign, f'{number(int(rest), t)} ft' if rest.isdigit() else rest


def _level(pen, x, y, value, size, sign, color=DARK):
    """Level with the bars of Annex 4, symbol 125: under a minimum, over a maximum, both for an exact level."""
    pen.text(x, y, value, size, color, weight=700)
    half = _half(value, size, 0)[0]
    for bar, away in (('-', -.55), ('+', .55)):
        if sign in (bar, '@'):
            pen.line(x - half, y + away * size, x + half, y + away * size, color, size * .1, cap='butt')


def _navaid_box(pen, space, place, lines, color, size, radius):
    """Name, frequency and identification of a radio aid, framed; plain name for the other points."""
    half_w = max(_half(line, size)[0] for line in lines) + 3
    half_h = len(lines) * size * .62 + 3
    x, y = space.place(_around(place, radius, half_w, half_h) + _around(place, radius * 1.8, half_w, half_h), half_w, half_h)
    pen.rect(x - half_w + 3, y - half_h + 3, 2 * half_w - 6, 2 * half_h - 6, '#ffffff', color, 3, 5)
    pen.lines(x, y, lines, size, color, weight=700, gap=1.18)


def _aid_lines(point):
    """What the box of a radio aid says: "ORVAL" over "113.55 ORV"."""
    name, ident = str(point.get('id') or point.get('ident')), str(point.get('ident') or '')
    second = ' '.join(str(value) for value in (point.get('freq'), ident if ident != name else '') if value)
    return [name] + ([second] if second else [])


def enroute(pen, p, t):
    unit, notes = 11.2, _rows(_notes(p, t), 1070, 27)
    strip = len(notes) * 36 + 20 if notes else 0
    height = 60 * unit + strip
    middle = -strip / 2
    place = lambda x, y: ((x - 50) * unit, (y - 30) * unit + middle)
    places = {point['id']: place(point['x'], point['y']) for point in p['points']}
    ends = [_ends('enroute', airway, places, 12) for airway in p['airways']]
    for airway, expected in _off_scale(p['airways'], places, .25):
        raise ValueError(f'enroute: {airway["name"]} {airway["from"]} → {airway["to"]}: {airway["dist"]} NM is out of scale, the other airways give {expected:.0f} NM for that length')
    _sheet(pen, 1120, height)
    space = _Space(-552, -height / 2 + 8, 552, height / 2 - strip - 4)
    clip = pen.clip(f'<rect x="-558" y="{-height / 2 + 2:.0f}" width="1116" height="{60 * unit - 4:.0f}" rx="12"/>')
    under = len(pen.parts)   # the minimum off-route altitudes lie under everything else
    borders = [([place(*point) for point in border['pts']], border.get('label') or '') for border in p.get('boundaries') or []]
    with pen.group(clip=clip):
        for line, label in borders:
            _boundary(pen, line, label.upper().startswith(('FIR', 'UIR')))
    for line, _ in borders:
        space.line(*line)
    for airway, (a, b) in zip(p['airways'], ends):
        pen.line(*a, *b, AIRWAY, TRACK_WIDTH, cap='butt')
        space.line(a, b)
        if airway.get('oneway'):
            for part in (.2, .85):
                head = a[0] + (b[0] - a[0]) * part, a[1] + (b[1] - a[1]) * part
                _head(pen, a, b, head, AIRWAY, 30)
                space.box(*head, 16, 16)
    for point in p['points']:
        _symbol(pen, point['type'], *places[point['id']], 22)
        space.box(*places[point['id']], 26, 24)
    for point in p['points']:
        aid = point['type'] in ('vor', 'vordme', 'ndb')
        if aid:
            _navaid_box(pen, space, places[point['id']], _aid_lines(point), MAGENTA if point['type'] == 'ndb' else BLUE, 27, 28)
        else:
            half = _half(point['id'], 29)
            pen.text(*space.place(_around(places[point['id']], 28, *half) + _around(places[point['id']], 48, *half), *half), point['id'], 29, DARK, weight=700, halo=PAPER)
    for airway, (a, b) in zip(p['airways'], ends):
        _airway_plate(pen, space, airway, a, b, t)
    for airway, (a, b) in zip(p['airways'], ends):
        if airway.get('track') is None:
            continue
        for near, far, track in ((a, b, airway['track']), (b, a, airway['track'] + 180))[:1 if airway.get('oneway') else 2]:
            half, length = _half('000°', 28, 2), math.dist(near, far)
            x, y = space.place(_beside(near, far, *half, [reach / length for reach in (70, 85, 100, 120, 140, 55)], gap=5), *half)
            pen.text(x, y, _course(track), 28, AIRWAY, weight=700, halo=PAPER)
    for line, label in borders:
        if label:
            rows = label.replace(' / ', ' /\n').split('\n')
            half = max(_half(row, 25)[0] for row in rows), len(rows) * 17 + 3
            spots = [spot for a, b in zip(line, line[1:]) for spot in _beside(a, b, *half, (.5, .35, .65, .2, .8, .1, .9), gap=16)]
            pen.lines(*space.place(spots, *half), rows, 25, LIMIT, weight=700, gap=1.2, halo=PAPER)
    _north(pen, space)
    pale = Pen()
    for cell in p.get('mora') or []:
        (x, y), thousands = place(cell['x'], cell['y']), str(cell['ft'] // 1000)
        half = len(thousands) * 24 + 22
        x, y = space.place([(x + dx, y + dy) for dx, dy in sorted(((i * 14, j * 14) for i in range(-7, 8) for j in range(-5, 6)), key=lambda move: math.hypot(*move))], half, 36)
        pale.text(x - 18, y, thousands, 84, PALE, weight=700)
        pale.text(x + len(thousands) * 24, y + 13, cell['ft'] % 1000 // 100, 50, PALE, weight=700)
    pen.parts[under:under] = pale.parts
    if notes:
        pen.line(-560, height / 2 - strip, 560, height / 2 - strip, GREY, 2, cap='butt')
        pen.lines(-535, height / 2 - strip / 2, notes, 27, DARK, 'start', gap=36 / 27)
    return 1120, height


def _head(pen, start, end, tip, color, size):
    """Arrowhead on a line; it shows the direction from start to end."""
    angle = math.atan2(end[1] - start[1], end[0] - start[0])
    pen.poly([tip] + [(tip[0] - size * math.cos(angle + turn), tip[1] - size * math.sin(angle + turn)) for turn in (.45, -.45)], color)


def _boundary(pen, line, region):
    """Limit of a flight information region with its ticks (symbol 111), or plain limit of another airspace."""
    pen.poly(line, 'none', LIMIT, 4, closed=False)
    for a, b in zip(line, line[1:]) if region else ():
        length = math.dist(a, b)
        ux, uy = (b[0] - a[0]) / length, (b[1] - a[1]) / length
        for i in range(int(length // 60)):
            x, y = a[0] + ux * (30 + 60 * i), a[1] + uy * (30 + 60 * i)
            pen.line(x, y, x + uy * 13, y - ux * 13, LIMIT, 4, cap='butt')


def _airway_plate(pen, space, airway, a, b, t):
    """Designator, highest and lowest levels and distance of an airway, on the line itself."""
    rows = [(sign, value) for sign, value in (('-', airway.get('max')), ('+', airway.get('min'))) if value is not None]
    rows = [(sign, _altitude(value, t)[1]) for sign, value in rows] + ([('', f'{number(airway["dist"], t)} NM')] if airway.get('dist') else [])
    half_w = max(_half(value, 26)[0] for value in [airway['name']] + [value for _, value in rows]) + 3
    half_h = 18 + len(rows) * 17
    x, y = space.place([(a[0] + (b[0] - a[0]) * part, a[1] + (b[1] - a[1]) * part) for part in (.5, .45, .55, .4, .6, .35, .65, .3, .7, .25, .75)], half_w + 6, half_h + 6)
    pen.rect(x - half_w, y - half_h, 2 * half_w, 2 * half_h, '#ffffff', AIRWAY, 3, 6)
    pen.rect(x - half_w, y - half_h, 2 * half_w, 34, AIRWAY, AIRWAY, 3, 6)
    pen.text(x, y - half_h + 17, airway['name'], 27, '#ffffff', weight=700)
    for i, (sign, value) in enumerate(rows):
        _level(pen, x, y - half_h + 53 + i * 34, value, 26, sign)


def sidstar(pen, p, t):
    """The largest of three scales at which the labels disturb each other least."""
    trials = []
    for rank, margin in enumerate((160, 220, 280)):
        sheet = Pen()
        crowding = _draw_sidstar(sheet, p, t, margin)
        trials.append((round(crowding), rank, sheet.parts))
    pen.parts += min(trials)[2]
    return 1120, 620


def _draw_sidstar(pen, p, t, margin):
    notes = _rows(_notes(p, t), 1070, 26)
    strip, band = (len(notes) * 34 + 18 if notes else 0), 62
    spread = [point[axis] for axis in 'xy' for point in p['points']]
    count = len(p['points'])
    xs, ys = spread[:count], spread[count:]
    unit = min(24, (960 - margin) / max(1, max(xs) - min(xs)), (620 - band - strip - margin) / max(1, max(ys) - min(ys)))
    centre = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2
    places = {point['id']: ((point['x'] - centre[0]) * unit, (point['y'] - centre[1]) * unit + (band - strip) / 2) for point in p['points']}
    ends = [_ends('sidstar', leg, places, 20) for leg in p['legs']]
    _sheet(pen, 1120, 620)
    space = _Space(-552, -310 + band + 4, 552, 310 - strip - 4)
    pen.line(-560, -310 + band, 560, -310 + band, GREY, 2, cap='butt')
    title = f'{p["type"]} {p["name"]} – RWY {p["rwy"]}'
    pen.text(-535, -310 + band / 2, title, fit(title, 760, 36), DARK, 'start', 700)
    if p.get('ta'):
        pen.text(535, -310 + band / 2, f'TA {number(p["ta"], t)} ft', 32, DARK, 'end', 700)
    for a, b in ends:
        pen.arrow(*a, *b, APPROACH, TRACK_WIDTH, at_end=False, size=32)
        space.line(a, b)
        space.box((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 16, 16)
    for point in p['points']:
        x, y = places[point['id']]
        if point['type'] == 'ad':
            _runway(pen, x, y, p['rwy'], 74, 16)
            space.box(x, y, 36, 36)
        else:
            _symbol(pen, point['type'], x, y, 22)
            space.box(x, y, 26, 24)
    for point in p['points']:
        rows = [('', point['id'], 30)]
        for leg in p['legs']:
            if leg['to'] == point['id']:
                rows += [(*_altitude(limit, t), 28) for limit in sorted(str(leg['alt']).split('/'), key=lambda limit: limit.strip()[:1] != '-')] if leg.get('alt') else []
                rows += [('', _speed(leg['spd']), 25)] if leg.get('spd') else []
        rows = list(dict.fromkeys(rows))
        half_w, half_h = max(_half(value, size)[0] for _, value, size in rows), len(rows) * 20 + 4
        near = 42 if point['type'] == 'ad' else 30
        x, y = space.place([spot for radius in (near, near + 16, near + 34) for spot in _around(places[point['id']], radius, half_w, half_h)], half_w, half_h)
        for i, (sign, value, size) in enumerate(rows):
            _level(pen, x, y + (i - (len(rows) - 1) / 2) * 40, value, size, sign, BLUE if i == 0 and point['type'] in ('vor', 'vordme') else MAGENTA if i == 0 and point['type'] == 'ndb' else DARK)
    for leg, (a, b) in zip(p['legs'], ends):
        parts = [value for value in (_course(leg['track']) if leg.get('track') is not None else '', f'{number(leg["dist"], t)} NM' if leg.get('dist') else '') if value]
        half_w, half_h = max([_half(value, 27)[0] for value in parts] or [0]), len(parts) * 16 + 2
        x, y = space.place(_beside(a, b, half_w, half_h, (.5, .4, .6, .3, .7, .2), gap=12), half_w, half_h)
        pen.lines(x, y, parts, 27, BLUE, weight=700, gap=1.15, halo=PAPER)
    if _off_scale(p['legs'], places, .15):
        label = t('PAS À L’ÉCHELLE', 'NOT TO SCALE')
        half = _half(label, 25)
        pen.text(*space.place(_corners(space, *half)[2:] + _corners(space, *half)[:2], *half), label, 25, GREY, weight=700)
    _north(pen, space)
    if notes:
        pen.line(-560, 310 - strip, 560, 310 - strip, GREY, 2, cap='butt')
        pen.lines(-535, 310 - strip / 2, notes, 26, DARK, 'start', gap=34 / 26)
    return space.crowding


def _speed(value):
    value = str(value).strip()
    return {'-': 'MAX ', '+': 'MIN '}.get(value[0], '') + value.lstrip('+-@ ') + ' kt'


def _runway(pen, x, y, designator, length, width):
    """Runway seen from above, on the heading of its number."""
    digits = ''.join(c for c in str(designator) if c.isdigit())[:2]
    if not digits:
        raise ValueError(f'runway {designator!r} has no number')
    dx, dy = polar(length / 2, int(digits) * 10)
    pen.line(x - dx, y - dy, x + dx, y + dy, DARK, width, cap='butt')
    pen.line(x - dx * .82, y - dy * .82, x + dx * .82, y + dy * .82, '#ffffff', width * .16, dash=f'{length * .12:.0f} {length * .08:.0f}', cap='butt')


# ---------------------------------------------------------------------- approach chart
def _table_row(pen, x, y, values, columns, size, weight=400):
    for value, column in zip(values, columns):
        pen.text(x + column, y, value, size, DARK, 'start', weight)


def iac(pen, p, t):
    """One page: heading and frequencies, plan, sector altitudes, minima, missed approach, profile."""
    pen.rect(-570, -323, 1140, 646, PAPER, GREY, 3, 14)
    left, split, top, low = -570, 98, -273, 127   # plan between left and split, top and low
    for rule in ((left, top, -left, top), (left, low, -left, low), (split, top, split, low)):
        pen.line(*rule, GREY, 2, cap='butt')
    title = f'{p["aerodrome"]} – {t(p["title"], p["title_en"])}'
    radio = ' · '.join(p.get('freq') or [])
    pen.text(left + 18, -298, title, fit(title, 560, 32), DARK, 'start', 700)
    if radio:
        pen.text(-left - 18, -298, radio, fit(radio, 520, 23), BLUE, 'end', 700)
    _plan(pen, p, t, left, top, split, low)
    _draw_profile(pen, p['profile'], t, left + 10, low + 4, -left - 10, 321, 21, compact=True)

    x, width = split + 16, -left - split - 32
    data = [f'{t("ALT AD", "AD ELEV")} {number(p["elev_ft"], t)} ft', f'THR {p["rwy"]} {number(p["thr_elev_ft"], t)} ft'] + ([f'TA {number(p["ta"], t)} ft'] if p.get('ta') else [])
    y = below = top + 20
    if p.get('msa'):
        beacon = next((aid['ident'] for aid in p['navaids'] if aid['type'] in ('vor', 'vordme', 'ndb')), '')
        upright = len(p['msa']) > 1 and any(abs(math.cos(math.radians(sector[end]))) > .7 for sector in p['msa'] for end in ('from', 'to'))
        margin = 26 if upright else 8   # room for a bearing written above or below the circle
        _sector_altitudes(pen, p['msa'], -left - 116, top + margin + 66, 66, t)
        below = top + 2 * margin + 132
        data += ['', f'MSA 25 NM {beacon}'.rstrip()]
    for value in data:
        if value:
            pen.text(x, y, value, 23, DARK, 'start', 700)
        y += 28 if value else 10
    y = max(y - 4, below)

    rows = [(row['cat'], row['line'], row.get('circling') or '–') for row in p['minima']]
    head = ('CAT', t('Approche directe', 'Straight-in'), t('Manœuvre à vue', 'Circling'))
    if all(row[2] == '–' for row in rows):
        rows, head = [row[:2] for row in rows], head[:2]
    needs = [max(2 * _half(row[i], 1, 0)[0] for row in [head] + rows) for i in range(len(head))]
    size = min(22, (width - 14 * (len(head) - 1)) / sum(needs))
    columns = [sum(needs[:i]) * size + 14 * i for i in range(len(head))]
    step = min(27, size * 1.4)
    pen.rect(split + 6, y - 2, -left - split - 12, step * (len(rows) + 1) + 6, '#ffffff', GREY, 2, 5)
    pen.line(split + 6, y + step, -left - 6, y + step, GREY, 2, cap='butt')
    for row, weight in zip([head] + rows, [700] + [600] * len(rows)):
        _table_row(pen, x, y + step / 2 + 1, row, columns, size, weight)
        y += step
    y += 10

    heading = t('Approche interrompue :', 'Missed approach:')
    text = f'{heading} {t(p["missed"], p["missed_en"])}'
    size = next((size for size in range(22, 15, -1) if len(_rows(text, width, size)) * size * 1.22 <= low - y - 4), None)
    if not size:
        raise ValueError(f'iac: the text of the missed approach is too long ({len(text) - len(heading) - 1} characters with {len(rows)} lines of minima)')
    for i, line in enumerate(_rows(text, width, size)):
        shift, baseline = 0, y + (i + .5) * size * 1.22
        if not i:
            pen.text(x, baseline, heading, size, MISSED, 'start', 700)
            shift, line = 2 * _half(heading, size, 0)[0] + size * .5, line[len(heading) + 1:]
        if line:
            pen.text(x + shift, baseline, line, size, DARK, 'start')
    return 1140, 646


def _sector_altitudes(pen, sectors, x, y, radius, t):
    """Annex 4, symbol 171. The limits are bearings to the beacon: 090 is read on the western radius."""
    pen.circle(x, y, radius, '#ffffff', DARK, 3)
    whole = len(sectors) == 1
    for bearing in () if whole else {sector[end] % 360 for sector in sectors for end in ('from', 'to')}:
        dx, dy = polar(1, bearing + 180)
        pen.line(x, y, x + dx * radius, y + dy * radius, DARK, 2.5, cap='butt')
        _head(pen, (dx, dy), (0, 0), (x + dx * radius * .84, y + dy * radius * .84), DARK, 12)
        half_w, half_h = _half('000°', 19, 1)
        pen.text(x + dx * (radius + half_w), y + dy * (radius + half_h + 3), _course(bearing), 19, DARK)
    for sector in sectors:
        span = (sector['to'] - sector['from']) % 360 or 360
        dx, dy = (0, 0) if whole else polar(radius * (.68 if span < 80 else .63 if span < 150 else .5), sector['from'] + span / 2 + 180)
        pen.text(x + dx, y + dy, number(sector['ft'], t), 28 if whole else 18, DARK, weight=700, halo='#ffffff')


def _plan(pen, p, t, left, top, right, low):
    unit = (right - left) / 100
    place = lambda x, y: (left + x * unit, top + y * unit)
    space = _Space(left + 4, top + 4, right - 4, low - 4)
    runway = place(*p['rwy_xy'])
    tracks = [(track['kind'], [place(*point) for point in track['pts']], track.get('label') or '') for track in p['tracks']]
    for kind, points, label in tracks:
        _check_track(kind, points, label, p['rwy'])
    final = next((points for kind, points, _ in tracks if kind == 'final'), None)
    for aid in p['navaids']:
        if aid['type'] == 'loc':
            _localizer(pen, place(aid['x'], aid['y']), final, p['rwy'])
    _runway(pen, *runway, p['rwy'], 40, 11)
    space.box(*runway, 18, 18)
    legs = []   # segment that carries the label of each track
    for kind, points, label in tracks:
        if kind == 'hold':
            leg = _hold(pen, space, points, [place(aid['x'], aid['y']) for aid in p['navaids']])
        else:
            color, width = (MISSED, 5) if kind == 'missed' else (APPROACH, TRACK_WIDTH if kind == 'final' else 4.5)
            leg = max(zip(points, points[1:]), key=lambda pair: math.dist(*pair))
            points = _smooth(points, reach=40)
            if kind == 'missed':
                _dashed_arrow(pen, points, color, width, 17)
            else:
                pen.poly(points, 'none', color, width, closed=False)
                middle = leg[0][0] * .42 + leg[1][0] * .58, leg[0][1] * .42 + leg[1][1] * .58
                _head(pen, *leg, middle, color, 21)
                space.box(*middle, 9, 9)
            space.line(*points)
        legs.append((leg, label, MISSED if kind == 'missed' else DARK))
    aids = [aid for aid in p['navaids'] if aid['type'] != 'loc']
    for aid in aids:
        spot = place(aid['x'], aid['y'])
        _symbol(pen, aid['type'], *spot, 15)
        space.box(*spot, 17, 16)
    for aid in p['navaids']:
        spot, color = place(aid['x'], aid['y']), MAGENTA if aid['type'] == 'ndb' else BLUE
        if aid['type'] == 'loc':
            spot = _beam(spot, final, p['rwy'])(120, 0)
        if aid['type'].startswith('wpt'):
            half = _half(aid['ident'], 20, 3)
            pen.text(*space.place([spot_ for radius in (20, 32) for spot_ in _around(spot, radius, *half)], *half), aid['ident'], 20, DARK, weight=700, halo=PAPER)
        else:
            name = f'LOC {aid["ident"]}' if aid['type'] == 'loc' else aid['ident']
            _navaid_box(pen, space, spot, [name] + ([str(aid['freq'])] if aid.get('freq') else []), color, 19, 21)
    for leg, label, color in legs:
        if label:
            half = _half(label, 20, 3)
            pen.text(*space.place(_beside(*leg, *half, (.5, .35, .65, .22, .78, .1, .9), gap=6), *half), label, 20, color, weight=700, halo=PAPER)
    for x, y, feet in p.get('spots') or []:
        dot = place(x, y)
        value = number(feet, t)
        half = _half(value, 18, 2)
        space.box(*dot, 4, 4)
        pen.circle(*dot, 4, OBSTACLE)
        pen.text(*space.place(_around(dot, 7, *half), *half), value, 18, OBSTACLE, weight=600, halo=PAPER)
    x, y = space.place(_corners(space, 13, 32), 13, 32)
    pen.arrow(x, y + 30, x, y - 8, DARK, 3, size=14)
    pen.text(x, y - 20, 'N', 21, DARK, weight=700)


def _check_track(kind, points, label, designator):
    """Refuse a track whose written course, or whose runway, contradicts the drawing."""
    if kind not in ('initial', 'intermediate', 'final', 'missed', 'hold'):
        raise ValueError(f'iac: unknown kind of track: {kind!r} (initial, intermediate, final, missed or hold)')
    if len(points) < 2:
        raise ValueError(f'iac: the {kind} track needs at least two points')
    drawn = [math.degrees(math.atan2(b[0] - a[0], a[1] - b[1])) % 360 for a, b in zip(points, points[1:])]
    away = lambda course: min(abs((course - other + 180) % 360 - 180) for other in drawn)
    if kind == 'final':
        course = int(''.join(c for c in str(designator) if c.isdigit())[:2] or 0) * 10
        if away(course) > 40:
            raise ValueError(f'iac: the final track is drawn on {_course(drawn[-1])}, but rwy is {designator}')
    if written := re.search(r'(R\s?)?(\d{3})°', label):
        course = int(written[2])
        if min(away(course), away(course + 180) if written[1] or kind == 'hold' else 360) > 15:
            raise ValueError(f'iac: the {kind} track is labelled {label}, but drawn on {" then ".join(map(_course, drawn))}')


def _beam(tip, final, designator):
    """Function that gives a point of the localizer beam, from its reach and its angle off the axis."""
    end, start = (final[-1], final[-2]) if final else ((0, 0), polar(1, int(designator[:2]) * 10 + 180))
    angle = math.degrees(math.atan2(start[0] - end[0], end[1] - start[1]))
    return lambda reach, turn: tuple(a + b for a, b in zip(tip, polar(reach, angle + turn)))


def _localizer(pen, tip, final, designator):
    """Annex 4, symbol 108: a narrow beam along the final approach, shaded on one side."""
    beam = _beam(tip, final, designator)
    pen.poly([tip, beam(205, 4), beam(190, 0)], '#9db8df', 'none')
    pen.poly([tip, beam(205, 4), beam(190, 0), beam(205, -4)], 'none', BLUE, 2)


def _smooth(points, closed=False, reach=1e9):
    """Points of a track whose corners are rounded over a limited reach."""
    curve, last = [], len(points) - 1
    for i, corner in enumerate(points):
        if not closed and i in (0, last):
            curve.append(corner)
            continue
        sides = points[i - 1], points[(i + 1) % len(points)]
        cut = min(reach, *(.45 * math.dist(corner, side) for side in sides))
        a, b = (tuple(c + (q - c) * cut / (math.dist(corner, side) or 1) for c, q in zip(corner, side)) for side in sides)
        curve += [tuple((1 - u) ** 2 * m + 2 * u * (1 - u) * c + u * u * n for m, c, n in zip(a, corner, b)) for u in (k / 8 for k in range(9))]
    return curve


def _hold(pen, space, points, fixes):
    """Pattern given by its inbound leg flown to the fix and an optional point on the holding side (right turns
    otherwise), by its four corners in flight order, or by a longer outline. Returns the leg that carries the label."""
    if len(points) > 4 and math.dist(points[0], points[-1]) < 2:
        points = points[:-1]
    if len(points) > 4:
        pen.poly(_smooth(points, closed=True), 'none', APPROACH, 4.5)
        legs = sorted(zip(points, points[1:] + points[:1]), key=lambda pair: -math.dist(*pair))[:2]
    else:
        if len(points) == 4:   # the inbound leg is the long side that ends at a fix
            turns = [points[i:] + points[:i] for i in range(4)]
            long = max(math.dist(*turn[:2]) for turn in turns)
            points = min((turn for turn in turns if math.dist(*turn[:2]) > .75 * long), key=lambda turn: min((math.dist(turn[1], fix) for fix in fixes), default=0))[:3]
        start, fix, *rest = points
        length = math.dist(start, fix)
        ux, uy = (fix[0] - start[0]) / length, (fix[1] - start[1]) / length
        offset = (rest[0][1] - fix[1]) * ux - (rest[0][0] - fix[0]) * uy if rest else min(.6 * length, 50)
        side, wide = -1 if offset < 0 else 1, max(26, min(abs(offset), 60))
        across = -side * uy * wide, side * ux * wide
        turning, end = ((x + across[0], y + across[1]) for x, y in (fix, start))
        _racetrack(pen, start, fix, turning, end, side, 4.5)
        for (x, y), out in ((fix, 1), (start, -1)):
            space.box(x + across[0] / 2 + out * ux * wide / 4, y + across[1] / 2 + out * uy * wide / 4, wide * .3, wide * .3)
        legs = [(start, fix), (turning, end)]
    for a, b in legs:
        _head(pen, a, b, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), APPROACH, 18)
        space.line(a, b)
    return legs[0]
