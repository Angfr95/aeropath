"""Performance graphs read from panel to panel."""
import math
from .navigation import _smooth, number
from .pen import AMBER, CYAN, INK, MUTED, fit, words
from .upper_air import around, box_points, clearest

PLOT, FINE, GRID = '#0d1a2b', '#22344a', '#4a6480'
GAP = 40   # between two panels: room for the figures at their feet


class _Axis:
    """Scale between two edges of the drawing; its values may increase or decrease."""

    def __init__(self, axis, start, end):
        self.axis, self.start, self.end = axis, start, end
        self.low, self.high = axis['min'], axis['max']
        self.steps = round(abs(self.high - self.low) / abs(axis['step']))
        self.step = math.copysign(axis['step'], self.high - self.low)
        self.decimals = max(next(d for d in range(5) if abs(value - round(value, d)) < 1e-9 or d == 4) for value in (self.low, axis['step']))

    def place(self, value):
        return self.start + (value - self.low) / (self.high - self.low) * (self.end - self.start)

    def holds(self, value):
        return min(self.low, self.high) <= value <= max(self.low, self.high)

    def labels(self, t):
        """Place and text of every labelled graduation."""
        return [(self.place(self.low + i * self.step), number(round(self.low + i * self.step, 6), t, self.decimals)) for i in range(self.steps + 1)]

    def fine(self):
        """Places of the unlabelled graduations: as many as stay apart, each worth 1, 2 or 5 of a decimal unit."""
        apart = abs(self.end - self.start) / self.steps
        size = abs(self.step)
        round_value = lambda value: round(value / 10 ** math.floor(math.log10(value) + 1e-9), 6) in (1, 2, 5)
        parts = next((n for n in range(10, 1, -1) if apart / n >= 6.5 and round_value(size / n)), 1)
        return [self.place(self.low + i * self.step / parts) for i in range(self.steps * parts) if i % parts]


def _check(panels):
    """A graph that nobody could read is refused with its reason."""
    if len(panels) > 4:
        raise ValueError(f'{len(panels)} panels: the graph holds four')
    for i, panel in enumerate(panels, 1):
        lines, ref, scale = panel['lines'], panel.get('ref'), _Axis(panel['x'], 0, 1)
        if ref is None:
            if len(lines) > 1 and not all(line.get('label') for line in lines):
                raise ValueError(f'panel {i}: without a reference line, every curve needs a name')
        elif not scale.holds(ref):
            raise ValueError(f'panel {i}: the reference {ref} is outside the scale {scale.low} to {scale.high}')
        elif not any(min(x for x, _ in line['pts']) <= ref <= max(x for x, _ in line['pts']) for line in lines):
            raise ValueError(f'panel {i}: no guide line reaches the reference {ref}')


def _apart(labels, left, end, ref):
    """Figures at the foot of a panel: every one, or every second, third... so that they stay apart; the reference keeps its own."""
    first = next((k for k, (x, _) in enumerate(labels) if ref is not None and abs(x - ref) < 1), 0)
    for every in range(1, len(labels) + 1):
        kept = [(min(max(x, left + len(text) * 6.8), end - len(text) * 6.8), text) for k, (x, text) in enumerate(labels) if (k - first) % every == 0]
        if all(b[0] - a[0] > (len(a[1]) + len(b[1])) * 6.8 + 10 for a, b in zip(kept, kept[1:])):
            break
    return kept


def _between(points, step=8):
    """The same broken line with close points."""
    out = [points[0]]
    for a, b in zip(points, points[1:]):
        count = max(1, round(math.dist(a, b) / step))
        out += [(a[0] + (b[0] - a[0]) * i / count, a[1] + (b[1] - a[1]) * i / count) for i in range(1, count + 1)]
    return out


def _rows(text, width):
    """A label on one line, or on two when that is easier to read."""
    parts = words(text)
    splits = [[' '.join(parts[:i]), ' '.join(parts[i:])] for i in range(1, len(parts))]
    if fit(text, width, 26) > 23 or not splits:
        return [text]
    return min(splits, key=lambda rows: max(map(len, rows)))


