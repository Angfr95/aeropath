"""Radio aids and air data: VOR, DME, ILS, and the instruments fed by the pressure probes."""
import math

from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, EDGE, GREEN, GREY, GROUND, INK, MUTED, ORANGE, PANEL, PURPLE, polar

FACE, METAL = '#0b1016', '#8fa3b8'
AIR, PALE_BLUE = '#2f6fc4', '#8fc0ff'  # static air, and the text that names it


@diagram('ATPL_062_105')
def pro_062_105(b, t):
    """One position on radial 140 seen from above, then read on three cards that all have 320 at the top."""
    cx, cy, r = 320, 424, 226

    def at(bearing, radius, side=0):
        """Point on a bearing from the station, shifted sideways to the right of an outbound flight."""
        (x, y), (dx, dy) = polar(radius, bearing), polar(side, bearing + 90)
        return cx + x + dx, cy + y + dy

    for first, colour in ((50, '#1d5a4a'), (230, '#33415c')):
        b.poly([at(first + 5 * i, r) for i in range(37)], colour)
    b.circle(cx, cy, r, 'none', METAL, 4)
    for bearing in range(0, 360, 30):
        b.line(*at(bearing, r), *at(bearing, r - 16), INK, 4)
    for bearing, name in ((90, '090'), (180, '180'), (270, '270')):
        b.text(*at(bearing, r + 32 if bearing != 180 else r + 22), name, 24, MUTED)
    b.arrow(*at(0, r - 50), *at(0, r + 36), INK, 5, size=20)
    b.text(cx + 20, cy - r - 24, t('Nord magnétique', 'Magnetic north'), 28, INK, 'start', 600)
    b.line(*at(50, r + 26), *at(230, r + 26), INK, 4, '14 10')
    b.line(*at(140, 26), *at(140, r), CYAN, 9)
    b.arrow(*at(140, 112, 18), *at(140, 22, 18), AMBER, 8, size=26)
    b.poly([at(60 * i + 30, 24) for i in range(6)], '#2d62ad', INK, 3)
    b.aeroplane(*at(140, 160), .6, 320, INK)
    b.text(454, 452, t('Radial 140°', 'Radial 140°'), 30, CYAN, weight=700)
    b.text(274, 562, t('Route 320°', 'Course 320°'), 30, AMBER, weight=700)
    b.text(322, 612, t('Côté TO', 'TO side'), 30, GREEN, weight=700)
    b.text(236, 322, t('Côté FROM', 'FROM side'), 30, INK, weight=700)

    x, radius = 850, 90
    for y, name in ((224, 'OBI'), (415, 'HSI'), (606, 'RMI')):
        b.circle(x, y, radius, FACE, METAL, 5)
        for tick in range(0, 360, 30):
            (x1, y1), (x2, y2) = polar(radius - 3, tick), polar(radius - 12, tick)
            b.line(x + x1, y + y1, x + x2, y + y2, MUTED, 3)
        b.text(x, y - 66, '320', 24, AMBER, weight=700)
        b.text(x, y + 66, '140', 24, CYAN, weight=700)
        b.text(x - 112, y, name, 38, INK, 'end', 700)
    for dots in (-56, -38, -20, 20, 38, 56):
        b.circle(x + dots, 224, 4, INK)
    b.line(x, 180, x, 268, INK, 6)
    b.text(x + 40, 254, 'TO', 24, GREEN, weight=700)
    b.aeroplane(x, 419, .34, 0, GREY)
    b.arrow(x, 463, x, 365, AMBER, 7, size=22)
    b.poly([(x + 24, 383), (x + 14, 401), (x + 34, 401)], GREEN)
    for side in (-4, 4):
        b.line(x + side, 576, x + side, 650, INK, 4, cap='butt')
    b.poly([(x, 554), (x - 15, 580), (x + 15, 580)], INK)
    b.callout(970, 554, t('Pointe : QDM', 'Head: QDM'), (x + 14, 568), AMBER, 28, 'start')
    b.callout(970, 654, t('Queue : radial', 'Tail: radial'), (x + 8, 643), CYAN, 28, 'start')


