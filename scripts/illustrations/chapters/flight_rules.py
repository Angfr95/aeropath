"""Licences, airworthiness, airspace limits, flight rules, flight plans, weather minima and priorities."""
from . import diagram
from .airlaw import eye
from .board import AMBER, BLUE, CYAN, DARK, EDGE, GREEN, GREY, GROUND, INK, MUTED, ORANGE, PANEL, PURPLE, RED, polar


@diagram('PPL_AIRLAW_001')
def ppl_airlaw_001(b, t):
    """Three steps from the world to the cockpit; only two arrows reach the aeroplane."""
    for x, y, width, name, text in ((30, 300, 340, t('OACI', 'ICAO'), t('annexes', 'Annexes')), (370, 420, 340, t('UE', 'EU'), t('règlement', 'regulation')),
                                    (710, 540, 240, 'France', t('arrêté', 'order'))):
        b.rect(x, y, width, 700 - y, PANEL, EDGE, 3)
        b.text(x + width / 2, y + 44, name, 42, INK, weight=700)
        b.text(x + width / 2, y + 88, text, 34, INK)
    b.circle(200, 238, 58, '#2d62ad', '#a9dcff', 4)
    for reach in (22, 58):
        b.path(f'M200 180A{reach} 58 0 0 1 200 296A{reach} 58 0 0 1 200 180', stroke='#a9dcff', width=3)
    for y, half in ((210, 50), (238, 58), (266, 50)):
        b.line(200 - half, y, 200 + half, y, '#a9dcff', 3)
    b.circle(540, 358, 58, '#21449b', '#a9dcff', 4)
    for i in range(12):
        dx, dy = polar(41, 30 * i)
        b.poly([(540 + dx + u, 358 + dy + v) for u, v in (polar(9 if corner % 2 == 0 else 3.6, 36 * corner) for corner in range(10))], AMBER)
    corners = ' '.join(f'{830 + u:.1f},{478 + v:.1f}' for u, v in (polar(58, 60 * i) for i in range(6)))
    with b.group(clip=b.clip(f'<polygon points="{corners}"/>')):
        for x, colour in ((770, '#2d62ad'), (812, INK), (848, '#e0485a')):
            b.rect(x, 415, 44, 126, colour)
    b.arrow(264, 252, 474, 338, MUTED, 5, size=20)
    b.text(410, 252, t('via les États', 'via States'), 32, MUTED, weight=600)
    b.side_aeroplane(1066, 634, .86, 0, INK)
    b.curve([(608, 334), (770, 258), (950, 282), (1068, 390), (1094, 588)], CYAN, 13, 40)
    b.text(850, 214, t('directement', 'directly'), 36, CYAN, weight=700)
    b.arrow(888, 502, 1000, 604, AMBER, 8, size=26)
    b.text(982, 474, t('complète', 'adds rules'), 32, AMBER, weight=700)
    b.path('M790 668H200V426', stroke=PURPLE, width=5, dash='14 11', cap='butt')
    b.poly([(200, 404), (190, 430), (210, 430)], PURPLE)
    b.text(496, 632, t('écart notifié : AIP, GEN 1.7', 'difference: AIP, GEN 1.7'), 32, PURPLE, weight=700, halo=PANEL)


