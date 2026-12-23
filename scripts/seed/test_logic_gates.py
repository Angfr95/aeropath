"""What a figure of logic gates must tell, and the one thing that it must never tell: the state of the output."""
import copy, itertools, json, math, re, subprocess, sys, unittest
import xml.etree.ElementTree as ET
from pathlib import Path
sys.dont_write_bytecode = True
DRAWING = Path(__file__).resolve().parents[1] / 'illustrations'
FIXTURE = Path(__file__).resolve().parent / 'fixtures' / 'logic_gates.json'
sys.path.insert(0, str(DRAWING))
import figures
from figures import logic as L, systems as S

FIGS = {f['id']: f['params'] for f in json.loads(FIXTURE.read_text(encoding='utf-8'))}
CIRCUITS = {name: p for name, p in FIGS.items() if 'output' in p}
KINDS = ('and', 'or', 'not', 'nand', 'nor')
PHONE = 360 / 1200

def texts(svg):
    """(text, x, y, size, anchor) of the drawing, without the title of the appendix."""
    found = [(e.text, float(e.get('x')), float(e.get('y')), float(e.get('font-size')), e.get('text-anchor')) for e in ET.fromstring(svg).iter('{http://www.w3.org/2000/svg}text')]
    return found[1:]

def zoom(svg):
    return float(re.search(r'translate\(600 380\) scale\(([\d.]+)\)', svg)[1])

def outline(kind):
    """What the figure of one gate alone draws: its closed outline as (letters, numbers), and its circles."""
    svg = figures.render('logic', {'gates': [{'type': kind}]})
    body = [re.findall(r'([A-Z])([^A-Z]*)', d) for d in re.findall(r'<path d="([^"]*Z)"', svg)]
    circles = [tuple(map(float, c)) for c in re.findall(r'<circle cx="([-\d.]+)" cy="([-\d.]+)" r="([\d.]+)"', svg)]
    return svg, [[(c, [float(n) for n in re.findall(r'-?[\d.]+', rest)]) for c, rest in d] for d in body], circles

def back_bend(body):
    """How far the side of the inputs is hollowed towards the output: the middle of the curve against its two ends."""
    (_, start), (*_, (_, last), _) = body[0], body
    if len(last) == 4:
        return (start[0] + 2 * last[0] + last[2]) / 4 - start[0]
    return 0

class Symbols(unittest.TestCase):
    def test_a_round_at_the_output_marks_the_inverting_gates_and_only_them(self):
        for kind in KINDS:
            with self.subTest(kind):
                svg, (body,), circles = outline(kind)
                self.assertEqual(len(circles), kind in ('not', 'nand', 'nor'))
                right = max(numbers[-2] for _, numbers in body if numbers)
                for x, y, r in circles:
                    self.assertGreater(x, right); self.assertLess(abs(y - body[0][1][1] - 0), 200)

    def test_the_side_of_the_inputs_is_hollow_for_or_and_nor_flat_for_and_and_nand(self):
        for kind, hollow in (('and', False), ('nand', False), ('or', True), ('nor', True)):
            bend = back_bend(outline(kind)[1][0]); self.assertEqual(bend > 0, hollow, kind); self.assertEqual(bend == 0, not hollow, kind)

    def test_what_separates_the_gates_stays_sharp_on_a_phone(self):
        for name, p in FIGS.items():
            svg = figures.render('logic', p); k = zoom(svg) * PHONE
            for r, width in re.findall(r'<circle [^>]*r="([\d.]+)" fill="' + L.PLOT + r'"[^>]*stroke-width="([\d.]+)"', svg):
                self.assertGreater((2 * float(r) - float(width)) * k, 4.5, (name, 'hole of the round, in pixels'))
                self.assertGreater(float(width) * k, 1.2, (name, 'line of the round'))
            for text, _, _, size, _ in texts(svg): self.assertGreater(size * k, 6.5, (name, text))
        for kind in ('or', 'nor'): self.assertGreater(back_bend(outline(kind)[1][0]) * zoom(figures.render('logic', FIGS['longue'])) * PHONE, 3)

    def test_isolated_gates_carry_their_letter_and_never_their_function(self):
        for name in ('symboles', 'cinq_symboles'):
            for lang in ('fr', 'en'): self.assertEqual([t[0] for t in texts(figures.render('logic', FIGS[name], lang))], [g['name'] for g in FIGS[name]['gates']])
        self.assertEqual(texts(figures.render('logic', FIGS['seule'])), [])

