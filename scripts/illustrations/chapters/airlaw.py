"""Rules of the air and documents: lights, interception, levels, publications, heights and joining."""
import math
from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, EDGE, GREEN, GREY, GROUND, INK, MUTED, ORANGE, PANEL, PURPLE, RED, polar


def eye(b, x, y, color, scale=1.):
    """An observer: an open eye about 64 × 40 at scale 1."""
    with b.group(f'translate({x:.1f} {y:.1f}) scale({scale})'):
        b.path('M-34 0Q0-32 34 0Q0 32-34 0Z', '#f6f9fc', DARK, 3)
        b.circle(0, 0, 12, color, DARK, 3)


@diagram('PPL_AIRLAW_015')
def ppl_airlaw_015(b, t):
    """The three light sectors in plan view, and what four observers conclude."""
    cx, cy, r = 600, 412, 196
    for start, stop, colour, words, middle in ((-110, 0, RED, '110°', -55), (0, 110, GREEN, '110°', 55), (110, 250, '#f1f5fa', '140°', 180)):
        rim = [(cx + polar(r, start + (stop - start) * i / 30)[0], cy + polar(r, start + (stop - start) * i / 30)[1]) for i in range(31)]
        b.poly([(cx, cy)] + rim, colour, DARK, 3, opacity=.5 if colour != '#f1f5fa' else .42)
        dx, dy = polar(r * .7, middle)
        b.text(cx + dx, cy + dy + (22 if middle == 180 else 0), words, 40, INK, weight=700, halo='#1a2536')
    b.aeroplane(cx, cy, 1.05, 0, '#dfe8f2')
    b.circle(cx - 89, cy + 26, 10, RED, INK, 3)
    b.circle(cx + 89, cy + 26, 10, GREEN, INK, 3)
    b.circle(cx, cy + 88, 10, '#ffffff', DARK, 3)
    eye(b, cx, 178, '#c98f2a')
    b.text(648, 160, t('rouge et vert :', 'red and green:'), 34, INK, 'start', 700)
    b.text(648, 202, t('il vient de face', 'head-on'), 32, MUTED, 'start')
    eye(b, cx - r - 46, cy, RED)
    b.lines(cx - r - 92, cy, t(('rouge seul :', 'il va vers', 'la gauche'), ('red alone:', 'going left')), 34, '#ff9aa6', 'end', 700)
    eye(b, cx + r + 46, cy, GREEN)
    b.lines(cx + r + 92, cy, t(('vert seul :', 'il va vers', 'la droite'), ('green alone:', 'going right')), 34, GREEN, 'start', 700)
    eye(b, cx, 648, '#8fa3b8')
    b.text(648, 636, t('blanc seul :', 'white alone:'), 34, INK, 'start', 700)
    b.text(648, 678, t('vu de l’arrière', 'seen from behind'), 32, MUTED, 'start')


FIGHTER = 'M0-96L7-60L12-22L60 34L60 48L14 40L12 58L34 80L34 90L6 84L0 78L-6 84L-34 90L-34 80L-12 58L-14 40L-60 48L-60 34L-12-22L-7-60Z'


