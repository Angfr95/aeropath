"""Aerodrome signs, markings, signals and patterns (SERA Appendix 1, ICAO Annex 14 shapes)."""
import math
from .pen import AMBER, CYAN, DARK, GREY, INK, MUTED, PAPER, fit, polar, words

GRASS, ASPHALT, PAINT, YELLOW, STOP_RED = '#3c6a3f', '#4b5158', '#f5f5f2', '#ffd21f', '#d0122d'
BEARINGS = {'N': 0, 'NE': 45, 'E': 90, 'SE': 135, 'S': 180, 'SW': 225, 'W': 270, 'NW': 315}
ARROWS = {'↑': 0, '↗': 45, '→': 90, '↘': 135, '↓': 180, '↙': 225, '←': 270, '↖': 315}
SIGN_COLOURS = {  # background, lettering, border
    'mandatory': (STOP_RED, '#ffffff', '#ffffff'), 'no_entry': (STOP_RED, '#ffffff', '#ffffff'),
    'location': ('#0a0d10', YELLOW, YELLOW), 'direction': (YELLOW, '#0a0d10', '#0a0d10'),
    'exit': (YELLOW, '#0a0d10', '#0a0d10'), 'destination': (YELLOW, '#0a0d10', '#0a0d10'),
}


LETTER_WIDTHS = dict(zip('ABCDEFGHIJKLMNOPQRSTUVWXYZ', (.71, .66, .65, .76, .55, .54, .74, .79, .34, .46, .67, .52, .97, .82, .8, .64, .8, .68, .59, .6, .76, .7, 1.02, .7, .65, .62)))


def _glyph_width(character, size):
    return size * (1.05 if character in ARROWS else .4 if character in ' -' else LETTER_WIDTHS.get(character, .61))


def sign(pen, p, t):
    size, height, gap = 104, 164, 10
    boxes = []
    for item in p['items']:
        text = '' if item['type'] == 'no_entry' else item.get('text', '')
        boxes.append((item['type'], text, max(height, sum(_glyph_width(c, size) for c in text) + 60)))
    total = sum(width for *_, width in boxes) + gap * (len(boxes) - 1)
    pen.rect(-total / 2 - 60, 118, total + 120, 26, GRASS, radius=10)
    x = -total / 2
    for kind, text, width in boxes:
        ground, ink, border = SIGN_COLOURS[kind]
        for leg in (x + width * .25, x + width * .75):
            pen.rect(leg - 7, height / 2, 14, 44, '#8894a1')
        pen.rect(x, -height / 2, width, height, ground, '#20262d', 4, 10)
        pen.rect(x + 9, -height / 2 + 9, width - 18, height - 18, 'none', border, 4, 6)
        if kind == 'no_entry':
            pen.circle(x + width / 2, 0, 52, 'none', ink, 11)
            pen.rect(x + width / 2 - 33, -8, 66, 16, ink)
        cursor = x + (width - sum(_glyph_width(c, size) for c in text)) / 2
        for character in text:
            advance = _glyph_width(character, size)
            if character in ARROWS:
                with pen.group(f'translate({cursor + advance / 2:.1f} 0) rotate({ARROWS[character]})'):
                    pen.line(0, 44, 0, -20, ink, 15, cap='butt')
                    pen.poly([(0, -52), (-32, -10), (32, -10)], ink)
            elif character != ' ':
                pen.text(cursor + advance / 2, 0, character, size, ink, weight=700)
            cursor += advance
        x += width + gap
    return total + 130, 320


def _runway(pen, left=-460, right=460, half=125):
    pen.rect(-480, -270, 960, 540, GRASS, radius=18)
    pen.rect(left, -half, right - left, half * 2, ASPHALT)
    for y in (-half + 7, half - 7):
        pen.line(left, y, right, y, PAINT, 5, cap='butt')


def _threshold(pen, x, number='27', half=125):
    """Threshold stripes then the designator, read by a pilot approaching from the left."""
    for i in range(8):
        y = (-half + 26) + i * 24 + (22 if i > 3 else 0)
        pen.rect(x, y - 3, 92, 13, PAINT)
    pen.text(x + 150, 0, number, 96, PAINT, weight=700, turn=90)


def _centreline(pen, start, end=460):
    x = start
    while x < end:
        pen.rect(x, -4, min(58, end - x), 8, PAINT)
        x += 96


