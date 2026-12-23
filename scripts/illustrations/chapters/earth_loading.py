"""General navigation and loading: position on the globe, norths, distances, the chain of speeds, masses and balance."""
import math

from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, EDGE, GREEN, INK, MUTED, ORANGE, PANEL, PURPLE, RED, polar

METAL, GLASS, SEA = '#9db2c8', '#2b4a6b', '#1c4468'
# Stations of the jet, from the middle of its fuselage, positive aft.
NOSE_WHEEL, LEMAC, TEMAC, MAIN_WHEEL, TAILPLANE = -370, -65, 120, 60, 445


def jet(b, x, y, scale=1, gear=False):
    """Twin jet seen from the side, nose to the left, 1000 long at scale 1; its wheels touch the ground 150 below the axis."""
    with b.group(f'translate({x:.1f} {y:.1f}) scale({scale})'):
        if gear:
            for wheel, top, radius in ((NOSE_WHEEL, 50, 20), (MAIN_WHEEL, 60, 26)):
                b.line(wheel, top, wheel, 150 - radius, METAL, 10)
                b.circle(wheel, 150 - radius, radius - 3, DARK, METAL, 6)
        b.path('M320-48L432-205H500L474-26Z', METAL, DARK, 2)
        b.path('M-500 10C-488-18-440-56-370-56H300C380-56 460-42 500-24C468 6 380 56 240 56H-380C-450 56-498 38-500 10Z', INK)
        b.path('M-458-32H-424L-418-12H-474Z', GLASS)
        for window in range(-380, 300, 26):
            b.rect(window, -34, 11, 14, GLASS, radius=4)
        b.path('M380-14L478 8H512L476-18Z', METAL, DARK, 2)
        b.rect(-255, 52, 112, 48, METAL, DARK, 2, 18)
        b.path('M-170 28L40 92H100L140 36Q-20 20-170 28Z', METAL, DARK, 2)


@diagram('ATPL_061_101')
def pro_061_101(b, t):
    """Orthographic globe: longitude is an angle in the plane of the equator, latitude an angle up from that plane."""
    cx, cy, radius = 460, 428, 262
    tilt, west = math.radians(25), 20

    def place(lat, lon, reach=1):
        """Canvas point, and whether it stands on the near side, for a viewer above 25° N 020° W."""
        lat, lon = math.radians(lat), math.radians(lon + west)
        up = math.sin(lat) * math.cos(tilt) - math.cos(lat) * math.cos(lon) * math.sin(tilt)
        near = math.sin(lat) * math.sin(tilt) + math.cos(lat) * math.cos(lon) * math.cos(tilt)
        return (cx + reach * radius * math.cos(lat) * math.sin(lon), cy - reach * radius * up), near >= -.01

    def visible(places, color, width):
        b.curve([point for point, near in map(lambda p: place(*p), places) if near], color, width)

    b.line(cx, 140, cx, 690, MUTED, 3, '10 8')
    b.circle(cx, cy, radius, SEA, '#6f93b5', 3)
    for lon in range(-90, 61, 30):
        visible([(lat, lon) for lat in range(-90, 91, 5)], '#3c6d96', 2)
    for lat in (-30, 30, 60):
        visible([(lat, lon) for lon in range(-140, 101, 5)], '#3c6d96', 2)
    centre = cx, cy
    east = [place(0, lon)[0] for lon in range(0, 31, 2)]
    north = [place(lat, 30)[0] for lat in range(0, 51, 2)]
    b.poly([centre] + east, AMBER, opacity=.55)
    b.poly([centre] + north, CYAN, opacity=.45)
    visible([(0, lon) for lon in range(-110, 71, 5)], INK, 6)
    visible([(lat, 0) for lat in range(-90, 91, 5)], INK, 6)
    visible([(lat, 30) for lat in range(-90, 91, 5)], METAL, 4)
    visible([(50, lon) for lon in range(-180, 181, 5)], METAL, 4)
    for point, color in ((east[0], AMBER), (east[-1], INK), (north[-1], CYAN)):
        b.line(*centre, *point, color, 3)
    b.curve(east, AMBER, 9, 28)
    b.curve(north, CYAN, 9, 28)
    b.circle(*centre, 7, INK)
    b.circle(*north[-1], 11, RED, INK, 3)

    b.text(cx + 18, 146, t('Pôle Nord', 'North Pole'), 30, INK, 'start', 600)
    b.text(north[-1][0] + 6, north[-1][1] - 40, 'P', 38, INK, weight=700)
    b.callout(800, 212, t('Parallèle de P', 'Parallel of P'), place(50, 80)[0], INK, 30, 'start')
    b.callout(800, 340, 'Latitude 50° N', place(26, 30)[0], CYAN, 36, 'start', 700)
    b.callout(800, 520, 'Longitude 030° E', place(0, 14)[0], AMBER, 36, 'start', 700)
    b.callout(800, 604, t('Méridien de P', 'Meridian of P'), place(-26, 30)[0], INK, 30, 'start')
    b.callout(800, 676, 'Greenwich 0°', place(-48, 0)[0], INK, 30, 'start')
    b.callout(30, 640, t('Équateur 0°', 'Equator 0°'), place(0, -62)[0], INK, 30, 'start')


