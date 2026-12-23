"""Hazards close to the ground: icing before take-off, birds and noise, fire and pressure loss, wind shear, wake and standing water."""
import math

from . import diagram
from .aero_performance import STEEL
from .board import AMBER, BLUE, CYAN, DARK, GREEN, GROUND, INK, MUTED, ORANGE, RED, polar
from .cabin_ocean import METAL, NAVY, STORM
from .classa_landing import hot_brake
from .clouds_airspace import clock
from .crew_mind import eye
from .law_rescue import walker
from .operator_rules import seats
from .radar_planning import airliner

ROSE, PALE_BLUE, WATER, ASPHALT, SMOKE = '#ff9aa6', '#a9ccff', '#8fd0ff', '#2a3542', '#c3cedb'


def sprayer(b, x, y, color):
    """De-icing truck seen from above, its boom to the left, spraying a wing 100 pixels away."""
    b.poly([(x - 56, y - 14), (x - 128, y - 58), (x - 140, y + 6)], color, opacity=.75)
    b.rect(x - 32, y - 23, 62, 46, color, DARK, 2, 6)
    b.rect(x + 32, y - 20, 24, 40, INK, DARK, 2, 6)
    b.line(x + 10, y, x - 52, y - 14, INK, 9)
    b.circle(x - 54, y - 14, 9, INK, DARK, 2)


@diagram('ATPL_070_114')
def pro_070_114(b, t):
    """The bar starts with the anti-icing step and gets thinner until the take-off roll; a doubt leads back to the first scene."""
    level, wide, size = 382, 285, 1.4
    middles = [30 + wide * (i + .5) for i in range(4)]
    second, runway = 30 + wide, 30 + 3 * wide
    b.rect(runway, 236, wide, 270, ASPHALT)
    for x in range(int(runway) + 22, 1160, 58):
        b.line(x, level, x + 30, level, INK, 6, cap='butt')
    b.line(runway - 16, 236, runway - 16, 506, AMBER, 5, cap='butt')   # holding position: the solid line is on the waiting side
    b.line(runway - 6, 236, runway - 6, 506, AMBER, 5, '14 10', 'butt')
    for i in range(1, 46):
        b.circle(36 + 1128 * (i * .618 % 1), 240 + 250 * (i * .7549 % 1), 3.5, INK, opacity=.55)

    def on_wings(points, color, opacity=1):
        for side in (-1, 1):
            b.poly([(side * x, y) for x, y in points], color, opacity=opacity)

    film = [(12, -15), (82, 19), (82, 27), (12, 12)]
    for i, x in enumerate(middles):
        with b.group(f'translate({x - 8:.1f} {level}) rotate(90) scale({size})'):
            if i == 3:   # the airflow carries the fluid away behind the wing
                for step, long in enumerate((30, 44, 26, 48, 34, 42)):
                    for side in (-1, 1):
                        start = side * (21 + 11.5 * step)
                        b.line(start, 20 + 2.3 * step, start, 24 + 2.3 * step + long, GREEN, 4.5, '15 6')
            b.aeroplane(0, 0, 1, 0, METAL)
            if i == 0:
                on_wings([(8, -18), (22, -13), (34, -5), (48, 0), (60, 9), (74, 13), (84, 19), (83, 29), (68, 24), (54, 25), (40, 19), (24, 18), (8, 12)], INK)
                b.path('M0-66C-8-60-9-30-7 0L-4 56L0 60L4 56L7 0C9-30 8-60 0-66Z', INK)
                on_wings([(5, 61), (18, 68), (28, 76), (27, 81), (14, 76), (4, 72)], INK)
            elif i == 1:
                on_wings(film, GREEN)
            elif i == 2:
                on_wings(film, GREEN, .5)
    sprayer(b, middles[0] + 84, level + 88, ORANGE)
    sprayer(b, middles[1] + 84, level + 88, GREEN)
    for side in (-1, 1):
        b.arrow(middles[2] + 34, level + 22 * side, middles[2] - 8, level + 82 * side, AMBER, 6, size=22)
    eye(b, middles[2] + 42, level, .62)

    b.path(f'M{middles[2]} 236V196Q{middles[2]} 172 {middles[2] - 24} 172H{middles[0] + 24}Q{middles[0]} 172 {middles[0]} 196V214', stroke=RED, width=8, cap='butt')
    b.poly([(middles[0], 240), (middles[0] - 14, 210), (middles[0] + 14, 210)], RED)
    b.text(middles[1], 206, t('Dépôt ou doute', 'Deposit or doubt'), 32, ROSE, weight=700)
    for x, name, color in zip(middles, (t('Dégivrer', 'De-ice'), t('Antigivrer', 'Anti-ice'), t('Contrôler', 'Check'), t('Décoller propre', 'Take off clean')), (ORANGE, GREEN, AMBER, INK)):
        b.text(x, 530, name, 34, color, weight=700)

    fade = b.uid('fade')
    b.add(f'<defs><linearGradient id="{fade}"><stop offset=".6" stop-color="{GREEN}"/><stop offset="1" stop-color="{GREEN}" stop-opacity=".35"/></linearGradient></defs>')
    b.poly([(second, 588), (runway, 616), (runway, 644), (second, 672)], f'url(#{fade})')
    b.line(runway, 580, runway, 680, INK, 6, cap='butt')
    clock(b, second, 630, 42, GREEN)
    b.text(second + 62, 630, t('Durée de protection', 'Holdover time'), 34, DARK, 'start', 700)


