"""Commercial licence: blocked static port, balance, interpolation, fuel on arrival, threats and errors, stall speed."""
import math

from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, EDGE, GREEN, INK, MUTED, ORANGE, PANEL, RED


@diagram('CPL_022_001')
def cpl_022_001(b, t):
    """Static port blocked at 6,000 ft: 300 ft either side is enough to move the airspeed by more than 20 kt."""
    blocked = 412
    b.line(30, blocked, 1170, blocked, RED, 4, '16 10')
    for y, height, reading, colour, word in ((222, t('6 300 ft', '6,300 ft'), 94, AMBER, t('trop peu', 'too low')), (602, t('5 700 ft', '5,700 ft'), 142, ORANGE, t('trop', 'too high'))):
        b.side_aeroplane(170, y, 1.05, 0, INK, gear=False)
        b.text(170, y + 58, height, 34, INK, weight=700)
        b.figure('asi', {'vs0': 40, 'vs1': 50, 'vfe': 85, 'vno': 130, 'vne': 165, 'value': reading}, 560, y, 196, 196, t)
        b.text(690, y - 24, t(f'indique {reading} kt', f'reads {reading} kt'), 40, colour, 'start', 700)
        b.text(690, y + 26, t(f'{word} : la valeur juste est 120', f'{word}: the correct value is 120'), 32, INK, 'start')
    b.rect(30, blocked - 32, 500, 64, DARK, RED, 3, 14)
    b.text(280, blocked, t('statique bouchée à 6 000 ft', 'static blocked at 6,000 ft'), 34, RED, weight=700)
    b.rect(560, blocked - 32, 610, 64, DARK, EDGE, 3, 14)
    b.text(865, blocked, t('altimètre figé, variomètre à 0', 'altimeter frozen, VSI at 0'), 34, INK, weight=700)


@diagram('CPL_031_001')
def cpl_031_001(b, t):
    """The beam of the worked example, then 70 kg moved two metres forward."""
    zero, metre, beam = 50, 326, 402
    x = lambda arm: zero + arm * metre
    b.line(zero, 150, zero, beam - 12, CYAN, 5, '14 10')
    b.text(zero + 16, 166, t('référence', 'datum'), 32, CYAN, 'start', 700)
    b.rect(zero, beam - 9, 3.4 * metre, 18, '#c3cedb', radius=6)
    for arm in range(4):
        b.line(x(arm), beam + 9, x(arm), beam + 30, INK, 4)
        b.text(x(arm), beam + 54, f'{arm} m', 30, INK, weight=700)
    for arm, width, height, mass, size, colour in ((2.1, 124, 176, t('1 500', '1,500'), 42, BLUE), (2.4, 70, 84, '150', 32, GREEN), (3.2, 96, 88, '200', 36, AMBER)):
        b.rect(x(arm) - width / 2, beam - 9 - height, width, height, colour, DARK, 3, 12)
        ink = INK if colour == BLUE else DARK
        b.text(x(arm), beam - 9 - height / 2 - size * .45, mass, size, ink, weight=700)
        b.text(x(arm), beam - 9 - height / 2 + size * .6, 'kg', max(26, size - 8), ink, weight=700)
    b.path(f'M{x(1.2) - 56:.1f} {beam - 77}H{x(1.2) + 56:.1f}V{beam - 11}H{x(1.2) - 56:.1f}Z', stroke=AMBER, width=4, dash='9 8')
    b.text(x(1.2), beam - 44, '70 kg', 32, AMBER, weight=700)
    b.curve([(x(3.2), beam - 110), (x(2.8), 166), (x(2.2), 146), (x(1.6), 176), (x(1.2), beam - 88)], AMBER, 7, 30)
    centre = x(4150 / 1850)
    b.poly([(centre, beam + 10), (centre - 30, beam + 78), (centre + 30, beam + 78)], GREEN)
    b.text(centre + 44, beam + 98, t('centrage : 2,243 m', 'CG: 2.243 m'), 34, GREEN, 'start', 700)
    b.text(600, 566, t('moments ÷ masse = 4 150 ÷ 1 850 = 2,243 m', 'moments ÷ mass = 4,150 ÷ 1,850 = 2.243 m'), 36, GREEN, weight=700)
    b.text(600, 618, t('70 kg avancés de 2 m : 70 × 2 ÷ 1 850', '70 kg moved 2 m forward: 70 × 2 ÷ 1,850'), 34, AMBER, weight=700)
    b.text(600, 666, t('le centrage avance de 0,076 m', 'the CG moves 0.076 m forward'), 34, AMBER, weight=700)


