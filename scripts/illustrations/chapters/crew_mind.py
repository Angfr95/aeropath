"""Crew mind: memory, awareness, decision loop, personality layers, stress and automation levels."""
import math

from . import diagram
from .aerodromes_health import PALE_BLUE, SKIN, STEEL
from .board import AMBER, BLUE, CYAN, DARK, GREEN, INK, MUTED, ORANGE, PANEL, PURPLE, RED, polar

ROSE, HAIR, SHIRT, WOOD = '#ff9aa6', '#5a3a22', '#3f86e8', '#b98a5a'


def eye(b, x, y, scale=1):
    """Open eye, 120 pixels wide at scale 1."""
    with b.group(f'translate({x} {y}) scale({scale})'):
        b.path('M-60 0Q0-56 60 0Q0 52-60 0Z', INK, DARK, 3)
        b.circle(0, -1, 25, SHIRT, DARK, 3)
        b.circle(0, -1, 11, DARK)


@diagram('ATPL_040_112')
def pro_040_112(b, t):
    """Much comes in, five places in the middle, a whole library at the end: the narrow part is the centre."""
    axis = 410

    def doorway(x):
        """Open door seen from the near side: the information passes behind the near post."""
        b.poly([(x + 20, axis - 62), (x + 62, axis - 62), (x + 62, axis + 62), (x + 20, axis + 62)], '#8a6a2c', DARK, 2)
        b.circle(x + 54, axis + 34, 5, INK)
        b.poly([(x - 20, axis - 84), (x + 20, axis - 62), (x + 20, axis + 62), (x - 20, axis + 84)], '#0b1626', AMBER, 9)
        b.arrow(x - 48, axis, x + 84, axis, PALE_BLUE, 12, size=34)
        b.line(x - 20, axis - 84, x - 20, axis + 84, AMBER, 11)

    # Senses and the wide funnel, whose lower wall leaks
    eye(b, 92, 318, .95)
    with b.group(f'translate({92 - 1.15 * 682:.1f} {500 - 1.15 * 634:.1f}) scale(1.15)'):
        b.path('M648 634C640 586 712 576 716 622C718 648 690 652 686 672C682 698 650 696 652 672', SKIN, '#8a5a45', 5)
        b.path('M666 632C666 604 700 606 698 626C696 640 680 638 680 650', stroke='#8a5a45', width=5)
    mouth, neck, wide, narrow = 196, 400, 165, 30
    for y in (318, 500):
        for reach in (30, 48):
            b.curve([(134 + dx, y + dy) for dx, dy in (polar(reach, a) for a in range(55, 126, 10))], PALE_BLUE, 5)
    b.poly([(mouth, axis - wide), (neck, axis - narrow), (neck, axis + narrow), (mouth, axis + wide)], PALE_BLUE, opacity=.16)
    b.line(mouth, axis - wide, neck, axis - narrow, PALE_BLUE, 8)
    b.line(mouth, axis + wide, neck, axis + narrow, PALE_BLUE, 8, '34 26')
    for column in range(8):
        x = mouth + 16 + column * 25
        half = narrow + (wide - narrow) * (neck - x) / (neck - mouth) - 20
        count = int(half / 14)
        for k in range(-count, count + 1):
            b.circle(x + (k % 2) * 8, axis + k * half / max(1, count), 5, PALE_BLUE)
    for x, y in ((214, 604), (240, 578), (252, 622), (276, 560), (290, 604), (312, 532), (322, 578), (344, 520), (352, 556)):
        b.circle(x, y, 5, PALE_BLUE, opacity=.6)
    b.lines(290, 180, t(('Mémoire', 'sensorielle'), ('Sensory', 'memory')), 34, PALE_BLUE, weight=700, gap=1.15)
    # Library, drawn before the door that leads to it
    left, right, shelves = 938, 1166, (246, 342, 438, 534)
    b.rect(left, 232, right - left, 404, '#2a2350', PURPLE, 6, 8)
    for row, top in enumerate(shelves):
        x, i = left + 12, row * 3
        while x < right - 30:
            width, height = 13 + i * 7 % 10, 58 + i * 11 % 22
            b.rect(x, top + 88 - height, width, height, (PURPLE, '#8a78e0', '#d9d0ff', '#6b59c4')[i * 5 % 4 if i % 3 else 1], DARK, 1.5, 2)
            x, i = x + width + 2, i + 1
        b.rect(left, top + 88, right - left, 8, PURPLE)
    b.lines(1052, 162, t(('Mémoire', 'à long terme'), ('Long-term', 'memory')), 34, PURPLE, weight=700, gap=1.15)
    # Tray with five places
    cell, start = 46, 553
    for i in range(5):
        b.rect(start + i * cell, axis - 32, cell, 64, PANEL, INK, 4, 4)
        if i != 3:
            b.circle(start + (i + .5) * cell, axis, 14, PALE_BLUE)
    b.rect(start - 10, axis + 34, 5 * cell + 20, 10, INK, radius=5)
    b.lines(start + 80, 286, t(('Mémoire', 'de travail'), ('Working', 'memory')), 34, INK, weight=700, gap=1.15)
    doorway(456)
    doorway(834)
    b.text(470, 540, 'Attention', 32, AMBER, weight=700)
    b.lines(830, 540, t(('Répétition', 'et sens'), ('Rehearsal', 'and meaning')), 29, AMBER, weight=700, gap=1.15)
    b.curve([(930, 268), (854, 264), (788, 292), (764, 368)], PURPLE, 6, 26)
    b.text(812, 228, t('Rappel', 'Recall'), 32, PURPLE, weight=700)
    # Forgotten item
    drop = start + 3.5 * cell
    b.line(drop, axis + 56, drop, 588, MUTED, 5, '2 13')
    b.circle(drop, 598, 14, PALE_BLUE, opacity=.6)
    b.poly([(drop - 48, 616), (drop + 48, 616), (drop + 34, 682), (drop - 34, 682)], b.hatch(MUTED, 4, 13), MUTED, 5)
    b.text(drop - 66, 650, t('Oubli', 'Forgetting'), 32, MUTED, 'end', 700)