@diagram('ATPL_061_102')
def pro_061_102(b, t):
    """Both errors are east, so each north comes closer to the nose and each heading is smaller than the one before."""
    x, y, heading = 420, 610, 75
    at = lambda reach, angle: tuple(a + d for a, d in zip((x, y), polar(reach, angle)))

    def sweep(reach, start, end, color, width=6, head=22):
        b.curve([at(reach, start + (end - start) * i / 24) for i in range(25)], color, width, head)

    b.line(x, y, *at(560, heading), INK, 3, '14 9')
    norths = ((0, 455, INK, 330, t('Nord vrai', 'True north'), t('Cap vrai', 'True heading')),
              (20, 455, CYAN, 245, t('Nord magnétique', 'Magnetic north'), t('Cap magnétique', 'Magnetic heading')),
              (28, 405, AMBER, 160, t('Nord compas', 'Compass north'), t('Cap compas', 'Compass heading')))
    for i, (angle, length, color, reach, north, name) in enumerate(norths):
        b.arrow(x, y, *at(length, angle), color, 7, size=26)
        sweep(reach, angle, heading, color)
        end = at(reach, heading)
        b.callout(end[0] + 26, end[1] + 60 + 24 * i, name, end, color, 32, 'start', 700)
    b.text(x - 22, 168, norths[0][4], 32, INK, 'end', 700)
    for i in (1, 2):
        tip = at(norths[i][1], norths[i][0])
        b.text(tip[0] + 20, tip[1] + 4, norths[i][4], 32, norths[i][2], 'start', 700)
    sweep(390, 0, 20, PURPLE, 7, 20)
    b.callout(x - 60, 270, t('Déclinaison E', 'Variation E'), at(390, 6), PURPLE, 30, 'end', 700)
    sweep(365, 20, 28, GREEN, 7, 18)
    b.callout(690, 330, t('Déviation E', 'Deviation E'), at(365, 22), GREEN, 30, 'start', 700)
    b.aeroplane(x, y, .95, heading)


@diagram('ATPL_061_103')
def pro_061_103(b, t):
    """Gore with its true cosine outline: the bands are equally high, but the upper one is much narrower."""
    x, base, degree, half = 610, 676, 5.6, 235
    level = lambda lat: base - lat * degree
    edge = lambda lat: half * math.cos(math.radians(lat))
    b.poly([(x + side * edge(lat), level(lat)) for side, lats in ((-1, range(0, 91, 3)), (1, range(90, -1, -3))) for lat in lats], SEA, INK, 5)
    tall = 8
    for low in (10, 66):
        b.poly([(x + side * edge(lat), level(lat)) for side, lat in ((-1, low), (-1, low + tall), (1, low + tall), (1, low))], AMBER, opacity=.8)
        top, left = level(low + tall), x - edge(low) - 34
        for lat in (low, low + tall):
            b.line(left - 14, level(lat), x - edge(lat) - 6, level(lat), AMBER, 3)
        b.arrow(left, top + tall * degree / 2, left, top, AMBER, 4, size=14)
        b.arrow(left, top + tall * degree / 2, left, level(low), AMBER, 4, size=14)
        b.lines(left - 26, level(low + tall / 2), (t('1° de latitude :', '1° of latitude:'), '60 NM'), 30, AMBER, 'end', 700)
    for lat, name in ((0, t('Équateur : 60 NM', 'Equator: 60 NM')), (30, t('30° N : 52 NM', '30° N: 52 NM')), (45, t('45° N : 42 NM', '45° N: 42 NM'))):
        for side in (-1, 1):
            b.arrow(x, level(lat), x + side * edge(lat), level(lat), CYAN, 6, size=22)
        b.text(x, level(lat) - 26, name, 32, CYAN, weight=700)
    b.circle(x, level(90), 8, CYAN)
    b.callout(700, level(90) + 4, t('Pôle : 0 NM', 'Pole: 0 NM'), (x + 6, level(90)), CYAN, 32, 'start', 700)
    b.lines(1000, 330, (t('Largeur =', 'Width ='), '60 NM ×', 'cos (latitude)'), 34, INK, weight=700)


