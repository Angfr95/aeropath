"""What a system schematic must tell: who is linked to whom, joined or not, and the state of each part."""
import copy, json, math, re, subprocess, sys, unittest
from unittest import mock
import xml.etree.ElementTree as ET
from pathlib import Path
sys.dont_write_bytecode = True
DRAWING = Path(__file__).resolve().parents[1] / 'illustrations'
FIXTURE = Path(__file__).resolve().parent / 'fixtures' / 'system_schematics.json'
sys.path.insert(0, str(DRAWING))
import figures
from figures import systems as S

FIGS = {f['id']: f['params'] for f in json.loads(FIXTURE.read_text(encoding='utf-8'))}
TWO = {'parts': [{'id': 'T', 'type': 'tank', 'at': [0, 0], 'name': 'Réservoir'}, {'id': 'V', 'type': 'valve', 'state': 'open', 'at': [1, 0]}, {'id': 'U', 'type': 'user', 'at': [2, 0], 'name': 'Moteur'}],
       'links': [{'kind': 'fuel', 'path': ['T', 'V', 'U']}]}

def plan(p):
    parts, links = S._read(p); S._orient(parts, links)
    for size in S.SIZES:
        try: return parts, links, S._plan(parts, links, size, 74)
        except S._NoRoom: pass
    raise AssertionError('no plan')

def colliding(svg):
    """Pairs of texts drawn over each other; the width of a word is estimated, a little short."""
    boxes = []
    for e in ET.fromstring(svg).iter('{http://www.w3.org/2000/svg}text'):
        x, y, size = (float(e.get(k)) for k in ('x', 'y', 'font-size')); w = len(e.text) * size * .48
        left = x - {'middle': w / 2, 'end': w}.get(e.get('text-anchor'), 0); boxes.append((e.text, left, left + w, y - size * .72, y + size * .1))
    boxes = boxes[1:]   # the title of the appendix lies outside the drawing and its scale
    return [(a[0], b[0]) for i, a in enumerate(boxes) for b in boxes[i + 1:] if min(a[2], b[2]) - max(a[1], b[1]) > 2 and min(a[4], b[4]) - max(a[3], b[3]) > 2]

def changed(part=None, link=None, **more):
    p = copy.deepcopy(TWO); p['parts'][1].update(part or {}); p['links'][0].update(link or {}); return p

