"""Weather that hurts: fronts, storms, mountain waves, microbursts, freezing rain and the TEMSI chart."""
import math
from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, GREEN, GROUND, INK, MUTED, PANEL, PURPLE, RED

CLOUD, STORM = '#b9c6d6', '#8593a8'


@diagram('PPL_MET_007')
def ppl_met_007(b, t):
    """The warm sector is squeezed between a steep cold front and a very shallow warm front."""
    top, ground, cold, warm = 134, 452, 400, 700
    b.rect(30, top, 1140, ground - top, '#1d4f82')
    b.poly([(268, top), (300, 220), (346, 320), (cold, ground), (warm, ground), (1170, 226), (1170, top)], '#7d5230')
    b.curve([(268, top), (300, 220), (346, 320), (cold, ground)], BLUE, 8)
    b.line(warm, ground, 1170, 226, RED, 8)
    b.rect(30, ground, 1140, 10, GROUND)
    for x, y, scale in ((92, 340, .75), (168, 356, .85), (246, 344, .7)):
        b.cloud(x, y, scale, '#eef4fb')
    b.rain(150, 196, 382, ground, 18, 8, CYAN)
    b.path('M352 330Q330 270 356 226Q330 176 306 160Q400 136 486 164Q440 186 434 236Q456 290 438 340Q444 390 416 412H392Z', '#dfe7f1')
    b.text(396, 250, 'Cb', 30, DARK, weight=700)
    b.rect(498, 372, 176, 30, CLOUD, radius=12)
    b.text(586, 387, 'St', 28, DARK, weight=700)
    b.rain(512, 666, 408, ground, 24, 2, CYAN)
    b.poly([(724, 432), (892, 351), (892, 262), (742, 262), (712, 330)], STORM)
    b.text(812, 316, 'Ns', 30, INK, weight=700)
    b.rain(790, 900, 402, ground, 22, 6, CYAN)
    b.poly([(908, 342), (1010, 293), (1010, 252), (908, 252)], CLOUD, opacity=.8)
    b.text(954, 282, 'As', 28, DARK, weight=700)
    b.rect(1022, 214, 78, 20, INK, radius=8, opacity=.75)
    b.text(1062, 190, 'Cs', 28, INK, weight=700)
    for x in (1112, 1138):
        b.curve([(x, 206), (x + 10, 190), (x + 26, 186)], INK, 4)
    b.text(1138, 162, 'Ci', 28, INK, weight=700)
    b.text(144, 168, t('Traîne', 'Cold air behind'), t(32, 28), INK, weight=700)
    b.text(590, 190, t('Secteur chaud', 'Warm sector'), 32, AMBER, weight=700)
    b.arrow(820, 158, 960, 158, INK, 6, size=26)
    b.text(808, 158, t('Déplacement', 'Movement'), 26, INK, 'end')
    b.text(cold, 486, t('Front froid ≈ 1/50 à 1/80', 'Cold front ≈ 1/50 to 1/80'), 29, '#8fc0ff', weight=700)
    b.text(warm + 134, 486, t('Front chaud ≈ 1/150', 'Warm front ≈ 1/150'), 29, RED, weight=700)
    columns = (300, 610, 980)
    for y, label, values in ((548, t('Vent', 'Wind'), t(('NO', 'SO', 'S'), ('NW', 'SW', 'S'))),
                             (608, t('Température', 'Temperature'), t(('basse', 'haute', 'basse'), ('low', 'high', 'low'))),
                             (668, t('Pression', 'Pressure'), t(('monte', 'stable', 'baisse'), ('rises', 'steady', 'falls')))):
        b.rect(30, y - 26, 1140, 52, PANEL, radius=10)
        b.text(48, y, label, 28, MUTED, 'start', 700)
        for x, value in zip(columns, values):
            b.text(x, y, value, 32, INK, weight=700)
    for x, climb in zip(columns, (-14, 0, 14)):
        b.arrow(x + 66, 668 - climb, x + 116, 668 + climb, AMBER, 5, size=20)