class Circuit(unittest.TestCase):
    def test_the_drawing_is_the_same_whatever_the_states_but_for_the_digits_of_the_inputs(self):
        """So nothing in the figure can give away the state of the output, or of a line."""
        for name, p in CIRCUITS.items():
            seen = set()
            for states in itertools.product((0, 1), repeat=len(p['inputs'])):
                q = copy.deepcopy(p)
                for item, state in zip(q['inputs'], states): item['state'] = state
                svg = figures.render('logic', q); digits = [t[0] for t in texts(svg) if t[0] in '01']
                self.assertEqual(digits, [str(s) for s in states]); seen.add(re.sub(r'>[01]</text>', '>?</text>', svg))
            self.assertEqual(len(seen), 1, name)

    def test_only_the_words_of_the_author_are_written(self):
        for name, p in CIRCUITS.items():
            for lang, key in (('fr', 'name'), ('en', 'name_en')):
                said = ' '.join(str(item.get(key) or item.get('name') or '') + ' ' + str(item.get('state', '')) for item in (*p['inputs'], *p['gates'], p['output'])).split()
                legend = ('Raccord', 'Sans raccord', 'Joined', 'Not joined')
                self.assertEqual(sorted(w for t in texts(figures.render('logic', p, lang)) if t[0] not in legend for w in t[0].split()), sorted(said), name)

    def test_every_gate_receives_its_own_sources_and_nets_touch_only_at_straight_crossings(self):
        for name, p in CIRCUITS.items():
            with self.subTest(name):
                board, nets, *_ = L._plan(p); wanted = {(s, g['id']) for g in p['gates'] for s in g['in']}
                used = {s for s, _ in wanted}; last = next(g['id'] for g in p['gates'] if g['id'] not in used)
                got = set()
                for net in nets:
                    ends = [e for e in net.near if e[0] == 'end']; source = [e[1] for e in ends if e[2] == 'out']; self.assertEqual(len(source), 1)
                    got |= {(source[0], e[1]) for e in ends if e[2] != 'out'}
                    self.assertEqual(set(net.reach(ends[0])), set(net.near)); self.assertEqual(sum(map(len, net.near.values())) // 2, len(net.near) - 1)
                    for point in net.near: self.assertNotIn(point, board.closed)
                self.assertEqual({g for g in got if g[0] != last}, wanted); self.assertEqual(sum(s == last for s, _ in got), 1)
                for a, b in itertools.combinations(nets, 2):
                    for q in (q for q in a.near if q in b.near): self.assertIn(S._taken([a])[q] + S._taken([b])[q], ('hv', 'vh'))

    def test_read_from_left_to_right(self):
        for name, p in CIRCUITS.items():
            parts = L._plan(p)[0].parts
            for g in p['gates']:
                for s in g['in']: self.assertLess(parts[s].box[2], parts[g['id']].box[0], name)

    def test_a_shared_input_has_a_dot_and_a_crossing_a_bridge(self):
        svg = figures.render('logic', FIGS['croisement']); words = [t[0] for t in texts(svg)]
        self.assertIn('Raccord', words); self.assertIn('Sans raccord', words)
        dots = lambda svg: len(re.findall(r'<circle [^>]*r="10.0" fill="#f1f5fa"', svg)); self.assertEqual(dots(svg), 2)
        self.assertEqual(dots(figures.render('logic', FIGS['alarme'])), 0); self.assertNotIn('Raccord', [t[0] for t in texts(figures.render('logic', FIGS['alarme']))])

    def test_a_bridge_stays_above_the_other_line_whatever_the_order_of_the_inputs(self):
        p = FIGS['croisement']
        for inputs in (p['inputs'], p['inputs'][::-1]):
            q = {**p, 'inputs': inputs}; board, nets, crossings = L._plan(q); self.assertTrue(crossings)
            arcs = ['A' in d for d in re.findall(r'<path d="([^"]*)"[^>]*stroke="#bbabff"', figures.render('logic', q))]
            self.assertEqual(sum(arcs), len(crossings)); self.assertEqual(arcs, sorted(arcs), 'no line is drawn after a bridge')

    def test_same_lines_in_both_languages_and_texts_apart_and_inside(self):
        paths = lambda svg: re.findall(r'<path [^>]*stroke="#bbabff"[^>]*>', svg)
        for name, p in FIGS.items():
            fr, en = (figures.render('logic', p, lang) for lang in ('fr', 'en')); self.assertEqual(paths(fr), paths(en), name)
            for svg in (fr, en):
                k = zoom(svg); boxes = []
                for text, x, y, size, anchor in texts(svg):
                    w = len(text) * size * .5; left = x - {'middle': w / 2, 'end': w}.get(anchor, 0); boxes.append((left, left + w, y - size * .72, y + size * .1))
                    self.assertTrue(8 < 600 + k * left and 600 + k * (left + w) < 1192 and 380 + k * y < 716, (name, text))
                for a, b in itertools.combinations(boxes, 2): self.assertFalse(min(a[1], b[1]) - max(a[0], b[0]) > 2 and min(a[3], b[3]) - max(a[2], b[2]) > 2, name)

    def test_same_data_same_drawing_from_one_run_to_the_next(self):
        code = f"import sys,json;sys.dont_write_bytecode=True;sys.path.insert(0,r'{DRAWING}');import figures,hashlib;p=json.load(open(r'{FIXTURE}',encoding='utf8'))[2]['params'];print(hashlib.md5(figures.render('logic',p).encode()).hexdigest())"
        self.assertEqual(len({subprocess.run([sys.executable, '-c', code], capture_output=True, text=True, check=True).stdout for _ in range(3)}), 1)

class Refusals(unittest.TestCase):
    def test_slips_of_an_author(self):
        def circuit(**change):
            p = copy.deepcopy(FIGS['alarme'])
            for path, value in change.items():
                part, _, key = path.partition('__'); target = p['output'] if part == 'output' else p['inputs'][0] if part == 'input' else p['gates'][int(part[1:])]
                target[key] = value
            return p
        more = lambda **k: {**copy.deepcopy(FIGS['alarme']), **k}
        gate = lambda i, kind, *sources: {'id': i, 'type': kind, 'in': list(sources)}
        without = lambda key: {k: v for k, v in FIGS['alarme'].items() if k != key}
        cases = {
            'state of the output': [circuit(output__state=1), circuit(output__state=None)], 'state of a gate': [circuit(g0__state=0)],
            'unknown key': [circuit(input__etat=1), circuit(output__value=1), circuit(g1__inputs=['M']), more(note='x')],
            'must be 0 or 1': [circuit(input__state='1'), circuit(input__state=2), circuit(input__state=True)],
            'must be one of': [circuit(g0__type='xor')], 'needs a name': [circuit(input__name=''), circuit(output__name=None)],
            'its own id': [circuit(g0__id='T'), circuit(g0__id=None)], 'neither an input nor a gate': [circuit(g0__in=['Z'])],
            'one input': [circuit(g0__in=['T', 'M'])], 'two or three': [circuit(g1__in=['M']), circuit(g1__in=['M', 'M'])],
            'feeds nothing': [more(inputs=[*FIGS['alarme']['inputs'], {'id': 'W', 'name': 'W'}])],
            'one gate gives the output': [more(gates=[gate('N', 'not', 'T'), gate('O', 'or', 'M', 'V')])],
            'in a circle': [more(gates=[gate('N', 'and', 'T', 'O'), gate('O', 'or', 'M', 'V', 'N'), gate('E', 'not', 'O')])],
            'four gates': [more(gates=[gate(f'G{i}', 'not', 'T') for i in range(5)])], 'five inputs': [more(inputs=[{'id': f'I{i}', 'name': 'x'} for i in range(6)])],
            'one letter': [circuit(g0__name='NON'), circuit(g0__name='1'), {'gates': [{'type': 'nor', 'name': 'NON-OU'}, {'type': 'or', 'name': 'P'}]}],
            'too long': [circuit(input__name='Anticonstitutionnellement ' * 3)],
            'both': [without('output'), without('inputs')], 'isolated': [{'gates': [{'type': 'or', 'name': 'P', 'in': ['A']}]}],
            'own letter': [{'gates': [{'type': 'or', 'name': 'P'}, {'type': 'nor', 'name': 'P'}]}, {'gates': [{'type': 'or'}, {'type': 'nor'}]}],
            'at least one gate': [{'gates': []}, more(gates=[]), without('gates')]}
        for message, wrong in cases.items():
            for i, p in enumerate(wrong):
                with self.subTest(message, i=i), self.assertRaisesRegex(ValueError, 'logic: .*' + message): figures.render('logic', p)

if __name__ == '__main__': unittest.main()
