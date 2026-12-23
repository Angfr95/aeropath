"""A danger label must look as it does on a package, and must not say in words what the question asks."""
import itertools, json, re, sys, unittest
import xml.etree.ElementTree as ET
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'illustrations'))
import figures
from figures import hazard as H

FIGS = {f['id']: f['params'] for f in json.loads((Path(__file__).resolve().parent / 'fixtures/hazard_labels.json').read_text(encoding='utf-8'))}
DIAMONDS = ['1', '2.1', '2.2', '2.3', '3', '4.1', '4.2', '4.3', '5.1', '5.2', '6.1', '6.2', '7I', '7II', '7III', '8', '9', '9A']
CODES = [*DIAMONDS, 'cargo_only']
PHONE = 360 / 1200
# Background in the upper and in the lower half: UN Model Regulations as printed in RID 5.2.2.2.2, and 49 CFR 172.411 to 172.448.
GROUND = {'1': ('orange', 'orange'), '2.1': ('red', 'red'), '2.2': ('green', 'green'), '2.3': ('white', 'white'), '3': ('red', 'red'), '4.2': ('white', 'red'),
          '4.3': ('blue', 'blue'), '5.1': ('yellow', 'yellow'), '5.2': ('red', 'yellow'), '6.1': ('white', 'white'), '6.2': ('white', 'white'),
          '7I': ('white', 'white'), '7II': ('yellow', 'white'), '7III': ('yellow', 'white'), '8': ('white', 'black')}
FIGURE = {**{c: c[0] for c in DIAMONDS}, '5.1': '5.1', '5.2': '5.2'}


def one(code, lang='fr', **more):
    return figures.render('hazard', {'labels': [code], **more}, lang)


def shapes(svg):
    """(points, fill) of the straight-edged shapes of the first label, in the order in which they are painted."""
    label = next(g for g in ET.fromstring(svg).iter('{http://www.w3.org/2000/svg}g') if (g.get('transform') or '').count('translate') and 'scale' not in g.get('transform'))
    found = []
    for e in label.iter():
        d = e.get('d') or ''
        if e.tag.endswith('path') and d.endswith('Z') and not re.search('[ACQ]', d) and e.get('fill') != 'none':
            numbers = list(map(float, re.findall(r'-?[\d.]+', d))); found.append((list(zip(numbers[::2], numbers[1::2])), e.get('fill')))
    return found


def inside(point, polygon):
    x, y = point; hit = False
    for (x1, y1), (x2, y2) in zip(polygon, polygon[1:] + polygon[:1]):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: hit = not hit
    return hit


def paint(svg, *point):
    return next(fill for polygon, fill in reversed(shapes(svg)) if inside(point, polygon))


def rgb(colour):
    return [int(colour[i:i + 2], 16) for i in (1, 3, 5)]


def hue(colour):
    r, g, b = rgb(colour)
    if min(r, g, b) > 235: return 'white'
    if max(r, g, b) < 40: return 'black'
    if r > 150 and g < 60: return 'red'
    if r > 220 and b < 60: return 'yellow' if g > 190 else 'orange'
    return 'blue' if b > g else 'green'


def contrast(one_colour, other):
    light = sorted(sum(w * (v / 255) ** 2.2 for w, v in zip((.2126, .7152, .0722), rgb(c))) + .05 for c in (one_colour, other))
    return light[1] / light[0]


def texts(svg):
    """(text, x, y, size, colour) of the drawing, without the banner."""
    return [(e.text, float(e.get('x')), float(e.get('y')), float(e.get('font-size')), e.get('fill')) for e in ET.fromstring(svg).iter('{http://www.w3.org/2000/svg}text')][1:]


def zoom(svg):
    return float(re.search(r'translate\(600 380\) scale\(([\d.]+)\)', svg)[1])


class Label(unittest.TestCase):
    def test_every_background_has_its_regulatory_colour(self):
        for code, wanted in GROUND.items():
            svg = one(code); self.assertEqual((hue(paint(svg, -74, -6)), hue(paint(svg, -55, 28))), wanted, code)

    def test_seven_red_stripes_everywhere_for_4_1_and_seven_black_ones_above_for_class_9(self):
        def runs(svg, y):
            seen = [hue(paint(svg, x / 2, y)) for x in range(-196, 197)]; return [c for c, _ in itertools.groupby(seen)]
        striped = lambda dark: ['white', dark] * 7 + ['white']
        for y in (-1.5, 1.5): self.assertEqual(runs(one('4.1', numbers=False), y), striped('red'))
        for code in ('9', '9A'):
            self.assertEqual([c for c in runs(one(code), -1.5) if c == 'black'], ['black'] * 7); self.assertEqual(hue(paint(one(code), 0, 60)), 'white')

    def test_only_the_figure_of_the_class_is_written(self):
        for code, lang in itertools.product(CODES, ('fr', 'en')):
            self.assertEqual([t[0] for t in texts(one(code, lang))], [FIGURE[code]] if code in FIGURE else [], code)
            self.assertEqual(texts(one(code, lang, numbers=False)), [], code)

    def test_the_figure_stands_out_and_is_white_on_the_black_half(self):
        for code in DIAMONDS:
            svg = one(code); (_, x, y, _, colour), = texts(svg)
            if code != '4.1': self.assertGreater(contrast(colour, paint(svg, 0, 88 if code != '8' else 86)), 3.4, code)   # black on red, imposed for 4.2, is the weakest
        self.assertEqual(hue(texts(one('8'))[0][4]), 'white')

    def test_two_labels_look_alike_only_where_the_rules_make_them_alike(self):
        body = {c: one(c, numbers=False) for c in CODES}
        same = {frozenset(pair) for pair in itertools.combinations(CODES, 2) if body[pair[0]] == body[pair[1]]}
        self.assertEqual(same, {frozenset(('2.1', '3')), frozenset(('2.3', '6.1'))})

    def test_red_bars_count_the_category_of_radioactive_packages(self):
        for code, bars in (('7I', 1), ('7II', 2), ('7III', 3)):
            self.assertEqual(sum(hue(fill) == 'red' for _, fill in shapes(one(code))), bars, code)

    def test_an_outline_detaches_every_label_from_the_background(self):
        for code in CODES:
            svg = one(code); outline = re.search(r'<g transform="translate\([^)]*\)">\s*<path [^>]*stroke="(#\w+)" stroke-width="([\d.]+)"', svg)
            self.assertGreater(contrast(outline[1], H.PLOT), 7, code); self.assertGreater(float(outline[2]) / 2 * zoom(svg) * PHONE, .8, code)


