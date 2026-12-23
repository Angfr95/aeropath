"""Mass and balance, performance and flight planning: every length is drawn from its number."""
from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, GREEN, GREY, INK, MUTED, ORANGE, PANEL, PURPLE, RED


@diagram('PPL_MB_003')
def ppl_mb_003(b, t):
    """Each mass is the previous one plus one item; the last step goes down."""
    y = lambda kg: 640 - (kg - 600) * 1.36
    b.line(108, y(600), 108, y(950), MUTED, 4)
    for kg in range(600, 951, 50):
        b.line(98, y(kg), 108, y(kg), MUTED, 3)
        if kg % 100 == 0:
            b.text(90, y(kg), str(kg), 26, MUTED, 'end')
    b.text(60, y(950) - 6, 'kg', 26, MUTED)
    steps = ((620, 'BEM', 'à vide', 'empty', CYAN), (695, 'DOM', 'avec le pilote', 'with pilot', CYAN), (855, 'ZFM', 'sans carburant', 'zero fuel', CYAN),
             (920, 'TOM', 'décollage', 'take-off', AMBER), (880, 'LM', 'atterrissage', 'landing', AMBER))
    width = 212
    for i, (kg, short, french, english, colour) in enumerate(steps):
        x = 124 + i * width
        b.rect(x, y(kg), width - 8, 676 - y(kg), PANEL)
        b.rect(x, y(kg) - 5, width - 8, 10, colour)
        b.text(x + width / 2 - 4, y(kg) + 34, f'{short} {kg}', 34, colour, weight=700)
        b.text(x + width / 2 - 4, y(kg) + 70, t(french, english), 27, INK)
    for i, (words, amount) in enumerate(((t(('+ pilote',), ('+ pilot',)), '75 kg'), (t(('+ passagers', 'et bagages'), ('+ passengers', 'and baggage')), '160 kg'), (t(('+ carburant',), ('+ fuel',)), '65 kg'))):
        low, high, x = steps[i][0], steps[i + 1][0], 124 + (i + 1) * width - 26
        b.arrow(x, y(low) - 8, x, y(high) + 4, GREEN, 8, size=24)
        b.lines(x - 14, y(low) - 26 - 17 * len(words), words + (amount,), 27, GREEN, 'end', 700, 1.22)
    x = 124 + 4 * width + 24
    b.arrow(x, y(920), x, y(880) - 7, RED, 8, size=24)
    b.lines(x + 20, y(920) - 6, t(('− carburant', 'brûlé 40 kg'), ('− fuel burnt', '40 kg')), 27, RED, 'start', 700, 1.22)


def declared_distances(b, t, displaced, runway, stopway, clearway):
    """Four bars under one runway, each with its own start and end; every length in metres."""
    left, metre, mid = 60, 1040 / (runway + clearway), 250
    x = lambda metres: left + metres * metre
    metres_of = lambda value: f'{value:,}'.replace(',', t(' ', ',')) + ' m'
    ends = runway, runway + stopway, runway + clearway
    b.arrow(60, 156, 340, 156, INK, 7, size=28)
    b.text(360, 156, t('sens d’utilisation', 'direction of use'), 30, INK, 'start', 600)
    b.rect(x(runway), mid - 52, clearway * metre, 104, '#14332c')
    b.path(f'M{x(runway):.1f} {mid - 52}H{x(ends[2]):.1f}V{mid + 52}H{x(runway):.1f}Z', stroke=GREEN, width=4, dash='12 8')
    b.rect(x(0), mid - 32, runway * metre, 64, '#3c4a5c', INK, 2)
    b.rect(x(runway), mid - 32, stopway * metre, 64, b.hatch(AMBER, 5, 15), AMBER, 3)
    b.rect(x(displaced) - 4, mid - 32, 9, 64, INK)
    for i in range(2):
        start = 14 + i * (displaced * metre - 20) / 2
        b.arrow(left + start, mid, left + start + 34, mid, INK, 5, size=22)
    b.text(x(displaced) + 18, mid - 58, t('seuil décalé', 'displaced threshold'), 28, INK, 'start', 600)
    b.text(x(ends[1]), mid + 82, t('prolongement d’arrêt ', 'stopway ') + metres_of(stopway), 27, AMBER, 'end', 700)
    b.text(x(ends[2]), mid - 78, t('prolongement dégagé ', 'clearway ') + metres_of(clearway), 27, GREEN, 'end', 700)
    for i, (name, start, end, colour, use) in enumerate((('TORA', 0, ends[0], CYAN, t('roulement au décollage', 'take-off run')), ('ASDA', 0, ends[1], AMBER, t('accélération-arrêt', 'accelerate-stop')),
                                                         ('TODA', 0, ends[2], GREEN, t('décollage jusqu’à 50 ft', 'take-off to 50 ft')), ('LDA', displaced, ends[0], PURPLE, t('atterrissage', 'landing')))):
        y = 400 + i * 78
        b.rect(x(start), y - 28, (end - start) * metre, 56, colour, radius=5)
        b.text(x(start) + 16, y, f'{name} {metres_of(end - start)}', 34, DARK, 'start', 700)
        b.text(x(end) - 16, y, use, 28, DARK, 'end', 600)
    for metres in (0, displaced) + ends:
        b.line(x(metres), mid + 36, x(metres), 664, MUTED, 2, '4 8')


