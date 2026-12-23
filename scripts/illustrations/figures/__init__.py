"""Exam figures described by data: render(kind, params, lang) returns a complete SVG document.

Chapter files store what a figure shows (a VOR set to 090°, a runway sign, a section of
airspace); this package alone knows how to draw it, in French and in English.
"""
import re
from html import escape
from . import aerodrome, graphs, hazard, ifr_charts, instruments, logic, navigation, plates, screens, systems, upper_air, weather
from .pen import CYAN, INK, MUTED, Pen, fit, words

_DRAW = {
    **{name: getattr(instruments, name) for name in ('vor', 'rbi', 'rmi', 'asi', 'altimeter', 'vsi', 'turn', 'attitude', 'heading')},
    **{name: getattr(aerodrome, name) for name in ('sign', 'marking', 'ground_signal', 'papi', 'circuit', 'marshal', 'light_gun', 'vac')},
    **{name: getattr(weather, name) for name in ('isobars', 'front', 'sigwx', 'temsi', 'wind_barb', 'wintem')},
    **{name: getattr(navigation, name) for name in ('xy', 'airspace', 'triangle', 'grid', 'map')},
    **{name: getattr(screens, name) for name in ('hsi', 'ils', 'pfd', 'nd', 'tcas')},
    **{name: getattr(ifr_charts, name) for name in ('holding', 'profile', 'iac', 'enroute', 'sidstar')},
    **{name: getattr(upper_air, name) for name in ('contour', 'swhigh')},
    'chain': graphs.chain,
    'system': systems.system,
    'logic': logic.logic,
    'hazard': hazard.hazard,
    'plate': plates.plate,
}
KINDS = (*_DRAW, 'panel')
STANDARD = {'sign', 'marking', 'ground_signal', 'papi', 'marshal', 'light_gun', 'sigwx', 'wind_barb', 'logic', 'hazard'}   # real signals and symbols, not invented data


def _panel(pen, params, t):
    """Several small figures with captions, for the course text."""
    items = params['items']
    columns = params.get('cols') or (len(items) if len(items) <= 3 else 2 if len(items) == 4 else 3)
    rows = -(-len(items) // columns)
    width, height = 1130 / columns, 610 / rows
    for i, item in enumerate(items):
        x, y = -565 + (i % columns + .5) * width, -305 + (i // columns + .5) * height
        inner = Pen()
        inner._ids = pen._ids + 100 * (i + 1)
        natural_w, natural_h = _DRAW[item['kind']](inner, item['params'], t)
        caption = t(item.get('caption', ''), item.get('caption_en', item.get('caption', '')))
        lines = _wrap(caption, max(14, int(width / 15)))
        size = min([26] + [fit(line, width - 20, 26) for line in lines])
        room = len(lines) * size * 1.25 + 12 if caption else 0
        scale = min((width - 24) / natural_w, (height - room - 10) / natural_h)
        with pen.group(f'translate({x:.1f} {y - room / 2:.1f}) scale({scale:.4f})'):
            pen.parts.extend(part for part in inner.parts if _readable(part, scale))
        top = y - room / 2 + natural_h * scale / 2 + size * .9
        for j, line in enumerate(lines):
            pen.text(x, top + j * size * 1.25, line, size, INK)
    return 1130, 620


def _readable(part, scale, smallest=15):
    """False for a text that the reduction of a panel makes illegible: the caption already says it."""
    size = re.match(r'<text [^>]*font-size="([\d.]+)"', part)
    return not size or float(size[1]) * scale >= smallest


def _wrap(text, width):
    lines = ['']
    for word in words(text):
        if lines[-1] and len(lines[-1]) + len(word) >= width:
            lines.append('')
        lines[-1] = f'{lines[-1]} {word}'.strip()
    return lines if lines != [''] else []


def render(kind, params, lang='fr', description=''):
    """Draw one figure, centred and scaled on the standard 1200 × 720 canvas."""
    french = lang == 'fr'
    t = lambda in_french, in_english: in_french if french else in_english
    pen = Pen()
    width, height = (_panel if kind == 'panel' else _DRAW[kind])(pen, params, t)
    scale = min(1140 / width, 646 / height)
    if kind == 'plate':
        heading = t('PLANCHE DE COURS', 'COURSE PLATE')
    elif source := params.get('source'):
        heading = escape(t(f'ANNEXE · D’APRÈS {source}', f'APPENDIX · AFTER {params.get("source_en", source)}').upper())
    elif {item['kind'] for item in params['items']} <= STANDARD if kind == 'panel' else kind in STANDARD:
        heading = t('ANNEXE · FIGURE D’ENTRAÎNEMENT', 'APPENDIX · TRAINING FIGURE')
    else:
        heading = t('ANNEXE · DONNÉES FICTIVES D’ENTRAÎNEMENT', 'APPENDIX · FICTITIOUS TRAINING DATA')
    return '\n'.join([
        f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="720" viewBox="0 0 1200 720" role="img" aria-labelledby="desc"><desc id="desc">{escape(description)}</desc>',
        '<defs><linearGradient id="bg" x2="1" y2="1"><stop stop-color="#10243d"/><stop offset="1" stop-color="#080f1e"/></linearGradient></defs>',
        '<rect width="1200" height="720" rx="24" fill="url(#bg)"/>',
        f'<text x="36" y="38" fill="{CYAN}" font-family="Segoe UI, Arial, sans-serif" font-size="17" font-weight="700">AEROPATH / {heading}</text>',
        f'<g transform="translate(600 380) scale({scale:.4f})">', *pen.parts, '</g></svg>'])