@diagram('PPL_MET_008')
def ppl_met_008(b, t):
    """Updraughts only, then both, then downdraughts only."""
    ground, freezing = 566, 330
    b.rect(30, ground, 1140, 10, GROUND)
    # Building
    for x, y, r in ((108, 420, 48), (170, 432, 50), (238, 420, 48), (112, 352, 46), (232, 350, 46), (170, 300, 58), (170, 370, 62)):
        b.circle(x, y, r, '#dfe7f1')
    b.rect(76, 420, 194, 50, '#dfe7f1', radius=20)
    # Mature, with its anvil
    b.path('M470 470Q440 410 474 350Q446 280 470 220Q440 186 384 158Q580 126 776 158Q714 186 694 226Q722 290 690 350Q722 410 694 470Z', '#c3cedb')
    # Dissipating
    b.path('M890 440Q872 380 904 320Q884 270 812 214Q990 170 1168 214Q1110 262 1086 320Q1112 380 1090 440Z', STORM, opacity=.85)
    b.line(30, freezing, 1170, freezing, CYAN, 3, '12 9')
    b.text(320, freezing - 22, '0 °C', 28, CYAN, weight=700)
    for x in (112, 170, 228):
        b.arrow(x, 456, x, 292, RED, 11, size=34)
    for x in (506, 560):
        b.arrow(x, 456, x, 196, RED, 13, size=38)
    for x in (612, 660):
        b.arrow(x, 214, x, 462, BLUE, 13, size=38)
    b.rain(610, 690, 478, ground, 24, 6)
    for x, y in ((622, 500), (660, 520), (640, 546), (682, 496)):
        b.circle(x, y, 7, INK)
    b.poly([(520, 474), (496, 518), (516, 518), (500, 560), (544, 506), (522, 506), (540, 474)], AMBER)
    b.arrow(600, 548, 440, 548, BLUE, 8, size=28)
    b.arrow(706, 548, 806, 548, BLUE, 8, size=28)
    b.text(400, 516, t('rafales', 'gusts'), 28, '#8fc0ff', weight=700)
    for x in (938, 990, 1042):
        b.arrow(x, 252, x, 416, BLUE, 9, size=30)
    b.rain(920, 1070, 452, ground, 50, 4)
    for x, name, note, colour in ((170, 'Cumulus', t('tout monte', 'all rising'), RED), (582, t('Maturité', 'Mature'), t('danger maximal', 'greatest danger'), AMBER), (990, t('Dissipation', 'Dissipating'), t('rafales encore possibles', 'gusts still possible'), '#8fc0ff')):
        b.text(x, 606, name, 36, INK, weight=700)
        b.text(x, 646, note, 28, colour, weight=600)
    b.arrow(60, 688, 1140, 688, MUTED, 5, size=24)
    b.rect(480, 670, 204, 36, '#0c182b')
    b.text(582, 688, t('30 à 60 min', '30 to 60 min'), 28, INK, weight=700)


@diagram('PPL_MET_012')
def ppl_met_012(b, t):
    """The flow dives behind the ridge, then ripples; rotors roll below its crests."""
    crest, length, peak = 330, 330, 446

    def wave(x, level, size):
        along = max(x - crest, -length / 2)
        return level - size * math.exp(-(along / 620) ** 2) * math.cos(2 * math.pi * along / length)

    b.terrain([(30, 640), (170, 622), (250, 540), (crest, peak), (400, 552), (470, 624), (560, 640), (1170, 640)])
    b.line(30, 388, 1170, 388, PURPLE, 3, '14 9')
    b.text(1160, 362, t('couche stable', 'stable layer'), 28, PURPLE, 'end', 700)
    for level, size in ((240, 42), (310, 52)):
        xs = range(150, 1161, 20)
        b.curve([(x, wave(x, level, size)) for x in xs], CYAN, 5, 24)
    for x in (crest + length, crest + 2 * length):
        b.path(f'M{x - 128} 186Q{x} 100 {x + 128} 186Q{x} 218 {x - 128} 186Z', '#e6edf6')
    b.text(crest + length, 174, t('lenticulaire', 'lenticular'), 27, DARK, weight=700)
    for i, y in enumerate((560, 470, 340, 236)):
        b.arrow(34, y, 74 + i * 20, y, INK, 6, size=24)
    b.lines(34, 160, t(('vent croissant', 'avec l’altitude'), ('wind increasing', 'with height')), 27, INK, 'start', 600)
    b.arrow(404, 400, 470, 560, RED, 15, size=44)
    b.lines(500, 446, t(('Rabattant', '> 1 000 ft/min'), ('Downdraught', '> 1,000 ft/min')), 30, RED, 'start', 700)
    b.swirl(730, 566, 58, 2, 60, True, AMBER, 8, 28)
    b.lines(820, 556, t(('Rotor :', 'turbulence sévère'), ('Rotor:', 'severe turbulence')), 32, AMBER, 'start', 700)
    b.side_aeroplane(crest - 8, 330, .5, 0, INK, gear=False)
    b.measure(crest - 22, peak - 6, crest - 22, 346, '', GREEN)
    b.text(crest - 40, 420, t('1 000 à 2 000 ft', '1,000 to 2,000 ft'), 26, GREEN, 'end', 700)
    b.text(150, 670, t('au vent', 'windward'), 30, INK, weight=700)
    b.text(730, 670, t('sous le vent', 'lee side'), 30, INK, weight=700)