def _focus(pen, x, y, w, h):
    pen.path(f'M{x} {y}h{w}v{h}h{-w}Z', stroke=AMBER, width=6, dash='16 11')


def marking(pen, p, t):
    code = p['code']
    if code in ('holding_a', 'holding_b'):
        pen.rect(-480, -270, 960, 540, GRASS, radius=18)
        if code == 'holding_a':
            pen.rect(-460, -240, 920, 170, ASPHALT)
            for y in (-233, -77):
                pen.line(-460, y, 460, y, PAINT, 5, cap='butt')
            for i in range(8):
                pen.rect(-420 + i * 110, -159, 62, 8, PAINT)
            pen.text(-300, -112, t('PISTE', 'RUNWAY'), 28, INK, weight=700)
        else:  # the taxiway goes on: a pattern A stands farther along, never shown here
            pen.rect(-120, -270, 240, 210, ASPHALT)
            pen.line(0, -60, 0, -270, YELLOW, 7, cap='butt')
            pen.arrow(-240, -60, -240, -190, PAINT, 8, size=30)
            pen.lines(-262, -125, [t('vers la', 'to the'), t('piste', 'runway')], 28, INK, 'end', 700)
        pen.rect(-120, -70, 240, 326, ASPHALT)
        pen.line(0, 256, 0, 90, YELLOW, 7, cap='butt')
        pen.line(0, 0, 0, -70, YELLOW, 7, cap='butt')
        if code == 'holding_a':
            for y in (8, 28):
                pen.path(f'M-120 {y}H120', stroke=YELLOW, width=9, dash='27 26', cap='butt')
            for y in (54, 74):
                pen.line(-120, y, 120, y, YELLOW, 9, cap='butt')
        else:
            for y in (14, 74):
                pen.line(-120, y, 120, y, YELLOW, 9, cap='butt')
            for x in range(-96, 97, 48):
                for offset in (-7, 7):
                    pen.line(x + offset, 14, x + offset, 74, YELLOW, 7, cap='butt')
        pen.aeroplane(0, 180, .72, 0, INK)
        pen.lines(270, 160, [t('Avion', 'Aeroplane'), t('au roulage', 'taxiing')], 28, INK)
        return 960, 540
    if code == 'vor_check':
        pen.rect(-480, -270, 960, 540, ASPHALT, radius=18)
        pen.line(-480, 130, 480, 130, YELLOW, 8, cap='butt')
        pen.circle(0, 0, 150, 'none', PAINT, 14)
        pen.circle(0, 0, 118, 'none', YELLOW, 12)
        pen.arrow(0, 118, 0, -118, YELLOW, 12, size=40)
        return 960, 540
    _runway(pen)
    if code == 'closed_cross':
        for turn in (45, -45):
            with pen.group(f'rotate({turn})'):
                pen.rect(-150, -19, 300, 38, PAINT)
    elif code == 'threshold':
        _threshold(pen, -420); _centreline(pen, -190)
        _focus(pen, -432, -112, 116, 224)
    elif code == 'runway_number':
        _threshold(pen, -420); _centreline(pen, -190)
        _focus(pen, -324, -78, 108, 156)
    elif code == 'displaced_threshold':
        for x in (-440, -310):
            pen.arrow(x, 0, x + 96, 0, PAINT, 9, size=30)
        pen.rect(-158, -118, 15, 236, PAINT)
        _threshold(pen, -128); _centreline(pen, 104)
    elif code == 'pre_threshold_chevrons':
        for x in (-452, -372, -292):
            pen.poly([(x, -110), (x + 62, 0), (x, 110)], 'none', YELLOW, 13, closed=False)
        _threshold(pen, -196); _centreline(pen, 36)
    elif code in ('aiming_point', 'touchdown_zone'):
        _threshold(pen, -440); _centreline(pen, -210)
        for side in (-1, 1):
            pen.rect(40, side * 66 - 22, 150, 44, PAINT)
            for x, count in ((-120, 3), (270, 2)):
                for i in range(count):
                    pen.rect(x, side * (36 + i * 24) - 7, 84, 14, PAINT)
        if code == 'aiming_point':
            _focus(pen, 26, -104, 178, 208)
        else:
            _focus(pen, -134, -112, 112, 224); _focus(pen, 256, -112, 112, 224)
    elif code == 'runway_turn_pad':
        pen.path('M120 124Q180 250 300 236H460V124Z', ASPHALT, ASPHALT, 2)
        pen.path('M-460 0H140Q200 200 330 190Q430 180 420 60Q410 0 300 0', stroke=YELLOW, width=8)
    return 960, 540


