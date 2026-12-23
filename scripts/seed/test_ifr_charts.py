"""The IFR charts must draw what their parameters say: courses, sides, sectors, distances and altitudes."""
import json
import math
import re
import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'illustrations'))
import figures
from figures import ifr_charts as charts


def bearing(a, b):
    """Direction from a to b on a chart with north up, in degrees."""
    return math.degrees(math.atan2(b[0] - a[0], a[1] - b[1])) % 360


def gap(first, second):
    """Smallest angle between two directions."""
    return abs((first - second + 180) % 360 - 180)


def _arc(start, radius, large, sweep, end):
    """Points of a circular arc of an SVG path."""
    half = math.dist(start, end) / 2
    radius = max(radius, half)
    middle = (start[0] + end[0]) / 2, (start[1] + end[1]) / 2
    ux, uy = (end[0] - start[0]) / (2 * half), (end[1] - start[1]) / (2 * half)
    reach = math.sqrt(max(0, radius ** 2 - half ** 2)) * (1 if large != sweep else -1)
    cx, cy = middle[0] - uy * reach, middle[1] + ux * reach
    first, last = math.atan2(start[1] - cy, start[0] - cx), math.atan2(end[1] - cy, end[0] - cx)
    turn = (last - first) % (2 * math.pi) if sweep else -((first - last) % (2 * math.pi))
    return [(cx + radius * math.cos(first + turn * i / 24), cy + radius * math.sin(first + turn * i / 24)) for i in range(1, 25)]


def trace(d):
    """Points along an SVG path made of absolute M, L, A, Q and Z commands."""
    points = []
    for command, values in re.findall(r'([MLAQZ])([^MLAQZ]*)', d):
        n = [float(v) for v in re.findall(r'-?\d+(?:\.\d+)?', values)]
        if command in 'ML':
            points += zip(n[::2], n[1::2])
        elif command == 'A':
            points += _arc(points[-1], n[0], n[3], n[4], (n[5], n[6]))
        elif command == 'Q':
            a = points[-1]
            points += [tuple((1 - u) ** 2 * p + 2 * u * (1 - u) * q + u * u * r for p, q, r in zip(a, n[:2], n[2:4])) for u in (k / 12 for k in range(1, 13))]
        else:
            points.append(points[0])
    return points


def inside(point, outline):
    x, y = point
    return sum((y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1) for (x1, y1), (x2, y2) in zip(outline, outline[1:] + outline[:1])) % 2 == 1


class Shape:
    def __init__(self, element):
        self.d, self.fill, self.stroke = element.get('d'), element.get('fill'), element.get('stroke')
        self.width, self.dash = float(element.get('stroke-width') or 0), element.get('stroke-dasharray')
        self.points = trace(self.d) if re.fullmatch(r'[MLAQZ\d\s.,-]+', self.d) else []


class Text:
    def __init__(self, element):
        self.value, self.size = element.text, float(element.get('font-size'))
        self.half_w, self.half_h = len(self.value) * self.size * .28, self.size * .36
        shift = {'start': self.half_w, 'end': -self.half_w}.get(element.get('text-anchor'), 0)
        self.x, self.y = float(element.get('x')) + shift, float(element.get('y')) - self.size * .35
        self.color, self.turn = element.get('fill'), element.get('transform')

    @property
    def at(self):
        return self.x, self.y

    def touches(self, line):
        """True when a broken line passes through the letters."""
        for a, b in zip(line, line[1:]):
            for i in range(41):
                x, y = a[0] + (b[0] - a[0]) * i / 40, a[1] + (b[1] - a[1]) * i / 40
                if abs(x - self.x) < self.half_w and abs(y - self.y) < self.half_h:
                    return True
        return False


class Drawing:
    """A rendered figure read back from its SVG, in the units of the figure."""

    def __init__(self, kind, params, lang='fr'):
        root = ET.fromstring(figures.render(kind, params, lang))
        main = next(node for node in root if node.tag.endswith('}g'))
        self.shapes = [Shape(e) for e in main.iter() if e.tag.endswith('}path')]
        self.texts = [Text(e) for e in main.iter() if e.tag.endswith('}text')]
        self.circles = [e for e in main.iter() if e.tag.endswith('}circle')]
        self.rects = [e for e in main.iter() if e.tag.endswith('}rect')]

    def text(self, value):
        found = [text for text in self.texts if text.value == value]
        assert len(found) == 1, f'{value!r} is written {len(found)} times in {[text.value for text in self.texts]}'
        return found[0]

    def written(self):
        return ' '.join(text.value for text in self.texts)


