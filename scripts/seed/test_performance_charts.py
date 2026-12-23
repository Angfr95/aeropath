"""A chained performance graph must give, read with a finger, the value that its author computed."""
import json
import re
import sys
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parents[1] / 'illustrations')]
import figures
from test_upper_air_charts import distance, shapes

CURVE, REFERENCE = '#58dfed', '#ffcd70'


def axis(label, low, high, step):
    return {'label': label, 'label_en': f'{label} EN', 'min': low, 'max': high, 'step': step}


def roll(temperature, altitude):
    return 300 + 4 * temperature + .05 * altitude


# Mass: 0.5 m per kg from the reference at 1 200 kg. Wind: 8 m per knot from the reference at 0.
TAKE_OFF = {'y': axis('Distance (m)', 0, 1000, 100), 'panels': [
    {'x': axis('Température (°C)', -20, 40, 10), 'lines': [{'label': f'{h} ft', 'pts': [[c, roll(c, h)] for c in (-20, 40)]} for h in (0, 2000, 4000, 6000)]},
    {'x': axis('Masse (kg)', 900, 1200, 100), 'ref': 1200, 'lines': [{'label': '', 'pts': [[900, y - 150], [1200, y]]} for y in (300, 500, 700, 900)]},
    {'x': axis('Vent (kt)', -10, 30, 10), 'ref': 0, 'lines': [{'label': 'Vent de face', 'label_en': 'Headwind', 'pts': [[-10, y + 80], [0, y], [30, y - 240]]} for y in (300, 500, 700)]}]}


class Graph:
    """A drawn graph, read with its own scales."""
    def __init__(self, params, lang='fr'):
        self.shapes = shapes(figures.render('chain', params, lang))
        self.frames = sorted((s.points for s in self.shapes if s.tag == 'rect' and s.fill == 'none'), key=lambda p: p[0][0])
        self.texts = [(s.text, *s.points[0], s.size) for s in self.shapes if s.tag == 'text' and s.text]

    def lines(self, colour):
        return [s for s in self.shapes if s.tag == 'path' and s.stroke == colour]

    def scale(self, labels):
        """Linear scale through two numbers written on an axis: (value, place), (value, place)."""
        (a, p), (b, q) = labels
        return lambda place: a + (place - p) * (b - a) / (q - p)

    def heights(self, side='left'):
        edge = self.frames[0][0][0] if side == 'left' else self.frames[-1][1][0]
        found = [(float(re.sub(r'[  ,]', '', text).replace('−', '-')), y) for text, x, y, _ in self.texts
                 if re.fullmatch(r'−?[\d  ,]+', text) and (x < edge if side == 'left' else x > edge) and y < self.frames[0][2][1] + 5]
        return sorted(found)

    def across(self, panel, low, high):
        left, right = self.frames[panel][0][0], self.frames[panel][1][0]
        return lambda value: left + (value - low) / (high - low) * (right - left)

    def crossing(self, panel, x):
        """Heights at which the curves of a panel cross a vertical, from the top."""
        left, right = self.frames[panel][0][0] - 1, self.frames[panel][1][0] + 1
        out = []
        for s in self.lines(CURVE):
            if all(left <= a <= right for a, _ in s.points):
                for (x1, y1), (x2, y2) in zip(s.points, s.points[1:]):
                    if min(x1, x2) - .2 <= x <= max(x1, x2) + .2 and x1 != x2:
                        out.append(y1 + (x - x1) / (x2 - x1) * (y2 - y1))
                        break
        return sorted(out)