class Truth(unittest.TestCase):
    def test_every_link_is_drawn_and_nets_touch_only_at_straight_crossings(self):
        for name, p in FIGS.items():
            with self.subTest(name):
                parts, links, (board, nets, ways, crossed, _) = plan(p)
                self.assertEqual(sum(len(n.links) for n in nets), len(links))
                for net in nets:
                    for a, b, _ in net.links: self.assertIn(('end', *b), net.reach(('end', *a)))
                    drawn = {k[1:] for k in net.near if not isinstance(k[0], int)}
                    self.assertEqual(drawn, {e for l in net.links for e in l[:2]})
                    self.assertEqual(sum(map(len, net.near.values())) // 2, len(net.near) - 1, 'a net is a tree')
                    for q in net.near: self.assertNotIn(q, board.closed)
                for i, a in enumerate(nets):
                    for b in nets[i + 1:]:
                        both = [q for q in a.near if q in b.near]
                        self.assertTrue(all(S._taken([a])[q] + S._taken([b])[q] in ('hv', 'vh') for q in both), (name, both))
                        if both: self.assertTrue(crossed)

    def test_same_drawing_in_both_languages_and_no_text_over_another(self):
        lines = lambda svg: re.findall(r'<path [^>]*stroke="(?:#ff9152|#7db2ff|#5fd38a|#ffcd70|#58dfed|#bbabff)"[^>]*>', svg)
        for name, p in FIGS.items():
            fr, en = (figures.render('system', p, l) for l in ('fr', 'en'))
            self.assertEqual(colliding(fr) + colliding(en), [], name)
            with mock.patch.object(S, '_draw_legend'): fr, en = (figures.render('system', p, l) for l in ('fr', 'en'))
            self.assertEqual(lines(fr), lines(en), name)

    def test_same_data_same_drawing_from_one_run_to_the_next(self):
        code = f"import sys,json;sys.dont_write_bytecode=True;sys.path.insert(0,r'{DRAWING}');import figures,hashlib;p=json.load(open(r'{FIXTURE}',encoding='utf8'))[4]['params'];print(hashlib.md5(figures.render('system',p).encode()).hexdigest())"
        self.assertEqual(len({subprocess.run([sys.executable, '-c', code], capture_output=True, text=True, check=True).stdout for _ in range(3)}), 1)

    def test_arrow_follows_the_path(self):
        def tip(path):
            p = changed(link={'path': path}); d = next(x for x in re.findall(r'<path d="M([^"]*)Z" fill="#ffcd70"', figures.render('system', p)))
            xs = [float(q.split()[0]) for q in d.split('L')]; return xs[0] - xs[1]
        self.assertGreater(tip(['T', 'V', 'U']), 0); self.assertLess(tip(['U', 'V', 'T']), 0)

    def test_valve_bar_lies_along_the_flow_when_open(self):
        def bar(state):
            d = re.search(r'<path d="M([^"]*)" fill="none" stroke="#f1f5fa" stroke-width="9"', figures.render('system', changed({'state': state})))[1]
            (a, b), (c, e) = (map(float, q.split()) for q in d.split('L')); return abs(a - c) > abs(b - e)
        self.assertTrue(bar('open')); self.assertFalse(bar('closed'))

    def test_pressure_reaches_the_chamber_that_the_state_says(self):
        for state, sign in (('extend', -1), ('retract', 1)):
            p = copy.deepcopy(FIGS['train'])
            for part in p['parts']:
                if part['id'] in 'SA': part['state'] = state
            parts, _, (board, nets, *_) = plan(p)
            spot = next(n.ends['end', 'A', e[2]] for n in nets if n.kind == 'pressure' for e in n.ends if e[1] == 'A')
            self.assertGreater(sign * ((spot[0] - parts['A'].x) * parts['A'].way[0] + (spot[1] - parts['A'].y) * parts['A'].way[1]), 0)

    def test_two_circuits_that_feed_one_user_or_a_ptu_stay_apart(self):
        _, _, (_, nets, *_) = plan(FIGS['hydraulique'])
        for name in ('AI', 'PTU'): self.assertEqual(sum(any(name == e[1] for e in n.ends) for n in nets), 2)

    def test_numbers_in_english(self):
        self.assertEqual(S._in_english('1 013,25 hPa'), '1,013.25 hPa'); self.assertEqual(S._in_english('BUS 2 28 V'), 'BUS 2 28 V')

class Legend(unittest.TestCase):
    def marks(self, p, lang='fr'):
        """Valves of the legend as (state, way of the pipe), read from the drawing alone."""
        drawn = []; real = S._draw_legend
        def spy(pen, *rest):
            start = len(pen.parts); real(pen, *rest); drawn.extend(pen.parts[start:])
        with mock.patch.object(S, '_draw_legend', spy): figures.render('system', p, lang)
        texts = [(float(m[1]), float(m[2]), m[3]) for m in re.finditer(r'<text x="([-\d.]+)" y="([-\d.]+)"[^>]*>([^<]*)<', ''.join(drawn))]
        strokes = [(tuple(map(float, re.findall(r'-?[\d.]+', m[1]))), m[2], float(m[3])) for m in re.finditer(r'<path d="(M[-\d. ]+L[-\d. ]+)"[^>]*stroke="([^"]+)" stroke-width="([\d.]+)"', ''.join(drawn))]
        way = lambda q: 'h' if abs(q[0] - q[2]) > abs(q[1] - q[3]) else 'v'
        found = set()
        for m in re.finditer(r'<circle cx="([-\d.]+)" cy="([-\d.]+)" r="([\d.]+)" fill="#1b3350"', ''.join(drawn)):
            x, y, r = map(float, m.groups())
            at = [(q, c) for q, c, _ in strokes if abs((q[0] + q[2]) / 2 - x) < 1 and abs((q[1] + q[3]) / 2 - y) < 1]
            pipe, bar = next(q for q, c in at if c != S.INK), next(q for q, c in at if c == S.INK)
            self.assertGreater(math.dist(pipe[:2], pipe[2:]) / 2 - r, 5, 'the pipe shows on both sides of the valve')
            text = min((t for t in texts if t[0] > x and abs(t[1] - y) < 12), key=lambda t: t[0])[2]
            found.add((text, way(pipe), way(bar)))
        return found, [t[2] for t in texts]

    def upright(self, state='open'):
        p = changed({'state': state})
        for i, part in enumerate(p['parts']): part['at'] = [0, i]
        return p

    def test_the_legend_shows_a_valve_on_a_pipe_of_the_same_direction_as_in_the_figure(self):
        self.assertEqual(self.marks(TWO)[0], {('Ouverte', 'h', 'h'), ('Fermée', 'h', 'v')})
        self.assertEqual(self.marks(self.upright())[0], {('Ouverte', 'v', 'v'), ('Fermée', 'v', 'h')})
        self.assertEqual(self.marks(FIGS['carburant'], 'en')[0], {('Open', 'h', 'h'), ('Closed', 'h', 'v'), ('Open', 'v', 'v'), ('Closed', 'v', 'h')})

    def test_neutral_selector_in_the_legend_only_when_used(self):
        self.assertIn('Sélecteur au neutre', self.marks(FIGS['trappe'])[1]); self.assertIn('Selector in neutral', self.marks(FIGS['trappe'], 'en')[1])
        self.assertNotIn('Sélecteur au neutre', self.marks(FIGS['train'])[1])

    def test_the_legend_stays_inside_the_drawing(self):
        for name, p in FIGS.items():
            for lang in ('fr', 'en'):
                svg = figures.render('system', p, lang); scale = float(re.search(r'translate\(600 380\) scale\(([\d.]+)\)', svg)[1])
                for x, y, size, text in re.findall(r'<text x="([-\d.]+)" y="([-\d.]+)"[^>]*font-size="([\d.]+)"[^>]*text-anchor="start"[^>]*>([^<]*)<', svg):
                    self.assertLess(600 + scale * (float(x) + len(text) * float(size) * .5), 1185, (name, text))

class Hydraulics(unittest.TestCase):
    def test_command_of_a_selector_is_apart_from_its_pressure(self):
        parts, _, (_, nets, *_) = plan(FIGS['trappe'])
        net = next(n for n in nets if any(e[:2] == ('end', 'L') for e in n.ends)); self.assertEqual((net.kind, len(net.links)), ('mechanical', 1))
        x, y = next(spot for e, spot in net.ends.items() if e[1] == 'S'); s = parts['S']
        self.assertGreater(abs((x - s.x) * s.way[1] - (y - s.y) * s.way[0]), s.pair, 'on a side without fluid')

    def test_rod_of_an_actuator_moves_the_load_in_front_of_it(self):
        for at, way in (([4.5, 0.5], S.RIGHT), ([1.5, 0.5], S.LEFT)):
            p = copy.deepcopy(FIGS['trappe']); next(x for x in p['parts'] if x['id'] == 'D')['at'] = at
            parts, _, (_, nets, *_) = plan(p); a = parts['A']; self.assertEqual(a.way, way)
            x, y = next(spot for n in nets if n.kind == 'mechanical' for e, spot in n.ends.items() if e[1] == 'A')
            self.assertEqual((round((x - a.x) * way[0] - a.pair, 3) > 30, round(y - a.y, 3)), (True, 0))
            head = next(spot for n in nets if n.kind == 'pressure' for e, spot in n.ends.items() if e[1] == 'A'); self.assertLess((head[0] - a.x) * way[0], 0)

    def test_the_two_sources_of_a_shuttle_valve_never_meet_and_its_ball_shuts_the_other(self):
        for state, shut in (('first', 'E'), ('second', 'N')):
            p = copy.deepcopy(FIGS['moteur']); next(x for x in p['parts'] if x['id'] == 'W')['state'] = state
            parts, _, (_, nets, *_) = plan(p); w = parts['W']
            ends = {other: (n, spot) for n in nets for e, spot in n.ends.items() if e[1] == 'W' for other in 'NEM' + 'R' if any(l[0][0] == other and l[1][0] == 'W' or l[0][0] == 'W' and l[1][0] == other for l in n.links)}
            self.assertEqual(len({id(n) for n, _ in ends.values()}), 3)
            svg = figures.render('system', p)
            ball = [tuple(map(float, m)) for m in re.findall(r'<circle cx="([-\d.]+)" cy="([-\d.]+)" r="9.0" fill="#f1f5fa"', svg)]
            ball = next(q for q in ball if math.dist(q, (w.x, w.y)) < 30)
            self.assertLess(math.dist(ball, ends[shut][1]), math.dist(ball, ends['NE'.replace(shut, '')][1]))

    def test_hydraulic_motor_receives_pressure_and_turns_a_load(self):
        parts, _, (_, nets, *_) = plan(FIGS['moteur'])
        self.assertEqual(sorted(n.kind for n in nets for e in n.ends if e[1] == 'M'), ['mechanical', 'pressure', 'return'])

    def test_shuttle_valve_needs_two_sources(self):
        p = copy.deepcopy(FIGS['moteur']); p['links'] = [l for l in p['links'] if l['path'] != ['N', 'W']]
        with self.assertRaisesRegex(ValueError, 'two lines'): figures.render('system', p)

    def test_new_parts_look_different_from_their_neighbours(self):
        def shape(kind, state=None):
            p = changed({'type': kind, 'state': state}); real = S._symbol; out = []
            def spy(pen, part, *rest):
                start = len(pen.parts); real(pen, part, *rest); out.extend(pen.parts[start:] if part.id == 'V' else [])
            with mock.patch.object(S, '_symbol', spy): figures.render('system', p)
            return ''.join(out)
        drawn = [shape(k) for k in ('hydraulic_motor', 'pump', 'engine_pump', 'restrictor', 'filter', 'check_valve', 'sensor', 'gauge')]
        self.assertTrue(all(drawn)); self.assertEqual(len(set(drawn)), len(drawn))

class Refusals(unittest.TestCase):
    def test_slips_of_an_author(self):
        two = lambda **k: {**copy.deepcopy(TWO), **k}
        cases = {'must be one of': [changed({'type': 'valvee'}), changed({'state': 'ouverte'}), changed({'dir': 'north'}), changed(link={'kind': 'oil'})],
                 'say the state': [changed({'state': None})], 'unknown key': [changed({'etat': 'x'}), changed(link={'from': 'T'})],
                 'not a part': [changed(link={'path': ['T', 'Z']})], 'at least two': [changed(link={'path': ['T']}), changed(link={'path': ['T', 'T']})],
                 'nothing is linked': [changed(link={'path': ['T', 'U']})], 'needs a name': [changed({'type': 'box', 'state': None})],
                 'its own id': [changed({'id': 'T'})], 'stands at': [changed({'at': [1.3, 0]}), changed({'at': None})],
                 'too close': [changed({'at': [2, 0]})], 'stay readable': [changed({'at': [12, 0]})], 'only a box': [changed({'end': [2, 0]})],
                 'has no state': [changed({'type': 'filter'})], 'too long': [changed({'type': 'user', 'state': None, 'name': 'Anticonstitutionnellement ' * 4})]}
        for words, ps in cases.items():
            for p in ps:
                with self.subTest(words), self.assertRaisesRegex(ValueError, words): figures.render('system', p)

    def test_mixed_kinds_at_one_entry_and_contradiction(self):
        p = changed(); p['links'].append({'kind': 'return', 'path': ['U', 'V']})
        with self.assertRaisesRegex(ValueError, 'same entry'): figures.render('system', p)
        p = copy.deepcopy(FIGS['train']); next(x for x in p['parts'] if x['id'] == 'S')['state'] = 'extend'
        with self.assertRaisesRegex(ValueError, 'is set to'): figures.render('system', p)

if __name__ == '__main__': unittest.main()