def ground_signal(pen, p, t):
    code = p['code']
    if code not in ('black_c_on_yellow', 'runway_digits'):
        pen.rect(-260, -260, 520, 520, '#22402a', PAINT, 12, 6)
    if code in ('red_square_yellow_cross', 'red_square_one_yellow_diagonal'):
        clip = pen.clip('<rect x="-170" y="-170" width="340" height="340"/>')
        with pen.group(clip=clip):
            pen.rect(-170, -170, 340, 340, STOP_RED)
            pen.line(-190, 190, 190, -190, YELLOW, 46, cap='butt')
            if code == 'red_square_yellow_cross':
                pen.line(-190, -190, 190, 190, YELLOW, 46, cap='butt')
    elif code in ('white_dumbbell', 'white_dumbbell_black_bars'):
        pen.rect(-120, -20, 240, 40, PAINT)
        for x in (-130, 130):
            pen.circle(x, 0, 78, PAINT)
            if code == 'white_dumbbell_black_bars':
                pen.rect(x - 15, -76, 30, 152, '#0a0d10')
    elif code == 'white_t':
        pen.rect(-170, -140, 52, 280, PAINT)
        pen.rect(-118, -26, 300, 52, PAINT)
    elif code == 'right_hand_arrow':
        shape = [(-130, 170), (-130, -96), (70, -96), (70, -150), (180, -66), (70, 18), (70, -36), (-70, -36), (-70, 170)]
        pen.poly(shape, YELLOW, STOP_RED, 14)
    elif code == 'double_white_cross':
        pen.rect(-190, -22, 380, 44, PAINT)
        for x in (-78, 78):
            pen.rect(x - 22, -130, 44, 260, PAINT)
    elif code == 'white_cross':
        for turn in (45, -45):
            with pen.group(f'rotate({turn})'):
                pen.rect(-190, -30, 380, 60, PAINT)
    elif code == 'black_c_on_yellow':
        pen.rect(-190, -190, 380, 380, YELLOW, '#0a0d10', 12, 6)
        pen.text(0, 0, 'C', 300, '#0a0d10', weight=700)
    elif code == 'runway_digits':
        pen.rect(-230, -170, 460, 340, PAINT, '#0a0d10', 10, 8)
        pen.text(0, -16, p.get('text', '09'), 250, '#0a0d10', weight=700)
        pen.rect(-150, 104, 300, 20, '#0a0d10')
    return 540, 540


def papi(pen, p, t):
    pen.rect(-480, -270, 960, 540, '#1d3a2a', radius=18)
    pen.path('M-480 -120H480V-252Q480-270 462-270H-462Q-480-270-480-252Z', '#223a57')
    far, near = (26, 110) if p.get('narrow') else (60, 250)
    pen.poly([(-far, -120), (far, -120), (near, 270), (-near, 270)], '#3d434a', PAINT, 5)
    for i, (y, width, length) in enumerate(((-90, 4, 26), (-40, 6, 40), (30, 9, 56), (120, 12, 74))):
        pen.poly([(-width / 2, y), (width / 2, y), (width / 2 + 2, y + length), (-width / 2 - 2, y + length)], PAINT)
    for i in range(4):
        x = -408 + i * 66
        colour = '#ffffff' if i < p['white'] else '#ff2a3c'
        pen.circle(x, 20, 40, colour, opacity=.18)
        pen.circle(x, 20, 26, colour, '#0a0d10', 3)
        pen.line(x, 46, x, 72, '#8894a1', 6)
    pen.text(300, -196, t('Piste vue en finale', 'Runway seen on final'), 28, INK)
    return 960, 540


