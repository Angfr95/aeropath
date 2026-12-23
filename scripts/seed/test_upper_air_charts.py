"""The upper-air charts must mean what their parameters say: the side of a wind, the place of a point, the levels of a cloud."""
import math
import re
import sys
import unittest
import xml.etree.ElementTree as ET
from collections import namedtuple
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'illustrations'))
import figures

PAPER = '#eef4f7'
Shape = namedtuple('Shape', 'tag points fill stroke width dash text size bulges')


# ------------------------------------------------ reading a drawing back in the coordinates of the image
def _times(m, n):
    return (m[0] * n[0] + m[2] * n[1], m[1] * n[0] + m[3] * n[1], m[0] * n[2] + m[2] * n[3], m[1] * n[2] + m[3] * n[3],
            m[0] * n[4] + m[2] * n[5] + m[4], m[1] * n[4] + m[3] * n[5] + m[5])


def _matrix(transform):
    result = (1, 0, 0, 1, 0, 0)
    for name, values in re.findall(r'(\w+)\(([^)]*)\)', transform or ''):
        v = [float(n) for n in re.findall(r'-?[\d.]+', values)]
        if name == 'translate':
            step = (1, 0, 0, 1, v[0], v[1] if len(v) > 1 else 0)
        elif name == 'scale':
            step = (v[0], 0, 0, v[-1], 0, 0)
        else:
            c, s = math.cos(math.radians(v[0])), math.sin(math.radians(v[0]))
            step = (c, s, -s, c, 0, 0)
            if len(v) == 3:
                step = _times(_times((1, 0, 0, 1, v[1], v[2]), step), (1, 0, 0, 1, -v[1], -v[2]))
        result = _times(result, step)
    return result


def shapes(svg):
    """Every element with its points placed on the 1200 x 720 image; `bulges` are the tops of its arcs."""
    found = []

    def walk(node, matrix):
        spot = lambda x, y: (matrix[0] * x + matrix[2] * y + matrix[4], matrix[1] * x + matrix[3] * y + matrix[5])
        for child in node:
            tag, get = child.tag.rsplit('}', 1)[-1], child.get
            if tag == 'g':
                walk(child, _times(matrix, _matrix(get('transform'))))
                continue
            points, bulges = [], []
            if tag == 'path':
                for command, values in re.findall(r'([MLACZ])([^MLACZ]*)', get('d')):
                    v = [float(n) for n in re.findall(r'-?[\d.]+', values)]
                    if command == 'A':
                        for i in range(0, len(v), 7):
                            (x1, y1), (x2, y2), r = here, (v[i + 5], v[i + 6]), v[i]
                            half = math.dist((x1, y1), (x2, y2)) / 2
                            rise = (r - math.sqrt(max(0, r * r - half * half))) * (1 if v[i + 4] else -1)
                            bulges.append(spot((x1 + x2) / 2 + (y2 - y1) / 2 / half * rise, (y1 + y2) / 2 - (x2 - x1) / 2 / half * rise))
                            here = (x2, y2)
                            points.append(spot(x2, y2))
                    elif v:
                        ends = list(zip(v[::2], v[1::2]))
                        here = ends[-1]
                        points += [spot(x, y) for x, y in (ends if command != 'C' else ends[2::3])]
                    elif command == 'Z':
                        points.append(points[0])
            elif tag == 'rect':
                x, y, w, h = (float(get(k)) for k in ('x', 'y', 'width', 'height')) if get('x') else (0, 0, 0, 0)
                points = [spot(*p) for p in ((x, y), (x + w, y), (x + w, y + h), (x, y + h))]
            elif tag == 'circle':
                points = [spot(float(get('cx') or 0), float(get('cy') or 0))]
            elif tag == 'text':
                turned = _times(matrix, _matrix(get('transform')))
                x, y = float(get('x')), float(get('y')) - .35 * float(get('font-size') or 0)
                points = [(turned[0] * x + turned[2] * y + turned[4], turned[1] * x + turned[3] * y + turned[5])]
            grow = math.hypot(matrix[0], matrix[1])
            size = float(get('font-size') or get('r') or 0) * grow
            found.append(Shape(tag, points, get('fill'), get('stroke'), float(get('stroke-width') or 0) * grow, get('stroke-dasharray'), child.text or '', size, bulges))
    walk(ET.fromstring(svg), (1, 0, 0, 1, 0, 0))
    return found