def climb(early):
    """Distance and height in feet of a departure, from its energy: early is True when it accelerates at 800 ft (NADP 2)."""
    energy = lambda knots: (knots * 1.688) ** 2 / 64.4
    slow, smooth, fast = energy(160), energy(220), energy(250)
    path, height, speed = [(0, 0)], 0, slow
    while path[-1][0] < 80000:
        gain = 200 * (.13 if height < 800 else .108 if speed >= smooth else .092)
        target = slow if height < 800 or height < 3000 and not early else smooth if height < 3000 else fast
        faster = min(gain / 2, target - speed)
        speed, height = speed + faster, height + gain - faster
        path.append((path[-1][0] + 200, height))
    return path


@diagram('ATPL_070_115')
def pro_070_115(b, t):
    """Heights from one energy model: each village has the colour of the procedure that is higher above it."""
    ground, off = 610, 290
    place = lambda path: [(off + feet * .01085, ground - 10 - height * .0615) for feet, height in path[::10]]
    first, second = place(climb(False)), place(climb(True))

    def height(line, x):
        (x1, y1), (x2, y2) = next(pair for pair in zip(line, line[1:]) if pair[1][0] >= x)
        return y1 + (y2 - y1) * (x - x1) / (x2 - x1)

    near, far = 636, 1044
    b.rect(30, ground, 1140, 90, GROUND)
    b.rect(128, ground, 170, 12, INK)
    b.path(f'M34 {ground + 2}H112Q104 {ground + 26} 74 {ground + 26}Q42 {ground + 26} 34 {ground + 2}Z', BLUE)

    for x, y, size in ((64, 560, 1), (116, 536, 1.1), (92, 492, .9), (168, 500, 1), (176, 556, .8)):
        with b.group(f'translate({x} {y}) scale({size})'):
            b.path('M-24-6Q-12-18 0 0Q12-18 24-6', stroke=ORANGE, width=6)
    b.lines(36, 404, t(('Oiseaux :', 'près du sol'), ('Birds: near', 'the ground')), 30, ORANGE, 'start', 700, 1.2)

    for x, color, line in ((near, CYAN, first), (far, AMBER, second)):
        b.line(x, ground - 56, x, height(line, x), INK, 4, '3 10')
        for dx in (-44, 0, 44):
            b.rect(x + dx - 17, ground - 28, 34, 28, color, DARK, 2)
            b.poly([(x + dx - 23, ground - 27), (x + dx, ground - 50), (x + dx + 23, ground - 27)], INK, DARK, 2)
    b.curve(second, AMBER, 8)
    b.curve(first, CYAN, 8)
    b.line(208, ground - 10, off + 2, ground - 10, INK, 8)
    split = next(i for i, (p, q) in enumerate(zip(first, second)) if abs(p[1] - q[1]) > 1)
    b.curve(first[:split], INK, 8)
    for x in (near, far):
        for line, color in ((second, AMBER), (first, CYAN)):
            b.circle(x, height(line, x), 11, color, DARK, 3)

    def flying(line, i, flaps):
        (x1, y1), (x, y), (x2, y2) = line[i - 1], line[i], line[i + 1]
        turn = math.degrees(math.atan2(y1 - y2, x2 - x1))
        airliner(b, x, y, .45, turn)
        if flaps:
            with b.group(f'translate({x:.1f} {y:.1f}) rotate({-turn:.1f}) scale(.45)'):
                b.poly([(-16, 12), (-48, 30), (-66, 52), (-34, 34)], CYAN, DARK, 2)
    flying(first, 9, True)
    flying(second, 19, False)

    b.lines(440, 336, ('NADP 1', t('volets sortis', 'flaps out')), 34, CYAN, weight=700, gap=1.2)
    b.lines(880, 446, ('NADP 2', t('volets rentrés', 'flaps in')), 34, AMBER, weight=700, gap=1.2)
    b.lines(314, 528, t(('Même', 'départ'), ('Same', 'start')), 28, INK, 'end', 700, 1.2)
    b.text(near, 658, t('Riverains proches', 'Nearby homes'), 32, CYAN, weight=700)
    b.text(1020, 658, t('Riverains éloignés', 'Distant homes'), 32, AMBER, weight=700)


