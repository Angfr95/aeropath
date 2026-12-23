"""The PPL bank must cover the official syllabus and stay at examination level."""
import json
import math
import re
import sys
import unittest
from collections import Counter, defaultdict
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[2]
from ppl_exam_index import QUOTAS
from shared.content import lesson_order

SYLLABUS = json.loads(Path(__file__).with_name('ppl_syllabus.json').read_text(encoding='utf-8'))
ORDER = json.loads(Path(__file__).with_name('ppl_teaching_order.json').read_text(encoding='utf-8'))
LESSONS = {d['metadata']['module_id']: d for p in (ROOT / 'content/fr/ppl').rglob('*.json') for d in [json.loads(p.read_text(encoding='utf-8'))]}
BANK = [(module, n, q) for module, d in LESSONS.items() for n, q in enumerate(d['questions'], 1) if 'exam-mcq' in q['tags']]
MATHS = {name: getattr(math, name) for name in ('sin', 'cos', 'tan', 'asin', 'acos', 'atan', 'atan2', 'sqrt', 'radians', 'degrees', 'pi', 'hypot', 'exp', 'log', 'floor', 'ceil')}
MATHS.update(abs=abs, round=round, min=min, max=max, sum=sum)


def numbers(text):
    """Numbers of a French text: '1 013,25 hPa' gives [1013.25]."""
    joined = re.sub(r'(?<=\d)[ \u00a0\u202f](?=\d{3}(?!\d))', '', text)
    return [float(n.replace(',', '.')) for n in re.findall(r'\d+(?:,\d+)?', joined)]


class ExamBank(unittest.TestCase):
    def test_every_syllabus_heading_is_taught_and_examined(self):
        taught, examined = defaultdict(set), Counter()
        for module, d in LESSONS.items():
            for concept in d['concepts']:
                for code in concept.get('syllabus_items', []):
                    taught[code].add(module)
        for module, _, q in BANK:
            examined[q.get('syllabus_item')] += 1
            self.assertIn(q.get('syllabus_item'), {i['code'] for i in SYLLABUS}, (module, q['question'][:60]))
        missing = [i['code'] for i in SYLLABUS if not taught[i['code']]]
        thin = {i['code']: examined[i['code']] for i in SYLLABUS if examined[i['code']] < 3}
        self.assertEqual((missing, thin), ([], {}))

    def test_a_heading_is_examined_in_its_own_paper(self):
        subject = {i['code']: i['subject'] for i in SYLLABUS}
        for module, n, q in BANK:
            self.assertIn('exam-subject:' + subject[q['syllabus_item']], q['tags'], (module, n))

    def test_each_paper_can_be_taken_several_times_with_new_questions(self):
        available = Counter(tag.removeprefix('exam-subject:') for _, _, q in BANK for tag in q['tags'] if tag.startswith('exam-subject:'))
        self.assertEqual({s: available[s] for s, quota in QUOTAS.items() if available[s] < 5 * quota}, {})

    def test_worked_answers_are_recomputed(self):
        checked = 0
        for module, n, q in BANK:
            if 'check' not in q:
                continue
            check = q['check']
            result = float(eval(check['expr'], {'__builtins__': {}}, MATHS))
            with self.subTest(module=module, question=n):
                self.assertAlmostEqual(result, check['value'], delta=check['tol'])
                self.assertIn(abs(check['value']), numbers(q['correct_answer']))
                checked += 1
        self.assertGreater(checked, 150)

    def test_the_wording_never_gives_the_answer_away(self):
        # « No traffic » is a plain option; « No, because … » is a yes/no answer.
        yes_no = [(m, n) for m, n, q in BANK if any(re.match(r'(oui|yes)\b|(non|no)\s*([,:;.]|$|car\b|parce\b|because\b|since\b|puisqu|sauf\b|unless\b|except\b)', o, re.I) for o in q['options'] + q['options_en'])]
        all_of = [(m, n) for m, n, q in BANK if any(re.search(r'(toutes|aucune) (les|des) (réponses|propositions)|(all|none) of the above', o, re.I) for o in q['options'] + q['options_en'])]
        self.assertEqual((yes_no, all_of), ([], []))
        longest, total = Counter(), Counter()
        for module, _, q in BANK:
            subject = LESSONS[module]['metadata']['exam_subject']
            lengths = [len(o) for o in q['options']]
            total[subject] += 1
            longest[subject] += lengths.count(max(lengths)) == 1 and lengths[q['options'].index(q['correct_answer'])] == max(lengths)
        # Choosing the longest option must stay close to blind luck (25 %), far from the 75 % pass mark.
        self.assertEqual({s: round(longest[s] / total[s], 2) for s in total if longest[s] / total[s] > .38}, {})

    def test_no_position_is_favoured(self):
        places = Counter(q['options'].index(q['correct_answer']) for _, _, q in BANK)
        for place in range(4):
            self.assertAlmostEqual(places[place] / len(BANK), .25, delta=.05)

    def test_lessons_are_listed_in_teaching_order(self):
        # Chapter numbers follow the date of writing: stability (MET_016) must still come before clouds (MET_005).
        folders = defaultdict(list)
        for p in (ROOT / 'content/fr/ppl').rglob('*.json'):
            folders[p.parent.name].append(json.loads(p.read_text(encoding='utf-8'))['metadata'])
        listed = {folder: [m['module_id'] for m in sorted(lessons, key=lesson_order)] for folder, lessons in folders.items()}
        self.assertEqual(listed, ORDER)
        self.assertEqual(lesson_order({'module_id': 'IR_062_002'}), 2)


if __name__ == '__main__':
    unittest.main()
