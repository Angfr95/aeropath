"""New PPL lessons: reading an airspace label on the chart, and the radio calls of a complete VFR flight."""
from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, EDGE, GREEN, INK, MUTED, PAPER

CHART_BLUE, ZONE = '#1f4fa3', '#1d4478'
VIOLET = '#9a84ff'   # read on the paper of the label as well as on the dark sheet


@diagram('PPL_NAV_017')
def ppl_nav_017(b, t):
    """Each line of the label leads to its place on the section; the floor is computed, not sketched."""
    b.rect(40, 180, 380, 330, PAPER, CHART_BLUE, 5, 10)
    b.rect(66, 204, 58, 58, CHART_BLUE)
    b.text(95, 233, 'D', 40, PAPER, weight=700)
    b.text(142, 233, 'TMA BELVAL 1', 34, CHART_BLUE, 'start', 700)
    b.text(230, 314, 'FL 085', 44, CHART_BLUE, weight=700)
    b.line(80, 350, 380, 350, CHART_BLUE, 4)
    b.text(230, 386, '1500 ASFC/2000', 38, CHART_BLUE, weight=700)
    b.text(230, 462, '123.405 *', 36, CHART_BLUE, weight=700)
    b.callout(95, 152, t('classe', 'class'), (95, 202), VIOLET, 28)
    b.callout(200, 556, t('fréquence', 'frequency'), (200, 486), VIOLET, 28)
    b.line(440, 484, 322, 464, VIOLET, 2.5)
    b.circle(322, 464, 5, VIOLET)
    for i, line in enumerate(t(('horaire', 'non permanent'), ('non-permanent', 'hours'))):
        b.text(450, 470 + 34 * i, line, 28, VIOLET, 'start', 600)

    left, right, sea, foot = 640, 1160, 640, .15   # pixels per foot; the ceiling stands above a break in the scale
    ground = [(0, 300), (190, 300), (300, 900), (390, 900), (520, 300)]
    floor = [(0, 2000), (190 + 110 / 3, 2000), (300, 2400), (390, 2400), (390 + 130 * 2 / 3, 2000), (520, 2000)]
    on = lambda points: [(left + x, sea - foot * feet) for x, feet in points]
    top, cut = 176, 212
    b.poly([(left, top), (right, top), *on(floor)[::-1]], ZONE)
    b.line(left, top, right, top, AMBER, 6)
    b.poly(on(floor), stroke=CYAN, width=6, closed=False)
    b.poly([(left, sea), *on(ground), (right, sea)], '#4a5a37')
    b.line(left, sea, right, sea, MUTED, 3)
    b.poly([(left + 32.5 * i, cut + (8 if i % 2 else -8)) for i in range(17)], stroke='#0d1c31', width=12, closed=False)
    b.arrow(382, 314, left - 8, top, AMBER, 4, size=18)
    b.arrow(392, 386, left - 8, sea - foot * 2000, CYAN, 4, size=18)
    b.text(500, 186, t('plafond', 'ceiling'), 30, AMBER, weight=700)
    b.text(520, 398, t('plancher', 'floor'), 30, CYAN, weight=700)
    b.text(900, 148, 'FL 085', 28, AMBER, weight=700)
    b.text(left + 92, 370, t('2 000 ft', '2,000 ft'), 28, INK, weight=700)
    b.text(left + 345, 254, t('2 400 ft', '2,400 ft'), 28, INK, weight=700)
    b.measure(left + 345, sea - foot * 900, left + 345, sea - foot * 2400, t('1 500 ft', '1,500 ft'), GREEN, 26, 14)
    b.text(left + 92, 618, t('sol 300 ft', 'ground 300 ft'), 24, INK)
    b.text(left + 345, 562, '900 ft', 24, INK)
    b.text(1160, 664, 'altitudes AMSL', 24, MUTED, 'end')
    b.text(40, 634, t('Plancher : la plus haute', 'Floor: the higher'), 32, CYAN, 'start', 700)
    b.text(40, 676, t('des deux valeurs', 'of the two values'), 32, CYAN, 'start', 700)
    b.text(1160, 694, t('données fictives, plafond non à l’échelle', 'fictitious data, ceiling not to scale'), 22, MUTED, 'end')


@diagram('PPL_COM_006')
def ppl_com_006(b, t):
    """Six columns under one flight path; the pill at the foot of each says what the messages are worth."""
    ground, cruise, column = 560, 366, 190
    centre = lambda i: 125 + i * column
    b.rect(30, ground, 1140, 14, '#4a5a37')
    zone = centre(3) - 78, centre(3) + 84
    b.poly([(zone[0], ground), (zone[0], 300), (zone[1], 300), (zone[1], ground)], '#1b3a66', EDGE, 2)
    b.line(zone[0], 300, zone[0], ground, INK, 8)
    b.curve([(40, ground - 8), (centre(0), ground - 8), (centre(0) + 70, ground - 10), (centre(1), 466), (centre(1) + 90, cruise + 6), (centre(2), cruise), (centre(3), cruise),
             (centre(3) + 100, cruise + 26), (centre(4) - 34, ground - 40), (centre(4), ground - 8), (centre(4) + 34, ground - 40), (centre(4) + 92, 460), (centre(5) - 50, 470), (centre(5) + 6, ground - 12), (1160, ground - 8)], MUTED, 5)
    clears, informs, pilots = (GREEN, t(('autorise',), ('clears',))), (BLUE, t(('informe',), ('informs',))), (AMBER, t(('annonces', 'des pilotes'), ('pilots', 'report')))
    stops = [
        (ground - 8, t(('Belval', 'Sol'), ('Belval', 'Ground')), t('roulage', 'taxi'), clears),
        (466, t(('Belval', 'Tour'), ('Belval', 'Tower')), t('décollage', 'take-off'), clears),
        (cruise, ('Valmont', 'Information'), t('en route', 'en route'), informs),
        (cruise, t(('Morlac', 'Tour'), ('Morlac', 'Tower')), t('transit CTR D', 'class D transit'), clears),
        (ground - 8, ('Sarzac',), t('auto-information', 'self-information'), pilots),
        (ground - 12, t(('Belval', 'Tour'), ('Belval', 'Tower')), t('atterrissage', 'landing'), clears)]
    for i, (y, station, phase, (colour, value)) in enumerate(stops):
        x = centre(i)
        for j, line in enumerate(station):
            b.text(x, 164 + j * 34, line, 29, INK, weight=700)
        b.text(x, 236, phase, 23, MUTED)
        b.circle(x, y, 27, colour, DARK, 3)
        b.text(x, y, i + 1, 32, DARK, weight=700)
        b.rect(x - 88, 592, 176, 70, colour, radius=16)
        b.lines(x, 627, value, 27, DARK, weight=700, gap=1.1)
    for i, line in enumerate(t(('clairance', 'avant d’entrer'), ('clearance', 'before entry'))):
        b.text(zone[0] - 34, 448 + 33 * i, line, 27, INK, 'end', 700)
    b.line(zone[0] - 28, 448, zone[0], 448, INK, 2.5)
    b.text(1160, 690, t('noms fictifs', 'fictitious names'), 22, MUTED, 'end')
