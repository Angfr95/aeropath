"""Principles of flight: sections, forces, stability and propeller."""
from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, GREEN, INK, MUTED, RED, polar, section


@diagram('PPL_POF_004')
def ppl_pof_004(b, t):
    """The same cambered section at two angles of attack: suction does most of the work, and moves to the nose."""
    # Suction arrows as (fraction of the chord, length); they always outweigh the overpressure below.
    rows = ((262, 4, ((.10, 46), (.22, 58), (.34, 58), (.60, 46), (.74, 34)), 28, .45),
            (512, 14, ((.03, 92), (.09, 84), (.15, 70), (.21, 58), (.44, 34)), 40, .30))
    for y, angle, suction, pressure, centre in rows:
        place = b.aerofoil(470, y, 520, angle)
        above = lambda along, gap=.012: place(along, section(along)[1] + gap)
        b.line(*place(-.07), *place(1.07), AMBER, 3, dash='12 8')
        for along, length in suction:
            root = above(along)
            b.arrow(*root, root[0] - (.12 if angle > 10 else .04) * length, root[1] - length, CYAN, 5, size=14)
        for along in (.35, .55, .75):
            b.arrow(*place(along, -.045 - pressure / 520), *place(along, -.045), MUTED, 4, size=12)
        stop = place(-.004, 0) if angle < 10 else place(.045, -.038)
        b.circle(*stop, 10, RED, INK, 2)
        foot, top = place(centre, 0), above(centre)
        b.arrow(*foot, top[0], top[1] - (92 if angle > 10 else 78), GREEN, 9, size=24)
        b.circle(*foot, 8, GREEN, INK, 2)
        b.tag(1000, y - 74, t(f'Incidence {angle}°', f'Angle of attack {angle}°'), AMBER, 28)
        if angle < 10:
            b.callout(150, y - 92, t('Point d’arrêt', 'Stagnation point'), stop, RED, 27)
            b.callout(556, y + 92, t('Centre de poussée', 'Centre of pressure'), foot, GREEN, 27, 'start')
            b.callout(985, y + 27, t('Corde', 'Chord line'), place(1.05), AMBER, 27)
        else:
            tip = above(.09)
            b.callout(290, y - 168, t('Dépression', 'Suction'), (tip[0] - 8, tip[1] - 62), CYAN, 27)
            b.callout(990, y + 132, t('Surpression', 'Overpressure'), place(.75, -.105), MUTED, 27)
    for dy in (-26, 0, 26):
        b.arrow(40, 430 + dy, 200, 430 + dy, BLUE, 5)
    b.text(120, 492, t('Vent relatif', 'Relative airflow'), 26, BLUE, weight=600)


@diagram('PPL_POF_001')
def ppl_pof_001(b, t):
    """Two pairs of equal and opposite arrows on one aeroplane; the vertical pair is the longer one."""
    x, y = 600, 410
    b.arrow(x, y - 40, x, 176, CYAN, 16, size=50)
    b.arrow(x, y + 40, x, 644, AMBER, 16, size=50)
    b.arrow(x + 170, y, x + 330, y, GREEN, 16, size=50)
    b.arrow(x - 190, y, x - 350, y, RED, 16, size=50)
    b.side_aeroplane(x, y, 1.6, 0, INK, gear=False)
    b.text(x + 40, 196, t('portance', 'lift'), 42, CYAN, 'start', 700)
    b.text(x + 40, 634, t('poids', 'weight'), 42, AMBER, 'start', 700)
    b.text(x + 250, y - 52, t('traction', 'thrust'), 42, GREEN, weight=700)
    b.text(x - 270, y - 52, t('traînée', 'drag'), 42, RED, weight=700)
    b.lines(228, 208, t(('portance = poids :', 'altitude constante'), ('lift = weight:', 'constant altitude')), 32, INK, weight=600, gap=1.25)
    b.lines(228, 600, t(('traction = traînée :', 'vitesse constante'), ('thrust = drag:', 'constant speed')), 32, INK, weight=600, gap=1.25)


@diagram('PPL_POF_003')
def ppl_pof_003(b, t):
    """The extra lift of a gust acts at the neutral point: its side of the centre of gravity decides."""
    for x, ahead, color, verdict, effect in ((300, True, GREEN, t('stable', 'stable'), t('le nez redescend', 'the nose comes down')),
                                             (900, False, RED, t('instable', 'unstable'), t('le nez monte encore', 'the nose rises further'))):
        y = 400
        b.side_aeroplane(x, y, 1.9, 0, '#8fa3b8', gear=False)
        gravity, neutral = (x + 52, x - 26) if ahead else (x - 26, x + 52)
        b.arrow(neutral, y - 12, neutral, 214, CYAN, 12, size=40)
        b.circle(neutral, y, 15, CYAN, DARK, 3)
        b.circle(gravity, y, 19, AMBER, DARK, 3)
        b.text(neutral + (-24 if ahead else 24), 236, t('portance +', 'extra lift'), 32, CYAN, 'end' if ahead else 'start', 700)
        b.callout(neutral + (-86 if ahead else 92), 492, t('foyer', 'neutral point'), (neutral, y + 14), CYAN, 30)
        b.callout(gravity + (70 if ahead else -70), 492, t('CG', 'CG'), (gravity, y + 18), AMBER, 34)
        turn = [(x + dx, y + dy) for dx, dy in (polar(232, a) for a in (range(72, 109, 6) if ahead else range(108, 71, -6)))]
        b.curve(turn, color, 9, head=32)
        b.text(x, 586, verdict, 50, color, weight=700)
        b.text(x, 644, effect, 34, INK, weight=600)
    b.line(600, 150, 600, 680, '#2c4560', 3)