@diagram('ATPL_040_113')
def pro_040_113(b, t):
    """The bubble repeats the scene at the same scale with three outlines, and the cloud is missing."""
    width, height, top = 390, 280, 186
    scene, bubble = 36, 774
    ridge = [(196, 236), (262, 128), (292, 164), (330, 92), (390, 190)]
    strip = [(40, 262), (74, 222), (100, 222), (136, 262)]
    shape = 'M-60 23C-90 20-84-20-54-22C-50-56-8-60 6-36C34-60 66-38 62-12C92-10 94 20 66 23Z'
    with b.group(f'translate({scene} {top})', b.clip(f'<rect width="{width}" height="{height}" rx="14"/>')):
        b.rect(0, 0, width, height, '#2f5f8f')
        b.poly([(150, 280), *ridge, (390, 280)], '#5f6f80')
        b.poly([(330, 92), (311, 124), (324, 118), (334, 130), (346, 116), (353, 131)], INK)
        b.poly([(262, 128), (247, 152), (260, 146), (276, 145)], INK)
        b.path('M0 280V222Q120 206 240 232T390 236V280Z', '#5f7a3f')
        b.poly(strip, '#2c323a', INK, 2)
        b.line(88, 256, 87, 228, INK, 4, '9 7')
        b.side_aeroplane(118, 128, .62, 0, gear=False)
        b.cloud(256, 58, .85, '#eef3f8')
        b.arrow(24, 40, 104, 40, INK, 8, size=26)
    b.rect(scene, top, width, height, 'none', INK, 5, 14)
    b.text(scene + width / 2, 160, t('Réalité', 'Reality'), 36, INK, weight=700)
    # Staircase of the three levels, climbed by the arrow
    rise, foot, end = 74, 520, 754
    treads = (444, 524, 616)
    for i, (x, name) in enumerate(zip(treads, (('Percevoir', 'Perceive'), ('Comprendre', 'Understand'), ('Prévoir', 'Project')))):
        y = foot - (i + 1) * rise
        b.rect(x, y, end - x, rise, ('#1c3a56', '#234a6b', '#2b5b82')[i], CYAN, 3, 4)
        b.text(x + 14, y + rise / 2, t(*name), 31, INK, 'start', 700)
    level = [foot - (i + 1) * rise - 28 for i in range(3)]
    b.poly([(scene + width + 6, level[0]), (496, level[0]), (496, level[1]), (588, level[1]), (588, level[2]), (742, level[2])], stroke=CYAN, width=13, closed=False)
    b.poly([(772, level[2]), (736, level[2] - 19), (736, level[2] + 19)], CYAN)
    # Thought of the pilot
    b.rect(bubble, top, width, height, '#1b3350', PURPLE, 5, 50)
    with b.group(f'translate({bubble} {top})'):
        b.poly([(180, 262), *ridge[:-1], (366, 156)], stroke=INK, width=7, closed=False)
        b.poly(strip, stroke=INK, width=6)
        with b.group('translate(118 128) scale(.62)'):
            b.path('M-108-10C-70-16-46-18-30-20C-20-38 18-40 34-19C54-17 78-15 88-8Q93 1 88 9C76 17 40 20 10 20C-20 20-70 6-108-3ZM-108-8L-120-46Q-110-50-100-46L-78-13', stroke=INK, width=10)
        with b.group('translate(256 58) scale(.85)'):
            b.path(shape, stroke=RED, width=7, dash='3 13')
    b.lines(bubble + 106, top + 48, t(('Indice', 'écarté'), ('Cue', 'set aside')), 30, ROSE, weight=700, gap=1.1)
    b.text(bubble + width / 2, 160, t('Modèle mental', 'Mental model'), 36, PURPLE, weight=700)
    b.circle(1040, 490, 13, '#1b3350', PURPLE, 5)
    b.circle(1048, 520, 8, '#1b3350', PURPLE, 4)
    with b.group('translate(1072 598)'):
        b.path('M-72 104Q-66 54-8 50H28Q82 58 88 104Z', SHIRT, DARK, 3)
        b.path('M34 60V10C46-52-36-72-44-14L-43-2L-58 18L-45 24L-47 34L-42 38L-42 50Q-36 58-12 52V66Q12 76 34 60Z', SKIN, DARK, 3)
        b.path('M36 26C62-50 14-78-20-68C-42-62-50-40-45-20Q-28-34-8-34Q-2-8 12-2Q18 20 36 26Z', HAIR, DARK, 2)
        b.circle(-32, -6, 4.5, DARK)
        b.path('M4-66Q18-40 14-8', stroke=DARK, width=8)
        b.circle(12, 4, 15, '#2b4a6b', DARK, 3)
        b.path('M8 16Q-10 40-40 34', stroke=DARK, width=5)
    # Checking loop
    y, back = 610, scene + 150
    b.poly([(868, top + height + 8), (868, y), (back, y), (back, top + height + 34)], stroke=GREEN, width=13, closed=False)
    b.poly([(back, top + height + 6), (back - 19, top + height + 42), (back + 19, top + height + 42)], GREEN)
    b.text((back + 868) / 2, 650, t('Vérifier', 'Check'), 38, GREEN, weight=700)