@diagram('PPL_AIRLAW_016')
def ppl_airlaw_016(b, t):
    """Three scenes: what the interceptor does on the left, its meaning and the reply on the right."""
    rows = ((t('Suivez-moi', 'Follow me'), t(('balancer les ailes et suivre,', 'feux de navigation clignotants'), ('rock wings and follow,', 'navigation lights flashing'))),
            (t('Vous pouvez continuer', 'You may proceed'), t(('balancer les ailes',), ('rock wings',))),
            (t('Atterrissez ici', 'Land here'), t(('train sorti, phares fixes',), ('gear down, steady lights',))))
    for i, (meaning, reply) in enumerate(rows):
        top = 132 + 172 * i
        b.rect(30, top, 1140, 160, PANEL, EDGE, 2, 14)
        b.marker(66, top + 36, str(i + 1), CYAN, r=22)
        b.text(610, top + 50, meaning, 42, AMBER, 'start', 700)
        b.text(610, top + (102 if len(reply) > 1 else 112), t('réponse : ', 'reply: ') + reply[0], 32, INK, 'start')
        for line in reply[1:]:
            b.text(610, top + 142, line, 32, INK, 'start')
        if i < 2:
            y = top + 104
            b.aeroplane(150, y, .56, 90, INK)
            with b.group(f'translate(290 {y - 28}) rotate(90) scale(.6)'):
                b.path(FIGHTER, '#5d7590', '#c9d8e8', 4)
    y = 132 + 76
    for side in (-1, 1):
        b.curve([(252 + 7 * k, y + side * (50 + 9 * math.sin(math.pi * k / 4))) for k in range(5)], CYAN, 5, 15)
    b.curve([(362, y), (430, y - 3), (500, y - 18), (556, y - 50)], CYAN, 9, 30)
    y += 172
    b.curve([(362, y), (392, y), (414, y - 10), (424, y - 34), (424, y - 62)], CYAN, 9, 30)
    b.line(212, y + 28, 560, y + 28, MUTED, 4, '12 12')
    ground = 132 + 344 + 134
    b.rect(110, ground, 460, 14, '#7d8794')
    for x in range(130, 550, 56):
        b.rect(x, ground + 5, 30, 4, INK)
    b.poly([(368, ground - 62), (520, ground - 4), (420, ground - 4)], '#ffe9a8', opacity=.75)
    b.path(f'M178 {ground - 74}L236 {ground - 82}L286 {ground - 94}Q316 {ground - 104} 334 {ground - 88}L392 {ground - 70}L330 {ground - 62}L186 {ground - 62}Z', '#5d7590', '#c9d8e8', 3)
    b.path(f'M184 {ground - 74}L170 {ground - 116}L200 {ground - 114}L232 {ground - 80}Z', '#5d7590', '#c9d8e8', 3)
    for x in (246, 340):
        b.line(x, ground - 62, x, ground - 42, INK, 5)
        b.circle(x, ground - 38, 8, DARK, INK, 3)
    b.text(600, 672, t('Appeler sur 121,5 MHz, afficher 7700', 'Call on 121.5 MHz, squawk 7700'), 38, CYAN, weight=700)


@diagram('PPL_AIRLAW_017')
def ppl_airlaw_017(b, t):
    """Vertical section at QNH 998: FL 065 lies 1,095 ft above the transition altitude."""
    ta, tl = 470, 350
    b.rect(30, 132, 1140, tl - 132, PURPLE, opacity=.24)
    b.rect(30, tl, 1140, ta - tl, GREY, opacity=.5)
    b.rect(30, ta, 1140, 700 - ta, BLUE, opacity=.24)
    b.terrain([(30, 676), (150, 664), (270, 640), (390, 662), (520, 676), (660, 650), (780, 618), (880, 640), (1010, 668), (1170, 660)])
    b.line(30, ta, 1170, ta, INK, 5)
    b.line(30, tl, 1170, tl, INK, 5, '18 14')
    b.text(600, 212, t('niveaux de vol : 1 013,25 hPa', 'flight levels: 1,013.25 hPa'), 38, '#d3c8ff', weight=700)
    b.text(600, 316, t('niveau de transition FL 065 : varie', 'transition level FL 065: varies'), 32, INK, weight=600)
    b.text(600, 410, t('couche de transition', 'transition layer'), 38, INK, weight=700)
    b.text(600, 508, t('altitude de transition 5 000 ft : fixe', 'transition altitude 5,000 ft: fixed'), 32, INK, weight=600)
    b.text(600, 576, t('altitudes : QNH 998 hPa', 'altitudes: QNH 998 hPa'), 38, '#9cc4ff', weight=700)
    climb, descent = lambda y: 60 + (690 - y) * .42, lambda y: 960 + (y - 150) * .36
    b.arrow(climb(620), 620, climb(196), 196, GREEN, 6, size=24)
    b.side_aeroplane(climb(590), 590, .5, 40, GREEN, gear=False)
    b.arrow(descent(196), 196, descent(606), 606, AMBER, 6, size=24)
    with b.group(f'translate({descent(232):.1f} 232) scale(-1 1)'):
        b.side_aeroplane(0, 0, .5, 0, AMBER, gear=False)
    b.circle(climb(ta), ta, 14, GREEN, INK, 4)
    b.tag(climb(ta) + 4, ta - 46, t('1 013,25 ici', '1,013.25 here'), GREEN, 30)
    b.circle(descent(tl), tl, 14, AMBER, INK, 4)
    b.tag(descent(tl) - 6, tl + 50, t('QNH ici', 'QNH here'), AMBER, 30)