@diagram('PPL_PERF_003')
def ppl_perf_003(b, t):
    """The declared distances of a light-aircraft runway."""
    declared_distances(b, t, 100, 800, 50, 120)


@diagram('PPL_AIRLAW_014')
def ppl_airlaw_014(b, t):
    """The same reading on a longer runway, as published by the aerodrome."""
    declared_distances(b, t, 150, 1100, 60, 200)


@diagram('PPL_PERF_004')
def ppl_perf_004(b, t):
    """Three arrows of the same duration and different lengths."""
    left, mile = 200, 1.9
    b.line(left, 612, left + 450 * mile, 612, MUTED, 4)
    for miles in range(0, 451, 50):
        b.line(left + miles * mile, 600, left + miles * mile, 612, MUTED, 3)
        if miles % 100 == 0:
            b.text(left + miles * mile, 640, f'{miles} NM' if miles else '0', 28, MUTED)
    b.aeroplane(112, 352, .9, 90, INK)
    b.text(112, 452, t('départ', 'departure'), 30, INK, weight=600)
    for i, (french, english, speed, colour) in enumerate((('vent de face 20 kt', 'headwind 20 kt', 80, RED), ('sans vent', 'no wind', 100, CYAN), ('vent arrière 20 kt', 'tailwind 20 kt', 120, GREEN))):
        y, reach = 208 + i * 144, 3.5 * speed
        b.poly([(left, y - 26), (left + reach * mile - 46, y - 26), (left + reach * mile - 46, y - 46), (left + reach * mile, y), (left + reach * mile - 46, y + 46), (left + reach * mile - 46, y + 26), (left, y + 26)], colour)
        b.text(left + 18, y, t(f'Vs {speed} kt × 3 h 30', f'GS {speed} kt × 3 h 30'), 32, DARK, 'start', 700)
        b.text(left + 6, y - 52, t(french, english), 30, colour, 'start', 700)
        b.text(left + reach * mile + 16, y, f'{reach:.0f} NM', 40, INK, 'start', 700)
    b.text(600, 684, t('le vent change la distance, pas l’autonomie', 'wind changes the range, not the endurance'), 32, AMBER, weight=700)