@diagram('ATPL_040_114')
def pro_040_114(b, t):
    """Five steps 72 degrees apart, clockwise; the arrow that starts the loop again is the brightest."""
    cx, cy, ring, r = 560, 424, 228, 56
    spots = [(cx + dx, cy + dy) for dx, dy in (polar(ring, 72 * i) for i in range(5))]
    clear = math.degrees(2 * math.asin(r / 2 / ring)) + 3
    for i in range(5):
        last = i == 4
        path = [polar(ring, 72 * i + clear + (72 - 2 * clear) * k / 4) for k in range(5)]
        b.curve([(cx + dx, cy + dy) for dx, dy in path], AMBER if last else CYAN, 20 if last else 8, 48 if last else 28)
    for x, y in spots:
        b.circle(x, y, r, PANEL, INK, 5)
    b.aeroplane(cx, cy, 1.05, 45, STEEL)
    (x0, y0), (x1, y1), (x2, y2), (x3, y3), (x4, y4) = spots
    # Magnifying glass
    b.line(x0 + 8, y0 + 8, x0 + 30, y0 + 30, INK, 12)
    b.circle(x0 - 7, y0 - 7, 22, '#2b5b82', INK, 6)
    # Warning triangle
    b.poly([(x1, y1 - 34), (x1 + 36, y1 + 26), (x1 - 36, y1 + 26)], ORANGE, DARK, 3)
    b.line(x1, y1 - 12, x1, y1 + 6, DARK, 7)
    b.circle(x1, y1 + 17, 4.5, DARK)
    # Three ways out of one point
    for dx, dy in ((-30, -20), (0, -36), (30, -20)):
        b.arrow(x2, y2 + 32, x2 + dx, y2 + dy, INK, 6, size=20)
    b.circle(x2, y2 + 32, 6, INK)
    # Lever pushed along its slot
    b.rect(x3 - 34, y3 + 14, 68, 18, STEEL, DARK, 2, 8)
    b.line(x3 - 8, y3 + 20, x3 + 12, y3 - 22, INK, 9)
    b.rect(x3 - 4, y3 - 36, 34, 18, INK, radius=8)
    eye(b, x4, y4, .75)
    b.text(x0 + 74, y0 - 24, t('But et information', 'Aim and information'), 34, INK, 'start', 700)
    b.text(x1 + 72, y1, t('Risques', 'Risks'), 34, INK, 'start', 700)
    b.text(x2 + 72, y2 + 10, 'Options', 34, INK, 'start', 700)
    b.lines(x3 - 72, y3 + 6, t(('Décision', 'et action'), ('Decision', 'and action')), 34, INK, 'end', 700, 1.15)
    b.text(x4 - 72, y4, t('Revue', 'Review'), 34, INK, 'end', 700)
    b.lines(286, 206, t(('Les faits', 'ont changé ?'), ('Have the facts', 'changed?')), 36, AMBER, weight=700, gap=1.15)
    # Hourglass
    x, y = 1078, 400
    b.path(f'M{x - 42} {y - 70}C{x - 42} {y - 20} {x - 6} {y - 20} {x - 6} {y}C{x - 6} {y + 20} {x - 42} {y + 20} {x - 42} {y + 70}H{x + 42}C{x + 42} {y + 20} {x + 6} {y + 20} {x + 6} {y}C{x + 6} {y - 20} {x + 42} {y - 20} {x + 42} {y - 70}Z', PANEL, MUTED, 4)
    b.path(f'M{x - 33} {y - 34}C{x - 22} {y - 16} {x - 4} {y - 16} {x} {y + 4}C{x + 4} {y - 16} {x + 22} {y - 16} {x + 33} {y - 34}Z', MUTED)
    b.path(f'M{x - 38} {y + 68}Q{x - 34} {y + 46} {x} {y + 38}Q{x + 34} {y + 46} {x + 38} {y + 68}Z', MUTED)
    b.line(x, y, x, y + 40, MUTED, 3)
    for side in (-1, 1):
        b.line(x - 52, y + side * 74, x + 52, y + side * 74, MUTED, 10)
    b.lines(x, y + 126, t(('Temps', 'disponible'), ('Time', 'available')), 32, MUTED, weight=700, gap=1.15)


