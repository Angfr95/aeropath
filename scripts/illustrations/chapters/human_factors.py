"""Human performance: oxygen, balance, vision, fitness, errors, stress, and the threats of a flight."""
from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, GREEN, GREY, INK, MUTED, ORANGE, PANEL, RED, polar


@diagram('PPL_HP_001')
def ppl_hp_001(b, t):
    """The oxygen slice keeps its share of a column that gets shorter."""
    base, scale = 634, .43
    tops = []
    for x, pressure, partial, place in ((230, 1013, 213, t('Niveau de la mer', 'Sea level')), (540, 700, 147, t('10 000 ft', '10,000 ft')), (850, 500, 105, t('18 000 ft', '18,000 ft'))):
        height, slice_ = pressure * scale, partial * scale
        b.rect(x - 85, base - height, 170, height, '#c3cedb', radius=6)
        b.rect(x - 85, base - slice_, 170, slice_, BLUE)
        b.text(x, base - slice_ / 2, 'O₂ 21 %' if t(1, 0) else 'O₂ 21%', 30, INK, weight=700)
        b.text(x, base - height - 26, f'{pressure:,} hPa'.replace(',', t(' ', ',')), 32, INK, weight=700)
        b.text(x + 97, base - slice_ / 2, f'{partial} hPa', 32, CYAN, 'start', 700)
        b.text(x, base + 34, place, 30, AMBER, weight=700)
        tops.append((x, base - slice_))
    b.lines(230, 400, t(('azote', 'et autres'), ('nitrogen', 'and others')), 28, DARK, weight=600)
    b.arrow(330, tops[0][1] - 6, 748, tops[2][1] - 17, CYAN, 4, size=20)
    b.lines(1055, 470, t(('Pression', 'partielle', 'd’O₂'), ('O₂ partial', 'pressure')), 30, CYAN, weight=700, gap=1.2)


@diagram('PPL_HP_002')
def ppl_hp_002(b, t):
    """An open lane for what is automatic, a funnel that lets one conscious task through at a time."""
    b.rect(50, 176, 1100, 108, GREEN, radius=20, opacity=.2)
    for y in (176, 284):
        b.line(50, y, 1150, y, GREEN, 5)
    b.text(600, 150, t('automatique : presque pas d’attention', 'automatic: hardly any attention'), 32, GREEN, weight=700)
    b.tag(330, 230, t('tenir le palier', 'holding level'), GREEN, 36)
    b.arrow(530, 230, 1130, 230, GREEN, 8, size=28)
    b.poly([(50, 392), (520, 392), (650, 470), (1150, 470), (1150, 566), (650, 566), (520, 644), (50, 644)], AMBER, opacity=.16)
    b.poly([(50, 392), (520, 392), (650, 470), (1150, 470)], stroke=AMBER, width=5, closed=False)
    b.poly([(50, 644), (520, 644), (650, 566), (1150, 566)], stroke=AMBER, width=5, closed=False)
    b.text(600, 344, t('conscient : une seule tâche à la fois', 'conscious: one task at a time'), 32, AMBER, weight=700)
    for x, y, french, english in ((170, 450, 'radio', 'radio'), (390, 450, 'météo', 'weather'), (170, 584, 'carburant', 'fuel'), (390, 584, 'trafic', 'traffic')):
        b.tag(x, y, t(french, english), MUTED, 34)
    b.tag(820, 518, 'navigation', AMBER, 36)
    b.arrow(960, 518, 1130, 518, AMBER, 8, size=28)
    b.text(280, 674, t('en attente', 'waiting'), 30, MUTED, weight=600)


