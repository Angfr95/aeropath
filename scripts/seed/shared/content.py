"""Validate licence content and generate non-destructive SQL imports."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CATEGORIES = {
    'air_law': 'airlaw', 'aircraft_general': 'aircraft_general',
    'meteo': 'meteorology', 'navigation': 'navigation',
    'operational_procedures': 'operational_procedures',
    'principles_of_flight': 'principles_of_flight',
    'human_performance': 'human_performance', 'communications': 'communications',
    'flight_planning': 'flight_planning', 'mass_and_balance': 'mass_and_balance',
    'performance': 'performance', 'instrumentation': 'instrumentation',
    'emergency': 'emergency', 'radio_procedure': 'radio_procedure',
}

def stable_id(seed):
    # Same hash as the former Go seed generator: keeps the identifiers already stored in production.
    value = 0
    for char in seed:
        value = (value * 31 + ord(char)) & 0x7fffffff
    return f'{value:08x}-0000-4000-8000-{value:012x}'

def lesson_id(program, module):
    return stable_id('lesson-' + program + '-' + module)

def question_id(module, q, index):
    return stable_id(f'q-{module}-{q["concept_id"]}-{index}')

FRENCH = {
    'objective': 'Objectif :', 'references': 'Références', 'reference': '{title}',
    'draft': '**Support de révision {program}(A).** À faire valider par votre instructeur. Pour un vol réel, utiliser le manuel de l’avion et les publications en vigueur. Les exemples chiffrés sont pédagogiques.',
}
ENGLISH = {
    'objective': 'Objective:', 'references': 'References', 'reference': 'Reference {n}',
    'draft': '**{program}(A) revision material.** To be reviewed by your instructor. For an actual flight, use the aircraft manual and current publications. Numerical examples are for training.',
}

def lesson_text(words, objective, sections, meta, program):
    """A lesson as it is read: objective, (title, content) sections, references, and the notice of a draft."""
    parts = [f'**{words["objective"]}** {objective}'] if objective else []
    parts += [f'## {title}\n\n{content}' for title, content in sections]
    if meta.get('sources'):
        parts += ['## ' + words['references'], '\n'.join(
            f'- [{words["reference"].format(title=s["title"], n=n)}]({s["url"]})' for n, s in enumerate(meta['sources'], 1))]
    if meta.get('content_status') == 'draft':
        parts.append(words['draft'].format(program=program))
    return '\n\n'.join(parts)

def lesson_order(meta):
    """Place of a lesson in its category: the teaching order when there is one, else the chapter number."""
    return meta.get('teaching_order', int(meta['module_id'].rsplit('_', 1)[1]))

def for_licence(data, program):
    """A shared chapter as one of its licences sees it: own identifiers, exam tags only on the questions of its syllabus."""
    meta = data['metadata']
    master = meta['program']

    def rename(value):
        return value.replace(master + '_', program + '_', 1)

    def tags(listed):
        return [program if tag == master else tag for tag in listed]

    def adapted(q):
        listed = tags(q['tags'])
        if program not in q['licences']:
            listed = [tag for tag in listed if not tag.startswith('exam-')]
        return {**q, 'concept_id': rename(q['concept_id']), 'tags': listed}

    return {**data,
            'metadata': {**meta, 'module_id': rename(meta['module_id']), 'program': program, 'tags': tags(meta['tags']),
                         'scope': meta['scope'].replace(master + '(A)', program + '(A)')},
            'concepts': [{**c, 'concept_id': rename(c['concept_id']), 'tags': tags(c['tags'])} for c in data['concepts']],
            'questions': [adapted(q) for q in data['questions']]}

def chapters(program):
    """Every chapter of a licence, with its folder. The shared ones are written once, under ATPL, and name their licences."""
    found = {}
    for owner in dict.fromkeys((program, 'ATPL') if program in {'CPL', 'IR'} else (program,)):
        for path in (ROOT / 'content/fr' / owner.lower()).rglob('*.json'):
            data = json.loads(path.read_text(encoding='utf-8'))
            meta = data['metadata']
            assert meta['program'] == owner, path
            if 'licences' in meta:
                if program not in meta['licences']:
                    continue
                data = for_licence(data, program)
            elif owner != program:
                continue
            place = (path.parent.name, path.name.replace(owner + '_', program + '_', 1))
            assert place not in found, f'Duplicate chapter: {program} {place}'
            found[place] = data
    return [(folder, found[folder, name]) for folder, name in sorted(found)]

def sql(value):
    if isinstance(value, (list, dict)):
        value = json.dumps(value, ensure_ascii=False)
    if isinstance(value, int):
        return str(value)
    return "'" + str(value).replace("'", "''") + "'"

def upsert(table, fields):
    names = list(fields)
    return (f'INSERT INTO {table} ({", ".join(names)}) VALUES\n('
            + ', '.join(sql(fields[k]) for k in names)
            + ')\nON CONFLICT (id) DO UPDATE SET '
            + ', '.join(f'{k} = EXCLUDED.{k}' for k in names if k != 'id') + ';\n')

def generate(program='PPL'):
    assert program in {'PPL', 'LAPL', 'CPL', 'ATPL', 'IR'}, program
    statements = [f'-- {program} content only. Preserves accounts, progress and answer history.\nBEGIN;\nSET LOCAL standard_conforming_strings = on;\n']
    ids, modules, question_count = set(), [], 0
    for folder, data in chapters(program):
        meta, concepts, questions = data['metadata'], data['concepts'], data['questions']
        module = meta['module_id']
        assert concepts and len(questions) >= 15, f'At least fifteen questions required: {module}'
        assert len({q['question'].strip().casefold() for q in questions}) == len(questions), f'Duplicate question text: {module}'
        category = CATEGORIES[folder]
        identifier = lesson_id(program, module)
        assert identifier not in ids, f'Duplicate lesson: {module}'
        ids.add(identifier)
        concept_ids = {c['concept_id'] for c in concepts}
        assert len(concept_ids) == len(concepts), module
        assert all(c.get('content', '').strip() for c in concepts), module
        assert all(c.get('title_en') and c.get('content_en') for c in concepts), (module, 'missing English concept')
        content = lesson_text(FRENCH, meta.get('learning_objective'), [(c['title'], c['content']) for c in concepts], meta, program)
        content_en = lesson_text(ENGLISH, meta.get('learning_objective_en'), [(c['title_en'], c['content_en']) for c in concepts], meta, program)
        difficulty = {'beginner': 1, 'intermediate': 2, 'advanced': 3}.get(meta['difficulty'], 1)
        statements.append(upsert('lessons', dict(id=identifier, license=program, category=category, theme=category, title_fr=meta['chapter_title'], title_en=meta['chapter_title_en'], content_fr=content, content_en=content_en, difficulty=difficulty, order_index=lesson_order(meta), level=1, duration_minutes=meta['estimated_duration_minutes'], tags=meta.get('tags', []), learning_objectives=[meta['learning_objective']] if meta.get('learning_objective') else [])))
        for index, q in enumerate(questions):
            assert q['concept_id'] in concept_ids, module
            assert 2 <= len(q['options']) <= 4 and len(set(q['options'])) == len(q['options']), (module, index)
            if program != 'PPL':
                revision = program == 'LAPL' and q.get('practice_format') == 'true_false_revision' and len(q['options']) == 2 and 'exam-mcq' not in q.get('tags', [])
                assert (len(q['options']) == 4 or revision) and q.get('syllabus_reference') and q.get('source_references'), (module, index, 'exam format and references required')
            assert q['correct_answer'] in q['options'], (module, index, 'answer missing from options')
            if q.get('practice_format') == 'true_false_revision':
                assert q['options'] == ['Vrai', 'Faux'], (module, index, 'truth choices must not reveal the answer')
                assert q['options_en'] == ['True', 'False'], (module, index, 'truth values must align across languages')
            assert q['question'].strip() and q['explanation'].strip(), (module, index)
            assert q.get('question_en') and q.get('explanation_en'), (module, index, 'missing English text')
            assert len(q.get('options_en', [])) == len(q['options']), (module, index, 'English option alignment')
            assert len(set(q['options_en'])) == len(q['options_en']), (module, index, 'duplicate English options')
            question = question_id(module, q, index)
            assert question not in ids, f'Duplicate question: {module}/{index}'
            ids.add(question)
            statements.append(upsert('questions', dict(id=question, lesson_id=identifier, license=program, category=category, theme=category, subtopic=q.get('concept_title', '')[:100], difficulty=q['level'], level=q['level'], question_fr=q['question'], question_en=q.get('question_en', ''), options=q['options'], options_en=q['options_en'], answer_key=q['correct_answer'], explanation_fr=q['explanation'], explanation_en=q.get('explanation_en', ''), tags=q.get('tags', []))))
            question_count += 1
        modules.append((module, identifier, category, len(questions)))
    statements.append('COMMIT;\n')
    assert modules, f'No authored lessons for {program}'
    (ROOT / 'scripts/seed' / (program.lower() + '_content.sql')).write_text('\n'.join(statements), encoding='utf-8')
    print(f'Validated {len(modules)} lessons, {question_count} questions; SQL generated without DELETE or TRUNCATE.')
    for module, identifier, category, count in modules:
        if module == 'PPL_AC_007':
            print(f'Flight controls: http://localhost:3000/lessons/PPL/{category}/{identifier}')
