"""Radio: standard words, range, priorities, satellites, bearings, VOR and radar."""
import math
from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, GREEN, GROUND, INK, MUTED, ORANGE, PANEL, PURPLE, RED, polar


@diagram('PPL_COM_001')
def ppl_com_001(b, t):
    """Four blocks between the aeroplane and the tower, sent from top to bottom."""
    b.side_aeroplane(120, 196, .78, 0, INK, gear=False)
    for i, line in enumerate((t('ordre', 'order of'), t('d’émission', 'sending'))):
        b.text(118, 286 + i * 38, line, 32, MUTED)
    b.arrow(118, 362, 118, 686, MUTED, 9, size=34)
    b.tower(1084)
    blocks = ((CYAN, t('À qui ?', 'To whom?'), (t('Valmont Tour', 'Valmont Tower'),)),
              (BLUE, t('Qui ?', 'Who?'), ('F-GTLM',)),
              (GREEN, t('Où ?', 'Where?'), (t('PA-28, 4 NM ouest,', 'PA-28, 4 NM west,'), t('1 800 ft', '1,800 ft'))),
              (ORANGE, t('Quoi ?', 'What?'), (t('information C,', 'information C,'), t('pour atterrissage', 'for landing'))))
    for i, (colour, question, example) in enumerate(blocks):
        y = 142 + i * 138
        b.rect(228, y, 744, 124, PANEL, radius=14)
        b.rect(228, y, 254, 124, colour, radius=14)
        b.text(355, y + 62, question, 46, DARK, weight=700)
        for line, value in enumerate(example):
            b.text(514, y + 62 + (line - (len(example) - 1) / 2) * 48, value, 40, INK, 'start')


@diagram('PPL_COM_002')
def ppl_com_002(b, t):
    """Four steps going down, each taken only when the one above has failed; contact restored leads back up."""
    steps = ((CYAN, t('Vérifier', 'Check'), t(('fréquence, volume, alternat',), ('frequency, volume, push-to-talk',))),
             (BLUE, t('Rappeler', 'Call again'), t(('fréquence précédente,', 'puis une autre de la route'), ('previous frequency,', 'then another on the route'))),
             (PURPLE, t('Tous les moyens', 'All means'), t(('autre avion, téléphone',), ('other aircraft, phone',))),
             (ORANGE, t('Afficher 7600', 'Set 7600'), t(('rester en VMC, se poser au plus proche', 'aérodrome approprié, signaler l’arrivée'), ('stay in VMC, land at the nearest', 'suitable aerodrome, report arrival'))))
    height, back = 122, 968
    for i, (colour, name, lines) in enumerate(steps):
        x, y, width = 36 + 100 * i, 138 + 142 * i, 640 if i < 3 else 828
        b.rect(x, y, width, height, PANEL, radius=14)
        b.rect(x, y, 128, height, colour, radius=14)
        rows = [(name, 38, 700, colour)] + [(line, 29, 400, INK) for line in lines]
        for rise, (value, size, weight, ink) in zip((-39, 5, 40) if len(rows) == 3 else (-24, 24), rows):
            b.text(x + 152, y + height / 2 + rise, value, size, ink, 'start', weight)
        if i < 3:
            b.poly([(x + 44, y + height + 4), (x + 44, y + 142 + height / 2), (x + 66, y + 142 + height / 2)], stroke=INK, width=7, closed=False)
            b.arrow(x + 60, y + 142 + height / 2, x + 98, y + 142 + height / 2, INK, 7, size=26)
            b.line(x + width + 4, y + height / 2, back, y + height / 2, GREEN, 6)
    b.arrow(back, 138 + 284 + height / 2 + 3, back, 136, GREEN, 10, size=36)
    b.lines(back + 24, 330, t(('contact', 'retrouvé'), ('contact', 'restored')), 36, GREEN, 'start', 700)
    # Volume knob
    b.circle(100, 199, 26, DARK)
    b.line(100, 199, 114, 183, CYAN, 6)
    for angle in range(-130, 131, 52):
        (x1, y1), (x2, y2) = polar(34, angle), polar(43, angle)
        b.line(100 + x1, 199 + y1, 100 + x2, 199 + y2, DARK, 5)
    # Transmitting mast
    b.line(200, 384, 200, 330, DARK, 7)
    for reach in (18, 34):
        for side in (1, -1):
            b.curve([(200 + side * dx, 328 + dy) for dx, dy in (polar(reach, angle) for angle in range(30, 151, 20))], DARK, 6)
    # Another aeroplane and a telephone
    b.aeroplane(278, 484, .42, 0, DARK)
    b.rect(322, 454, 32, 60, DARK, radius=7)
    b.rect(327, 462, 22, 38, PURPLE, radius=2)
    # Transponder window
    b.rect(346, 596, 108, 58, DARK, radius=8)
    b.text(400, 625, '7600', 38, '#ffb27d', weight=700)