@diagram('ATPL_061_104')
def pro_061_104(b, t):
    """Four speeds from top to bottom; the words beside each arrow are the correction to apply."""
    left, wide, tall, pitch = 40, 710, 104, 152
    rows = ((t('Vitesse conventionnelle', 'Calibrated airspeed'), 'CAS', CYAN, t('densité : + 2 % par 1 000 ft', 'density: + 2% per 1,000 ft')),
            (t('Vitesse propre', 'True airspeed'), 'TAS', INK, t('vent : − de face, + arrière', 'wind: − headwind, + tailwind')),
            (t('Vitesse sol', 'Ground speed'), 'GS', AMBER, t('× pente', '× gradient')),
            (t('Vitesse verticale', 'Vertical speed'), '', GREEN, ''))
    for i, (name, short, color, correction) in enumerate(rows):
        top = 134 + i * pitch
        b.rect(left, top, wide, tall, PANEL, color, 4, 16)
        b.text(left + 200, top + tall / 2, name, 34, color, 'start', 700)
        b.text(left + wide - 24, top + tall / 2, short, 46, color, 'end', 700)
        if correction:
            b.arrow(left + 110, top + tall + 3, left + 110, top + pitch - 3, ORANGE, 12, size=28)
            b.text(left + 200, top + tall + 24, correction, 30, ORANGE, 'start', 700)

    x, y = left + 100, 186
    b.circle(x, y, 44, DARK, INK, 4)
    for angle in range(0, 331, 30):
        (x1, y1), (x2, y2) = polar(31, angle), polar(39, angle)
        b.line(x + x1, y + y1, x + x2, y + y2, INK, 3)
    tip = polar(32, 130)
    b.line(x, y, x + tip[0], y + tip[1], CYAN, 6)
    b.circle(x, y, 6, CYAN)

    y += pitch
    b.cloud(x - 46, y - 18, .5, '#5f7f9f')
    b.cloud(x + 50, y + 26, .5, '#5f7f9f')
    b.side_aeroplane(x, y + 6, .6, gear=False)

    y += pitch
    b.side_aeroplane(x, y - 14, .55, gear=False)
    b.poly([(left + 44, y + 18), (left + 180, y + 18), (left + 156, y + 44), (left + 20, y + 44)], '#6d8453')
    b.add(f'<ellipse cx="{x}" cy="{y + 31}" rx="46" ry="7" fill="{DARK}"/>')

    y += pitch
    b.poly([(left + 24, y + 38), (left + 150, y + 38), (left + 150, y - 26)], stroke=MUTED, width=3, dash='8 6')
    b.side_aeroplane(x - 24, y - 6, .5, math.degrees(math.atan2(64, 126)), gear=False)
    b.arrow(left + 172, y + 40, left + 172, y - 40, GREEN, 7, size=22)

    top = 134 + pitch
    b.rect(860, top, 300, tall, PANEL, PURPLE, 4, 16)
    b.lines(1010, top + tall / 2, ('Mach ×', t('vitesse du son', 'speed of sound')), 32, PURPLE, weight=700, gap=1.2)
    b.arrow(857, top + tall / 2, left + wide + 5, top + tall / 2, PURPLE, 10, size=28)