@diagram('PPL_AIRLAW_002')
def ppl_airlaw_002(b, t):
    """Training hours of the two licences as two bars on one scale."""
    left, hour = 90, 22.6
    rows = ((t('PPL(A) : 45 h', 'PPL(A): 45 h'), 172, 25, 10, 5, 10), (t('LAPL(A) : 30 h', 'LAPL(A): 30 h'), 410, 15, 6, 3, 9))
    for name, top, dual, solo, away, either in rows:
        b.text(left, top, name, 42, INK, 'start', 700)
        y, x = top + 36, left
        for length, colour, ink in ((dual, '#2d62ad', INK), (solo, '#e08a45', DARK), (either, '#c3cedb', DARK)):
            b.rect(x, y, length * hour, 150, colour, DARK, 3)
            b.text(x + length * hour / 2, y + (48 if colour == '#e08a45' else 75), f'{length} h', 54, ink, weight=700)
            if colour == '#e08a45':
                b.rect(x + length * hour - away * hour, y + 92, away * hour, 58, '#ffd9b8', DARK, 3)
                b.text(x + length * hour - away * hour / 2, y + 121, f'{away} h', 34, DARK, weight=700)
            x += length * hour
    x = left
    for words, colour, width in ((t('double commande', 'dual'), '#2d62ad', t(300, 134)), (t('solo supervisé', 'supervised solo'), '#e08a45', t(256, 284)),
                                 (t('dont navigation', 'incl. cross-country'), '#ffd9b8', t(276, 326)), (t('double ou solo', 'dual or solo'), '#c3cedb', 0)):
        b.rect(x, 646, 34, 34, colour, DARK, 2, 5)
        b.text(x + 44, 663, words, 28, INK, 'start', 600)
        x += width


@diagram('PPL_AIRLAW_003')
def ppl_airlaw_003(b, t):
    """One approved model, three aeroplanes built from it, each with its own certificates."""
    b.rect(40, 150, 370, 400, '#1b4f86', '#a9dcff', 4, 14)
    for i in range(1, 9):
        b.line(40 + 41 * i, 154, 40 + 41 * i, 546, '#2f69a6', 2)
        b.line(44, 150 + 44 * i, 406, 150 + 44 * i, '#2f69a6', 2)
    b.side_aeroplane(238, 366, 1.4, 0, '#dcecff')
    b.text(225, 184, t('un modèle', 'one model'), 40, INK, weight=700, halo='#1b4f86')
    b.tag(225, 600, t('certificat de type', 'type certificate'), CYAN, 34)
    b.text(225, 660, t('AESA', 'EASA'), 38, CYAN, weight=700)
    for y, colour, marks, state in ((196, INK, 'F-ABCD', t('CdN : France', 'CofA: France')), (344, AMBER, 'OO-ABC', t('CdN : Belgique', 'CofA: Belgium')),
                                    (492, '#8fc0ff', 'D-EABC', t('CdN : Allemagne', 'CofA: Germany'))):
        b.arrow(424, 344 + (y - 344) * .35, 536, y, MUTED, 5, size=22)
        b.side_aeroplane(666, y - 14, .95, 0, colour)
        b.text(666, y + 52, marks, 30, colour, weight=700)
        b.tag(980, y, state, GREEN, 34)
    b.poly([(820, 566), (820, 584), (1140, 584), (1140, 566)], stroke=ORANGE, width=5, closed=False)
    b.text(980, 624, t('CEN : 1 an pour chacun', 'ARC: 1 year each'), 34, ORANGE, weight=700)
    b.text(980, 672, t('CdN : sans date de fin', 'CofA: no end date'), 34, GREEN, weight=700)


@diagram('PPL_AIRLAW_004')
def ppl_airlaw_004(b, t):
    """Three floors above a plain and a plateau, heights in true proportion."""
    high = lambda ft: 694 - ft * .077
    ground = ((30, 100), (330, 100), (470, 260), (640, 1500), (760, 1800), (1170, 1800))
    b.terrain([(x, high(ft)) for x, ft in ground])
    b.line(30, high(2500), 1170, high(2500), BLUE, 7)
    b.poly([(x, high(ft + 1500)) for x, ft in ground], stroke=ORANGE, width=7, closed=False)
    b.line(30, high(6500), 1170, high(6500), PURPLE, 7)
    b.line(30, high(5940), 1170, high(5940), PURPLE, 6, '20 14')
    b.text(40, high(6500) - 30, t('FL 065, QNH 1 013 hPa', 'FL 065, QNH 1,013 hPa'), 32, PURPLE, 'start', 700)
    b.text(40, high(5940) + 34, 'FL 065, QNH 993 hPa', 32, PURPLE, 'start', 700)
    b.text(1160, high(6500) - 30, t('suit la pression', 'follows the pressure'), 34, PURPLE, 'end', 700)
    b.arrow(810, high(6500), 810, high(5940), AMBER, 6, size=22)
    b.text(832, high(6220), '− 560 ft', 32, AMBER, 'start', 700)
    b.text(40, high(2500) - 74, t('2 500 ft AMSL', '2,500 ft AMSL'), 34, '#8fc0ff', 'start', 700)
    b.text(40, high(2500) - 32, t('reste plat', 'stays level'), 34, '#8fc0ff', 'start', 700)
    b.text(1160, high(3300) - 74, t('1 500 ft ASFC', '1,500 ft ASFC'), 34, ORANGE, 'end', 700)
    b.text(1160, high(3300) - 32, t('suit le relief', 'follows the terrain'), 34, ORANGE, 'end', 700)
    b.side_aeroplane(210, high(2050), .52, 0, INK, gear=False)
    b.text(170, 672, t('plaine', 'plain'), 30, INK, weight=600)
    b.text(960, 640, t('plateau à 1 800 ft', 'plateau at 1,800 ft'), 30, INK, weight=600)


