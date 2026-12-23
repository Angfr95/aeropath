"""Radio waves and direction finding: anatomy of a wave, propagation paths, VDF, NDB and ADF."""
import math

from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, EDGE, GREEN, INK, MUTED, ORANGE, PANEL, PURPLE, polar

EARTH, NIGHT = '#2c4034', '#0c192d'  # NIGHT is the sheet colour in which the ground wave dies out


@diagram('ATPL_062_101')
def pro_062_101(b, t):
    """Two waves of equal length a quarter of a cycle apart; every length is measured on the curves."""
    start, zero, height, wave = 290, 372, 116, 232
    quarter, end, top = wave / 4, start + 3 * wave, zero - height
    b.line(72, zero, end + 12, zero, MUTED, 3)
    for shift, colour, width in ((quarter, ORANGE, 5), (0, CYAN, 8)):
        steps = range(int(end - start - shift) + 1)
        b.poly([(start + shift + s, zero - height * math.sin(math.tau * s / wave)) for s in steps], stroke=colour, width=width, closed=False)
    b.poly([(72, 300), (46, 600), (98, 600)], stroke=INK, width=5)
    for y in (400, 500):
        half = 26 * (y - 300) / 300
        b.line(72 - half, y, 72 + half, y, INK, 4)
    b.line(72, 300, 72, 232, INK, 8)
    b.side_aeroplane(1088, zero, .7, 0, INK, gear=False)

    b.line(start - 28, top, start + quarter, top, GREEN, 2.5, '7 7')
    b.arrow(start - 18, zero, start - 18, top, GREEN, 5)
    b.text(start - 32, 314, 'Amplitude', 30, GREEN, 'end', 700)
    b.text(start - 14, zero + 32, t('Ligne de zéro', 'Zero line'), 26, MUTED, 'end')

    first, third, rule = start + quarter, start + quarter + 2 * wave, 212
    for x, colour in ((first, CYAN), (first + wave, CYAN), (third, INK), (third + quarter, INK)):
        b.line(x, top - 8, x, rule - 12, colour, 2.5)
    b.measure(first, rule, first + wave, rule, t('Longueur d’onde λ', 'Wavelength λ'), CYAN, 30, 38)
    b.measure(third, rule, third + quarter, rule, t('Décalage de phase 90°', 'Phase shift 90°'), INK, 30, 38)

    left, scale = start + wave, 536
    for x in (left, left + wave):
        b.line(x, zero, x, scale, INK, 2.5, '7 7')
    b.line(left, scale, left + wave, scale, INK, 5)
    for i in range(5):
        b.line(left + i * quarter, scale - 10, left + i * quarter, scale + 10, INK, 4)
        b.text(left + i * quarter + 4, scale + 32, f'{90 * i}°', 23, INK)
    b.text(left + wave / 2, 624, t('Un cycle = 360°', 'One cycle = 360°'), 30, INK, weight=700)
    b.arrow(832, 536, 1160, 536, PURPLE, 8, size=28)
    b.lines(996, 604, t(('Vitesse :', '300 000 km/s'), ('Speed:', '300,000 km/s')), 32, PURPLE, weight=700)


