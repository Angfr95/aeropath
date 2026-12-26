"""Translate the lessons into another language.

    python scripts/seed/translations.py state  zh            what is done, by licence
    python scripts/seed/translations.py export zh PPL_MET_009 work.txt    what is left to translate in a chapter
    python scripts/seed/translations.py import zh PPL_MET_009 answers.txt check and store the answers ("12<tab>text" lines)
    python scripts/seed/translations.py redo   zh PPL_MET_009 answers.txt the same, over texts already translated
    python scripts/seed/translations.py export zh PICTURES_PPL work.txt   the words of the pictures; import and redo likewise
    python scripts/seed/translations.py pictures zh PPL LAPL              write the translated pictures (then ppl_unit_variants.mjs)
    python scripts/seed/translations.py sql    zh PPL LAPL   write the database import

A new language is a folder content/i18n/<language> with its _words.json, and a line in the menu of the site.
"""
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
from shared import pictures
from shared import translations as t
from shared.content import chapters

PROGRAMS = ('PPL', 'LAPL', 'CPL', 'IR', 'ATPL')


def chapter(module):
    program = module.split('_')[0]
    return next(data for _, data in chapters(program) if data['metadata']['module_id'] == module)


def unsaid(texts, module, original):
    """Without what a LAPL chapter only repeats from its PPL one: a copy would miss the corrections of the original."""
    return texts if t.origin(module) == module else {key: text for key, text in texts.items() if original.get(key) != text}


def picture_words(group):
    """The texts of the pictures of a licence, a subject or a chapter (PICTURES_PPL_MET): (chapter, picture, English, French).

    A text is asked once a chapter; its number is its place in this list.
    """
    prefix, rows, seen = group.removeprefix('PICTURES_'), [], set()
    for module, _, names in pictures.shown(prefix.split('_')[0]):
        if f'{module}_'.startswith(f'{prefix}_'):
            for name in names:
                for en, fr in pictures.words_of(name).items():
                    if (module, en) not in seen:
                        seen.add((module, en))
                        rows.append((module, name, en, fr))
    return rows


def picture_export(lang, group, path):
    rows, titles, lines, last, asked = picture_words(group), {}, [], None, {}
    for module, title, _ in pictures.shown(group.split('_')[1]):
        titles[module] = title
    for number, (module, name, en, fr) in enumerate(rows, 1):
        if name != last:
            last, seen = name, pictures.drawn(name)
            lines.append(f'\n===== {name} — {module}, {titles[module]} =====')
        place = f' (place : {pictures.room(en, fr):.0f})' if en in seen else ' (description)'
        text = pictures.known(lang, module, en, fr)
        if text or en in asked:
            lines.append(f'(={number}){place} {text or f"comme le n° {asked[en]}"}   ← FR {fr or en}')
        else:
            asked[en] = number
            lines.append(f'{number}{place}\nFR {fr or "(voir EN)"}\nEN {en}')
    Path(path).write_text('\n'.join(lines) + '\n', encoding='utf-8', newline='\n')
    print(f'{group}: {len(asked)} texts to translate')


def picture_store(lang, group, path, again):
    rows, added, wrong = picture_words(group), {}, 0
    for line in Path(path).read_text(encoding='utf-8-sig').splitlines():
        number, _, text = line.partition('\t')
        if not number.strip().isdigit() or not 0 < int(number) <= len(rows):
            continue
        module, name, en, fr = rows[int(number) - 1]
        text = text.strip()
        if en in pictures.own(lang, module) and not again:
            continue
        if found := t.mistakes(fr or en, en, text, lang):
            wrong += 1
            print(f'{number}: {" ; ".join(found)}')
            continue
        added.setdefault(module, {})[en] = text
        size = pictures.room(en, fr) / pictures.width(text)
        if size < 0.75 and en in pictures.drawn(name):
            print(f'{number}: long, il sera écrit à {size:.0%} de sa taille : {text}')
    for module, texts in added.items():
        pictures.keep(lang, module, texts)
    said = [pictures.known(lang, module, en, fr) for module, _, en, fr in rows]
    remaining = [n for n, text in enumerate(said, 1) if not text]
    if not remaining:  # its shared words can no longer change under it
        for module in dict.fromkeys(row[0] for row in rows):
            texts = {en: text for (owner, _, en, _), text in zip(rows, said) if owner == module}
            pictures.keep(lang, module, unsaid(texts, module, pictures.own(lang, t.origin(module))))
    print(f'{group}: {sum(map(len, added.values()))} stored, {wrong} refused, {len(remaining)} left' + (f' ({", ".join(map(str, remaining[:40]))})' if remaining else ''))
    return not wrong and not remaining


