"""Meteorology: atmosphere, winds, clouds, fronts and hazards."""
from . import diagram
from .board import AMBER, BLUE, CYAN, GREEN, INK, MUTED, ORANGE, RED


@diagram('PPL_MET_016')
def ppl_met_016(b, t):
    """Where the ambient lapse rate lies between the two adiabats decides the stability."""
    left, right, top, bottom = 170, 1110, 150, 590
    x = lambda celsius: left + celsius / 30 * (right - left)
    y = lambda feet: bottom - feet / 6000 * (bottom - top)
    ground, dry, wet = (x(20), y(0)), (x(2), y(6000)), (x(9.2), y(6000))
    b.poly([(left, bottom), ground, dry, (left, top)], ORANGE, opacity=.22)
    b.poly([ground, dry, wet], AMBER, opacity=.42)
    b.poly([ground, wet, (right, top), (right, bottom)], GREEN, opacity=.20)
    for celsius in range(0, 31, 5):
        b.line(x(celsius), bottom, x(celsius), bottom + 8, MUTED, 2)
        b.text(x(celsius), bottom + 28, celsius, 25, MUTED)
    for feet in range(0, 6001, 2000):
        b.line(left - 8, y(feet), left, y(feet), MUTED, 2)
        b.text(left - 16, y(feet), t(f'{feet:,}'.replace(',', ' '), f'{feet:,}'), 25, MUTED, 'end')
    b.line(left, top, left, bottom, MUTED, 3)
    b.line(left, bottom, right, bottom, MUTED, 3)
    b.text(50, (top + bottom) / 2, t('Altitude (ft)', 'Altitude (ft)'), 26, MUTED, turn=-90)
    b.text(right, bottom + 64, t('Température (°C)', 'Temperature (°C)'), 26, MUTED, 'end')
    b.line(*ground, *dry, RED, 7)
    b.line(*ground, *wet, BLUE, 7)
    b.lines(x(3.6), y(1500), t(('Instabilité', 'absolue'), ('Absolute', 'instability')), 30, ORANGE, weight=700)
    b.text(x(9.7), y(4300), t('Instabilité conditionnelle', 'Conditional instability'), 26, INK, weight=700, turn=45)
    b.lines(x(24.5), y(1500), t(('Stabilité', 'absolue'), ('Absolute', 'stability')), 30, GREEN, weight=700)
    b.text(470, 370, t('Adiabatique sec : 3 °C / 1 000 ft', 'Dry adiabat: 3 °C / 1,000 ft'), 26, '#ffb3bc', weight=600, turn=38)
    b.text(657, 359, t('Adiabatique saturé : 1,8 °C / 1 000 ft', 'Saturated adiabat: 1.8 °C / 1,000 ft'), 26, '#a9ccff', weight=600, turn=52.4)
    b.text(430, 672, t('Où passe la courbe de l’air ambiant ?', 'Where does the ambient air curve lie?'), 30, AMBER, weight=700)


@diagram('PPL_MET_002')
def ppl_met_002(b, t):
    """Two readings of one altimeter; the aeroplane between them has not moved."""
    for x, feet, setting, color in ((222, 1500, '1005', CYAN), (978, 1770, '1015', AMBER)):
        b.figure('altimeter', {'ft': feet, 'hpa': setting}, x, 366, 390, 460, t)
        b.text(x, 646, t(f'{feet:,} ft'.replace(',', ' '), f'{feet:,} ft'), 58, color, weight=700)
    b.line(436, 250, 764, 250, MUTED, 4, '14 10')
    b.side_aeroplane(600, 236, 1, 0, INK, gear=False)
    b.lines(600, 330, t(('l’avion', 'ne bouge pas'), ('the aircraft', 'does not move')), 34, INK, weight=700, gap=1.2)
    b.arrow(446, 470, 754, 470, GREEN, 9, size=34)
    b.text(600, 430, '+10 hPa', 42, GREEN, weight=700)
    b.text(600, 520, '+270 ft', 42, GREEN, weight=700)
    b.text(600, 646, t('10 × 27 = 270', '10 × 27 = 270'), 34, MUTED, weight=600)