def circuit(pen, p, t):
    """Pattern drawn with north up; letters stay upright."""
    course = int(''.join(c for c in p['rwy'] if c.isdigit())) * 10
    side = -1 if p['hand'] == 'left' else 1
    half, reach, offset = 130, 265, 215
    turn = math.radians(course)

    def place(x, y):  # local frame: landing direction upwards
        return x * math.cos(turn) - y * math.sin(turn), x * math.sin(turn) + y * math.cos(turn)
    corners = [(0, -reach), (side * offset, -reach), (side * offset, reach), (0, reach)]
    outline = [(0, half)] + [(0, -half)] + corners + [(0, half)]
    spread = [place(*point) for point in corners] + [place(0, half), place(0, -half)]
    middle_x = (min(x for x, _ in spread) + max(x for x, _ in spread)) / 2
    middle_y = (min(y for _, y in spread) + max(y for _, y in spread)) / 2
    with pen.group(f'translate({-middle_x:.1f} {-middle_y:.1f})'):
        for start, end in zip([(0, -half)] + corners, corners + [(0, half)]):
            a, b = place(*start), place(*end)
            pen.line(*a, *b, CYAN, 5)
            pen.arrow(*a, a[0] + (b[0] - a[0]) * .3, a[1] + (b[1] - a[1]) * .3, CYAN, 5, size=24)
        with pen.group(f'rotate({course})'):
            pen.rect(-19, -half, 38, half * 2, ASPHALT, PAINT, 4)
            pen.path(f'M0 {-half + 46}V{half - 46}', stroke=PAINT, width=4, dash='20 14', cap='butt')
        opposite = (int(course / 10) + 18 - 1) % 36 + 1
        for label, y in ((p['rwy'], half - 24), (f'{opposite:02d}', -half + 24)):
            with pen.group(f'rotate({course}) translate(0 {y})' + ('' if y > 0 else ' rotate(180)')):
                pen.text(0, 0, label, 26, PAINT, weight=700)
        spots = {'upwind': (0, -(half + reach) / 2 - 8), 'crosswind': (side * offset * .55, -reach), 'downwind': (side * offset, 30),
                 'base': (side * offset * .55, reach), 'final': (0, (half + reach) / 2 + 8), 'overhead': (0, 0)}
        for letter, leg in p['points'].items():
            pen.marker(*place(*spots[leg]), letter, r=26)
        if p.get('wind') is not None:
            x, y = polar(44, p['wind'])
            centre = place(side * offset / 2, -95)
            pen.arrow(centre[0] + x, centre[1] + y, centre[0] - x, centre[1] - y, AMBER, 9, size=28)
            label = place(side * offset / 2, 45)
            pen.text(*label, t(f'Vent {p["wind"]:03d}°', f'Wind {p["wind"]:03d}°'), 28, AMBER)
    width = max(x for x, _ in spread) - min(x for x, _ in spread)
    height = max(y for _, y in spread) - min(y for _, y in spread)
    north = -width / 2 - 95
    pen.arrow(north, 60, north, -50, MUTED, 5, size=22)
    pen.text(north, -76, 'N', 30, MUTED, weight=700)
    return width + 330, height + 110


def light_gun(pen, p, t):
    colours = {'green': '#35d07f', 'red': '#ff3b4e', 'white': '#ffffff'}
    colour, airborne = colours[p['colour']], p['to'] == 'air'
    pen.rect(-480, 190, 960, 70, GRASS, radius=10)
    pen.poly([(-420, 190), (-405, -40), (-335, -40), (-320, 190)], '#7f8c99', DARK, 3)
    pen.poly([(-440, -40), (-300, -40), (-318, -110), (-422, -110)], '#9fd3ea', DARK, 4)
    pen.rect(-432, -126, 124, 16, '#5a6672', radius=4)
    target = (250, -120) if airborne else (250, 150)
    pen.path(f'M-296 -78L{target[0] - 95} {target[1]}', stroke=colour, width=12, dash='34 26' if p['flashing'] else None, cap='butt')
    pen.circle(-300, -78, 20, colour, DARK, 3)
    x, y = target
    if airborne:
        pen.path(f'M{x-90} {y}q10-26 60-28h70l30-34h16l-8 36q14 6 8 18q-30 14-100 14h-50q-26 0-26-6Z', INK, DARK, 3)
        pen.path(f'M{x-20} {y-4}h64l-12 14h-60Z', '#b9c6d3', DARK, 2)
    else:
        pen.path(f'M{x-90} {y}q10-26 60-28h70l30-34h16l-8 36q14 6 8 18q-30 14-100 14h-50q-26 0-26-6Z', INK, DARK, 3)
        for wheel in (-50, 26):
            pen.circle(x + wheel, y + 28, 13, DARK, INK, 3)
    names = {'green': ('vert', 'green'), 'red': ('rouge', 'red'), 'white': ('blanc', 'white')}
    french, english = names[p['colour']]
    kind = t(f'Série d’éclats {french}s', f'Series of {english} flashes') if p['flashing'] else t(f'Feu {french} continu', f'Steady {english} light')
    pen.text(20, -210, kind, 38, INK, weight=600)
    pen.text(20, 228, t('Avion en vol', 'Aeroplane in flight') if airborne else t('Avion au sol', 'Aeroplane on the ground'), 28, INK)
    return 980, 520