@diagram('ATPL_062_102')
def pro_062_102(b, t):
    """Real straight lines over a curved Earth: the horizon is the point where a ray grazes the ground."""
    radius, middle, mast = 1400, 1960, 70

    def at(degrees, height):
        """Point at an angle along the Earth from the middle of the sheet, and a height above the ground."""
        dx, dy = polar(radius + height, degrees)
        return 600 + dx, middle + dy

    shell = lambda height, half: [at(half * (i / 20 - 1), height) for i in range(41)]
    edge = lambda height: math.degrees(math.asin(570 / (radius + height)))
    b.poly(shell(310, edge(310)) + shell(410, edge(410))[::-1], BLUE, opacity=.3)
    b.terrain(shell(0, edge(0)), EARTH)
    b.curve(shell(0, edge(0)), GREEN, 3)

    sender, receiver = at(-19, mast), at(19, mast)
    graze = -19 + math.degrees(math.acos(radius / (radius + mast)))
    horizon, tail = at(graze, 0), at(graze + 13, radius / math.cos(math.radians(13)) - radius)
    for i in range(50):
        fade = '#' + ''.join(f'{round(a + (z - a) * i / 50):02x}' for a, z in zip(bytes.fromhex(AMBER[1:]), bytes.fromhex(NIGHT[1:])))
        b.line(*at(-18.6 + .5 * i, 9), *at(-18 + .5 * i, 9), fade, 11, cap='butt')
    b.line(*sender, *tail, MUTED, 3, '4 10')
    inside, outside = at(-5.5, 310), at(5.5, 310)
    peak = inside[1] + (inside[1] - sender[1]) / (inside[0] - sender[0]) * (600 - inside[0])
    b.path(f'M{sender[0]:.1f} {sender[1]:.1f}L{inside[0]:.1f} {inside[1]:.1f}Q600 {peak:.1f} {outside[0]:.1f} {outside[1]:.1f}', stroke=PURPLE, width=8)
    b.arrow(*outside, *receiver, PURPLE, 8, size=28)
    b.line(*sender, *at(-12.1, 425), CYAN, 4, '3 11')
    b.arrow(*at(-12.1, 425), *at(-11.7, 448), CYAN, 4, size=22)
    plane = at(3, 130)
    b.arrow(*sender, plane[0] - 64, plane[1] + 16, CYAN, 8, size=28)
    b.side_aeroplane(*plane, .6, 0, INK, gear=False)
    for place in (-19, 19):
        b.poly([at(place, mast), at(place - .6, 0), at(place + .6, 0)], DARK, INK, 4)

    b.lines(600, 310, t(('Onde ionosphérique', 'LF, MF, HF'), ('Sky wave', 'LF, MF, HF')), 30, PURPLE, weight=700, gap=1.2)
    b.lines(842, 484, t(('Onde directe', 'VHF et au-dessus'), ('Space wave', 'VHF and above')), 28, CYAN, weight=700, gap=1.2)
    b.lines(330, 650, t(('Onde de sol', 'LF, MF, HF'), ('Ground wave', 'LF, MF, HF')), 28, AMBER, weight=700, gap=1.2)
    b.text(248, 138, t('La VHF traverse', 'VHF goes through'), 26, CYAN, 'start', 600)
    b.text(*at(13, 360), t('Ionosphère', 'Ionosphere'), 32, INK, weight=700, turn=13)
    b.callout(620, 636, t('Horizon', 'Horizon'), horizon, INK, 28)
    b.text(960, 676, t('Hauteurs non à l’échelle', 'Heights not to scale'), 24, MUTED)


@diagram('ATPL_062_103')
def pro_062_103(b, t):
    """The same picture twice: the green dial, which measures, moves from the ground station to the aircraft."""
    bearing, distance, dial = 50, 380, 80
    for left, heading, band in ((30, t('VDF : la station mesure', 'VDF: the station measures'), t('VHF, portée à vue', 'VHF, line of sight')),
                                (610, t('ADF : l’avion mesure', 'ADF: the aircraft measures'), t('LF-MF, 190 à 1 750 kHz', 'LF-MF, 190 to 1,750 kHz'))):
        ground = left == 30
        x, y = left + 165, 540
        far = x + polar(distance, bearing)[0], y + polar(distance, bearing)[1]

        def at(along, side):
            """Point on the line between the two, from the measuring device, shifted to the right of it."""
            (x1, y1), (x2, y2) = polar(along, bearing), polar(side, bearing + 90)
            return x + x1 + x2, y + y1 + y2

        b.rect(left, 138, 560, 562, PANEL, EDGE, 2, 16)
        b.text(left + 280, 176, heading, 34, GREEN, weight=700)
        b.text(left + 280, 668, band, 30, INK, weight=600)
        for ring in (50, 70, 90):
            b.circle(*far, ring, 'none', MUTED, 3.5, 1.3 - ring / 100)
        b.circle(x, y, dial, DARK, GREEN, 5)
        nose = 0 if ground else 340
        for tick in range(0, 360, 30):
            (x1, y1), (x2, y2) = polar(dial, nose + tick), polar(dial - 13, nose + tick)
            b.line(x + x1, y + y1, x + x2, y + y2, GREEN, 4)
        b.arrow(x, y - dial, x, y - dial - 66, INK, 4)
        b.lines(x - 14, 422, t(('Nord', 'magnétique'), ('Magnetic', 'north')), 24, INK, 'end')
        b.arrow(*at(0, 0), *at(dial - 4, 0), GREEN, 8, size=26)
        towards, away = (AMBER, -15), (CYAN, 15)
        for (colour, side), inbound in ((towards, ground), (away, not ground)):
            ends = at(98, side), at(278, side)
            b.arrow(*(ends[1] if inbound else ends[0]), *(ends[0] if inbound else ends[1]), colour, 8, size=28)
        if ground:
            b.aeroplane(*far, .5, 300, INK)
            b.circle(x, y, 13, INK, DARK, 3)
            b.text(*at(258, -48), t('QDM : vers la station', 'QDM: to the station'), 26, AMBER, 'end', 700)
            b.lines(at(140, 42)[0], at(140, 42)[1] + 10, t(('QDR : depuis', 'la station'), ('QDR: from', 'the station')), 26, CYAN, 'start', 700)
        else:
            b.aeroplane(x, y, .5, nose, INK)
            b.circle(*far, 22, PURPLE, INK, 3)
            b.text(far[0], far[1] + 118, 'NDB', 30, PURPLE, weight=700)
            b.text(*at(225, -38), 'QDM', 30, AMBER, 'end', 700)
            b.text(*at(188, 38), 'QDR', 30, CYAN, 'start', 700)