# ------------------------------------------------------------------ holding pattern
HOLDING = {'inbound': 270, 'turn': 'R', 'fix': 'KOLIV'}


def racetrack(drawing):
    """Inbound leg start, fix, start and end of the outbound leg, then every point of the pattern in flight order."""
    shape = next(s for s in drawing.shapes if s.d.count('A') == 2 and s.fill == 'none')
    corners = [tuple(map(float, pair)) for pair in re.findall(r'(-?[\d.]+) (-?[\d.]+)(?=[LAZ]|$)', shape.d)]
    return corners[0], corners[1], corners[2], corners[3], shape.points


class Holding(unittest.TestCase):
    def test_the_inbound_leg_is_flown_to_the_fix_on_the_inbound_course(self):
        for inbound in (0, 45, 90, 137, 270, 355):
            with self.subTest(inbound=inbound):
                start, fix, *_ = racetrack(Drawing('holding', dict(HOLDING, inbound=inbound)))
                self.assertLess(gap(bearing(start, fix), inbound), .5)

    def test_the_pattern_lies_on_the_side_of_the_turns(self):
        for turn, offset in (('R', 90), ('L', -90)):
            for inbound in (20, 90, 200, 330):
                with self.subTest(turn=turn, inbound=inbound):
                    start, fix, abeam, end, points = racetrack(Drawing('holding', dict(HOLDING, inbound=inbound, turn=turn)))
                    self.assertLess(gap(bearing(fix, abeam), inbound + offset), .5)
                    self.assertLess(gap(bearing(abeam, end), inbound + 180), .5, 'the outbound leg must be parallel to the inbound leg')
                    # The turn over the fix is flown beyond it, never back over the inbound leg.
                    ahead = max(points, key=lambda q: math.dist(q, start))
                    self.assertLess(gap(bearing(start, ahead), inbound), 45)

    def test_an_arrival_reaches_the_fix_on_its_own_track(self):
        drawing = Drawing('holding', dict(HOLDING, arrivals=[{'id': 'A', 'track': 145}, {'id': 'B', 'track': 30}]))
        _, fix, *_ = racetrack(drawing)
        lines = [s.points for s in drawing.shapes if s.stroke == charts.ARRIVAL]
        self.assertEqual([145, 30], [round(bearing(line[0], fix)) for line in lines])
        for name, line in zip('AB', lines):
            others = [other for other in lines if other is not line]
            badge = drawing.text(name).at
            self.assertLess(math.dist(badge, line[0]), min(math.dist(badge, other[0]) for other in others), 'the letter stands at the other arrival')
        self.assertIn('145°', drawing.written())
        self.assertIn('030°', drawing.written())

    def test_the_entry_sectors_are_those_of_doc_8168(self):
        """Doc 8168 vol. I, figure II-6-2-1: 110° parallel, 70° offset, 180° direct, mirrored for left turns."""
        expected = {
            ('R', 270): {145: 1, 195: 1, 95: 1, 85: 2, 25: 2, 15: 3, 270: 3, 205: 3},
            ('L', 270): {35: 1, 345: 1, 85: 1, 95: 2, 155: 2, 165: 3, 270: 3, 335: 3},
            ('R', 90): {300: 1, 15: 1, 230: 2, 205: 2, 90: 3, 30: 3, 195: 3},
            ('L', 40): {200: 1, 115: 1, 225: 2, 285: 2, 105: 3, 40: 3, 295: 3},
        }
        for (turn, inbound), tracks in expected.items():
            for track, sector in tracks.items():
                with self.subTest(turn=turn, inbound=inbound, track=track):
                    drawing = Drawing('holding', dict(HOLDING, inbound=inbound, turn=turn, sectors=True, arrivals=[{'id': 'A', 'track': track}]))
                    _, fix, *_ = racetrack(drawing)
                    areas = [s.points for s in drawing.shapes if s.fill in charts.SECTORS]
                    self.assertEqual(3, len(areas))
                    line = next(s.points for s in drawing.shapes if s.stroke == charts.ARRIVAL)
                    halfway = (line[0][0] + fix[0]) / 2, (line[0][1] + fix[1]) / 2
                    area = next(a for a in areas if inside(halfway, a))
                    self.assertTrue(inside(drawing.text(str(sector)).at, area), f'track {track} does not arrive in sector {sector}')

    def test_the_wind_arrow_blows_from_the_given_direction(self):
        drawing = Drawing('holding', dict(HOLDING, wind={'dir': 240, 'kt': 25}))
        shaft = next(s.points for s in drawing.shapes if s.stroke == charts.WIND)
        self.assertLess(gap(bearing(shaft[0], shaft[-1]), 60), 1)
        self.assertIn('240°/25 kt', drawing.written())

    def test_a_northerly_course_is_written_360(self):
        self.assertIn('360°', Drawing('holding', dict(HOLDING, inbound=0)).written())

    def test_no_label_is_crossed_by_the_pattern(self):
        for turn in 'RL':
            for inbound in (0, 45, 75, 105, 160, 200, 250, 285, 330):
                for extra in ({}, {'sectors': True}, {'arrivals': [{'id': 'A', 'track': inbound + 100}, {'id': 'B', 'track': inbound + 200}], 'sectors': True}):
                    drawing = Drawing('holding', dict(HOLDING, turn=turn, inbound=inbound, leg='1 min', wind={'dir': 200, 'kt': 30}, **extra))
                    *_, points = racetrack(drawing)
                    lines = [points] + [s.points for s in drawing.shapes if s.stroke == charts.ARRIVAL]
                    for text in drawing.texts:
                        if text.value not in 'AB':
                            for line in lines:
                                self.assertFalse(text.touches(line), f'{turn} {inbound} {list(extra)}: a line crosses {text.value}')

    def test_a_wrong_side_is_refused(self):
        with self.assertRaisesRegex(ValueError, 'turn'):
            figures.render('holding', dict(HOLDING, turn='droite'))