class ChainedGraph(unittest.TestCase):
    def follow(self, graph, panel, height, start, end):
        """Move from one vertical to another between the two nearest guide lines, in proportion."""
        before, after = graph.crossing(panel, start), graph.crossing(panel, end)
        i = max(1, min(len(before) - 1, next((i for i, y in enumerate(before) if y > height), len(before) - 1)))
        share = (height - before[i - 1]) / (before[i] - before[i - 1])
        return after[i - 1] + share * (after[i] - after[i - 1])

    def test_a_finger_finds_the_value_of_the_author(self):
        """20 °C and 2 000 ft give 480 m; 1 000 kg takes 100 m off; 10 kt of headwind takes 80 m off: 300 m."""
        graph = Graph(TAKE_OFF)
        value = graph.scale((graph.heights()[0], graph.heights()[-1]))
        height = graph.crossing(0, graph.across(0, -20, 40)(20))[2]   # the curves of 6 000, 4 000, then 2 000 ft
        self.assertAlmostEqual(480, value(height), delta=3)
        mass, wind = graph.across(1, 900, 1200), graph.across(2, -10, 30)
        height = self.follow(graph, 1, height, mass(1200), mass(1000))
        self.assertAlmostEqual(380, value(height), delta=3)
        self.assertAlmostEqual(300, value(self.follow(graph, 2, height, wind(0), wind(10))), delta=3)

    def test_the_panels_share_their_heights_and_the_result_is_read_on_the_right(self):
        graph = Graph(TAKE_OFF)
        self.assertEqual(1, len({(round(f[0][1], 1), round(f[2][1], 1)) for f in graph.frames}))
        self.assertEqual([v for v, _ in graph.heights('left')], [v for v, _ in graph.heights('right')])
        for (_, a), (_, b) in zip(graph.heights('left'), graph.heights('right')):
            self.assertAlmostEqual(a, b, delta=.5)

    def test_the_graduations_let_one_percent_be_read(self):
        for high, step in ((1000, 100), (5000, 1000), (3000, 500), (120, 20), (60, 10)):
            params = {'y': axis('d', 0, high, step), 'panels': [{'x': axis('x', 0, 10, 2), 'lines': [{'label': 'a', 'pts': [[0, 0], [10, high]]}]}]}
            graph = Graph(params)
            (left, top), (right, _), (_, bottom), _ = graph.frames[0]
            rows = {round(s.points[0][1], 1) for s in graph.shapes if s.tag == 'path' and len(s.points) == 2 and abs(s.points[0][1] - s.points[1][1]) < .01
                    and s.points[1][0] - s.points[0][0] > .9 * (right - left) and top - 1 < s.points[0][1] < bottom + 1}
            gaps = [b - a for a, b in zip(sorted(rows), sorted(rows)[1:])]
            self.assertLessEqual(max(gaps), .026 * (bottom - top), f'0 to {high}')   # half a division is about one percent
            self.assertGreater(min(gaps), 5)

    def test_the_reference_stands_at_its_value_under_its_name(self):
        graph = Graph(TAKE_OFF)
        for panel, low, high, ref in ((1, 900, 1200, 1200), (2, -10, 30, 0)):
            x = graph.across(panel, low, high)(ref)
            self.assertEqual(1, len([s for s in graph.lines(REFERENCE) if abs(s.points[0][0] - x) < 1 and abs(s.points[1][0] - x) < 1]))
            self.assertTrue(any(text == 'REF' and abs(a - x) < 1 and b < graph.frames[0][0][1] for text, a, b, _ in graph.texts))
        self.assertEqual(2, sum(text == 'REF' for text, *_ in graph.texts))

    def test_the_value_of_the_reference_is_written_at_its_foot(self):
        masses = {'x': axis('Masse (kg)', 52000, 68000, 2000), 'ref': 62000, 'lines': [{'pts': [[52000, y], [68000, y - 100]]} for y in (300, 600)]}
        graph = Graph({**TAKE_OFF, 'panels': [TAKE_OFF['panels'][0], masses, TAKE_OFF['panels'][2]]})
        x = graph.across(1, 52000, 68000)(62000)
        self.assertTrue([1 for text, a, *_ in graph.texts if text == '62 000' and abs(a - x) < 1])

    def test_the_name_of_a_short_guide_line_stands_beside_its_end(self):
        lines = [{'label': 'Vent de face', 'pts': [[0, y], [30, .7 * y]]} for y in (300, 600)] + [{'label': 'Vent arrière', 'dash': True, 'pts': [[0, y], [10, 1.25 * y]]} for y in (300, 600)]
        graph = Graph({**TAKE_OFF, 'panels': [TAKE_OFF['panels'][0], TAKE_OFF['panels'][1], {'x': axis('Vent (kt)', 0, 30, 10), 'ref': 0, 'lines': lines}] })
        x, y = next((x, y) for text, x, y, _ in graph.texts if text == 'Vent arrière')
        gaps = {bool(s.dash): min(distance((x, y), t.points) for t in graph.lines(CURVE) if bool(t.dash) == bool(s.dash) and t.points[0][0] > graph.frames[2][0][0] - 1) for s in graph.lines(CURVE)}
        self.assertLess(gaps[True], 90)
        self.assertGreater(gaps[False], 14)

    def test_no_name_covers_a_line_that_is_not_its_own(self):
        """In narrow panels the name of the tailwind lines once stood on a headwind line."""
        graph = Graph(json.loads((Path(__file__).with_name('fixtures') / 'exam_figures.json').read_text(encoding='utf-8'))['chain'][1]['params'])
        for name, dashed in (('Vent arrière', True), ('Vent de face', False)):
            (x, y, size), = [(x, y, size) for text, x, y, size in graph.texts if text == name]
            half_w, half_h = len(name) * size * .24, size * .44   # the plain background of the name
            for s in graph.lines(CURVE):
                if bool(s.dash) != dashed and s.points[0][0] > graph.frames[2][0][0] - 1:
                    for (x1, y1), (x2, y2) in zip(s.points, s.points[1:]):
                        for k in range(101):
                            a, b = x1 + (x2 - x1) * k / 100, y1 + (y2 - y1) * k / 100
                            self.assertFalse(abs(a - x) < half_w and abs(b - y) < half_h, name)

    def test_curves_too_close_for_their_names_are_refused(self):
        close = {'x': axis('x', 0, 10, 2), 'lines': [{'label': f'{n} ft', 'pts': [[0, 500 + 5 * n], [10, 500 + 5 * n]]} for n in range(4)]}
        with self.assertRaisesRegex(ValueError, 'panel 1.*name'):
            figures.render('chain', {**TAKE_OFF, 'panels': [close]})

    def test_a_scale_may_decrease_to_the_right(self):
        """Mass usually falls away from its reference."""
        panel = {'x': axis('Masse (kg)', 1200, 900, 100), 'ref': 1200, 'lines': [{'pts': [[1200, y], [900, y - 150]]} for y in (300, 600, 900)]}
        graph = Graph({**TAKE_OFF, 'panels': [TAKE_OFF['panels'][0], panel]})
        left, right = graph.frames[1][0][0], graph.frames[1][1][0]
        place = {text: x for text, x, y, _ in graph.texts if y > graph.frames[0][2][1] and x > left - 20}
        self.assertLess(place['1 200'], place['1 100'])
        self.assertAlmostEqual((place['1 100'] - left) / (right - left), 1 / 3, delta=.02)
        self.assertAlmostEqual(left, [s for s in graph.lines(REFERENCE)][0].points[0][0], delta=1)

    def test_a_name_stands_on_its_own_curve(self):
        graph = Graph(TAKE_OFF)
        rows = [s.points for s in graph.lines(CURVE) if s.points[0][0] < graph.frames[0][1][0]]
        rows.sort(key=lambda p: -p[0][1])
        for i, h in enumerate((0, 2000, 4000, 6000)):
            (x, y), = [(x, y) for text, x, y, _ in graph.texts if text == f'{h} ft']
            self.assertLess(distance((x, y), rows[i]), 3)
            self.assertGreater(min(distance((x, y), other) for j, other in enumerate(rows) if j != i), 14)

    def test_a_name_shared_by_guide_lines_is_written_once_in_the_language_of_the_reader(self):
        for lang, word in (('fr', 'Vent de face'), ('en', 'Headwind')):
            texts = [text for text, *_ in Graph(TAKE_OFF, lang).texts]
            self.assertEqual(1, texts.count(word))
        self.assertIn('Masse (kg) EN', ' '.join(texts))
        self.assertIn('1,200', texts)

    def test_no_text_touches_another(self):
        wide = {'y': axis('Distance (m)', 0, 12000, 1000), 'panels': [{'x': axis('Masse au décollage (kg)', 52000, 68000, 2000), 'ref': 60000, 'lines': [{'label': f'{n} °C', 'pts': [[52000, 1500 * n], [68000, 1500 * n + 2000]]} for n in range(1, 6)]}] * 4}
        for params in (TAKE_OFF, wide):
            boxes = [(t, x - len(t) * s * .28, y - s * .38, x + len(t) * s * .28, y + s * .38) for t, x, y, s in Graph(params).texts if 'Distance' not in t]
            for i, a in enumerate(boxes):
                for b in boxes[i + 1:]:
                    self.assertFalse(min(a[3], b[3]) - max(a[1], b[1]) > 2 and min(a[4], b[4]) - max(a[2], b[2]) > 2, f'{a[0]} / {b[0]}')

    def test_nothing_shows_the_way_to_the_answer(self):
        graph = Graph(TAKE_OFF)
        self.assertFalse([s for s in graph.shapes if s.tag == 'path' and s.fill not in (None, 'none')], 'an arrowhead is drawn')

    def test_two_families_are_told_apart_by_dashes(self):
        lines = [{'label': 'Vent arrière', 'pts': [[0, 300], [30, 500]], 'dash': True}, {'label': 'Vent de face', 'pts': [[0, 300], [30, 100]]}]
        graph = Graph({**TAKE_OFF, 'panels': [TAKE_OFF['panels'][0], {'x': axis('Vent (kt)', 0, 30, 10), 'ref': 0, 'lines': lines}]})
        for s in graph.lines(CURVE):
            if s.points[0][0] > graph.frames[1][0][0] - 1:
                self.assertEqual(s.points[-1][1] < s.points[0][1], bool(s.dash))

    def test_the_result_may_have_its_own_scale_and_the_graph_its_conditions(self):
        graph = Graph({**TAKE_OFF, 'right': axis('Pente (%)', 0, 10, 2), 'note': 'Volets 10°', 'note_en': 'Flaps 10°'})
        self.assertEqual([0, 2, 4, 6, 8, 10], [v for v, _ in graph.heights('right')])
        self.assertAlmostEqual(graph.heights('right')[-1][1], graph.heights('left')[-1][1], delta=.5)
        self.assertIn('Pente (%)', [text for text, *_ in graph.texts])
        self.assertIn('Volets 10°', [text for text, *_ in graph.texts])

    def test_a_graph_that_cannot_be_read_is_refused(self):
        first, second = TAKE_OFF['panels'][:2]
        for panels, words in (([first, dict(second, ref=1300)], 'panel 2.*1300'),
                              ([dict(first, lines=[{'pts': [[-20, 100], [40, 200]]}, {'pts': [[-20, 300], [40, 400]]}]), second], 'panel 1.*name'),
                              ([first, dict(second, lines=[{'label': '', 'pts': [[900, 100], [1000, 200]]}])], 'panel 2.*reference'),
                              ([first, dict(second, lines=second['lines'] + [{'pts': [[900, 2000], [1200, 3000]]}])], 'panel 2.*outside'),
                              ([first] * 5, 'four')):
            with self.assertRaisesRegex(ValueError, words):
                figures.render('chain', {**TAKE_OFF, 'panels': panels})


if __name__ == '__main__':
    unittest.main()
