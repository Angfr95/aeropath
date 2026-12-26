"""Pictures in the languages other than French and English.

The English picture is copied with its words replaced. Its layout is untouched: a translation wider than
the place of the original text is written smaller, never over its neighbour.
"""
import html
import json
import re
from functools import cache, lru_cache

from shared import translations as t
from shared.content import chapters

ENGLISH = t.ILLUSTRATIONS / 'illustrations/en'
FRENCH = t.ILLUSTRATIONS / 'illustrations'
TEXT = re.compile(r'(<(text|tspan|title|desc)\b[^>]*>)([^<]*[^<\s][^<]*)(?=<)')  # up to the end of the text, or to a part of it in bold
SIZE = re.compile(r'(font-size=")([\d.]+)(")')
# Several short words of a scale are universal: N, E, V1... a word of three letters is not, nor "to" in "to 3,600 m" or "To 50 ft".
WORDS = re.compile(r'[A-Za-zÀ-ÿ]{3,}|(?<![A-Za-z/])(?!(?:' + t.UNITS + r')\b)[a-z]{2}(?![A-Za-z/])|\bTo (?=\d)')
CODE = re.compile(r'(?:PPL|LAPL|CPL|IR|ATPL) [A-Z]+ \d{3}')  # the number of a drawing
LOCAL = {'MN', 'VIOLATION'}  # they look like a symbol, or like French, but change with the language


@cache
def shown(program):
    """The pictures of each chapter of a licence, in reading order: (chapter, its title, pictures).

    A picture belongs to the first chapter that shows it.
    """
    seen, rows = set(), []
    for _, data in chapters(program):
        meta, found = data['metadata'], {}
        for name in re.findall(r'/illustrations/en/([\w-]+\.svg)', json.dumps(data)):
            if name not in seen:
                found.setdefault(name)
        seen.update(found)
        rows.append((meta['module_id'], meta['chapter_title'], list(found)))
    return rows


def _pairs(name):
    """Every English text → its French text, '' when the texts of the two pictures do not follow each other.

    They do when they are as many, when each number alone, hours excepted, meets the same digits,
    and when each letter that names a point in both pictures meets itself.
    """
    english, french = ([html.unescape(raw).strip() for _, _, raw in TEXT.findall((folder / name).read_text(encoding='utf-8'))] for folder in (ENGLISH, FRENCH))
    aligned = len(english) == len(french) and all(
        re.findall(r'\d', en) == re.findall(r'\d', fr) for en, fr in zip(english, french) if re.fullmatch(r'[\d\s.,+−-]+', en)) and all(
        en == fr for en, fr in zip(english, french) if re.fullmatch('[A-Z]', en) and en in french)
    return {en: french[i] if aligned else '' for i, en in enumerate(english)}


def words_of(name):
    """English text → French text of what is to translate."""
    return {en: fr for en, fr in _pairs(name).items() if en in LOCAL or (not t.without_words(fr, en) if fr else WORDS.search(en) and not CODE.fullmatch(en))}


def _numbers(lang, en, fr):
    """A text without words in the numbers of the language; where the French one is unknown, it is the English one rewritten."""
    fr = fr or re.sub(r'(?<=\d)\.(?=\d)', ',', re.sub(r'(?<=\d),(?=\d{3})', ' ', en))
    text = t.in_numbers_of(lang, fr, en)
    return re.sub(r'(?<=\d)%', ' %', text) if t.words(lang)['decimal'] == ',' else text


def own(lang, module):
    """English text → translation, as written for the pictures of this chapter."""
    path = t.FOLDER / lang / '_pictures' / f'{module}.json'
    return json.loads(path.read_text(encoding='utf-8')) if path.exists() else {}


@cache
def shared(lang):
    """Every text of a picture translated in this language, whatever its chapter."""
    paths = sorted((t.FOLDER / lang / '_pictures').glob('*.json'))
    return {en: text for path in paths for en, text in own(lang, path.stem).items()}


@lru_cache(maxsize=8)
def _senses(lang, module):
    """What this chapter calls things: in its pictures by English text, in its lesson by fingerprint of the French one."""
    drawings, lessons = {}, {}
    for name in t.kin(module):
        drawings |= own(lang, name)
        lessons |= t.own(lang, name)
    return drawings, lessons


def known(lang, module, en, fr):
    """The translation of a text of a picture: as its chapter says it, else as another chapter does."""
    drawn, written = _senses(lang, module)
    key = t.fingerprint(fr)
    return drawn.get(en) or written.get(key) or shared(lang).get(en) or t.memory(lang).get(key)


def keep(lang, module, added):
    if not added:
        return
    path = t.FOLDER / lang / '_pictures' / f'{module}.json'
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(own(lang, module) | added, ensure_ascii=False, indent=0) + '\n', encoding='utf-8', newline='\n')
    shared.cache_clear()
    _senses.cache_clear()


def width(text):
    """Approximate width in ems: a Chinese character is a square, a Latin letter about half of one."""
    return sum(1 if ord(char) > 0x2e7f else 0.3 if char in " .,;:'’|iIl()" else 0.75 if char.isupper() else 0.55 for char in text)


def room(en, fr):
    """The place that the picture leaves to a text: its French and its English fit there."""
    return max(width(en), width(fr))


def drawn(name):
    """The texts that are seen in the picture; the others describe it to those who cannot see it."""
    return {html.unescape(raw).strip() for _, tag, raw in TEXT.findall((ENGLISH / name).read_text(encoding='utf-8')) if tag in ('text', 'tspan')}


def translated(name, lang, module):
    """The picture in this language, or None while one of its texts has no translation."""
    pairs = _pairs(name)
    ready = {en: known(lang, module, en, fr) for en, fr in words_of(name).items()}
    if not all(ready.values()):
        return None

    def replace(match):
        opening, _, raw = match.groups()
        original = html.unescape(raw)
        text = original.strip()
        new = ready.get(text) or _numbers(lang, text, pairs[text])
        place = room(text, pairs[text])
        if width(new) > place * 1.02:
            opening = SIZE.sub(lambda size: f'{size[1]}{float(size[2]) * place / width(new):.1f}{size[3]}', opening)
        return opening + html.escape(original.replace(text, new), quote=False)

    return TEXT.sub(replace, (ENGLISH / name).read_text(encoding='utf-8'))


def generate(program, lang):
    """Write the translated pictures of a licence; return how many are done and how many stay in English."""
    folder = t.ILLUSTRATIONS / 'illustrations' / lang
    folder.mkdir(exist_ok=True)
    done = missing = 0
    for module, _, names in shown(program):
        for name in names:
            picture = translated(name, lang, module)
            if picture is None:
                missing += 1
                (folder / name).unlink(missing_ok=True)  # an outdated picture would contradict its lesson
            else:
                done += 1
                (folder / name).write_text(picture, encoding='utf-8', newline='\n')
    return done, missing