@diagram('PPL_MET_010')
def ppl_met_010(b, t):
    """Cloud base against time: two reports, then their line extended to the arrival."""
    x, y = lambda minutes: 190 + minutes * 8.7, lambda feet: 640 - (feet - 1200) * .245
    feet = lambda value: t(f'{value:,} ft'.replace(',', ' '), f'{value:,} ft')
    b.poly([(130, 134), (1170, 134), (1170, y(1800 - 400 * 22.6 / 30)), (x(0) - 60, y(3000 + 400 * 6.9 / 30))], '#9fb7d0', opacity=.32)
    b.line(130, y(2000), 1170, y(2000), RED, 6)
    b.text(x(30) + 16, y(2000) + 34, t('minimum personnel : 2 000 ft', 'personal minimum: 2,000 ft'), 29, RED, 'start', 700)
    b.line(x(0), y(3000), x(30), y(2600), CYAN, 7)
    b.line(x(30), y(2600), x(90), y(1800), CYAN, 6, '16 12')
    b.line(130, 640, 1170, 640, MUTED, 4)
    for minutes, value, hour, color in ((0, 3000, t('10 h 00', '10:00'), CYAN), (30, 2600, t('10 h 30', '10:30'), CYAN), (90, 1800, t('11 h 30', '11:30'), AMBER)):
        b.line(x(minutes), y(value) + 14, x(minutes), 640, MUTED, 3, '6 9')
        b.circle(x(minutes), y(value), 14, color, '#152a44', 3)
        b.text(x(minutes) + 22, y(value) - 30, feet(value), 38, color, 'start', 700)
        b.text(x(minutes), 672, hour, 34, color, weight=700)
    b.text(x(90) + 22, y(1800) + 34, t('arrivée', 'arrival'), 32, AMBER, 'start', 700)
    b.text(700, 176, t('base des nuages', 'cloud base'), 34, INK, weight=600)
    b.text(x(60) + 6, y(2200) - 58, '−400 ft / 30 min', 34, INK, 'start', 700)


@diagram('PPL_MET_009')
def ppl_met_009(b, t):
    """The TAF of the lesson on a time line: heights and times to scale, showers shorter than half of TEMPO."""
    x, y = lambda hour: 170 + (hour - 12) * 107, lambda feet: 590 - feet * .13
    clock = lambda hour: t(f'{hour} h', f'{hour}:00')
    for feet in (3000, 1200, 600):
        b.line(170, y(feet), x(14 if feet == 3000 else 21), y(feet), MUTED, 2, '3 9')
        b.text(156, y(feet), t(f'{feet:,} ft'.replace(',', ' '), f'{feet:,} ft'), 27, INK, 'end')
    b.rect(x(14), 140, x(16) - x(14), 450, b.hatch(AMBER, 3, 16), opacity=.32)
    for hour in (14, 16):
        b.line(x(hour), 140, x(hour), 590, AMBER, 3, '10 8')
    for hour in (12.55, 13.4):
        b.cloud(x(hour), y(3000) - 10, .44)
    for dry, start in ((16, 16.55), (17.1, 17.85), (18.4, 19.1), (19.65, None)):
        b.rain(x(dry) + 14, x(start or 21) - 4, y(1200) + 10, 584, 28, 6)
        if start:
            left, width = x(start), .55 * 107
            b.path(f'M{left:.0f} {y(1200) - 24:.0f}V{y(600) - 10:.0f}' + f'a{width / 6:.1f} 10 0 0 0 {width / 3:.1f} 0' * 3 + f'V{y(1200) - 24:.0f}Z', '#5d6f86')
            b.rain(left + 10, left + width - 2, y(600) + 8, 588, 13, 4, CYAN)
    for i in range(4):
        b.cloud(x(16) + 66 + i * 134, y(1200) - 21, .9)
    b.line(170, 590, x(21), 590, MUTED, 4)
    for hour in (12, 14, 16, 18, 20, 21):
        b.line(x(hour), 590, x(hour), 602, MUTED, 3)
        b.text(x(hour), 624, clock(hour), 28, MUTED)
    b.text(100, 624, 'UTC', 28, MUTED)
    b.text(x(13), 236, 'SCT030', 30, INK, weight=700)
    b.tag(x(15), 170, 'BECMG', AMBER, 30)
    b.lines(x(15), 300, t(('dégradation', 'possible', 'dès 14 h'), ('worsening', 'possible', 'from 14:00')), 32, AMBER, weight=700, halo='#10203a')
    b.arrow(x(18), 250, x(16) + 4, 250, ORANGE, 4, size=16)
    b.arrow(x(18), 250, x(20), 250, ORANGE, 4, size=16)
    b.tag(x(18), 200, 'TEMPO', ORANGE, 30)
    b.text(x(18), 290, t('averses, moins de 1 h chacune', 'showers, under 1 h each'), 30, ORANGE, weight=600)
    b.text(x(20.55), 350, 'BKN012', 30, INK, weight=700)
    b.text(x(20.4), y(600), 'BKN006', 30, INK, weight=700, halo='#10203a')
    b.text(x(13), 672, t('visibilité 10 km ou plus', 'visibility 10 km or more'), 29, INK, weight=600)
    b.text(x(18.5), 672, t('5 000 m, par moments 2 500 m', '5,000 m, at times 2,500 m'), 29, INK, weight=600)