@diagram('ATPL_062_106')
def pro_062_106(b, t):
    """A true 3-4-5 triangle: the DME reads the cyan side; overhead, that side is the height."""
    mile, base, station = 112, 634, 130
    x, high, above = station + 3 * mile, base - 4 * mile, 860
    b.line(684, 140, 684, 610, EDGE, 3)
    b.poly([(station, base), (x, base), (x, high)], PANEL)
    b.line(x, base, x, high, AMBER, 6)
    b.line(station, base, x, high, CYAN, 10)
    b.line(above, base, above, high, CYAN, 10)
    b.rect(30, base, 1140, 12, GROUND)
    b.line(station, base, x, base, INK, 6)
    b.poly([(x - 26, base), (x - 26, base - 26), (x, base - 26)], stroke=INK, closed=False)
    for foot, top in ((station, x), (above, above)):
        b.poly([(foot - 18, base), (foot + 18, base), (foot, base - 44)], INK, DARK, 2)
        b.side_aeroplane(top, high, .72, 0, INK, gear=False)
    along = lambda miles, away: (station + .6 * miles * mile + .8 * away, base - .8 * miles * mile + .6 * away)
    b.arrow(*along(3.3, -28), *along(1.7, -28), INK, 5)
    b.arrow(*along(1.7, 28), *along(3.3, 28), INK, 5)
    b.text(236, 400, t('Interrogation', 'Interrogation'), 28, INK, 'end')
    b.text(346, 470, t('Réponse', 'Reply'), 28, INK, 'start')
    b.text(210, 186, t('Distance oblique', 'Slant range'), 32, CYAN, weight=700)
    b.text(210, 232, t('5,0 NM', '5.0 NM'), 40, CYAN, weight=700)
    b.text(x + 22, 388, t('Hauteur', 'Height'), 32, AMBER, 'start', 700)
    b.text(x + 22, 434, t('4,0 NM', '4.0 NM'), 40, AMBER, 'start', 700)
    b.text(station + 1.5 * mile, base + 42, t('Distance sol : 3,0 NM', 'Ground distance: 3.0 NM'), 32, INK, weight=700)
    b.lines(above + 30, 352, t(('À la verticale :', 'le DME affiche', 'la hauteur'), ('Overhead:', 'the DME shows', 'the height')), 32, INK, 'start')
    b.text(above + 30, 456, t('4,0 NM', '4.0 NM'), 40, CYAN, 'start', 700)


@diagram('ATPL_062_107')
def pro_062_107(b, t):
    """Scene in perspective, distances squeezed: each transmitter at its place, the path where both guides cross."""
    eye, target, focal = (9, 5, -9), (-.6, 1.2, 9.5), 1450
    norm = lambda v: tuple(c / math.hypot(*v) for c in v)
    ahead = norm([q - p for p, q in zip(eye, target)])
    right = norm((ahead[2], 0, -ahead[0]))
    up = (ahead[1] * right[2] - ahead[2] * right[1], ahead[2] * right[0] - ahead[0] * right[2], ahead[0] * right[1] - ahead[1] * right[0])

    def see(x, y, z):
        """Canvas point of a place x to the right of the centre line, y above it, z along the landing direction."""
        view = [sum((p - e) * a for p, e, a in zip((x, y, z), eye, axis)) for axis in (right, up, ahead)]
        return 600 + focal * view[0] / view[2], 430 - focal * view[1] / view[2]

    start, threshold, stop, aim, loc, side = 1, 15, 25, 17.8, 27, -2.7
    climb = lambda z: .24 * (aim - z)
    shape = lambda points, *style, **more: b.poly([see(*p) for p in points], *style, **more)
    shape([(-5, 0, start), (4, 0, start), (4, 0, 29), (-5, 0, 29)], GROUND, opacity=.55)
    shape([(-1.3, 0, threshold), (1.3, 0, threshold), (1.3, 0, stop), (-1.3, 0, stop)], GREY, INK, 3)
    b.line(*see(side, 0, aim), *see(side, 2.4, aim), AMBER, 9)
    shape([(-2.6, climb(start), start), (2.6, climb(start), start), (1.3, 0, aim), (side, 0, aim)], AMBER, opacity=.3)
    shape([(0, 0, start), (0, 5, start), (0, 0, loc)], CYAN, opacity=.22)
    b.line(*see(0, 0, start), *see(0, 0, loc), INK, 3, '10 9')
    for z, name in ((4, t('OM : 3,9 NM', 'OM: 3.9 NM')), (9.6, t('MM : 1 050 m', 'MM: 1,050 m')), (13.2, 'IM')):
        shape([(0, 0, z), (0, climb(z) + .5, z - .45), (0, climb(z) + .5, z + .45)], PURPLE, opacity=.6)
        x, y = see(0, 0, z)
        b.circle(x, y, 8, PURPLE, INK, 2)
        b.text(x + 20, y + 26, name, 30, PURPLE, 'start', 700)
    (x1, y1), (x2, y2) = see(0, climb(2.2), 2.2), see(0, 0, aim)
    b.line(x1, y1, x2, y2, INK, 6)
    b.side_aeroplane(x1, y1, .62, -math.degrees(math.atan2(y2 - y1, x2 - x1)), INK, gear=False)
    for i in range(7):
        b.line(*see(-1.2 + .4 * i, 0, loc), *see(-1.2 + .4 * i, .8, loc), CYAN, 5)
    b.text(990, 284, t('LOC : direction, VHF', 'LOC: lateral, VHF'), 30, CYAN, weight=700)
    b.callout(740, 196, t('GP : pente, UHF', 'GP: vertical, UHF'), see(side, 2.4, aim), AMBER, 30, weight=700)
    b.text(532, 420, t('Pente 3°', 'Glide path 3°'), 28, INK, weight=700)
    b.callout(1000, 512, t('Seuil', 'Threshold'), see(1.3, 0, threshold), INK, 30)
    b.text(1160, 676, t('Pente et distances non à l’échelle', 'Slope and distances not to scale'), 24, MUTED, 'end')