@diagram('PPL_AIRLAW_005')
def ppl_airlaw_005(b, t):
    """Rules in rows, weather in columns: one box out of four is prohibited."""
    left, right, wide, high, tall = 240, 710, 450, 206, 188
    low = 700 - tall
    for x, name in ((left, 'VMC'), (right, 'IMC')):
        b.text(x + wide / 2 + 46, 166, name, 48, INK, weight=700)
    b.circle(left + wide / 2 - 50, 166, 24, AMBER)
    b.cloud(right + wide / 2 - 78, 172, .75, '#8294a8')
    for y, name in ((high, 'VFR'), (low, 'IFR')):
        b.text(130, y + 134, name, 48, INK, weight=700)
    eye(b, 130, high + 64, '#2d62ad', 1.35)
    b.circle(130, low + 62, 40, '#3f86d8', INK, 4)
    b.path(f'M90 {low + 62}A40 40 0 0 0 170 {low + 62}Z', '#8a5a2b')
    b.line(92, low + 62, 168, low + 62, INK, 5)
    for x, y in ((left, high), (left, low), (right, low)):
        b.rect(x, y, wide, tall, '#1f5a3b', GREEN, 4, 14)
        b.side_aeroplane(x + 126, y + tall / 2 + 6, .8, 0, INK, gear=False)
        b.text(x + 326, y + tall / 2, t('permis', 'permitted'), 42, INK, weight=700)
    b.rect(right, high, wide, tall, b.hatch('#a93a4a', 10, 22))
    b.rect(right, high, wide, tall, '#5a1622', RED, 5, 14, .72)
    b.text(right + wide / 2, high + 72, t('interdit', 'prohibited'), 54, INK, weight=700)
    b.text(right + wide / 2, high + 136, t('sauf VFR spécial en CTR', 'except special VFR in a CTR'), 31, INK, weight=600)
    b.arrow(left + 34, low - 6, left + 34, high + tall + 6, CYAN, 7, size=26)
    b.arrow(left + 82, high + tall + 6, left + 82, low - 6, AMBER, 7, size=26)
    b.text(left + 116, high + tall + 34, t('« ANNULONS IFR »', '“CANCELLING MY IFR FLIGHT”'), 32, CYAN, 'start', 700)
    b.text(left + 116, low - 36, t('plan de vol + clairance', 'flight plan + clearance'), 32, AMBER, 'start', 700)


