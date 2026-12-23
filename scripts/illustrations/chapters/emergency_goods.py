"""Emergencies and dangerous goods: three early landings, journey of a dangerous package."""
import math

from . import diagram
from .board import AMBER, CYAN, DARK, GREEN, GREY, GROUND, INK, ORANGE, PURPLE
from .cabin_ocean import METAL, NAVY, STORM, clipboard
from .ocean_etops import SAND, SEA
from .radar_planning import airliner
from .reports_radio import sheet, tower

GLASS, CROP, BROWN, TAPE = '#2b4a6b', '#c2a03c', '#a8703e', '#d3a06a'


@diagram('ATPL_070_118')
def pro_070_118(b, t):
    """The same descent three times: the emergency may still reach a runway, and the choice shrinks to the right."""
    ground, level, slope, scale = 505, 326, math.radians(34), .66
    b.rect(30, ground, 820, 82, GROUND)
    b.rect(850, ground + 5, 320, 77, SEA)
    b.poly([(808, ground), (854, ground), (922, ground + 82), (850, ground + 82)], SAND)

    # Aerodrome, field, ship
    tower(b, 76, ground, 104)
    for left, right in ((232, 400), (556, 660)):
        b.rect(left, ground - 5, right - left, 14, INK)
    b.rect(684, ground, 110, 14, CROP)
    for x in range(690, 794, 14):
        b.path(f'M{x} {ground + 4}V{ground - 16}M{x - 5} {ground - 14}L{x} {ground - 6}L{x + 5} {ground - 14}', stroke=CROP, width=4)
    b.path(f'M1050 {ground - 18}H1164L1148 {ground + 16}H1066Z', METAL, DARK, 2)
    b.rect(1070, ground - 50, 40, 32, INK, DARK, 2, 3)
    b.rect(1077, ground - 43, 26, 9, GLASS)
    b.rect(1120, ground - 40, 16, 22, STORM, DARK, 2)

    for x, color, touches in ((112, GREEN, (336,)), (400, ORANGE, (610, 742)), (806, CYAN, (1022,))):
        nose = x + 138 * scale * math.cos(slope), level + 138 * scale * math.sin(slope)
        for touch in touches:
            foot = ground - (24 if touch == 742 else 10)
            reach = min((foot - 14 - nose[1]) / math.tan(slope), .7 * (touch - nose[0]))
            bend = nose[0] + reach, nose[1] + reach * math.tan(slope)
            path = [tuple((1 - s) ** 2 * p + 2 * s * (1 - s) * q + s * s * r for p, q, r in zip(nose, bend, (touch, foot))) for s in (i / 12 for i in range(13))]
            b.curve(path, color, 6, 24, '11 9')
        airliner(b, x, level, scale, -math.degrees(slope))

    b.text(44, 200, t('Précaution', 'Precautionary'), 36, GREEN, 'start', 700)
    b.lines(470, 188, t(('Urgence :', 'piste ou champ'), ('Emergency:', 'runway or field')), 36, ORANGE, weight=700, gap=1.2)
    b.text(900, 200, t('Amerrissage', 'Ditching'), 36, CYAN, weight=700)
    b.text(400, ground + 46, t('Aérodrome', 'Aerodrome'), 32, INK, weight=700)
    b.text(802, ground + 46, t('Côte', 'Coast'), 32, SAND, 'end', 700)
    b.text(1106, ground + 48, t('Navire', 'Ship'), 32, INK, weight=700)

    b.poly([(30, 608), (1110, 644), (1110, 630), (1170, 652), (1110, 674), (1110, 660), (30, 696)], INK)
    b.text(62, 652, t('Choix disponible', 'Choice available'), 36, DARK, 'start', 700)


def package(b, x, bottom, size=64):
    """Brown package standing on its base; its diamond is plain, in a colour that no hazard class uses."""
    b.rect(x - size / 2, bottom - size, size, size, BROWN, DARK, 2.5, 4)
    b.rect(x - size / 2 + 1, bottom - size + 5, size - 2, 7, TAPE)
    middle, half = bottom - size * .43, size * .33
    b.poly([(x, middle - half), (x + half, middle), (x, middle + half), (x - half, middle)], PURPLE, INK, 3)


@diagram('ATPL_070_119')
def pro_070_119(b, t):
    """One package, five places; the notice goes to the flight deck, not to the hold."""
    ground, bench = 548, 486
    shipper, accept, inspect, lift, hold = 112, 288, 464, 700, 872
    b.rect(30, ground, 1140, 10, GREY)

    # Workshop
    b.poly([(36, ground), (36, 372), (86, 336), (86, 372), (136, 336), (136, 372), (188, 336), (188, ground)], STORM, DARK, 2)
    b.rect(64, 424, 96, ground - 424, NAVY, INK, 3)
    package(b, shipper, ground)

    # Cargo counter: papers first, then the package itself
    b.rect(214, bench, 326, 14, INK, radius=3)
    b.rect(226, bench + 14, 302, ground - bench - 14, STORM)
    package(b, accept, bench)
    clipboard(b, accept, 354, .92)
    package(b, inspect, bench)
    b.line(inspect + 26, 420, inspect + 60, 366, INK, 13)
    b.circle(inspect, 452, 35, 'none', DARK, 15)
    b.circle(inspect, 452, 35, 'none', INK, 8)

    # Forklift
    b.path('M588 520V424H640L656 478', stroke=INK, width=7)
    b.path('M572 530V486H618L632 474H662V530Z', METAL, DARK, 2)
    b.path('M602 484V452M602 482H622', stroke=STORM, width=9)
    for wheel in (592, 644):
        b.circle(wheel, ground - 16, 14, DARK, INK, 4)
    b.line(670, 412, 670, ground - 8, INK, 8)
    b.line(670, 526, 738, 526, INK, 7)
    package(b, lift + 6, 522)

    # Freighter, rear ramp down
    b.poly([(764, 392), (738, 300), (790, 300), (850, 398)], METAL, DARK, 2)
    b.path('M720 292H806L798 304H728Z', METAL, DARK, 2)
    b.path('M744 392H1050C1100 392 1128 420 1156 456Q1164 474 1146 488Q1120 510 1076 510H806V446Z', INK, DARK, 2)
    b.path('M806 502V414H990V502Z', NAVY, DARK, 2)
    b.line(808, 506, 752, ground - 3, METAL, 9)
    b.path('M1090 416H1112L1132 440H1090Z', GLASS)
    for wheel in (930, 962, 1096):
        b.circle(wheel, ground - 16, 14, DARK, METAL, 5)
    package(b, hold, 502)
    b.path('M900 392Q930 376 1040 386L1030 398H910Z', METAL, DARK, 2)
    b.rect(962, 398, 74, 28, METAL, DARK, 2, 13)

    # Notice to the captain
    sheet(b, 1106, 228, 84, 112, AMBER)
    b.arrow(1106, 292, 1106, 408, AMBER, 8, size=26)
    b.lines(1044, 228, t(('Notice au commandant', '(NOTOC)'), ('Notification to captain', '(NOTOC)')), 34, AMBER, 'end', 700, 1.25)

    b.arrow(36, 588, hold + 40, 588, CYAN, 18, size=44)
    for x, name in ((shipper, t('Expéditeur', 'Shipper')), (accept, t('Acceptation', 'Acceptance')), (inspect, 'Inspection'), (652, t('Chargement', 'Loading')), (980, t('Avion', 'Aircraft'))):
        b.text(x, 642, name, 29, INK, weight=700)