# ---------------------------------------------------------------- vertical profile
ILS = {'fixes': [{'name': 'IAF', 'dist': 14, 'alt': 4000}, {'name': 'IF', 'dist': 10, 'alt': 3000}, {'name': 'FAP', 'dist': 6.2, 'alt': 2400}],
       'gp': 3, 'min': {'label': 'DA', 'alt': 580}, 'thr_elev': 380}
VOR_PROFILE = {'fixes': [{'name': 'IAF', 'dist': 12, 'alt': 4000}, {'name': 'IF', 'dist': 9, 'alt': 3000}, {'name': 'FAF', 'dist': 5, 'alt': 2000}],
               'min': {'label': 'MDA', 'alt': 900}, 'mapt': 1, 'thr_elev': 400}


class Scale:
    """Distances and altitudes read back on a profile: from the axis, and from the first two fixes of the path."""

    def __init__(self, drawing, first, second):
        self.path = next(s.points for s in drawing.shapes if s.stroke == charts.APPROACH and s.width == charts.TRACK_WIDTH)
        self.missed = next(s.points for s in drawing.shapes if s.stroke == charts.MISSED and s.dash)
        zero, ten = drawing.text('0').x, min((x for x in drawing.texts if x.value.isdigit() and len(x.value) < 3), key=lambda x: x.x)
        self.zero, self.nm = zero, (zero - ten.x) / float(ten.value)
        (self.y1, a), (y2, b) = (self.path[0][1], first), (self.height(second[0]), second[1])
        self.first, self.foot = a, (y2 - self.y1) / (a - b)

    def height(self, distance):
        """Ordinate of the path at a distance from the threshold."""
        x = self.zero - distance * self.nm
        (x1, y1), (x2, y2) = next((a, b) for a, b in zip(self.path, self.path[1:]) if a[0] - .6 <= x <= b[0] + .6)
        return y1 + (y2 - y1) * (x - x1) / (x2 - x1)

    def feet(self, y):
        return self.first - (y - self.y1) / self.foot

    def miles(self, x):
        return (self.zero - x) / self.nm