# Marshaller seen by the pilot: the signaller's right arm is on the left of the picture.
# Each arm: elbow, hand, wand tip. `ghost` is where the movement starts, `sweep` its arrows.
OUT, UP = (-122, -98), (-152, -158)
POSES = {
    'straight_ahead': dict(left=[(-118, -92), (-160, -140), (-196, -190)], right=[(118, -92), (160, -140), (196, -190)],
                           ghost=[[(-118, -92), (-184, -78), (-246, -66)], [(118, -92), (184, -78), (246, -66)]],
                           sweep=['M-262 -92Q-262 -176 -204 -220', 'M262 -92Q262 -176 204 -220']),
    'turn_left': dict(left=[(-118, -98), (-186, -98), (-256, -98)], right=[(118, -92), (160, -140), (196, -190)],
                      ghost=[None, [(118, -92), (184, -78), (246, -66)]], sweep=['M262 -92Q262 -176 204 -220']),
    'turn_right': dict(left=[(-118, -92), (-160, -140), (-196, -190)], right=[(118, -98), (186, -98), (256, -98)],
                       ghost=[[(-118, -92), (-184, -78), (-246, -66)], None], sweep=['M-262 -92Q-262 -176 -204 -220']),
    'stop': dict(left=[(-86, -176), (-34, -226), (36, -272)], right=[(86, -176), (34, -226), (-36, -272)],
                 ghost=[[(-118, -98), (-186, -98), (-256, -98)], [(118, -98), (186, -98), (256, -98)]],
                 sweep=['M-262 -130Q-220 -250 -80 -286', 'M262 -130Q220 -250 80 -286']),
    'emergency_stop': dict(left=[(-86, -176), (-34, -226), (36, -272)], right=[(86, -176), (34, -226), (-36, -272)],
                           ghost=[[(-104, -148), (-150, -196), (-196, -244)], [(104, -148), (150, -196), (196, -244)]],
                           sweep=['M-60 -292Q-130 -296 -186 -270', 'M60 -292Q130 -296 186 -270'], both=True),
    'slow_down': dict(left=[(-104, -46), (-158, -14), (-214, -34)], right=[(104, -46), (158, -14), (214, -34)],
                      ghost=[[(-104, -46), (-146, 22), (-196, 44)], [(104, -46), (146, 22), (196, 44)]],
                      sweep=['M-236 -44Q-256 6 -218 56', 'M236 -44Q256 6 218 56'], both=True),
    'chocks_in': dict(left=[(-66, -166), (-60, -232), (-10, -236)], right=[(66, -166), (60, -232), (10, -236)],
                      sweep=['M-150 -278H-30', 'M150 -278H30']),
    'chocks_out': dict(left=[(-66, -166), (-60, -232), (-128, -236)], right=[(66, -166), (60, -232), (128, -236)],
                       sweep=['M-40 -278H-170', 'M40 -278H170']),
    'start_engine': dict(left=[(-112, -122), (-140, -180), (-158, -246)], right=[(118, -120), (184, -152), (250, -184)],
                         sweep=['M-232 -262A76 20 0 1 1 -100 -252']),
    'cut_engine': dict(left=[(-88, -78), (-4, -112), (74, -112)], right=[(80, -44), (92, 24), (104, 84)],
                       sweep=['M70 -142H-86']),
    'brakes_on': dict(left=[(-108, -92), (-128, -160), None], right=[(80, -44), (92, 24), (104, 84)], hand=True),
}


