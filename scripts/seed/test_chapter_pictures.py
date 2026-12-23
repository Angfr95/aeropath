"""Every chapter shows one diagram drawn from its own words; its questions only show pictures of their data."""
import json
import sys
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'scripts/illustrations'))
import chapters
from lesson_images import pictures

ASSETS = ROOT / 'web/frontend-react/public/illustrations'
# The LAPL chapters are copies of the PPL ones, pictures included.
CHAPTERS = {d['metadata']['module_id']: d for licence in ('ppl', 'ir', 'cpl', 'atpl') for p in (ROOT / 'content/fr' / licence).rglob('*.json')
            for d in [json.loads(p.read_text(encoding='utf-8'))]}


class ChapterPictures(unittest.TestCase):
    def test_every_chapter_shows_its_diagram(self):
        self.assertEqual(set(CHAPTERS), set(chapters.DIAGRAMS))
        for module, d in CHAPTERS.items():
            with self.subTest(module=module):
                illustration = d['metadata']['illustration']
                for field in ('title', 'title_en', 'subtitle', 'subtitle_en', 'alt', 'alt_en'):
                    self.assertTrue(illustration.get(field), field)
                self.assertIn(f"]({illustration['src']})", d['concepts'][0]['content'])

    def test_pictures_on_disk_match_their_drawing(self):
        for module, d in CHAPTERS.items():
            text = '\n'.join([c['content'] + c['content_en'] for c in d['concepts']] + [q['question'] + q['question_en'] for q in d['questions']])
            for name, svg in pictures(d):
                with self.subTest(picture=name):
                    self.assertEqual((ASSETS / name).read_text(encoding='utf-8').rstrip('\n'), svg)
                    self.assertIn(f'](/illustrations/{name})', text)

    def test_a_question_never_shows_the_diagram_that_teaches_its_answer(self):
        for module, d in CHAPTERS.items():
            src = d['metadata']['illustration']['src']
            for n, q in enumerate(d['questions'], 1):
                with self.subTest(module=module, question=n):
                    self.assertNotIn(src, q['question'])
                    self.assertIn('](/illustrations/', q['explanation'])


if __name__ == '__main__':
    unittest.main()