class Profile(unittest.TestCase):
    def test_distances_and_altitudes_are_to_scale(self):
        scale = Scale(Drawing('profile', VOR_PROFILE), 4000, (9, 3000))
        self.assertAlmostEqual(12, scale.miles(scale.path[0][0]), delta=.05)
        self.assertAlmostEqual(2000, scale.feet(scale.height(5)), delta=10)
        self.assertGreater(scale.zero, scale.path[0][0], 'the runway stands on the right')

    def test_the_glide_path_is_drawn_from_its_interception_to_the_decision_altitude(self):
        scale = Scale(Drawing('profile', ILS), 4000, (10, 3000))
        self.assertAlmostEqual(2400, scale.feet(scale.height(6.2)), delta=10)
        self.assertAlmostEqual(318.4, scale.feet(scale.height(5)) - scale.feet(scale.height(4)), delta=4)   # 3 degrees
        self.assertAlmostEqual(580, scale.feet(scale.path[-1][1]), delta=10)
        self.assertAlmostEqual(.47, scale.miles(scale.path[-1][0]), delta=.03)   # (580 - 380 - 50) / 318.4

    def test_the_intermediate_segment_ends_level_before_the_glide_path(self):
        scale = Scale(Drawing('profile', ILS), 4000, (10, 3000))
        self.assertAlmostEqual(2400, scale.feet(scale.height(6.7)), delta=10)

    def test_the_interception_is_computed_when_no_fix_marks_it(self):
        params = dict(ILS, fixes=[{'name': 'IAF', 'dist': 14, 'alt': 4000}, {'name': 'IF', 'dist': 10, 'alt': 2400}])
        scale = Scale(Drawing('profile', params), 4000, (10, 2400))
        self.assertAlmostEqual(2400, scale.feet(scale.height(6.3)), delta=10)
        self.assertLess(scale.feet(scale.height(5.8)), 2300)

    def test_without_glide_path_the_aircraft_levels_at_the_mda_until_the_mapt(self):
        scale = Scale(Drawing('profile', VOR_PROFILE), 4000, (9, 3000))
        level, mapt = scale.path[-2:]
        self.assertAlmostEqual(900, scale.feet(level[1]), delta=10)
        self.assertAlmostEqual(900, scale.feet(mapt[1]), delta=10)
        self.assertAlmostEqual(1, scale.miles(mapt[0]), delta=.03)
        self.assertGreater(scale.miles(level[0]), 1.2)

    def test_the_missed_approach_climbs_from_the_end_of_the_approach(self):
        for params, second in ((ILS, (10, 3000)), (VOR_PROFILE, (9, 3000))):
            scale = Scale(Drawing('profile', params), 4000, second)
            self.assertLess(math.dist(scale.missed[0], scale.path[-1]), 1)
            self.assertLess(scale.missed[-1][1], scale.missed[0][1] - 100)
            self.assertGreater(scale.missed[-1][0], scale.missed[0][0])

    def test_a_point_and_an_obstacle_stand_at_their_distance_and_altitude(self):
        drawing = Drawing('profile', dict(VOR_PROFILE, points={'A': [7, 2500]}, obstacles=[{'dist': 3, 'alt': 800}]))
        scale = Scale(drawing, 4000, (9, 3000))
        dot = next(c for c in drawing.circles if c.get('r') == '9.0')
        self.assertAlmostEqual(7, scale.miles(float(dot.get('cx'))), delta=.05)
        self.assertAlmostEqual(2500, scale.feet(float(dot.get('cy'))), delta=15)
        peak = min(next(s.points for s in drawing.shapes if s.fill == charts.OBSTACLE), key=lambda q: q[1])
        self.assertAlmostEqual(3, scale.miles(peak[0]), delta=.05)
        self.assertAlmostEqual(800, scale.feet(peak[1]), delta=15)

    def test_no_altitude_is_written_over_the_path(self):
        params = json.loads((Path(__file__).with_name('fixtures') / 'exam_figures.json').read_text(encoding='utf-8'))['profile']
        for trial in params:
            drawing = Drawing('profile', trial['params'])
            path = next(s.points for s in drawing.shapes if s.stroke == charts.APPROACH and s.width == charts.TRACK_WIDTH)
            for text in drawing.texts:
                self.assertFalse(text.touches(path), f'{trial["id"]}: the path crosses {text.value}')

    def test_an_altitude_stands_beside_the_line_of_its_own_fix(self):
        trials = json.loads((Path(__file__).with_name('fixtures') / 'exam_figures.json').read_text(encoding='utf-8'))['profile']
        for trial in trials:
            drawing = Drawing('profile', trial['params'])
            lines = {fix['name']: next(s.points[0][0] for s in drawing.shapes if s.stroke == charts.GREY and s.dash == '9 7' and abs(s.points[0][0] - drawing.text(fix['name']).x) < 45)
                     for fix in trial['params']['fixes']}
            for fix in trial['params']['fixes']:
                text = drawing.text(f'{fix["alt"]:,} ft'.replace(',', ' '))
                before = max((x, name) for name, x in lines.items() if x < text.x)[1] if min(lines.values()) < text.x else None
                far = {name: abs(text.x - x) for name, x in lines.items() if name != fix['name']}
                self.assertTrue(before == fix['name'] or 1.5 * abs(text.x - lines[fix['name']]) < min(far.values()), f'{trial["id"]}: {text.value} stands beside the wrong fix')

    def test_every_value_is_written_in_the_language_of_the_reader(self):
        french, english = Drawing('profile', ILS).written(), Drawing('profile', ILS, 'en').written()
        for value in ('6,2 NM', '2 400 ft', '580 ft', '3,0°', '380 ft'):
            self.assertIn(value, french)
        for value in ('6.2 NM', '2,400 ft', '580 ft', '3.0°'):
            self.assertIn(value, english)

    def test_a_false_profile_is_refused_with_the_right_value(self):
        fixes = ILS['fixes']
        for params, message in (
                (dict(ILS, fixes=fixes[:2] + [{'name': 'FAP', 'dist': 4, 'alt': 2400}]), r'FAP.*1704 ft'),       # 430 + 4 x 318.4
                (dict(ILS, fixes=fixes + [{'name': 'OM', 'dist': 4, 'alt': 1200}]), r'OM.*170\d ft'),
                (dict(VOR_PROFILE, fixes=VOR_PROFILE['fixes'] + [{'name': 'SDF', 'dist': 3, 'alt': 2500}]), 'SDF'),
                ({k: v for k, v in VOR_PROFILE.items() if k != 'mapt'}, 'mapt'),
                (dict(VOR_PROFILE, min={'label': 'MDA', 'alt': 350}), 'MDA')):
            with self.subTest(message=message), self.assertRaisesRegex(ValueError, message):
                figures.render('profile', params)


