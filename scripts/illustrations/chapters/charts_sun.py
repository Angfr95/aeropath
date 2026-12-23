"""General navigation: great circles, charts, the family of conformal projections and the Sun below the horizon."""
import math

from . import diagram
from .board import AMBER, CYAN, DARK, GREEN, INK, ORANGE, PURPLE, polar
from .earth_loading import METAL, SEA

GRID, RIM = '#3c6d96', '#6f93b5'
DASH = '16 11'


def unit(lat, lon):
    """Point of the unit sphere: east, towards the viewer, up."""
    lat, lon = math.radians(lat), math.radians(lon)
    return math.cos(lat) * math.sin(lon), math.cos(lat) * math.cos(lon), math.sin(lat)


def position(vector):
    """Latitude and longitude of a vector of any length."""
    east, near, up = vector
    return math.degrees(math.atan2(up, math.hypot(east, near))), math.degrees(math.atan2(east, near))


def great_circle(start, end, steps=40):
    """Positions along the shortest arc: the chord between the two points, pushed back to the surface."""
    a, b = unit(*start), unit(*end)
    return [position([p + (q - p) * i / steps for p, q in zip(a, b)]) for i in range(steps + 1)]


def small_circle(lat, lon, radius):
    """Positions at a constant distance, in degrees of arc, from a centre."""
    centre, north = unit(lat, lon), unit(lat + 90, lon)
    east = math.cos(math.radians(lon)), -math.sin(math.radians(lon)), 0
    out, across = math.cos(math.radians(radius)), math.sin(math.radians(radius))
    turns = [math.radians(10 * i) for i in range(37)]
    return [position([out * c + across * (math.cos(a) * n + math.sin(a) * e) for c, n, e in zip(centre, north, east)]) for a in turns]


def spread(lat):
    """Height of a parallel on a direct Mercator chart, in radii of the globe."""
    return math.log(math.tan(math.radians(45 + lat / 2)))


def cone_chart(n, pole, scale):
    """Conformal chart with its pole at a canvas point; n is the constant of the cone, 1 for a polar stereographic."""
    def place(lat, lon):
        dx, dy = polar(scale * math.exp(-n * spread(lat)), 180 - n * lon)
        return pole[0] + dx, pole[1] + dy
    return place


class Globe:
    """Orthographic globe of a given radius in pixels, seen from a latitude equal to its tilt, on the meridian 0."""

    def __init__(self, b, x, y, radius, tilt):
        self.b, self.x, self.y, self.radius = b, x, y, radius
        self.sin, self.cos = math.sin(math.radians(tilt)), math.cos(math.radians(tilt))
        b.circle(x, y, radius, SEA, RIM, 3)

    def at(self, east, near, up):
        """Canvas point of a point given in radii of the globe."""
        return self.x + self.radius * east, self.y - self.radius * (up * self.cos - near * self.sin)

    def draw(self, positions, color=GRID, width=2, dash=None):
        """Part of a line of positions that lies on the near side."""
        points = [unit(*p) for p in positions]
        self.b.curve([self.at(*p) for p in points if p[1] * self.cos + p[2] * self.sin > -.01], color, width, dash=dash)

    def graticule(self, parallels, meridians):
        for lat in parallels:
            self.draw([(lat, lon) for lon in range(-180, 181, 4)])
        for lon in meridians:
            self.draw([(lat, lon) for lat in range(-90, 91, 4)])

    def ring(self, up, radius, start=0, end=360):
        """Horizontal circle around the axis; 0 to 180 is its near half, from right to left."""
        angles = [math.radians(start + (end - start) * i / 48) for i in range(49)]
        return [self.at(radius * math.cos(a), radius * math.sin(a), up) for a in angles]

    def cylinder(self, bottom, top):
        """Clear cylinder touching the equator."""
        self.b.poly(self.ring(top, 1, 360, 180) + self.ring(bottom, 1, 180, 0), METAL, opacity=.22)
        for side in (-1, 1):
            self.b.line(*self.at(side, 0, bottom), *self.at(side, 0, top), INK, 3)
        self.b.curve(self.ring(top, 1), INK, 3)
        self.b.curve(self.ring(bottom, 1, 0, 180), INK, 3)

    def cone(self, low, high, bottom):
        """Clear cone cutting the globe along two parallels; bottom is the height of its rim."""
        middle, half = math.radians((low + high) / 2), math.radians((high - low) / 2)
        apex = math.cos(half) / math.sin(middle)
        rim = (apex - bottom) * math.tan(middle)
        lean = math.degrees(math.asin(rim * self.sin / ((apex - bottom) * self.cos)))
        self.b.poly([self.at(0, 0, apex)] + self.ring(bottom, rim, -lean, 180 + lean), METAL, INK, 3, opacity=.3)
        self.b.poly([self.at(0, 0, apex)] + self.ring(bottom, rim, -lean, 180 + lean), stroke=INK, width=3)


