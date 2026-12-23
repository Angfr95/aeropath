"""The exam figures must draw what their parameters say, in both languages."""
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
from figures.navigation import _smooth
from figures.pen import Pen
from figures.plates import PLATES
from figures.weather import pressure_field

SAMPLES = {
    'vor': {'obs': 90, 'dev': 4, 'flag': 'TO'},
    'rbi': {'rb': 60},
    'rmi': {'hdg': 140, 'adf': 200, 'vor': 310},
    'asi': {'vs0': 45, 'vs1': 52, 'vfe': 85, 'vno': 125, 'vne': 160, 'marks': {'A': 52}},
    'altimeter': {'ft': 3450, 'hpa': 1013},
    'vsi': {'fpm': -500},
    'turn': {'rate': 1, 'ball': -.5},
    'attitude': {'pitch': 5, 'bank': -20},
    'heading': {'hdg': 275},
    'sign': {'items': [{'type': 'mandatory', 'text': '09-27'}, {'type': 'location', 'text': 'A'}]},
    'marking': {'code': 'holding_a'},
    'ground_signal': {'code': 'red_square_yellow_cross'},
    'papi': {'white': 3},
    'circuit': {'rwy': '27', 'hand': 'left', 'points': {'A': 'downwind'}},
    'marshal': {'code': 'stop'},
    'light_gun': {'colour': 'red', 'flashing': True, 'to': 'air'},
    'vac': {'name': 'BELVAL', 'elev_ft': 620, 'runways': [{'qfu': '09/27', 'length_m': 900, 'width_m': 30, 'surface': 'revêtue', 'surface_en': 'paved'}],
            'circuit': {'rwy': '27', 'side': 'S', 'height_ft': 1000}, 'freq': '119.255'},
    'isobars': {'centres': [{'t': 'A', 'x': 25, 'y': 30, 'hpa': 1030}, {'t': 'D', 'x': 75, 'y': 70, 'hpa': 995}], 'step': 5},
    'front': {'type': 'warm', 'points': {'A': 20}},
    'sigwx': {'codes': ['thunderstorm', 'icing_severe']},
    'temsi': {'zones': [{'id': '1', 'lines': ['BKN ST'], 'lines_en': ['BKN ST']}, {'id': '2', 'lines': ['CAVOK'], 'lines_en': ['CAVOK']}], 'valid': '12 UTC', 'zero_ft': 6500},
    'wind_barb': {'dir': 300, 'kt': 65},
    'wintem': {'level': 'FL 050', 'cells': [[{'dir': 270, 'kt': 20, 't': -5}, {'dir': 290, 'kt': 25, 't': -6}]]},
    'xy': {'x': {'label': 'Température (°C)', 'label_en': 'Temperature (°C)', 'min': 0, 'max': 10, 'step': 2},
           'y': {'label': 'Altitude (ft)', 'label_en': 'Altitude (ft)', 'min': 0, 'max': 4000, 'step': 1000},
           'curves': [{'label': 'Air', 'label_en': 'Air', 'pts': [[8, 0], [2, 4000]]}], 'points': {'VS1': [8, 0]}},
    'airspace': {'max_ft': 5000, 'zones': [{'name': 'TMA', 'cls': 'D', 'from': 20, 'to': 80, 'floor': 1500, 'top': 5000}]},
    'triangle': {'track': 90, 'heading': 80, 'wind_from': 20, 'tas': 100},
    'grid': {'lat': [45, 47], 'lon': [-1, 2], 'points': {'A': [46, 0]}},
    'plate': {'name': 'eye'},
    'map': {'width_nm': 30, 'features': [{'t': 'town', 'x': 30, 'y': 30, 'label': 'ORVAL'}, {'t': 'river', 'pts': [[0, 10], [100, 20]]}]},
}
TRIALS = json.loads((Path(__file__).with_name('fixtures') / 'exam_figures.json').read_text(encoding='utf-8'))
SAMPLES.update({kind: trials[0]['params'] for kind, trials in TRIALS.items()})
SAMPLES['system'] = json.loads((Path(__file__).parent / 'fixtures/system_schematics.json').read_text(encoding='utf-8'))[0]['params']
SAMPLES['logic'] = json.loads((Path(__file__).parent / 'fixtures/logic_gates.json').read_text(encoding='utf-8'))[0]['params']
SAMPLES['hazard'] = json.loads((Path(__file__).parent / 'fixtures/hazard_labels.json').read_text(encoding='utf-8'))[0]['params']
SAMPLES['panel'] = {'items': [{'kind': 'papi', 'params': SAMPLES['papi'], 'caption': 'Trop haut', 'caption_en': 'Too high'}]}