def chain(pen, p, t):
    panels, right, note = p['panels'], p.get('right'), p.get('note')
    _check(panels)
    name = lambda item: t(item.get('label') or '', item.get('label_en') or item.get('label') or '')
    x0, x1 = -565 + 116, 565 - (110 if right else 80)
    y0, y1 = -320 + 38, 320 - 98 - (38 if note else 0)
    width = (x1 - x0 - GAP * (len(panels) - 1)) / len(panels)
    heights = _Axis(p['y'], y1, y0)
    edges = [x0 + i * (width + GAP) for i in range(len(panels))]
    for left in edges:
        pen.rect(left, y0, width, y1 - y0, PLOT)
        for y in heights.fine():
            pen.line(left, y, left + width, y, FINE, 1.2, cap='butt')
    for y, text in heights.labels(t):   # through the gaps, so that the finger keeps its height from panel to panel
        pen.line(x0, y, x1, y, GRID, 2, cap='butt')
        pen.text(x0 - 12, y, text, 26, INK, 'end')
        if not right:
            pen.text(x1 + 12, y, text, 26, INK, 'start')
    label = name(p['y'])
    pen.text(-565 + 16, (y0 + y1) / 2, label, fit(label, y1 - y0, 27), MUTED, turn=-90)
    if right:
        result = _Axis(right, y1, y0)
        for y in result.fine():
            pen.line(x1, y, x1 + 7, y, MUTED, 1.5, cap='butt')
        for y, text in result.labels(t):
            pen.line(x1, y, x1 + 14, y, INK, 3, cap='butt')
            pen.text(x1 + 20, y, text, 26, INK, 'start')
        pen.text(565 - 14, (y0 + y1) / 2, name(right), fit(name(right), y1 - y0, 27), MUTED, turn=90)
    for i, (panel, left) in enumerate(zip(panels, edges), 1):
        _panel(pen, panel, _Axis(panel['x'], left, left + width), heights, (left, y0, left + width, y1), name, t, i)
    if note:
        pen.text(0, 302, t(note, p.get('note_en') or note), fit(t(note, p.get('note_en') or note), 1100, 26), INK)
    return 1130, 640


def _panel(pen, panel, across, heights, frame, name, t, rank):
    left, top, end, bottom = frame
    for x in across.fine():
        pen.line(x, top, x, bottom, FINE, 1.2, cap='butt')
    labels = across.labels(t)
    for x, _ in labels:
        pen.line(x, top, x, bottom, GRID, 2, cap='butt')
    for x, text in _apart(labels, left - 17, end + 17, None if panel.get('ref') is None else across.place(panel['ref'])):
        pen.text(x, bottom + 22, text, 25, INK)
    rows = _rows(name(panel['x']), end - left + 20)
    pen.lines((left + end) / 2, bottom + (58 if len(rows) == 1 else 68), rows, min(fit(row, end - left + 20, 26) for row in rows), MUTED, gap=1.12)
    clip = pen.clip(f'<rect x="{left:.1f}" y="{top:.1f}" width="{end - left:.1f}" height="{bottom - top:.1f}"/>')
    curves = []
    with pen.group(clip=clip):
        for line in panel['lines']:
            points = [(across.place(x), heights.place(y)) for x, y in line['pts']]
            seen = [(x, y) for x, y in _between(points) if left <= x <= end and top <= y <= bottom]
            if not seen:
                raise ValueError(f'panel {rank}: the line {line.get("label") or line["pts"]} is outside the scales')
            pen.path(_smooth(points), stroke=CYAN, width=3.6, dash='13 9' if line.get('dash') else None)
            curves.append((name(line), seen))
    pen.rect(left, top, end - left, bottom - top, 'none', MUTED, 2.5)
    taken = []
    if panel.get('ref') is not None:
        x = across.place(panel['ref'])
        pen.line(x, top - 6, x, bottom, AMBER, 5, cap='butt')
        pen.text(x, top - 22, 'REF', 25, AMBER, weight=700)
        taken = [(x, top + k) for k in range(0, round(bottom - top), 8)]
    for text in dict.fromkeys(text for text, _ in curves if text):   # a name shared by several lines is written once
        size = fit(text, (end - left) * .72, 24)
        half_w, half_h = len(text) * size * .245 + 3, size * .45
        fits = lambda spot: left + half_w + 5 < spot[0] < end - half_w - 3 and top + half_h + 5 < spot[1] < bottom - half_h - 5
        best, room = None, 0
        for on_it in (True, False):   # on a line of this name, otherwise beside the end of one, never over another line
            for own in (seen for label, seen in curves if label == text):
                others = taken + [spot for _, seen in curves if seen is not own or not on_it for spot in seen]
                if on_it:
                    spots = sorted(own, key=lambda spot: abs(spot[0] - left - (end - left) * .66))
                else:   # nearer to its line than to any other, or nobody knows which one it names
                    strangers = [spot for label, seen in curves if label != text for spot in seen]
                    near = lambda spot, line: min((math.dist(spot, other) for other in line), default=math.inf)
                    spots = (spot for spot in around(*own[-1]) if near(spot, own) < near(spot, strangers) - 4)
                spot, free = clearest(filter(fits, spots), half_w, half_h, others, 5)
                if free > room:
                    best, room = spot, free
            if room >= 3:
                break
        if not best:
            raise ValueError(f'panel {rank}: no room for the name {text}, the lines are too close or too short')
        spot = best
        pen.rect(spot[0] - half_w, spot[1] - half_h, 2 * half_w, 2 * half_h, PLOT, radius=4)
        pen.text(*spot, text, size, INK, weight=600, halo=PLOT)
        taken += box_points(*spot, half_w, half_h)
