"""One chapter serves the ATPL(A), CPL(A) and IR(A); each licence is examined on its own objectives only."""
import copy
import json
import re
import sys
import unittest
from collections import Counter

sys.dont_write_bytecode = True
from shared.content import ROOT, chapters, for_licence, lesson_order

SYLLABUS = {objective: set(licences.split()) for licences, listed in
            json.loads((ROOT / 'scripts/seed/professional_syllabus.json').read_text(encoding='utf-8'))['objectives'].items() for objective in listed}
PAPERS = json.loads((ROOT / 'internal/learning/professional_papers.json').read_text(encoding='utf-8'))['subjects']
STORE = (ROOT / 'web/frontend-react/src/store/pplExamStore.ts').read_text(encoding='utf-8')
OFFERED = [l for l in re.findall(r'"(\w+)"', re.search(r'EXAM_LICENSES: ExamLicense\[\] = \[([^\]]*)\]', STORE)[1]) if l not in {'PPL', 'LAPL'}]
SHARED = [data for _, data in chapters('ATPL') if data['metadata'].get('licences')]


def question(concept, licences):
    return {'concept_id': concept, 'question': 'Q ?', 'options': ['a', 'b', 'c', 'd'], 'correct_answer': 'b', 'licences': licences,
            'tags': ['ATPL', 'exam-mcq', 'exam-subject:050', 'exam-topic:01']}


CHAPTER = {'metadata': {'module_id': 'ATPL_050_101', 'program': 'ATPL', 'licences': ['ATPL', 'CPL', 'IR'], 'scope': 'ATPL(A), France / EASA', 'tags': ['ATPL']},
           'concepts': [{'concept_id': 'ATPL_050_101_C01', 'tags': ['ATPL'], 'content': 'Le titulaire d’une ATPL(A)…'}],
           'questions': [question('ATPL_050_101_C01', ['ATPL', 'CPL', 'IR']), question('ATPL_050_101_C01', ['ATPL', 'CPL'])]}


class SharedChapter(unittest.TestCase):
    def test_a_licence_gets_its_own_identifiers_and_an_untouched_course(self):
        source = copy.deepcopy(CHAPTER)
        adapted = for_licence(source, 'IR')
        self.assertEqual(source, CHAPTER)
        self.assertEqual((adapted['metadata']['module_id'], adapted['metadata']['program'], adapted['metadata']['scope']), ('IR_050_101', 'IR', 'IR(A), France / EASA'))
        self.assertEqual({c['concept_id'] for c in adapted['concepts']} | {q['concept_id'] for q in adapted['questions']}, {'IR_050_101_C01'})
        self.assertEqual(adapted['concepts'][0]['content'], CHAPTER['concepts'][0]['content'])
        self.assertNotIn('ATPL', adapted['metadata']['tags'] + adapted['concepts'][0]['tags'] + adapted['questions'][0]['tags'])

    def test_a_question_outside_the_syllabus_of_a_licence_stays_out_of_its_papers(self):
        examined = {licence: [q['tags'] for q in for_licence(CHAPTER, licence)['questions']] for licence in ('ATPL', 'CPL', 'IR')}
        self.assertEqual([len(tags) for tags in examined['CPL']], [4, 4])
        self.assertEqual(examined['IR'], [['IR', 'exam-mcq', 'exam-subject:050', 'exam-topic:01'], ['IR']])

    def test_new_chapters_come_before_the_older_workshops(self):
        self.assertLess(lesson_order({'module_id': 'IR_050_101', 'teaching_order': 3}), lesson_order({'module_id': 'IR_050_001', 'teaching_order': 901}))


class Bank(unittest.TestCase):
    def test_a_question_belongs_to_the_licences_of_all_its_objectives(self):
        for data in SHARED:
            for n, q in enumerate(data['questions'], 1):
                with self.subTest(module=data['metadata']['module_id'], question=n):
                    self.assertTrue(q['objectives'])
                    self.assertEqual(set(q['licences']), set.intersection(*(SYLLABUS[o] for o in q['objectives'])))

    def test_every_objective_of_an_offered_licence_is_taught(self):
        for licence in OFFERED:
            taught = {o for _, data in chapters(licence) for c in data['concepts'] for o in c.get('objectives', [])}
            self.assertEqual(sorted(o for o, licences in SYLLABUS.items() if licence in licences and o not in taught), [], licence)

    def test_every_topic_of_an_offered_licence_fills_several_papers(self):
        for licence in OFFERED:
            available = Counter((t.removeprefix('exam-subject:'), u.removeprefix('exam-topic:')) for _, data in chapters(licence) for q in data['questions']
                                for t in q['tags'] if t.startswith('exam-subject:') for u in q['tags'] if u.startswith('exam-topic:'))
            thin = {(s['id'], topic): (available[s['id'], topic], quota) for s in PAPERS if licence in s['papers']
                    for topic, quota in s['papers'][licence]['topics'].items() if available[s['id'], topic] < 1.5 * quota}
            self.assertEqual(thin, {}, licence)
            for s in PAPERS:
                if licence in s['papers']:
                    total = sum(n for (subject, _), n in available.items() if subject == s['id'])
                    self.assertGreaterEqual(total, 3 * sum(s['papers'][licence]['topics'].values()), (licence, s['id']))

    def test_the_wording_never_gives_the_answer_away(self):
        questions = [q for data in SHARED for q in data['questions']]
        if not questions:
            self.skipTest('no shared chapter yet')
        longest = sum(len(q['correct_answer']) > max(len(o) for o in q['options'] if o != q['correct_answer']) for q in questions)
        self.assertLessEqual(longest / len(questions), .38)
        places = Counter(q['options'].index(q['correct_answer']) for q in questions)
        for place in range(4):
            self.assertAlmostEqual(places[place] / len(questions), .25, delta=.05)


if __name__ == '__main__':
    unittest.main()