@diagram('ATPL_062_108')
def pro_062_108(b, t):
    """Coverage to scale: 25 NM within 10 degrees of the centre line, 17 NM out to 35 degrees."""
    x, y, mile, threshold = 150, 412, 28, 1.8

    def spot(degrees, miles, start=0):
        """Point at a distance and an angle from an antenna standing on the centre line."""
        return x + (start + miles * math.cos(math.radians(degrees))) * mile, y - miles * math.sin(math.radians(degrees)) * mile

    sector = lambda first, last, miles, start=0: [spot(0, 0, start)] + [spot(first + (last - first) * i / 20, miles, start) for i in range(21)]
    for side in (-1, 1):
        b.poly(sector(10 * side, 35 * side, 17), '#1f4a66', '#5fa9bd', 3)
    b.poly(sector(-10, 10, 25), '#2a8a9e', CYAN, 4)
    b.poly(sector(-8, 8, 10, threshold - .16), ORANGE, DARK, 2)
    b.line(x, y, *spot(0, 26.5), INK, 3, '16 10')
    for miles in (5, 10, 15, 20, 25):
        b.curve([spot(-10 + i, miles) for i in range(21)], INK, 2.5)
        edge = spot(-10, miles)
        b.text(edge[0] + 4, edge[1] + 22, miles, 24, INK, weight=700)
    b.rect(x + .16 * mile, y - 5, (threshold - .16) * mile, 10, GREY, INK, 2)
    b.rect(x - 5, y - 20, 9, 40, CYAN, DARK, 2)
    b.callout(118, 520, t('Antenne LOC', 'LOC antenna'), (x - 2, y + 20), CYAN)
    b.text(spot(0, 25)[0] + 20, y - 52, t('±10° : 25 NM', '±10°: 25 NM'), 34, CYAN, 'start', 700)
    b.text(616, 226, t('±35° : 17 NM', '±35°: 17 NM'), 34, '#9fd8e6', 'start', 700)
    b.callout(484, 548, t('GP ±8° : 10 NM', 'GP ±8°: 10 NM'), spot(-5, 7, threshold - .16), ORANGE, 28, weight=700)
    b.text(spot(0, 27)[0], y, t('Axe', 'Centre line'), 28, INK, 'start', 600)
    b.text(820, 640, t('Hors couverture', 'Outside coverage'), 30, MUTED, weight=600)