@diagram('ATPL_031_101')
def pro_031_101(b, t):
    """Forces and arms to one scale: the moments about the CG cancel and the wing carries weight plus tail load."""
    x, y, weight = 590, 420, 230
    forward, cg, aft, lift, neutral = (x + station for station in (LEMAC, -8, 38, 62, 108))
    tail = x + TAILPLANE
    download = weight * (lift - cg) / (tail - lift)
    jet(b, x, y)
    b.rect(forward, y - 14, aft - forward, 36, GREEN)
    for limit in (forward, aft):
        b.line(limit, y - 26, limit, y + 34, '#1d7a45', 6)
    b.arrow(lift, y + 40, lift, y + 40 - weight - download, CYAN, 13, size=36)
    b.arrow(cg, y + 4, cg, y + 4 + weight, AMBER, 13, size=36)
    b.arrow(tail, y - 4, tail, y - 4 + download, RED, 11, size=26)
    b.circle(cg, y + 4, 12, DARK, AMBER, 5)
    b.circle(neutral, y + 4, 8, PURPLE, DARK, 2)

    b.text(cg - 33, y + 4, 'CG', 26, DARK, weight=700)
    b.text(cg - 26, y + 190, t('poids', 'weight'), 36, AMBER, 'end', 700)
    b.text(lift + 28, 182, t('portance de l’aile', 'wing lift'), 36, CYAN, 'start', 700)
    b.lines(tail, y + 100, t(('force de', 'l’empennage'), ('tailplane', 'force')), 34, RED, weight=700)
    b.callout(420, 300, t('limite avant', 'forward limit'), (forward, y - 26), GREEN, 32, weight=700)
    b.callout(716, 570, t('limite arrière', 'aft limit'), (aft, y + 34), GREEN, 32, weight=700)
    b.callout(800, 310, t('foyer', 'neutral point'), (neutral, y + 4), PURPLE, 32, weight=700)


@diagram('ATPL_031_102')
def pro_031_102(b, t):
    """Stack from the empty aeroplane to the ramp; each arrow climbs to the top of the mass it names."""
    left, wide, base = 60, 440, 690
    blocks = ((160, METAL, t('masse à vide de base', 'basic empty mass'), None),
              (56, PURPLE, t('équipage et service', 'crew and catering'), 'DOM'),
              (104, CYAN, t('charge marchande', 'traffic load'), 'ZFM'),
              (112, AMBER, t('carburant au décollage', 'take-off fuel'), 'TOM'),
              (38, ORANGE, t('carburant de roulage', 'taxi fuel'), t('parking', 'ramp')))
    top, x = base, 580
    for height, color, name, mass in blocks:
        top -= height
        b.rect(left, top, wide, height, color, DARK, 3)
        b.text(left + wide / 2, top + height / 2, name, 32, DARK, weight=700)
        if mass:
            b.line(left + wide + 6, top, x + 18, top, color, 3, '10 7')
            b.arrow(x, base, x, top, color, 9, size=28)
            b.text(x + 18, top + 42, mass, 40, color, 'start', 700)
            x += 140
    b.line(left, base, 1140, base, INK, 4)
    jet(b, left + wide / 2, 182, .26)


@diagram('ATPL_031_103')
def pro_031_103(b, t):
    """Each limit turned into a take-off mass: the lowest top is the ceiling, what stands above it cannot be used."""
    base, wide = 676, 260
    columns = ((70, 440, 0, (t('décollage', 'take-off'),), ()),
               (380, 285, 75, (t('atterrissage', 'landing'),), (t('+ étape', '+ trip fuel'),)),
               (690, 262, 148, (t('sans carburant', 'zero fuel'),), t(('+ carburant', 'au décollage'), ('+ take-off', 'fuel'))))
    lowest = min(limit + fuel for _, limit, fuel, _, _ in columns)
    ceiling = base - lowest
    for x, limit, fuel, name, addition in columns:
        b.rect(x, base - limit, wide, limit, BLUE, DARK, 3)
        if fuel:
            b.rect(x, base - limit - fuel, wide, fuel, AMBER, DARK, 3)
            b.lines(x + wide / 2, (ceiling + base - limit) / 2 + 2, addition, 32, DARK, weight=700, gap=1.15)
        if limit + fuel > lowest:
            b.rect(x - 2, base - limit - fuel - 2, wide + 4, limit + fuel - lowest + 2, '#0d1c31', opacity=.62)
            b.rect(x, base - limit - fuel, wide, limit + fuel - lowest, 'none', MUTED, 3)
        b.lines(x + wide / 2, base - 130, name, 34, DARK, weight=700)
    b.line(40, base, 980, base, INK, 5)
    b.line(40, ceiling, 975, ceiling, GREEN, 6, '18 11')
    b.lines(990, ceiling, t(('masse', 'autorisée'), ('allowed', 'mass')), 36, GREEN, 'start', 700)
    jet(b, 510, ceiling - 3 - 150 * .27, .27, gear=True)