@diagram('CPL_032_001')
def cpl_032_001(b, t):
    """Four table cells at the corners, two results on the temperature line, then the altitude; positions are to scale."""
    left, right, top, base = 270, 1070, 184, 556
    warm, low = left + .75 * (right - left), base - .25 * (base - top)
    metres = lambda value: t(f'{value} m'.replace('.', ','), f'{value} m')
    b.rect(left, top, right - left, base - top, PANEL, EDGE, 3)
    b.line(warm, top, warm, base, CYAN, 5, '14 10')
    b.line(170, low, warm, low, GREEN, 3, '6 9')
    for y, height, cold, hot, between in ((top, t('2 000 ft', '2,000 ft'), 650, 780, 747.5), (base, '0 ft', 500, 600, 575)):
        b.text(30, y, height, 34, INK, 'start', 700)
        b.arrow(left + 60, y, warm - 86, y, CYAN, 6, size=22)
        for x, value in ((left, cold), (right, hot)):
            b.tag(x, y, metres(value), INK, 34)
        b.tag(warm, y, metres(between), CYAN, 36)
    b.arrow(warm, base - 34, warm, low + 38, GREEN, 8, size=24)
    b.tag(warm, low, t('≈ 618 m', '≈ 618 m'), GREEN, 40)
    b.text(30, low, '500 ft', 34, GREEN, 'start', 700)
    for x, degrees, colour in ((left, '10 °C', INK), (warm, '25 °C', CYAN), (right, '30 °C', INK)):
        b.text(x, base + 58, degrees, 34, colour, weight=700)
    for y, words, colour in ((250, t('1. température', '1. temperature'), CYAN), (296, t('15 ÷ 20 = 0,75', '15 ÷ 20 = 0.75'), CYAN), (366, t('2. altitude', '2. altitude'), GREEN), (412, t('500 ÷ 2 000 = 0,25', '500 ÷ 2,000 = 0.25'), GREEN)):
        b.text(330, y, words, 34, colour, 'start', 700)
    b.text(600, 676, t('Une fraction par axe : la moyenne ne vaut qu’au milieu.', 'One fraction per axis: the average is right only halfway.'), 32, INK)


@diagram('CPL_033_001')
def cpl_033_001(b, t):
    """The same 61 litres spent on two options, against the 25 litres that must remain."""
    left, litre, need = 60, 17.4, 25
    right = left + 61 * litre
    b.measure(left, 168, right, 168, '', INK)
    b.text((left + right) / 2, 144, t('61 L utilisables maintenant', '61 L usable now'), 32, INK, weight=700)
    limit = right - need * litre
    for y, name, burn, colour in ((214, 'A', 40, RED), (436, 'B', 29, GREEN)):
        rest = 61 - burn
        b.rect(left, y, burn * litre, 104, '#4a5d73', DARK, 3)
        b.rect(right - rest * litre, y, rest * litre, 104, colour, DARK, 3)
        b.text(left + 34, y + 52, name, 56, INK, weight=700)
        b.text(left + 70 + (burn * litre - 70) / 2, y + 52, t(f'trajet {burn} L', f'trip {burn} L'), 36, INK, weight=700)
        b.text(right - rest * litre / 2, y + 52, t(f'reste {rest} L', f'{rest} L left'), 38, DARK, weight=700)
        words = t('manque 4 L', '4 L short') if rest < need else t('marge 7 L', '7 L margin')
        edge = right - rest * litre
        b.measure(min(edge, limit), y + 134, max(edge, limit), y + 134, '', colour)
        b.text(min(edge, limit) - 16, y + 134, words, 38, colour, 'end', 700)
    b.line(limit, 196, limit, 600, AMBER, 6, '16 10')
    b.text(limit + 14, 384, t('25 L à garder à bord', '25 L to keep on board'), 32, AMBER, 'start', 700)
    b.text(600, 660, t('La route la plus courte ne suffit pas : piste et météo aussi.', 'A shorter route is not enough: check runway and weather too.'), 32, INK)