@diagram('ATPL_022_103')
def pro_022_103(b, t):
    """Three probes, one computer, many users; each probe keeps its colour up to the computer."""
    b.path('M596 204C430 196 262 214 164 318C120 366 82 392 78 420C82 462 150 520 262 542C380 562 480 562 596 562', PANEL, METAL, 5)
    b.path('M206 302L262 252Q300 238 336 236L330 302Z', '#2b4a6b', METAL, 3)
    for points, colour in (([(420, 196), (420, 262), (626, 262)], GREEN), ([(300, 392), (626, 392)], BLUE), ([(250, 592), (250, 512), (626, 512)], AMBER)):
        b.poly(points, stroke=colour, width=11, closed=False)
    b.rect(368, 152, 84, 26, METAL, INK, 3, 8)
    b.rect(364, 159, 34, 12, GREEN)
    b.rect(412, 178, 16, 22, METAL, INK, 2)
    b.circle(300, 392, 20, METAL, INK, 3)
    b.circle(300, 392, 8, BLUE, DARK, 2)
    b.path('M176 578H262Q276 578 276 592Q276 606 262 606H176Z', METAL, INK, 3)
    b.rect(172, 586, 82, 12, AMBER)
    for dy in (-16, 0, 16):
        b.arrow(84, 592 + dy, 156, 592 + dy, INK, 4, size=15)
    b.text(530, 232, 'TAT', 32, GREEN, weight=700)
    b.text(336, 358, t('Pression statique', 'Static pressure'), 30, PALE_BLUE, 'start', 700)
    b.text(336, 478, t('Pression totale', 'Total pressure'), 30, AMBER, 'start', 700)
    b.rect(626, 200, 256, 374, '#1d3a5c', INK, 5, 16)
    b.lines(754, 387, t(('Centrale', 'aérodynamique', '(ADC)'), ('Air-data', 'computer', '(ADC)')), 29, INK, weight=700)
    b.arrow(754, 644, 754, 580, INK, 8, size=26)
    b.text(754, 672, t('Incidence, volets, train', 'Angle of attack, flaps, gear'), 28, INK)
    b.card(934, 194, 236, 178, t('Écrans', 'Displays'), t('vitesse, altitude, Mach', 'speed, altitude, Mach'))
    b.card(934, 400, 236, 190, t('Systèmes', 'Systems'), t('pilote automatique, transpondeur', 'autopilot, transponder'))
    for y in (284, 487):
        b.arrow(888, y, 932, y, CYAN, 8, size=26)


@diagram('ATPL_022_104')
def pro_022_104(b, t):
    """One static line: around sealed capsules in the altimeter, inside and around the capsule of the VSI."""
    altimeter, vsi, leak, y, r, line = 370, 800, 884, 364, 170, 616

    def capsule(x, middle, half, tall, fill):
        """Two corrugated discs joined at the rim."""
        top = [(-half, 0), (-.86 * half, -tall * .7), (-.6 * half, -tall), (-.35 * half, -tall * .7), (0, -tall), (.35 * half, -tall * .7), (.6 * half, -tall), (.86 * half, -tall * .7), (half, 0)]
        b.poly([(x + dx, middle + dy) for dx, dy in top + [(-dx, -dy) for dx, dy in top[1:-1]]], fill, INK, 4)

    b.line(66, line, leak, line, AIR, 20)
    for x, name in ((altimeter, t('Altimètre', 'Altimeter')), (vsi, t('Variomètre', 'VSI'))):
        b.circle(x, y, r, AIR, INK, 6)
        b.text(x, 162, name, 36, INK, weight=700)
    b.line(altimeter, line, altimeter, y + r - 6, AIR, 20, cap='butt')
    for middle in (416, 450, 484):
        capsule(altimeter, middle, 86, 17, FACE)
    b.line(vsi, line, vsi, y + r + 3, AIR, 20, cap='butt')
    for side in (-13, 13):
        b.line(vsi + side, y + r, vsi + side, 460, INK, 4, cap='butt')
    capsule(vsi, 440, 100, 32, AIR)
    b.rect(vsi - 11, 452, 22, 90, AIR)
    b.line(leak, line, leak, 502, AIR, 20, cap='butt')
    for side in (-1, 1):
        b.poly([(leak + side * 15, 530), (leak + side * 3, 550), (leak + side * 3, 562), (leak + side * 15, 582)], AMBER)
    for x, top, rest, step in ((altimeter, 399, 0, 30), (vsi, 408, -90, 13)):
        b.line(x, top, x, 326, METAL, 5)
        for tick in range(rest - 3 * step, rest + 3 * step + 1, step):
            (x1, y1), (x2, y2) = polar(110, tick), polar(94, tick)
            b.line(x + x1, 326 + y1, x + x2, 326 + y2, INK, 4)
        dx, dy = polar(86, rest)
        b.line(x, 326, x + dx, 326 + dy, '#ffffff', 8)
        b.circle(x, 326, 11, METAL, INK, 3)
    b.rect(48, line - 56, 24, 112, METAL, INK, 3)
    b.rect(46, line - 9, 28, 18, DARK)
    b.text(96, line + 48, t('Prise statique', 'Static port'), 30, PALE_BLUE, 'start', 700)
    b.text(108, 410, t('Capsules', 'Sealed'), 30, INK, weight=700)
    b.callout(108, 450, t('étanches', 'capsules'), (altimeter - 80, 450), INK, 30, weight=700)
    b.text(vsi - 26, 574, t('Pression directe', 'Direct pressure'), 30, PALE_BLUE, 'end', 700)
    b.text(leak + 30, 556, t('Fuite calibrée', 'Calibrated leak'), 30, AMBER, 'start', 700)