@diagram('PPL_COM_003')
def ppl_com_003(b, t):
    """Six intentions, six words, and the one pair that must not be mixed up."""
    b.tower(135)
    rows = (('Oui', 'Yes', 'AFFIRME', 'AFFIRM', GREEN), ('Non', 'No', 'NÉGATIF', 'NEGATIVE', RED),
            ('J’ai bien reçu', 'I received it', 'ROGER', 'ROGER', CYAN), ('Compris, je le ferai', 'Understood, I will do it', 'WILCO', 'WILCO', INK),
            ('Je ne peux pas', 'I cannot', 'IMPOSSIBLE', 'UNABLE', INK), ('Je vous rappelle', 'I will call you back', 'ATTENDEZ', 'STANDBY', INK))
    for i, (french, english, word, english_word, colour) in enumerate(rows):
        y = 176 + i * 94
        b.rect(246, y - 38, 800, 76, PANEL, radius=12)
        b.text(270, y, t(french, english), 31, INK, 'start')
        b.arrow(640, y, 704, y, MUTED, 5, size=20)
        b.text(728, y, t(word, english_word), 42, colour, 'start', 700)
    b.poly([(1056, 176), (1104, 176), (1104, 364), (1056, 364)], stroke=AMBER, width=5, closed=False)
    b.circle(1104, 270, 34, AMBER)
    b.text(1104, 268, '≠', 48, DARK, weight=700)


@diagram('PPL_COM_004')
def ppl_com_004(b, t):
    """The line of sight is straight and the ground curves away with the square of the distance."""
    station, level, step = 330, 330, 330
    ground = lambda x: level + 22 + 52 * ((x - station) / step) ** 2
    crest = [(30, ground(30)), (104, ground(104)), (150, 262), (178, 224), (212, 280), (250, ground(250) + 4)]
    b.terrain(crest + [(x, ground(x)) for x in range(270, 1181, 15)] + [(1180, ground(1180))])
    b.line(station, ground(station), station, level, INK, 6)
    b.circle(station, level, 8, AMBER)
    b.text(station, 398, 'Station', 30, INK, weight=700)
    b.line(station, level, station + 2 * step, level, CYAN, 6)
    for i, height, distance, scale in ((1, t('2 000 ft', '2,000 ft'), '55 NM', .55), (2, t('8 000 ft', '8,000 ft'), '110 NM', .55)):
        x = station + i * step
        b.side_aeroplane(x, level - 4, scale, 0, INK, gear=False)
        b.measure(x, level + 26, x, ground(x) - 3, '', AMBER)
        b.text(x + 18, (level + ground(x)) / 2 + 14, height, 32, AMBER, 'start', 700)
        b.measure(station, 284 - i * 60, x, 284 - i * 60, '', CYAN)
        b.tag((station + x) / 2, 284 - i * 60, distance, CYAN, 32)
    b.line(station, level, 104, 318, RED, 5, '12 9')
    b.side_aeroplane(84, 316, .42, 0, INK, gear=False)
    b.arrow(84, 284, 84, 206, GREEN, 9, size=30)
    b.text(84, 180, t('monter', 'climb'), 30, GREEN, weight=700)
    b.text(196, 158, t('masqué', 'masked'), 30, RED, 'start', 700)
    b.line(214, 180, 190, 214, RED, 3)
    b.text(560, 596, t('Portée (NM) = 1,23 × (√h1 + √h2)', 'Range (NM) = 1.23 × (√h1 + √h2)'), 44, INK, weight=700)
    b.text(560, 652, t('h1 et h2 : hauteurs de l’antenne et de l’avion, en ft', 'h1 and h2: heights of the antenna and the aircraft, in ft'), 26, INK)


