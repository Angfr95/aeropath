"""Flight planning: layers of the fuel plan, decision point, equal time and safe return, checks before a diversion."""
from . import diagram
from .board import AMBER, BLUE, CYAN, DARK, EDGE, GREEN, GROUND, INK, MUTED, ORANGE, PANEL, PURPLE, RED, polar
from .clouds_airspace import clock
from .control_fuel import pencil
from .radar_planning import airliner
from .sleep_climates import sun

METAL, PALE, PINK, SEA, LAND = '#9db2c8', '#8fb9ff', '#ff9aa6', '#1d5273', '#4d6b45'
RESERVE = .2   # share of a full gauge taken by the final reserve


def padlock(b, x, y, scale, color=INK):
    """Closed padlock centred on (x, y), 56 × 76 at scale 1."""
    with b.group(f'translate({x:.1f} {y:.1f}) scale({scale})'):
        b.path('M-17 0V-16A17 17 0 0 1 17-16V0', stroke=color, width=9, cap='butt')
        b.rect(-28, -4, 56, 42, color, radius=7)
        b.circle(0, 13, 6, DARK)
        b.line(0, 13, 0, 25, DARK, 5)


def gauge(b, x, y, radius, level):
    """Half-dial fuel gauge with its hub at (x, y): empty on the left, final reserve in red."""
    wide = radius * .2
    turn = lambda share: 180 * share - 90
    b.path(f'M{x - radius - 9:.1f} {y + 12:.1f}V{y:.1f}A{radius + 9:.1f} {radius + 9:.1f} 0 0 1 {x + radius + 9:.1f} {y:.1f}V{y + 12:.1f}Z', '#0b1016', METAL, 4)
    with b.group(f'translate({x:.1f} {y:.1f})'):
        b.arc(radius - wide / 2, turn(0), turn(RESERVE), RED, wide)
        b.arc(radius - wide / 2, turn(RESERVE) + 3, turn(1), INK, wide)
    dx, dy = polar(radius * .74, turn(level))
    b.line(x, y, x + dx, y + dy, AMBER, radius * .1)
    b.circle(x, y, radius * .12, AMBER)


def jerrycan(b, x, y):
    """Can of 128 × 156 centred on (x, y), with a clear front for a symbol 84 pixels wide."""
    b.path(f'M{x - 34} {y - 52}V{y - 74}H{x + 24}V{y - 52}', stroke=PURPLE, width=11)
    b.poly([(x + 34, y - 58), (x + 50, y - 80), (x + 64, y - 70), (x + 56, y - 46)], PURPLE)
    b.rect(x - 64, y - 56, 128, 134, PURPLE, radius=14)
    b.rect(x - 50, y - 42, 100, 106, PANEL, radius=10)


@diagram('ATPL_033_110')
def pro_033_110(b, t):
    """The tank empties from the top, so the locked layer at the bottom is the one that is never planned to burn."""
    left, right, top = 50, 570, 182
    inside = b.clip(f'<rect x="{left}" y="{top}" width="{right - left}" height="508" rx="30"/>')
    b.rect(right - 130, 146, 70, 40, METAL, radius=5)
    b.rect(right - 142, 138, 94, 16, INK, radius=5)
    middle = (left + right) / 2
    y = top
    with b.group(clip=inside):
        for height, color, name in (
                (46, METAL, t('Roulage', 'Taxi')), (244, BLUE, t('Étape', 'Trip')),
                (50, GREEN, t('Réserve de route : imprévus', 'Contingency: the unforeseen')),
                (82, ORANGE, t('Dégagement', 'Alternate')), (86, RED, t('Réserve finale : intacte', 'Final reserve: intact'))):
            b.rect(left, y, right - left, height, color)
            b.text(middle - (30 if color == RED else 0), y + height / 2, name, 44 if color == BLUE else 32, DARK, weight=700)
            y += height
        b.line(left, y - 86, right, y - 86, INK, 9, cap='butt')
    b.rect(left, top, right - left, 508, stroke=INK, width=8, radius=30)
    padlock(b, right - 62, 646, .84)

    can, rows = 700, (228, 418, 608)
    for row, name, reason in zip(rows, (t('Additionnel :', 'Additional:'), t('Supplémentaire :', 'Extra:'), t('À la discrétion', 'Discretionary:')),
                                 (t('panne', 'failure'), t('retard annoncé', 'announced delay'), t('du commandant', 'commander’s choice'))):
        jerrycan(b, can, row)
        b.lines(794, row + 10, (name, reason), 34, '#d3c8ff', 'start', 700, 1.25)
    x, y = can, rows[0] + 11
    b.rect(x - 9, y - 50, 18, 20, METAL)   # engine seen from the front, under its pylon
    b.circle(x, y + 3, 35, DARK, INK, 7)
    for angle in range(0, 360, 30):
        tip = [polar(30, angle + side) for side in (4, 27)]
        b.poly([(x, y + 3)] + [(x + dx, y + 3 + dy) for dx, dy in tip], METAL)
    b.circle(x, y + 3, 11, DARK, INK, 3)
    b.line(x - 38, y + 42, x + 38, y - 36, DARK, 19)
    b.line(x - 38, y + 42, x + 38, y - 36, RED, 11)
    clock(b, can, rows[1] + 11, 36, METAL)
    with b.group(f'translate({can} {rows[2] + 136}) scale(1.1)'):   # peaked cap
        b.path('M-32-104Q-46-136 0-142Q46-136 32-104Z', '#3b6a99', INK, 3)
        b.path('M-32-104Q0-116 32-104Q22-88 0-91Q-22-88-32-104Z', DARK, INK, 2.5)
        b.circle(0, -122, 7, AMBER)


