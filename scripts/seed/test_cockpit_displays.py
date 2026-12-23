"""The cockpit displays must show what their parameters say: sides, angles and distances are measured on the drawing."""
import math
import re
import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from types import SimpleNamespace

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'illustrations'))
import figures
from figures.instruments import YELLOW
from figures.pen import AMBER, CYAN, GREEN, INK, PURPLE
from figures.screens import ACTIVE, BUG, EARTH, FLAG, RED, SKY


# ------------------------------------------------------------- measuring the drawing
def _product(m, n):
    a, b, c, d, e, f = m
    g, h, i, j, k, l = n
    return a * g + c * h, b * g + d * h, a * i + c * j, b * i + d * j, a * k + c * l + e, b * k + d * l + f


def _matrix(transform):
    """Affine matrix of an SVG transform list."""
    total = (1, 0, 0, 1, 0, 0)
    for name, values in re.findall(r'(\w+)\(([^)]*)\)', transform or ''):
        v = [float(n) for n in re.split(r'[ ,]+', values.strip())]
        if name == 'translate':
            step = (1, 0, 0, 1, *v)
        elif name == 'scale':
            step = (v[0], 0, 0, v[-1], 0, 0)
        else:
            cos, sin = math.cos(math.radians(v[0])), math.sin(math.radians(v[0]))
            x, y = v[1:] or (0, 0)
            step = (cos, sin, -sin, cos, x - cos * x + sin * y, y - sin * x - cos * y)
        total = _product(total, step)
    return total