@diagram('PPL_HP_003')
def ppl_hp_003(b, t):
    """Ten thousand feet separates the two reflexes; carbon monoxide stays apart."""
    b.rect(120, 138, 1044, 192, ORANGE, radius=16, opacity=.2)
    b.rect(120, 368, 1044, 172, GREEN, radius=16, opacity=.18)
    b.arrow(74, 540, 74, 140, MUTED, 5, size=24)
    b.line(36, 349, 1164, 349, INK, 7)
    b.tag(232, 349, t('10 000 ft', '10,000 ft'), INK, 32)
    b.text(150, 206, t('Hypoxie d’abord', 'Hypoxia first'), 44, ORANGE, 'start', 700)
    b.text(150, 268, t('Au-dessus', 'Above'), 28, INK, 'start')
    # Oxygen mask
    b.curve([(672, 196), (650, 170), (634, 160)], MUTED, 5)
    b.curve([(748, 196), (770, 170), (786, 160)], MUTED, 5)
    b.path('M670 196Q710 158 750 196L738 240Q710 264 682 240Z', AMBER)
    b.circle(710, 214, 11, DARK)
    b.curve([(710, 252), (712, 268), (742, 268), (790, 262)], MUTED, 9)
    b.text(710, 302, t('oxygène', 'oxygen'), 30, AMBER, weight=700)
    b.side_aeroplane(968, 200, .74, -14)
    b.arrow(1090, 164, 1090, 270, AMBER, 9, size=30)
    b.text(990, 302, t('descendre', 'descend'), 30, AMBER, weight=700)
    b.text(150, 434, t('Hyperventilation probable', 'Hyperventilation likely'), 40, GREEN, 'start', 700)
    b.text(150, 492, t('Au-dessous', 'Below'), 28, INK, 'start')
    # Somebody talking
    b.circle(772, 418, 28, INK)
    b.path('M722 502Q726 454 772 454Q818 454 822 502Z', INK)
    b.path('M842 400H928Q940 400 940 412V442Q940 454 928 454H866L842 470L848 450Q836 448 836 436V412Q836 400 842 400Z', PANEL, INK, 3)
    for y, end in ((418, 922), (436, 900)):
        b.line(854, y, end, y, INK, 4)
    b.lines(1056, 454, t(('respirer', 'lentement,', 'parler'), ('breathe', 'slowly,', 'talk')), 30, GREEN, weight=700, gap=1.2)
    b.rect(36, 568, 1128, 124, PANEL, MUTED, 3, 16)
    b.text(64, 604, t('Maux de tête à plusieurs, chauffage en marche : CO', 'Several people with a headache, heater on: CO'), 30, INK, 'start', 700)
    for x, french, english in ((150, 'couper', 'heater off'), (440, 'aérer', 'fresh air'), (740, 'se poser', 'land')):
        b.text(x, 658, t(french, english), 32, RED, weight=700)
    b.arrow(262, 658, 344, 658, MUTED, 5)
    b.arrow(536, 658, 640, 658, MUTED, 5)


@diagram('PPL_HP_004')
def ppl_hp_004(b, t):
    """Wall, fluid and hairs of one canal, seen from above, in three moments of a right turn."""
    b.text(980, 146, t('Ce que l’on ressent', 'What is felt'), 28, MUTED, weight=600)
    b.text(230, 146, t('Ce que fait l’avion', 'What the aircraft does'), 28, MUTED, weight=600)
    rows = ((236, True, False, -1, ('Début du virage', 'à droite'), ('Right turn', 'starts'), ('Virage à droite', 'Right turn'), GREEN),
            (420, True, True, 0, ('Même virage,', 'après 10 à 20 s'), ('Same turn,', 'after 10 to 20 s'), ('Rien', 'Nothing'), AMBER),
            (604, False, True, 1, ('Ailes à plat',), ('Wings level',), ('Virage à gauche', 'Left turn'), RED))
    for number, (y, wall, fluid, bend, french, english, felt, colour) in enumerate(rows, 1):
        x = 600
        b.marker(66, y, str(number), INK, r=26)
        b.lines(118, y, t(french, english), 32, INK, 'start', 700)
        b.circle(x, y, 74, '#2c62b8', INK, 6)
        b.circle(x, y, 32, '#10203a', INK, 5)
        b.curve([(x, y - 34), (x + 5 * bend, y - 52), (x + 22 * bend, y - 68)], AMBER, 9)
        if wall:
            b.curve([(x + dx, y + dy) for dx, dy in (polar(92, a) for a in range(28, 141, 14))], INK, 7, 24)
        if fluid:
            b.curve([(x + dx, y + dy) for dx, dy in (polar(53, a) for a in range(110, 251, 14))], CYAN, 6, 22)
        b.text(980, y, t(*felt), 40, colour, weight=700)
    b.callout(452, 192, t('cils', 'hairs'), (580, 178), AMBER, 28)
    b.callout(430, 604, t('liquide', 'fluid'), (546, 604), CYAN, 28)
    b.callout(770, 330, t('paroi', 'wall'), (672, 268), INK, 28)