@diagram('PPL_MET_013')
def ppl_met_013(b, t):
    """Headwind, sinking air, then tailwind: the airspeed follows in the same order."""
    ground, middle = 556, 560
    path = lambda x: 250 + (x - 60) * .352
    b.rect(30, ground, 1140, 10, GROUND)
    b.rect(930, ground - 4, 240, 12, '#c3cedb')
    b.cloud(middle, 234, 1.75, STORM)
    b.poly([(middle - 62, 270), (middle + 62, 270), (middle + 70, ground - 40), (middle - 70, ground - 40)], BLUE, opacity=.35)
    for dx in (-34, 34):
        b.arrow(middle + dx, 286, middle + dx, 420, BLUE, 11, size=34)
    b.curve([(middle - 34, 436), (middle - 60, 516), (middle - 150, 536), (middle - 300, 536)], BLUE, 11, 36)
    b.curve([(middle + 34, 436), (middle + 60, 516), (middle + 130, 536), (middle + 200, 536)], BLUE, 11, 36)
    b.line(60, path(60), 930, path(930), GREEN, 4, '14 10')
    b.side_aeroplane(214, path(214) - 38, .62, -10)
    b.side_aeroplane(middle - 6, path(middle) + 6, .62, -16)
    b.side_aeroplane(806, path(806), .62, -20, RED)
    for x, y, digit, colour in ((302, 250, '1', INK), (middle + 88, path(middle) - 22, '2', INK), (806, path(806) - 56, '3', RED)):
        b.marker(x, y, digit, colour)
    b.lines(40, 168, t(('Vent de face :', 'Vi en hausse'), ('Headwind:', 'IAS rises')), 31, INK, 'start', 700)
    b.lines(668, 330, t(('Courant descendant :', 'jusqu’à 6 000 ft/min'), ('Downdraught:', 'up to 6,000 ft/min')), 31, '#8fc0ff', 'start', 700)
    b.lines(900, 440, t(('Vent arrière :', 'Vi en chute'), ('Tailwind:', 'IAS falls')), 31, RED, 'start', 700)
    b.measure(middle - 300, 588, middle + 200, 588, '', AMBER)
    b.tag(middle - 50, 588, t('moins de 4 km', 'less than 4 km'), AMBER, 26)
    b.line(60, 654, 1150, 654, MUTED, 2.5, '4 9')
    b.text(36, 654, t('Vi', 'IAS'), 28, CYAN, weight=700)
    b.curve([(76, 654), (130, 652), (214, 622), (300, 620), (420, 640), (middle, 660), (690, 686), (806, 698), (900, 696)], CYAN, 7, 26)


@diagram('PPL_MET_014')
def ppl_met_014(b, t):
    """Snow melts in the mild layer, then the drops cool below zero underneath."""
    y = lambda feet: 668 - feet * .041
    x = lambda celsius: 960 + celsius * 40
    for low, high, colour in ((8000, 13000, '#4d7fae'), (4000, 8000, '#9a5f2e'), (0, 4000, '#1c4a86')):
        b.rect(110, y(high), 1060, y(low) - y(high), colour, opacity=.75)
    b.rect(110, 668, 1060, 10, GROUND)
    for feet in (0, 4000, 8000):
        b.text(100, y(feet), t(f'{feet:,}'.replace(',', ' '), f'{feet:,}'), 26, MUTED, 'end')
    b.text(60, y(12000), 'ft', 26, MUTED)
    b.text(140, 178, t('Neige, sous 0 °C', 'Snow, below 0 °C'), 34, INK, 'start', 700)
    for i in range(12):
        px, py = 150 + i * 52, 230 + i % 3 * 34
        for angle in (0, 60, 120):
            dx, dy = 11 * math.cos(math.radians(angle)), 11 * math.sin(math.radians(angle))
            b.line(px - dx, py - dy, px + dx, py + dy, INK, 3)
    b.text(140, 382, t('Air doux, +3 °C : la neige fond', 'Mild air, +3 °C: snow melts'), 34, AMBER, 'start', 700)
    b.text(140, 536, t('Air froid, −3 °C : pluie surfondue', 'Cold air, −3 °C: supercooled rain'), 33, '#a9d0ff', 'start', 700)
    b.side_aeroplane(400, 614, .82, 0, INK)
    for px, py in ((487, 612), (330, 575), (388, 596), (300, 606), (428, 590)):
        b.circle(px, py, 8, '#a9e8ff')
    b.arrow(290, 612, 200, 612, GREEN, 11, size=34)
    b.text(170, 644, t('demi-tour', 'turn back'), 28, GREEN, 'start', 700)
    b.arrow(690, 612, 690, 442, GREEN, 11, size=34)
    b.text(714, 462, t('monter', 'climb'), 30, GREEN, 'start', 700)
    b.arrow(690, 622, 690, 664, RED, 9, size=26)
    b.text(664, 636, t('descendre', 'descend'), 28, RED, 'end', 700)
    b.line(670, 636, 670 - t(142, 114), 636, INK, 4)
    b.line(x(0), 136, x(0), 668, INK, 3, '10 8')
    b.text(x(0), 696, '0 °C', 28, INK, weight=700)
    b.curve([(x(c), y(f)) for c, f in ((-4, 12000), (-1, 8500), (0, 8000), (2.4, 6900), (3, 6000), (2.4, 5000), (0, 4000), (-2.4, 3000), (-3, 2000), (-2.7, 900), (-2, 0))], RED, 8)
    for feet in (8000, 4000):
        b.circle(x(0), y(feet), 12, AMBER, DARK, 3)