def left(lang, module, again=False):
    """The untranslated texts of a chapter (all of them with again), numbered by their place, which never changes."""
    known = {} if again else t.memory(lang)
    return {n: pair for n, pair in enumerate(t.pieces_of(chapter(module)).items(), 1) if t.fingerprint(pair[0]) not in known}


def export(lang, module, path):
    if module.startswith('PICTURES_'):
        return picture_export(lang, module, path)
    rest, known, own = left(lang, module), t.memory(lang, module), t.own(lang, module)
    lines, title, shown = [], None, set()
    for place, role, fr, en, number in t.reading(chapter(module)):
        if place != title:
            title = place
            lines.append(f'\n===== {place} =====')
        mark = '' if role == 'text' else f' ({role})'
        if number is None:
            if not re.fullmatch(r'[-: ]+', fr):
                lines.append(f'={mark} {t.in_numbers_of(lang, fr, en)}')
        elif number in rest and number not in shown:
            lines.append(f'{number}{mark}\nFR {fr}\nEN {en}')
        else:
            key = t.fingerprint(fr)  # a text of another chapter is shown with its French: its sense may not be the one of here
            lines.append(f'(={number}){mark} {known.get(key) or fr[:60]}' + (f'   ← ailleurs, FR {fr[:90]}' if key in known and key not in own else ''))
        shown.add(number)
    Path(path).write_text('\n'.join(lines) + '\n', encoding='utf-8', newline='\n')
    print(f'{module}: {len(rest)} texts to translate')


def keep(lang, module, added):
    """Write translations with their chapter; another chapter keeps its own sense of the same word."""
    if added:
        (t.FOLDER / lang / f'{module}.json').write_text(json.dumps(t.own(lang, module) | added, ensure_ascii=False, indent=0) + '\n', encoding='utf-8', newline='\n')
    t.memory.cache_clear()


def store(lang, module, path, again=False):
    if module.startswith('PICTURES_'):
        return picture_store(lang, module, path, again)
    own = t.own(lang, module)
    rest, wrong, added = left(lang, module, again=True), {}, {}
    for line in Path(path).read_text(encoding='utf-8-sig').splitlines():
        if not line.strip():
            continue
        number, _, text = line.partition('\t')
        if not number.strip().isdigit():
            wrong[line[:60]] = ['ligne sans numéro ni tabulation']
        elif int(number) in rest:
            fr, en = rest[int(number)]
            if t.fingerprint(fr) in own and not again:  # an older file read twice must not undo a correction: that is what redo is for
                continue
            if found := t.mistakes(fr, en, text.strip(), lang):
                wrong[number] = found
            else:
                added[t.fingerprint(fr)] = text.strip()
    keep(lang, module, added)
    for number, found in wrong.items():
        print(f'{number}: {" ; ".join(found)}')
    same = []
    for index, q in enumerate(chapter(module)['questions'], 1):
        try:
            t.question_parts(q, lang, module)
        except t.Missing:
            pass
        except AssertionError as error:
            same.append(f'question {index}: {error}')
    print('\n'.join(same))
    remaining = left(lang, module)
    if not remaining:  # its shared words can no longer change under it
        known = t.memory(lang, module)
        texts = {key: known[key] for key in map(t.fingerprint, t.pieces_of(chapter(module)))}
        keep(lang, module, unsaid(texts, module, t.own(lang, t.origin(module))))
    print(f'{module}: {len(added)} stored, {len(wrong)} refused, {len(remaining)} left' + (f' ({", ".join(map(str, list(remaining)[:40]))})' if remaining else ''))
    return not wrong and not same and not remaining


def state(lang, *programs):
    for program in programs or PROGRAMS:
        every = [data for _, data in chapters(program)]
        pieces = [t.pieces_of(data) for data in every]
        known = t.memory(lang)
        done = [all(t.fingerprint(fr) in known for fr in texts) for texts in pieces]
        todo = {fr for texts in pieces for fr in texts if t.fingerprint(fr) not in known}
        print(f'{program}: {sum(done)}/{len(done)} chapters, {sum(map(len, todo))} characters left')


def main(command, lang, *rest):
    if command == 'export':
        export(lang, *rest)
    elif command == 'import':
        sys.exit(0 if store(lang, *rest) else 1)
    elif command == 'redo':
        sys.exit(0 if store(lang, *rest, again=True) else 1)
    elif command == 'pictures':
        for program in rest:
            done, missing = pictures.generate(program, lang)
            print(f'{program} {lang}: {done} pictures translated, {missing} left in English')
    elif command == 'sql':
        for program in rest:
            done, missing = t.generate_translations(program, lang)
            print(f'{program} {lang}: {dict(done)} translated, {dict(missing)} left in English')
    else:
        state(lang, *rest)


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    if len(sys.argv) < 3 or sys.argv[1] not in ('state', 'export', 'import', 'redo', 'pictures', 'sql'):
        sys.exit(__doc__)
    main(*sys.argv[1:])