@diagram('PPL_AIRLAW_006')
def ppl_airlaw_006(b, t):
    """The space a wingman may use around the leader, from above and from the side."""
    b.text(296, 158, t('vu de dessus', 'from above'), 34, MUTED, weight=600)
    b.rect(90, 196, 412, 412, GREEN, opacity=.16)
    b.rect(90, 196, 412, 412, stroke=GREEN, width=5)
    b.aeroplane(296, 402, .56, 0, INK)
    b.text(238, 424, t('chef', 'leader'), 34, INK, 'end', 700)
    b.measure(296, 350, 296, 200, '1 km', size=36, away=18)
    b.measure(350, 402, 498, 402, '1 km', size=36, away=26)
    b.aeroplane(400, 512, .56, 0, ORANGE)
    b.text(338, 548, t('équipier', 'wingman'), 34, ORANGE, 'end', 700)
    b.text(880, 158, t('vu de profil', 'from the side'), 34, MUTED, weight=600)
    b.rect(620, 216, 540, 260, GREEN, opacity=.16)
    for y in (216, 476):
        b.line(620, y, 1160, y, GREEN, 5)
    b.side_aeroplane(900, 346, .8, 0, INK, gear=False)
    b.side_aeroplane(760, 420, .8, 0, ORANGE, gear=False)
    b.measure(1130, 340, 1130, 220, '100 ft', size=36, away=18)
    b.measure(1130, 472, 1130, 352, '100 ft', size=36, away=18)
    with b.group('translate(1070 700) scale(.42) translate(-1070 -690)'):
        b.tower(1070)
    b.line(1052, 508, 936, 382, CYAN, 5, '4 14')
    b.lines(1000, 612, t(('pour le contrôle :', 'un seul aéronef'), ('for control:', 'a single aircraft')), 34, CYAN, 'end', 700, gap=1.2)


@diagram('PPL_AIRLAW_007')
def ppl_airlaw_007(b, t):
    """Five VFR routes from one aerodrome: four need a flight plan, one does not."""
    x, y = 560, 440
    b.poly([(30, 130), (322, 130), (286, 230), (318, 340), (270, 450), (300, 560), (262, 700), (30, 700)], '#1b4f86', opacity=.8)
    b.curve([(150, 130), (128, 240), (150, 340), (118, 450), (136, 574)], '#a9dcff', 4, dash='14 12')
    b.lines(148, 642, t(('la plus courte :', 'plané ou', '15 × altitude'), ('the shorter:', 'glide or', '15 × altitude')), 28, '#a9dcff', weight=700)
    b.poly([(930, 130), (1170, 130), (1170, 700), (930, 700)], '#5c4a2c', opacity=.55)
    b.line(930, 134, 930, 700, INK, 7, '26 16')
    b.poly([(x, y), (x + 60, 700), (900, 700), (900, 610)], '#0a1024', EDGE, 3)
    for sx, sy in ((652, 590), (640, 674), (770, 676), (880, 640), (860, 684)):
        b.circle(sx, sy, 4, '#ffe9a8')
    b.curve([(x + dx, y + dy) for dx, dy in (polar(104, angle) for angle in range(117, 168, 5))], MUTED, 5)
    b.lines(676, 460, t(('12 km', 'sans CTR'), ('12 km', 'with no CTR')), 29, MUTED, 'start', 700, gap=1.15)
    b.path('M330 214V290A130 28 0 0 0 590 290V214', '#7c5cc4', '#c9b8ff', 4, opacity=.55)
    b.add('<ellipse cx="460" cy="214" rx="130" ry="28" fill="#9a7be0" stroke="#c9b8ff" stroke-width="4" opacity=".75"/>')
    for end in ((56, 392), (1120, 356), (484, 262), (846, 640)):
        b.arrow(x, y, *end, '#ff8a96', 9, size=34)
    b.arrow(x, y, 440, 632, GREEN, 9, size=34)
    b.circle(x, y, 17, INK, DARK, 4)
    b.text(214, 344, t('mer', 'sea'), 40, INK, weight=700)
    b.text(1052, 310, t('frontière', 'border'), 40, INK, weight=700)
    b.text(464, 156, t('vol contrôlé', 'controlled flight'), t(40, 32), INK, weight=700)
    b.text(398, 288, 'B, C, D', 34, INK, weight=700)
    b.text(712, 640, t('nuit', 'night'), 40, INK, weight=700)
    b.text(452, 670, t('jour, E et G', 'day, E and G'), 38, GREEN, weight=700)
    b.tag(772, 166, t('obligatoire', 'required'), '#ff8a96', 34)
    b.tag(772, 232, t('facultatif', 'optional'), GREEN, 34)