def _corners(tag, node):
    """Points that define an element, before any transform."""
    value = lambda name: float(node.get(name) or 0)
    if tag == 'path':
        points = []
        for _, values in re.findall(r'([MLACQ])([^MLACQZ]*)', node.get('d')):
            numbers = [float(n) for n in re.findall(r'-?\d+(?:\.\d+)?', values)]
            points += list(zip(numbers[::2], numbers[1::2])) if len(numbers) % 2 == 0 else [tuple(numbers[-2:])]  # an arc ends at its last pair
        return points
    if tag == 'rect':
        x, y, w, h = map(value, ('x', 'y', 'width', 'height'))
        return [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
    if tag == 'circle':
        return [(value('cx'), value('cy'))]
    return [(value('x'), value('y') - value('font-size') * .35)]  # vertical middle of a text


def shapes(kind, params, lang='fr'):
    """Every element in drawing order, with its points in figure units whatever group turned or moved it."""
    root = ET.fromstring(figures.render(kind, params, lang))
    main = next(child for child in root if child.tag.endswith('}g'))
    found = []

    def walk(node, matrix):
        for child in node:
            tag = child.tag.rsplit('}', 1)[-1]
            if tag == 'defs':
                continue
            own = _product(matrix, _matrix(child.get('transform')))
            if tag == 'g':
                walk(child, own)
                continue
            a, b, c, d, e, f = own
            found.append(SimpleNamespace(
                tag=tag, fill=child.get('fill'), stroke=child.get('stroke'), width=float(child.get('stroke-width') or 0),
                closed='Z' in child.get('d', ''), text=child.text, anchor=child.get('text-anchor'), size=float(child.get('font-size') or 0), r=float(child.get('r') or 0),
                points=[(a * x + c * y + e, b * x + d * y + f) for x, y in _corners(tag, child)]))
    walk(main, (1, 0, 0, 1, 0, 0))
    return found


def middle(shape):
    return tuple(sum(values) / len(shape.points) for values in zip(*shape.points))


def bearing(spot, centre=(0, 0)):
    """Clockwise angle from the top of the picture, seen from a centre."""
    return math.degrees(math.atan2(spot[0] - centre[0], centre[1] - spot[1])) % 360


def apex(shape):
    """Tip of a triangle taller than wide: the corner farthest from its middle."""
    return max(shape.points, key=lambda point: math.dist(point, middle(shape)))


def written(drawn, value):
    """The only text with this value."""
    found = [shape for shape in drawn if shape.text == value]
    assert len(found) == 1, f'{value} written {len(found)} times'
    return found[0]


def assertNoOverlap(case, drawn):
    """Bold capitals and figures are about .6 em wide."""
    boxes = []
    for shape in (s for s in drawn if s.tag == 'text'):
        x, y = shape.points[0]
        half = len(shape.text) * shape.size * .3
        x += {'start': half, 'end': -half}.get(shape.anchor, 0)
        for other, a, b, h, size in boxes:
            case.assertFalse(abs(a - x) < half + h and abs(b - y) < (size + shape.size) * .37, f'{shape.text} covers {other}')
        boxes.append((shape.text, x, y, half, shape.size))


class Display(unittest.TestCase):
    def assertAngle(self, got, expected, delta=1, message=None):
        self.assertLess(abs((got - expected + 180) % 360 - 180), delta, message or f'{got:.1f}° instead of {expected}°')

    def assertSpot(self, got, expected, delta=1.5):
        self.assertLess(math.dist(got, expected), delta, f'({got[0]:.0f}, {got[1]:.0f}) instead of ({expected[0]:.0f}, {expected[1]:.0f})')


# ------------------------------------------------------------- HSI
class Hsi(Display):
    MIXED = {'hdg': 330, 'crs': 90, 'dev': 2, 'to': 'TO'}  # the arrow points down to the right: every sign shows

    @staticmethod
    def bar(drawn):
        """The deviation bar is the yellow line nearest to the centre."""
        return min((s for s in drawn if s.stroke == YELLOW and not s.closed), key=lambda s: math.hypot(*middle(s)))

    @staticmethod
    def triangle(drawn):
        found = [s for s in drawn if s.fill == INK and s.closed and len(s.points) == 3]
        return found[0] if found else None

    @staticmethod
    def dots(drawn):
        return sorted((middle(s) for s in drawn if s.tag == 'circle' and s.fill == INK and abs(middle(s)[0]) < 200), key=lambda spot: math.hypot(*spot))

    def test_the_card_puts_the_heading_at_the_top(self):
        drawn = shapes('hsi', self.MIXED)
        for label, expected in (('33', 0), ('N', 30), ('E', 120), ('S', 210)):
            self.assertAngle(bearing(middle(written(drawn, label))), expected)

    def test_arrow_bar_and_triangle_follow_the_selected_course(self):
        """Looking along the arrow, a positive deviation is on the right, wherever that is on the screen."""
        cases = (  # hdg, crs, dev, to -> where the arrow, the bar and the triangle must point on the screen
            (330, 90, 2, 'TO', 120, 210, 120),
            (0, 0, 1, 'TO', 0, 90, 0),
            (0, 180, 1, 'FROM', 180, 270, 0),
            (90, 30, -2, 'FROM', 300, 210, 120),
        )
        for hdg, crs, dev, to, arrow, side, points_to in cases:
            with self.subTest(hdg=hdg, crs=crs, dev=dev, to=to):
                drawn = shapes('hsi', {'hdg': hdg, 'crs': crs, 'dev': dev, 'to': to})
                head = max((s for s in drawn if s.fill == YELLOW and s.closed), key=lambda s: math.hypot(*middle(s)))
                self.assertAngle(bearing(apex(head)), arrow)
                bar = self.bar(drawn)
                self.assertAngle(bearing(middle(bar)), side, message='the bar is on the wrong side')
                self.assertAngle(bearing(*bar.points) % 180, arrow % 180)
                triangle = self.triangle(drawn)
                self.assertAngle(bearing(apex(triangle), middle(triangle)), points_to, message=f'{to} points the wrong way')
                toward = math.cos(math.radians(bearing(middle(triangle)) - arrow))
                self.assertEqual(toward > 0, to == 'TO', 'TO stands on the side of the arrowhead, FROM on the side of the tail')

    def test_the_bar_stands_on_the_dot_it_is_given(self):
        for dev, dot in ((2, 1), (-2, 1), (1, 0), (-1, 0)):
            drawn = shapes('hsi', dict(self.MIXED, dev=dev))
            dots = self.dots(drawn)
            self.assertEqual(len(dots), 4)
            self.assertLess(min(math.dist(middle(self.bar(drawn)), spot) for spot in dots[2 * dot:2 * dot + 2]), 1)
        self.assertLess(math.hypot(*middle(self.bar(shapes('hsi', dict(self.MIXED, dev=0))))), 1)

    def test_the_triangle_is_never_crossed_by_the_bar(self):
        for dev in (-2, -1, -.5, 0, .5, 1, 2):
            for to in ('TO', 'FROM'):
                drawn = shapes('hsi', {'hdg': 0, 'crs': 0, 'dev': dev, 'to': to})
                bar = self.bar(drawn)
                spread = [x - middle(bar)[0] for x, _ in self.triangle(drawn).points]
                self.assertTrue(min(spread) > bar.width / 2 or max(spread) < -bar.width / 2, f'dev {dev} crosses {to}')

    def test_an_unusable_signal_shows_a_red_flag_and_no_direction(self):
        drawn = shapes('hsi', dict(self.MIXED, to='OFF'))
        self.assertIsNone(self.triangle(drawn))
        word = written(drawn, 'OFF')
        flag = next(s for s in drawn if s.tag == 'rect' and s.fill == FLAG)
        (left, top), (right, bottom) = flag.points[0], flag.points[2]
        self.assertTrue(left < word.points[0][0] < right and top < word.points[0][1] < bottom)
        self.assertGreater(drawn.index(word), drawn.index(self.bar(drawn)), 'the flag must cover the needles, not the reverse')

    def test_the_flag_hides_neither_a_dot_nor_the_bar(self):
        for crs in range(0, 360, 15):
            for dev in (-2, 0, 2):
                drawn = shapes('hsi', {'hdg': 0, 'crs': crs, 'dev': dev, 'to': 'OFF'})
                (left, top), (right, bottom) = (next(s for s in drawn if s.tag == 'rect' and s.fill == FLAG).points[i] for i in (0, 2))
                (x1, y1), (x2, y2) = self.bar(drawn).points
                for x, y in self.dots(drawn) + [(x1 + (x2 - x1) * k / 40, y1 + (y2 - y1) * k / 40) for k in range(41)]:
                    self.assertFalse(left - 9 < x < right + 9 and top - 9 < y < bottom + 9, f'crs {crs}, dev {dev}: hidden at ({x:.0f}, {y:.0f})')

    def test_the_glide_pointer_is_above_the_centre_when_the_beam_is_above(self):
        self.assertFalse([s for s in shapes('hsi', self.MIXED) if s.text == 'GS'], 'no scale without a glide path')
        for gs, row in ((2, 0), (1, 1), (-1, 2), (-2, 3)):
            drawn = shapes('hsi', dict(self.MIXED, gs=gs))
            scale = sorted(middle(s)[1] for s in drawn if s.tag == 'circle' and s.fill == INK and middle(s)[0] > 300)
            self.assertEqual(len(scale), 4)
            pointer = next(s for s in drawn if s.fill == YELLOW and s.closed and middle(s)[0] > 300)
            self.assertAlmostEqual(apex(pointer)[1], scale[row], delta=1)

    def test_the_heading_bug_sits_on_its_heading(self):
        drawn = shapes('hsi', dict(self.MIXED, bug=30))
        bug = next(s for s in drawn if s.fill == BUG)
        self.assertAngle(bearing(middle(bug)), 60)

    def test_the_windows_show_course_distance_and_source(self):
        params = dict(self.MIXED, dme=12.4, src='LOC')
        for lang, distance in (('fr', '12,4'), ('en', '12.4')):
            drawn = shapes('hsi', params, lang)
            for value in ('090°', distance, 'LOC'):
                self.assertGreaterEqual(written(drawn, value).size, 36)

    def test_a_deviation_in_degrees_is_refused(self):
        for wrong in ({'dev': 5}, {'dev': -10}, {'gs': 3}, {'to': 'to'}):
            with self.subTest(**wrong), self.assertRaisesRegex(ValueError, f'hsi: {next(iter(wrong))} '):
                figures.render('hsi', dict(self.MIXED, **wrong))


# ------------------------------------------------------------- ILS indicator
class Ils(Display):
    @staticmethod
    def needles(drawn):
        """(x of the localizer needle, y of the glide needle)."""
        lines = [s for s in drawn if s.stroke == YELLOW]
        assert len(lines) == 2, f'{len(lines)} needles'
        upright = min(lines, key=lambda s: abs(s.points[0][0] - s.points[1][0]))
        level = min(lines, key=lambda s: abs(s.points[0][1] - s.points[1][1]))
        return middle(upright)[0], middle(level)[1]

    @staticmethod
    def scale(drawn):
        dots = [middle(s) for s in drawn if s.tag == 'circle' and s.fill == INK and s.r < 14]
        return sorted(x for x, y in dots if abs(y) < 1), sorted(y for x, y in dots if abs(x) < 1)

    def test_each_needle_stands_on_its_dot_and_on_its_side(self):
        for loc, gs, column, row in ((3, 2, 7, 3), (-5, -1, 0, 5), (5, -5, 9, 9), (-1, 5, 4, 0)):
            with self.subTest(loc=loc, gs=gs):
                drawn = shapes('ils', {'loc': loc, 'gs': gs})
                across, down = self.scale(drawn)
                self.assertEqual((len(across), len(down)), (10, 10), 'five dots on each side')
                x, y = self.needles(drawn)
                self.assertAlmostEqual(x, across[column], delta=1)
                self.assertAlmostEqual(y, down[row], delta=1)

    def test_a_flagged_needle_goes_back_to_the_centre_under_its_name(self):
        for flag, word, frozen in (('flag_loc', 'LOC', 0), ('flag_gs', 'GS', 1)):
            with self.subTest(flag=flag):
                drawn = shapes('ils', {'loc': 3, 'gs': 2, flag: True})
                self.assertEqual(len([s for s in drawn if s.fill == FLAG]), 1)
                written(drawn, word)
                needles, free = self.needles(drawn), self.needles(shapes('ils', {'loc': 3, 'gs': 2}))
                self.assertEqual(needles[frozen], 0)
                self.assertEqual(needles[1 - frozen], free[1 - frozen])
        self.assertFalse([s for s in shapes('ils', {'loc': 3, 'gs': 2, 'flag_loc': False}) if s.fill == FLAG])

    def test_needles_stay_on_the_dial_at_full_scale(self):
        for loc, gs in ((5, 5), (-5, -5)):
            drawn = shapes('ils', {'loc': loc, 'gs': gs})
            face = min(s.r for s in drawn if s.tag == 'circle' and s.r > 200)
            for needle in (s for s in drawn if s.stroke == YELLOW):
                self.assertLess(max(math.hypot(*point) for point in needle.points), face)

    def test_only_the_marker_overflown_is_lit(self):
        for marker, colour in (('OM', '#4da3ff'), ('MM', AMBER), ('IM', '#ffffff')):
            drawn = shapes('ils', {'loc': 0, 'gs': 0, 'marker': marker})
            lamps = {s.fill: s for s in drawn if s.tag == 'circle' and middle(s)[0] > 300 and s.fill in ('#4da3ff', AMBER, '#ffffff')}
            self.assertEqual(set(lamps), {colour})
            self.assertSpot(middle(written(drawn, marker)), middle(lamps[colour]))

    def test_a_wrong_value_is_refused(self):
        for wrong in ({'loc': 6}, {'gs': -7}, {'marker': 'LOM'}):
            with self.subTest(**wrong), self.assertRaisesRegex(ValueError, f'ils: {next(iter(wrong))} '):
                figures.render('ils', {'loc': 0, 'gs': 0, **wrong})


# ------------------------------------------------------------- navigation display
class Nd(Display):
    ROUTE = [{'name': 'ORVAL', 'brg': 20, 'dist': 10}, {'name': 'BELNO', 'brg': 60, 'dist': 30, 'active': True}, {'name': 'CADIX', 'brg': 80, 'dist': 38}]
    FULL = {'hdg': 40, 'range_nm': 40, 'wpts': ROUTE, 'trk': 48, 'wind': {'dir': 270, 'kt': 45}, 'gs': 420, 'tas': 435, 'ptr': {'VOR1': 75, 'ADF2': 350}}

    @staticmethod
    def ring(drawn):
        """Centre and radius of the outer range ring: the aeroplane stands at the centre."""
        ring = max((s for s in drawn if s.tag == 'circle' and s.fill == 'none'), key=lambda s: s.r)
        return middle(ring), ring.r

    @staticmethod
    def stars(drawn, colour):
        return [s for s in drawn if s.tag == 'path' and s.closed and len(s.points) == 8 and s.stroke == colour]

    def test_points_stand_at_their_exact_bearing_and_distance_from_the_aeroplane(self):
        for mode, up in (('ARC', 40), ('ROSE', 40), ('PLAN', 0)):
            with self.subTest(mode=mode):
                drawn = shapes('nd', {'mode': mode, 'hdg': 40, 'range_nm': 40, 'wpts': self.ROUTE})
                centre, radius = self.ring(drawn)
                stars = self.stars(drawn, INK) + self.stars(drawn, ACTIVE)
                self.assertEqual(len(stars), 3)
                for star, (brg, dist) in zip(stars, ((20, 10), (80, 38), (60, 30))):
                    self.assertAngle(bearing(middle(star), centre), brg - up, 1)
                    self.assertAlmostEqual(math.dist(middle(star), centre) / radius, dist / 40, delta=.01)

    def test_the_active_point_has_its_own_colour(self):
        drawn = shapes('nd', {'mode': 'ROSE', 'hdg': 40, 'range_nm': 40, 'wpts': self.ROUTE})
        self.assertEqual({name: written(drawn, name).fill for name in ('ORVAL', 'BELNO', 'CADIX')}, {'ORVAL': INK, 'BELNO': ACTIVE, 'CADIX': INK})

    def test_an_arc_looks_ahead_and_a_rose_all_around(self):
        arc, rose = (self.ring(shapes('nd', {'mode': mode, 'hdg': 40, 'range_nm': 40})) for mode in ('ARC', 'ROSE'))
        self.assertGreater(arc[0][1], 200)
        self.assertGreater(arc[1], 1.6 * rose[1])
        self.assertSpot(rose[0], (0, 0))

    def test_the_heading_is_up_except_on_a_plan(self):
        for mode in ('ARC', 'ROSE', 'VOR', 'ILS'):
            drawn = shapes('nd', {'mode': mode, 'hdg': 40, 'range_nm': 40, **({'crs': 90, 'dev': 0} if mode in ('VOR', 'ILS') else {})})
            centre, _ = self.ring(drawn)
            self.assertAngle(bearing(middle(written(drawn, '6')), centre), 20)
            written(drawn, '040°')
        plan = shapes('nd', {'mode': 'PLAN', 'hdg': 40, 'range_nm': 40})
        for letter, angle in (('N', 0), ('E', 90), ('S', 180), ('W', 270)):
            self.assertAngle(bearing(middle(written(plan, letter))), angle)
        self.assertFalse([s for s in plan if s.text == '040°'], 'no compass information on a plan')

    def test_rings_carry_half_and_full_range(self):
        for lang, half in (('fr', '7,5 NM'), ('en', '7.5 NM')):
            for mode in ('ARC', 'ROSE', 'PLAN'):
                drawn = shapes('nd', {'mode': mode, 'hdg': 40, 'range_nm': 15}, lang)
                centre, radius = self.ring(drawn)
                self.assertAlmostEqual(math.dist(middle(written(drawn, half)), centre) / radius, .5, delta=.12)
                self.assertAlmostEqual(math.dist(middle(written(drawn, '15 NM')), centre) / radius, 1, delta=.25)

    def test_the_wind_arrow_blows_across_the_screen_as_across_the_aeroplane(self):
        for mode, hdg, wind, expected in (('ARC', 360, 270, 90), ('ROSE', 270, 270, 180), ('ROSE', 40, 270, 50), ('PLAN', 40, 270, 90)):
            with self.subTest(mode=mode, hdg=hdg):
                drawn = shapes('nd', {'mode': mode, 'hdg': hdg, 'range_nm': 40, 'wind': {'dir': wind, 'kt': 45}})
                text = middle(written(drawn, '270/45'))
                head = min((s for s in drawn if s.fill == GREEN and s.closed and len(s.points) == 3), key=lambda s: math.dist(middle(s), text))
                shaft = min((s for s in drawn if s.stroke == GREEN and not s.closed), key=lambda s: math.dist(middle(s), text))
                self.assertAngle(bearing(shaft.points[1], shaft.points[0]), expected, 2)
                self.assertLess(math.dist(middle(head), shaft.points[1]), math.dist(middle(head), shaft.points[0]))

    def test_the_track_leaves_the_aeroplane_on_the_side_of_the_drift(self):
        drawn = shapes('nd', {'mode': 'ARC', 'hdg': 40, 'range_nm': 40, 'trk': 48})
        centre, radius = self.ring(drawn)
        diamond = next(s for s in drawn if s.closed and len(s.points) == 4 and s.stroke == GREEN)
        self.assertAngle(bearing(middle(diamond), centre), 8)
        self.assertAlmostEqual(math.dist(middle(diamond), centre), radius, delta=20)

    def test_pointers_show_the_station_single_for_one_and_double_for_two(self):
        for name, qdm, colour, bars in (('VOR1', 75, CYAN, 1), ('ADF2', 350, PURPLE, 2), ('VOR2', 200, CYAN, 2)):
            with self.subTest(pointer=name):
                drawn = shapes('nd', {'mode': 'ROSE', 'hdg': 40, 'range_nm': 40, 'ptr': {name: qdm}})
                (_, _), radius = self.ring(drawn)
                near = [s for s in drawn if radius * .5 < math.hypot(*middle(s)) < radius]
                head = next(s for s in near if s.fill == colour and s.closed)
                self.assertAngle(bearing(apex(head)), qdm - 40)
                shafts = [s for s in near if s.stroke == colour and abs((bearing(middle(s)) - qdm + 40 + 180) % 360 - 180) < 20]
                self.assertEqual(len(shafts), bars)
                self.assertEqual(written(drawn, name).fill, colour)

    def test_a_vor_page_reads_like_an_hsi(self):
        params = {'mode': 'VOR', 'hdg': 330, 'range_nm': 40, 'crs': 90, 'dev': 2, 'to': 'TO'}
        drawn = shapes('nd', params)
        self.assertAngle(bearing(middle(Hsi.bar(drawn))), 210)
        triangle = Hsi.triangle(drawn)
        self.assertAngle(bearing(apex(triangle), middle(triangle)), 120)
        written(drawn, '090°')
        written(drawn, 'VOR')
        ils = shapes('nd', dict(params, mode='ILS'))
        self.assertAngle(bearing(middle(Hsi.bar(ils))), 210)
        self.assertIsNone(Hsi.triangle(ils), 'a localizer has no TO and no FROM')

    def test_names_stay_clear_of_the_route_and_of_each_other(self):
        routes = (self.ROUTE, [{'name': 'ALFAR', 'brg': 38, 'dist': 8}, {'name': 'BOSKO', 'brg': 42, 'dist': 17, 'active': True}, {'name': 'CLEMA', 'brg': 41, 'dist': 27}, {'name': 'DORIN', 'brg': 55, 'dist': 34}])
        for route in routes:
            for mode in ('ARC', 'ROSE', 'PLAN'):
                with self.subTest(mode=mode, points=len(route)):
                    drawn = shapes('nd', dict(self.FULL, mode=mode, wpts=route) if mode != 'PLAN' else {'mode': mode, 'hdg': 40, 'range_nm': 40, 'wpts': route})
                    centre, radius = self.ring(drawn)
                    spots = [(centre[0] + w['dist'] / 40 * radius * math.sin(math.radians(w['brg'] - (0 if mode == 'PLAN' else 40))),
                              centre[1] - w['dist'] / 40 * radius * math.cos(math.radians(w['brg'] - (0 if mode == 'PLAN' else 40)))) for w in route]
                    legs = [(a[0] + (b[0] - a[0]) * k / 60, a[1] + (b[1] - a[1]) * k / 60) for a, b in zip(spots, spots[1:]) for k in range(61)]
                    boxes = []
                    for point in route:
                        name = next(s for s in drawn if s.text == point['name'])
                        x, y = middle(name)
                        half = len(point['name']) * name.size * .33
                        x += {'start': half, 'end': -half}.get(name.anchor, 0)
                        self.assertFalse([1 for a, b in legs if abs(a - x) < half and abs(b - y) < name.size * .36], f'{point["name"]} is crossed by the route')
                        self.assertFalse([1 for a, b, h in boxes if abs(a - x) < half + h and abs(b - y) < name.size * .8], f'{point["name"]} touches another name')
                        boxes.append((x, y, half))

    def test_no_text_covers_another(self):
        for change in ({}, {'mode': 'ROSE'}, {'hdg': 330, 'trk': 338}, {'hdg': 87, 'wind': {'dir': 350, 'kt': 110}}, {'hdg': 13, 'ptr': {'VOR1': 1, 'ADF1': 2, 'VOR2': 3, 'ADF2': 4}}):
            with self.subTest(**change):
                assertNoOverlap(self, shapes('nd', {**self.FULL, 'mode': 'ARC', **change}))
        plan = [{'name': 'TIMAR', 'brg': 250, 'dist': 60}, {'name': 'ORVAL', 'brg': 0, 'dist': 0, 'active': True}, {'name': 'BELNO', 'brg': 45, 'dist': 35}, {'name': 'CADIX', 'brg': 100, 'dist': 70}]
        assertNoOverlap(self, shapes('nd', {'mode': 'PLAN', 'hdg': 40, 'range_nm': 80, 'wpts': plan}))
        for hdg in range(0, 30, 3):
            assertNoOverlap(self, shapes('nd', {'mode': 'ARC', 'hdg': hdg, 'range_nm': 40, 'gs': 455, 'tas': 478, 'wind': {'dir': 350, 'kt': 110}}))

    def test_a_pointer_never_hides_the_course_arrow(self):
        """On an ILS the locator bearing is often the course itself."""
        drawn = shapes('nd', {'mode': 'ILS', 'hdg': 262, 'range_nm': 20, 'crs': 268, 'dev': 0, 'ptr': {'ADF1': 268}})
        reach = max(math.hypot(*point) for s in drawn if YELLOW in (s.fill, s.stroke) and s.tag == 'path' for point in s.points)
        near = min(math.hypot(*point) for s in drawn if PURPLE in (s.fill, s.stroke) and s.tag == 'path' and math.hypot(*middle(s)) < 262 for point in s.points)
        self.assertGreater(near, reach)

    def test_an_active_point_off_the_screen_is_refused(self):
        far = [{'name': 'ORVAL', 'brg': 20, 'dist': 10}, {'name': 'BELNO', 'brg': 60, 'dist': 55, 'active': True}]
        with self.assertRaisesRegex(ValueError, 'nd: BELNO is off the screen'):
            figures.render('nd', {'mode': 'ROSE', 'hdg': 40, 'range_nm': 40, 'wpts': far})
        behind = [{'name': 'ORVAL', 'brg': 220, 'dist': 20}, {'name': 'BELNO', 'brg': 60, 'dist': 30, 'active': True}]
        drawn = shapes('nd', {'mode': 'ARC', 'hdg': 40, 'range_nm': 40, 'wpts': behind})
        self.assertFalse([s for s in drawn if s.text == 'ORVAL'], 'a passed point leaves the screen, its leg stays')
        self.assertEqual(len(self.stars(drawn, ACTIVE)), 1)

    def test_what_a_mode_cannot_show_is_refused(self):
        base = {'hdg': 40, 'range_nm': 40}
        for params, reason in (({'mode': 'MAP'}, 'mode must be one of'), ({'mode': 'VOR', 'crs': 90, 'dev': 0, 'wpts': self.ROUTE}, 'VOR mode does not show wpts'),
                               ({'mode': 'VOR'}, 'VOR mode needs crs'), ({'mode': 'ARC', 'crs': 90}, 'ARC mode does not show crs'), ({'mode': 'PLAN', 'trk': 48}, 'PLAN mode does not show trk'),
                               ({'mode': 'ROSE', 'ptr': {'VOR3': 10}}, 'ptr must be one of'), ({'mode': 'VOR', 'crs': 90, 'dev': 5}, 'dev is given in dots')):
            with self.subTest(**params), self.assertRaisesRegex(ValueError, f'nd: {reason}'):
                figures.render('nd', {**base, **params})


# ------------------------------------------------------------- traffic display
class Tcas(Display):
    SCENE = [{'brg': 30, 'dist': 4, 'rel': 5, 'trend': 'down', 'type': 'TA'}, {'brg': 330, 'dist': 5, 'rel': -12, 'trend': '', 'type': 'other'},
             {'brg': 0, 'dist': 2, 'rel': 2, 'trend': 'up', 'type': 'RA'}, {'brg': 250, 'dist': 3, 'rel': 0, 'trend': '', 'type': 'proximate'}]
    VSI = {'fpm': -300, 'red': [[-6000, 1500]], 'green': [[1500, 2000]]}

    @staticmethod
    def own(drawn):
        """The 2 NM ring is made of twelve dots centred on the aeroplane: (centre, pixels per NM)."""
        dots = [middle(s) for s in drawn if s.tag == 'circle' and s.fill == INK and s.r < 8]
        assert len(dots) == 12, f'{len(dots)} dots'
        centre = tuple(sum(values) / 12 for values in zip(*dots))
        return centre, math.dist(dots[0], centre) / 2

    @staticmethod
    def symbol(drawn, kind):
        """Shape and colour of the four standard symbols."""
        solid = lambda s: s.closed and len(s.points) == 4 and s.tag == 'path'
        found = [s for s in drawn if {'TA': s.tag == 'circle' and s.fill == AMBER, 'RA': s.tag == 'rect' and s.fill == RED,
                                      'proximate': solid(s) and s.fill == CYAN, 'other': solid(s) and s.stroke == CYAN and s.fill != CYAN}[kind]]
        assert len(found) == 1, f'{len(found)} symbols for {kind}'
        return found[0]

    def test_every_symbol_stands_at_its_true_bearing_and_distance(self):
        for extra in ({}, {'vsi': self.VSI}):
            drawn = shapes('tcas', {'range_nm': 6, 'traffic': self.SCENE, **extra})
            centre, unit = self.own(drawn)
            for traffic in self.SCENE:
                with self.subTest(type=traffic['type'], **extra):
                    spot = middle(self.symbol(drawn, traffic['type']))
                    self.assertAngle(bearing(spot, centre), traffic['brg'])
                    self.assertAlmostEqual(math.dist(spot, centre) / unit, traffic['dist'], delta=.03)

    def test_the_aeroplane_leaves_two_thirds_of_the_screen_ahead(self):
        drawn = shapes('tcas', {'range_nm': 6, 'traffic': []})
        screen = max((s for s in drawn if s.tag == 'rect'), key=lambda s: s.points[2][1] - s.points[0][1])
        top, bottom = screen.points[0][1], screen.points[2][1]
        self.assertAlmostEqual((bottom - self.own(drawn)[0][1]) / (bottom - top), 1 / 3, delta=.02)

    def test_the_altitude_tag_is_on_the_side_of_the_traffic(self):
        drawn = shapes('tcas', {'range_nm': 6, 'traffic': self.SCENE})
        for kind, tag, above in (('TA', '+05', True), ('RA', '+02', True), ('other', '−12', False), ('proximate', '00', False)):
            x, y = middle(self.symbol(drawn, kind))
            text = written(drawn, tag)
            self.assertAlmostEqual(text.points[0][0], x, delta=1)
            self.assertEqual(text.points[0][1] < y, above, f'{tag} is on the wrong side')
            self.assertLess(abs(text.points[0][1] - y), 60)

    def test_the_arrow_tells_a_climb_from_a_descent(self):
        drawn = shapes('tcas', {'range_nm': 6, 'traffic': self.SCENE})
        for colour, sign in ((AMBER, 1), (RED, -1)):
            shaft = next(s for s in drawn if s.stroke == colour and s.tag == 'path' and not s.closed)
            (_, start), (_, end) = shaft.points
            self.assertGreater(sign * (end - start), 15)
        self.assertFalse([s for s in drawn if s.stroke == CYAN and not s.closed], 'level traffic has no arrow')

    def test_a_resolution_advisory_colours_the_speeds_it_names(self):
        def dial(fpm):
            drawn = shapes('tcas', {'range_nm': 6, 'traffic': [], 'vsi': dict(self.VSI, fpm=fpm)})
            face = next(s for s in drawn if s.tag == 'circle' and s.r > 200)
            needle = next(s for s in drawn if s.fill == INK and s.closed and len(s.points) == 5)
            tip = max(needle.points, key=lambda point: math.dist(point, middle(face)))
            arcs = {s.stroke: [bearing(point, middle(face)) for point in (s.points[0], s.points[-1])] for s in drawn if s.stroke in (RED, GREEN) and not s.closed}
            return bearing(tip, middle(face)), arcs, bearing(middle(written(drawn, '0')), middle(face))
        level, _, zero = dial(0)
        self.assertAngle(level, 270)
        self.assertAngle(zero, 270)
        climb, arcs, _ = dial(1500)
        self.assertAngle(arcs[RED][1], climb)
        self.assertAngle(arcs[GREEN][0], climb)
        self.assertAngle(arcs[GREEN][1], dial(2000)[0])
        self.assertAngle(arcs[RED][0], dial(-6000)[0])
        self.assertTrue(270 < climb < 360 and 180 < dial(-1500)[0] < 270, 'a climb is above the zero, a descent below')

    def test_long_ranges_replace_the_two_mile_ring_by_the_half_range(self):
        drawn = shapes('tcas', {'range_nm': 40, 'traffic': [{'brg': 0, 'dist': 20, 'rel': 9, 'trend': '', 'type': 'other'}]})
        self.assertFalse([s for s in drawn if s.tag == 'circle' and s.fill == INK and s.r < 8])
        rings = sorted(s.r for s in drawn if s.tag == 'circle' and s.fill == 'none')
        self.assertAlmostEqual(rings[0] * 2, rings[1], delta=1)
        for label in ('20 NM', '40 NM'):
            written(drawn, label)

    def test_no_text_covers_another(self):
        close = [{'brg': 350, 'dist': 3, 'rel': -3, 'trend': 'up', 'type': 'RA'}, {'brg': 45, 'dist': 6, 'rel': 6, 'trend': 'down', 'type': 'TA'}, {'brg': 200, 'dist': 4, 'rel': -18, 'type': 'other'}]
        for range_nm, traffic in ((6, self.SCENE), (12, close)):
            for extra in ({}, {'vsi': self.VSI}):
                assertNoOverlap(self, shapes('tcas', {'range_nm': range_nm, 'traffic': traffic, **extra}))

    def test_a_wrong_traffic_is_refused(self):
        good = {'brg': 0, 'dist': 2, 'rel': 2, 'trend': 'up', 'type': 'RA'}
        for wrong, reason in (({'type': 'ta'}, 'type must be one of'), ({'trend': 'climb'}, 'trend must be one of'), ({'brg': 180, 'dist': 5}, 'the traffic at bearing 180, 5 NM is off the screen'),
                              ({'rel': 1200}, 'rel is given in hundreds of feet')):
            with self.subTest(**wrong), self.assertRaisesRegex(ValueError, f'tcas: {reason}'):
                figures.render('tcas', {'range_nm': 6, 'traffic': [{**good, **wrong}]})


# ------------------------------------------------------------- primary flight display
class Pfd(Display):
    LEVEL = {'spd': 137, 'alt': 5240, 'hdg': 262, 'vs': 0, 'pitch': 0, 'bank': 0}
    FULL = {**LEVEL, 'vs': -700, 'pitch': 2, 'bank': 10, 'mach': .312, 'spd_sel': 140, 'alt_sel': 5000, 'hdg_sel': 270, 'qnh': 1013, 'fma': [['SPEED', ''], ['LOC', ''], ['ALT', 'G/S'], ['CAT 3', ''], ['AP1', 'A/THR']],
            'fd': {'pitch': 4, 'bank': 0}, 'loc': .5, 'gs': -1, 'bugs': {'V1': 128, 'VR': 131, 'V2': 137}, 'vmin': 112, 'vmax': 165, 'trend': 12}

    @staticmethod
    def horizon(drawn):
        """(left end, right end) of the line between sky and earth, and the centre of the aeroplane symbol."""
        sky = next(s for s in drawn if s.fill == SKY)
        return sky.points[3], sky.points[2], middle(next(s for s in drawn if s.tag == 'circle' and s.fill == AMBER))

    def scale(self, drawn, low, high):
        """Vertical position of any value of a tape, read from two of its figures."""
        (x1, y1), (x2, y2) = middle(written(drawn, str(low))), middle(written(drawn, str(high)))
        self.assertAlmostEqual(x1, x2, delta=1)
        self.assertGreater(y1, y2, 'larger values stand higher on a tape')
        return lambda value: y1 + (value - low) / (high - low) * (y2 - y1)

    def test_nose_up_puts_the_aeroplane_above_the_horizon(self):
        for pitch in (10, -5):
            left, right, own = self.horizon(shapes('pfd', dict(self.LEVEL, pitch=pitch)))
            self.assertAlmostEqual(left[1], right[1], delta=.5)
            self.assertEqual(left[1] > own[1], pitch > 0)
            self.assertEqual(round((left[1] - own[1]) / pitch), 8)

    def test_a_right_bank_turns_the_horizon_anticlockwise(self):
        left, right, _ = self.horizon(shapes('pfd', dict(self.LEVEL, bank=20)))
        self.assertAngle(bearing(right, left), 70)
        left, right, _ = self.horizon(shapes('pfd', dict(self.LEVEL, bank=-20)))
        self.assertAngle(bearing(right, left), 110)

    def test_the_pitch_figures_leave_the_bank_scale_readable(self):
        for pitch, bank in ((14, -20), (0, 0), (2, 30), (-14, 45), (3, 10)):
            drawn = shapes('pfd', dict(self.LEVEL, pitch=pitch, bank=bank))
            own = self.horizon(drawn)[2]
            figures_ = [s for s in drawn if s.text in ('10', '20', '30') and math.dist(middle(s), own) < 200]
            self.assertGreaterEqual(len(figures_), 2)
            self.assertLess(max(math.dist(middle(s), own) for s in figures_), 156)

    def test_the_tapes_carry_the_present_values_at_the_level_of_the_aeroplane(self):
        drawn = shapes('pfd', self.LEVEL)
        own = self.horizon(drawn)[2]
        self.assertAlmostEqual(self.scale(drawn, 120, 160)(137), own[1], delta=1)
        self.assertAlmostEqual(self.scale(drawn, 5000, 5400)(5240), own[1], delta=1)
        speed, altitude = middle(written(drawn, '137')), middle(written(drawn, '5240'))
        self.assertAlmostEqual(speed[1], own[1], delta=1)
        self.assertAlmostEqual(altitude[1], own[1], delta=1)
        self.assertTrue(speed[0] < own[0] < altitude[0], 'speed on the left, altitude on the right')

    def test_marks_of_the_speed_tape_stand_at_their_speed(self):
        drawn = shapes('pfd', self.FULL)
        at = self.scale(drawn, 120, 160)
        marks = [s for s in drawn if s.stroke == GREEN and not s.closed and middle(s)[0] < -400]
        self.assertEqual([round(middle(s)[1]) for s in marks], [round(at(v)) for v in (128, 131, 137)])
        low, high = sorted((s for s in drawn if s.tag == 'rect' and s.fill == RED), key=lambda s: -s.points[0][1])
        self.assertAlmostEqual(low.points[0][1], at(112), delta=1)
        self.assertAlmostEqual(high.points[2][1], at(165), delta=1)
        trend = next(s for s in drawn if s.stroke == YELLOW and not s.closed and middle(s)[0] < -400)
        self.assertAlmostEqual(trend.points[0][1], at(137), delta=1)
        head = next(s for s in drawn if s.fill == YELLOW and s.closed and middle(s)[0] < -400)
        self.assertAlmostEqual(min(y for _, y in head.points), at(149), delta=1)

    def test_the_trend_of_a_slowing_aeroplane_points_down(self):
        drawn = shapes('pfd', dict(self.LEVEL, trend=-10))
        head = next(s for s in drawn if s.fill == YELLOW and s.closed)
        self.assertAlmostEqual(max(y for _, y in head.points), self.scale(drawn, 120, 160)(127), delta=1)

    def test_the_vertical_speed_points_up_in_a_climb(self):
        for vs, text in ((1500, '+1500'), (-700, '−700')):
            drawn = shapes('pfd', dict(self.LEVEL, vs=vs))
            own = self.horizon(drawn)[2]
            needle = next(s for s in drawn if s.tag == 'path' and s.stroke == INK and not s.closed and s.width == 9)
            tip = min(needle.points)
            self.assertEqual(tip[1] < own[1], vs > 0)
            self.assertEqual(middle(written(drawn, text))[1] < own[1], vs > 0)

    def test_engaged_modes_are_green_above_armed_ones(self):
        drawn = shapes('pfd', self.FULL)
        engaged, armed = written(drawn, 'ALT'), written(drawn, 'G/S')
        self.assertEqual((engaged.fill, armed.fill), (GREEN, CYAN))
        self.assertAlmostEqual(engaged.points[0][0], armed.points[0][0], delta=.5)
        self.assertLess(engaged.points[0][1], armed.points[0][1])
        order = [middle(written(drawn, mode))[0] for mode in ('SPEED', 'LOC', 'ALT', 'CAT 3', 'AP1')]
        self.assertEqual(order, sorted(order))

    def test_the_command_bars_stand_where_the_aeroplane_must_go(self):
        for fd, up, right in (({'pitch': 6, 'bank': 25}, True, True), ({'pitch': -3, 'bank': -20}, False, False)):
            drawn = shapes('pfd', dict(self.LEVEL, fd=fd))
            own = self.horizon(drawn)[2]
            bars = [s for s in drawn if s.stroke == ACTIVE and not s.closed]
            level = next(s for s in bars if s.points[0][1] == s.points[1][1])
            upright = next(s for s in bars if s.points[0][0] == s.points[1][0])
            self.assertEqual((middle(level)[1] < own[1], middle(upright)[0] > own[0]), (up, right))
        drawn = shapes('pfd', dict(self.LEVEL, pitch=5, bank=15, fd={'pitch': 5, 'bank': 15}))
        own = self.horizon(drawn)[2]
        for bar in (s for s in drawn if s.stroke == ACTIVE and not s.closed):
            self.assertSpot(middle(bar), own)

    def test_beam_deviations_use_the_same_sides_as_the_hsi(self):
        drawn = shapes('pfd', dict(self.LEVEL, loc=1, gs=2))
        own = self.horizon(drawn)[2]
        dots = [middle(s) for s in drawn if s.tag == 'circle' and s.stroke == INK]
        across, down = sorted(x for x, y in dots if abs(x - own[0]) < 150), sorted(y for x, y in dots if abs(x - own[0]) > 150)
        loc, gs = [middle(s) for s in drawn if s.fill == ACTIVE and s.closed]
        self.assertAlmostEqual(loc[0], across[2], delta=1)
        self.assertAlmostEqual(gs[1], down[0], delta=1)

    def test_the_heading_strip_reads_to_the_right(self):
        drawn = shapes('pfd', dict(self.LEVEL, hdg=355, hdg_sel=10))
        own = self.horizon(drawn)[2]
        strip = [s for s in drawn if middle(s)[1] > own[1] + 230]
        low, high = middle(written(strip, '34'))[0], middle(written(strip, '1'))[0]
        self.assertAlmostEqual(low + (high - low) / 2, own[0], delta=1)
        bug = next(s for s in drawn if s.fill == CYAN and s.closed)
        self.assertAlmostEqual(middle(bug)[0], high, delta=1)
        far = shapes('pfd', dict(self.LEVEL, hdg=355, hdg_sel=90))
        self.assertGreater(middle(written(far, '090'))[0], own[0] + 200, 'a target off the strip is written on its side')

    def test_words_and_numbers_of_both_languages(self):
        for lang, mach in (('fr', 'M 0,312'), ('en', 'M 0.312')):
            drawn = shapes('pfd', self.FULL, lang)
            written(drawn, mach)
            written(drawn, 'QNH 1013')
        written(shapes('pfd', dict(self.LEVEL, qnh='STD')), 'STD')

    def test_no_text_covers_another(self):
        for change in ({}, {'hdg': 90, 'spd': 120, 'alt': 38000, 'alt_sel': 38000, 'qnh': 'STD', 'bugs': {}, 'hdg_sel': 270}, {'spd': 131, 'pitch': 12, 'bank': -30}):
            with self.subTest(**change):
                assertNoOverlap(self, shapes('pfd', {**self.FULL, **change}))

    def test_a_wrong_value_is_refused(self):
        for wrong, reason in (({'qnh': 29.92}, 'qnh is'), ({'loc': 4}, 'loc is given in dots'), ({'vs': 9000}, 'vs is given in ft/min'), ({'bugs': {'V1': 90}}, 'V1 at 90 kt is off the speed tape'),
                              ({'fma': [['A', '']] * 6}, 'fma has 5 columns at most')):
            with self.subTest(**wrong), self.assertRaisesRegex(ValueError, f'pfd: {reason}'):
                figures.render('pfd', {**self.LEVEL, **wrong})


class EveryDisplay(unittest.TestCase):
    def test_a_fraction_of_a_degree_is_accepted(self):
        for kind, params, value in (('hsi', dict(Hsi.MIXED, crs=267.6), '268°'), ('nd', {'mode': 'ILS', 'hdg': 262.4, 'range_nm': 20, 'crs': 268, 'dev': 0, 'wind': {'dir': 0, 'kt': 5}}, '360/05'), ('pfd', dict(Pfd.LEVEL, hdg=359.7), '360')):
            written(shapes(kind, params), value)

    def test_both_languages_draw_the_same_thing(self):
        samples = {'hsi': dict(Hsi.MIXED, dme=12.4), 'ils': {'loc': 1, 'gs': 2, 'marker': 'OM'}, 'nd': dict(Nd.FULL, mode='ARC'), 'tcas': {'range_nm': 6, 'traffic': Tcas.SCENE, 'vsi': Tcas.VSI}, 'pfd': Pfd.FULL}
        for kind, params in samples.items():
            with self.subTest(kind=kind):
                french, english = ([(s.tag, s.fill, s.points) for s in shapes(kind, params, lang)] for lang in ('fr', 'en'))
                self.assertEqual(french, english)


if __name__ == '__main__':
    unittest.main()
