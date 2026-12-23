"""Shared SVG primitives for licence teaching diagrams."""
import textwrap
import math
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ASSETS = ROOT / 'web/frontend-react/public/illustrations'
CYAN, AMBER, PURPLE = '#58dfed', '#ffcd70', '#bbabff'
WHITE, MUTED, RED, PANEL = '#edf5ff', '#a9bdd3', '#ff8e9c', '#14253b'


class SVG:
    def __init__(self, module, title, subtitle, description, program="PPL"):
        self.parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="720" viewBox="0 0 1200 720" role="img" aria-labelledby="title desc"><title id="title">{escape(title)}</title><desc id="desc">{escape(description)}</desc>',
                      '<defs><linearGradient id="bg" x2="1" y2="1"><stop stop-color="#10243d"/><stop offset="1" stop-color="#080f1e"/></linearGradient></defs>']
        self.rect(0, 0, 1200, 720, 'url(#bg)', radius=24)
        self.text(42, 45, f'AEROPATH / {program} / COMPRENDRE EN IMAGE', 14, CYAN, weight=700)
        self.text(42, 96, title, 34, WHITE, weight=700)
        self.text(42, 135, subtitle, 19, MUTED)
        self.rect(32, 170, 1136, 450, PANEL, '#2b415d', 20)
        self.text(42, 668, module, 14, CYAN, weight=700)

    def rect(self, x, y, w, h, fill, stroke='none', radius=0):
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}" stroke="{stroke}"/>')

    def text(self, x, y, text, size=20, color=WHITE, anchor='start', weight=400):
        self.parts.append(f'<text x="{x}" y="{y}" fill="{color}" font-family="Segoe UI, Arial, sans-serif" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{escape(str(text))}</text>')

    def wrap(self, x, y, text, width=270, size=20, color=MUTED, line=29, weight=400):
        lines = textwrap.wrap(text, max(8, int(width / (size * .55))), break_long_words=False)
        for i, value in enumerate(lines):
            self.text(x, y + i * line, value, size, color, weight=weight)
        return y + len(lines) * line

    def line(self, x1, y1, x2, y2, color=MUTED, width=2, dashed=False):
        self.parts.append(f'<path d="M{x1} {y1}L{x2} {y2}" fill="none" stroke="{color}" stroke-width="{width}"'+(' stroke-dasharray="7 7"' if dashed else '')+'/>')

    def path(self, d, fill='none', stroke=CYAN, width=3, opacity=1):
        self.parts.append(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" stroke-linejoin="round" opacity="{opacity}"/>')

    def circle(self, x, y, r, fill=PANEL, stroke=CYAN, width=2):
        self.parts.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>')

    def arrow(self, x1, y1, x2, y2, color=CYAN, width=4):
        self.line(x1, y1, x2, y2, color, width)
        a = math.atan2(y2-y1, x2-x1)
        points = [(x2, y2), (x2-15*math.cos(a-.45), y2-15*math.sin(a-.45)), (x2-15*math.cos(a+.45), y2-15*math.sin(a+.45))]
        self.path('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in points)+'Z', color, color, 1)

    def plane(self, x, y, scale=1, rotation=0, color=WHITE):
        self.parts.append(f'<g transform="translate({x} {y}) rotate({rotation}) scale({scale})">')
        self.path('M0-80C-12-74-13-45-10-20L-85 17-85 30-10 15-6 58-30 75-30 83 0 74 30 83 30 75 6 58 10 15 85 30 85 17 10-20C13-45 12-74 0-80Z', color, '#7895b3', 2)
        self.path('M-6-42Q0-51 6-42L6-25H-6Z', '#18324c', '#18324c', 1)
        self.parts.append('</g>')

    def finish(self):
        return '\n'.join(self.parts+['</svg>'])
