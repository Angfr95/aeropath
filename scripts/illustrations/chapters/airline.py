"""Airline licence: turbofan, cabin pressure, airspeeds, structural masses, equal-time point, longitude."""
import math

from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, GREEN, INK, MUTED, ORANGE, PANEL, PURPLE, RED


@diagram('ATPL_021_001')
def atpl_021_001(b, t):
    """Turbofan cut along its axis; the shaft is drawn as the arrow that brings the turbine's work forward."""
    axis = 384
    for side in (-1, 1):
        edge = lambda points: [(x, axis + side * y) for x, y in points]
        b.poly(edge([(104, 176), (150, 196), (820, 182), (838, 168), (150, 176)]), '#8fa3b8', INK, 3)
        b.poly(edge([(276, 100), (330, 118), (720, 112), (880, 112), (1024, 66), (1024, 56), (880, 96), (720, 98), (560, 70), (330, 104)]), '#5f7894', INK, 2)
        b.poly(edge([(560, 26), (560, 66), (712, 92), (712, 26)]), '#7a3b1e')
        b.poly(edge([(590, 46), (640, 34), (700, 58), (640, 74)]), ORANGE)
        b.poly(edge([(608, 47), (642, 41), (680, 57), (642, 64)]), AMBER)
        for x, tall in ((332, 100), (366, 94), (400, 87), (434, 80), (468, 74), (502, 68)):
            b.poly(edge([(x, 14), (x, tall), (x + 20, tall - 4), (x + 20, 14)]), CYAN, DARK, 2)
        for x, tall in ((744, 90), (782, 92), (820, 94)):
            b.poly(edge([(x, 14), (x, tall), (x + 24, tall), (x + 24, 14)]), RED, DARK, 2)
        b.poly(edge([(180, 14), (176, 170), (206, 170), (212, 14)]), BLUE, DARK, 3)
        b.arrow(240, axis + side * 144, 906, axis + side * 144, '#9cc4ff', 8, size=28)
    b.poly([(120, axis), (170, axis - 26), (212, axis - 26), (212, axis + 26), (170, axis + 26)], '#c9d8e8', DARK, 2)
    b.arrow(866, axis, 218, axis, GREEN, 18, size=46)
    b.arrow(1036, axis, 1164, axis, ORANGE, 14, size=40)
    b.text(926, axis - 144, t('flux secondaire', 'bypass flow'), 30, '#9cc4ff', 'start', 700)
    b.text(1010, axis + 104, t('gaz chauds', 'hot gases'), 30, ORANGE, weight=700)
    stages = ((190, BLUE, t('soufflante', 'fan'), t('pousse l’air', 'pushes air')), (424, CYAN, t('compresseur', 'compressor'), 'Pt ↑  Tt ↑'),
              (640, ORANGE, 'combustion', 'Tt ↑'), (806, RED, 'turbine', 'Pt ↓  Tt ↓'), (990, INK, t('tuyère', 'nozzle'), t('vitesse ↑', 'speed ↑')))
    for x, colour, name, effect in stages:
        b.text(x, 616, name, 32, colour, weight=700)
        b.text(x, 660, effect, 30, INK)


@diagram('ATPL_021_002')
def atpl_021_002(b, t):
    """A fuselage from the side: air in, air out, and the three numbers that describe the cabin."""
    left, right, top, base = 214, 986, 176, 414
    b.text(600, 146, t('dehors : 30 kPa, soit 30 000 ft', 'outside: 30 kPa, i.e. 30,000 ft'), 32, MUTED, weight=600)
    b.rect(left, top, right - left, base - top, '#2c6a94', INK, 10, 110)
    b.text(600, 262, t('cabine : 75 kPa', 'cabin: 75 kPa'), 48, INK, weight=700)
    b.text(600, 326, t('soit 8 000 ft', 'i.e. 8,000 ft'), 40, INK, weight=600)
    for x in (340, 860):
        b.arrow(x, top + 50, x, top - 40, GREEN, 9, size=28)
        b.arrow(x, base - 50, x, base + 40, GREEN, 9, size=28)
    b.arrow(36, 295, 306, 295, CYAN, 14, size=40)
    b.lines(120, 220, t(('air fourni', 'moteurs'), ('air supply', 'engines')), 30, CYAN, weight=700)
    b.arrow(894, 295, 1164, 295, ORANGE, 14, size=40)
    b.lines(1086, 220, t(('vanne de', 'décharge'), ('outflow', 'valve')), 30, ORANGE, weight=700)
    cards = ((INK, t('altitude cabine', 'cabin altitude'), t('8 000 ft', '8,000 ft'), t('pression de la cabine', 'pressure in the cabin')),
             (GREEN, t('différentiel Δp', 'differential Δp'), '75 − 30 = 45 kPa', t('effort sur la structure', 'load on the structure')),
             (AMBER, t('variomètre cabine', 'cabin VSI'), '+300 ft/min', t('la cabine « monte »', 'the cabin “climbs”')))
    for i, (colour, name, value, meaning) in enumerate(cards):
        x = 36 + i * 380
        b.rect(x, 482, 368, 206, PANEL, colour, 4, 16)
        b.text(x + 184, 522, name, 32, colour, weight=700)
        b.text(x + 184, 584, value, 42, INK, weight=700)
        b.text(x + 184, 644, meaning, 30, MUTED)