@diagram('PPL_HP_005')
def ppl_hp_005(b, t):
    """The illusion and the path flown go opposite ways round the three-degree path."""
    ground, start, threshold = 612, (170, 226), 800
    b.terrain([(20, ground), (1180, ground)])
    b.rect(threshold, ground - 5, 340, 16, '#c3cedb')
    b.curve([start, (420, 262), (660, 344), (860, 470), (1050, ground - 8)], ORANGE, 6, 24, '18 12')
    b.curve([start, (336, 380), (450, 520), (560, ground - 4)], RED, 6, 24, '18 12')
    b.arrow(*start, threshold, ground - 6, GREEN, 8, size=26)
    b.side_aeroplane(130, 200, .8, -14)
    b.tag(520, 440, t('plan de 3°', '3° path'), GREEN, 32)
    b.text(1160, 176, t('Se croit trop bas : vole trop haut', 'Feels too low: flies too high'), 34, ORANGE, 'end', 700)
    b.text(1160, 226, t('piste descendante ou large', 'downslope or wide runway'), 30, ORANGE, 'end')
    b.lines(36, 440, t(('Se croit trop haut :', 'vole trop bas'), ('Feels too high:', 'flies too low')), 33, RED, 'start', 700)
    b.lines(36, 540, t(('piste montante ou étroite,', 'trou noir, brume'), ('upslope or narrow runway,', 'black hole, haze')), 28, RED, 'start')
    b.text(970, 652, t('piste', 'runway'), 30, INK)


@diagram('PPL_HP_006')
def ppl_hp_006(b, t):
    """Four waiting times drawn to the same scale."""
    per_hour, left = 17.4, 150
    rows = ((8, 'Dernier verre d’alcool', 'Last alcoholic drink'), (12, 'Anesthésie locale', 'Local anaesthetic'),
            (24, 'Plongée, don du sang', 'Diving, blood donation'), (48, 'Anesthésie générale', 'General anaesthetic'))
    for i, (hours, french, english) in enumerate(rows):
        y = 162 + i * 138
        b.text(left, y, t(french, english), 32, INK, 'start', 600)
        b.rect(left, y + 28, hours * per_hour, 50, BLUE, radius=6)
        b.text(left + hours * per_hour + 18, y + 53, f'{hours} h', 48, AMBER, 'start', 700)
    b.text(430, 215, t('et moins de 0,20 g/L (France)', 'and below 0.20 g/L (France)'), 32, RED, 'start', 700)
    # Glass, syringe, diving cylinder, hospital bed
    b.path('M58 160H110Q110 204 84 204Q58 204 58 160Z', '#dbe6f2')
    b.path('M61 180H107Q104 204 84 204Q64 204 61 180Z', RED)
    b.line(84, 204, 84, 236, '#dbe6f2', 5)
    b.line(66, 238, 102, 238, '#dbe6f2', 6)
    with b.group('translate(84 340) rotate(45)'):
        b.rect(-11, -26, 22, 46, '#dbe6f2', radius=4)
        b.line(0, 20, 0, 44, MUTED, 4)
        b.line(0, -26, 0, -42, MUTED, 6)
        b.line(-13, -44, 13, -44, MUTED, 6)
    b.rect(66, 448, 36, 64, AMBER, radius=14)
    b.rect(77, 434, 14, 14, MUTED)
    b.line(70, 438, 98, 438, MUTED, 6)
    b.line(44, 600, 44, 652, '#dbe6f2', 6)
    b.line(126, 624, 126, 652, '#dbe6f2', 6)
    b.rect(44, 624, 82, 14, '#dbe6f2', radius=4)
    b.circle(62, 612, 9, AMBER)
    b.rect(74, 608, 48, 15, BLUE, radius=7)


@diagram('PPL_HP_007')
def ppl_hp_007(b, t):
    """Two questions sort any unsafe act into one of four families."""
    def question(x, y, half, rows, colour):
        b.poly([(x - half, y), (x - half + 34, y - 62), (x + half - 34, y - 62), (x + half, y), (x + half - 34, y + 62), (x - half + 34, y + 62)], PANEL, colour, 4)
        b.lines(x, y, rows, 30, INK, weight=600)

    def branch(points, word, x, y):
        b.poly(points[:-1], stroke=MUTED, width=5, closed=False)
        b.arrow(*points[-2], *points[-1], MUTED, 5, size=22)
        b.text(x, y, word, 30, AMBER, weight=700)

    no, yes = t(('NON', 'OUI'), ('NO', 'YES'))
    branch([(320, 208), (168, 208), (168, 536)], no, 244, 180)
    b.poly([(168, 430), (456, 430)], stroke=MUTED, width=5, closed=False)
    b.arrow(456, 430, 456, 536, MUTED, 5, size=22)
    branch([(880, 208), (886, 208), (886, 318)], yes, 932, 262)
    branch([(676, 382), (640, 382), (640, 536)], no, 600, 440)
    branch([(1096, 382), (1132, 382), (1132, 536)], yes, 1090, 480)
    question(600, 208, 286, t(('L’action faite était-elle', 'celle voulue ?'), ('Was the action done', 'the intended one?')), BLUE)
    question(886, 382, 214, t(('Une règle connue', 'a-t-elle été écartée ?'), ('Was a known rule', 'set aside?')), ORANGE)
    cards = ((168, ('RATÉ', 'SLIP'), ('un autre geste', 'another movement'), CYAN), (456, ('LAPSUS', 'LAPSE'), ('une étape oubliée', 'a step forgotten'), CYAN),
             (744, ('FAUTE', 'MISTAKE'), ('plan inadapté', 'unsuitable plan'), ORANGE), (1032, ('VIOLATION', 'VIOLATION'), ('écart volontaire', 'deliberate departure'), RED))
    for x, name, meaning, colour in cards:
        b.rect(x - 134, 540, 268, 140, PANEL, colour, 4, 14)
        b.text(x, 588, t(*name), 38, colour, weight=700)
        b.text(x, 640, t(*meaning), 27, INK)