@diagram('ATPL_040_116')
def pro_040_116(b, t):
    """Onion cut in half: the scale on the right starts at the level of the core and ends at the level of the skin."""
    cx, cy, core, middle, skin, around = 480, 420, 108, 178, 246, 278

    def layer(r, fill):
        b.path(f'M{cx} {cy - 1.09 * r:.0f}C{cx + .16 * r:.0f} {cy - .99 * r:.0f} {cx + r} {cy - .86 * r:.0f} {cx + r} {cy}A{r} {r} 0 0 1 {cx - r} {cy}C{cx - r} {cy - .86 * r:.0f} {cx - .16 * r:.0f} {cy - .99 * r:.0f} {cx} {cy - 1.09 * r:.0f}Z', fill, DARK, 4)

    b.path(f'M{cx - around} {cy}A{around} {around} 0 1 1 {cx + around} {cy}A{around} {around} 0 1 1 {cx - around} {cy}', stroke=GREEN, width=6, dash='2 14')
    for lean in range(-3, 4):
        b.line(cx + 6 * lean, cy + skin - 2, cx + 11 * lean, cy + skin + 20 - abs(lean) * 2, '#d8bd85', 4)
    layer(skin, '#f0d9a8')
    layer(middle, '#c98a4b')
    layer(core, '#5a2d5c')
    b.text(cx, cy, t('Personnalité', 'Personality'), 30, INK, weight=700)
    b.text(cx, cy + 142, 'Attitudes', 34, DARK, weight=700)
    b.text(cx, cy + 206, t('Comportement', 'Behaviour'), 30, DARK, weight=700)
    # Environment acts on the two outer layers only
    for angle, stop in ((246, skin - 26), (270, middle - 26), (294, skin - 26)):
        (dx, dy), (ex, ey) = polar(around + 66, angle), polar(stop, angle)
        b.arrow(cx + dx, cy + dy, cx + ex, cy + ey, '#1fa35c', 14, size=38)
    b.text(36, 176, t('Environnement', 'Environment'), 34, GREEN, 'start', 700)
    # Scale of change
    axis, low, high = 930, cy, cy - 222
    for x, y, end in ((cx + core, low, axis - 22), (cx + 84, high, axis - 42)):
        b.line(x, y, end, y, DARK, 7)
        b.line(x, y, end, y, CYAN, 3)
        b.circle(x, y, 7, CYAN, DARK, 2)
    b.poly([(axis - 4, low), (axis + 4, low), (axis + 15, high + 34), (axis + 32, high + 34), (axis, high - 14), (axis - 32, high + 34), (axis - 15, high + 34)], CYAN)
    b.text(axis + 36, low, t('Change peu', 'Changes little'), 31, CYAN, 'start', 700)
    b.text(axis + 36, high, t('Change vite', 'Changes fast'), 31, CYAN, 'start', 700)
    # Only the skin is seen
    touch = [(cx + dx, cy + dy) for dx, dy in (polar(skin, a) for a in (106, 126))]
    b.poly([(868, 588), *touch], AMBER, opacity=.28)
    for point in touch:
        b.line(868, 588, *point, AMBER, 4)
    eye(b, 912, 588, 1.05)
    b.text(912, 664, t('Ce que l’on voit', 'What is seen'), 34, AMBER, weight=700)