@diagram('ATPL_031_104')
def pro_031_104(b, t):
    """The same point read twice: as an arm from the datum, and as a share of the mean chord."""
    x, y, datum = 620, 350, 70
    lead, trail, chord = x + LEMAC, x + TEMAC, y + 62
    cg = lead + .25 * (trail - lead)
    jet(b, x, y)
    b.line(datum, 150, datum, 670, INK, 5)
    b.text(datum + 18, 262, t('référence', 'datum'), 34, INK, 'start', 700)
    b.arrow(datum + 3, 166, 260, 166, MUTED, 7, size=24)
    b.text(276, 166, t('arrière = positif', 'aft = positive'), 32, MUTED, 'start', 700)

    b.line(cg, y, cg, 640, AMBER, 4, '10 7')
    b.line(lead, chord, trail, chord, CYAN, 12, cap='butt')
    for end in (lead, trail):
        b.line(end, chord - 18, end, chord + 18, CYAN, 6)
    b.circle(cg, y, 13, AMBER, DARK, 4)
    b.text(cg - 22, y + 6, 'CG', 34, DARK, 'end', 700)
    b.arrow(datum + 3, 640, cg, 640, AMBER, 9, size=30)
    b.text((datum + cg) / 2, 604, t('bras', 'arm'), 38, AMBER, weight=700)
    b.callout(420, 505, t('LEMAC 0 %', 'LEMAC 0%'), (lead, chord + 18), CYAN, 32, weight=700)
    b.callout(870, 505, t('TEMAC 100 %', 'TEMAC 100%'), (trail, chord + 18), CYAN, 32, weight=700)
    b.callout(790, 580, t('corde moyenne', 'MAC'), (cg + .5 * (trail - cg), chord + 6), CYAN, 34, weight=700)


@diagram('ATPL_031_105')
def pro_031_105(b, t):
    """Reactions to scale with their distances to the CG: the nose support is far from it and carries little."""
    x, y, scale, datum = 650, 330, .85, 90
    ground = y + 150 * scale
    front, main, cg = (x + scale * station for station in (NOSE_WHEEL, MAIN_WHEEL, -10))
    share = (main - cg) / (main - front)
    b.poly([(34, 512), (34, 142), (1166, 142), (1166, 512)], PANEL, EDGE, 6, closed=False)
    b.line(34, 512, 1166, 512, INK, 5)
    jet(b, x, y, scale, gear=True)
    for support, half, force in ((front, 44, 290 * share), (main, 70, 290 * (1 - share))):
        b.rect(support - half, ground, 2 * half, 512 - ground - 3, METAL, DARK, 2, 5)
        b.text(support, ground + 26, 'kg', 30, DARK, weight=700)
        b.arrow(support, ground, support, ground - force, GREEN, 12, size=30)
    b.circle(cg, y + 6, 12, AMBER, DARK, 4)
    b.text(cg - 20, y + 8, 'CG', 32, DARK, 'end', 700)
    b.text((front + main - 26) / 2, ground + 4, t('appui avant', 'forward support'), 28, GREEN, weight=700)
    b.text(main + 86, ground + 4, t('appuis principaux × 2', 'main supports × 2'), 30, GREEN, 'start', 700)

    b.rect(430, 226, 130, 34, '#c9e88a', INK, 4, 17)
    b.circle(495, 243, 12, INK, DARK, 2)
    for mark in (478, 512):
        b.line(mark, 229, mark, 257, DARK, 3)
    b.text(495, 194, t('ligne de vol', 'level'), 30, INK, weight=700)

    b.line(datum, 230, datum, 690, INK, 5)
    b.text(datum - 30, 194, t('référence', 'datum'), 32, INK, 'start', 700)
    for support, level, name in ((front, 590, t('bras avant', 'forward arm')), (main, 672, t('bras principal', 'main arm'))):
        b.line(support, 518, support, level + 14, AMBER, 3, '8 7')
        b.arrow(datum + 3, level, support, level, AMBER, 8, size=28)
        b.text((datum + front) / 2, level - 32, name, 32, AMBER, weight=700)