@diagram('PPL_MET_015')
def ppl_met_015(b, t):
    """The two numbers of the chart become the top and the base of a layer above the terrain."""
    y = lambda feet: 660 - feet * .0672
    centre, half_w, half_h = (230, 370), 160, 150
    rim = [(centre[0] + half_w * math.cos(a), centre[1] + half_h * math.sin(a)) for a in (2 * math.pi * i / 18 for i in range(19))]
    b.path(f'M{rim[0][0]:.1f} {rim[0][1]:.1f}' + ''.join(f'A29 29 0 0 1 {px:.1f} {py:.1f}' for px, py in rim[1:]), PANEL, INK, 5)
    b.text(centre[0], 296, 'OVC SC', 38, INK, weight=700)
    b.text(centre[0], 362, '070', 46, CYAN, weight=700)
    b.line(centre[0] - 52, 396, centre[0] + 52, 396, INK, 5)
    b.text(centre[0], 432, '025', 46, AMBER, weight=700)
    b.text(centre[0], 592, t('0 °C : 050', '0 °C: 050'), 40, PURPLE, weight=700)
    b.text(centre[0], 160, t('Carte TEMSI', 'TEMSI chart'), 30, MUTED, weight=600)
    b.text(860, 160, t('Coupe verticale', 'Vertical section'), 30, MUTED, weight=600)
    left, right = 600, 1150
    b.rect(left, y(7000), right - left, y(5000) - y(7000), '#4a8ff0', opacity=.75)
    b.rect(left, y(5000), right - left, y(2500) - y(5000), '#8a98ac')
    b.poly([(left, 672), (left, 640), (760, 628), (900, 566), (960, y(1800)), (1030, 580), (right, 636), (right, 672)], GROUND)
    b.line(left, 676, left, 176, MUTED, 4)
    for feet in (0, 2500, 5000, 7000):
        b.line(left - 8, y(feet), left, y(feet), MUTED, 4)
        b.text(left - 16, y(feet), t(f'{feet:,}'.replace(',', ' '), f'{feet:,}'), 26, MUTED, 'end')
    b.line(left, y(5000), right, y(5000), PURPLE, 6, '16 10')
    b.text(right - 12, y(5000) + 28, t('isotherme 0 °C', '0 °C isotherm'), 28, '#2b1f5c', 'end', 700)
    b.text(875, y(6000), t('givrage possible', 'icing possible'), 34, INK, weight=700)
    b.arrow(290, 358, left - 96, y(7000) + 8, CYAN, 4, size=20)
    b.arrow(290, 436, left - 96, y(2500) - 6, AMBER, 4, size=20)
    b.text(right - 12, y(7000) + 26, t('sommet', 'top'), 28, INK, 'end', 700)
    b.text(left + 18, y(2500) - 24, 'base', 28, DARK, 'start', 700)
    b.measure(960, y(1800), 960, y(2500), '', AMBER)
    b.text(982, y(2150), t('700 ft libres', '700 ft clear'), 28, AMBER, 'start', 700)
    b.text(960, 632, t('1 800 ft', '1,800 ft'), 28, INK, weight=700)