@diagram('ATPL_061_110')
def pro_061_110(b, t):
    """Globe seen from the equator: parallels are level lines and each great circle leaves its own towards the pole."""
    globe = Globe(b, 600, 416, 270, 0)
    globe.graticule((-60, 60), (-60, -30, 0, 30, 60))
    globe.draw([(0, lon) for lon in range(-90, 91, 5)], INK, 5)
    point = lambda lat, lon: globe.at(*unit(lat, lon))
    for side in (1, -1):
        start, end = (side * 30, -65), (side * 30, 65)
        arc = great_circle(start, end)
        globe.draw([(start[0], lon) for lon in range(-65, 66, 5)], ORANGE, 7, DASH)
        globe.draw(arc, CYAN, 8)
        (x, y), summit = point(start[0], 0), point(*arc[20])
        b.arrow(x, y - side * 8, x, summit[1] + side * 10, INK, 7, size=22)
        b.circle(*summit, 10, CYAN, DARK, 3)
        for place in (start, end):
            b.circle(*point(*place), 12, INK, DARK, 3)
        x, y = point(*start)
        ahead = point(*arc[3])
        slope = math.degrees(math.atan2(ahead[1] - y, ahead[0] - x))
        b.curve([(x + 74 * math.cos(a), y + 74 * math.sin(a)) for a in (math.radians(slope * i / 8) for i in range(9))], GREEN, 7)

        arc_name, line_name = 418 - side * 208, 418 - side * 72
        b.callout(900, arc_name, t('Orthodromie', 'Great circle'), point(*arc[32]), CYAN, 36, 'start', 700)
        b.callout(900, line_name, t('Loxodromie', 'Rhumb line'), point(side * 30, 30), ORANGE, 36, 'start', 700)
        if side > 0:
            b.callout(300, 144, 'Vertex', summit, CYAN, 34, 'end', 700)
            b.callout(300, 230, t('Angle de', 'Conversion'), (x + 74 * math.cos(math.radians(slope * .9)), y + 74 * math.sin(math.radians(slope * .9))), GREEN, 34, 'end', 700)
            b.text(300, 272, t('conversion', 'angle'), 34, GREEN, 'end', 700)
    b.text(314, 418, t('Équateur', 'Equator'), 32, INK, 'end', 600)
    b.text(690, 142, t('Pôle Nord', 'North Pole'), 32, INK, 'start', 600)
    b.text(690, 690, t('Pôle Sud', 'South Pole'), 32, INK, 'start', 600)
    for lat in (-90, 90):
        b.circle(*point(lat, 0), 8, INK, DARK, 2)