@diagram('ATPL_040_117')
def pro_040_117(b, t):
    """Three unrelated stresses share one bucket, filled to three quarters of its height."""
    rim, bottom, left, right, slope = 344, 664, 300, 900, 50
    level = bottom - .75 * (bottom - rim)
    wall = lambda y: slope * (y - rim) / (bottom - rim)
    b.poly([(left, rim), (right, rim), (right - slope, bottom), (left + slope, bottom)], '#bfe0f5', opacity=.1)
    water = [(left + wall(level), level), (right - wall(level), level), (right - slope, bottom), (left + slope, bottom)]
    b.poly(water, '#1f56a8')
    for x, name in ((350, ('Physique', 'Physical')), (600, ('Physiologique', 'Physiological')), (850, ('Psychologique', 'Psychological'))):
        b.rect(x - 8, 312, 16, level - 308, BLUE)
        b.add(f'<ellipse cx="{x}" cy="{level:.0f}" rx="30" ry="7" fill="{PALE_BLUE}"/>')
        b.rect(x - 11, 244, 22, 50, STEEL, DARK, 2)
        b.rect(x - 18, 292, 36, 20, STEEL, DARK, 2, 4)
        b.line(x - 34, 268, x + 34, 268, INK, 11)
        b.circle(x, 210, 42, PANEL, INK, 4)
        b.text(x, 148, t(*name), 31, INK, weight=700)
    # Loudspeaker
    b.poly([(324, 200), (338, 200), (356, 184), (356, 236), (338, 220), (324, 220)], INK)
    for reach in (14, 26):
        b.curve([(356 + dx, 210 + dy) for dx, dy in (polar(reach, a) for a in range(50, 131, 10))], AMBER, 5)
    # Moon and bed
    b.path('M618 178A15 15 0 1 0 630 200A13 13 0 0 1 618 178Z', AMBER)
    b.path('M572 200V232M572 224H630M630 214V232', stroke=INK, width=6)
    b.rect(576, 206, 16, 11, INK, radius=4)
    b.path('M594 220V212Q612 204 630 216V220Z', PALE_BLUE)
    # Cracked house
    b.poly([(816, 210), (850, 180), (884, 210), (875, 210), (875, 238), (825, 238), (825, 210)], INK)
    b.path('M852 180L844 196L856 208L845 222L853 240', stroke=RED, width=5)
    # Bucket, brim and margin
    b.poly([(left, rim), (left + slope, bottom), (right - slope, bottom), (right, rim)], stroke=INK, width=9, closed=False)
    b.line(left - 34, rim, right + 10, rim, RED, 9)
    b.lines(left - 48, rim - 24, t(('Point', 'de rupture'), ('Break', 'point')), 34, ROSE, 'end', 700, 1.15)
    brace = right + 22
    b.path(f'M{brace} {rim + 8}q15 0 15 14V{(rim + level) / 2 - 12}q0 12 13 12q-13 0-13 12V{level - 18}q0 14-15 14', stroke=CYAN, width=6)
    b.text(brace + 40, (rim + level) / 2, t('Marge', 'Margin'), 38, CYAN, 'start', 700)
    # One more drop
    x, y = 476, 390
    b.path(f'M{x} {y - 28}C{x + 6} {y - 12} {x + 15} {y - 4} {x + 15} {y + 7}A15 15 0 0 1 {x - 15} {y + 7}C{x - 15} {y - 4} {x - 6} {y - 12} {x} {y - 28}Z', AMBER, DARK, 2)
    b.text(x, 460, t('Petit imprévu', 'Small upset'), 32, AMBER, weight=700)
    # Drain
    spout = right + 44
    b.path(f'M{right - 46} 616H{spout}V648', stroke=GREEN, width=24, cap='butt')
    b.rect(spout - 18, 640, 36, 16, GREEN, DARK, 2, 4)
    b.line(right + 2, 606, right + 2, 580, GREEN, 9)
    b.line(right - 22, 578, right + 26, 578, GREEN, 11)
    b.rect(spout - 7, 656, 14, 46, BLUE)
    b.lines(1076, 622, t(('Repos', 'et soutien'), ('Rest', 'and support')), 32, GREEN, weight=700, gap=1.15)