@diagram('PPL_FP_001')
def ppl_fp_001(b, t):
    """The tank seen as a stack: what may be burnt, and the red slice that must still be there on landing."""
    left, width, litre, bottom = 330, 190, 5.65, 690
    slices = ((4, GREY, 'inutilisable', 'unusable', ''), (12, RED, 'réserve finale', 'final reserve', '30 min'), (8, ORANGE, 'dégagement', 'alternate', '20 min'),
              (3.6, AMBER, 'imprévus', 'contingency', ''), (36, BLUE, 'étape', 'trip', '1 h 30'), (3, '#9cc6ff', 'roulage', 'taxi', ''), (23.4, '#9be3b6', 'supplémentaire', 'extra', ''))
    y, label = bottom, bottom + 8
    for litres, colour, french, english, time in slices:
        height = litres * litre
        b.rect(left, y - height, width, height, colour, '#0b1626', 2)
        if french == 'inutilisable':
            b.rect(left, y - height, width, height, b.hatch('#2a3440', 5, 14), '#0b1626', 2)
        middle = y - height / 2
        label = min(middle, label - 40)
        b.poly([(left + width + 4, middle), (left + width + 40, label), (left + width + 58, label)], stroke=colour, width=3, closed=False)
        amount = f'{litres:g} L'.replace('.', t(',', '.'))
        b.text(left + width + 70, label, f'{t(french, english)} : {amount}'.replace(' :', t(' :', ':')) + (f' = {time}' if time else ''), 32, colour if colour != GREY else MUTED, 'start', 700)
        y -= height
    b.text(left + width / 2, y - 26, '90 L', 40, INK, weight=700)
    top, low = y, bottom - 4 * litre
    b.path(f'M{left - 14} {top}Q{left - 40} {top} {left - 40} {top + 30}V{(top + low) / 2 - 26}Q{left - 40} {(top + low) / 2} {left - 62} {(top + low) / 2}Q{left - 40} {(top + low) / 2} {left - 40} {(top + low) / 2 + 26}V{low - 30}Q{left - 40} {low} {left - 14} {low}', stroke=INK, width=5)
    b.lines(left - 76, (top + low) / 2, t(('utilisable', '86 L'), ('usable', '86 L')), 38, INK, 'end', 700)
    limit = low - 12 * litre
    b.arrow(120, limit, left - 4, limit, RED, 8, size=30)
    b.lines(30, limit + 48, t(('à l’atterrissage :', 'jamais dessous'), ('at landing:', 'never below')), 28, RED, 'start', 700)


@diagram('PPL_FP_002')
def ppl_fp_002(b, t):
    """Six moments of one flight plan, and the uncertainty phase that follows a forgotten closure."""
    x, top, gap = 300, 164, 82
    rows = (('−24 h', 'dépôt au plus tôt', 'earliest filing', MUTED), ('1240', 'dépôt au plus tard (vol intérieur)', 'latest filing (domestic flight)', CYAN), ('1310', 'EOBT : départ du parking', 'EOBT: leaving the stand', CYAN),
            ('1322', 'décollage, annoncé par radio', 'take-off, reported by radio', INK), ('1512', 'arrivée prévue', 'expected arrival', INK), (t('au sol', 'landed'), 'le pilote clôt le plan de vol', 'the pilot closes the flight plan', GREEN),
            ('1542', 'sans nouvelles : incertitude (INCERFA)', 'no news: uncertainty (INCERFA)', RED))
    b.line(x, top, x, top + 5 * gap, MUTED, 7)
    b.line(x, top + 5 * gap, x, top + 6 * gap, RED, 7, '12 12')
    for i, (time, french, english, colour) in enumerate(rows):
        y = top + i * gap
        b.circle(x, y, 16, colour, '#0b1626', 4)
        b.text(x - 40, y, time, 38, colour, 'end', 700)
        b.text(x + 42, y, t(french, english), 34, INK if colour == MUTED else colour, 'start', 700 if i > 0 else 400)
    b.measure(940, top + 3 * gap, 940, top + 4 * gap, '', AMBER)
    b.text(964, top + 3.5 * gap, 'EET 0150', 36, AMBER, 'start', 700)
    for i in (3, 4):
        b.line(860, top + i * gap, 950, top + i * gap, AMBER, 3, '5 7')
    b.text(1160, top + gap + 40, t('avec frontière : 1 h avant', 'crossing a border: 1 h before'), 27, MUTED, 'end')
    b.measure(96, top + 4 * gap, 96, top + 6 * gap, '', RED)
    b.text(60, top + 5 * gap, '30 min', 28, RED, weight=700, turn=-90)