@diagram('PPL_COM_005')
def ppl_com_005(b, t):
    """Six steps down, from distress to routine."""
    steps = ((RED, 'Détresse', 'Distress', 'MAYDAY', 'MAYDAY'), (ORANGE, 'Urgence', 'Urgency', 'PAN PAN, PAN PAN MEDICAL', 'PAN PAN, PAN PAN MEDICAL'),
             ('#4a8ff0', 'Radiogoniométrie', 'Direction finding', 'demande de QDM', 'request QDM'), ('#76aaf4', 'Sécurité des vols', 'Flight safety', 'clairance, orage proche', 'clearance, storm nearby'),
             ('#a1c4f8', 'Météorologie', 'Meteorology', 'METAR, TAF demandés', 'requested METAR, TAF'), ('#cfe0fb', 'Régularité des vols', 'Flight regularity', 'retard, entretien', 'delay, maintenance'))
    for i, (colour, french, english, example, english_example) in enumerate(steps):
        y, left = 134 + i * 94, 36 + i * 34
        b.rect(left, y, 1164 - left, 84, PANEL, radius=12)
        b.rect(left, y, 84, 84, colour, radius=12)
        b.text(left + 42, y + 42, str(i + 1), 44, DARK, weight=700)
        b.text(left + 106, y + 42, t(french, english), 34, colour, 'start', 700)
        b.text(1144, y + 42, t(example, english_example), 29, INK, 'end')


@diagram('PPL_NAV_005')
def ppl_nav_005(b, t):
    """Four one-way signals reach the aeroplane; the box lists what they solve."""
    b.path('M30 660Q400 560 770 660V700H30Z', GROUND)
    plane = (400, 556)
    for number, (x, y, turn) in enumerate(((432, 176, 0), (96, 400, -62), (706, 384, 58), (190, 226, -30)), 1):
        dx, dy = plane[0] - x, plane[1] - y
        length = math.hypot(dx, dy)
        ux, uy = dx / length, dy / length
        end = plane[0] - 74 * ux, plane[1] - 62 * uy
        b.line(x + 40 * ux, y + 40 * uy, end[0] - 20 * ux, end[1] - 20 * uy, CYAN, 4, '12 9')
        b.arrow(end[0] - 22 * ux, end[1] - 22 * uy, *end, CYAN, 4, size=22)
        with b.group(f'translate({x} {y}) rotate({turn})'):
            b.rect(-16, -20, 32, 40, '#dbe6f2', radius=4)
            for side in (-58, 22):
                b.rect(side, -13, 36, 26, BLUE, INK, 2)
        mx, my = x + dx * .46, y + dy * .46
        b.circle(mx, my, 26, '#0e1c31')
        b.text(mx, my, f'd{number}', 32, AMBER, weight=700)
    b.side_aeroplane(*plane, .8, 0, INK, gear=False)
    b.text(400, 674, t('distance = temps × 300 000 km/s', 'distance = time × 300,000 km/s'), 30, INK, weight=700)
    b.rect(800, 176, 360, 440, PANEL, '#35506f', 2, 16)
    b.text(980, 226, t('4 inconnues', '4 unknowns'), 40, AMBER, weight=700)
    for i, (french, english, colour) in enumerate((('latitude', 'latitude', INK), ('longitude', 'longitude', INK), ('altitude', 'altitude', INK), ('décalage', 'receiver', CYAN))):
        b.text(980, 304 + i * 68, t(french, english), 36, colour, weight=700)
    b.text(980, 552, t('de l’horloge', 'clock offset'), 36, CYAN, weight=700)