@diagram('ATPL_040_118')
def pro_040_118(b, t):
    """Down one rung at a time to understand, up one rung at a time once the path is safe again."""
    left, right, rungs = 356, 844, (276, 436, 596)
    for x in (left, right):
        b.rect(x - 11, 136, 22, 496, WOOD, DARK, 3, 8)
    names = ((t('Géré', 'Managed'), 'LNAV, VNAV'), (t('Sélecté', 'Selected'), 'HDG, ALT'), (t('Manuel', 'Manual'),))
    for y, words in zip(rungs, names):
        b.rect(left - 22, y, right - left + 44, 24, WOOD, DARK, 3, 8)
        b.lines(604, y - 58, words, 34, INK, weight=700, gap=1.2)
        b.side_aeroplane(778, y - 52, .46, 0, STEEL, gear=False)
    # Map screen with a curved route
    x, y = 434, rungs[0] - 60
    b.rect(x - 58, y - 46, 116, 92, '#0a1626', STEEL, 5, 10)
    route = [(x - 42, y + 30), (x - 16, y + 18), (x - 4, y - 8), (x + 14, y - 26), (x + 42, y - 28)]
    b.curve(route, '#ff7be0', 6)
    for point in route[::2]:
        b.circle(*point, 7, INK)
    # Two rotary selectors
    y = rungs[1] - 58
    for cx, turn in ((x - 32, -40), (x + 32, 35)):
        b.circle(cx, y, 29, '#2b4a6b', STEEL, 5)
        dx, dy = polar(22, turn)
        b.line(cx + dx * .2, y + dy * .2, cx + dx, y + dy, INK, 7)
    # Stick held by a hand
    y = rungs[2]
    b.path(f'M{x - 34} {y - 4}Q{x} {y - 34} {x + 34} {y - 4}Z', '#2b4a6b', STEEL, 3)
    b.line(x, y - 18, x, y - 110, STEEL, 16)
    b.rect(x - 14, y - 124, 28, 30, DARK, STEEL, 3, 8)
    b.line(x + 74, y - 34, x + 26, y - 62, SHIRT, 30)
    b.rect(x - 20, y - 94, 46, 48, SKIN, DARK, 3, 14)
    for k in range(1, 4):
        b.line(x - 18, y - 94 + 12 * k, x + 4, y - 94 + 12 * k, '#8a5a45', 3)
    # Rung by rung
    for upper, lower in zip(rungs, rungs[1:]):
        b.curve([(left - 34, upper + 18), (left - 84, upper + 60), (left - 84, lower - 48), (left - 30, lower + 6)], ORANGE, 14, 40)
        b.curve([(right + 34, lower + 6), (right + 84, lower - 36), (right + 84, upper + 72), (right + 30, upper + 18)], GREEN, 14, 40)
    b.lines(134, 436, t(('Je ne', 'comprends', 'plus'), ('I no', 'longer', 'understand')), 34, ORANGE, weight=700, gap=1.2)
    b.lines(1060, 436, t(('Trajectoire', 'rétablie'), ('Flight path', 'restored')), 34, GREEN, weight=700, gap=1.2)
    # One pilot keeps watch at the foot, whatever the rung
    b.rect(left - 60, 636, right - left + 120, 62, PANEL, CYAN, 4, 14)
    eye(b, 390, 667, .72)
    b.text(628, 667, t('Un pilote surveille', 'One pilot monitors'), 36, CYAN, weight=700)