@diagram('ATPL_070_116')
def pro_070_116(b, t):
    """Four dangers on one aeroplane, each with its first action; the masks are amber wherever they are worn."""
    top, floor, bottom, ground = 262, 406, 452, 604
    hull = f'M36 380C46 356 80 338 112 322L160 280Q186 {top} 232 {top}H900C1010 {top} 1090 288 1158 314L1166 334C1100 392 1010 {bottom} 880 {bottom}H206C116 {bottom} 40 426 36 380Z'
    b.rect(30, ground, 1140, 14, GROUND)
    b.line(236, bottom - 6, 236, ground - 24, METAL, 10)
    b.circle(236, ground - 21, 18, DARK, INK, 6)
    b.path('M925 266L1052 140H1116L1156 318Z', METAL, DARK, 2)
    b.path(hull, NAVY, INK, 7)

    # Flight deck: smoke and a full-face mask
    with b.group(clip=b.clip(f'<path d="{hull}"/>')):
        b.rect(30, top, 300, floor - top, '#46586e')
        for x, y, r in ((130, 372, 34), (176, 392, 30), (118, 404, 26), (296, 296, 32), (302, 344, 24), (200, 274, 22), (252, 276, 26), (156, 330, 20)):
            b.circle(x, y, r, SMOKE, opacity=.55)
        b.rect(30, floor, 1140, 60, NAVY)
        b.line(30, floor, 1100, floor, METAL, 4)
    b.line(332, top + 4, 332, floor, METAL, 8, cap='butt')
    b.path(hull, stroke=INK, width=7)

    def person(x, scale, mask):
        """Seated figure facing left with a mask on the face."""
        with b.group(f'translate({x} {floor}) scale({scale})'):
            with b.group('scale(-1 1)'):
                seats(b, 0, 0, 1, 1, STORM)
            b.path('M2-26V-56', stroke=INK, width=30)
            b.path('M0-24H-34V-4', stroke=INK, width=13)
            b.circle(0, -92, 19, '#e0a37c', DARK, 2)
            mask()

    def full_mask():
        b.path('M-4-114Q-28-110-27-88Q-24-70-4-72Z', AMBER, DARK, 2)
        b.path('M-22-101Q-14-106-7-105V-91H-24Z', DARK)
        b.path('M-18-74Q-26-52-4-44', stroke=AMBER, width=6)
        b.path('M4-111Q2-90 4-74', stroke=DARK, width=4)
        b.path('M-4-58L-42-46', stroke=INK, width=10)

    def cup():
        b.line(-19, -86, -19, -146, AMBER, 3)
        b.poly([(-12, -96), (-12, -76), (-28, -80), (-28, -92)], AMBER, DARK, 2)

    person(246, 1.06, full_mask)
    for x in (420, 520, 620, 720):
        person(x, .92, cup)
        b.rect(x - 32, top + 4, 30, 9, METAL)

    # Hole in the cabin roof
    b.rect(796, top - 5, 84, 10, NAVY)
    b.path(f'M796 {top}L804 {top - 20}M880 {top}L872 {top - 20}', stroke=INK, width=7)
    for x, reach in ((818, -22), (838, 0), (858, 22)):
        b.arrow(x - reach * .4, 346, x + reach, 190, CYAN, 9, size=28)

    # Engine and brakes
    b.path('M560 428Q700 412 836 432L790 484H734Z', METAL, DARK, 2)
    b.poly([(560, 446), (640, 446), (600, 476), (530, 476)], METAL, DARK, 2)
    b.path('M604 490C650 462 640 500 688 476C672 504 712 508 734 524C694 520 700 546 656 540C664 556 630 548 604 550Z', RED)
    b.path('M604 502C632 490 640 510 672 508C650 520 660 530 604 538Z', '#ffd0d5')
    b.path('M430 476Q520 462 600 486V554Q520 578 430 564Q416 520 430 476Z', METAL, DARK, 2)
    b.path('M430 476Q444 520 430 564Q416 520 430 476Z', DARK, INK, 3)
    b.path('M480 480C470 446 500 452 494 424C522 440 516 458 536 440C552 464 540 470 548 482Z', RED)
    b.path('M498 480C494 464 510 466 510 452C526 464 524 472 528 482Z', '#ffd0d5')
    b.line(840, 440, 840, ground - 36, METAL, 12)
    for r, veil in ((66, .18), (50, .3)):
        b.circle(840, ground - 36, r, ORANGE, opacity=veil)
    hot_brake(b, 840, ground - 36, 35)
    b.line(1020, 484, 1020, ground, ORANGE, 6, '16 10', 'butt')
    for x in (1066, 1120):
        walker(b, x, ground, 108, INK, 1)

    for x, y, color, danger, action, side in (
            (40, 160, SMOKE, t('Fumée', 'Smoke'), t('Masque à 100 %', 'Mask at 100%'), 'start'),
            (760, 160, CYAN, t('Perte de pression', 'Pressure loss'), t('Masque, puis descente', 'Mask, then descent'), 'end'),
            (500, 648, RED, t('Feu moteur', 'Engine fire'), t('Couper, puis décharger', 'Shut off, then discharge'), 'middle'),
            (1010, 648, ORANGE, t('Freins chauds', 'Hot brakes'), t('Rester à l’écart', 'Keep away'), 'middle')):
        b.text(x, y, danger, 32, color, side, 700)
        b.text(x, y + 38, action, 32, INK, side, 700)