@diagram('PPL_AIRLAW_018')
def ppl_airlaw_018(b, t):
    """The 28-day cycle that takes effect on 1 October 2026, days in true proportion."""
    y, at = 392, lambda day: 686 + day * 13.7
    b.rect(at(-28), y - 34, at(0) - at(-28), 68, b.hatch('#4a78b8', 6, 18))
    b.rect(at(-28), y - 34, at(0) - at(-28), 68, 'none', BLUE, 3)
    b.rect(at(0), y - 34, at(28) - at(0), 68, '#2f7d50', GREEN, 3)
    b.line(at(-42), y, at(-28), y, MUTED, 7)
    b.text((at(0) + at(28)) / 2, y, t('cartes en vigueur', 'charts in force'), 34, INK, weight=700)
    for day, radius, colour, name, code, date in (
            (-42, 17, GREY, t('envoi', 'sent'), t('J−42', 'D−42'), t('20 août 2026', '20 Aug 2026')),
            (-28, 17, BLUE, t('reçu au plus tard', 'received by'), t('J−28', 'D−28'), t('3 sept. 2026', '3 Sept 2026')),
            (0, 27, GREEN, t('date d’effet', 'effective date'), t('J, 0001 UTC', 'D, 0001 UTC'), t('1er oct. 2026', '1 Oct 2026')),
            (28, 17, BLUE, t('cycle suivant', 'next cycle'), t('J+28', 'D+28'), t('29 oct. 2026', '29 Oct 2026'))):
        x = at(day)
        b.circle(x, y, radius, colour, INK, 4)
        b.text(x, 176, name, 30, INK, weight=600)
        b.text(x, 230, code, 42, colour if colour != GREY else MUTED, weight=700)
        b.text(x, 284, date, 28, MUTED)
        b.line(x, 308, x, y - radius - 6, colour, 3)
    for start, stop in ((-28, 0), (0, 28)):
        x1, x2, low = at(start) + 8, at(stop) - 8, y + 56
        middle = (x1 + x2) / 2
        b.path(f'M{x1:.1f} {low}Q{x1:.1f} {low + 26} {x1 + 26:.1f} {low + 26}H{middle - 22:.1f}Q{middle:.1f} {low + 26} {middle:.1f} {low + 48}Q{middle:.1f} {low + 26} {middle + 22:.1f} {low + 26}H{x2 - 26:.1f}Q{x2:.1f} {low + 26} {x2:.1f} {low}', stroke=AMBER, width=5)
        b.text(middle, low + 84, t('28 jours', '28 days'), 40, AMBER, weight=700)
    b.lines((at(-28) + at(0)) / 2, 624, t(('reçues, pas encore', 'applicables'), ('received,', 'not yet applicable')), 34, '#9cc4ff', weight=700)
    b.lines((at(0) + at(28)) / 2, 624, t(('à emporter', 'pour voler'), ('to be carried', 'in flight')), 34, GREEN, weight=700)


@diagram('PPL_AIRLAW_019')
def ppl_airlaw_019(b, t):
    """Two staircases of minimum heights above five kinds of places, heights in true proportion."""
    ground, scale, left, step = 620, .09, 150, 204
    single, other = (500, 1000, 1700, 3300, 5000), (500, 3300, 3300, 3300, 5000)
    number = lambda ft: t(f'{ft:,}'.replace(',', '\u202f'), f'{ft:,}')
    high = lambda ft: ground - ft * scale
    b.rect(left + step, high(3300), step, (3300 - 1000) * scale, ORANGE, opacity=.18)
    b.rect(left + 2 * step, high(3300), step, (3300 - 1700) * scale, ORANGE, opacity=.18)
    b.rect(30, ground, 1140, 80, GROUND)
    for index, shapes in enumerate((((30, 14, 60, '#5f7d3b'), (100, 10, 70, '#7c9a4a')),
                                    ((40, 60, 70, '#8a98a8'), (118, 96, 16, '#a9b6c4'), (142, 78, 14, '#a9b6c4')),
                                    ((36, 34, 40, '#c9b28a'), (84, 46, 34, '#c9b28a'), (126, 30, 44, '#c9b28a')),
                                    ((24, 58, 44, '#a7b4c6'), (74, 90, 36, '#93a3b8'), (116, 70, 44, '#a7b4c6'), (166, 50, 26, '#93a3b8')),
                                    ((10, 90, 40, '#a7b4c6'), (54, 140, 38, '#93a3b8'), (96, 118, 34, '#a7b4c6'), (134, 156, 36, '#93a3b8'), (174, 100, 26, '#a7b4c6')))):
        for x, height, width, colour in shapes:
            b.rect(left + index * step + x, ground - height * .62, width, height * .62, colour)
    line = [(left, high(other[0]) - 5)]
    for i, ft in enumerate(other):
        line += [(left + i * step, high(ft) - 5), (left + (i + 1) * step, high(ft) - 5)]
    b.poly(line, stroke=ORANGE, width=6, closed=False, dash='16 12')
    line = []
    for i, ft in enumerate(single):
        line += [(left + i * step, high(ft)), (left + (i + 1) * step, high(ft))]
    b.poly(line, stroke='#6aa8ff', width=8, closed=False)
    for i, ft in enumerate(single):
        b.text(left + (i + .5) * step, high(ft) + (30 if i > 1 else -30), f'{number(ft)} ft', 34, '#9cc4ff', weight=700)
    b.text(left + 1.5 * step, high(3300) - 32, f'{number(3300)} ft', 34, ORANGE, weight=700)
    for i, words in enumerate(t((('campagne',), ('usine', 'isolée'), ('village,', 'plage'), ('ville de 1 200', 'à 3 600 m'), ('plus de', '3 600 m')),
                                (('open', 'country'), ('isolated', 'factory'), ('village,', 'beach'), ('town 1,200', 'to 3,600 m'), ('over', '3,600 m')))):
        b.lines(left + (i + .5) * step, 660, words, 27, INK, weight=600, gap=1.15)
    b.arrow(100, ground, 100, 150, MUTED, 4, size=16)
    b.text(66, 400, t('hauteur au-dessus du sol', 'height above ground'), 30, MUTED, turn=-90)
    b.line(190, 172, 270, 172, '#6aa8ff', 8)
    b.text(286, 172, t('monomoteur à pistons', 'single piston engine'), 34, '#9cc4ff', 'start', 700)
    b.line(190, 226, 270, 226, ORANGE, 6, '16 12')
    b.text(286, 226, t('bimoteur ou turbine', 'twin or turbine'), 34, ORANGE, 'start', 700)