def distance(spot, line):
    """Shortest distance from a spot to a broken line."""
    best = math.inf
    for (x1, y1), (x2, y2) in zip(line, line[1:]):
        length = math.dist((x1, y1), (x2, y2)) or 1
        u = min(1, max(0, ((spot[0] - x1) * (x2 - x1) + (spot[1] - y1) * (y2 - y1)) / length ** 2))
        best = min(best, math.dist(spot, (x1 + u * (x2 - x1), y1 + u * (y2 - y1))))
    return best


def bearing(a, b):
    return math.degrees(math.atan2(b[0] - a[0], a[1] - b[1])) % 360


class Chart:
    """A drawn chart, read as a candidate reads it."""
    def __init__(self, kind, params, lang='fr'):
        self.svg = figures.render(kind, params, lang)
        self.shapes = shapes(self.svg)
        papers = [s for s in self.shapes if s.tag == 'rect' and s.fill == PAPER]
        frame = max(papers, key=lambda s: (s.points[1][0] - s.points[0][0]) * (s.points[2][1] - s.points[0][1]))
        (self.left, self.top), _, (self.right, self.bottom), _ = frame.points

    def at(self, x, y):
        """Place of a point of the contract: x 0 to 100 from the left, y 0 to 60 from the top."""
        return self.left + x / 100 * (self.right - self.left), self.top + y / 60 * (self.bottom - self.top)

    def texts(self, value):
        return [s.points[0] for s in self.shapes if s.tag == 'text' and s.text == value]

    def through(self, points, dash=None):
        """Lines of the drawing that go through every given point of the chart."""
        spots = [self.at(*p) for p in points]
        return [s for s in self.shapes if s.tag == 'path' and s.stroke not in (None, 'none') and bool(s.dash) == bool(dash) and len(s.points) > 2
                and all(distance(spot, s.points) < 2 for spot in spots)]

    def boxes(self):
        """Texts of the chart itself: words, left, top, right, bottom."""
        out = []
        for s in self.shapes:
            if s.tag == 'text' and s.text and self.left < s.points[0][0] < self.right and self.top < s.points[0][1] < self.bottom:
                (x, y), half = s.points[0], len(s.text) * s.size * .29
                out.append((s.text, x - half, y - s.size * .4, x + half, y + s.size * .4))
        return out


def overlaps(boxes):
    return [(a[0], b[0]) for i, a in enumerate(boxes) for b in boxes[i + 1:]
            if min(a[3], b[3]) - max(a[1], b[1]) > 1 and min(a[4], b[4]) - max(a[2], b[2]) > 1]


# ------------------------------------------------------------------ contour lines of a pressure level
TROUGH = {'level': '300 hPa',
          'lines': [{'h': h, 'pts': [[0, y], [25, y + 2], [50, y + 12], [75, y + 2], [100, y]]} for h, y in ((888, 4), (900, 15), (912, 26), (924, 37))],
          'winds': [{'x': 20, 'y': 24, 'dir': 270, 'kt': 85, 't': -46}, {'x': 80, 'y': 34, 'dir': 240, 'kt': 60, 't': -41}],
          'points': {'A': [50, 32]}}