@diagram('ATPL_070_117')
def pro_070_117(b, t):
    """Three scenes on one ground line: wind shear flown left to right, a wake seen from behind, a wheel that does not turn."""
    ground = 612
    for x in (450, 830):
        b.line(x, 140, x, 690, MUTED, 3, '4 10')
    for x, name in ((240, t('Microrafale', 'Microburst')), (640, t('Sillage', 'Wake')), (1003, t('Hydroplanage', 'Hydroplaning'))):
        b.text(x, 154, name, 36, INK, weight=700)

    # Microburst: the air falls, then spreads
    x = 240
    b.path(f'M{x - 34} 236V324Q{x - 34} 358 {x - 68} 358H34V{ground}H436V358H{x + 68}Q{x + 34} 358 {x + 34} 324V236Z', BLUE, opacity=.4)
    b.cloud(x, 234, 1.05, STORM)
    b.rect(34, ground, 402, 20, METAL)
    spots = ((90, 398), (x, 462), (376, 548))
    b.curve([(34, 398), spots[0], (166, 410), spots[1], (308, 512), spots[2]], AMBER, 5, 0, '12 10')
    for (px, py), turn in zip(spots, (0, -14, -10)):
        airliner(b, px, py, .42, turn)
    b.arrow(220, 398, 148, 398, PALE_BLUE, 13, size=34)
    b.arrow(x, 270, x, 430, PALE_BLUE, 13, size=34)
    b.arrow(240, 552, 314, 552, PALE_BLUE, 13, size=34)
    b.text(34, 326, t('Vent de face', 'Headwind'), 28, PALE_BLUE, 'start', 700)
    b.text(290, 326, t('Rabattant', 'Downdraft'), 28, PALE_BLUE, 'start', 700)
    b.text(430, 588, t('Vent arrière', 'Tailwind'), 28, PALE_BLUE, 'end', 700)

    # Wake seen from behind: each vortex rises outside its wing tip and comes down inside
    x, wing, half = 640, 262, 104
    b.rect(464, 440, 352, ground + 20 - 440, GROUND)
    b.poly([(x - 26, 440), (x + 26, 440), (x + 118, ground + 20), (x - 118, ground + 20)], ASPHALT, INK, 3)
    for low, high in ((ground + 12, 580), (500, 484), (464, 454)):
        b.line(x, low, x, high, INK, 5, cap='butt')
    left, right = (x - 34, 536), (x + 124, 536)
    for side, spot, color in ((-1, left, ORANGE), (1, right, PALE_BLUE)):
        b.line(x + side * half, wing + 12, spot[0], spot[1] - 62, color, 4, '5 10')
        b.circle(*spot, 53, DARK, opacity=.45)
        b.swirl(*spot, 46, 2, 90 * -side, side < 0, color, 8, 30)
    b.poly([(x - 5, wing - 74), (x + 5, wing - 74), (x + 7, wing - 14), (x - 7, wing - 14)], METAL, DARK, 1.5)
    b.poly([(x - 40, wing - 30), (x + 40, wing - 30), (x + 36, wing - 22), (x - 36, wing - 22)], METAL, DARK, 1.5)
    b.poly([(x - half, wing - 8), (x, wing + 6), (x + half, wing - 8), (x + half, wing - 3), (x, wing + 20), (x - half, wing - 3)], INK, DARK, 1.5)
    for side in (-1, 1):
        b.circle(x + 42 * side, wing + 20, 12, METAL, DARK, 2)
    b.circle(x, wing, 23, INK, DARK, 2)
    b.arrow(466, 402, 548, 402, CYAN, 10, size=30)
    b.lines(466, 346, t(('Vent', 'léger'), ('Light', 'wind')), 28, CYAN, 'start', 700, 1.15)
    b.callout(x, 672, t('Tourbillon qui reste', 'Vortex that stays'), (left[0], left[1] + 52), ORANGE, 30, weight=700)

    # Wheel carried by the water
    x, radius, tread = 1003, 106, ground - 24
    hub, level = tread - radius, ground - 42
    b.path(f'M844 {ground}V{level + 10}H{x - 60}L{x} {tread}L{x + 82} {level - 26}Q{x + 108} {level - 40} {x + 122} {level - 10}Q{x + 132} {level} 1160 {level}V{ground}Z', WATER)
    b.rect(844, ground, 316, 20, METAL)
    b.circle(x, hub, radius, ASPHALT, INK, 4)
    b.circle(x, hub, 56, METAL, DARK, 3)
    for hole in range(0, 360, 60):
        dx, dy = polar(36, hole)
        b.circle(x + dx, hub + dy, 8, STEEL)
    b.curve([(x + dx, hub + dy) for dx, dy in (polar(radius + 26, a) for a in range(-50, 51, 10))], MUTED, 8, 30)
    for side in (-1, 1):
        b.line(x - 24, hub - radius - 26 - 24 * side, x + 24, hub - radius - 26 + 24 * side, RED, 11)
    b.lines(x, 246, t(('La roue ne', 'tourne pas'), ('The wheel is', 'not turning')), 32, ROSE, weight=700, gap=1.2)
    b.callout(x, 672, t('Portée par l’eau', 'Carried by water'), (x, ground - 12), WATER, 30, weight=700)