@diagram('PPL_NAV_013')
def ppl_nav_013(b, t):
    """Heading plus relative bearing gives the bearing to the beacon; the beacon sees the reverse."""
    x, y, beacon = 300, 500, 960
    b.line(x, y, beacon - 40, y, INK, 4, '14 9')
    b.arrow(x, y, x, 146, MUTED, 4, size=22)
    b.text(x - 20, 160, t('Nm', 'MN'), 28, MUTED, 'end', 700)
    nose = polar(385, 40)
    b.arrow(x, y, x + nose[0], y + nose[1], CYAN, 5, size=24)
    b.aeroplane(x, y, .8, 40, INK)
    for radius, start, end, colour in ((130, 2, 37, CYAN), (170, 43, 88, AMBER), (330, 2, 87, GREEN)):
        b.curve([(x + dx, y + dy) for dx, dy in (polar(radius, start + (end - start) * i / 12) for i in range(13))], colour, 8, 26)
    b.lines(x - 34, 330, t(('cap magnétique', '040°'), ('magnetic', 'heading 040°')), 32, CYAN, 'end', 700)
    b.line(x - 26, 340, x + 40, 374, CYAN, 3)
    b.lines(x + 212, 404, t(('gisement', '050°'), ('relative', 'bearing', '050°')), 30, AMBER, weight=700, gap=1.15)
    b.text(x + 290, 296, 'QDM 090°', 40, GREEN, 'start', 700)
    for ring in (12, 22, 32):
        b.circle(beacon, y, ring, stroke=PURPLE, width=4)
    b.circle(beacon, y, 6, PURPLE)
    b.text(beacon + 94, y - 60, 'NDB', 30, PURPLE, 'start', 700)
    b.line(beacon, y - 36, beacon, y - 130, MUTED, 4)
    b.curve([(beacon + dx, y + dy) for dx, dy in (polar(82, 4 + 260 * i / 24) for i in range(25))], PURPLE, 7, 26)
    b.text(beacon, y + 116, 'QDR 270°', 34, PURPLE, weight=700)
    sum_ = ((t('cap 040°', 'heading 040°'), CYAN), ('+', INK), (t('gisement 050°', 'rel. bearing 050°'), AMBER), ('=', INK), ('QDM 090°', GREEN))
    for px, (value, colour) in zip(t((250, 390, 560, 736, 880), (206, 372, 566, 762, 902)), sum_):
        b.text(px, 672, value, 38, colour, weight=700)


@diagram('PPL_NAV_014')
def ppl_nav_014(b, t):
    """The course selector, not the nose of the aeroplane, splits the sky into TO and FROM."""
    vor, panel = (330, 470), (30, 134, 740, 552)
    ahead, across = polar(1, 60), polar(1, 150)
    at = lambda along, side=0: (vor[0] + along * ahead[0] + side * across[0], vor[1] + along * ahead[1] + side * across[1])
    frame = b.clip(f'<rect x="{panel[0]}" y="{panel[1]}" width="{panel[2]}" height="{panel[3]}" rx="16"/>')
    with b.group(clip=frame):
        b.poly([at(0, -900), at(900, -900), at(900, 900), at(0, 900)], '#1f5a4c')
        b.poly([at(0, -900), at(-900, -900), at(-900, 900), at(0, 900)], '#4d3a22')
        b.line(*at(0, -900), *at(0, 900), MUTED, 3, '6 9')
        b.line(*at(-420), *at(470), INK, 4, '16 10')
    b.arrow(*at(440), *at(484), INK, 4, size=28)
    b.poly([(vor[0] + dx, vor[1] + dy) for dx, dy in (polar(24, a) for a in range(30, 390, 60))], '#0e1c31', CYAN, 5)
    b.text(vor[0] + 6, vor[1] + 52, 'VOR', 30, CYAN, weight=700)
    b.text(134, 420, t('côté TO', 'TO side'), 38, AMBER, weight=700)
    b.text(600, 620, t('côté FROM', 'FROM side'), 38, GREEN, weight=700)
    b.arrow(80, 214, 80, 158, MUTED, 4, size=20)
    b.text(80, 236, t('Nm', 'MN'), 26, MUTED, weight=700)
    for along, heading in ((130, 60), (262, 150), (394, 240)):
        px, py = at(along)
        b.aeroplane(px, py, .4, heading, INK)
        tx, ty = at(along, -62)
        b.text(tx, ty, f'{heading:03d}°', 32, INK, weight=700)
    b.figure('vor', {'obs': 60, 'dev': 0, 'flag': 'FROM'}, 976, 362, 360, 360, t)
    b.text(976, 600, t('radiale 060', 'radial 060'), 38, GREEN, weight=700)
    b.text(976, 650, t('quel que soit le cap', 'whatever the heading'), 32, INK, weight=600)