@diagram('PPL_AIRLAW_020')
def ppl_airlaw_020(b, t):
    """Plan view of a left-hand circuit for runway 18, joined at the start of downwind."""
    x, right, top, low = 340, 800, 176, 590
    b.rect(x - 24, 280, 48, 230, '#5b6672', INK, 3)
    for y in range(338, 460, 34):
        b.line(x, y, x, y + 16, INK, 4)
    b.text(x, 304, '18', 30, INK, weight=700, turn=180)
    b.text(x, 486, '36', 30, INK, weight=700)
    for start, stop in (((x, top), (x, 276)), ((x, 514), (x, low)), ((x, low), (right, low)), ((right, low), (right, top)), ((right, top), (x, top))):
        b.line(*start, *stop, BLUE, 8)
        middle = (start[0] + stop[0]) / 2, (start[1] + stop[1]) / 2
        dx, dy = (stop[0] > start[0]) - (stop[0] < start[0]), (stop[1] > start[1]) - (stop[1] < start[1])
        b.arrow(middle[0] - 20 * dx, middle[1] - 20 * dy, middle[0] + 22 * dx, middle[1] + 22 * dy, '#9cc4ff', 8, size=36)
    b.text(x - 40, 222, t('finale', 'final'), 34, '#9cc4ff', 'end', 700)
    b.text((x + right) / 2, top + 42, 'base', 34, '#9cc4ff', weight=700)
    b.text((x + right) / 2, low - 42, t('vent traversier', 'crosswind'), 34, '#9cc4ff', weight=700)
    b.text(right - 34, 440, t('vent arrière', 'downwind'), 34, '#9cc4ff', 'end', 700)
    b.arrow(130, 680, 130, 470, AMBER, 15, size=46)
    b.lines(130, 410, t(('vent', 'du sud'), ('wind from', 'the south')), 36, AMBER, weight=700)
    b.aeroplane(right, 292, .46, 0, INK)
    b.lines(right + 60, 292, t(('déjà en circuit :', 'il passe d’abord'), ('already in circuit:', 'it goes first')), 34, INK, 'start', 700)
    b.line(1070, 676, right + 26, low + 10, GREEN, 6, '16 12')
    b.arrow(right + 60, low + 21, right + 16, low + 5, GREEN, 7, size=30)
    b.aeroplane(1086, 681, .5, -72, GREEN)
    b.circle(right, low, 15, GREEN, INK, 4)
    b.lines(right + 60, 500, t(('intégration : début', 'de vent arrière'), ('joining: start', 'of downwind')), 34, GREEN, 'start', 700)
    b.arrow(1140, 196, 1140, 136, MUTED, 5, size=20)
    b.text(1140, 216, 'N', 30, MUTED, weight=700)