@diagram('PPL_HP_008')
def ppl_hp_008(b, t):
    """Resistance looks high on the plateau while the reserves run out."""
    left, alarm, collapse, right, top, bottom, normal = 100, 300, 800, 1160, 142, 640, 420
    for start, end, colour, french, english, number in ((left, alarm, AMBER, 'Alarme', 'Alarm', 1), (alarm, collapse, BLUE, 'Résistance', 'Resistance', 2), (collapse, right, RED, 'Épuisement', 'Exhaustion', 3)):
        b.rect(start, top, end - start, bottom - top, colour, opacity=.2)
        b.text((start + end) / 2, 176, f'{number}  {t(french, english)}', 34, INK, weight=700)
    b.arrow(left, bottom, right + 14, bottom, INK, 4)
    b.arrow(left, bottom, left, top - 6, INK, 4)
    b.text(right - 4, 672, t('Temps', 'Time'), 28, INK, 'end')
    b.text(62, 390, t('Résistance de l’organisme', 'Body’s resistance'), 28, INK, turn=-90)
    b.line(left, normal, right, normal, MUTED, 4, '14 10')
    b.text(right - 14, normal + 28, t('Niveau normal', 'Normal level'), 28, MUTED, 'end')
    b.poly([(alarm + 10, 480), (collapse, 604), (collapse, 622), (alarm + 10, 622)], GREY)
    b.text(alarm + 34, 590, t('Réserves en baisse', 'Reserves falling'), 32, INK, 'start', 700)
    b.curve([(left, normal), (140, 440), (186, 530), (232, 480), (290, 330), (350, 268), (450, 256), (600, 258), (730, 268), (800, 310), (856, 430), (930, 540), (1040, 596), (1130, 606)], AMBER, 9)
    b.curve([(748, 262), (850, 252), (940, 300), (980, normal - 6)], GREEN, 7, 26)
    b.text(990, 262, t('Repos', 'Rest'), 34, GREEN, weight=700)


@diagram('PPL_OP_006')
def ppl_op_006(b, t):
    """Each barrier cuts the arrow that leads to the next, more serious card."""
    cards = ((AMBER, ('MENACE', 'THREAT'), ('hors de l’influence du pilote', 'beyond the pilot’s influence')),
             (ORANGE, ('ERREUR', 'ERROR'), ('action ou oubli du pilote', 'pilot’s action or omission')),
             (RED, ('ÉTAT INDÉSIRABLE', 'UNDESIRED STATE'), ('marge réduite, récupérable', 'reduced margin, recoverable')),
             ('#d8344c', ('ISSUE', 'OUTCOME'), ('incident ou accident', 'incident or accident')))
    barriers = ((('Anticiper', 'Anticipate'), ('briefing', 'briefing')), (('Détecter', 'Detect'), ('check-list, recoupement', 'checklist, cross-check')),
                (('Rétablir la trajectoire', 'Restore the flight path'), ('remise de gaz', 'go-around')))
    for i, (colour, name, meaning) in enumerate(cards):
        y = 136 + i * 146
        b.rect(40, y, 540, 92, PANEL, colour, 4, 14)
        b.rect(40, y, 16, 92, colour, radius=8)
        b.text(82, y + 30, t(*name), 32, colour if i < 3 else '#ff8f9c', 'start', 700)
        b.text(82, y + 67, t(*meaning), 28, INK, 'start')
    for i, (act, means) in enumerate(barriers):
        y = 228 + i * 146
        b.arrow(310, y + 2, 310, y + 52, MUTED, 8, size=24)
        b.line(190, y + 24, 640, y + 24, GREEN, 9)
        b.text(664, y + 10, t(*act), 36, GREEN, 'start', 700)
        b.text(664, y + 50, t(*means), 28, INK, 'start')