@diagram('PPL_AIRLAW_008')
def ppl_airlaw_008(b, t):
    """Vertical section: control in the controlled blocks, information and alerting everywhere, AFIS on some fields."""
    ground, control, field = 616, '#2d62ad', '#c3cedb'
    b.rect(30, 130, 1140, ground - 130, GREY, opacity=.35)
    b.rect(30, ground, 1140, 84, GROUND)
    for x, y, w, h, name, unit in ((30, 134, 1140, 76, t('LTA, voies aériennes :', 'LTA, airways:'), t('centre de contrôle', 'control centre')),
                                   (350, 228, 500, 140, 'TMA', t('approche', 'approach')), (470, 368, 260, ground - 368, 'CTR', t('tour', 'tower'))):
        b.rect(x, y, w, h, control, '#9cc4ff', 4, 8)
        if w == 1140:
            b.text(600, y + h / 2, f'{name} {unit}', 36, INK, weight=700)
        else:
            b.text(x + w / 2, y + 42, name, 36, '#cfe3ff', weight=700)
            b.text(x + w / 2, y + 92, unit, 42, INK, weight=700)
    b.rect(586, 540, 28, ground - 540, field)
    b.poly([(570, 512), (630, 512), (620, 542), (580, 542)], '#cfe3ff', DARK, 3)
    b.rect(84, 452, 216, ground - 452, GREEN, opacity=.45)
    b.rect(84, 452, 216, ground - 452, stroke=GREEN, width=5)
    b.text(192, 500, 'AFIS', 42, INK, weight=700)
    b.circle(192, 562, 7, INK)
    b.arrow(192, 562, 294, 562, INK, 4, size=16)
    b.text(240, 592, '3 NM', 30, INK, weight=700)
    b.text(192, 424, t('hauteur 2 000 ft', '2,000 ft height'), 32, GREEN, weight=700)
    b.lines(990, 414, t(('sans organisme :', 'auto-information'), ('no unit:', 'self-information')), 36, AMBER, weight=700)
    b.lines(990, 518, t(('123,500 MHz si aucune', 'fréquence publiée'), ('123.500 MHz if no', 'published frequency')), 30, AMBER, weight=600)
    for x in (192, 600, 990):
        b.rect(x - 74, ground + 4, 148, 12, field)
    for x, color, words in ((44, control, t('contrôle', 'control')), (226, GREEN, t('AFIS : pas de contrôle', 'AFIS: no control')),
                            (614, GREY, t('partout : information et alerte', 'everywhere: information, alerting'))):
        b.rect(x, 652, 32, 32, color, INK, 2, 5)
        b.text(x + 44, 668, words, 28, INK, 'start', 700)


