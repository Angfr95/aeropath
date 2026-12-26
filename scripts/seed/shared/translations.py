"""Chapters in the languages other than French and English.

Translations are kept text by text in content/i18n/<language>/, under a fingerprint of the French text. A
French text that changes therefore loses its translation instead of keeping an outdated one, and a text
shared by several licences is translated once. The structure (tables, lists, pictures, links) never reaches
the translator: it is taken from the French chapter.
"""
import functools
import hashlib
import json
import re
from collections import Counter

from shared.content import ROOT, chapters, lesson_id, lesson_text, question_id, sql

FOLDER = ROOT / 'content/i18n'
ILLUSTRATIONS = ROOT / 'web/frontend-react/public'

# Units and symbols are the same in every language.
UNITS = r'ft/min|km/h|m/s²?|kg/L|kg/m³|L/h|NM|km|kt|ft|hPa|inHg|kg|lb|min|mm|cm|MHz|kHz|Hz|°C|°F|°|%|m|L'
MEASURE = re.compile(r'(?<![A-Za-z0-9_.,])(\d+(?:[ \u00a0\u202f]\d{3})*(?:[.,]\d+)*)\s*(' + UNITS + r')(?![A-Za-z²³/])')
NUMBER = re.compile(r'\d+(?:[ \u00a0\u202f,]\d{3}(?!\d))*(?:[.,]\d+)?')
IMAGE = re.compile(r'^(\s*!\[)(.*)(\]\([^()]*\))$')
MARKER = re.compile(r'^(\s*(?:#{1,4} |- |\d+\. ))(.*)$')
LINK_TARGET = re.compile(r'\]\([^()]*\)')
WORD = re.compile(r'[^\W\d_]+[a-zà-ÿ]{2,}')