def _arm(pen, shoulder, joints, opacity=1):
    elbow, hand, tip = joints
    with pen.group():
        pen.path(f'M{shoulder[0]} {shoulder[1]}L{elbow[0]} {elbow[1]}L{hand[0]} {hand[1]}', stroke='#c3ccd6', width=27, opacity=opacity)
        if tip:
            pen.path(f'M{hand[0]} {hand[1]}L{tip[0]} {tip[1]}', stroke='#ff9a3d', width=13, opacity=opacity)
        pen.circle(*hand, 16, '#f0c9a4', opacity=opacity)


def marshal(pen, p, t):
    pose = POSES[p['code']]
    shoulders = [(-50, -98), (50, -98)]
    for x in (-24, 24):
        pen.path(f'M{x} 40L{x * 1.5} 226', stroke='#8f9cab', width=42)
        pen.path(f'M{x * 1.5 - 6 * (x < 0)} 240h{16 if x > 0 else -16}', stroke='#1b2430', width=20)
    for shoulder, ghost in zip(shoulders, pose.get('ghost') or []):
        if ghost:
            _arm(pen, shoulder, ghost, .34)
    pen.rect(-58, -122, 116, 176, '#1f2a36', '#e9edf1', 3, 20)
    for x in (-30, 30):
        pen.line(x, -118, x, 50, '#e8f06a', 11, cap='butt')
    pen.line(-56, 6, 56, 6, '#e8f06a', 11, cap='butt')
    pen.circle(0, -158, 31, '#f0c9a4', '#1b2430', 2)
    pen.path('M-32 -160A32 32 0 0 1 32 -160', stroke='#1b2430', width=8)
    for x in (-34, 34):
        pen.rect(x - 8, -170, 16, 26, '#1b2430', radius=6)
    for shoulder, joints in zip(shoulders, (pose['left'], pose['right'])):
        _arm(pen, shoulder, joints)
    if pose.get('hand'):
        x, y = pose['left'][1]
        for dx in (-13, -5, 4, 12):
            pen.line(x + dx, y - 8, x + dx * 1.35, y - 36, '#f0c9a4', 7)
        pen.circle(x - 78, y - 10, 19, '#f0c9a4', '#1b2430', 2)
        pen.arrow(x - 22, y - 14, x - 54, y - 12, CYAN, 5, size=16)
    head = pen.uid('head')
    pen.add(f'<defs><marker id="{head}" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4.4" markerHeight="4.4" orient="auto-start-reverse"><path d="M0 0L10 5L0 10Z" fill="{CYAN}"/></marker></defs>')
    for sweep in pose.get('sweep', []):
        start = f' marker-start="url(#{head})"' if pose.get('both') else ''
        pen.add(f'<path d="{sweep}" fill="none" stroke="{CYAN}" stroke-width="6" marker-end="url(#{head})"{start}/>')
    pen.text(0, 290, t('Placeur vu du poste de pilotage', 'Marshaller seen from the cockpit'), 28, MUTED)
    return 620, 620