@diagram('PPL_AIRLAW_009')
def ppl_airlaw_009(b, t):
    """Three lanes read from left to right: the aircraft in distress, the unit, everybody else."""
    def bubble(x, y, w, h, lines, color, size=28):
        b.rect(x, y - h / 2, w, h, PANEL, color, 4, 14)
        b.lines(x + w / 2, y, lines, size, INK, weight=700, gap=1.22)

    b.side_aeroplane(100, 190, .62, 0, RED)
    b.text(96, 248, t('en détresse', 'in distress'), 27, RED, weight=700)
    b.poly([(66, 318), (126, 318), (114, 352), (78, 352)], '#cfe3ff', DARK, 3)
    b.rect(84, 352, 24, 56, '#9cc4ff')
    b.text(96, 434, t('organisme', 'unit'), 27, '#9cc4ff', weight=700)
    b.side_aeroplane(100, 530, .62, 0, MUTED)
    b.text(96, 588, t('les autres', 'the others'), 27, MUTED, weight=700)
    bubble(190, 196, 200, 84, ('MAYDAY × 3',), RED, 30)
    bubble(726, 196, 144, 96, t(('fin de', 'détresse'), ('distress', 'over')), RED)
    bubble(398, 372, 92, 84, t(('reçu',), ('roger',)), BLUE)
    bubble(498, 372, 220, 132, t(('arrêtez toutes', 'transmissions,', 'MAYDAY'), ('stop', 'transmitting,', 'MAYDAY')), BLUE)
    bubble(878, 372, 144, 132, t(('trafic de', 'détresse', 'terminé'), ('distress', 'traffic', 'ended')), BLUE)
    b.rect(290, 488, 732, 92, GREY, radius=14, opacity=.55)
    b.rect(1022, 488, 144, 92, GREEN, radius=14)
    b.text(1094, 534, t('reprise', 'resume'), 32, DARK, weight=700)
    b.line(290, 240, 290, 600, RED, 8)
    b.line(1022, 438, 1022, 600, GREEN, 8)
    # Microphone crossed out
    b.rect(338, 502, 26, 40, INK, radius=13)
    b.curve([(328, 530), (332, 554), (370, 554), (374, 530)], INK, 5)
    b.line(351, 552, 351, 570, INK, 5)
    b.line(322, 572, 382, 498, RED, 7)
    # Headset
    b.curve([(846, 540), (846, 490), (926, 490), (926, 540)], INK, 7)
    for x in (836, 916):
        b.rect(x, 530, 20, 36, INK, radius=8)
    b.text(604, 534, t('silence et écoute', 'silent, listening'), 38, INK, weight=700)
    b.arrow(190, 656, 1160, 656, MUTED, 4, size=18)
    b.text(640, 684, t('temps', 'time'), 27, MUTED)


@diagram('PPL_AIRLAW_010')
def ppl_airlaw_010(b, t):
    """A local flight: what is on board, what may stay on the shelf of the club."""
    b.rect(30, 632, 1140, 68, GROUND)
    b.rect(110, 624, 540, 18, '#c3cedb', DARK, 2)
    b.line(140, 633, 620, 633, DARK, 3, '22 16')
    b.text(380, 670, t('retour au même aérodrome', 'back to the same aerodrome'), 30, INK, weight=700)
    b.curve([(150, 618), (84, 540), (60, 390), (110, 250), (240, 186), (390, 176), (540, 186), (664, 250), (706, 390), (680, 530), (612, 616)], CYAN, 7, head=30)
    b.side_aeroplane(384, 172, .82, 0, INK, gear=False)
    b.rect(140, 262, 490, 306, PANEL, BLUE, 5, 20)
    b.text(385, 302, t('à bord', 'on board'), 40, '#9cc4ff', weight=700)
    for i, words in enumerate((t('manuel de vol', 'flight manual'), t('cartes à jour', 'current charts'), t('signaux d’interception', 'interception signals'))):
        b.circle(184, 356 + i * 46, 8, '#9cc4ff')
        b.text(208, 356 + i * 46, words, 34, INK, 'start', 600)
    b.line(170, 484, 600, 484, '#3d5a7c', 3)
    b.text(385, 526, t('licence, médical, identité', 'licence, medical, ID'), 34, AMBER, weight=700)
    b.poly([(744, 336), (958, 214), (1172, 336)], '#3b4a5e', INK, 4)
    b.rect(768, 336, 380, 298, '#223449', INK, 4)
    b.text(958, 302, t('au club', 'at the club'), 36, INK, weight=700)
    b.text(958, 362, t('peuvent rester', 'may stay'), 34, INK, weight=700)
    for i, words in enumerate((t('immatriculation', 'registration'), t('CdN', 'CofA'), t('assurance', 'insurance'), t('carnet de route', 'journey log'),
                               t('radio, bruit', 'radio, noise'))):
        b.rect(806, 386 + i * 49, 304, 43, '#c3cedb', DARK, 2, 6)
        b.rect(806, 386 + i * 49, 16, 43, GREY, radius=6)
        b.text(966, 407 + i * 49, words, 30, DARK, weight=700)


