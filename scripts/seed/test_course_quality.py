"""Regression checks for answer leakage, independent calculations and assets."""
import json
import math
import unittest
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
LESSONS = {d['metadata']['module_id']: d for p in (ROOT/'content/fr').rglob('*.json') for d in [json.loads(p.read_text(encoding='utf-8'))]}


class CourseQuality(unittest.TestCase):
    def test_truth_choices_do_not_encode_correctness(self):
        for program in ['PPL', 'LAPL']:
            qs = [q for m,d in LESSONS.items() if m.startswith(program+'_') for q in d['questions'] if len(q['options']) == 2]
            self.assertTrue(qs)
            for q in qs:
                self.assertEqual(q['options'], ['Vrai', 'Faux'])
                self.assertEqual(q['options_en'], ['True', 'False'])
            fraction = sum(q['correct_answer'] == q['options'][0] for q in qs) / len(qs)
            self.assertLess(abs(fraction - .5), .1, 'A constant-position strategy must not achieve near-perfect revision scores')

    def test_static_pressure_counterexample(self):
        # Independent pressure-difference model: descent does not imply overreading.
        # At 6,000 ft, current static is below static trapped at 5,000 ft.
        trapped_static, current_static, impact_pressure = 843, 812, 50
        total = current_static + impact_pressure
        faulty = total - trapped_static
        self.assertLess(faulty, impact_pressure)
        q = LESSONS['IR_022_001']['questions'][11]
        self.assertTrue(q['correct_answer'].startswith('Il sous-indique, car l’avion est au-dessus du blocage'))
        for marker in ['5 000', '7 000', '6 000']: self.assertIn(marker, q['question'])
        self.assertIn('descend', q['question'])
        self.assertEqual(q['options_en'][q['options'].index(q['correct_answer'])],
                         'It underreads, because the aircraft is above the blockage altitude')

    def test_performance_worked_examples(self):
        def bilinear(a, t):
            return (1-a)*((1-t)*500+t*600) + a*((1-t)*650+t*780)
        self.assertEqual(bilinear(0, .5), 550)
        self.assertEqual(bilinear(.5, .5), 632.5)
        self.assertEqual(bilinear(.25, .25), 564.375)
        d = LESSONS['CPL_032_001']
        self.assertEqual(d['questions'][0]['correct_answer'], f'{bilinear(0, .2):.0f} m')
        self.assertEqual(d['questions'][2]['correct_answer'], f'{bilinear(.75, .25):.0f} m')
        self.assertEqual(d['questions'][5]['correct_answer'], f'{math.ceil(606*1.20)} m')
        self.assertIn('564,375', d['concepts'][1]['content'])
        self.assertIn('564.375', d['concepts'][1]['content_en'])

    def test_shared_table_does_not_impose_a_conflicting_target(self):
        # Two questions share this table: it shows the published distances, never the point to calculate.
        drawings = ROOT/'web/frontend-react/public/illustrations'
        paths = list(drawings.rglob('cpl-032-001-table.svg'))
        self.assertEqual({p.relative_to(drawings).parent.as_posix() for p in paths}, {(Path(units)/lang).as_posix() for units in ('', 'units/aviation_metric', 'units/imperial', 'units/us') for lang in ('', 'en', 'es', 'zh')})  # each language, plain and in each system of units
        for p in paths:
            text = ' '.join(ET.parse(p).getroot().itertext())
            self.assertNotIn('Point à calculer', text)
            self.assertNotIn('Point to calculate', text)
            self.assertNotRegex(text, r'1[ ,.]?500', str(p))


if __name__ == '__main__': unittest.main()