def bezier_points(path):
    """Sample every cubic segment of an absolute M/L/C path."""
    here, points = None, []
    for command, values in re.findall(r'([MLC])([^MLCZ]*)', path):
        numbers = [float(n) for n in re.findall(r'-?\d+(?:\.\d+)?', values)]
        pairs = list(zip(numbers[::2], numbers[1::2]))
        if command == 'C':
            for i in range(0, len(pairs), 3):
                (x1, y1), (x2, y2), (x3, y3) = pairs[i:i + 3]
                for step in range(1, 21):
                    u = step / 20
                    points.append(tuple((1 - u) ** 3 * a + 3 * u * (1 - u) ** 2 * b + 3 * u * u * (1 - u) * c + u ** 3 * d
                                        for a, b, c, d in ((here[0], x1, x2, x3), (here[1], y1, y2, y3))))
                here = (x3, y3)
        else:
            points += pairs
            here = pairs[-1]
    return points


def distance(point, line):
    """Shortest distance from a point to a broken line."""
    best = math.inf
    for (x1, y1), (x2, y2) in zip(line, line[1:]):
        length = math.hypot(x2 - x1, y2 - y1) or 1
        u = min(1, max(0, ((point[0] - x1) * (x2 - x1) + (point[1] - y1) * (y2 - y1)) / length ** 2))
        best = min(best, math.dist(point, (x1 + u * (x2 - x1), y1 + u * (y2 - y1))))
    return best