def fingerprint(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()[:12]


def _pieces(line):
    """A line as (structure, text, structure, text...), its texts at the odd places."""
    image = IMAGE.match(line)
    if image:
        return list(image.groups())
    if line.startswith('|') and line.rstrip().endswith('|'):
        return re.split(r'(?<=\|)([^|]*)(?=\|)', line)
    marker = MARKER.match(line)
    return [marker[1], marker[2], ''] if marker else ['', line, '']


def _international(text):
    """14 h 12 and 1/500 000 as every language but French writes them: 14:12, 1:500 000."""
    return re.sub(r'\b1/(?=\d)', '1:', re.sub(r'(?<=\d) h (?=\d\d\b)', ':', text))


def without_words(fr, en):
    """A code, a message or a number, the same in French and in English: nothing to translate."""
    if re.fullmatch(r'(\w+) \(\1\)', fr):  # a radio word given in French, then in English
        return False
    symbols = [re.sub(r'[\d\s.,:;]+', ' ', _international(text)).strip() for text in (fr, en)]
    return symbols[0] == symbols[1] and not WORD.search(re.sub(r'\b(?:min|rad|bar|psi)\b', '', fr + ' ' + en))


def in_numbers_of(lang, fr, en):
    """A text without words, with the decimal mark, the thousands and the durations of the language."""
    if words(lang)['decimal'] == '.':
        text = re.sub(r'(?<=\d),(?=\d{3}(?!\d))|(?<=\d)\s+(?=%)', '', en)
    else:
        text = re.sub(r'\s+(?=[:;])', '', _international(fr) if ':' in en else fr)
    marks = words(lang).get('marks')  # a language with punctuation of its own; "1." stays the number of a line
    if marks and not re.fullmatch(r'\d+\.', text):
        text = re.sub(r'([,;:]) |(\.)$', lambda mark: marks[mark[1] or mark[2]], text)
    return re.sub(r'(?<=\d) h (\d\d)\b(?! min)', r' h \1 min', text)


def _walk(fr, en, use):
    """Rebuild a text, each of its translatable pieces passing through use(fr, en)."""
    rows, english = fr.split('\n'), en.split('\n')
    assert len(rows) == len(english), ('French and English lines differ', fr[:80])
    done = []
    for row, other in zip(rows, english):
        pieces, others = _pieces(row), _pieces(other)
        assert len(pieces) == len(others), ('French and English structures differ', row[:80])
        for i in range(1, len(pieces), 2):
            text, reference = pieces[i].strip(), others[i].strip()
            if text:
                pieces[i] = pieces[i].replace(text, use(text, reference))
        done.append(''.join(pieces))
    return '\n'.join(done)


def _texts(data):
    """Every text of a chapter: (place, role, French, English)."""
    meta = data['metadata']
    yield 'lesson', 'text', meta['chapter_title'], meta['chapter_title_en']
    if meta.get('learning_objective'):
        yield 'lesson', 'text', meta['learning_objective'], meta['learning_objective_en']
    for concept in data['concepts']:
        yield 'lesson', 'text', concept['title'], concept['title_en']
        yield 'lesson', 'text', concept['content'], concept['content_en']
    for index, q in enumerate(data['questions']):
        place = f'question {index + 1}'
        yield place, 'question', q['question'], q['question_en']
        for fr, en in zip(q['options'], q['options_en'], strict=True):
            yield place, 'right choice' if fr == q['correct_answer'] else 'wrong choice', fr, en
        yield place, 'explanation', q['explanation'], q['explanation_en']


def reading(data):
    """Every piece of a chapter in reading order: (place, role, French, English, number).

    A text met twice keeps its first number; one that is the same in every language has None.
    """
    numbers, rows = {}, []
    for place, role, french, english in _texts(data):
        def note(fr, en):
            number = None if without_words(fr, en) else numbers.setdefault(fr, len(numbers) + 1)
            rows.append((place, role, fr, en, number))
            return fr

        _walk(french, english, note)
    return rows


def pieces_of(data):
    """What a translator of this chapter has to write: French text → English text, in the order of their numbers."""
    found = {}
    for _, _, fr, en, number in reading(data):
        if number:
            found.setdefault(fr, en)
    return found


def own(lang, module):
    """The translations written for this chapter alone."""
    path = FOLDER / lang / f'{module}.json'
    return json.loads(path.read_text(encoding='utf-8')) if path.exists() else {}


@functools.cache
def _origins():
    return {meta['module_id']: meta['derived_from'] for _, data in chapters('LAPL') if 'derived_from' in (meta := data['metadata'])}


def origin(module):
    """The PPL chapter that a LAPL one is made from; their numbers differ in navigation. Any other chapter is its own."""
    return _origins().get(module, module)


def kin(module):
    """The chapters that teach the same lesson, the one whose words come first last: IR, CPL and ATPL share theirs under one number."""
    licence, _, number = module.partition('_')
    shared = ('ATPL', 'CPL', 'IR')
    same = [f'{other}_{number}' for other in shared if other != licence] if licence in shared else []
    return list(dict.fromkeys([*same, origin(module), module]))


@functools.lru_cache(maxsize=8)  # a chapter's memory is a whole copy: keeping 123 of them fills a small computer
def memory(lang, module=None):
    """Every translation written in this language, by fingerprint; for a word of several senses, the one of this chapter."""
    if module is None:
        paths = sorted((FOLDER / lang).glob('[!_]*.json'))
        return {key: text for path in paths for key, text in json.loads(path.read_text(encoding='utf-8')).items()}
    texts = memory(lang)
    for name in kin(module):
        texts = texts | own(lang, name)
    return texts


@functools.cache
def words(lang):
    """The fixed sentences of a lesson, and the name of the language."""
    return json.loads((FOLDER / lang / '_words.json').read_text(encoding='utf-8'))


class Missing(Exception):
    """A text has no translation yet."""


def translate(fr, en, lang, module=None):
    """A whole text in this language, with its own pictures where they exist, else the English ones."""
    known = memory(lang, module)

    def use(text, reference):
        if without_words(text, reference):
            return in_numbers_of(lang, text, reference)
        try:
            return known[fingerprint(text)]
        except KeyError:
            raise Missing(text) from None

    def picture(match):
        own = f'/illustrations/{lang}/{match[1]}'
        return own if (ILLUSTRATIONS / own[1:]).exists() else f'/illustrations/en/{match[1]}'

    return re.sub(r'/illustrations/([\w-]+\.svg)', picture, _walk(fr, en, use))


def _plain(number):
    """1 500, 1,500 and 1500 are the same number, as are 3,5 and 3.5."""
    number = re.sub(r'[ \u00a0\u202f]', '', number)
    number = re.sub(r',(?=\d{3}(?:\D|$))', '', number) if not re.fullmatch(r'0,\d+', number) else number
    return number.replace(',', '.')


def _large(text):
    """3 millions, 3 million and 300万 as the same number."""
    names = (('mil+i?[oó]n', 10**6), ('milliard|billion', 10**9), ('万', 10**4), ('亿', 10**8))
    text = re.sub(r'\d+ (?:millioni[èe]me|millionth|millonésima)s?', '', text)  # Chinese writes the fraction in words
    for name, size in names:
        text = re.sub(rf'(\d+(?:[.,]\d+)?)\s*(?:{name})\w*' if name.isascii() or 'ó' in name else rf'(\d+(?:\.\d+)?)\s*[多余]?{name}',
                      lambda match: str(round(float(match[1].replace(',', '.')) * size)), text)
    return text


def mistakes(fr, en, text, lang):
    """What proves that a translation is wrong or incomplete; an empty list proves nothing about its style."""
    found = []
    if not text.strip():
        return ['texte vide']
    if '\n' in text or '\t' in text:
        found.append('retour à la ligne ou tabulation')
    numbers = lambda value: Counter(_plain(n) for n in NUMBER.findall(LINK_TARGET.sub('', _large(value))))
    lost = numbers(fr) - numbers(text)
    if lost and numbers(en) - numbers(text):
        found.append('nombres absents : ' + ', '.join(lost))
    invented = [n for n in numbers(text) if n not in numbers(fr) + numbers(en) and float(n) > 12]
    if invented:
        found.append('nombres ajoutés : ' + ', '.join(invented))
    measures = lambda value: Counter((_plain(n), unit) for n, unit in MEASURE.findall(value))
    lost = measures(fr) - measures(text)
    if lost and measures(en) - measures(text):
        found.append('valeurs ou unités changées : ' + ', '.join(' '.join(m) for m in lost))
    if text.count('**') != fr.count('**') and text.count('**') != en.count('**'):
        found.append(f'mots en gras : {text.count("**") // 2} au lieu de {fr.count("**") // 2}')
    if LINK_TARGET.findall(text) != LINK_TARGET.findall(fr):
        found.append('lien changé')
    if '|' in text and '|' not in fr:
        found.append('barre verticale ajoutée')
    script = words(lang).get('script')
    if script and fr != en and not re.search(script, text) and len(WORD.findall(en)) > 2:
        found.append('écriture de la langue absente')
    elif text in (fr, en) and fr != en and len(WORD.findall(fr)) > (0 if script else 3):
        found.append('texte non traduit')
    return found


def lesson_parts(data, program, lang):
    """Title and content of a translated lesson."""
    meta = data['metadata']
    module = meta['module_id']
    title = translate(meta['chapter_title'], meta['chapter_title_en'], lang, module)
    objective = translate(meta['learning_objective'], meta['learning_objective_en'], lang, module) if meta.get('learning_objective') else ''
    sections = [(translate(c['title'], c['title_en'], lang, module), translate(c['content'], c['content_en'], lang, module)) for c in data['concepts']]
    return {'title': title, 'content': lesson_text(words(lang), objective, sections, meta, program)}


def question_parts(q, lang, module):
    options = [translate(fr, en, lang, module) for fr, en in zip(q['options'], q['options_en'], strict=True)]
    assert len(set(options)) == len(options), ('two choices have the same translation', lang, options)
    return {'question': translate(q['question'], q['question_en'], lang, module), 'options': options,
            'explanation': translate(q['explanation'], q['explanation_en'], lang, module)}


def generate_translations(program, lang):
    """Write the SQL import of a licence in one language; return the numbers of (lessons, questions) done and missing."""
    done, missing, statements = Counter(), Counter(), []
    absent = []

    def store(kind, identifier, build):
        try:
            parts = build()
        except Missing:
            missing[kind] += 1
            absent.append(identifier)
            return
        done[kind] += 1
        statements.append(f"INSERT INTO content_translations (entity_id, lang, parts) VALUES ({sql(identifier)}, {sql(lang)}, {sql(parts)})\n"
                          'ON CONFLICT (entity_id, lang) DO UPDATE SET parts = EXCLUDED.parts;\n')

    for _, data in chapters(program):
        module = data['metadata']['module_id']
        store('lessons', lesson_id(program, module), lambda: lesson_parts(data, program, lang))
        for index, q in enumerate(data['questions']):
            store('questions', question_id(module, q, index), lambda: question_parts(q, lang, module))
    # A lesson that changed since its translation is shown in English, never with the outdated text.
    if absent:
        statements.append(f'DELETE FROM content_translations WHERE lang = {sql(lang)} AND entity_id IN (\n' + ',\n'.join(map(sql, absent)) + ');\n')
    path = ROOT / 'scripts/seed' / f'{program.lower()}_{lang}.sql'
    path.write_text(f'-- {program} in "{lang}" only, after {program.lower()}_content.sql. Generated by scripts/seed/translations.py.\n'
                    'BEGIN;\nSET LOCAL standard_conforming_strings = on;\n\n' + '\n'.join(statements) + '\nCOMMIT;\n', encoding='utf-8', newline='\n')
    return done, missing
