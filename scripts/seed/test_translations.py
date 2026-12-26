"""The translated lessons: what reaches a translator, what comes back, and what is refused."""
import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.dont_write_bytecode = True
import translations as cli
from shared import pictures
from shared import translations as t
from shared.content import chapters

LANGUAGES = sorted(path.name for path in t.FOLDER.iterdir() if path.is_dir())
FR = '![Nuage en couches](/illustrations/ppl-met-009.svg)\n\n| Groupe | Sens |\n|---|---|\n| 27012KT | Vent du 270° |\n\n- **Vent** calme à 3,5 km'
EN = '![Layered cloud](/illustrations/en/ppl-met-009.svg)\n\n| Group | Meaning |\n|---|---|\n| 27012KT | Wind from 270° |\n\n- **Wind** calm at 3.5 km'
ZH = {'Nuage en couches': '层状云', 'Groupe': '电码组', 'Sens': '含义', 'Vent du 270°': '风向270°', '**Vent** calme à 3,5 km': '3.5 km处**静风**'}


def with_memory(texts):
    return mock.patch.object(t, 'memory', lambda lang, module=None: {t.fingerprint(fr): text for fr, text in texts.items()})


class TranslationTest(unittest.TestCase):
    def test_the_structure_is_kept_and_only_words_are_asked(self):
        with with_memory(ZH):
            self.assertEqual(t.translate(FR, EN, 'zh'),
                             '![层状云](/illustrations/zh/ppl-met-009.svg)\n\n| 电码组 | 含义 |\n|---|---|\n| 27012KT | 风向270° |\n\n- 3.5 km处**静风**')

    def test_a_picture_without_translation_stays_in_english(self):
        with with_memory({'Nuage': '云'}):
            self.assertEqual(t.translate('![Nuage](/illustrations/none.svg)', '![Cloud](/illustrations/en/none.svg)', 'zh'), '![云](/illustrations/en/none.svg)')

    def test_a_french_text_that_changed_has_no_translation(self):
        with with_memory(ZH), self.assertRaises(t.Missing):
            t.translate(FR.replace('270°', '280°'), EN, 'zh')

    def test_numbers_alone_follow_the_language(self):
        self.assertEqual(t.translate('3,5 kt', '3.5 kt', 'zh'), '3.5 kt')
        self.assertEqual(t.translate('3,5 kt', '3.5 kt', 'es'), '3,5 kt')
        self.assertEqual(t.translate('1 680 ft', '1,680 ft', 'zh'), '1680 ft')
        self.assertEqual(t.translate('14 h 12', '14:12', 'es'), '14:12')
        for lang in ('zh', 'es'):
            self.assertEqual(t.translate('1 h 15', '1 h 15', lang), '1 h 15 min')
        self.assertEqual(t.translate('1/500 000', '1:500,000', 'es'), '1:500 000')
        self.assertEqual(t.translate('VFR : 7600 ; IFR : 7601', 'VFR: 7600; IFR: 7601', 'es'), 'VFR: 7600; IFR: 7601')

    def test_a_short_word_that_changes_with_the_language_is_asked(self):
        for fr, en in (('16 à 18 km', '16 to 18 km'), ('Oui', 'Yes'), ('N4440, à 13:30 UTC', 'N4440, at 13:30 UTC'), ('PROB30 ou PROB40', 'PROB30 or PROB40')):
            with with_memory({}), self.assertRaises(t.Missing, msg=fr):
                t.translate(fr, en, 'zh')

    def test_a_word_of_three_letters_is_asked(self):
        self.assertFalse(t.without_words('Air', 'Air'))
        self.assertTrue(t.without_words('3 kt', '3 kt'))
        self.assertTrue(t.without_words('8,4 psi', '8.4 psi'))
        self.assertFalse(t.without_words('CORRECTION (CORRECTION)', 'CORRECTION (CORRECTION)'))  # a radio word, French then English
        self.assertTrue(t.without_words('MAYDAY FUEL', 'MAYDAY FUEL'))

    def test_the_translator_sees_each_question_whole(self):
        data = {'metadata': {'chapter_title': 'Le vent', 'chapter_title_en': 'Wind'}, 'concepts': [],
                'questions': [{'question': 'Que dit-il ?\n\n| METAR LFPO 101300Z |', 'question_en': 'What does it say?\n\n| METAR LFPO 101300Z |',
                               'options': ['16 à 18 km', '5 km'], 'options_en': ['16 to 18 km', '5 km'], 'correct_answer': '5 km',
                               'explanation': 'Le vent', 'explanation_en': 'Wind'}]}
        self.assertEqual(t.pieces_of(data), {'Le vent': 'Wind', 'Que dit-il ?': 'What does it say?', '16 à 18 km': '16 to 18 km'})
        self.assertEqual([(place, role, fr, number) for place, role, fr, _, number in t.reading(data)],
                         [('lesson', 'text', 'Le vent', 1), ('question 1', 'question', 'Que dit-il ?', 2), ('question 1', 'question', 'METAR LFPO 101300Z', None),
                          ('question 1', 'wrong choice', '16 à 18 km', 3), ('question 1', 'right choice', '5 km', None), ('question 1', 'explanation', 'Le vent', 1)])

    def test_a_chapter_keeps_its_own_sense_of_a_shared_word(self):
        with tempfile.TemporaryDirectory() as folder, mock.patch.object(t, 'FOLDER', Path(folder)):
            (Path(folder) / 'xx').mkdir()
            for module, text in (('PPL_MET_010', 'distance from clouds'), ('PPL_MET_016', 'clouds'), ('PPL_MET_017', 'other')):
                (Path(folder) / 'xx' / f'{module}.json').write_text(json.dumps({t.fingerprint('Nuages'): text}), encoding='utf-8')
            self.assertEqual(t.translate('Nuages', 'Clouds', 'xx', 'PPL_MET_010'), 'distance from clouds')
            self.assertEqual(t.translate('Nuages', 'Clouds', 'xx', 'LAPL_MET_016'), 'clouds')
            self.assertEqual(t.translate('Nuages', 'Clouds', 'xx', 'CPL_050_101'), 'other')

    def test_a_lapl_chapter_speaks_like_the_ppl_one_it_comes_from(self):
        with tempfile.TemporaryDirectory() as folder, mock.patch.object(t, 'FOLDER', Path(folder)):
            (Path(folder) / 'xx').mkdir()
            for module, text in (('PPL_NAV_013', 'aerial'), ('PPL_NAV_014', 'other')):  # LAPL_NAV_014 is derived from PPL_NAV_013
                (Path(folder) / 'xx' / f'{module}.json').write_text(json.dumps({t.fingerprint('Antenne'): text}), encoding='utf-8')
            self.assertEqual(t.translate('Antenne', 'Antenna', 'xx', 'LAPL_NAV_014'), 'aerial')
            self.assertEqual(pictures.known('xx', 'LAPL_NAV_014', 'Antenna', 'Antenne'), 'aerial')
        pictures.shared.cache_clear()
        pictures._senses.cache_clear()

    def test_an_import_keeps_the_sense_given_for_this_chapter(self):
        data = {'metadata': {'chapter_title': 'Carburant', 'chapter_title_en': 'Fuel'}, 'concepts': [], 'questions': [], 'key_points': [], 'key_points_en': [],
                'common_pitfalls': [], 'common_pitfalls_en': []}
        with tempfile.TemporaryDirectory() as folder, mock.patch.object(t, 'FOLDER', Path(folder)), mock.patch.object(cli, 'chapter', lambda module: data):
            (Path(folder) / 'xx').mkdir()
            (Path(folder) / 'xx' / '_words.json').write_text('{}', encoding='utf-8')
            (Path(folder) / 'xx' / 'PPL_OP_001.json').write_text(json.dumps({t.fingerprint('Carburant'): 'other sense'}), encoding='utf-8')
            given = Path(folder) / 'given.txt'
            for text, kept in (('right sense', 'right sense'), ('older file read again', 'right sense')):
                given.write_text(f'1\t{text}\n', encoding='utf-8')
                with contextlib.redirect_stdout(io.StringIO()):
                    cli.store('xx', 'PPL_COM_006', given)
                self.assertEqual(t.translate('Carburant', 'Fuel', 'xx', 'PPL_COM_006'), kept)

    def test_a_percentage_is_written_as_in_the_language(self):
        self.assertEqual(t.in_numbers_of('zh', '80 %', '80 %'), '80%')
        self.assertEqual(t.in_numbers_of('es', '80 %', '80%'), '80 %')

    def test_the_punctuation_between_codes_is_that_of_the_language(self):
        self.assertEqual(t.in_numbers_of('zh', 'R 45, 1 500 ft', 'R 45, 1,500 ft'), 'R 45，1500 ft')
        self.assertEqual(t.in_numbers_of('es', 'R 45, 1 500 ft', 'R 45, 1,500 ft'), 'R 45, 1 500 ft')
        self.assertEqual(t.in_numbers_of('zh', 'GS = 350 kt.', 'GS = 350 kt.'), 'GS = 350 kt。')
        self.assertEqual(t.in_numbers_of('zh', 'IAS : 90 kt ; 1.', 'IAS: 90 kt; 1.'), 'IAS：90 kt；1。')
        self.assertEqual(t.in_numbers_of('zh', '12.', '12.'), '12.')  # the number of a line in a list
        self.assertEqual(t.in_numbers_of('zh', '14:12', '14:12'), '14:12')

    def test_wrong_translations_are_refused(self):
        fr, en = 'Montez de **1 500 ft** à 3,5 m/s', 'Climb **1,500 ft** at 3.5 m/s'
        self.assertEqual(t.mistakes(fr, en, '以 3.5 m/s 爬升 **1500 ft**', 'zh'), [])
        self.assertEqual(t.mistakes(fr, en, 'Suba **1 500 ft** a 3,5 m/s', 'es'), [])
        self.assertEqual(t.mistakes('Plafond à 900 ft', 'Ceiling at 900 ft', '云幕高900 ft', 'zh'), [])
        self.assertTrue(t.mistakes('Visibilité de 900 m', 'Visibility of 900 m', '能见度900 ft', 'zh'))
        self.assertEqual(t.mistakes('Au moins 3 millions d’euros', 'At least 3 million euros', '至少300万欧元', 'zh'), [])
        self.assertTrue(t.mistakes('Au moins 3 millions d’euros', 'At least 3 million euros', '至少30万欧元', 'zh'))
        self.assertEqual(t.mistakes('Plus de 16 millions', 'More than 16 million', '有1600多万种', 'zh'), [])
        self.assertTrue(t.mistakes('Plus de 16 millions', 'More than 16 million', '有160多万种', 'zh'))
        self.assertEqual(t.mistakes('2 µs (2 millionièmes de seconde)', '2 µs (2 millionths of a second)', '2 µs（即百万分之二秒）', 'zh'), [])
        self.assertEqual(t.mistakes('La NSE', 'NSE', 'NSE', 'zh'), [])  # a choice that is only an abbreviation
        self.assertTrue(t.mistakes('Le seuil', 'Threshold', 'Threshold', 'zh'))
        said = '« cap zéro zéro sept, cap zéro sept »'  # a French phrase that English quotes too
        self.assertEqual(t.mistakes(said, said, said, 'zh'), [])
        for wrong in ('以 3.5 m/s 爬升 **1000 ft**', '以 3.5 m/s 爬升 **1500 m**', '以 3.5 m/s 爬升 1500 ft', '以 3.5 m/s 爬升 **1500 ft**，共 90 次',
                      'Climb **1,500 ft** at 3.5 m/s', '', '以 3.5 m/s\n爬升 **1500 ft**'):
            self.assertTrue(t.mistakes(fr, en, wrong, 'zh'), wrong)
        self.assertTrue(t.mistakes('Le vent souffle toujours vers la mer', 'The wind always blows to sea', 'Le vent souffle toujours vers la mer', 'es'))

    def test_every_stored_translation_is_sound_and_still_used(self):
        texts = {}
        for program in ('PPL', 'LAPL', 'CPL', 'IR', 'ATPL'):
            for _, data in chapters(program):
                texts.update((t.fingerprint(fr), (fr, en)) for fr, en in t.pieces_of(data).items())
        for lang in LANGUAGES:
            for path in (t.FOLDER / lang).glob('[!_]*.json'):
                stored = json.loads(path.read_text(encoding='utf-8'))
                self.assertEqual([key for key in stored if key not in texts], [], f'{path}: translations of texts that no longer exist')
                wrong = {fr[:90]: found for key, text in stored.items() for fr, en in [texts[key]] if (found := t.mistakes(fr, en, text, lang))}
                self.assertEqual(wrong, {}, path)

    def test_translated_choices_stay_distinct(self):
        for program in ('PPL', 'LAPL', 'CPL', 'IR', 'ATPL'):
            for _, data in chapters(program):
                for q in data['questions']:
                    for lang in LANGUAGES:
                        try:
                            t.question_parts(q, lang, data['metadata']['module_id'])
                        except t.Missing:
                            pass

    def test_a_translated_picture_keeps_its_layout(self):
        name = 'ppl-met-009.svg'
        words = pictures.words_of(name)
        with mock.patch.object(pictures, 'known', lambda *_: None):
            self.assertIsNone(pictures.translated(name, 'zh', 'PPL_MET_009'))
        with mock.patch.object(pictures, 'known', lambda *_: '很长很长很长很长很长很长很长很长的译文' * 3):
            picture = pictures.translated(name, 'zh', 'PPL_MET_009')
        original = (pictures.ENGLISH / name).read_text(encoding='utf-8')
        self.assertEqual(len(pictures.TEXT.findall(picture)), len(pictures.TEXT.findall(original)))
        for opening, _, text in pictures.TEXT.findall(picture):
            if '译文' in text and (size := pictures.SIZE.search(opening)):
                self.assertLess(pictures.width(text) * float(size[2]), max(pictures.room(en, fr) for en, fr in words.items()) * 40)

    def test_a_picture_speaks_like_its_chapter(self):
        with tempfile.TemporaryDirectory() as folder, mock.patch.object(t, 'FOLDER', Path(folder)):
            pictures.shared.cache_clear()
            (Path(folder) / 'xx').mkdir()
            (Path(folder) / 'xx' / 'PPL_MB_001.json').write_text(json.dumps({t.fingerprint('Masse'): 'mass of the aeroplane'}), encoding='utf-8')
            pictures.keep('xx', 'PPL_POF_001', {'Mass': 'mass in physics'})
            for module, text in (('PPL_MB_001', 'mass of the aeroplane'), ('LAPL_MB_001', 'mass of the aeroplane'), ('PPL_POF_001', 'mass in physics'), ('PPL_AC_001', 'mass in physics')):
                self.assertEqual(pictures.known('xx', module, 'Mass', 'Masse'), text, module)
        pictures.shared.cache_clear()
        pictures._senses.cache_clear()

    def test_every_word_of_a_picture_is_asked(self):
        for name, texts in (('ppl-airlaw-019.svg', ['to 3,600 m']), ('ppl-ins-001.svg', ['at 5,000 ft']), ('ppl-nav-013.svg', ['MN']), ('ppl-hp-007.svg', ['VIOLATION']),
                            ('ir-090-001.svg', ['heading 270, maintain', 'negative, I say again:'])):
            for text in texts:
                self.assertIn(text, pictures.words_of(name))
        for name, text in (('ppl-ins-001.svg', '90 kt'), ('ppl-ins-001.svg', 'GS'), ('ppl-pof-009-f2.svg', 'VS1'), ('ppl-airlaw-019.svg', '3,600 m'), ('lapl-airlaw-019.svg', 'LAPL AIRLAW 019')):
            self.assertNotIn(text, pictures.words_of(name))

    def test_the_numbers_of_a_picture_follow_the_language(self):
        def texts(name, lang):
            with mock.patch.object(pictures, 'known', lambda *_: 'x'):
                return {text for _, _, text in pictures.TEXT.findall(pictures.translated(name, lang, 'PPL_NAV_017'))}
        self.assertLessEqual({'2 400 ft', '123.405 *'}, texts('ppl-nav-017.svg', 'es'))  # a frequency is written as on the chart
        self.assertLessEqual({'2400 ft', '123.405 *'}, texts('ppl-nav-017.svg', 'zh'))
        self.assertIn('87 %', texts('ppl-met-003.svg', 'es'))
        self.assertIn('O₂ 21 %', texts('ppl-hp-001.svg', 'es'))  # here French and English have not the same number of texts
        self.assertIn('10 000 ft', texts('ppl-hp-001.svg', 'es'))
        self.assertIn('10000 ft', texts('ppl-hp-001.svg', 'zh'))

    def test_a_number_never_takes_the_place_of_another(self):
        # its French texts are as many as the English ones, but one row further: 0 would become 5 on the dials
        pairs = pictures._pairs('pro-022-104-f2.svg')
        self.assertEqual(pictures._numbers('es', '10', pairs['10']), '10')
        self.assertEqual(pairs['CLIMB'], '')
        self.assertEqual(pictures._pairs('pro-040-108.svg')['12:00'], '12 h')  # an hour is not a shift
        self.assertEqual(pictures._pairs('quiz-pro-022-101-f1.svg')['R'], '')  # the point R of both pictures is not at the same rank

    def test_a_finished_group_of_pictures_owns_its_words(self):
        with tempfile.TemporaryDirectory() as folder, mock.patch.object(t, 'FOLDER', Path(folder)), \
                mock.patch.object(cli, 'picture_words', lambda group: [('PPL_MET_011', 'ppl-met-011.svg', 'L', 'D')]):
            (Path(folder) / 'xx').mkdir()
            (Path(folder) / 'xx' / '_words.json').write_text('{}', encoding='utf-8')
            pictures.keep('xx', 'PPL_AC_001', {'L': 'low'})
            (Path(folder) / 'none.txt').write_text('', encoding='utf-8')
            with contextlib.redirect_stdout(io.StringIO()):
                cli.store('xx', 'PICTURES_PPL_MET', Path(folder) / 'none.txt')
                with mock.patch.object(cli, 'picture_words', lambda group: [('LAPL_MET_011', 'ppl-met-011.svg', 'L', 'D')]):
                    cli.store('xx', 'PICTURES_LAPL_MET', Path(folder) / 'none.txt')
            self.assertEqual(pictures.own('xx', 'LAPL_MET_011'), {})  # what the PPL chapter says needs no copy: a correction would miss it
            pictures.keep('xx', 'PPL_AC_001', {'L': 'left'})
            self.assertEqual(pictures.known('xx', 'PPL_MET_011', 'L', 'D'), 'low')
        pictures.shared.cache_clear()
        pictures._senses.cache_clear()

    def test_a_chapter_of_two_licences_keeps_the_same_words(self):
        # IR, CPL and ATPL share their chapters: "L" is a low there, whatever a later chapter of the PPL calls left
        with tempfile.TemporaryDirectory() as folder, mock.patch.object(t, 'FOLDER', Path(folder)):
            (Path(folder) / 'xx').mkdir()
            for module, picture, lesson in (('IR_050_103', 'low', 'fit'), ('PPL_POF_010', 'left', 'usual')):
                pictures.keep('xx', module, {'L': picture})
                cli.keep('xx', module, {t.fingerprint('Normal'): lesson})
            self.assertEqual(pictures.known('xx', 'CPL_050_103', 'L', 'D'), 'low')
            self.assertEqual(t.memory('xx', 'CPL_050_103')[t.fingerprint('Normal')], 'fit')
            self.assertEqual(pictures.known('xx', 'CPL_050_104', 'L', 'D'), 'left')  # another lesson: the last word known
            pictures.keep('xx', 'CPL_050_103', {'L': 'LOW'})
            self.assertEqual(pictures.known('xx', 'CPL_050_103', 'L', 'D'), 'LOW')  # its own words come first
            self.assertEqual(pictures.known('xx', 'IR_050_103', 'L', 'D'), 'low')
        for cached in (pictures.shared, pictures._senses, t.memory):
            cached.cache_clear()

    def test_a_word_of_two_letters_is_asked_with_its_capital(self):
        self.assertIn('To 50 ft', pictures.words_of('quiz-pro-032-108-f2.svg'))
        self.assertNotIn('Cb', pictures.words_of('ppl-met-005.svg'))

    def test_the_words_of_the_pictures_are_sound(self):
        for lang in LANGUAGES:
            for module, name, en, fr in [row for licence in ('PPL', 'IR', 'CPL', 'ATPL') for row in cli.picture_words(f'PICTURES_{licence}')]:
                self.assertEqual(t.mistakes(fr or en, en, pictures.known(lang, module, en, fr), lang), [], f'{lang}, {name}: {en}')


if __name__ == '__main__':
    unittest.main()