@diagram('ATPL_022_105')
def pro_022_105(b, t):
    """Total pressure inside the capsule, static pressure around it: the difference moves the needle."""
    x, y, r, pivot = 860, 418, 232, 396
    b.circle(x, y, r, AIR, INK, 7)
    b.line(100, 580, x - 155, 580, AIR, 20, cap='butt')
    b.poly([(320, 256), (580, 256), (580, 516), (x - 90, 516)], stroke=AMBER, width=20, closed=False)
    pleats = [(-110 + 22 * i, -54 if i % 2 else -40) for i in range(11)]
    b.poly([(x + dx, 516 + dy) for dx, dy in pleats + [(-dx, -dy) for dx, dy in pleats]], AMBER, INK, 4)
    b.rect(x - 122, 506, 30, 20, AMBER)
    b.text(x, 516, t('Capsule', 'Capsule'), 30, DARK, weight=700)
    b.line(x, 474, x, pivot, METAL, 7)
    turn = lambda knots: -90 + .9 * knots
    for knots in range(0, 201, 20):
        (x1, y1), (x2, y2) = polar(146, turn(knots)), polar(126, turn(knots))
        b.line(x + x1, pivot + y1, x + x2, pivot + y2, INK, 5)
    dx, dy = polar(122, turn(120))
    b.line(x, pivot, x + dx, pivot + dy, '#ffffff', 9)
    b.circle(x, pivot, 13, METAL, INK, 3)
    dx, dy = polar(174, turn(120))
    b.text(x + dx, pivot + dy, '120 kt', 28, INK, weight=700)
    b.path('M96 228H300Q328 228 328 256Q328 284 300 284H96Z', METAL, INK, 4)
    b.rect(92, 244, 240, 24, AMBER)
    b.rect(204, 268, 12, 18, AMBER)
    for dy in (-18, 0, 18):
        b.arrow(30, 256 + dy, 86, 256 + dy, INK, 4, size=15)
    b.text(212, 192, t('Tube de Pitot', 'Pitot tube'), 30, INK, weight=700)
    b.callout(210, 346, t('Drain', 'Drain hole'), (210, 292), INK, 28)
    b.rect(76, 500, 26, 160, METAL, INK, 3)
    b.rect(74, 570, 30, 20, AIR)
    b.text(120, 640, t('Prise statique', 'Static port'), 30, INK, 'start', 700)
    b.text(462, 218, t('Pression totale Pt', 'Total pressure Pt'), 30, AMBER, weight=700)
    b.text(124, 542, t('Pression statique Ps', 'Static pressure Ps'), 30, PALE_BLUE, 'start', 700)
    b.callout(1040, 676, t('Boîtier étanche', 'Airtight case'), (x + 116, y + 201), INK, 30, weight=700)