@diagram('ATPL_061_111')
def pro_061_111(b, t):
    """Lambert sheet with the gestures of measurement: protractor at the middle, dividers on a meridian."""
    x0, y0, x1, y1 = 34, 134, 1166, 612
    middle, constant = 45, math.sin(math.radians(45))
    reach, centre = 1128, (600, 370)
    chart = cone_chart(constant, (centre[0], centre[1] - reach), reach / math.exp(-constant * spread(middle)))
    frame = b.clip(f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" rx="8"/>')
    along = lambda lat, start, end: [chart(lat, start + (end - start) * i / 24) for i in range(25)]
    with b.group(clip=frame):
        b.rect(x0, y0, x1 - x0, y1 - y0, SEA)
        for lat in (35, 45, 55):
            b.curve(along(lat, -60, 60), RIM, 3)
        for lon in range(-60, 61, 20):
            b.line(*chart(20, lon), *chart(70, lon), RIM, 3)
        for lat in range(30, 60):
            x, y = chart(lat, 20)
            dx, dy = polar(16 if lat % 5 else 26, 90 - constant * 20)
            b.line(x, y, x + dx, y + dy, AMBER, 3)
    b.rect(x0, y0, x1 - x0, y1 - y0, stroke=INK, width=3, radius=8)

    b.curve(along(52.8, -20, 0), PURPLE, 7)
    b.lines(476, 276, t(('Convergence', 'de la carte'), ('Chart', 'convergence')), 32, PURPLE, weight=700)

    x, y = chart(45, -20)
    lean = constant * 20
    corner = [(x + dx, y + dy) for dx, dy in (polar(32, lean - 90), polar(32 * math.sqrt(2), lean - 135), polar(32, lean + 180))]
    b.poly([(x, y)] + corner, GREEN, GREEN, 3, opacity=.45)
    b.poly(corner, stroke=GREEN, width=5, closed=False)
    b.text(x - 52, y + 38, t('Angle droit', 'Right angle'), 32, GREEN, 'end', 700)

    track, half = 79, 104
    (ax, ay), (bx, by) = (polar(length, track) for length in (-530, 530))
    b.add(f'<path d="M{centre[0]} {centre[1] - half}A{half} {half} 0 0 1 {centre[0]} {centre[1] + half}Z" fill="{INK}" opacity=".2" stroke="{INK}" stroke-width="3"/>')
    for angle in range(0, 181, 15):
        (sx, sy), (ex, ey) = polar(half - 14, angle), polar(half, angle)
        b.line(centre[0] + sx, centre[1] + sy, centre[0] + ex, centre[1] + ey, INK, 3)
    b.line(centre[0], centre[1] - half - 24, centre[0], centre[1] + half + 10, INK, 5)
    b.line(centre[0] + ax, centre[1] + ay, centre[0] + bx, centre[1] + by, CYAN, 8)
    for x, y in ((centre[0] + ax, centre[1] + ay), (centre[0] + bx, centre[1] + by)):
        b.circle(x, y, 11, INK, DARK, 3)
    b.curve([(centre[0] + dx, centre[1] + dy) for dx, dy in (polar(66, track * i / 12) for i in range(13))], INK, 7, 20)
    b.lines(456, 500, t(('Route mesurée', 'au milieu'), ('Track measured', 'at the middle')), 30, INK, weight=700)
    b.lines(988, 200, t(('Droite ≈', 'grand cercle'), ('Straight line ≈', 'great circle')), 30, CYAN, weight=700)

    points = [chart(lat, 20) for lat in (37, 42)]
    hinge = points[1][0] - 130, (points[0][1] + points[1][1]) / 2 + 30
    b.line(*hinge, hinge[0] - 40, hinge[1] + 9, METAL, 12)
    for point in points:
        b.poly([point, (hinge[0], hinge[1] - 9), (hinge[0], hinge[1] + 9)], METAL, DARK, 1.5)
    b.circle(*hinge, 15, INK, DARK, 3)
    b.lines(1040, 378, t(('Échelle des', 'latitudes :', '1′ = 1 NM'), ('Latitude', 'scale:', '1′ = 1 NM')), 30, AMBER, weight=700, gap=1.2)

    step = 300 / 60 * math.radians(reach)
    b.text(60, 652, t('Échelle graphique', 'Graduated scale'), 32, AMBER, 'start', 700)
    for i, miles in enumerate(('0', '300', '600', '900', t('1 200 NM', '1,200 NM'))):
        x = 420 + i * step
        if i < 4:
            b.rect(x, 632, step, 18, AMBER if i % 2 else 'none', AMBER, 3)
        b.line(x, 626, x, 656, AMBER, 3)
        b.text(x, 680, miles, 26, INK, weight=600)


@diagram('ATPL_061_112')
def pro_061_112(b, t):
    """Globe and chart to one scale: equal circles on the globe grow on the chart as 1/cos(latitude)."""
    radius, level = 186, 500
    globe = Globe(b, 226, level, radius, 20)
    globe.graticule((-30, 30, 60), range(-180, 180, 30))
    globe.draw([(0, lon) for lon in range(-100, 101, 4)], INK, 5)
    left, right, bottom, top = 652, 1108, -40, 69
    chart = lambda lat, lon: (left + 74 + radius * math.radians(lon), level - radius * spread(lat))
    b.rect(left, chart(top, 0)[1], right - left, chart(bottom, 0)[1] - chart(top, 0)[1], SEA, INK, 3)
    for lon in range(0, 111, 30):
        b.line(*chart(top, lon), *chart(bottom, lon), GRID, 3)
    for lat in (-30, 0, 30, 60):
        y = chart(lat, 0)[1]
        b.line(left, y, right, y, *((GRID, 3) if lat else (INK, 5)))
        if lat >= 0:
            b.text(right + 10, y, f'{lat}°', 30, INK, 'start', 600)
    for lat in (0, 30, 60):
        circle = small_circle(lat, 0, 8)
        for place in (lambda p: globe.at(*unit(*p)), lambda p: chart(*p)):
            b.poly([place(p) for p in circle], GREEN, DARK, 2)
    globe.cylinder(spread(bottom), spread(top))

    start, end = (24, 34), (52, 108)
    arc = great_circle(start, end)
    (x1, y1), (x2, y2) = chart(*start), chart(*end)
    b.line(x1, y1, x2, y2, ORANGE, 7, DASH)
    b.curve([chart(*p) for p in arc], CYAN, 7)
    for place in (start, end):
        b.circle(*chart(*place), 10, INK, DARK, 3)
    b.rect(806, 208, 202, 40, SEA)
    b.callout(907, 228, t('Orthodromie', 'Great circle'), chart(*arc[20]), CYAN, 32, weight=700)
    b.rect(886, 430, 186, 40, SEA)
    b.callout(979, 450, t('Loxodromie', 'Rhumb line'), (.4 * x1 + .6 * x2, .4 * y1 + .6 * y2), ORANGE, 32, weight=700)

    b.line(226 + radius + 6, level, left - 6, level, INK, 3, '4 9')
    b.lines(533, level + 46, t(('Équateur :', 'échelle exacte'), ('Equator:', 'correct scale')), 28, INK, weight=700)
    b.callout(533, 206, t('Cylindre', 'Tangent'), (226 + radius, 222), METAL, 30, weight=700)
    b.text(533, 244, t('tangent', 'cylinder'), 30, METAL, weight=700)
    b.lines(533, 346, t(('Même surface', 'réelle'), ('Same true', 'area')), 30, GREEN, weight=700)
    b.line(484, 364, 258, 380, GREEN, 3)
    b.line(620, 312, 672, 282, GREEN, 3)


@diagram('ATPL_061_113')
def pro_061_113(b, t):
    """The same two places on three conformal charts: only the constant of the cone changes."""
    lower, upper, edge = 35, 65, 45
    constant = math.log(math.cos(math.radians(lower)) / math.cos(math.radians(upper))) / (spread(upper) - spread(lower))
    globes = [Globe(b, x, 278, 80, 20) for x in (220, 600, 980)]
    for globe in globes:
        globe.graticule((0, 30, 60), range(-180, 180, 30))
    globes[0].cylinder(-.85, 1)
    globes[0].draw([(0, lon) for lon in range(-100, 101, 5)], AMBER, 5)
    globes[1].cone(lower, upper, .3)
    for lat in (lower, upper):
        globes[1].draw([(lat, lon) for lon in range(-180, 181, 5)], AMBER, 5)
    plane = globes[2].ring(1, 1.5, 25, 385)[::12]
    b.poly(plane, METAL, opacity=.35)
    b.poly(plane, stroke=INK, width=3)
    b.circle(*globes[2].at(0, 0, 1), 7, AMBER, DARK, 2)

    base, scale = 620, 126
    mercator = lambda lat, lon: (220 + scale * math.radians(lon), base - scale * spread(lat))
    lambert = cone_chart(constant, (600, 388), 296)
    stereographic = cone_chart(1, (980, 525), 240)
    for chart, lats, lons in ((mercator, (-14, 15, 30, 45, 60, 71), range(-75, 76, 25)), (lambert, (15, 30, 45, 60, 78), range(-60, 61, 20)),
                              (stereographic, (35, 50, 65, 80), range(-180, 180, 30))):
        first, last = (-180, 180) if chart is stereographic else (lons[0], lons[-1])
        parallel = lambda lat: [chart(lat, first + (last - first) * i / 72) for i in range(73)]
        far = 90 if chart is stereographic else lats[-1]
        outline = parallel(lats[0]) + ([] if chart is stereographic else parallel(far)[::-1])
        b.poly(outline, SEA)
        for lat in lats[1:]:
            b.poly(parallel(lat), stroke=GRID, width=2, closed=False)
        for lon in lons:
            b.line(*chart(lats[0], lon), *chart(far, lon), GRID, 2)
        b.poly(outline, stroke=INK, width=3)
        b.curve([chart(50, -edge + 2 * edge * i / 24) for i in range(25)], ORANGE, 6, dash='12 9')
        b.curve([chart(*p) for p in great_circle((50, -edge), (50, edge))], CYAN, 6)
        for lon in (-edge, edge):
            b.circle(*chart(50, lon), 8, INK, DARK, 2)
    for y, half, name, color in ((428, 92, t('Grand cercle', 'Great circle'), CYAN), (524, 84, t('Loxodromie', 'Rhumb line'), ORANGE)):
        b.rect(220 - half, y - 16, 2 * half, 32, SEA)
        b.text(220, y, name, 28, color, weight=700)
    b.callout(790, 268, t('Parallèles', 'Standard'), globes[1].at(*unit(lower, 58)), AMBER, 28, weight=700)
    b.text(790, 304, t('standard', 'parallels'), 28, AMBER, weight=700)

    for x, name, value in ((220, t('Mercator directe', 'Direct Mercator'), 'n = 0'), (600, 'Lambert', '0 < n < 1'),
                           (980, t('Stéréographique polaire', 'Polar stereographic'), 'n = 1')):
        b.text(x, 144, name, 29, INK, weight=700)
        b.text(x, 682, value, 34, AMBER, weight=700)


@diagram('ATPL_061_114')
def pro_061_114(b, t):
    """True angles: 63 pixels for one degree of height, magnified three times in the lens around the visible sunset."""
    horizon, degree, sunset, night = 290, 63, 330, 900
    disc, refraction, dusk = .267, .567, 6
    low = disc + refraction
    pace = (night - sunset) / (dusk - low)
    sun = lambda depth: (sunset + (depth - low) * pace, horizon + depth * degree)
    ground = '#101c2b'
    stops = ((0, '#8cc4e8'), (.14, '#f2c078'), ((sunset - 30) / 1140, '#ee8f56'), (.5, '#8a5570'), ((night - 30) / 1140, '#16264a'), (1, '#070d1c'))
    b.add('<defs><linearGradient id="dusk">' + ''.join(f'<stop offset="{at:.3f}" stop-color="{color}"/>' for at, color in stops) + '</linearGradient></defs>')
    b.rect(30, 130, 1140, horizon - 130, 'url(#dusk)')
    b.rect(30, horizon, 1140, 700 - horizon, ground)
    for x in (sunset, night):
        b.line(x, 134, x, horizon, INK, 3, '9 8')
    b.line(30, horizon, 1170, horizon, INK, 5)
    b.line(*sun(-1.7), *sun(dusk), INK, 3, '10 9')

    def star(x, y, zoom=1):
        b.circle(x, y, disc * degree * zoom, AMBER, DARK, 2)

    def lifted(x, y, zoom=1):
        """Image raised by refraction, seen with its upper limb on the horizon."""
        radius = disc * degree * zoom
        b.circle(x, y - refraction * degree * zoom, radius, '#ffb45c', opacity=.35)
        b.add(f'<circle cx="{x}" cy="{y - refraction * degree * zoom:.1f}" r="{radius:.1f}" fill="none" stroke="{ORANGE}" stroke-width="{2 + zoom:.0f}" stroke-dasharray="{4 * zoom} {3 * zoom}"/>')

    x, y = sun(-1)
    b.circle(x, y, 34, '#fff3c9', opacity=.45)
    star(x, y)
    star(*sun(low))
    lifted(*sun(low))
    star(*sun(dusk))

    x, y, size, zoom = 186, 552, 138, 3
    level = y - 92
    b.circle(sunset, horizon + 28, 46, stroke=INK, width=3)
    b.line(sunset - 38, horizon + 54, x + 84, y - 112, INK, 3)
    lens = b.clip(f'<circle cx="{x}" cy="{y}" r="{size}"/>')
    with b.group(clip=lens):
        b.rect(x - size, y - size, 2 * size, 2 * size, '#1a2b40')
        b.rect(x - size, y - size, 2 * size, level - y + size, '#e08a58')
        b.line(x - size, level, x + size, level, INK, 5)
    star(x, level + low * degree * zoom, zoom)
    lifted(x, level + low * degree * zoom, zoom)
    b.circle(x, y, size, stroke=INK, width=5)
    b.arrow(x + 72, level + low * degree * zoom, x + 72, level + disc * degree * zoom, CYAN, 7, size=22)

    b.text(222, 164, t('Jour', 'Daylight'), 38, DARK, weight=700)
    b.text(615, 210, t('Crépuscule civil', 'Civil twilight'), 42, INK, weight=700)
    b.text(1035, 210, t('Nuit', 'Night'), 42, INK, weight=700)
    b.text(1156, 318, 'Horizon', 30, INK, 'end', 600)
    b.text(392, 322, t('Coucher visible', 'Visible sunset'), 34, ORANGE, 'start', 700)
    b.callout(346, 560, t('Réfraction', 'Refraction'), (x + 72, 560), CYAN, 32, 'start', 700)
    b.callout(346, 624, t('Position', 'True'), (x + 40, 634), AMBER, 32, 'start', 700)
    b.text(346, 664, t('réelle', 'position'), 32, AMBER, 'start', 700)
    x, y = sun(dusk)
    b.line(x + 20, y, x + 74, y, INK, 3)
    b.arrow(x + 60, 480, x + 60, horizon + 3, INK, 5, size=20)
    b.arrow(x + 60, 480, x + 60, y, INK, 5, size=20)
    b.text(x + 82, 480, '6°', 54, INK, 'start', 700)
    b.text(664, 630, t('Fin du', 'End of'), 32, INK, weight=700)
    b.callout(664, y, t('crépuscule civil', 'civil twilight'), (x - 20, y), INK, 32, weight=700)