def vac(pen, p, t):
    """Fictitious aerodrome chart: plan view on the left, data block on the right."""
    pen.rect(-580, -320, 1160, 640, PAPER, GREY, 3, 14)
    clip = pen.clip('<rect x="-580" y="-320" width="760" height="640" rx="14"/>')
    longest = max(r['length_m'] for r in p['runways'])
    scale, cx, cy = 330 / longest, -200, 0
    names, clear = [], -_vac_side(p)
    with pen.group(clip=clip):
        for i, runway in enumerate(p['runways']):
            first, second = runway['qfu'].split('/')
            course = int(''.join(c for c in first if c.isdigit())) * 10
            length = runway['length_m'] * scale
            width = max(14, min(34, runway['width_m'] * .7))
            paved = 'herbe' not in runway['surface'].lower() and 'grass' not in runway.get('surface_en', '').lower() and 'gazon' not in runway['surface'].lower()
            shift = 0
            if i and any(abs(int(''.join(c for c in o['qfu'].split('/')[0] if c.isdigit())) * 10 - course) < 5 for o in p['runways'][:i]):
                shift = 62
            with pen.group(f'translate({cx} {cy}) rotate({course}) translate({shift} 0)'):
                pen.rect(-width / 2, -length / 2, width, length, '#6a727b' if paved else '#b9d3a0', DARK, 3)
                if paved:
                    pen.path(f'M0 {-length / 2 + 20}V{length / 2 - 20}', stroke='#ffffff', width=3, dash='16 12', cap='butt')
            for label, y in ((first, length / 2 - 4), (second, 4 - length / 2)):  # beside the runway end, off the circuit
                names.append((*_turned(shift + clear * (width / 2 + 28), y, course, cx, cy), label))
        _vac_circuit(pen, p, t, cx, cy, scale)
        for x, y, label in names:
            pen.text(x, y, label, 30, DARK, weight=700, halo=PAPER)
        for letter, (x, y) in (p.get('points') or {}).items():
            pen.marker(-580 + x * 7.6, 320 - y * 6.4, letter)
        pen.arrow(-540, -190, -540, -270, DARK, 4, size=18)
        pen.text(-540, -292, 'N', 26, DARK, weight=700)
        pen.line(-556, 292, -556 + 500 * scale, 292, DARK, 5, cap='butt')
        pen.text(-556 + 500 * scale + 14, 292, '500 m', 22, DARK, 'start')
    x, y = 200, -286
    pen.line(180, -320, 180, 320, GREY, 2)
    pen.text(x, y, p['name'], fit(p['name'], 360, 32), DARK, 'start', 700)
    rows = [t(f'ALT AD : {p["elev_ft"]} ft', f'AD ELEV: {p["elev_ft"]} ft'), str(p['freq'])]
    for value in rows:
        y += 42
        pen.text(x, y, value, fit(value, 360, 25), DARK, 'start')
    y += 26
    for runway in p['runways']:
        y += 34
        pen.text(x, y, t('Piste ', 'Runway ') + runway['qfu'], 25, DARK, 'start', 700)
        surface = runway['surface'] if t(1, 0) else runway.get('surface_en', runway['surface'])
        value = f'{runway["length_m"]} × {runway["width_m"]} m · {surface}'
        y += 32
        pen.text(x, y, value, fit(value, 360, 23), DARK, 'start')
        for qfu, metres in (runway.get('lda') or {}).items():
            y += 30
            pen.text(x, y, f'LDA {qfu} : {metres} m' if t(1, 0) else f'LDA {qfu}: {metres} m', 23, DARK, 'start')
        y += 8
    notes = (p.get('notes') if t(1, 0) else p.get('notes_en') or p.get('notes')) or []
    y += 22
    for note in notes:
        line = ''
        for word in words(note) + ['']:
            if word and len(line) + len(word) < 33:
                line = f'{line} {word}'.strip()
                continue
            y += 27
            pen.text(x, y, line, 21, '#8a1f2d', 'start')
            line = word
        y += 6
    return 1160, 640


def _turned(x, y, course, cx, cy):
    """Chart position of a point given in the frame of a runway, landing direction upwards."""
    turn = math.radians(course)
    return cx + x * math.cos(turn) - y * math.sin(turn), cy + x * math.sin(turn) + y * math.cos(turn)


def _vac_side(p):
    """Side of the circuit in the frame of the first QFU: 1 to its right, -1 to its left."""
    if not p.get('circuit'):
        return -1
    course = int(''.join(c for c in p['runways'][0]['qfu'].split('/')[0] if c.isdigit())) * 10
    return 1 if math.sin(math.radians(BEARINGS[p['circuit']['side']] - course)) > 0 else -1


def _vac_circuit(pen, p, t, cx, cy, scale):
    pattern = p.get('circuit')
    if not pattern:
        return
    course = int(''.join(c for c in pattern['rwy'] if c.isdigit())) * 10
    runway = next((r for r in p['runways'] if pattern['rwy'] in r['qfu'].split('/')), p['runways'][0])
    half = runway['length_m'] * scale / 2
    side = 1 if math.sin(math.radians(BEARINGS[pattern['side']] - course)) > 0 else -1
    reach, offset = half + 78, 210
    place = lambda x, y: _turned(x, y, course, cx, cy)
    corners = [(0, -reach), (side * offset, -reach), (side * offset, reach), (0, reach)]
    for start, end in zip([(0, -half)] + corners, corners + [(0, half)]):
        pen.arrow(*place(*start), *place(*end), '#1f5fbf', 4, at_end=False, size=20)
    x, y = place(side * offset / 2, 0)
    pen.text(x, y, t(f'{pattern["height_ft"]} ft ASFC', f'{pattern["height_ft"]} ft AGL'), 24, '#1f5fbf', weight=700, halo=PAPER)
