"""SVG drawing primitives in natural units, with the origin at the centre of a figure."""
import math
import re
from contextlib import contextmanager
from html import escape

INK, MUTED = '#f1f5fa', '#a9bdd3'
CYAN, AMBER, PURPLE, RED, GREEN = '#58dfed', '#ffcd70', '#bbabff', '#ff6b7c', '#5fd38a'
PAPER, DARK, GREY = '#f8f5ea', '#16202b', '#5b6672'
FONT = 'Segoe UI, Arial, sans-serif'
_TOGETHER = re.compile(r'(?<=\d) (?=(?:°C|ft|kt|NM|km|hPa|kg|m|L|min|h|s|V|A|%)(?![\w/])|\d{3}(?!\d))')


def polar(radius, degrees):
    """Point at a clockwise angle from the top, as on a dial or a compass."""
    angle = math.radians(degrees)
    return radius * math.sin(angle), -radius * math.cos(angle)


class Pen:
    def __init__(self):
        self.parts, self._ids = [], 0

    def uid(self, prefix):
        self._ids += 1
        return f'{prefix}{self._ids}'

    def add(self, markup):
        self.parts.append(markup)

    def rect(self, x, y, w, h, fill='none', stroke='none', width=2, radius=0, opacity=1):
        self.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{radius}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" opacity="{opacity}"/>')

    def text(self, x, y, value, size=28, color=INK, anchor='middle', weight=400, turn=0, halo=None):
        """The point (x, y) is the vertical middle of the text."""
        spin = f' transform="rotate({turn:.1f} {x:.1f} {y:.1f})"' if turn else ''
        edge = f' stroke="{halo}" stroke-width="{size * .22:.1f}" stroke-linejoin="round" paint-order="stroke"' if halo else ''
        self.add(f'<text x="{x:.1f}" y="{y + size * .35:.1f}" fill="{color}" font-family="{FONT}" font-size="{size:.1f}" font-weight="{weight}" text-anchor="{anchor}"{edge}{spin}>{escape(str(value))}</text>')

    def lines(self, x, y, values, size=26, color=INK, anchor='middle', weight=400, gap=1.3, halo=None):
        for i, value in enumerate(values):
            self.text(x, y + (i - (len(values) - 1) / 2) * size * gap, value, size, color, anchor, weight, halo=halo)

    def path(self, d, fill='none', stroke='none', width=3, dash=None, opacity=1, cap='round'):
        dashes = f' stroke-dasharray="{dash}"' if dash else ''
        self.add(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" stroke-linejoin="round" stroke-linecap="{cap}" opacity="{opacity}"{dashes}/>')

    def line(self, x1, y1, x2, y2, color=INK, width=3, dash=None, cap='round'):
        self.path(f'M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}', stroke=color, width=width, dash=dash, cap=cap)

    def poly(self, points, fill='none', stroke='none', width=3, closed=True, dash=None, opacity=1):
        self.path('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in points) + ('Z' if closed else ''), fill, stroke, width, dash, opacity)

    def circle(self, x, y, r, fill='none', stroke='none', width=2, opacity=1):
        self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" opacity="{opacity}"/>')

    def arc(self, radius, start, end, color, width):
        """Dial arc, clockwise from start to end in degrees from the top."""
        (x1, y1), (x2, y2) = polar(radius, start), polar(radius, end)
        self.path(f'M{x1:.1f} {y1:.1f}A{radius} {radius} 0 {int(end - start > 180)} 1 {x2:.1f} {y2:.1f}', stroke=color, width=width, cap='butt')

    def arrow(self, x1, y1, x2, y2, color=CYAN, width=5, heads=1, size=18, at_end=True):
        """Arrowheads sit at the end, or spread around the middle of a navigation vector."""
        angle, length = math.atan2(y2 - y1, x2 - x1), math.hypot(x2 - x1, y2 - y1)
        tip = length if at_end else length / 2 + heads * size * .75
        stop = length - size * .7 if at_end else length
        self.line(x1, y1, x1 + stop * math.cos(angle), y1 + stop * math.sin(angle), color, width, cap='butt')
        for i in range(heads):
            reach = tip - i * size * 1.1
            x, y = x1 + reach * math.cos(angle), y1 + reach * math.sin(angle)
            self.poly([(x, y)] + [(x - size * math.cos(angle + side), y - size * math.sin(angle + side)) for side in (.42, -.42)], color)

    def marker(self, x, y, letter, color=AMBER, ink=DARK, r=22):
        """Lettered point used by a question; a longer label widens the badge."""
        size = r * 1.25 if len(letter) == 1 else r * 1.05
        half = max(r, len(letter) * size * .34 + r * .45)
        if half > r:
            self.rect(x - half, y - r, 2 * half, 2 * r, color, ink, 2.5, radius=r)
        else:
            self.circle(x, y, r, color, ink, 2.5)
        self.text(x, y, letter, size, ink, weight=700)

    def aeroplane(self, x, y, scale=1, turn=0, color=INK):
        """Plan view, nose up when turn is zero."""
        self.add(f'<path transform="translate({x:.1f} {y:.1f}) rotate({turn:.1f}) scale({scale})" fill="{color}" d="M0-80C-12-74-13-45-10-20L-85 17-85 30-10 15-6 58-30 75-30 83 0 74 30 83 30 75 6 58 10 15 85 30 85 17 10-20C13-45 12-74 0-80Z"/>')

    @contextmanager
    def group(self, transform='', clip=None):
        attributes = (f' transform="{transform}"' if transform else '') + (f' clip-path="url(#{clip})"' if clip else '')
        self.add(f'<g{attributes}>')
        yield
        self.add('</g>')

    def clip(self, markup):
        name = self.uid('clip')
        self.add(f'<defs><clipPath id="{name}">{markup}</clipPath></defs>')
        return name

    def hatch(self, color, width=4, step=14, angle=45):
        name = self.uid('hatch')
        self.add(f'<defs><pattern id="{name}" width="{step}" height="{step}" patternUnits="userSpaceOnUse" patternTransform="rotate({angle})"><rect width="{width}" height="{step}" fill="{color}"/></pattern></defs>')
        return f'url(#{name})'


def smooth(points):
    """Catmull-Rom curve through the points: the part of an SVG path that follows its first M."""
    padded = [points[0]] + list(points) + [points[-1]]
    return ''.join(f'C{b[0] + (c[0] - a[0]) / 6:.1f} {b[1] + (c[1] - a[1]) / 6:.1f} {c[0] - (e[0] - b[0]) / 6:.1f} {c[1] - (e[1] - b[1]) / 6:.1f} {c[0]:.1f} {c[1]:.1f}'
                   for a, b, c, e in zip(padded, padded[1:], padded[2:], padded[3:]))


def words(text):
    """Words of a label that may start a new line: a number keeps its unit and its thousands."""
    return [word.replace('\u00a0', ' ') for word in _TOGETHER.sub('\u00a0', text).split(' ') if word]


def fit(text, width, size, smallest=16):
    """Largest font size at which a line of text stays inside a width."""
    return max(smallest, min(size, width / max(1, len(str(text)) * .56)))
