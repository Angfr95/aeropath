"""Drawing sheet of a chapter diagram: 1200 × 720 pixels, origin at the top left.

The header takes the first 120 pixels; the free area goes from (30, 130) to (1170, 700).
Text is centred on its point (see Pen.text) and never smaller than 22 pixels, because the
sheet is mostly read on a phone.
"""
import math
from html import escape

from figures import _DRAW
from figures.pen import AMBER, CYAN, DARK, GREEN, GREY, INK, MUTED, PAPER, PURPLE, RED, Pen, fit, polar, smooth

SMALLEST = 22
PANEL, EDGE, GROUND, SKY = '#14253b', '#35506f', '#4a5a37', '#173a5c'
BLUE, ORANGE = '#4a8ff0', '#ff9f5a'


def section(along, camber=.04, thick=.13):
    """Lower and upper heights of an aerofoil, in chords, at a fraction of the chord from the nose."""
    half = 5 * thick * (.2969 * math.sqrt(along) - .126 * along - .3516 * along ** 2 + .2843 * along ** 3 - .1036 * along ** 4)
    mean = camber / .16 * (.8 * along - along * along) if along < .4 else camber / .36 * (.2 + .8 * along - along * along)
    return mean - half, mean + half


class Board(Pen):
    def __init__(self, module, title, subtitle, description):
        super().__init__()
        self.head = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="720" viewBox="0 0 1200 720" role="img" aria-labelledby="title desc"><title id="title">{escape(title)}</title><desc id="desc">{escape(description)}</desc>',
            '<defs><linearGradient id="bg" x2="1" y2="1"><stop stop-color="#10243d"/><stop offset="1" stop-color="#080f1e"/></linearGradient></defs>',
            '<rect width="1200" height="720" rx="24" fill="url(#bg)"/>']
        super().text(1164, 36, module.replace('_', ' '), 17, CYAN, 'end', 700)
        super().text(36, 52, title, fit(title, 1000, 38, SMALLEST), INK, 'start', 700)
        super().text(36, 98, subtitle, fit(subtitle, 1128, 26, SMALLEST), MUTED, 'start')

    def text(self, x, y, value, size=28, color=INK, anchor='middle', weight=400, turn=0, halo=None):
        assert size >= SMALLEST, f'"{value}" is too small to be read on a phone ({size})'
        super().text(x, y, value, size, color, anchor, weight, turn, halo)

    def wrap(self, x, y, value, width, size=26, color=INK, anchor='start', weight=400, gap=1.28):
        """Text folded to a width, first line centred on y; returns the y of the line after the last one."""
        lines = ['']
        for word in str(value).split():
            if lines[-1] and (len(lines[-1]) + 1 + len(word)) * size * .53 > width:
                lines.append('')
            lines[-1] = f'{lines[-1]} {word}'.strip()
        for i, line in enumerate(lines):
            self.text(x, y + i * size * gap, line, size, color, anchor, weight)
        return y + len(lines) * size * gap

    def card(self, x, y, w, h, title='', body='', color=CYAN, size=26):
        """Rounded panel from its top-left corner, with an optional heading and folded body."""
        self.rect(x, y, w, h, PANEL, EDGE, 2, 14)
        top = y + 36
        if title:
            top = self.wrap(x + 22, top, title, w - 44, size + 3, color, weight=700) + 6
        if body:
            top = self.wrap(x + 22, top, body, w - 44, size)
        assert top <= y + h + size, f'text of the card "{title}" overflows by {top - y - h:.0f}'

    def tag(self, x, y, value, color=CYAN, size=26, ink=DARK):
        """Short label on a coloured pill, centred on its point."""
        half = len(str(value)) * size * .29 + 16
        assert x - half >= 10 and x + half <= 1190, f'the tag "{value}" leaves the sheet'
        self.rect(x - half, y - size * .82, 2 * half, size * 1.64, color, radius=size * .8)
        self.text(x, y, value, size, ink, weight=700)

    def callout(self, x, y, value, to, color=INK, size=26, anchor='middle', weight=600):
        """Label joined to the thing it names by a thin line ending in a dot."""
        width = len(str(value)) * size * .54
        left = x - (width / 2 if anchor == 'middle' else width if anchor == 'end' else 0)
        dx, dy = to[0] - x, to[1] - y
        if abs(dy) > size * .8:
            start = (min(max(to[0], left + 10), left + width - 10), y + math.copysign(size * .75, dy))
        else:
            start = (left + width + 8 if dx > 0 else left - 8, y)
        self.line(*start, *to, color, 2.5)
        self.circle(*to, 5, color)
        self.text(x, y, value, size, color, anchor, weight)

    def measure(self, x1, y1, x2, y2, value, color=AMBER, size=26, away=24):
        """Double arrow with its value on the left-hand side of the direction of travel."""
        angle = math.atan2(y2 - y1, x2 - x1)
        middle = (x1 + x2) / 2, (y1 + y2) / 2
        self.arrow(*middle, x1, y1, color, 3.5, size=14)
        self.arrow(*middle, x2, y2, color, 3.5, size=14)
        flat = abs(math.cos(angle)) > .7
        x, y = middle[0] + away * math.sin(angle), middle[1] - away * math.cos(angle)
        self.text(x, y, value, size, color, 'middle' if flat else 'start' if math.sin(angle) > 0 else 'end', 700)

    def figure(self, kind, params, x, y, w, h, t):
        """An exam figure (figures.KINDS except panel) fitted in a box centred on (x, y)."""
        inner = Pen()
        self._ids += 100
        inner._ids = self._ids
        natural_w, natural_h = _DRAW[kind](inner, params, t)
        with self.group(f'translate({x} {y}) scale({min(w / natural_w, h / natural_h):.4f})'):
            self.parts.extend(inner.parts)

    def cloud(self, x, y, scale=1, color='#9fb7d0', opacity=1):
        """About 150 × 60 at scale 1."""
        self.add(f'<path transform="translate({x:.1f} {y:.1f}) scale({scale})" fill="{color}" opacity="{opacity}" d="M-60 23C-90 20-84-20-54-22C-50-56-8-60 6-36C34-60 66-38 62-12C92-10 94 20 66 23Z"/>')

    def rain(self, left, right, top, bottom, step=26, slant=10, color=BLUE):
        """Slanted strokes that fill a box below a cloud."""
        for row in range(max(1, int((bottom - top - 16) / 28) + 1)):
            y, x = top + row * 28, left + row % 2 * step / 2
            while x <= right:
                self.line(x, y, x - slant * .6, y + 16, color, 4)
                x += step

    def aerofoil(self, x, y, chord, angle=0, color='#c9d8e8', camber=.04, thick=.13, edge=INK):
        """Section with its quarter-chord point at (x, y), nose to the left, positive angle nose up.

        Returns a function place(fraction_of_chord, height_in_chords) giving canvas points."""
        a = math.radians(angle)

        def place(along, up=0):
            u, v = (along - .25) * chord, -up * chord
            return x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a)

        cuts = [(1 - math.cos(math.pi * i / 40)) / 2 for i in range(41)]
        lower, upper = ([place(s, section(s, camber, thick)[side]) for s in cuts] for side in (0, 1))
        self.poly(upper + lower[::-1], color, edge, 2.5)
        return place

    def curve(self, points, color=CYAN, width=5, head=0, dash=None):
        """Smooth line through the points; head is the size of the arrowhead on the last one, if any."""
        points = list(points)
        if head:
            (x1, y1), (x2, y2) = points[-2:]
            angle = math.atan2(y2 - y1, x2 - x1)
            points[-1] = x2 - .7 * head * math.cos(angle), y2 - .7 * head * math.sin(angle)
            self.poly([(x2, y2)] + [(x2 - head * math.cos(angle + side), y2 - head * math.sin(angle + side)) for side in (.42, -.42)], color)
        self.path(f'M{points[0][0]:.1f} {points[0][1]:.1f}' + smooth(points), stroke=color, width=width, dash=dash, cap='butt' if head else 'round')

    def swirl(self, x, y, radius, turns=2, end=0, clockwise=True, color=CYAN, width=5, head=20):
        """Spiral growing outwards; its arrowhead sits on the rim, at an angle counted clockwise from the top."""
        side, steps = 1 if clockwise else -1, int(turns * 16)
        points = [polar(radius * (.12 + .88 * i / steps), end - side * 360 * turns * (1 - i / steps)) for i in range(steps + 1)]
        self.curve([(x + dx, y + dy) for dx, dy in points], color, width, head)

    def side_aeroplane(self, x, y, scale=1, turn=0, color=INK, glass='#2b4a6b', gear=True):
        """Light aeroplane seen from the side, nose to the right; about 220 × 90 at scale 1. Positive turn = nose up."""
        with self.group(f'translate({x:.1f} {y:.1f}) rotate({-turn}) scale({scale})'):
            if gear:
                for wheel, top in ((62, 12), (4, 16)):
                    self.line(wheel, top, wheel, 34, color, 4)
                    self.circle(wheel, 36, 8, DARK, color, 3)
            self.path('M-108-10C-70-16-46-18-30-20C-20-38 18-40 34-19C54-17 78-15 88-8Q93 1 88 9C76 17 40 20 10 20C-20 20-70 6-108-3Z', color)
            self.path('M-108-8L-120-46Q-110-50-100-46L-78-13Z', color)
            self.path('M-20-20C-12-33 12-34 24-19Z', glass)
            self.path('M-34 12Q4 4 44 13Q10 22-34 12Z', '#9db2c8', DARK, 1.5)
            self.path('M-122-9Q-104-16-88-9Q-104-4-122-9Z', '#9db2c8', DARK, 1.5)
            self.path('M94-28Q99 0 94 28', stroke=color, width=4)

    def from_behind(self, x, y, bank, half):
        """Light aeroplane seen from behind and banked to the right; half is its half-span."""
        with self.group(f'rotate({bank} {x} {y})'):
            self.poly([(x - half, y + 6), (x + half, y + 6), (x + half, y + 11), (x, y + 19), (x - half, y + 11)], INK, DARK, 2)
            self.poly([(x - .36 * half, y - 24), (x + .36 * half, y - 24), (x + .33 * half, y - 17), (x - .33 * half, y - 17)], '#9db2c8')
            self.poly([(x - 4, y - 64), (x + 4, y - 64), (x + 6, y - 18), (x - 6, y - 18)], INK, DARK, 1.5)
            self.circle(x, y, 22, '#dfe8f2', DARK, 2.5)

    def tower(self, x):
        """Control tower standing on the bottom of the sheet, transmitting from the mast on its axis."""
        self.poly([(x - 65, 690), (x - 43, 380), (x + 43, 380), (x + 65, 690)], '#9db2c8')
        self.poly([(x - 69, 306), (x + 69, 306), (x + 51, 380), (x - 51, 380)], '#c9d8e8', INK, 3)
        self.poly([(x - 53, 318), (x + 53, 318), (x + 41, 356), (x - 41, 356)], '#2b4a6b')
        self.line(x, 306, x, 258, INK, 6)
        for reach in (26, 44):
            self.curve([(x + dx, 256 + dy) for dx, dy in (polar(reach, a) for a in range(25, 80, 9))], CYAN, 5)
            self.curve([(x + dx, 256 + dy) for dx, dy in (polar(reach, a) for a in range(-79, -24, 9))], CYAN, 5)

    def terrain(self, points, color=GROUND):
        """Ground profile from left to right, filled down to the bottom of the sheet."""
        self.poly([(points[0][0], 700)] + list(points) + [(points[-1][0], 700)], color)

    def finish(self):
        return '\n'.join(self.head + self.parts + ['</svg>'])