@diagram('PPL_NAV_015')
def ppl_nav_015(b, t):
    """Primary radar hears its own pulse; secondary radar gets a new message on another frequency."""
    for left, title, colour in ((30, t('Radar primaire', 'Primary radar'), CYAN), (610, t('Radar secondaire', 'Secondary radar'), AMBER)):
        b.rect(left, 134, 560, 558, PANEL, '#35506f', 2, 16)
        middle = left + 280
        b.text(middle, 172, title, 38, colour, weight=700)
        b.side_aeroplane(middle, 248, .9, 0, INK, gear=False)
        b.poly([(middle - 40, 586), (middle - 14, 540), (middle + 14, 540), (middle + 40, 586)], '#9db2c8')
        b.path(f'M{middle - 66} 502Q{middle} 556 {middle + 66} 502', stroke=INK, width=9)
        b.line(middle, 530, middle, 500, INK, 5)
    b.arrow(262, 486, 262, 296, CYAN, 14, size=42)
    b.arrow(362, 296, 362, 486, CYAN, 5, size=24)
    b.text(238, 392, t('impulsion', 'pulse'), 30, CYAN, 'end', 700)
    b.lines(384, 392, t(('écho,', 'même', 'fréquence'), ('echo,', 'same', 'frequency')), 30, CYAN, 'start', 700)
    b.rect(866, 250, 46, 26, RED, INK, 2, 4)
    b.text(986, 300, t('transpondeur', 'transponder'), 26, RED, 'start', 700)
    b.line(914, 268, 980, 294, RED, 3)
    b.arrow(842, 486, 842, 296, AMBER, 14, size=42)
    b.arrow(942, 296, 942, 486, GREEN, 14, size=42)
    b.lines(816, 392, t(('question', '1 030 MHz'), ('question', '1,030 MHz')), 32, AMBER, 'end', 700)
    b.lines(972, 392, t(('réponse', '1 090 MHz'), ('reply', '1,090 MHz')), 32, GREEN, 'start', 700)
    b.text(310, 622, t('distance + azimut', 'distance + bearing'), 32, INK, weight=700)
    b.text(890, 622, t('distance + azimut', 'distance + bearing'), 32, INK, weight=700)
    b.text(890, 664, t('+ code et altitude-pression', '+ code and pressure altitude'), 30, GREEN, weight=700)


@diagram('PPL_RAD_001')
def ppl_rad_001(b, t):
    """Four messages between the tower and the aeroplane: value, wrong readback, correction, right readback."""
    b.poly([(46, 334), (166, 334), (142, 402), (70, 402)], '#cfe3ff', DARK, 3)
    b.rect(82, 402, 48, 150, '#9cc4ff')
    b.text(106, 590, t('tour', 'tower'), 34, '#9cc4ff', weight=700)
    b.side_aeroplane(1084, 440, .8, 0, AMBER, gear=False)
    b.text(1084, 520, t('pilote', 'pilot'), 34, AMBER, weight=700)
    messages = ((176, 1, INK, 'QNH 1011'), (308, -1, RED, 'QNH 1001'),
                (440, 1, INK, t('négatif, je répète, QNH 1011', 'negative, I say again, QNH 1011')), (572, -1, GREEN, 'QNH 1011'))
    for number, (y, way, color, words) in enumerate(messages, 1):
        b.text(585, y, words, 44 if len(words) < 12 else 36, color, weight=700)
        first, last = (200, 970) if way > 0 else (970, 200)
        b.arrow(first, y + 46, last, y + 46, color, 7, size=28)
        b.circle(first + (-4 if way > 0 else 4), y + 46, 23, color)
        b.text(first + (-4 if way > 0 else 4), y + 46, number, 30, DARK, weight=700)
    b.text(585, 678, t('la valeur juste est répétée : boucle refermée', 'the right value is read back: loop closed'), 32, GREEN, weight=600)