class ContourChart(unittest.TestCase):
    def test_a_length_measures_the_same_in_both_directions(self):
        chart = Chart('contour', TROUGH)
        self.assertAlmostEqual((chart.right - chart.left) / 100, (chart.bottom - chart.top) / 60, delta=.01)

    def test_a_line_goes_through_the_points_of_the_author(self):
        chart = Chart('contour', TROUGH)
        for line in TROUGH['lines']:
            self.assertEqual(1, len(chart.through(line['pts'])), line['h'])

    def test_a_height_is_written_on_its_own_line_and_away_from_the_others(self):
        chart = Chart('contour', TROUGH)
        curves = {line['h']: chart.through(line['pts'])[0].points for line in TROUGH['lines']}
        for height, own in curves.items():
            spots = chart.texts(str(height))
            self.assertTrue(spots, f'{height} is not written')
            for spot in spots:
                self.assertLess(distance(spot, own), 3)
                self.assertGreater(min(distance(spot, other) for h, other in curves.items() if h != height), 22)

    def test_a_shaft_shows_where_the_wind_comes_from_and_its_barbs_the_low_heights(self):
        for direction in (0, 90, 215, 270):
            chart = Chart('contour', {'level': '300 hPa', 'lines': [], 'winds': [{'x': 50, 'y': 30, 'dir': direction, 'kt': 60}]})
            station = chart.at(50, 30)
            shaft = next(s.points for s in chart.shapes if s.tag == 'path' and s.points and math.dist(s.points[0], station) < 1)
            self.assertAlmostEqual(0, (bearing(station, shaft[1]) - direction + 180) % 360 - 180, delta=1)
            pennant = max((s.points for s in chart.shapes if s.tag == 'path' and s.stroke == 'none' and len(s.points) == 4),
                          key=lambda points: -math.dist(points[0], shaft[1]))
            # Northern hemisphere: low heights lie on the left of the flow, so 90 degrees clockwise from the shaft.
            self.assertAlmostEqual(90, (bearing(pennant[0], pennant[1]) - direction) % 360, delta=25)

    def test_the_speed_is_the_sum_of_its_pennants_and_barbs(self):
        chart = Chart('contour', {'level': '300 hPa', 'lines': [], 'winds': [{'x': 50, 'y': 30, 'dir': 270, 'kt': 85}]})
        near = [s for s in chart.shapes if s.tag == 'path' and s.points and math.dist(s.points[0], chart.at(50, 30)) < 140]
        pennants = [s for s in near if s.stroke == 'none']
        strokes = sorted(math.dist(*s.points) for s in near if s.stroke != 'none' and len(s.points) == 2)
        full = max(strokes[:-1])  # the longest stroke is the shaft
        self.assertEqual((1, 3, 1), (len(pennants), sum(s > .9 * full for s in strokes[:-1]), sum(s < .7 * full for s in strokes[:-1])))

    def test_a_temperature_carries_its_sign_and_stands_beside_its_own_wind(self):
        chart = Chart('contour', TROUGH)
        for own, other, value in ((0, 1, '−46°'), (1, 0, '−41°')):
            spot, = chart.texts(value)
            stations = [chart.at(w['x'], w['y']) for w in TROUGH['winds']]
            self.assertLess(math.dist(spot, stations[own]), 90)
            self.assertGreater(math.dist(spot, stations[other]), 200)
        for t, value in ((3, '+3°'), (0, '0°')):
            self.assertTrue(Chart('contour', {'level': '700 hPa', 'lines': [], 'winds': [{'x': 50, 'y': 30, 'dir': 270, 'kt': 20, 't': t}]}).texts(value))

    def test_a_lettered_point_is_where_the_author_put_it(self):
        chart = Chart('contour', TROUGH)
        self.assertLess(math.dist(chart.texts('A')[0], chart.at(50, 32)), 2)

    def test_a_closed_low_is_a_loop_without_a_corner(self):
        ring = [[50, 20], [60, 28], [50, 36], [40, 28], [50, 20]]
        chart = Chart('contour', {'level': '500 hPa', 'lines': [{'h': 520, 'pts': ring}]})
        loop, = chart.through(ring)
        points = [p for i, p in enumerate(loop.points) if not i or math.dist(p, loop.points[i - 1]) > .5]
        self.assertLess(math.dist(points[0], points[-1]), 1)
        points = points[:-1]
        turns = [abs((bearing(a, b) - bearing(b, c) + 180) % 360 - 180) for a, b, c in zip(points[-1:] + points, points, points[1:] + points[:1])]
        self.assertLess(max(turns), 25)

    def test_four_points_of_a_circle_make_a_round_low(self):
        ring = [[50, 20], [60, 30], [50, 40], [40, 30], [50, 20]]
        chart = Chart('contour', {'level': '500 hPa', 'lines': [{'h': 520, 'pts': ring}]})
        rays = [math.dist(p, chart.at(50, 30)) for p in chart.through(ring)[0].points]
        self.assertGreater(min(rays), .97 * max(rays))

    def test_two_heights_that_cross_are_refused_by_name(self):
        lines = [{'h': 912, 'pts': [[0, 10], [100, 50]]}, {'h': 924, 'pts': [[0, 50], [100, 10]]}]
        with self.assertRaisesRegex(ValueError, '912.*924'):
            figures.render('contour', {'level': '300 hPa', 'lines': lines})

    def test_nested_loops_are_not_taken_for_a_crossing(self):
        rings = [{'h': 520, 'pts': [[28, 24], [36, 30], [28, 37], [20, 30], [28, 24]]}, {'h': 528, 'pts': [[28, 17], [43, 30], [28, 45], [12, 30], [28, 17]]}]
        chart = Chart('contour', {'level': '500 hPa', 'lines': rings})
        self.assertTrue(chart.texts('520') and chart.texts('528'))

    def test_a_letter_or_a_wind_that_hides_the_barbs_of_another_is_refused(self):
        """A hidden barb is a wind read 10 kt too light."""
        wind = {'x': 60, 'y': 30, 'dir': 270, 'kt': 60}
        with self.assertRaisesRegex(ValueError, 'point A.*x=60'):
            figures.render('contour', {'level': '300 hPa', 'lines': [], 'winds': [wind], 'points': {'A': [50, 28]}})
        with self.assertRaisesRegex(ValueError, 'x=62.*x=60'):
            figures.render('contour', {'level': '300 hPa', 'lines': [], 'winds': [wind, dict(wind, x=62, y=28)]})
        at_the_station = {'level': '300 hPa', 'lines': [], 'winds': [wind], 'points': {'A': [60, 30]}}
        self.assertTrue(Chart('contour', at_the_station).texts('A'))

    def test_a_barb_that_would_leave_the_chart_is_refused(self):
        """Cut by the frame, it would show a lighter wind."""
        with self.assertRaisesRegex(ValueError, 'x=3'):
            figures.render('contour', {'level': '300 hPa', 'lines': [], 'winds': [{'x': 3, 'y': 30, 'dir': 270, 'kt': 60}]})

    def test_the_texts_of_a_loaded_chart_never_touch(self):
        lines = [{'h': 864 + 12 * i, 'pts': [[x, 5 + 8 * i + 4 * math.sin(x / 16)] for x in range(0, 101, 10)]} for i in range(7)]
        winds = [{'x': x, 'y': y, 'dir': 250 + x // 4, 'kt': 45 + y, 't': -y - 20} for x, y in ((18, 12), (42, 20), (68, 10), (90, 24), (20, 36), (45, 46), (72, 34), (88, 50))]
        chart = Chart('contour', {'level': '250 hPa', 'lines': lines, 'winds': winds, 'points': {'A': [30, 30], 'B': [60, 50], 'C': [80, 16]}})
        self.assertEqual([], overlaps(chart.boxes()))

    def test_the_units_are_given_in_the_language_of_the_reader(self):
        for lang, words in (('fr', 'Hauteurs en dam'), ('en', 'Heights in dam')):
            written = ' '.join(s.text for s in Chart('contour', TROUGH, lang).shapes if s.tag == 'text')
            self.assertIn('300 hPa', written)
            self.assertIn(words, written)


# ------------------------------------------------------------------ high-level significant weather
def jet(pts, kt=130, fl='FL 340', **more):
    return {'fl': 'FL 250-630', 'jets': [{'pts': pts, 'kt': kt, 'fl': fl}], **more}


WEST, EAST = [[10, 30], [50, 30], [90, 30]], [[90, 30], [50, 30], [10, 30]]
SQUARE = [[30, 15], [70, 15], [70, 45], [30, 45]]
LOADED = {'fl': 'FL 250-630', 'valid': '12 UTC',
          'jets': [{'pts': [[2, 38], [20, 34], [38, 24]], 'kt': 110, 'fl': 'FL 320'}, {'pts': [[38, 24], [60, 14], [96, 12]], 'kt': 150, 'fl': 'FL 360', 'depth': '240/430'}],
          'cat': [{'id': '1', 'pts': [[24, 20], [48, 10], [54, 20], [30, 36]], 'sev': 'MOD', 'fl': '280/370'}, {'id': '2', 'pts': [[70, 5], [94, 5], [94, 21], [70, 20]], 'sev': 'SEV', 'fl': '310/410'}],
          'cb': [{'pts': [[56, 36], [78, 34], [82, 52], [58, 54]], 'text': 'ISOL EMBD CB', 'fl': 'XXX/380'}],
          'tropo': [{'x': 12, 'y': 10, 'fl': 300, 'hl': 'L'}, {'x': 90, 'y': 48, 'fl': 450, 'hl': 'H'}, {'x': 46, 'y': 42, 'fl': 360, 'hl': ''}],
          'fronts': [{'type': 'cold', 'pts': [[8, 56], [20, 50], [30, 42]]}], 'points': {'A': [20, 24], 'B': [66, 26]}}


class SignificantWeatherChart(unittest.TestCase):
    def feathers(self, chart, near=None):
        """Pennants and barbs of a jet, as (place on the axis, tip, kind)."""
        out = []
        for s in chart.shapes:
            if s.tag == 'path' and s.fill == '#16202b' and s.stroke == 'none' and len(s.points) == 4:
                a, tip, b, _ = s.points
                if math.dist(a, b) < .8 * math.dist(a, tip):
                    out.append((a, tip, 50))
            elif s.tag == 'path' and s.stroke == '#16202b' and len(s.points) == 2 and 20 < math.dist(*s.points) < 60:
                out.append((*s.points, 10 if math.dist(*s.points) > 38 else 5))
        return out

    def test_the_feathers_add_up_to_the_speed_and_start_upstream_with_the_pennants(self):
        for kt, kinds in ((130, [50, 50, 10, 10, 10]), (85, [50, 10, 10, 10, 5])):
            feathers = sorted(self.feathers(Chart('swhigh', jet(WEST, kt))), key=lambda f: f[0][0])   # flow to the right
            self.assertEqual(kinds, [kind for _, _, kind in feathers])

    def test_the_feathers_lie_on_the_left_of_the_flow(self):
        """Northern hemisphere: on the cold side, north of a westerly jet and south of an easterly one."""
        for pts, side in ((WEST, -1), (EAST, 1)):
            for foot, tip, _ in self.feathers(Chart('swhigh', jet(pts))):
                self.assertGreater(side * (tip[1] - foot[1]), 15)

    def test_the_arrow_shows_where_the_jet_goes(self):
        for pts in (WEST, EAST):
            chart = Chart('swhigh', jet(pts))
            tips = [s.points[0] for s in chart.shapes if s.tag == 'path' and s.stroke == 'none' and len(s.points) == 4 and math.dist(s.points[0], chart.at(*pts[-1])) < 3]
            self.assertEqual(1, len(tips))
            self.assertFalse([s for s in chart.shapes if s.tag == 'path' and s.stroke == 'none' and len(s.points) == 4 and math.dist(s.points[0], chart.at(*pts[0])) < 3])

    def test_the_level_stands_beside_the_maximum_of_its_own_jet(self):
        params = {'fl': 'FL 250-630', 'jets': [{'pts': WEST, 'kt': 130, 'fl': 340}, {'pts': [[10, 50], [90, 50]], 'kt': 90, 'fl': 'FL 390'}]}
        chart = Chart('swhigh', params)
        for level, y in (('FL 340', 30), ('FL 390', 50)):
            spot, = chart.texts(level)
            self.assertLess(math.dist(spot, chart.at(50, y)), 75)

    def test_a_double_bar_marks_the_change_between_two_parts_of_one_jet(self):
        parts = [{'pts': [[10, 30], [50, 30]], 'kt': 100, 'fl': 'FL 310'}, {'pts': [[50, 30], [90, 30]], 'kt': 140, 'fl': 'FL 350'}]
        chart = Chart('swhigh', {'fl': 'FL 250-630', 'jets': parts})
        x, y = chart.at(50, 30)
        bars = lambda c: [s for s in c.shapes if s.tag == 'path' and len(s.points) == 2 and abs(s.points[0][0] - s.points[1][0]) < 1
                          and s.points[0][1] < y < s.points[1][1] and abs(s.points[0][0] - x) < 12]
        self.assertEqual(2, len(bars(chart)))
        heads = [s for s in chart.shapes if s.tag == 'path' and s.stroke == 'none' and len(s.points) == 4 and math.dist(s.points[0], (x, y)) < 5]
        self.assertFalse(heads, 'the first part has kept its arrowhead')
        self.assertFalse(bars(Chart('swhigh', jet(WEST))))

    def test_a_letter_on_the_core_never_hides_the_feathers(self):
        chart = Chart('swhigh', jet(WEST, points={'A': [50, 30]}))
        for foot, tip, _ in self.feathers(chart):
            self.assertGreater(distance(chart.at(50, 30), [foot, tip]), 24)

    def test_a_jet_too_short_for_its_wind_is_refused(self):
        with self.assertRaisesRegex(ValueError, 'jet of 150 kt'):
            figures.render('swhigh', jet([[40, 30], [48, 30]], 150))

    def test_a_tropopause_box_points_up_for_a_high_and_down_for_a_low(self):
        for hl, sign in (('H', -1), ('L', 1), ('', 0)):
            chart = Chart('swhigh', {'fl': 'FL 250-630', 'tropo': [{'x': 40, 'y': 30, 'fl': 'FL 450', 'hl': hl}]})
            x, y = chart.at(40, 30)
            number, = chart.texts('450')
            self.assertLess(abs(number[0] - x), 2)
            frame = min((s for s in chart.shapes if s.tag in ('path', 'rect') and s.fill == '#ffffff'), key=lambda s: math.dist(s.points[0], (x, y)))
            corners = {(round(a), round(b)) for a, b in frame.points}
            self.assertEqual(5 if sign else 4, len(corners))
            if sign:
                apex = max(corners, key=lambda c: sign * c[1])
                self.assertLess(abs(apex[0] - x), 2)
                letter, = chart.texts(hl)
                self.assertGreater(sign * (letter[1] - number[1]), 15)   # the letter is on the side of the point

    def test_a_cloud_area_bulges_outwards_whatever_the_order_of_its_points(self):
        for pts in (SQUARE, SQUARE[::-1]):
            chart = Chart('swhigh', {'fl': 'FL 250-630', 'cb': [{'pts': pts, 'text': 'ISOL CB', 'fl': 'XXX/380'}]})
            (x1, y1), (x2, y2) = chart.at(30, 15), chart.at(70, 45)
            festoon = next(s for s in chart.shapes if len(s.bulges) > 8)
            tops = [b for b in festoon.bulges if x1 + 40 < b[0] < x2 - 40 or y1 + 40 < b[1] < y2 - 40]
            self.assertTrue(tops)
            for a, b in tops:
                self.assertFalse(x1 + 2 < a < x2 - 2 and y1 + 2 < b < y2 - 2, 'a festoon bends inwards')

    def test_the_top_of_a_cloud_is_written_above_its_base(self):
        chart = Chart('swhigh', {'fl': 'FL 250-630', 'cb': [{'pts': SQUARE, 'text': 'OCNL CB', 'fl': 'XXX/380'}]})
        (_, top), (_, base) = chart.texts('380')[0], chart.texts('XXX')[0]
        self.assertLess(top, base)
        self.assertLess(chart.at(0, 15)[1], top)
        self.assertLess(base, chart.at(0, 45)[1])

    def test_a_small_cloud_area_is_named_outside_with_a_line_to_it(self):
        small = [[45, 27], [52, 27], [52, 33], [45, 33]]
        chart = Chart('swhigh', {'fl': 'FL 250-630', 'cb': [{'pts': small, 'text': 'ISOL EMBD CB', 'fl': 'XXX/380'}]})
        (x1, y1), (x2, y2) = chart.at(45, 27), chart.at(52, 33)
        x, y = chart.texts('380')[0]
        self.assertFalse(x1 < x < x2 and y1 < y < y2)
        leaders = [s for s in chart.shapes if s.tag == 'path' and len(s.points) == 2 and any(x1 - 22 < a < x2 + 22 and y1 - 22 < b < y2 + 22 for a, b in s.points)]
        self.assertEqual(1, len(leaders))

    def test_an_area_of_turbulence_is_dashed_numbered_and_explained(self):
        cat = [{'id': '1', 'pts': SQUARE, 'sev': 'MOD', 'fl': '280/370'}, {'id': '2', 'pts': [[5, 5], [20, 5], [20, 20], [5, 20]], 'sev': 'SEV', 'fl': '310/410'}]
        chart = Chart('swhigh', {'fl': 'FL 250-630', 'cat': cat})
        outline, = chart.through([[50, 15], [70, 30], [50, 45], [30, 30]], dash=True)
        on_map = [spot for spot in chart.texts('1') if spot[0] < chart.right]
        self.assertEqual(1, len(on_map))
        self.assertLess(distance(on_map[0], outline.points), 4)
        rows = {}
        for number, top, base, hats in (('1', '370', '280', 1), ('2', '410', '310', 2)):
            key, = [spot for spot in chart.texts(number) if spot[0] > chart.right]
            (_, high), (_, low) = chart.texts(top)[0], chart.texts(base)[0]
            self.assertTrue(key[1] < high < low)
            symbol = [s for s in chart.shapes if s.tag == 'path' and s.points and s.points[0][0] > chart.right and abs(s.points[0][1] - key[1]) < 40 and len(s.points) > 2 and s.fill == 'none']
            points = symbol[0].points   # one or two peaks: severe turbulence wears two hats
            peaks = sum(b[1] < a[1] and b[1] < c[1] for a, b, c in zip(points, points[1:], points[2:]))
            self.assertEqual(hats, peaks)

    def test_five_areas_keep_a_readable_key(self):
        cat = [{'id': str(i), 'pts': [[18 * i - 14, 20], [18 * i, 20], [18 * i, 40], [18 * i - 14, 40]], 'sev': 'SEV', 'fl': f'{250 + i}/{350 + i}'} for i in range(1, 6)]
        chart = Chart('swhigh', {'fl': 'FL 250-630', 'cat': cat})
        for i in range(1, 6):
            (_, top), (_, key) = chart.texts(str(350 + i))[0], max(chart.texts(str(i)))
            symbol = [y for s in chart.shapes if s.tag == 'path' and s.fill == 'none' and s.points[0][0] > chart.right for x, y in s.points if abs(y - key) < 45]
            self.assertLess(max(symbol), top - 11)
            self.assertLess(key + 19, top - 11)
        with self.assertRaisesRegex(ValueError, 'five'):
            figures.render('swhigh', {'fl': 'FL 250-630', 'cat': cat + [dict(cat[0], id='6')]})

    def test_unknown_words_are_refused(self):
        for params, word in (({'cat': [{'id': '1', 'pts': SQUARE, 'sev': 'LGT', 'fl': '280/370'}]}, 'LGT'), ({'tropo': [{'x': 40, 'y': 30, 'fl': 450, 'hl': 'B'}]}, "'B'"), ({'fronts': [{'type': 'froid', 'pts': WEST}]}, 'froid')):
            with self.assertRaisesRegex(ValueError, word):
                figures.render('swhigh', {'fl': 'FL 250-630', **params})

    def test_a_letter_that_hides_a_level_is_refused(self):
        with self.assertRaisesRegex(ValueError, 'point A.*tropopause 450'):
            figures.render('swhigh', {'fl': 'FL 250-630', 'tropo': [{'x': 40, 'y': 30, 'fl': 450, 'hl': ''}], 'points': {'A': [42, 30]}})

    def test_a_loaded_chart_keeps_every_text_apart_and_every_point_in_place(self):
        chart = Chart('swhigh', LOADED)
        self.assertEqual([], overlaps(chart.boxes()))
        for letter, spot in LOADED['points'].items():
            self.assertLess(math.dist(chart.texts(letter)[0], chart.at(*spot)), 2)
        self.assertTrue(chart.texts('240/430'))

    def test_the_validity_is_given_in_the_language_of_the_reader(self):
        for lang, words in (('fr', 'VALIDE 12 UTC'), ('en', 'VALID 12 UTC')):
            written = ' '.join(s.text for s in Chart('swhigh', LOADED, lang).shapes if s.tag == 'text')
            self.assertIn('FL 250-630', written)
            self.assertIn(words, written)


if __name__ == '__main__':
    unittest.main()