@diagram('ATPL_022_001')
def atpl_022_001(b, t):
    """Five speeds in true proportion, with the single correction between two neighbours."""
    base, scale, half = 606, 1.55, 62
    colours = (GREEN, '#5f7894', '#5f7894', CYAN, PURPLE)
    uses = t(('piloter', '', '', 'naviguer', 'chronométrer'), ('fly', '', '', 'navigate', 'time'))
    centres = [128 + 236 * i for i in range(5)]
    for x, name, use, speed, colour in zip(centres, ('IAS', 'CAS', 'EAS', 'TAS', 'GS'), uses, (178, 183, 182, 214, 189), colours):
        ink = INK if colour == '#5f7894' else DARK
        b.rect(x - half, base - speed * scale, 2 * half, speed * scale, colour, radius=8)
        b.text(x, base - speed * scale + 34, f'{speed} kt', 34, ink, weight=700)
        b.text(x, base - 40, name, 44, ink, weight=700)
        if use:
            b.text(x, base + 44, use, 32, colour, weight=700)
    b.line(40, base, 1160, base, MUTED, 4)
    steps = (('+5', t(('instrument', 'et position'), ('instrument', 'and position'))), ('−1', t(('compressi-', 'bilité'), ('compress-', 'ibility'))),
             (t('÷ 0,85', '÷ 0.85'), t(('densité', 'σ = 0,7225'), ('density', 'σ = 0.7225'))), ('−25', t(('vent', 'de face'), ('head-', 'wind'))))
    for x, (value, words) in zip(centres, steps):
        middle = x + 118
        b.lines(middle, 160, words, 29, INK, weight=600)
        b.text(middle, 222, value, 40, AMBER, weight=700)
        b.arrow(middle - 46, 254, middle + 46, 254, AMBER, 7, size=24)


@diagram('ATPL_031_001')
def atpl_031_001(b, t):
    """Three masses under their own limits; the axis is cut so that the smallest margin can be seen."""
    y = lambda kg: 640 - (kg - 35000) * .028
    thousands = lambda kg: t(f'{kg:,}'.replace(',', ' '), f'{kg:,}')
    b.line(36, 640, 1164, 640, MUTED, 4)
    columns = ((160, 'ZFM', 38000, 39000, 'MZFM', t('sans carburant', 'zero fuel'), CYAN),
               (575, 'TOM', 47800, 49000, 'MTOM', t('décollage', 'take-off'), AMBER),
               (990, 'LM', 41800, 42000, 'MLM', t('atterrissage', 'landing'), GREEN))
    for x, short, mass, limit, label, name, colour in columns:
        smallest = limit - mass == 200
        b.rect(x - 120, y(mass), 240, 640 - y(mass), PANEL)
        b.rect(x - 120, y(mass), 240, 9, colour)
        b.line(x - 134, y(limit), x + 134, y(limit), RED, 6, '14 9')
        b.text(x, y(limit) - 28, f'{label} {thousands(limit)}', 32, '#ff9aa6', weight=700)
        b.text(x, y(limit) - 74, t('marge ', 'margin ') + thousands(limit - mass) + ' kg', 34 if smallest else 30, INK if smallest else MUTED, weight=700)
        b.text(x, y(mass) + 42, f'{short} {thousands(mass)}', 34, colour, weight=700)
        b.text(x, 676, name, 32, colour, weight=700)
    for x, words in ((367, t(('carburant', '+ 9 800 kg'), ('fuel', '+ 9,800 kg'))), (782, t(('étape', '− 6 000 kg'), ('trip', '− 6,000 kg')))):
        b.lines(x, 340, words, 27, INK, weight=700)
        b.arrow(x - 50, 402, x + 50, 402, INK, 6, size=24)