class Figure(unittest.TestCase):
    def test_the_same_picture_in_both_languages(self):
        for name, p in FIGS.items():
            fr, en = (figures.render('hazard', p, lang).split('</text>', 1) for lang in ('fr', 'en')); self.assertEqual(fr[1], en[1], name); self.assertIn('FIGURE D’ENTRAÎNEMENT', fr[0]); self.assertIn('TRAINING FIGURE', en[0])

    def test_letters_stand_under_their_labels_in_the_order_of_the_list(self):
        for name in ('quatre', 'trois', 'colis'):
            p = FIGS[name]; svg = figures.render('hazard', p)
            spots = [tuple(map(float, s)) for s in re.findall(r'<g transform="translate\(([-\d.]+) ([-\d.]+)\)">', svg)]; letters = [t for t in texts(svg) if t[0] in p['names']]
            self.assertEqual([t[0] for t in letters], p['names']); self.assertEqual(len(spots), len(p['labels'])); self.assertEqual(spots, sorted(spots, key=lambda s: (s[1], s[0])))
            for (x, y), (_, tx, ty, _, _) in zip(spots, letters): self.assertAlmostEqual(x, tx, 1); self.assertGreater(ty, y + 100); self.assertLess(ty, y + 145)

    def test_labels_are_apart_and_large_enough_on_a_phone(self):
        for name, p in FIGS.items():
            svg = figures.render('hazard', p); k = zoom(svg) * PHONE; self.assertGreater(200 * k, 78, name)
            for text, *_, size, _ in texts(svg): self.assertGreater(size * k, 7, (name, text))
            spots = [tuple(map(float, s)) for s in re.findall(r'<g transform="translate\(([-\d.]+) ([-\d.]+)\)">', svg)]
            for a, b in itertools.combinations(spots, 2): self.assertTrue(abs(a[0] - b[0]) >= 210 or abs(a[1] - b[1]) >= 210, name)

    def test_slips_of_an_author(self):
        cases = {'one to four labels': [{'labels': []}, {}, {'labels': ['1', '3', '8', '9', '5.1']}, {'labels': '8'}], 'unknown label': [{'labels': ['10']}, {'labels': [8]}, {'labels': ['7']}],
                 'twice': [{'labels': ['8', '8']}], 'as many names as labels': [{'labels': ['8', '9'], 'names': ['P']}],
                 'one letter': [{'labels': ['8'], 'names': ['Acide']}, {'labels': ['8'], 'names': ['8']}], 'own letter': [{'labels': ['8', '9'], 'names': ['P', 'P']}],
                 'true or false': [{'labels': ['8'], 'numbers': 0}, {'labels': ['8'], 'numbers': 'non'}], 'unknown key': [{'labels': ['8'], 'title': 'x'}],
                 'only their figures tell': [{'labels': ['2.1', '3'], 'numbers': False}, {'labels': ['6.1', '8', '2.3'], 'numbers': False}]}
        for message, wrong in cases.items():
            for i, p in enumerate(wrong):
                with self.subTest(message, i=i), self.assertRaisesRegex(ValueError, 'hazard: .*' + message): figures.render('hazard', p)
        figures.render('hazard', {'labels': ['2.1', '3']})


class Words(unittest.TestCase):
    def test_the_replacement_text_describes_without_naming_the_danger(self):
        danger = re.compile(r'inflamm|flammab|corros|toxi|poison|explos|radioact|comburant|oxidi|peroxid|peroxyd|infect|dang|hazard|lithium|cargo|interdit|forbidden|bombe|bomb\b', re.I)
        for code in CODES:
            fr, en = (H.describe({'labels': [code]}, lang) for lang in ('fr', 'en')); self.assertNotEqual(fr, en)
            for text in (fr, en): self.assertIsNone(danger.search(text), (code, text)); self.assertGreater(len(text), 30)
            self.assertEqual(FIGURE.get(code, '-') in H.describe({'labels': [code], 'numbers': False}), False, code)

    def test_the_replacement_text_names_every_colour_of_the_background_and_every_letter(self):
        french = {'orange': 'orange', 'red': 'rouge', 'green': 'vert', 'white': 'blanc', 'blue': 'bleu', 'yellow': 'jaune', 'black': 'noir'}
        for code, colours in GROUND.items():
            for colour in colours: self.assertIn(french[colour], H.describe({'labels': [code]}, 'fr'), code); self.assertIn(colour, H.describe({'labels': [code]}, 'en'), code)
        for lang in ('fr', 'en'):
            text = H.describe(FIGS['quatre'], lang)
            for letter in 'PQRS': self.assertRegex(text, rf'\b{letter}\b')


if __name__ == '__main__': unittest.main()