def island(b, x, y, wide, high, turn=0):
    """Island seen from above with a runway along its length."""
    with b.group(f'translate({x} {y}) rotate({turn})'):
        shape = [(-.5, .05), (-.42, -.3), (-.15, -.5), (.2, -.42), (.46, -.25), (.5, .12), (.3, .42), (-.05, .5), (-.36, .38)]
        b.poly([(wide * dx, high * dy) for dx, dy in shape], LAND, '#d9c99a', 5)
        b.rect(-.34 * wide, -11, .68 * wide, 22, DARK, INK, 3, 2)
        b.line(-.26 * wide, 0, .26 * wide, 0, INK, 4, '12 9', 'butt')


@diagram('ATPL_033_111')
def pro_033_111(b, t):
    """One route up to the point, two ways out after it; the contingency only covers the far part."""
    route, home, point, far, near = 416, 122, 520, 1060, (762, 606)
    b.rect(30, 134, 1140, 564, SEA, EDGE, 3, 14)
    island(b, home, route, 140, 104)
    island(b, far, route, 140, 104)
    island(b, *near, 140, 104)
    b.curve([(point, route), (near[0] - 62, near[1] - 48)], INK, 8, 32, '20 11')
    b.arrow(home + 74, route, far - 74, route, BLUE, 12, size=36)
    b.aeroplane(330, route, .62, 90)
    b.poly([(point, route - 32), (point + 32, route), (point, route + 32), (point - 32, route)], AMBER, DARK, 3)

    lip, middle = route - 60, (point + far) / 2
    b.path(f'M{point + 6} {lip}Q{point + 6} {lip - 24} {point + 32} {lip - 24}H{middle - 24}Q{middle} {lip - 24} {middle} {lip - 46}'
           f'Q{middle} {lip - 24} {middle + 24} {lip - 24}H{far - 26}Q{far} {lip - 24} {far} {lip}', stroke=GREEN, width=8)
    b.lines(middle, 246, t(('Réserve de route', 'calculée ici'), ('Contingency', 'calculated here')), 34, GREEN, weight=700, gap=1.2)
    b.line(point, 262, point, route - 32, AMBER, 4, '4 9')
    gauge(b, point, 238, 74, .42)
    b.lines(300, 210, t(('Assez de', 'carburant ?'), ('Enough', 'fuel?')), 34, AMBER, weight=700, gap=1.2)
    b.lines(point - 60, 494, t(('Point de', 'décision'), ('Decision', 'point')), 34, AMBER, weight=700, gap=1.15)
    b.text(home, 498, t('Départ', 'Departure'), 32, INK, weight=700)
    b.lines(1042, 514, t(('Destination 1 :', 'les passagers'), ('Destination 1:', 'the passengers')), 32, INK, weight=700, gap=1.2)
    b.lines(852, 612, t(('Destination 2 :', 'ravitailler'), ('Destination 2:', 'refuel')), 32, INK, 'start', 700, 1.2)