@diagram('ATPL_062_104')
def pro_062_104(b, t):
    """True angles: 30 degrees then 70 degrees make the 100 degrees of the outer arc."""
    x, y, heading, relative, inner, outer = 270, 540, 30, 70, 150, 350
    total = heading + relative

    def at(bearing, radius, side=0):
        """Point on a bearing from the aircraft, shifted to the right of that direction."""
        (x1, y1), (x2, y2) = polar(radius, bearing), polar(side, bearing + 90)
        return x + x1 + x2, y + y1 + y2

    sweep = lambda first, last, radius, steps=30: [at(first + (last - first) * i / steps, radius) for i in range(steps + 1)]
    for first, last, colour in ((0, heading, AMBER), (heading, total, PURPLE)):
        b.poly([(x, y)] + sweep(first, last, inner), colour, opacity=.28)
    b.line(x, y, *at(0, outer), INK, 4)
    b.arrow(*at(0, outer - 10), *at(0, outer + 40), INK, 4)
    b.arrow(x, y, *at(heading, 300), AMBER, 5, size=22)
    beacon = at(total, 640)
    b.line(x, y, *beacon, CYAN, 6)
    b.curve(sweep(2, heading - 1, inner, 3), AMBER, 8, 22)
    b.curve(sweep(heading + 2, total - 1, inner, 7), PURPLE, 8, 22)
    b.curve(sweep(1, total - .5, outer, 20), CYAN, 9, 28)
    b.aeroplane(x, y, .75, heading, INK)
    b.arrow(*at(total, 596, -26), *at(total, 400, -26), GREEN, 8, size=28)
    for ring in (34, 48):
        b.circle(*beacon, ring, 'none', MUTED, 3.5)
    b.circle(*beacon, 20, PURPLE, INK, 3)

    for place, value, colour in ((740, '030°', AMBER), (820, '+', INK), (900, '070°', PURPLE), (980, '=', INK), (1058, '100°', CYAN)):
        b.text(place, 220, value, 44, colour, weight=700)
    b.text(x + 22, 158, t('Nord magnétique', 'Magnetic north'), 28, INK, 'start', 600)
    b.callout(136, 340, t('Cap 030°', 'Heading 030°'), at(heading / 2, inner), AMBER, 32, weight=700)
    b.lines(x + 156, 448, t(('Gisement', '070°'), ('Relative', 'bearing', '070°')), 32, PURPLE, 'start', 700)
    b.text(at(60, outer)[0] + 24, at(60, outer)[1], 'QDM 100°', 44, CYAN, 'start', 700)
    b.text(*at(total, 498, -66), 'QDR 280°', 34, GREEN, weight=700)
    b.text(beacon[0] + 64, beacon[1], 'NDB', 34, INK, 'start', 700)
    b.text(x - 50, y + 84, t('Avion', 'Aircraft'), 28, INK, 'end', 600)
