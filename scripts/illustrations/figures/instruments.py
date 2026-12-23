"""Cockpit instruments read by the candidate. Each function returns the natural size it used."""
import math
from .pen import AMBER, GREEN, INK, MUTED, polar

FACE, YELLOW = '#0b1016', '#ffd84d'


def _case(pen, radius=250):
    pen.circle(0, 0, radius + 22, '#2b3846', '#5a7086', 3)
    pen.circle(0, 0, radius, FACE, '#05080c', 3)


def _card(pen, top, radius=244, letters=True, size=36):
    """Compass card whose value `top` stands under the index."""
    for degree in range(0, 360, 5):
        angle = degree - top
        length = 26 if degree % 30 == 0 else 20 if degree % 10 == 0 else 11
        pen.line(*polar(radius, angle), *polar(radius - length, angle), INK, 3.5 if degree % 10 == 0 else 2, cap='butt')
        if degree % 30 == 0:
            label = {0: 'N', 90: 'E', 180: 'S', 270: 'W'}.get(degree, str(degree // 10)) if letters else str(degree // 10)
            pen.text(*polar(radius - 48, angle), label, size, INK, weight=700, turn=angle % 360)


def _index(pen, radius=250, color=AMBER):
    pen.poly([(-15, -radius - 18), (15, -radius - 18), (0, -radius + 10)], color, FACE, 2)


def _needle(pen, angle, color, tip, tail, double=False):
    """Direction needle: the arrowhead shows the station."""
    with pen.group(f'rotate({angle:.1f})'):
        for offset in ((-7, 7) if double else (0,)):
            pen.line(offset, -tip + 30, offset, tail, color, 5 if double else 8, cap='butt')
        pen.poly([(0, -tip), (-20, -tip + 38), (20, -tip + 38)], color)
        pen.line(-14, tail, 14, tail, color, 5)


def vor(pen, p, t):
    _case(pen)
    _card(pen, p['obs'])
    _index(pen)
    pen.circle(0, 0, 160, 'none', '#33485c', 2)
    side = -1 if p['dev'] > 0 else 1
    flag = p['flag']
    if flag == 'OFF':
        pen.rect(side * 84 - 40, 40, 80, 42, '#d7263d', INK, 2, 4)
        pen.text(side * 84, 61, 'OFF', 28, INK, weight=700)
    else:
        up = flag == 'TO'
        tip, base = (30, 58) if up else (94, 66)
        pen.poly([(side * 84, tip), (side * 84 - 20, base), (side * 84 + 20, base)], INK)
        pen.text(side * 84, 84 if up else 42, flag, 28, INK, weight=700)
    pen.circle(0, 0, 13, 'none', INK, 3)
    for i in range(1, 6):
        for sign in (-1, 1):
            pen.circle(sign * i * 24, 0, 5.5, INK)
    x = p['dev'] / 2 * 24
    pen.line(x, -108, x, 108, YELLOW, 8)
    pen.text(0, 318, t(f'OBS réglé sur {p["obs"]:03d}°', f'OBS set to {p["obs"]:03d}°'), 32, MUTED)
    return 560, 660


def rbi(pen, p, t):
    _case(pen)
    _card(pen, 0, letters=False)
    _index(pen)
    pen.aeroplane(0, 0, .75, 0, '#3d5266')
    _needle(pen, p['rb'], YELLOW, 185, 170)
    pen.circle(0, 0, 11, INK)
    return 560, 560


def rmi(pen, p, t):
    _case(pen)
    _card(pen, p['hdg'])
    _index(pen)
    pen.aeroplane(0, 0, .55, 0, '#3d5266')
    legend = []
    if p.get('vor') is not None:
        _needle(pen, p['vor'] - p['hdg'], GREEN, 182, 172, double=True)
        legend.append((GREEN, True, t('double : VOR', 'double: VOR')))
    if p.get('adf') is not None:
        _needle(pen, p['adf'] - p['hdg'], YELLOW, 182, 172)
        legend.insert(0, (YELLOW, False, t('simple : ADF', 'single: ADF')))
    pen.circle(0, 0, 11, INK)
    for i, (color, double, label) in enumerate(legend):
        x = (i - (len(legend) - 1) / 2) * 270
        for offset in ((-6, 6) if double else (0,)):
            pen.line(x - 118, 318 + offset, x - 66, 318 + offset, color, 4 if double else 7, cap='butt')
        pen.text(x - 52, 318, label, 29, MUTED, 'start')
    return 560, 660


def asi(pen, p, t):
    _case(pen)
    top = -(-(p['vne'] + 15) // 20) * 20
    angle = lambda knots: 20 + (knots - 20) / (top - 20) * 320
    for knots in range(20, top + 1, 5):
        length = 26 if knots % 20 == 0 else 19 if knots % 10 == 0 else 11
        pen.line(*polar(216, angle(knots)), *polar(216 - length, angle(knots)), INK, 3 if knots % 10 == 0 else 2, cap='butt')
    pen.arc(237, angle(p['vs1']), angle(p['vno']), '#2fbf62', 14)
    pen.arc(237, angle(p['vno']), angle(p['vne']), '#ffcf33', 14)
    pen.arc(222, angle(p['vs0']), angle(p['vfe']), '#ffffff', 11)
    pen.line(*polar(247, angle(p['vne'])), *polar(200, angle(p['vne'])), '#ff3b4e', 8, cap='butt')
    pen.text(0, -86, 'KNOTS', 25, MUTED, weight=600)
    if p.get('value') is not None:
        with pen.group(f'rotate({angle(p["value"]):.1f})'):
            pen.poly([(-7, 40), (7, 40), (5, -165), (0, -196), (-5, -165)], INK)
    for knots in range(20, top + 1, 20):
        pen.text(*polar(164 if knots < 100 else 154, angle(knots)), knots, 32, INK, weight=700, halo=FACE)
    pen.circle(0, 0, 17, '#2b3846', INK, 2)
    for letter, knots in (p.get('marks') or {}).items():
        pen.line(*polar(251, angle(knots)), *polar(288, angle(knots)), AMBER, 4)
        pen.marker(*polar(312, angle(knots)), letter)
    return (690, 690) if p.get('marks') else (560, 560)


def altimeter(pen, p, t):
    _case(pen)
    for i in range(50):
        major = i % 5 == 0
        pen.line(*polar(240, i * 7.2), *polar(212 if major else 226, i * 7.2), INK, 4 if major else 2, cap='butt')
    pen.text(0, -92, 'ALT', 26, MUTED, weight=600)
    pen.rect(62, -24, 104, 48, '#e9edf1', '#8a99a8', 3, 5)
    pen.text(114, 0, p['hpa'], 32, FACE, weight=700)
    pen.text(114, 40, 'hPa', 22, MUTED)
    feet = p['ft']
    hands = feet % 1000 / 1000 * 360, feet % 10000 / 10000 * 360
    free = max((249, 180, 294), key=lambda spot: min(180 - abs(180 - abs(spot - hand)) for hand in hands))
    pen.text(*polar(96, free), '100 ft', 22, MUTED)
    with pen.group(f'rotate({feet / 100000 * 360:.2f})'):
        pen.line(0, 0, 0, -205, INK, 3)
        pen.poly([(0, -196), (-13, -226), (13, -226)], INK)
    with pen.group(f'rotate({hands[1]:.2f})'):
        pen.poly([(-9, 34), (9, 34), (12, -92), (0, -124), (-12, -92)], INK, FACE, 2)
    with pen.group(f'rotate({hands[0]:.2f})'):
        pen.poly([(-5, 48), (5, 48), (6, -180), (0, -208), (-6, -180)], INK, FACE, 2)
    for figure in range(10):
        pen.text(*polar(184, figure * 36), figure, 42, INK, weight=700, halo=FACE)
    pen.circle(0, 0, 15, '#2b3846', INK, 2)
    pen.text(0, 318, t(f'Calage : {p["hpa"]} hPa', f'Setting: {p["hpa"]} hPa'), 32, MUTED)
    return 560, 660


def vsi(pen, p, t):
    _case(pen)
    angle = lambda fpm: 270 + fpm / 2000 * 160
    for fpm in range(-2000, 2001, 100):
        major = fpm % 500 == 0
        pen.line(*polar(240, angle(fpm)), *polar(210 if major else 225, angle(fpm)), INK, 4 if major else 2, cap='butt')
    pen.text(94, -50, t('MONTÉE', 'CLIMB'), 21, MUTED, weight=600)
    pen.text(94, 50, t('DESCENTE', 'DESCENT'), 21, MUTED, weight=600)
    pen.text(94, 0, '× 100 ft/min', 23, MUTED)
    with pen.group(f'rotate({angle(max(-2000, min(2000, p["fpm"]))):.2f})'):
        pen.poly([(-7, 40), (7, 40), (5, -170), (0, -200), (-5, -170)], INK)
    for fpm in range(-2000, 2001, 500):
        pen.text(*polar(182, angle(fpm)), abs(fpm) // 100, 38, INK, weight=700, halo=FACE)
    pen.circle(0, 0, 16, '#2b3846', INK, 2)
    return 560, 560


def turn(pen, p, t):
    _case(pen)
    for side in (-1, 1):
        for drop in (0, 20):
            pen.line(*polar(240, side * (90 + drop)), *polar(196, side * (90 + drop)), INK, 9, cap='butt')
        pen.text(*polar(168, side * 119), t('G', 'L') if side < 0 else t('D', 'R'), 36, INK, weight=700)
    with pen.group(f'rotate({p["rate"] * 20:.1f})'):
        pen.poly([(-188, -7), (188, -7), (188, 7), (-188, 7)], INK)
        pen.line(0, 0, 0, -62, INK, 9)
        pen.line(-44, -44, 44, -44, INK, 8)
        pen.circle(0, 0, 27, INK)
    pen.path('M-112 128Q0 176 112 128', stroke='#e9edf1', width=46)
    x = p['ball'] * 88
    pen.circle(x, 152 - (x / 112) ** 2 * 24, 20, FACE)
    for side in (-25, 25):
        pen.line(side, 127, side, 176, FACE, 4, cap='butt')
    pen.text(0, 208, t('2 MIN', '2 MIN'), 26, MUTED, weight=600)
    return 560, 560


def attitude(pen, p, t):
    _case(pen)
    clip = pen.clip('<circle r="232"/>')
    unit, cos, sin = 6.5, math.cos(math.radians(p['bank'])), math.sin(math.radians(p['bank']))
    with pen.group(clip=clip):
        with pen.group(f'rotate({-p["bank"]}) translate(0 {p["pitch"] * unit:.1f})'):
            pen.rect(-600, -700, 1200, 700, '#2f8fd8')
            pen.rect(-600, 0, 1200, 700, '#8a5a33')
            pen.line(-600, 0, 600, 0, INK, 5)
            for degree in range(-85, 90, 5):
                # Like a real scale, only the part near the centre shows: the bank marks stay clear.
                half, y, seen = (62 if degree % 10 == 0 else 32), -degree * unit, (p['pitch'] - degree) * unit
                if not degree or abs(seen) > 150:
                    continue
                pen.line(-half, y, half, y, INK, 3)
                for x in (-half - 28, half + 28) if degree % 10 == 0 else ():
                    across, down = x * cos + seen * sin, seen * cos - x * sin
                    if not (abs(down) < 24 and 40 < abs(across) < 170):
                        pen.text(x, y, abs(degree), 25, INK, weight=600)
        with pen.group(f'rotate({-p["bank"]})'):
            pen.poly([(0, -204), (-15, -176), (15, -176)], INK)
    for degree in (-60, -45, -30, -20, -10, 0, 10, 20, 30, 45, 60):
        pen.line(*polar(236, degree), *polar(206 if degree % 30 == 0 else 217, degree), INK, 6 if degree == 0 else 4, cap='butt')
    for side in (-1, 1):
        pen.poly([(side * 150, 0), (side * 52, 0), (side * 52, 22)], 'none', AMBER, 10, closed=False)
    pen.circle(0, 0, 8, AMBER)
    return 560, 560


def heading(pen, p, t):
    _case(pen)
    _card(pen, p['hdg'])
    _index(pen)
    pen.aeroplane(0, 0, 1.35, 0, AMBER)
    return 560, 560