@diagram('PPL_AIRLAW_011')
def ppl_airlaw_011(b, t):
    """Vertical section: visibility changes with altitude, distance from cloud with the class near the ground."""
    top, low, plateau = 236, 440, 397
    b.rect(30, 130, 1140, top - 130, PURPLE, opacity=.3)
    b.rect(30, top, 1140, low - top, BLUE, opacity=.24)
    b.poly([(30, 700), (30, low), (770, low), (890, plateau), (1170, plateau), (1170, 700)], '#c9a24a', opacity=.2)
    b.line(30, top, 1170, top, INK, 5)
    b.poly([(30, low), (770, low), (890, plateau), (1170, plateau)], stroke=AMBER, width=6, closed=False)
    b.terrain([(30, 690), (760, 690), (880, 484), (1170, 484)])
    b.text(1156, top - 26, 'FL 100', 34, INK, 'end', 700)
    b.text(120, 184, '8 km', 64, '#d3c8ff', weight=700)
    b.text(120, 338, '5 km', 64, '#9cc4ff', weight=700)
    b.cloud(440, 272)
    b.cloud(790, 350)
    b.side_aeroplane(440, 376, .5, 0, INK, gear=False)
    b.arrow(440, 322, 440, 296, AMBER, 5, size=15)
    b.arrow(440, 322, 440, 350, AMBER, 5, size=15)
    b.text(462, 322, t('1 000 ft', '1,000 ft'), 32, AMBER, 'start', 700)
    b.arrow(600, 372, 504, 372, AMBER, 5, size=18)
    b.arrow(600, 372, 702, 372, AMBER, 5, size=18)
    b.text(604, 404, t('1 500 m', '1,500 m'), 32, AMBER, weight=700)
    b.text(48, low - 24, t('3 000 ft AMSL', '3,000 ft AMSL'), 30, AMBER, 'start', 700)
    b.text(1160, plateau - 24, t('sol + 1 000 ft', 'ground + 1,000 ft'), 30, AMBER, 'end', 700)
    for x, width, colour, head, body in (
            (50, 336, '#9cc4ff', 'B, C, D, E', t(('visibilité 5 km', '1 500 m et 1 000 ft', 'des nuages'), ('visibility 5 km', '1,500 m and 1,000 ft', 'from cloud'))),
            (404, 356, GREEN, 'G', t(('hors des nuages,', 'sol en vue', 'visibilité 1 500 m si', 'Vi ≤ 140 kt, de jour'), ('clear of cloud,', 'surface in sight', 'visibility 1,500 m if', 'IAS ≤ 140 kt, by day')))):
        b.rect(x, low + 16, width, 218, PANEL, colour, 4, 14)
        b.text(x + width / 2, low + 48, head, 38, colour, weight=700)
        b.lines(x + width / 2, low + 148, body, 30, INK, weight=600, gap=1.22)


@diagram('PPL_AIRLAW_012')
def ppl_airlaw_012(b, t):
    """Plan view around our aeroplane: the sector of the other one tells who keeps clear."""
    cx, cy, r = 600, 402, 196
    for start, stop, colour in ((0, 110, RED), (110, 250, GREY), (250, 360, GREEN)):
        rim = [polar(r, start + (stop - start) * i / 30) for i in range(31)]
        b.poly([(cx, cy)] + [(cx + dx, cy + dy) for dx, dy in rim], colour, DARK, 3, opacity=.55)
    b.aeroplane(cx, cy, .72, 0, INK)
    b.text(cx + 116, cy - 96, t('je cède', 'I give way'), t(40, 34), INK, weight=700, halo='#5a2030')
    b.text(cx - 116, cy - 96, t('il cède', 'it gives way'), t(40, 32), INK, weight=700, halo='#1d4a33')
    b.lines(cx, cy + 126, t(('il dépasse,', 'il s’écarte'), ('it overtakes,', 'it keeps clear')), 32, INK, weight=700, gap=1.15)
    b.text(cx + 200, cy + 84, '110°', 32, INK, 'start', 700)
    b.text(cx - 200, cy + 84, '250°', 32, INK, 'end', 700)
    b.aeroplane(1050, 330, .62, -90, '#ff9aa6')
    b.arrow(984, 330, 838, 330, '#ff9aa6', 7, size=28)
    b.aeroplane(150, 330, .62, 90, GREEN)
    b.arrow(216, 330, 362, 330, GREEN, 7, size=28)
    b.aeroplane(cx, 656, .5, 0, '#c3cedb')
    b.curve([(648, 652), (752, 642), (836, 598), (872, 526)], '#c3cedb', 7, 28)
    b.text(884, 624, t('par la droite', 'on the right'), 34, '#c3cedb', 'start', 700)
    b.aeroplane(cx, 166, .42, 180, AMBER)
    b.curve([(cx - 10, 210), (cx - 30, 240), (cx - 78, 256)], AMBER, 7, 24)
    b.curve([(cx + 6, 334), (cx + 14, 290), (cx + 70, 262)], AMBER, 7, 24)
    b.text(652, 160, t('de face : chacun à droite', 'head-on: each to the right'), 34, AMBER, 'start', 700)