# ------------------------------------------------------------------ en-route chart
ENROUTE = {'points': [{'id': 'ORVAL', 'type': 'vordme', 'x': 15, 'y': 45, 'freq': '113.55', 'ident': 'ORV'}, {'id': 'KOLIV', 'type': 'wpt_compulsory', 'x': 55, 'y': 45},
                      {'id': 'MARVO', 'type': 'wpt', 'x': 55, 'y': 15}, {'id': 'BELMONT', 'type': 'ndb', 'x': 90, 'y': 45, 'freq': '332', 'ident': 'BO'}],
           'airways': [{'name': 'T 214', 'from': 'ORVAL', 'to': 'KOLIV', 'track': 90, 'dist': 40, 'min': 'FL 095', 'max': 'FL 195'},
                       {'name': 'G 31', 'from': 'KOLIV', 'to': 'MARVO', 'track': 0, 'dist': 30, 'min': 'FL 075', 'oneway': True}]}


def bars(drawing, text):
    """Horizontal bars that hug a text: 'over', 'under' or both (Annex 4, symbol 125)."""
    found = set()
    for shape in drawing.shapes:
        if len(shape.points) == 2 and abs(shape.points[0][1] - shape.points[1][1]) < .1 and abs(sum(q[0] for q in shape.points) / 2 - text.x) < 14:
            away = shape.points[0][1] - text.y
            if abs(away) < text.size * .85 and abs(shape.points[0][0] - shape.points[1][0]) < 4 * text.half_w:
                found.add('over' if away < 0 else 'under')
    return found


