"""Main diagram of each chapter, whatever the licence: one drawing function for French and English.

A chapter file stores the words (title, subtitle, alternative text); a function registered
here draws the picture. Every module of this package is loaded, so a new file is enough.
"""
import importlib
import pkgutil

from .board import Board

DIAGRAMS = {}


def diagram(module):
    """Register the drawing of a chapter: draw(board, t), where t(french, english) picks the words."""
    def register(draw):
        assert module not in DIAGRAMS, f'{module} is drawn twice'
        DIAGRAMS[module] = draw
        return draw
    return register


def render(module, illustration, lang='fr'):
    """Complete SVG document of a chapter diagram, from the texts stored in the chapter."""
    french = lang == 'fr'
    words = lambda key: illustration[key if french else key + '_en']
    # A picture shared by several licences shows the number of the chapter without any of their names.
    label = module.split('_', 1)[1] if illustration['src'].startswith('/illustrations/pro-') else module
    board = Board(label, words('title'), words('subtitle'), words('alt'))
    DIAGRAMS[module](board, lambda in_french, in_english: in_french if french else in_english)
    return board.finish()


for _info in pkgutil.iter_modules(__path__):
    if _info.name != 'board':
        importlib.import_module(f'{__name__}.{_info.name}')
