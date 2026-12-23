"""Write a per-licence inventory from the actual authored chapters."""
import json
from collections import defaultdict
from .content import ROOT, CATEGORIES, chapters as authored, stable_id


def objectives(program):
    """Learning objectives of a professional licence: taught by its chapters, required by its syllabus."""
    listed=json.loads((ROOT/'scripts/seed/professional_syllabus.json').read_text(encoding='utf-8'))['objectives']
    required={o for licences,ids in listed.items() if program in licences.split() for o in ids}
    taught={o for _,data in authored(program) for c in data['concepts'] for o in c.get('objectives',[])}
    return len(required&taught),len(required)


def write_catalogue(program):
    sections=defaultdict(list)
    for folder,data in authored(program):
        meta=data['metadata']
        module=meta['module_id']
        sections[meta['exam_subject']].append({
            'module':module,'title':meta['chapter_title'],'category':CATEGORIES[folder],
            'lesson_id':stable_id('lesson-'+program+'-'+module),
            'questions':len(data['questions']),
            'exam_mcq':sum('exam-mcq' in q['tags'] for q in data['questions']),
            'objectives':[c['title'] for c in data['concepts']],
            'official_subject_format':meta.get('official_subject_format'),
            'sources':meta['sources'],
        })
    chapters=[c for cs in sections.values() for c in cs]
    sizes=sorted({c['questions'] for c in chapters})
    total=sum(c['questions'] for c in chapters);mcq=sum(c['exam_mcq'] for c in chapters)
    # The LAPL(A) shares the PPL(A) syllabus: its coverage is the one counted by ppl_exam_index.py.
    shared=json.loads((ROOT/'docs/ppl-syllabus-index.json').read_text(encoding='utf-8')) if program=='LAPL' else {}
    covered=len(shared['syllabus']) if shared.get('syllabus') and not shared['missing_headings'] else 0
    taught,required=objectives(program)
    report=dict(program=program,coverage=f'{covered} of {covered} syllabus headings' if covered else f'{taught} of {required} learning objectives',lessons=len(chapters),questions=total,
                exam_mcq=mcq,revision_questions=total-mcq,sections=dict(sections))
    directory=ROOT/'docs/licences'
    (directory/(program.lower()+'-syllabus-index.json')).write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    text=f'# {program}(A) — cours disponibles\n\n'
    text+=f'**{len(chapters)} chapitres, {total} questions**, en français et en anglais, avec SVG et variantes d’unités.\n\n'
    text+=f'{mcq} QCM à quatre choix sont marqués pour le format examen ; {total-mcq} questions sont réservées à la révision. ' + ('Chaque chapitre comporte ' + str(sizes[0]) + ' questions.' if len(sizes)==1 else 'Les chapitres comportent de ' + str(sizes[0]) + ' à ' + str(sizes[-1]) + ' questions.') + '\n\n'
    if program=='LAPL':
        text+=f'Le parcours reprend les {len(chapters)} chapitres du programme théorique commun PPL/LAPL, avec des identifiants et un suivi LAPL distincts. Les passages qui comparent les licences conservent leurs désignations et exigences propres. Les vrai/faux restent des exercices de révision.\n\n'
    if covered:
        text+=f'Les {covered} rubriques du programme commun PPL/LAPL sont enseignées et interrogées. Une rubrique traitée n’est pas une rubrique certifiée : la relecture par un instructeur reste à faire. Les épreuves blanches, au format des neuf matières, sont servies par `/api/lapl/exam-papers`.\n\n'
    else:
        text+=f'{taught} des {required} objectifs d’apprentissage du programme AESA {program}(A) sont enseignés (`scripts/seed/professional_syllabus.json`). Un objectif enseigné n’est pas un objectif certifié : la relecture par un instructeur reste à faire.\n\n'
    for section, items in sorted(sections.items()):
        text+=f'## Matière {section}\n\n'
        for c in items:
            url=f'http://localhost:3000/lessons/{program}/{c["category"]}/{c["lesson_id"]}'
            text+=f'### [{c["title"]}]({url})\n\n'
            text+=f'`{c["module"]}` — {c["questions"]} questions, dont {c["exam_mcq"]} à quatre choix.\n\n'
            text+='Objectifs : '+', '.join(c['objectives'])+'.\n\n'
        fmt=next((c['official_subject_format'] for c in items if c['official_subject_format']),None)
        if fmt:
            text+=f'Format de la matière dans le [tableau EASA cité]({fmt["source"]}) : {fmt["questions"]} questions / {fmt["minutes"]} minutes, seuil {fmt["pass_percent"]} %. Le tableau public consulté affiche l’édition août 2023 ; les conditions d’inscription sont à vérifier auprès de l’autorité.\n\n'
    text+='## Sources\n\n'
    sources={s['url']:s['title'] for c in chapters for s in c['sources']}
    for url,title in sources.items():text+=f'- [{title}]({url})\n'
    text+=f'\n## Régénération\n\n```text\npython scripts/seed/{program.lower()}_content.py\npython scripts/illustrations/{"lapl_illustrations" if program=="LAPL" else "lesson_images"}.py\nnode scripts/illustrations/ppl_unit_variants.mjs\n```\n\n'
    if program!='LAPL':
        text+=f'`lesson_images.py` dessine le schéma de chaque chapitre (`scripts/illustrations/chapters/`). Les annexes des questions ont leur propre script dans `scripts/illustrations/` : `{program.lower()}_*_pedagogy.py`, `communications_radio_log.py`, `mass_balance_method.py` et `reviewed_chapter_diagrams.py`.\n\n'
    text+=f'Les chapitres sont rangés par matière dans `content/fr/{program.lower()}` et leurs auteurs dans `scripts/seed/{program.lower()}`. Import transactionnel : `scripts/seed/{program.lower()}_content.sql`. Le changement d’unités ou de langue ne modifie pas le cadre France / EASA.\n'
    (directory/(program.lower()+'.md')).write_text(text,encoding='utf-8')