class Enroute(unittest.TestCase):
    def test_north_is_up_and_every_direction_has_the_same_scale(self):
        drawing = Drawing('enroute', ENROUTE)
        east, north = [s.points for s in drawing.shapes if s.stroke == charts.AIRWAY and s.width == charts.TRACK_WIDTH]
        self.assertLess(gap(bearing(east[0], east[-1]), 90), .1)
        self.assertLess(gap(bearing(north[0], north[-1]), 0), .1)
        self.assertAlmostEqual(math.dist(east[0], east[-1]) / 40, math.dist(north[0], north[-1]) / 30, delta=.05)

    def test_a_two_way_airway_shows_its_track_from_each_end(self):
        drawing = Drawing('enroute', ENROUTE)
        line = next(s.points for s in drawing.shapes if s.stroke == charts.AIRWAY and s.width == charts.TRACK_WIDTH)
        out, back = drawing.text('090°').at, drawing.text('270°').at
        self.assertLess(math.dist(out, line[0]), math.dist(out, line[-1]), '090° is flown from ORVAL')
        self.assertLess(math.dist(back, line[-1]), math.dist(back, line[0]), '270° is flown from KOLIV')

    def test_a_one_way_airway_shows_its_only_direction(self):
        drawing = Drawing('enroute', ENROUTE)
        self.assertIn('360°', drawing.written())
        self.assertNotIn('180°', drawing.written())
        line = [s.points for s in drawing.shapes if s.stroke == charts.AIRWAY and s.width == charts.TRACK_WIDTH][1]
        heads = [s.points for s in drawing.shapes if s.fill == charts.AIRWAY and len(s.points) == 4 and abs(s.points[0][0] - line[0][0]) < 1]
        self.assertTrue(heads)
        for tip, a, b, _ in heads:
            self.assertLess(gap(bearing(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), tip), 0), 1)

    def test_the_lowest_level_is_underlined_and_the_highest_overlined(self):
        drawing = Drawing('enroute', ENROUTE)
        self.assertEqual({'under'}, bars(drawing, drawing.text('FL 095')))
        self.assertEqual({'over'}, bars(drawing, drawing.text('FL 195')))
        self.assertLess(drawing.text('FL 195').y, drawing.text('FL 095').y)

    def test_a_compulsory_reporting_point_is_a_filled_triangle(self):
        triangles = [s for s in Drawing('enroute', ENROUTE).shapes if len(s.points) == 4 and s.stroke == charts.DARK and s.width == 4]
        self.assertEqual([charts.DARK, '#ffffff'], [s.fill for s in triangles])

    def test_a_grid_mora_is_written_in_thousands_and_hundreds(self):
        drawing = Drawing('enroute', dict(ENROUTE, mora=[{'x': 75, 'y': 12, 'ft': 12500}]))
        thousands, hundreds = drawing.text('12'), drawing.text('5')
        self.assertGreater(thousands.size, 1.4 * hundreds.size)
        self.assertGreater(hundreds.x, thousands.x)
        self.assertGreater(hundreds.y, thousands.y)

    def test_every_label_of_a_dense_chart_stays_off_the_airways(self):
        trials = json.loads((Path(__file__).with_name('fixtures') / 'exam_figures.json').read_text(encoding='utf-8'))['enroute']
        for trial in trials:
            drawing = Drawing('enroute', trial['params'])
            lines = [s.points for s in drawing.shapes if s.stroke == charts.AIRWAY and s.width == charts.TRACK_WIDTH]
            plates = {value for airway in trial['params']['airways'] for value in (airway['name'], airway.get('min'), airway.get('max'), f'{airway["dist"]} NM')}
            for text in drawing.texts:
                if text.value not in plates and text.color != charts.PALE:
                    for line in lines:
                        self.assertFalse(text.touches(line), f'{trial["id"]}: an airway crosses {text.value}')

    def test_a_chart_that_contradicts_its_figures_is_refused(self):
        first, second = ENROUTE['airways']
        for airways, message in (([dict(first, track=270), second], r'T 214.*090'), ([first, dict(second, dist=60)], 'G 31.*scale'), ([dict(first, to='NOWHERE')], 'NOWHERE')):
            with self.subTest(message=message), self.assertRaisesRegex(ValueError, message):
                figures.render('enroute', dict(ENROUTE, airways=airways))
        with self.assertRaisesRegex(ValueError, 'vortac'):
            figures.render('enroute', dict(ENROUTE, points=ENROUTE['points'] + [{'id': 'X', 'type': 'vortac', 'x': 5, 'y': 5}]))


# --------------------------------------------------------------------- SID and STAR
SID = {'type': 'SID', 'name': 'KOLIV 2A', 'rwy': '27', 'ta': 5000,
       'points': [{'id': 'RWY 27', 'type': 'ad', 'x': 80, 'y': 40}, {'id': 'MARVO', 'type': 'wpt', 'x': 50, 'y': 40}, {'id': 'KOLIV', 'type': 'wpt_compulsory', 'x': 50, 'y': 10}],
       'legs': [{'from': 'RWY 27', 'to': 'MARVO', 'track': 270, 'dist': 8, 'alt': '+3000', 'spd': '-220'}, {'from': 'MARVO', 'to': 'KOLIV', 'track': 360, 'dist': 8, 'alt': '-FL 120'}]}