class ExamFigures(unittest.TestCase):
    def test_every_kind_renders_in_both_languages(self):
        self.assertEqual(set(SAMPLES), set(figures.KINDS))
        for kind, params in SAMPLES.items():
            for lang in ('fr', 'en'):
                with self.subTest(kind=kind, lang=lang):
                    root = ET.fromstring(figures.render(kind, params, lang, 'Une <figure> & son texte'))
                    self.assertEqual(root.get('viewBox'), '0 0 1200 720')
                    self.assertEqual(root.get('height'), '720')

    def test_the_foot_of_an_obstacle_stands_at_its_position(self):
        # the student measures from the dot under the symbol, not from the middle of the symbol
        for kind in ('obstacle', 'obstacle_group'):
            svg = figures.render('map', {'width_nm': 40, 'features': [{'t': kind, 'x': 50, 'y': 30, 'label': '1240'}]})
            with self.subTest(kind=kind):
                self.assertRegex(svg, r'<circle cx="0(\.0)?" cy="0(\.0)?" r="3\.5"')

    def test_every_course_plate_is_drawn_and_an_unknown_one_is_refused(self):
        for name in PLATES:
            with self.subTest(plate=name):
                french, english = (figures.render('plate', {'name': name}, lang) for lang in ('fr', 'en'))
                self.assertIn('PLANCHE DE COURS', french)
                self.assertIn('COURSE PLATE', english)
        with self.assertRaises(ValueError):
            figures.render('plate', {'name': 'unknown'}, 'fr')

    def test_languages_differ_only_by_their_words(self):
        french = figures.render('xy', SAMPLES['xy'], 'fr')
        english = figures.render('xy', SAMPLES['xy'], 'en')
        self.assertIn('Température (°C)', french)
        self.assertIn('Temperature (°C)', english)
        self.assertNotIn('Température', english)
        geometry = lambda svg: re.findall(r' d="([^"]+)"', svg)
        self.assertEqual(geometry(french), geometry(english))

    def test_the_title_of_the_vertical_axis_clears_its_numbers(self):
        root = ET.fromstring(figures.render('xy', {**SAMPLES['xy'], 'y': {'label': 'Altitude (ft)', 'min': 0, 'max': 20000, 'step': 2000},
                                                   'curves': [{'pts': [[8, 0], [2, 20000]]}]}))
        texts = [e for e in root.iter() if e.tag.endswith('text') and e.text]
        title = next(e for e in texts if e.text == 'Altitude (ft)')
        number = next(e for e in texts if e.text == '12 000')
        self.assertLess(float(title.get('x')) + float(title.get('font-size')) / 2, float(number.get('x')) - 6 * .5 * float(number.get('font-size')))

    def test_a_sounding_made_of_straight_runs_keeps_its_corners(self):
        # An inversion top is a corner; a rounded spline would draw a temperature nobody measured.
        sounding = [(8, 0), (10, 50), (12, 100), (11.5, 150), (11, 200), (10, 300), (6, 450), (2, 600), (2, 650), (2, 800)]
        xs = [x for x, _ in bezier_points(_smooth([(x * 40, y) for x, y in sounding]))]
        self.assertGreaterEqual(min(xs), 2 * 40 - .1)
        self.assertLessEqual(max(xs), 12 * 40 + .1)

    def test_a_legend_never_loses_its_last_words(self):
        params = {**SAMPLES['xy'], 'curves': [{'label': 'Parcel leaving the ground at 17 °C', 'pts': [[8, 0], [2, 4000]]}]}
        written = ' '.join(ET.fromstring(figures.render('xy', params)).itertext())
        for word in 'Parcel leaving the ground at 17 °C'.split():
            self.assertIn(word, written.split())

    def test_long_marker_labels_stay_inside_their_badge(self):
        pen = Pen()
        pen.marker(0, 0, 'VS1')
        badge = ''.join(pen.parts)
        size = float(re.search(r'font-size="([\d.]+)"', badge).group(1))
        box = re.search(r'<rect [^>]* width="([\d.]+)"', badge)
        self.assertIsNotNone(box, 'a label of several characters needs a badge wider than a circle')
        self.assertGreater(float(box.group(1)), 3 * size * .6)

    def test_chart_letters_stay_off_the_curves(self):
        # A letter drawn on the load-limit line would say that the point is on the limit.
        params = {'x': {'label': 'Vi (kt)', 'min': 0, 'max': 180, 'step': 20}, 'y': {'label': 'n', 'min': -2, 'max': 5, 'step': 1},
                  'curves': [{'label': 'Limite', 'pts': [[97, 3.8], [160, 3.8]]}], 'points': {'E': [130, 4.5], 'F': [130, 3.4]}}
        svg = figures.render('xy', params)
        curve = bezier_points(re.search(r'<path[^>]* d="([^"]+)"[^>]*stroke-width="6"', svg).group(1))
        badges = [tuple(map(float, found)) for found in re.findall(r'<circle cx="([-\d.]+)" cy="([-\d.]+)" r="22', svg)]
        self.assertEqual(len(badges), 2)
        for x, y in badges:
            self.assertGreater(distance((x, y), curve), 22 + 3)

    def test_numbered_curves_carry_their_number(self):
        # "Which curve...?" must not rest on telling two colours apart.
        params = {**SAMPLES['xy'], 'points': {'P': [4, 2000]},
                  'curves': [{'label': '1', 'pts': [[0, 0], [5, 1500], [10, 4000]]}, {'label': 'Courbe 2', 'label_en': 'Curve 2', 'pts': [[0, 4000], [5, 2500], [10, 0]]}]}
        svg = figures.render('xy', params)
        curves = [bezier_points(d) for d in re.findall(r'<path[^>]* d="([^"]+)"[^>]*stroke-width="6"', svg)]
        colours = re.findall(r'<path[^>]*stroke="(#\w+)"[^>]*stroke-width="6"', svg)
        for number, curve, other, colour in ((1, curves[0], curves[1], colours[0]), (2, curves[1], curves[0], colours[1])):
            badge = re.search(rf'<circle cx="([-\d.]+)" cy="([-\d.]+)" r="[\d.]+" fill="{colour}"[^>]*/>\s*<text[^>]*>{number}</text>', svg)
            self.assertIsNotNone(badge, f'curve {number} has no badge')
            spot = float(badge.group(1)), float(badge.group(2))
            self.assertLess(distance(spot, curve), 1, f'badge {number} is off its curve')
            self.assertGreater(distance(spot, other), 40, f'badge {number} is too close to the other curve')

    def test_the_outline_of_an_envelope_is_not_mistaken_for_a_curve(self):
        # On a manoeuvring diagram the negative limit had the colour that the legend gives to the stall curve.
        params = {**SAMPLES['xy'], 'area': [[0, 0], [8, 0], [8, 3000], [0, 3000]]}
        svg = figures.render('xy', params)
        outline = re.search(r'<polygon[^>]*fill="none"[^>]*stroke="(#\w+)"', svg) or re.search(r'<path[^>]*fill="none"[^>]*stroke="(#\w+)"[^>]*stroke-width="5"', svg)
        curve = re.search(r'<path[^>]*stroke="(#\w+)"[^>]*stroke-width="6"', svg)
        self.assertNotEqual(outline.group(1), curve.group(1))

    def test_a_stationary_front_is_not_drawn_as_an_occlusion(self):
        # The chart symbol alternates red and blue; a purple line means an occlusion.
        line = lambda code: set(re.findall(r'stroke="(#\w+)" stroke-width="7"', figures.render('sigwx', {'codes': [code]})))
        self.assertEqual(line('stationary_front'), line('cold_front') | line('warm_front'))
        self.assertFalse(line('stationary_front') & line('occlusion'))

    def test_a_figure_taken_from_a_real_document_names_it_instead_of_claiming_fictitious_data(self):
        real = dict(SAMPLES['xy'], source='CAP 1535', source_en='CAP 1535 chart')
        for lang, name, claim in (('fr', 'D’APRÈS CAP 1535', 'FICTIVES'), ('en', 'AFTER CAP 1535 CHART', 'FICTITIOUS')):
            with self.subTest(lang=lang):
                svg = figures.render('xy', real, lang)
                self.assertTrue(name in svg, f'{name} is not in the banner')
                self.assertFalse(claim in svg, 'the banner still claims fictitious data')
                self.assertTrue(claim in figures.render('xy', SAMPLES['xy'], lang))

    def test_a_standard_signal_is_not_presented_as_fictitious(self):
        for kind in ('sign', 'marking', 'ground_signal', 'papi', 'marshal', 'light_gun', 'sigwx', 'wind_barb', 'logic', 'hazard'):
            with self.subTest(kind=kind):
                self.assertFalse('FICTIVES' in figures.render(kind, SAMPLES[kind]), 'a real signal is called fictitious')
                panel = {'items': [{'kind': kind, 'params': SAMPLES[kind], 'caption': 'Signal'}]}
                self.assertFalse('FICTIVES' in figures.render('panel', panel), 'a panel of real signals is called fictitious')
        mixed = {'items': [{'kind': kind, 'params': SAMPLES[kind]} for kind in ('papi', 'vac')]}
        self.assertTrue('FICTIVES' in figures.render('panel', mixed), 'the invented aerodrome must stay labelled')

    def test_every_airspeed_graduation_stays_visible_beside_the_coloured_arcs(self):
        svg = figures.render('asi', SAMPLES['asi'])
        arcs = [(float(r), float(width)) for r, width in re.findall(r'A([\d.]+) [\d.]+ 0 [01] 1 [^"]*" fill="none" stroke="#[0-9a-f]+" stroke-width="([\d.]+)"', svg)]
        self.assertEqual(3, len(arcs))
        rays = [tuple(map(float, found)) for found in re.findall(r'd="M([-\d.]+) ([-\d.]+)L([-\d.]+) ([-\d.]+)" fill="none" stroke="#f1f5fa"', svg)]
        self.assertGreater(len(rays), 25)
        for x1, y1, x2, y2 in rays:
            outer, inner = math.hypot(x1, y1), math.hypot(x2, y2)
            hidden = sum(max(0, min(outer, r + w / 2) - max(inner, r - w / 2)) for r, w in arcs)
            self.assertGreaterEqual(outer - inner - hidden, 8, f'graduation hidden at {math.degrees(math.atan2(x1, -y1)):.0f} degrees')

    def test_a_panel_drops_the_inner_texts_that_nobody_could_read(self):
        items = [{'kind': 'light_gun', 'params': {'colour': 'green', 'flashing': False, 'to': 'air'}, 'caption': f'Signal {n}'} for n in range(8)]
        small = figures.render('panel', {'items': items, 'cols': 2})
        self.assertEqual([f'Signal {n}' for n in range(8)], re.findall(r'<text[^>]*>(Signal \d)</text>', small))
        self.assertFalse('Feu vert continu' in small, 'an unreadable label is still drawn')
        large = figures.render('panel', {'items': items[:1]})
        self.assertTrue('Feu vert continu' in large, 'a readable label has disappeared')

    def test_a_map_has_one_scale_so_that_angles_can_be_measured(self):
        spots = [(10, 10), (30, 10), (10, 30)]
        svg = figures.render('map', {'width_nm': 30, 'features': [{'t': 'spot_height', 'x': x, 'y': y, 'label': ''} for x, y in spots]})
        origin, east, north = [tuple(map(float, found)) for found in re.findall(r'<circle cx="([-\d.]+)" cy="([-\d.]+)" r="5.0"', svg)]
        self.assertAlmostEqual(math.dist(origin, east), math.dist(origin, north), delta=.5)

    def test_an_ocean_grid_draws_and_names_only_its_steps(self):
        ocean = {'lat': [40, 65], 'lon': [-60, -10], 'step': [5, 10], 'points': {'P': [55, -30]}}
        svg = figures.render('grid', ocean, 'en')
        self.assertEqual(re.findall(r'>(\d+° ?[NSEW]|\d+°\d*)<', svg), ['060°W', '050°W', '040°W', '030°W', '020°W', '010°W', '40°N', '45°N', '50°N', '55°N', '60°N', '65°N'])
        self.assertEqual(svg.count('stroke="#33424f"'), 12)

    def test_a_french_grid_writes_west_as_the_french_aip_does(self):
        svg = figures.render('grid', {'lat': [48, 49], 'lon': [-3, -2], 'points': {'A': [48.5, -2.5]}})
        self.assertIn('003°00′W', svg)

    def test_an_isobar_never_crosses_the_pressure_of_a_centre(self):
        params = {'centres': [{'t': 'A', 'x': 85, 'y': 80, 'hpa': 1027}, {'t': 'D', 'x': 15, 'y': 20, 'hpa': 994}], 'step': 5}
        svg = figures.render('isobars', params)
        x, y = map(float, re.search(r'<text x="([-\d.]+)" y="([-\d.]+)"[^>]*>1027<', svg).groups())
        after = svg[svg.rindex('stroke="#5d6f80"'):]
        masks = [tuple(map(float, m)) for m in re.findall(r'<rect x="([-\d.]+)" y="([-\d.]+)" width="([\d.]+)" height="([\d.]+)"', after)]
        self.assertTrue(any(a < x - 24 and x + 24 < a + w and b < y < b + h for a, b, w, h in masks),
                        'the number needs a plain background above the isobars')

    def test_no_hand_hides_a_figure_of_a_dial(self):
        """Figures are drawn above the hands, with a dark edge between the two."""
        for kind, params, value in (('altimeter', {'ft': 7800, 'hpa': 1012}, 8), ('asi', dict(SAMPLES['asi'], value=100), 100), ('vsi', {'fpm': 1000}, 10)):
            with self.subTest(kind=kind):
                svg = figures.render(kind, params)
                last_hand = max(found.start() for found in re.finditer(r'<g transform="rotate[(]', svg))
                figure = re.search(rf'<text [^>]*paint-order="stroke"[^>]*>{value}</text>', svg)
                self.assertTrue(figure and figure.start() > last_hand)

    def test_a_pressure_centre_sits_on_the_extreme_of_its_field(self):
        """Otherwise a low marked 1001 hPa stands beside a closed 1000 hPa isobar."""
        centres = [{'t': kind, 'px': x, 'py': y, 'hpa': hpa} for kind, x, y, hpa in (('D', -390, -190, 1001), ('A', 390, -190, 1027), ('A', -390, 180, 1032), ('D', 390, 180, 994))]
        field = pressure_field(centres)
        for centre in centres:
            x, y, sign = centre['px'], centre['py'], 1 if centre['t'] == 'A' else -1
            with self.subTest(centre=centre['hpa']):
                self.assertAlmostEqual(field(x, y), centre['hpa'], delta=.2)
                around = [sign * field(x + 40 * math.cos(a), y + 40 * math.sin(a)) for a in (k * math.pi / 8 for k in range(16))]
                self.assertLess(max(around), sign * field(x, y))

    def test_the_circuit_of_an_aerodrome_chart_never_crosses_its_labels(self):
        for qfu, active, side in (('18/36', '36', 'W'), ('06/24', '06', 'NW'), ('09/27', '27', 'S')):
            chart = dict(SAMPLES['vac'], runways=[{'qfu': qfu, 'length_m': 900, 'width_m': 30, 'surface': 'revêtue'}], circuit={'rwy': active, 'side': side, 'height_ft': 1000})
            svg = figures.render('vac', chart)
            legs = [tuple(map(float, leg)) for leg in re.findall(r'd="M([-\d.]+) ([-\d.]+)L([-\d.]+) ([-\d.]+)" fill="none" stroke="#1f5fbf"', svg)]
            self.assertGreaterEqual(len(legs), 5)
            for value in (*qfu.split('/'), '1000 ft ASFC'):
                x, y, size, turn = re.search(rf'<text x="([-\d.]+)" y="([-\d.]+)"[^>]*font-size="([\d.]+)"[^>]*?(?:rotate\(([-\d.]+)[^>]*)?>{value}</text>', svg).groups()
                x, y, size, turn = float(x), float(y), float(size), math.radians(float(turn or 0))
                centre, half_w, half_h = (x, y - size * .35), len(value) * size * .29, size * .42
                for x1, y1, x2, y2 in legs:
                    for k in range(101):
                        dx, dy = x1 + (x2 - x1) * k / 100 - centre[0], y1 + (y2 - y1) * k / 100 - centre[1]
                        across, down = dx * math.cos(turn) + dy * math.sin(turn), dy * math.cos(turn) - dx * math.sin(turn)
                        self.assertFalse(abs(across) < half_w and abs(down) < half_h, f'{qfu}: the circuit crosses {value}')

    def test_the_runway_numbers_of_an_aerodrome_chart_stand_upright(self):
        """Turned with the runway, 09 reads 60 and 18 reads 81."""
        for qfu, side in (('18/36', 'W'), ('09/27', 'S')):
            chart = dict(SAMPLES['vac'], runways=[{'qfu': qfu, 'length_m': 900, 'width_m': 30, 'surface': 'revêtue'}], circuit={'rwy': qfu[:2], 'side': side, 'height_ft': 1000})
            numbers = re.findall(rf'<text ([^>]*)>(?:{qfu[:2]}|{qfu[3:]})</text>', figures.render('vac', chart))
            self.assertEqual(len(numbers), 2)
            self.assertFalse([number for number in numbers if 'transform' in number])

    def test_a_pattern_b_holding_point_is_never_drawn_against_the_runway(self):
        """A pattern A always stands between it and the runway (CS-ADR-DSN.L.575)."""
        self.assertIn('>PISTE<', figures.render('marking', {'code': 'holding_a'}))
        self.assertNotIn('>PISTE<', figures.render('marking', {'code': 'holding_b'}))

    def test_a_permanently_displaced_threshold_has_arrows_on_the_centre_line_only(self):
        """Arrowheads beside the threshold bar belong to a temporary displacement (Annex 14, figure 5-4)."""
        svg = figures.render('marking', {'code': 'displaced_threshold'})
        heads = re.findall(r'<path d="M([^"]*)Z" fill="#f5f5f2"', svg)
        heights = [sum(float(point.split()[1]) for point in head.split('L')) / head.count(' ') for head in heads]
        self.assertTrue(heads)
        self.assertLess(max(map(abs, heights)), 1)

    def test_the_black_bars_of_a_dumbbell_cross_the_whole_discs(self):
        svg = figures.render('ground_signal', {'code': 'white_dumbbell_black_bars'})
        radius = min(float(r) for r in re.findall(r'<circle [^>]*r="([\d.]+)"', svg))
        bars = [float(height) for height in re.findall(r'<rect [^>]*width="30(?:\.0)?" height="([\d.]+)"', svg)]
        self.assertEqual(len(bars), 2)
        self.assertGreater(min(bars), 1.9 * radius)

    def test_the_left_arm_hangs_when_the_marshaller_asks_to_cut_the_engine(self):
        """SERA appendix 1, signal 10: only the right arm moves, from the left to the right shoulder."""
        svg = figures.render('marshal', {'code': 'cut_engine'})
        arms = re.findall(r'<path d="M50 -98L[-\d.]+ [-\d.]+L[-\d.]+ ([-\d.]+)" [^>]*stroke="#c3ccd6"', svg)
        self.assertEqual(len(arms), 1)
        self.assertGreater(float(arms[0]), 0)

    def test_the_words_of_a_shallow_airspace_do_not_overlap(self):
        zone = {'name': 'R 199', 'from': 36, 'to': 64, 'floor': 0, 'top': 2000, 'floor_label': 'SFC', 'top_label': '2000 ft'}
        svg = figures.render('airspace', {'max_ft': 9000, 'terrain_ft': 600, 'zones': [zone]})
        rows = sorted((float(y), float(size)) for y, size in re.findall(r'<text x="[-\d.]+" y="([-\d.]+)"[^>]*font-size="([\d.]+)"[^>]*text-anchor="middle"[^>]*>[^<]*(?:R 199|SFC|2000 ft)', svg))
        self.assertTrue(rows)
        for (upper, above), (lower, below) in zip(rows, rows[1:]):
            self.assertGreaterEqual(lower - upper, (above + below) / 2)

    def test_a_civil_aerodrome_carries_the_four_ticks_of_the_french_chart(self):
        svg = figures.render('map', {'width_nm': 30, 'features': [{'t': 'aerodrome_grass', 'x': 50, 'y': 30, 'label': ''}]})
        x, y, radius = map(float, re.search(r'<circle cx="([-\d.]+)" cy="([-\d.]+)" r="([\d.]+)" fill="#ffffff"', svg).groups())
        ends = [tuple(map(float, tick)) for tick in re.findall(r'd="M([-\d.]+) ([-\d.]+)L([-\d.]+) ([-\d.]+)" fill="none" stroke="#1f5fbf"', svg)]
        outside = {(round((x2 - x) / math.dist((x, y), (x2, y2))), round((y2 - y) / math.dist((x, y), (x2, y2)))) for x1, y1, x2, y2 in ends if math.dist((x, y), (x2, y2)) > radius + 5}
        self.assertEqual({(0, -1), (1, 0), (0, 1), (-1, 0)}, outside)

    def test_the_pitch_scale_leaves_the_bank_scale_and_the_aeroplane_readable(self):
        for pitch, bank in ((0, -20), (5, -20), (-10, 30), (10, -20), (5, 0)):
            with self.subTest(pitch=pitch, bank=bank):
                svg = figures.render('attitude', {'pitch': pitch, 'bank': bank})
                turn, shift = map(float, re.search(r'rotate\((-?[\d.]+)\) translate\(0 (-?[\d.]+)\)', svg).groups())
                place = lambda x, y: (x * math.cos(math.radians(turn)) - (y + shift) * math.sin(math.radians(turn)),
                                      x * math.sin(math.radians(turn)) + (y + shift) * math.cos(math.radians(turn)))
                numbers = [place(float(x), float(y) - float(size) * .35) for x, y, size in
                           re.findall(r'<text x="([-\d.]+)" y="([-\d.]+)"[^>]*font-size="([\d.]+)"[^>]*>[123]0</text>', svg)]
                self.assertGreaterEqual(len(numbers), 4)
                for x, y in numbers:
                    self.assertLess(math.hypot(x, y), 185, 'a pitch number reaches the bank marks')
                    self.assertFalse(abs(y) < 20 and 45 < abs(x) < 165, 'a pitch number is hidden by the aeroplane')
                rungs = [place(float(side) * float(half), float(y)) for half, y in re.findall(r'd="M-(62|32)\.0 ([-\d.]+)L', svg) for side in (-1, 1)]
                self.assertGreaterEqual(len(rungs), 12)
                self.assertLess(max(math.hypot(x, y) for x, y in rungs), 172, 'a rung reaches the bank pointer')

    def test_a_legend_keeps_a_number_with_its_unit(self):
        curve = {'label': 'Particule partie du sol à 17 °C', 'label_en': 'Parcel leaving the ground at 17 °C', 'pts': [[8, 0], [2, 4000]]}
        for lang in ('fr', 'en'):
            rows = re.findall(r'text-anchor="start">([^<]+)</text>', figures.render('xy', dict(SAMPLES['xy'], curves=[curve]), lang))
            self.assertTrue(any('17 °C' in row for row in rows), rows)


if __name__ == '__main__':
    unittest.main()