@diagram('ATPL_033_114')
def pro_033_114(b, t):
    """Time above the route, fuel below it; every length follows from one headwind, a fifth of the airspeed."""
    home, far, route, sea = 130, 1070, 372, 612
    wind = .2
    equal = home + (far - home) * (1 + wind) / 2
    back = home + (far - home) * .8
    b.rect(30, sea, 1140, 86, SEA)
    for x, name in ((home, t('Départ', 'Departure')), (far, 'Destination')):
        b.path(f'M{x - 96} {sea + 4}Q{x - 60} {sea - 26} {x} {sea - 24}Q{x + 60} {sea - 26} {x + 96} {sea + 4}Z', LAND)
        b.rect(x - 50, sea - 30, 100, 9, INK, radius=2)
        b.line(x, sea - 34, x, 280, MUTED, 3, '3 9')
        b.text(x, 658, name, 32, INK, weight=700)
    b.line(home, route, far, route, INK, 5)
    airliner(b, 300, route - 2, .62)
    b.line((home + far) / 2, route - 14, (home + far) / 2, route + 14, INK, 5)
    b.text((home + far) / 2, route + 42, t('Milieu', 'Midpoint'), 28, INK, weight=700)

    # Time: two lengths, one duration
    y = 298
    b.arrow(equal, y, home + 4, y, BLUE, 12, size=34)
    b.arrow(equal, y, far - 4, y, BLUE, 12, size=34)
    for end in (home, far):
        clock(b, (equal + end) / 2, y, 34, BLUE)
    b.line(equal, 262, equal, route, BLUE, 8)
    b.circle(equal, route, 15, BLUE, INK, 4)
    b.lines(equal, 200, t(('Point équitemps (PET) :', 'même temps des deux côtés'), ('Point of equal time (PET):', 'same time both ways')), 32, PALE, weight=700, gap=1.25)

    # Fuel: the needle comes back to the edge of the reserve
    y = 470
    b.arrow(back, y, home + 4, y, ORANGE, 12, size=34)
    b.line(back, route, back, y + 2, ORANGE, 8)
    b.circle(back, route, 15, ORANGE, INK, 4)
    gauge(b, back + 82, y + 20, 56, RESERVE + (1 - RESERVE) * (1 - wind) / 2)
    gauge(b, home + 88, y + 80, 54, RESERVE)
    b.lines(590, 530, t(('Point de non-retour (PSR) :', 'dernier retour, réserves intactes'), ('Point of safe return (PSR):', 'last return, reserves intact')), 32, ORANGE, weight=700, gap=1.25)

    b.arrow(1156, 222, 966, 222, CYAN, 10, size=32)
    b.text(1061, 180, t('Vent', 'Wind'), 34, CYAN, weight=700)


@diagram('ATPL_033_117')
def pro_033_117(b, t):
    """The path only reaches the runway through the three gates, one after the other."""
    ground, level, near = 612, 420, 190
    descent = lambda x: level + (ground - 8 - level) * (x - near) / (1060 - near)
    b.rect(30, ground, 1140, 12, GROUND)
    b.rect(1010, ground - 5, 156, 10, INK, radius=2)
    gates = (330, 598, 866)
    post = lambda x: b.rect(x - 8, 330, 16, ground - 330, METAL, DARK, 2)
    for x in gates:
        post(x - 92)
    b.path(f'M120 {level}H{near - 24}Q{near} {level} {near + 24} {descent(near + 24):.1f}L1060 {ground - 8}H1120', stroke=BLUE, width=12, cap='butt')
    airliner(b, 112, level - 2, .64)
    names = (t(('L’aérodrome', 'convient'), ('Suitable', 'aerodrome')), t(('Météo : route', 'et arrivée'), ('Weather: route', 'and arrival')),
             t(('Réserve finale', 'intacte'), ('Final reserve', 'intact')))
    for x, color, name in zip(gates, (INK, CYAN, PINK), names):
        post(x + 92)   # in front of the path, which goes through the gate
        b.rect(x - 122, 136, 244, 208, PANEL, color, 6, 14)
        b.lines(x, 278, name, 30, color, weight=700, gap=1.15)
        b.circle(x, 346, 24, GREEN, DARK, 4)
        b.poly([(x - 11, 346), (x - 3, 355), (x + 12, 337)], stroke=DARK, width=6, closed=False)
    x = gates[0]
    b.poly([(x - 26, 238), (x - 12, 150), (x + 12, 150), (x + 26, 238)], '#0b1016', INK, 4)
    b.line(x, 158, x, 232, INK, 5, '12 9', 'butt')
    x = gates[1]
    sun(b, x + 36, 182, 20, AMBER)
    b.cloud(x - 8, 212, .96)
    x = gates[2]
    gauge(b, x - 26, 222, 60, .5)
    padlock(b, x + 78, 196, .72, PINK)

    clock(b, 66, 664, 27, METAL)
    pencil(b, 112, 660, 60, 35)
    b.text(142, 664, t('Heure d’arrivée révisée', 'Revised time of arrival'), 30, INK, 'start', 700)
    b.poly([(596, 690), (606, 650), (654, 650), (664, 690)], METAL)   # weighing scale
    b.rect(590, 638, 80, 9, INK, radius=3)
    b.circle(630, 671, 14, INK)
    b.line(630, 671, 638, 663, DARK, 4)
    b.text(686, 664, t('Masse à l’atterrissage révisée', 'Revised landing mass'), 30, INK, 'start', 700)