class SidStar(unittest.TestCase):
    def test_a_leg_flies_from_its_first_point_to_its_second(self):
        drawing = Drawing('sidstar', SID)
        first, second = [s.points for s in drawing.shapes if s.stroke == charts.APPROACH and s.width == charts.TRACK_WIDTH]
        self.assertLess(gap(bearing(first[0], first[-1]), 270), .1)
        self.assertLess(gap(bearing(second[0], second[-1]), 0), .1)
        self.assertLess(math.dist(first[-1], second[0]), .5)

    def test_a_constraint_has_its_bar_and_stands_at_the_end_of_its_leg(self):
        for alt, value, expected in (('+3000', '3 000 ft', {'under'}), ('-FL 120', 'FL 120', {'over'}), ('@4000', '4 000 ft', {'over', 'under'}), ('5000', '5 000 ft', set())):
            with self.subTest(alt=alt):
                legs = [{k: v for k, v in dict(SID['legs'][0], alt=alt).items() if k != 'spd'}, {k: v for k, v in SID['legs'][1].items() if k != 'alt'}]
                drawing = Drawing('sidstar', dict(SID, legs=legs))
                text = drawing.text(value)
                self.assertEqual(expected, bars(drawing, text))
                near = {name: math.dist(text.at, drawing.text(name).at) for name in ('MARVO', 'KOLIV', 'RWY 27')}
                self.assertEqual('MARVO', min(near, key=near.get))

    def test_a_speed_limit_says_which_way_it_works(self):
        self.assertIn('MAX 220 kt', Drawing('sidstar', SID).written())
        legs = [dict(SID['legs'][0], spd='+180'), SID['legs'][1]]
        self.assertIn('MIN 180 kt', Drawing('sidstar', dict(SID, legs=legs)).written())

    def test_the_chart_says_when_it_is_not_to_scale(self):
        legs = [SID['legs'][0], dict(SID['legs'][1], dist=20)]
        self.assertNotIn('ÉCHELLE', Drawing('sidstar', SID).written())
        self.assertIn('PAS À L’ÉCHELLE', Drawing('sidstar', dict(SID, legs=legs)).written())
        self.assertIn('NOT TO SCALE', Drawing('sidstar', dict(SID, legs=legs), 'en').written())

    def test_the_heading_names_the_procedure(self):
        text = Drawing('sidstar', SID).written()
        for value in ('SID KOLIV 2A', 'RWY 27', 'TA 5 000 ft'):
            self.assertIn(value, text)

    def test_a_track_opposite_to_the_drawing_is_refused(self):
        with self.assertRaisesRegex(ValueError, 'MARVO.*270'):
            figures.render('sidstar', dict(SID, legs=[dict(SID['legs'][0], track=90), SID['legs'][1]]))


# ------------------------------------------------------------------ approach chart
IAC = json.loads((Path(__file__).with_name('fixtures') / 'exam_figures.json').read_text(encoding='utf-8'))['iac']
CHART = IAC[0]['params']