@diagram('PPL_AIRLAW_021')
def ppl_airlaw_021(b, t):
    """Validity of the two medical certificates along the age axis, with the two birthdays that end it."""
    at = lambda age: 170 + (age - 16) * 22
    months = lambda n: t(f'{n} mois', f'{n} months')
    rows = ((t('Classe 2', 'Class 2'), 214, ((16, 40, 60, '#2f7d50', 28), (40, 50, 24, '#2d62ad', 46), (50, 60, 12, '#a85a22', 55.5))),
            ('LAPL', 454, ((16, 40, 60, '#2f7d50', 28), (40, 60, 24, '#2d62ad', 51))))
    for name, y, blocks in rows:
        b.text(150, y + 50, name, 34, INK, 'end', 700)
        for start, stop, length, colour, middle in blocks:
            b.rect(at(start), y, at(stop) - at(start), 100, colour, INK, 3)
            b.text(at(middle), y + 50, months(length), 32, INK, weight=700)
    b.line(at(42), 196, at(42), 572, RED, 8)
    b.line(at(51), 176, at(51), 332, RED, 8)
    b.text(at(42) - 18, 384, t('délivré avant 40 ans : fin à 42 ans', 'issued before 40: ends at 42'), 34, '#ff9aa6', 'end', 700)
    b.text(1160, 156, t('délivré avant 50 ans : fin à 51 ans', 'issued before 50: ends at 51'), 34, '#ff9aa6', 'end', 700)
    b.arrow(at(16), 612, 1172, 612, MUTED, 5, size=20)
    for age in (16, 40, 42, 50, 51, 60):
        shift = {40: -10, 42: 12, 50: -12, 51: 14}.get(age, 0)
        b.line(at(age), 600, at(age), 624, MUTED, 4)
        b.text(at(age) + shift, 650, str(age), 32, '#ff9aa6' if age in (42, 51) else INK, weight=700)
    b.text(at(28), 662, t('âge du titulaire', 'age of the holder'), 32, MUTED, weight=600)


@diagram('PPL_AIRLAW_022')
def ppl_airlaw_022(b, t):
    """From the State of registry to another State, across the high seas: who decides where."""
    sea, coast, limit = 500, (330, 870), (440, 760)
    b.tag(600, 160, t('OACI : des normes, pas de licences', 'ICAO: standards, not licences'), PURPLE, 32)
    b.rect(coast[0], sea, coast[1] - coast[0], 74, '#1f5fae')
    for x1, x2 in ((coast[0], limit[0]), (limit[1], coast[1])):
        b.rect(x1, sea, x2 - x1, 74, '#7cc4f2')
    b.poly([(30, 574), (30, 452), (110, 436), (190, 458), (270, 470), (coast[0], sea), (coast[0] + 34, 574)], GROUND)
    b.poly([(1170, 574), (1170, 446), (1080, 430), (1000, 456), (930, 468), (coast[1], sea), (coast[1] - 34, 574)], '#7a6440')
    for x in limit:
        b.line(x, 206, x, 574, MUTED, 4, '12 12')
    for x in (350, 850):
        b.lines(x, 430, t(('eaux', 'territoriales'), ('territorial', 'waters')), 27, '#a9dcff', weight=700, gap=1.15)
    for x, head, body in ((226, 'France', t('État d’immatriculation', 'State of registry')), (600, t('haute mer', 'high seas'), ''), (974, t('autre État', 'another State'), '')):
        b.text(x, 232, head, 40, INK, weight=700)
        if body:
            b.text(x, 280, body, 32, '#a8d08a', weight=600)
    b.line(120, 356, 470, 356, AMBER, 4, '14 12')
    b.side_aeroplane(600, 360, 1.05, 0, INK, gear=False)
    b.arrow(736, 356, 1080, 356, AMBER, 5, size=26)
    b.text(600, 420, 'F-HXYZ', 32, AMBER, weight=700)
    for x, width, colour, words in ((212, 364, '#a8d08a', t(('certificat de', 'navigabilité, licences'), ('certificate of', 'airworthiness, licences'))),
                                    (600, 372, '#8fc0ff', t(('Annexe 2,', 'sans exception'), ('Annex 2,', 'without exception'))),
                                    (988, 364, '#e2c48a', t(('règles de l’air,', 'douane, enquête'), ('rules of the air,', 'customs, investigation')))):
        b.rect(x - width / 2, 594, width, 100, PANEL, colour, 4, 14)
        b.lines(x, 644, words, 31, INK, weight=700, gap=1.2)
