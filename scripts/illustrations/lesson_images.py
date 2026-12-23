"""Draw the exam figures and chapter diagrams described by the chapter files of PPL, IR, CPL and ATPL.

Standard library only. Run from any directory, then ppl_unit_variants.mjs for the other
unit systems. Only SVG files are written.
"""
import json
import xml.etree.ElementTree as ET

import chapters
import figures
from svg_common import ASSETS, ROOT


def pictures(lesson):
    """Every picture owned by a chapter: (path below the illustrations folder, SVG text)."""
    for figure in lesson.get('figures', []):
        name = figure['src'].rsplit('/', 1)[1]
        yield name, figures.render(figure['kind'], figure['params'], 'fr', figure['alt'])
        yield 'en/' + name, figures.render(figure['kind'], figure['params'], 'en', figure['alt_en'])
    module, illustration = lesson['metadata']['module_id'], lesson['metadata']['illustration']
    if 'title' in illustration:
        name = illustration['src'].rsplit('/', 1)[1]
        yield name, chapters.render(module, illustration, 'fr')
        yield 'en/' + name, chapters.render(module, illustration, 'en')


def main():
    count = 0
    for licence in ('ppl', 'ir', 'cpl', 'atpl'):  # lapl_illustrations.py copies the PPL pictures for the LAPL
        for path in sorted((ROOT / 'content/fr' / licence).rglob('*.json')):
            for name, svg in pictures(json.loads(path.read_text(encoding='utf-8'))):
                ET.fromstring(svg)
                (ASSETS / name).write_text(svg + '\n', encoding='utf-8', newline='\n')
                count += 1
    print(f'{count} SVG files drawn from the chapters.')


if __name__ == '__main__':
    main()