@diagram('PPL_FP_003')
def ppl_fp_003(b, t):
    """The equal-time point moves into the wind; the point of no return depends on the endurance."""
    left, mile, y = 90, 6.8, 430
    x = lambda miles: left + miles * mile
    b.line(x(0), y, x(150), y, INK, 7)
    for miles in range(0, 151, 30):
        b.line(x(miles), y - 12, x(miles), y + 12, INK, 4)
        b.text(x(miles), y + 42, str(miles), 27, MUTED)
    for miles, name, place, side in ((0, 'A', t('départ', 'departure'), 'start'), (150, 'B', t('destination', 'destination'), 'end')):
        b.circle(x(miles), y, 24, INK)
        b.text(x(miles), y, name, 32, DARK, weight=700)
        b.text(x(miles) + (-30 if miles == 0 else 30), y - 56, place, 29, INK, side)
    b.arrow(1100, 166, 860, 166, AMBER, 13, size=42)
    b.text(840, 166, t('vent 20 kt', 'wind 20 kt'), 34, AMBER, 'end', 700)
    b.line(x(75), y - 34, x(75), y + 18, MUTED, 6)
    b.text(x(75), y + 78, t('milieu', 'halfway'), 28, MUTED, weight=700)
    pet, pnr = x(90), x(144)
    for reach, colour, words in ((x(3.5), CYAN, t(('45 min', '90 NM à 120 kt'), ('45 min', '90 NM at 120 kt'))), (x(146), CYAN, t(('45 min', '60 NM à 80 kt'), ('45 min', '60 NM at 80 kt')))):
        side = 1 if reach > pet else -1
        b.arrow(pet + side * 28, 330, reach, 330, colour, 8, size=30)
        b.lines((pet + reach) / 2 + side * 6, 268, words, 32, colour, weight=700)
    b.line(pet, 330, pet, y - 26, CYAN, 4)
    b.circle(pet, y, 25, CYAN, DARK, 3)
    b.circle(pnr, y, 25, RED, DARK, 3)
    b.text(pet, y + 84, 'PET', 38, CYAN, weight=700)
    b.text(pet, y + 122, t('même temps', 'equal time'), 28, CYAN)
    b.text(pnr - 18, y + 84, 'PNR 144', 38, RED, weight=700)
    b.rect(x(0), 590, 144 * mile, 40, GREEN, radius=6)
    b.line(pnr, y + 106, pnr, 630, RED, 4)
    b.text(x(72), 610, t('retour possible, réserve finale intacte', 'return possible, final reserve intact'), 30, DARK, weight=700)
    b.text(x(72), 668, t('aller 1 h 48 + retour 1 h 12 = 3 h', 'out 1 h 48 + back 1 h 12 = 3 h'), 32, INK, weight=600)


@diagram('PPL_AC_006')
def ppl_ac_006(b, t):
    """Each factor lengthens the bar until it no longer fits the runway."""
    left, metre = 70, 1.32
    x = lambda metres: left + metres * metre
    b.rect(x(700), 136, 1170 - x(700), 420, RED, opacity=.14)
    for i, (metres, french, english, colour) in enumerate(((460, 'manuel de vol', 'flight manual', CYAN), (552, 'herbe sèche : × 1,2', 'dry grass: × 1.2', AMBER), (734, 'marge : × 1,33', 'margin: × 1.33', ORANGE))):
        y = 196 + i * 132
        b.text(x(0) + 6, y - 24, t(french, english), 34, colour, 'start', 700)
        b.rect(x(0), y, min(metres, 700) * metre, 62, colour, radius=5)
        b.text(x(0) + 20, y + 32, f'{metres} m', 38, DARK, 'start', 700)
    b.rect(x(700), 460, 34 * metre, 62, RED)
    b.text(x(734) + 12, 492, '+ 34 m', 34, RED, 'start', 700)
    b.line(x(0), 150, x(0), 580, INK, 5)
    b.line(x(700), 176, x(700), 580, INK, 5, '14 10')
    b.text(x(700) + 6, 154, 'TODA 700 m', 34, INK, weight=700)
    for metres in range(0, 801, 100):
        b.line(x(metres), 574, x(metres), 584, MUTED, 3)
        if metres % 200 == 0:
            b.text(x(metres), 608, f'{metres} m' if metres else '0', 26, MUTED)
    b.text(600, 666, t('Changer le plan avant de partir', 'Change the plan before leaving'), 40, INK, weight=700)