@diagram('CPL_040_001')
def cpl_040_001(b, t):
    """Three links, and after each one the defence that stops the chain."""
    links = ((AMBER, t('Menace', 'Threat'), t(('changement de piste', 'à l’arrivée'), ('late change', 'of runway')), t('Anticiper', 'Anticipate'), t(('briefing,', 'options prêtes'), ('briefing,', 'options ready'))),
             (ORANGE, t('Erreur', 'Error'), t(('check-list interrompue,', 'un point oublié'), ('interrupted checklist,', 'one item missed')), t('Détecter', 'Detect'), t(('vérification', 'indépendante'), ('independent', 'check'))),
             (RED, t('État indésirable', 'Undesired state'), t(('approche', 'non stabilisée'), ('unstable', 'approach')), t('Récupérer', 'Recover'), t(('remise', 'de gaz'), ('go-around',))))
    for i, (colour, name, example, action, means) in enumerate(links):
        x = 36 + i * 386
        b.rect(x, 170, 356, 186, PANEL, colour, 5, 18)
        b.text(x + 178, 218, name, 40, colour, weight=700)
        b.lines(x + 178, 298, example, 30, INK)
        if i < 2:
            b.arrow(x + 358, 263, x + 388, 263, colour, 9, size=26)
        b.arrow(x + 178, 440, x + 178, 366, GREEN, 9, size=30)
        b.rect(x + 18, 446, 320, 172, '#1b4a37', GREEN, 4, 18)
        b.text(x + 178, 490, action, 40, GREEN, weight=700)
        b.lines(x + 178, 562, means, 30, INK)
    b.text(600, 668, t('Une barrière agit avant le maillon suivant.', 'A defence acts before the next link.'), 34, INK, weight=600)


@diagram('CPL_081_001')
def cpl_081_001(b, t):
    """Stalling speed for three bank angles and two masses, bars drawn to scale from zero."""
    base, scale = 588, 3.6
    b.line(250, base, 1170, base, MUTED, 4)
    for i, (bank, n) in enumerate(((0, 1), (28, 1 / .88), (48, 1.5))):
        x = 400 + i * 310
        b.from_behind(x, 196, bank, 76)
        b.text(x + 104, 170, f'{bank}°', 36, INK, 'start', 700)
        for side, mass, colour in ((-1, 1100, CYAN), (1, 1210, AMBER)):
            speed = 58 * math.sqrt(n * mass / 1100)
            b.rect(x + side * 56 - 52, base - speed * scale, 104, speed * scale, colour, DARK, 3, 8)
            b.text(x + side * 56, base - speed * scale + 30, f'{speed:.1f}'.removesuffix('.0').replace('.', t(',', '.')), 36, DARK, weight=700)
        b.text(x, base + 32, f'n = {n:.2f}'.rstrip('0').rstrip('.').replace('.', t(',', '.')), 34, INK, weight=700)
    b.text(36, 386, t('décrochage', 'stall speed'), 32, INK, 'start', 700)
    b.text(36, 424, t('en kt', 'in kt'), 32, INK, 'start', 700)
    for y, mass, colour in ((482, t('1 100 kg', '1,100 kg'), CYAN), (530, t('1 210 kg', '1,210 kg'), AMBER)):
        b.rect(36, y - 16, 32, 32, colour, radius=6)
        b.text(82, y, mass, 32, colour, 'start', 700)
    b.text(600, 672, t('Vs × √(n × masse ÷ masse de référence)', 'Vs × √(n × mass ÷ reference mass)'), 38, GREEN, weight=700)