class ApproachChart(unittest.TestCase):
    def test_a_sector_altitude_stands_where_the_bearings_to_the_beacon_place_it(self):
        """Annex 4, symbol 171: flying 090 to 180 towards the beacon means standing north-west of it."""
        for first, last, area in ((90, 180, 315), (180, 270, 45), (270, 90, 180), (350, 80, 215)):
            rest = {'from': last, 'to': first, 'ft': 9900}
            drawing = Drawing('iac', dict(CHART, msa=[{'from': first, 'to': last, 'ft': 6600}, rest]))
            circle = next(c for c in drawing.circles if float(c.get('r')) > 50)
            centre = float(circle.get('cx')), float(circle.get('cy'))
            self.assertLess(gap(bearing(centre, drawing.text('6 600').at), area), 12)

    def test_the_plan_is_oriented_and_the_missed_approach_is_dashed(self):
        drawing = Drawing('iac', CHART)
        final = next(s.points for s in drawing.shapes if s.stroke == charts.APPROACH and s.width == charts.TRACK_WIDTH and len(s.points) == 2)
        self.assertLess(gap(bearing(*final), 57), 1)
        missed = [s for s in drawing.shapes if s.stroke == charts.MISSED and s.dash]
        self.assertEqual(2, len(missed), 'one on the plan, one on the profile')
        self.assertLess(math.dist(missed[0].points[0], final[-1]), 1)

    def test_a_hold_is_flown_to_its_fix_then_turned_on_the_side_of_its_third_point(self):
        for third, side in (([40, 17], -90), (None, 90)):   # inbound course 163: a point to the east is on the left
            hold = {'kind': 'hold', 'pts': [[27, 12], [30, 22]] + ([third] if third else []), 'label': '163°'}
            drawing = Drawing('iac', dict(CHART, tracks=[track for track in CHART['tracks'] if track['kind'] != 'hold'] + [hold]))
            start, fix, abeam, *_ = racetrack(drawing)
            self.assertLess(gap(bearing(start, fix), 163), 1.5)
            self.assertLess(gap(bearing(fix, abeam), 163 + side), 1.5)

    def test_every_piece_of_the_chart_is_written_in_both_languages(self):
        for lang, title, missed in (('fr', CHART['title'], CHART['missed']), ('en', CHART['title_en'], CHART['missed_en'])):
            text = Drawing('iac', CHART, lang).written()
            for value in [CHART['aerodrome'], title, *CHART['freq'], '113.40', 'KLR'] + [row[key] for row in CHART['minima'] for key in ('cat', 'line', 'circling')]:
                self.assertIn(value, text)
            self.assertIn(missed.replace(' ', ''), text.replace(' ', ''))

    def test_the_profile_of_the_chart_keeps_its_scale(self):
        drawing = Drawing('iac', CHART)
        fixes = CHART['profile']['fixes']
        for fix in fixes:
            drawing.text(f'{fix["name"]} {fix["dist"]} NM'.replace('.', ','))
        x = sorted(s.points[0][0] for s in drawing.shapes if s.dash and s.stroke != charts.MISSED and len(s.points) == 2 and abs(s.points[0][0] - s.points[1][0]) < .1 and s.points[0][1] > 127)
        self.assertEqual(len(fixes), len(x), 'one line under each fix')
        self.assertAlmostEqual((x[1] - x[0]) / (fixes[0]['dist'] - fixes[1]['dist']), (x[2] - x[1]) / (fixes[1]['dist'] - fixes[2]['dist']), delta=.2)

    def test_a_hold_given_by_four_corners_passes_over_its_fix(self):
        params = next(trial['params'] for trial in IAC if trial['id'] == 'i3')
        corners = next(track['pts'] for track in params['tracks'] if track['kind'] == 'hold')
        others = [track for track in params['tracks'] if track['kind'] != 'hold']
        for turn in range(4):
            hold = {'kind': 'hold', 'pts': corners[turn:] + corners[:turn]}
            start, fix, abeam, *_ = racetrack(Drawing('iac', dict(params, tracks=others + [hold])))
            self.assertLess(gap(bearing(start, fix), 148), 2)
            self.assertLess(gap(bearing(fix, abeam), 58), 2)

    def test_a_missed_approach_too_long_for_the_page_is_refused(self):
        with self.assertRaisesRegex(ValueError, 'missed approach is too long'):
            figures.render('iac', dict(CHART, missed='monter dans l’axe puis tourner ' * 14))

    def test_no_text_of_a_plan_is_crossed_by_a_track(self):
        for trial in IAC:
            drawing = Drawing('iac', trial['params'])
            lines = [s.points for s in drawing.shapes if s.width >= 4 and s.fill == 'none' and s.stroke in (charts.APPROACH, charts.MISSED) and len(s.points) > 1]
            for text in drawing.texts:
                for line in lines:
                    self.assertFalse(text.touches(line), f'{trial["id"]}: a track crosses {text.value}')

    def test_a_chart_that_contradicts_itself_is_refused(self):
        final = next(track for track in CHART['tracks'] if track['kind'] == 'final')
        others = [track for track in CHART['tracks'] if track is not final]
        for change, message in ((dict(tracks=others + [dict(final, label='237°')]), 'final.*237.*057'), (dict(rwy='24'), 'runway|rwy'), (dict(tracks=others + [dict(final, kind='approach')]), 'approach')):
            with self.subTest(message=message), self.assertRaisesRegex(ValueError, message):
                figures.render('iac', dict(CHART, **change))


if __name__ == '__main__':
    unittest.main()