@diagram('PPL_FP_004')
def ppl_fp_004(b, t):
    """Each field of the notice answers one question."""
    b.rect(30, 138, 560, 548, '#f8f5ea', INK, 2, 12)
    rows = (('Q)  …QMRLC…', '#1668b8', '#8fc0ff', t('piste fermée', 'runway closed')), ('A)  XXAB', '#7a3fb0', PURPLE, t('aérodrome', 'aerodrome')),
            ('B)  2704120800', '#0b7d62', GREEN, t('début : 12 avril 2027, 0800 UTC', 'from 12 April 2027, 0800 UTC')), ('C)  2704231200 EST', '#b0341f', RED, t('fin estimée : 23 avril, 1200 UTC', 'estimated end: 23 April, 1200 UTC')),
            ('D)  MON-FRI 0800-1200', '#8a5a00', AMBER, t('lundi à vendredi, 0800 à 1200 UTC', 'Mon to Fri, 0800 to 1200 UTC')), ('E)  RWY 09/27 CLOSED', '#16202b', INK, t('texte clair', 'plain text')))
    for i, (code, ink, colour, meaning) in enumerate(rows):
        y = 184 + i * 76 + (74 if i > 2 else 0)
        b.text(56, y, code, 38, ink, 'start', 700)
        b.line(596, y, 652, y, colour, 5)
        b.text(668, y, meaning, 31, colour, 'start', 700)
    for px, digits, name in ((150, '27', t('an', 'year')), (244, '04', t('mois', 'month')), (338, '12', t('jour', 'day')), (470, '0800', t('heure UTC', 'UTC time'))):
        b.text(px, 378, digits, 34, '#0b7d62', weight=700)
        b.text(px, 412, name, 25, '#0b7d62')
    b.line(112, 362, 530, 362, '#0b7d62', 3)


@diagram('PPL_MB_001')
def ppl_mb_001(b, t):
    """A graduated beam in balance: every arm is drawn to scale from the datum."""
    zero, metre, beam = 150, 440, 420
    x = lambda arm: zero + arm * metre
    b.line(zero, 180, zero, beam - 12, CYAN, 5, '14 10')
    b.text(zero + 16, 196, t('référence', 'datum'), 34, CYAN, 'start', 700)
    b.rect(zero, beam - 9, 2.3 * metre, 18, '#c3cedb', radius=6)
    for arm in (0, 1, 2):
        b.line(x(arm), beam + 9, x(arm), beam + 34, INK, 4)
        b.text(x(arm), beam + 58, f'{arm} m', 32, INK, weight=700)
    for arm, w, h, mass, color in ((1, 230, 170, '600 kg', BLUE), (2, 124, 78, '100 kg', AMBER)):
        b.rect(x(arm) - w / 2, beam - 9 - h, w, h, color, DARK, 3, 12)
        b.text(x(arm), beam - 9 - h / 2, mass, 52 if w > 200 else 34, INK if color == BLUE else DARK, weight=700)
    centre = x(1.143)
    b.poly([(centre, beam + 10), (centre - 34, beam + 86), (centre + 34, beam + 86)], GREEN)
    b.text(centre + 48, beam + 104, t('centre de gravité : 1,143 m', 'centre of gravity: 1.143 m'), 34, GREEN, 'start', 700)
    b.text(600, 612, t('moments : 600 × 1 + 100 × 2 = 800 kg·m', 'moments: 600 × 1 + 100 × 2 = 800 kg·m'), 36, INK, weight=600)
    b.text(600, 666, '800 ÷ 700 = ' + t('1,143 m', '1.143 m'), 40, GREEN, weight=700)


@diagram('PPL_MB_002')
def ppl_mb_002(b, t):
    """Mass against arm: the limits are named on their own side, the two states of the flight are joined."""
    x, y = lambda arm: 200 + (arm - 1) * 4300, lambda mass: 604 - (mass - 700) * 2.72
    number = lambda value, digits: t(f'{value:.{digits}f}'.replace('.', ','), f'{value:.{digits}f}')
    b.poly([(x(1), y(700)), (x(1.05), y(850)), (x(1.2), y(850)), (x(1.2), y(700))], GREEN, GREEN, 6, opacity=.2)
    b.poly([(x(1), y(700)), (x(1.05), y(850)), (x(1.2), y(850)), (x(1.2), y(700))], stroke=GREEN, width=6)
    b.line(150, 172, 150, 624, MUTED, 4)
    b.line(130, 604, 1130, 604, MUTED, 4)
    for mass in (700, 850):
        b.line(140, y(mass), 160, y(mass), INK, 4)
        b.text(132, y(mass), str(mass), 30, INK, 'end', 700)
    b.text(42, 148, t('masse (kg)', 'mass (kg)'), 30, MUTED, 'start', 600)
    for arm in (1, 1.05, 1.2):
        b.line(x(arm), 594, x(arm), 614, INK, 4)
        b.text(x(arm), 640, number(arm, 2), 30, INK, weight=700)
    b.text(1160, 684, t('bras (m)', 'arm (m)'), 30, MUTED, 'end', 600)
    b.text(740, 168, t('masse maximale', 'maximum mass'), 30, GREEN, weight=700)
    b.text(258, 420, t('limite avant', 'forward limit'), 30, GREEN, weight=700, turn=-62)
    b.text(x(1.2) + 34, 400, t('limite arrière', 'aft limit'), 30, GREEN, weight=700, turn=-90)
    states = ((830, 910, AMBER, t('départ', 'departure')), (800, 865, CYAN, t('après consommation', 'after fuel burn')), (770, 820, PURPLE, t('sans carburant', 'no fuel left')))
    spots = [(x(moment / mass), y(mass)) for mass, moment, _, _ in states]
    for start, end in zip(spots, spots[1:]):
        b.arrow(start[0] - 6, start[1] + 10, end[0] + 9, end[1] - 14, INK, 5, size=18)
    for (px, py), (mass, moment, color, name) in zip(spots, states):
        b.circle(px, py, 13, color, DARK, 3)
        b.lines(px + 32, py + 14, (name, f'{mass} kg{t(" ;", ";")} {number(moment / mass, 3)} m'), 31, color, 'start', 700, gap=1.16)