@diagram('ATPL_033_001')
def atpl_033_001(b, t):
    """One route, 600 NM to scale: equal times above the line, there and back below it."""
    left, mile, line = 90, 1.7, 392
    x = lambda miles: left + miles * mile
    clock = lambda hours: t(f'{hours:g} h'.replace('.', ','), f'{hours:g} h')
    b.line(x(0), line, x(600), line, INK, 8)
    for miles, name in ((0, 'A'), (600, 'B')):
        b.circle(x(miles), line, 26, INK, DARK, 3)
        b.text(x(miles), line, name, 36, DARK, weight=700)
    b.arrow(780, 154, 560, 154, '#9cc4ff', 10, size=34)
    b.lines(980, 154, t(('120 kt vers B', '180 kt vers A'), ('120 kt to B', '180 kt to A')), 30, '#9cc4ff', weight=700, gap=1.2)
    b.text(500, 154, t('vent', 'wind'), 32, '#9cc4ff', weight=700)
    equal, back = 360, 288
    b.line(x(equal), line, x(equal), 262, GREEN, 6)
    b.arrow(x(equal) - 8, 300, x(0) + 6, 300, GREEN, 8, size=28)
    b.arrow(x(equal) + 8, 300, x(600) - 6, 300, GREEN, 8, size=28)
    b.text(x(180), 266, '360 ÷ 180 = ' + clock(2), 34, GREEN, weight=700)
    b.text(x(480), 266, '240 ÷ 120 = ' + clock(2), 34, GREEN, weight=700)
    b.circle(x(equal), line, 17, GREEN, DARK, 3)
    b.text(x(equal), 226, 'PET', 38, GREEN, weight=700)
    b.line(x(back), line, x(back), 560, AMBER, 6)
    b.arrow(x(0) + 6, 478, x(back) - 8, 478, AMBER, 8, size=28)
    b.arrow(x(back) - 8, 548, x(0) + 6, 548, AMBER, 8, size=28)
    b.text(x(150), 446, '288 ÷ 120 = ' + clock(2.4), 34, AMBER, weight=700)
    b.text(x(150), 516, '288 ÷ 180 = ' + clock(1.6), 34, AMBER, weight=700)
    b.circle(x(back), line, 17, AMBER, DARK, 3)
    b.text(x(back) + 24, 478, t('point de retour', 'point of safe return'), 38, AMBER, 'start', 700)
    b.text(x(back) + 24, 528, '288 NM', 36, AMBER, 'start', 700)
    b.text(x(150), 606, '2,4 + 1,6 = 4 h'.replace(',', t(',', '.')), 34, INK, weight=700)
    b.text(600, 668, t('PET : même temps. Point de retour : carburant pour revenir.', 'PET: same time. Point of safe return: fuel to come back.'), 32, INK, weight=600)


@diagram('ATPL_061_001')
def atpl_061_001(b, t):
    """The same 30° of longitude on the equator and at 60° north, then two routes on a Mercator chart."""
    cx, cy, r, tilt = 290, 424, 236, math.radians(18)

    def globe(lat, lon):
        lat, lon = math.radians(lat), math.radians(lon)
        return cx + r * math.cos(lat) * math.sin(lon), cy - r * (math.cos(tilt) * math.sin(lat) - math.sin(tilt) * math.cos(lat) * math.cos(lon))

    b.circle(cx, cy, r, '#17456b', INK, 4)
    for lon in range(-75, 76, 30):
        b.curve([globe(lat, lon) for lat in range(-60, 91, 10)], '#5f86a8', 2.5)
    for lat in (0, 30, 60):
        b.curve([globe(lat, lon) for lon in range(-90, 91, 10)], '#5f86a8', 2.5)
    for lat, colour, words in ((0, AMBER, '1° = 60 NM'), (60, CYAN, '1° = 30 NM')):
        b.curve([globe(lat, lon) for lon in range(-15, 16, 5)], colour, 12)
        px, py = globe(lat, 0)
        b.text(px, py + 42, words, 32, colour, weight=700, halo='#12304c')
    b.text(48, cy, '0°', 30, INK, 'end', 700)
    b.text(142, 224, '60°', 30, INK, 'end', 700)
    b.text(cx, 158, t('à 60° N, cos φ = 0,5', 'at 60° N, cos φ = 0.5'), 32, INK, weight=700)
    stretch = lambda lat: math.log(math.tan(math.radians(45 + lat / 2)))
    mercator = lambda lat, lon: (870 + math.radians(lon) * 330, 748 - stretch(lat) * 330)
    b.text(870, 158, 'Mercator', 34, INK, weight=700)
    for lon in range(-40, 41, 20):
        b.line(*mercator(14, lon), *mercator(68, lon), MUTED, 2.5)
    for lat in (14, 32, 50, 68):
        b.line(*mercator(lat, -40), *mercator(lat, 40), MUTED, 2.5)
    great = [(math.degrees(math.atan(math.tan(math.radians(50)) / math.cos(math.radians(40)) * math.cos(math.radians(lon)))), lon) for lon in range(-40, 41, 5)]
    b.line(*mercator(50, -40), *mercator(50, 40), BLUE, 8)
    b.curve([mercator(*p) for p in great], ORANGE, 8)
    for name, lon in (('A', -40), ('B', 40)):
        px, py = mercator(50, lon)
        b.circle(px, py, 11, INK)
        b.text(px + (-32 if lon < 0 else 32), py, name, 36, INK, weight=700)
    b.lines(870, 300, t(('orthodromie :', 'la plus courte'), ('great circle:', 'the shortest')), 31, ORANGE, weight=700, gap=1.15, halo='#0c182b')
    b.lines(870, 482, t(('loxodromie :', 'route constante'), ('rhumb line:', 'constant track')), 31, '#8fc0ff', weight=700, gap=1.15, halo='#0c182b')