@diagram('PPL_AIRLAW_013')
def ppl_airlaw_013(b, t):
    """Four classes, one meeting: the lock tells about the clearance, the symbol what the controller does; both pilots look out."""
    def lock(x, y, closed):
        color = AMBER if closed else GREEN
        b.path(f'M{x - 15} {y - 6}V{y - 24}Q{x - 15} {y - 42} {x} {y - 42}Q{x + 15} {y - 42} {x + 15} {y - 24}V{y - 6 if closed else y - 20}', stroke=color, width=7)
        b.rect(x - 25, y - 8, 50, 40, color, radius=7)
        b.circle(x, y + 11, 6, DARK)

    rows = (('C', True, GREEN, t(('séparés',), ('separated',))), ('D', True, BLUE, t(('trafic signalé',), ('traffic reported',))),
            ('E', False, '#9cc4ff', t(('signalé', 'si possible'), ('reported', 'if practical'))), ('G', False, MUTED, t(('sur demande',), ('on request',))))
    for i, (letter, closed, color, words) in enumerate(rows):
        top = 130 + i * 128
        y = top + 60
        b.rect(30, top, 1140, 120, PANEL, EDGE, 2, 16)
        b.text(88, y, letter, 88, INK, weight=700)
        lock(184, y + 2, closed)
        b.lines(226, y, t(('clairance', '+ radio'), ('clearance', '+ radio')) if closed else t(('libre',), ('free',)), 34, AMBER if closed else GREEN, 'start', 700, gap=1.2)
        b.side_aeroplane(494, y - 14, .66, 0, INK, gear=False)
        b.text(462 if i else 494, y + 38, 'VFR', 30, INK, weight=700)
        if i:
            eye(b, 530, y + 38, CYAN, .62)
        b.side_aeroplane(1078, y - 14, '-.66 .66', 0, AMBER, gear=False)
        b.text(1046 if i else 1078, y + 38, 'IFR', 30, AMBER, weight=700)
        if i:
            eye(b, 1112, y + 38, CYAN, .62)
        if letter == 'C':
            b.rect(772, top + 8, 28, 104, GREEN, radius=5)
            b.text(668, y, words[0], 34, GREEN, weight=700)
            b.text(906, y, words[0], 34, GREEN, weight=700)
        else:
            b.path(f'M656 {y - 44}H916Q942 {y - 44} 942 {y - 18}V{y + 18}Q942 {y + 44} 916 {y + 44}H656Q630 {y + 44} 630 {y + 18}V{y - 18}Q630 {y - 44} 656 {y - 44}Z', stroke=color, width=5, dash=None if letter == 'D' else '14 10')
            b.lines(786, y, words, 36 if len(words) == 1 else 33, color, weight=700, gap=1.15)
    eye(b, 84, 672, CYAN, .8)
    b.text(134, 672, t('à vue : chacun surveille et applique les priorités', 'by sight: each looks out and follows the right-of-way rules'), 32, CYAN, 'start', 700)