@diagram('PPL_PERF_001')
def ppl_perf_001(b, t):
    """Two cells of the table, the value of the day between them, and the forbidden extension."""
    x, y = lambda degrees: 190 + (degrees - 10) * 62, lambda metres: 560 - (metres - 480) * 3.7
    b.rect(x(20), 150, 1150 - x(20), 440, RED, opacity=.12)
    b.lines((x(20) + 1150) / 2, 494, t(('hors', 'du tableau'), ('outside', 'the table')), 34, RED, weight=700)
    b.line(120, 590, 1150, 590, MUTED, 4)
    for degrees, metres, color in ((10, 480, INK), (15, 520, AMBER), (20, 560, INK)):
        b.line(x(degrees), y(metres) + 14, x(degrees), 590, color, 3, '8 8')
        b.text(x(degrees), 624, f'{degrees} °C', 34, color, weight=700)
    b.line(x(10), y(480), x(20), y(560), CYAN, 7)
    b.line(x(20), y(560), x(23.4), y(587.2), RED, 6, '16 12')
    middle = x(21.8), y(574.4)
    for side in (-1, 1):
        b.line(middle[0] - 26, middle[1] - side * 26, middle[0] + 26, middle[1] + side * 26, RED, 9)
    for degrees, metres, color in ((10, 480, CYAN), (15, 520, AMBER), (20, 560, CYAN)):
        b.circle(x(degrees), y(metres), 14, color, DARK, 3)
        b.text(x(degrees) - 24, y(metres) - 30, f'{metres} m', 42, color, 'end', 700)
    b.text(x(15) + 30, y(520) + 26, t('à mi-chemin', 'halfway'), 32, AMBER, 'start', 700)
    b.text(600, 676, t('480 + 80 ÷ 2 = 520 m', '480 + 80 ÷ 2 = 520 m'), 38, AMBER, weight=700)


@diagram('PPL_PERF_002')
def ppl_perf_002(b, t):
    """Same height after one minute; the ground covered decides whether the obstacle is cleared."""
    zero, mile, ground, top = 110, 470, 600, 236
    x = lambda miles: zero + miles * mile
    b.line(zero, top, x(2.1), top, MUTED, 4, '14 10')
    b.text(zero + 6, top - 30, t('+450 ft en 1 min', '+450 ft in 1 min'), 34, INK, 'start', 700)
    b.terrain([(30, ground), (x(.98), ground), (x(1.16), 356), (x(1.24), 356), (x(1.42), ground), (1170, ground)])
    b.line(zero, ground, x(2), top, ORANGE, 7, '20 10')
    b.line(zero, ground, x(1.5), top, GREEN, 7)
    for miles, color, speed, slope in ((1.5, GREEN, 90, 300), (2, ORANGE, 120, 225)):
        b.line(x(miles), top + 16, x(miles), ground, color, 3, '6 9')
        b.circle(x(miles), top, 12, color, DARK, 3)
        b.text(x(miles), top - 34, f'{speed} kt', 40, color, weight=700)
        b.text(x(miles), ground + 32, t(f'{miles:g} NM'.replace('.', ','), f'{miles:g} NM'), 34, color, weight=700)
        b.text(x(miles) - 14 if miles < 2 else x(miles) + 14, ground + 74, f'{slope} ft/NM', 34, color, weight=700)
    b.text(x(1.2), ground - 34, 'obstacle', 32, INK, weight=700)
