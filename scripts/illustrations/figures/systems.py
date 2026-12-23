"""Schematic of an aircraft system: hydraulics, fuel, electricity or bleed air.

The author puts parts on a grid and says which ones a line visits, in the order of the flow. This module sizes and turns
the symbols, finds the way of every line, marks joints and crossings, and finds room for the names.
"""
import heapq
import math
import re
from collections import defaultdict
from .graphs import PLOT
from .pen import AMBER, CYAN, GREEN, INK, MUTED, PURPLE, RED, words

FACE, FLUID = '#1b3350', '#2b5b86'
WIDTH, HEIGHT, LEGEND = 1130, 640, 34
COLUMNS, ROWS = 8, 6
SIZES = (28, 26, 24, 22, 20)   # of the names: the largest one that leaves them all clear
HALF = 28   # of a symbol, from its centre to the end of its lines
RIGHT, DOWN, LEFT, UP = (1, 0), (0, 1), (-1, 0), (0, -1)
WAYS = {'right': RIGHT, 'left': LEFT, 'down': DOWN, 'up': UP}

# kind of line: colour, width, dashes, double line, arrow unless told otherwise, names
LINES = {
    'pressure':   ('#ff9152', 6, None, False, True, 'Pression', 'Pressure'),
    'return':     ('#7db2ff', 5, '15 10', False, True, 'Retour', 'Return'),
    'supply':     (GREEN, 9, None, True, True, 'Alimentation', 'Supply'),
    'fuel':       (AMBER, 6, None, False, True, 'Carburant', 'Fuel'),
    'air':        (CYAN, 6, None, False, True, 'Air', 'Air'),
    'electrical': (PURPLE, 5, None, False, False, 'Électricité', 'Electrical'),
    'mechanical': (MUTED, 6, '1 11', False, False, 'Mécanique', 'Mechanical'),
}
ONE_WAY, FREE, SIDES, POINT = 'one entry, one exit', 'anywhere on the outline', 'one place per kind of line', 'a joint'
POWERED = ('on', 'off')
# type of part: where its lines arrive, its states (the first one is the default; none in front = to be said)
PARTS = {
    **{name: (ONE_WAY, POWERED) for name in ('pump', 'engine_pump', 'electric_pump', 'hand_pump', 'hydraulic_motor', 'ptu', 'tru', 'inverter')},
    **{name: (ONE_WAY, (None, 'open', 'closed')) for name in ('valve', 'contactor', 'breaker')},
    'relief_valve': (ONE_WAY, ('closed', 'open')),
    'priority_valve': (ONE_WAY, ('open', 'closed')),
    'fuse': (ONE_WAY, ('intact', 'blown')),
    **{name: (ONE_WAY, ()) for name in ('filter', 'check_valve', 'restrictor')},
    'shuttle_valve': (ONE_WAY, (None, 'first', 'second')),   # which of its two sources goes through
    'selector': (ONE_WAY, (None, 'extend', 'retract', 'neutral')),
    'actuator': (ONE_WAY, (None, 'extend', 'retract')),
    **{name: (SIDES, POWERED) for name in ('generator', 'rat')},
    **{name: (SIDES, ()) for name in ('battery', 'accumulator', 'gauge', 'sensor')},
    **{name: (FREE, POWERED) for name in ('engine', 'apu', 'external', 'pack')},
    **{name: (FREE, ()) for name in ('tank', 'bus', 'manifold', 'user', 'box')},
    'junction': (POINT, ()),
}
PUMPS = {'pump': 0, 'engine_pump': 50, 'electric_pump': 62, 'hand_pump': 62}   # reach of what drives it, beside the pump
DRIVES = {**PUMPS, 'hydraulic_motor': 50}   # the same for every part with a shaft on one side
ELECTRIC = {'contactor', 'breaker', 'fuse', 'tru', 'inverter'}
PART_KEYS = {'id', 'type', 'at', 'end', 'name', 'name_en', 'state', 'failed', 'value', 'value_en', 'dir'}
LINK_KEYS = {'kind', 'path', 'arrow'}


class _NoRoom(ValueError):
    """The drawing does not hold at this size of text."""


def _known(what, value, allowed):
    if value not in allowed:
        raise ValueError(f'system: {what} must be one of {", ".join(allowed)} (got {value!r})')


def _in_english(value):
    """« 1 013,25 » is written 1,013.25 in English."""
    return re.sub(r'(?<=\d)[ \u00a0\u202f](?=\d{3}(?!\d))', ',', re.sub(r'(?<=\d),(?=\d)', '.', value))


def _breadth(text, size):
    """Width of a semi-bold text, a little generous."""
    return size * sum(.3 if c in ' .,;:!\'’()/|iIjlft-' else .92 if c in 'mwMW%' else .69 if c.isupper() else .57 for c in text)


def _wrapped(text, count):
    """The words of a name on a number of lines, the widest line as narrow as possible; None when there are too few words."""
    parts = words(text)
    if count == 1 or not parts:
        return [' '.join(parts)] if parts else []
    cuts = [[' '.join(parts[:i])] + rest for i in range(1, len(parts)) if (rest := _wrapped(' '.join(parts[i:]), count - 1))]
    return min(cuts, key=lambda rows: max(map(len, rows)), default=None)


class _Part:
    """One part of the system: what the author wrote, then where and how it is drawn."""

    def __init__(self, data):
        self.id, self.type = data.get('id'), data.get('type')
        where = f'part {self.id!r}'
        _known(f'type of {where}', self.type, PARTS)
        if unknown := set(data) - PART_KEYS:
            raise ValueError(f'system: {where} has an unknown key {", ".join(sorted(unknown))}')
        self.access, states = PARTS[self.type]
        if data.get('state') is None and states[:1] == (None,):
            raise ValueError(f'system: say the state of {where}: {" or ".join(states[1:])}')
        self.state = data.get('state') or (states[0] if states else None)
        if self.state is not None:
            if not states:
                raise ValueError(f'system: {where} ({self.type}) has no state; use "failed": true or a "value"')
            _known(f'state of {where}', self.state, [state for state in states if state])
        self.failed = bool(data.get('failed'))
        self.names = (data.get('name') or '', data.get('name_en') or data.get('name') or '')
        self.values = (data.get('value') or '', data.get('value_en') or _in_english(data.get('value') or ''))
        if self.access is FREE and not self.names[0]:
            raise ValueError(f'system: {where} ({self.type}) is a box: it needs a name')
        first, last = data.get('at'), data.get('end') or data.get('at')
        if not all(isinstance(cell, (list, tuple)) and len(cell) == 2 and all(isinstance(n, (int, float)) and n * 2 == int(n * 2) for n in cell) for cell in (first, last)):
            raise ValueError(f'system: {where} stands at [column, row], in whole numbers or halves (got {first!r}, {last!r})')
        if data.get('end') and self.access is not FREE:
            raise ValueError(f'system: only a box can cover several cells, not {where} ({self.type})')
        self.cells = (min(first[0], last[0]), min(first[1], last[1]), max(first[0], last[0]), max(first[1], last[1]))
        if data.get('dir') is not None:
            _known(f'dir of {where}', data['dir'], WAYS)
        self.way, self.asked, self.flip = WAYS[data.get('dir') or 'right'], data.get('dir') is not None, 1

    def spot(self, along, across):
        """Point given along the flow and across it, on its right-hand side when positive."""
        (a, b), k = self.way, self.flip
        return self.x + along * a - across * k * b, self.y + along * b + across * k * a

    def cover(self, back, front, left, right):
        """Room taken around the centre, given along the flow and across it."""
        corners = [self.spot(-back, -left), self.spot(front, right)]
        xs, ys = zip(*corners)
        self.box = (min(xs), min(ys), max(xs), max(ys))

    def notes(self, lang):
        """Lines written under the name, with their colour."""
        out = [(self.values[lang], CYAN)] if self.values[lang] else []
        return out + ([(('ARRÊT', 'OFF')[lang], AMBER)] if self.state == 'off' else [])

    def toward(self, other):
        """Direction of the nearest place of another part, as a unit vector."""
        a, b, c, d = other.cells
        x, y = (self.cells[0] + self.cells[2]) / 2, (self.cells[1] + self.cells[3]) / 2
        x, y = min(max(x, a), c) - x, min(max(y, b), d) - y
        far = math.hypot(x, y) or 1
        return x / far, y / far


def _dot(a, b):
    return a[0] * b[0] + a[1] * b[1]


def _read(p):
    """Parts by name and lines as (kind, from, to, arrow), once everything an author may get wrong is checked."""
    parts = {}
    for data in p['parts']:
        part = _Part(data)
        if not part.id or part.id in parts:
            raise ValueError(f'system: every part needs its own id (got {part.id!r} {"twice" if part.id else ""})')
        parts[part.id] = part
    links = []
    for data in p['links']:
        _known('kind of a link', data.get('kind'), LINES)
        path = data.get('path') or []
        if unknown := set(data) - LINK_KEYS:
            raise ValueError(f'system: the link {path} has an unknown key {", ".join(sorted(unknown))}')
        if missing := [name for name in path if name not in parts]:
            raise ValueError(f'system: the link {path} visits {missing[0]!r}, which is not a part')
        if len(path) < 2 or any(a == b for a, b in zip(path, path[1:])):
            raise ValueError(f'system: a link visits at least two different parts, in the order of the flow (got {path})')
        links += [(data['kind'], parts[a], parts[b], data.get('arrow', LINES[data['kind']][4])) for a, b in zip(path, path[1:])]
    linked = {part.id for _, a, b, _ in links for part in (a, b)}
    if alone := [name for name, part in parts.items() if name not in linked and part.type != 'box']:
        raise ValueError(f'system: nothing is linked to {", ".join(alone)}')
    for name, part in parts.items():
        if part.type == 'shuttle_valve':
            part.sources = [a.id for _, a, b, _ in links if b is part]
            if len(set(part.sources)) != 2 or len(part.sources) != 2:
                raise ValueError(f'system: two lines from two different parts arrive at the shuttle valve {name!r} (got {part.sources})')
    return parts, links


def _entry(part, kind, leaves, other):
    """Name of the place where a line meets a part. Lines that share a place are joined there; the others never touch."""
    if part.access is POINT:
        return 'joint'
    if part.access is SIDES:
        return kind, leaves
    if part.type == 'shuttle_valve' and not leaves:
        return ('first', 'second')[part.sources.index(other.id)]
    if part.type == 'actuator' and kind == 'mechanical':
        return 'load'
    if part.type == 'selector' and kind in ('mechanical', 'electrical'):
        return 'drive'
    if part.type == 'actuator':
        return 'head' if (kind != 'return') == (part.state == 'extend') else 'rod'
    if part.type == 'selector' and leaves != (kind == 'return'):   # towards what it moves
        return 'service 1' if (kind != 'return') == (part.state != 'retract') else 'service 2'
    if part.type == 'selector':
        return 'back' if kind == 'return' else 'in'
    if (kind != 'electrical') if part.type in ELECTRIC else kind in ('mechanical', 'electrical'):
        return 'drive'
    if part.type in PUMPS and kind == 'return' and leaves:
        return 'drain'
    return 'out' if leaves else 'in'


def _orient(parts, links):
    """Turn each symbol towards the parts it is linked to, and put what drives it on the right side."""
    near = defaultdict(list)
    for kind, a, b, _ in links:
        near[a.id].append((_entry(a, kind, True, b), b))
        near[b.id].append((_entry(b, kind, False, a), a))
    pull = lambda part, way, names: sum(_dot(way, part.toward(other)) for name, other in near[part.id] if name in names)
    for part in parts.values():
        if part.access is not ONE_WAY:
            part.way = RIGHT
        elif not part.asked:
            if part.type == 'actuator':   # its lines come from the side, its load stands in front of the rod
                loaded = any(name == 'load' for name, _ in near[part.id])
                part.way = max(WAYS.values() if loaded else (RIGHT, DOWN), key=lambda way: 2 * pull(part, way, ('load',)) - abs(pull(part, way, ('head', 'rod'))))
            else:
                part.way = max(WAYS.values(), key=lambda way: pull(part, way, ('out', 'service 1', 'service 2')) - pull(part, way, ('in', 'back', 'first', 'second')))
        if part.type != 'selector':
            left = (part.way[1], -part.way[0])
            part.flip = 1 if pull(part, left, ('drive', 'head', 'rod', 'first')) - pull(part, left, ('drain', 'second')) >= 0 else -1
    for part in parts.values():
        if part.type != 'selector':
            continue
        right = (-part.way[1], part.way[0])
        moved = [other for name, other in near[part.id] if other.type == 'actuator' and name.startswith('service')]
        for other in moved:
            if part.state not in ('neutral', other.state):
                raise ValueError(f'system: the selector {part.id!r} is set to {part.state} but {other.id!r} to {other.state}')
        side = _dot(right, moved[0].way) if moved else 0   # its first line faces the head of the actuator
        part.flip = 1 if (side or pull(part, right, ('back',)) - pull(part, right, ('in',))) >= 0 else -1


def _grid(parts):
    """First column, first row, number of columns and rows, width of a column."""
    left, top = min(part.cells[0] for part in parts.values()), min(part.cells[1] for part in parts.values())
    columns, rows = max(part.cells[2] for part in parts.values()) - left + 1, max(part.cells[3] for part in parts.values()) - top + 1
    if columns > COLUMNS or rows > ROWS:
        raise ValueError(f'system: {columns:g} columns and {rows:g} rows; {COLUMNS} by {ROWS} at most stay readable')
    return left, top, columns, rows, min(WIDTH / columns, 215)


class _Board:
    """The grid turned into a drawing: a fine mesh where lines may run, and the room taken by each part."""

    def __init__(self, parts, links, size, legend):
        self.parts, self.size = parts, size
        left, top, columns, rows, self.wide = _grid(parts)
        self.high = min((HEIGHT - legend) / rows, 165)
        self.nx, self.ny = (2 * max(3, round(cell / 36)) for cell in (self.wide, self.high))
        self.dx, self.dy = self.wide / self.nx, self.high / self.ny
        self.last = round(columns * self.nx), round(rows * self.ny)
        self.width, self.height = columns * self.wide, rows * self.high
        self.left, self.top = -self.width / 2, -(self.height + legend) / 2
        for part in parts.values():
            a, b, c, d = part.cells
            part.x, part.y = self.left + ((a + c) / 2 - left + .5) * self.wide, self.top + ((b + d) / 2 - top + .5) * self.high
            self._size(part)
        for part in parts.values():
            for other in parts.values():
                if part is not other and _overlap(part.box, other.box, 6):
                    raise _NoRoom(f'{part.id!r} and {other.id!r} are too close: move one of them')
        self.closed = {node for part in parts.values() if part.access is not POINT for node in self._inside(part.box, 4)}
        self.beside = {node for part in parts.values() if part.access is not POINT for node in self._inside(part.box, 20)}

    def at(self, node):
        """Place of a point of the mesh."""
        return self.left + node[0] * self.dx, self.top + node[1] * self.dy

    def _inside(self, box, more):
        """Points of the mesh in a box widened on every side."""
        first = math.ceil((box[0] - more - self.left) / self.dx), math.ceil((box[1] - more - self.top) / self.dy)
        last = math.floor((box[2] + more - self.left) / self.dx), math.floor((box[3] + more - self.top) / self.dy)
        return [(i, j) for i in range(first[0], last[0] + 1) for j in range(first[1], last[1] + 1)]

    def _step(self, way):
        return self.dx if way[0] else self.dy

    def _size(self, part):
        if part.access is FREE:
            return self._box(part)
        pair = 2 * self._step((part.way[1], part.way[0]))   # half of the gap between the two lines of a selector
        if part.access is POINT:
            part.cover(9, 9, 9, 9)
        elif part.type in DRIVES:
            part.cover(HALF, HALF, DRIVES[part.type] or HALF, HALF)
        elif part.type in ('relief_valve', 'priority_valve'):
            part.cover(HALF, HALF, 50, HALF)
        elif part.type == 'ptu':
            part.cover(54, 54, 26, 26)
        elif part.type == 'shuttle_valve':
            part.cover(17, HALF, 36, 36)
        elif part.type == 'restrictor':
            part.cover(HALF, HALF, 20, 20)
        elif part.type == 'selector':
            part.pair = pair
            part.cover(34, 34, pair + 18, pair + 18)
        elif part.type == 'actuator':
            part.pair = 2 * self._step(part.way)
            part.cover(part.pair + 18, part.pair + 52, 24, 24)
        elif part.type == 'accumulator':
            part.cover(22, 22, 34, 34)
        elif part.type in ELECTRIC - {'tru', 'inverter'}:
            part.cover(HALF + 4, HALF + 4, 38 if part.type == 'breaker' else HALF, 16)
        else:
            part.cover(HALF, HALF, HALF, HALF)

    def _box(self, part):
        """A box holds its name in both languages, on as few lines as possible."""
        a, b, c, d = part.cells
        room = (c - a + .9) * self.wide, (d - b + .92) * self.high
        nose = 44 if part.type in ('engine', 'apu', 'external') else 18
        part.rows, widths = [], []
        for lang in (0, 1):
            notes = part.notes(lang)
            for count in (1, 2, 3)[:2 if self.size > 24 else 3]:
                name = _wrapped(part.names[lang], count)
                rows = name and [(row, INK) for row in name] + notes
                width = rows and max(_breadth(row, self.size) for row, _ in rows) + nose
                if rows and width <= room[0]:
                    break
            else:
                raise _NoRoom(f'the name of {part.id!r} is too long for its box: shorten {part.names[lang]!r}')
            part.rows.append(rows)
            widths.append(width)
        height = max(len(rows) for rows in part.rows) * self.size * 1.2 + {'tank': 24, 'engine': 20, 'apu': 20}.get(part.type, 12)
        if height > room[1]:
            raise _NoRoom(f'the text of {part.id!r} is too long for its box: shorten {part.names[0]!r}')
        width = max(*widths, 90, (c - a) * self.wide + .7 * self.wide if c > a else 0)
        height = max(height, 50, (d - b) * self.high + .6 * self.high if d > b else 0)
        part.cover(width / 2, width / 2, height / 2, height / 2)

    def _centre(self, part):
        return round((part.x - self.left) / self.dx), round((part.y - self.top) / self.dy)

    def _port(self, part, way, aside=0):
        """First free point of the mesh in front of a side, the end of the line on the symbol, and what it costs."""
        i, j = self._centre(part)
        reach = {RIGHT: part.box[2] - part.x, LEFT: part.x - part.box[0], DOWN: part.box[3] - part.y, UP: part.y - part.box[1]}[way]
        far = math.ceil((reach + 5) / self._step(way))
        i, j = i + (aside if way[1] else 0), j + (aside if way[0] else 0)
        x, y = self.at((i, j))
        if part.type == 'battery':   # the outline is drawn over the line
            reach -= 14
        end = (x, part.y + way[1] * reach) if way[1] else (part.x + way[0] * reach, y)
        return (i + way[0] * far, j + way[1] * far), way, end, 0

    def ports(self, part, name):
        """Every place where a line may meet a part."""
        ahead, back = part.way, (-part.way[0], -part.way[1])
        left = (part.way[1] * part.flip, -part.way[0] * part.flip)
        right = (-left[0], -left[1])
        sign = lambda way: way[0] + way[1]
        if part.access is POINT:
            return [(self._centre(part), None, (part.x, part.y), 0)]
        if part.access is SIDES:
            return [self._port(part, way) for way in WAYS.values()]
        if part.access is FREE:
            return self._outline(part)
        if name in ('first', 'second'):
            return [self._port(part, left if name == 'first' else right)]
        if name == 'load':
            return [self._port(part, ahead)]
        if part.type == 'actuator':
            return [self._port(part, left, 2 * sign(ahead) * (-1 if name == 'head' else 1))]
        if part.type == 'selector' and name != 'drive':
            return [self._port(part, back if name in ('in', 'back') else ahead, 2 * sign(left if name in ('in', 'service 1') else right))]
        if name in ('in', 'out'):
            return [self._port(part, back if name == 'in' else ahead)]
        if name == 'drain' and PUMPS[part.type]:
            return [self._port(part, right)]
        return [self._port(part, left)] + ([self._port(part, right)] if not DRIVES.get(part.type) else [])

    def _outline(self, part):
        """Places on the four sides of a box, the middle of a side first; anywhere along a bar."""
        x0, y0, x1, y1 = part.box
        inset = .26 * min(x1 - x0, y1 - y0)   # a rounded outline is drawn over the end of the line
        price = .35 if part.cells[:2] == part.cells[2:] else .02
        out = []
        for i in range(self.last[0] + 1):
            x = self.at((i, 0))[0]
            if x0 + 12 < x < x1 - 12:
                out += [((i, math.floor((y0 - 5 - self.top) / self.dy)), UP, (x, y0 + inset), abs(x - part.x) / self.dx * price),
                        ((i, math.ceil((y1 + 5 - self.top) / self.dy)), DOWN, (x, y1 - inset), abs(x - part.x) / self.dx * price)]
        for j in range(self.last[1] + 1):
            y = self.at((0, j))[1]
            if y0 + 10 < y < y1 - 10:
                out += [((math.floor((x0 - 5 - self.left) / self.dx), j), LEFT, (x0 + inset, y), abs(y - part.y) / self.dy * price),
                        ((math.ceil((x1 + 5 - self.left) / self.dx), j), RIGHT, (x1 - inset, y), abs(y - part.y) / self.dy * price)]
        return out


def _aligned(a, b, axis):
    """Do two parts face each other along a column (0) or a row (1)?"""
    return min(a[axis + 2], b[axis + 2]) >= max(a[axis], b[axis])


def _overlap(a, b, gap):
    return min(a[2], b[2]) - max(a[0], b[0]) > -gap and min(a[3], b[3]) - max(a[1], b[1]) > -gap


class _Net:
    """Lines that touch one another: a tree on the mesh, whose ends are the places where it meets the parts."""

    def __init__(self, kind):
        self.kind, self.links = kind, []
        self.clear()

    def clear(self):
        self.near, self.ends, self.cost = defaultdict(dict), {}, 0   # neighbours keep their order: the same data, the same drawing

    def draw(self, board, nets, ports, held, rank):
        self.clear()
        taken = _taken(net for net in nets if net is not self)
        for link in sorted(self.links, key=rank):
            _connect(board, self, link, ports, taken, held)

    def join(self, a, b):
        self.near[a][b] = self.near[b][a] = True

    def reach(self, start):
        """Everything that the lines already drawn link to a point, with the way back to it."""
        back, todo = {start: None}, [start]
        for point in todo:
            for other in self.near[point]:
                if other not in back:
                    back[other] = point
                    todo.append(other)
        return back


def _nets(links):
    """Group the links that share the entry or the exit of a part."""
    nets, owner = [], {}
    for rank, (kind, a, b, arrow) in enumerate(links):
        ends = []
        for part, leaves, other in ((a, True, b), (b, False, a)):
            name = _entry(part, kind, leaves, other)
            ends.append((part.id, rank if part.access is FREE else name))
        found = list(dict.fromkeys(owner[end] for end in ends if end in owner))
        net = found[0] if found else _Net(kind)
        if any(other.kind != kind for other in found):
            raise ValueError(f'system: the {kind} line from {a.id!r} to {b.id!r} joins a {next(o.kind for o in found if o.kind != kind)} line at the same entry')
        if not found:
            nets.append(net)
        for other in found[1:]:
            net.links += other.links
            nets.remove(other)
        net.links.append((*ends, arrow))
        owner.update({end: net for link in net.links for end in link[:2]})
    return nets


def _route(board, nets):
    """Find the way of every line: short, with few turns, few crossings, and never along another line."""
    held = defaultdict(set)   # places that only one line can use
    ports = {}
    for net in nets:
        for link in net.links:
            for end in link[:2]:
                part = board.parts[end[0]]
                ports[end] = board.ports(part, end[1])
                if len(ports[end]) == 1:
                    held[ports[end][0][0]].add(net)
    centre = lambda end: (board.parts[end[0]].x, board.parts[end[0]].y)
    length = lambda link: math.dist(centre(link[0]), centre(link[1]))
    level = lambda link: any(_aligned(*(board.parts[end[0]].cells for end in link[:2]), axis) for axis in (0, 1))
    rank = lambda link: (not level(link), length(link))   # the straight ones first
    order, best = sorted(nets, key=lambda net: (not all(map(level, net.links)), sum(map(length, net.links)))), None
    for attempt in range(len(nets) + 1):   # a net that finds no way goes first at the next attempt
        for net in nets:
            net.clear()
        try:
            for net in order:
                net.draw(board, nets, ports, held, rank)
            break
        except _NoRoom:
            if attempt == len(nets):
                raise
            order.remove(net)
            order.insert(0, net)
    for _ in range(4):   # each net in turn is taken away and drawn again among the others, as long as it helps
        total = sum(net.cost for net in nets)
        if best and total > best[0] - .01:
            break
        best = total, [(net.near, net.ends, net.cost) for net in nets]
        for net in order:
            net.draw(board, nets, ports, held, rank)
    for net, drawn in zip(nets, best[1]):
        net.near, net.ends, net.cost = drawn


def _taken(nets):
    """Points used by the lines: the axis of a line that goes straight on, otherwise a turn, a joint or an end."""
    out = {}
    for net in nets:
        for point, others in net.near.items():
            if isinstance(point[0], int):
                straight = len(others) == 2 and all(isinstance(other[0], int) for other in others)
                (a, b), (c, d) = others if straight else ((0, 0), (1, 1))
                out[point] = 'h' if b == d else 'v' if a == c else '#'
    return out


def _connect(board, net, link, ports, taken, held):
    """Draw one link of a net with the least cost, from any point already joined to its start."""
    start, end = (('end', *side) for side in link[:2])
    origin, target = net.reach(start), net.reach(end)
    if end in origin:
        return
    usable = lambda node: node not in taken and not held[node] - {net}
    begin, goal, tips = [], {}, {}   # (cost, point, way out), point: (way out, cost), end of the line on the symbol
    for side, points, first in ((link[0], origin, True), (link[1], target, False)):
        if len(points) == 1:
            for node, way, tip, cost in ports[side]:
                if usable(node):
                    tips[first, node] = tip
                    if first:
                        begin.append((cost, node, way))
                    else:
                        goal[node] = (way, cost)
        else:
            aim = next(iter(net.near['end', *side])) if side[1] == 'joint' else None
            for node in points:
                if isinstance(node[0], int) and node not in taken:
                    more = 0 if node == aim else 6 if aim else 2   # a joint of the author is where the lines should meet
                    if first:
                        begin.append((more, node, None))
                    else:
                        goal[node] = (None, more)
    blocked = {node for node in net.near if isinstance(node[0], int)} - set(goal)
    xs, ys = zip(*goal) if goal else ((0,), (0,))
    near, far = (min(xs), min(ys)), (max(xs), max(ys))
    rest = lambda node: sum(max(near[k] - node[k], 0, node[k] - far[k]) for k in (0, 1))   # the least that is left to pay
    queue, seen, back = [(cost + rest(node), i, cost, node, way, None) for i, (cost, node, way) in enumerate(begin)], set(), {}
    heapq.heapify(queue)
    count = len(queue)   # keeps the order of equal costs
    while queue:
        _, _, cost, node, way, before = heapq.heappop(queue)
        if node == 'arrived':
            back[node] = before
            break
        if (node, way) in seen:
            continue
        seen.add((node, way))
        back[node, way] = before
        if node in goal:
            face, more = goal[node]
            count += 1
            turn = 0 if face is None or way is None or way == (-face[0], -face[1]) else 4
            heapq.heappush(queue, (cost + more + turn, count, cost + more + turn, 'arrived', None, (node, way)))
        for ahead in WAYS.values():
            if way and _dot(way, ahead) < 0 or node in taken and ahead != way:
                continue
            place = node[0] + ahead[0], node[1] + ahead[1]
            if not (0 < place[0] < board.last[0] and 0 < place[1] < board.last[1]) or place in board.closed or place in blocked or held[place] - {net}:
                continue
            crossed = taken.get(place)
            if crossed and (crossed == '#' or place in goal or (crossed == 'h') == bool(ahead[0])):
                continue
            step = 1 + 4 * (way is not None and ahead != way) + 7 * bool(crossed) + 1.5 * (place in board.beside)
            axis = 'h' if ahead[0] else 'v'
            step += 1.2 * sum(taken.get((place[0] + k * ahead[1], place[1] + k * ahead[0])) == axis for k in (-1, 1))
            count += 1
            heapq.heappush(queue, (cost + step + rest(place), count, cost + step, place, ahead, (node, way)))
    else:
        raise _NoRoom(f'no way for the line from {link[0][0]!r} to {link[1][0]!r}: leave a free row or column')
    net.cost += cost
    trail, state = [], back['arrived']
    while state:
        trail.append(state[0])
        state = back[state]
    trail.reverse()
    if len(origin) == 1:
        net.ends[start] = tips[True, trail[0]]
        trail.insert(0, start)
    if len(target) == 1:
        net.ends[end] = tips[False, trail[-1]]
        trail.append(end)
    for a, b in zip(trail, trail[1:]):
        net.join(a, b)


def _lines_at(net, point):
    """Next points on the lines that leave a point; the name that the author gave to a joint is not a line."""
    return [other for other in net.near[point] if other[-1] != 'joint']


def _sections(net):
    """Ways between two ends or joints of a net, as lists of points."""
    out, done = [], set()
    for stop in [point for point in net.near if point[-1] != 'joint' and len(_lines_at(net, point)) != 2]:
        for ahead in _lines_at(net, stop):
            if frozenset((stop, ahead)) in done:
                continue
            way = [stop, ahead]
            while len(_lines_at(net, way[-1])) == 2:
                way.append(next(point for point in _lines_at(net, way[-1]) if point != way[-2]))
            done.update(frozenset(pair) for pair in zip(way, way[1:]))
            out.append(way)
    return out


def _stroke(pen, points, kind):
    colour, width, dash, double, *_ = LINES[kind]
    pen.poly(points, stroke=colour, width=width, dash=dash, closed=False)
    if double:
        pen.poly(points, stroke=PLOT, width=width - 6, closed=False)


def _hop(pen, x, y, r, kind):
    """A line that passes over another one without touching it."""
    colour, width, _, double, *_ = LINES[kind]
    curve = f'M{x - r:.1f} {y:.1f}A{r:.1f} {r:.1f} 0 0 1 {x + r:.1f} {y:.1f}'
    pen.path(curve, stroke=PLOT, width=width + 9, cap='butt')
    pen.path(curve, stroke=colour, width=width)
    if double:
        pen.path(curve, stroke=PLOT, width=width - 6)


def _lay(board, net, crossings):
    """Ways of a net as (points of the mesh, places, ranks of the turns and ends, ranks of the crossings)."""
    out = []
    for way in _sections(net):
        spots = [net.ends.get(point) or board.at(point) for point in way]
        turns = [i for i, (a, b, c) in enumerate(zip(spots, spots[1:], spots[2:]), 1) if abs((b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0])) > 1]
        out.append((way, spots, [0, *turns, len(way) - 1], [i for i, point in enumerate(way) if point in crossings]))
    return out


def _wire(pen, board, net, ways):
    """Draw the ways of a net: the horizontal line passes over the vertical one, and an arrow shows the flow."""
    flow, radius = set(), min(board.dx, board.dy) * .55
    for start, end, arrow in net.links:
        back, point = net.reach(('end', *start)), ('end', *end)
        while arrow and back[point] is not None:
            flow.add((back[point], point))
            point = back[point]
    for way, places, corners, crossed in ways:
        spots = list(places)
        jumps, line = [i for i in crossed if abs(spots[i][1] - spots[i - 1][1]) < 1], [spots[0]]
        for i in sorted({*corners[1:], *jumps}):
            x, y = spots[i]
            if i in jumps:
                side = math.copysign(radius, x - spots[i - 1][0])
                _stroke(pen, line + [(x - side, y)], net.kind)
                _hop(pen, x, y, radius, net.kind)
                line = [(x + side, y)]
            else:
                line.append((x, y))
        _stroke(pen, line, net.kind)
        for end, other in ((0, 1), (-1, -2)):   # from here on, only what the parts do not hide
            if way[end] in net.ends:
                x0, y0, x1, y1 = board.parts[way[end][1]].box
                spots[end] = min(max(spots[other][0], x0), x1), min(max(spots[other][1], y0), y1)
        stops = sorted({*corners, *crossed})
        a, b = max(zip(stops, stops[1:]), key=lambda pair: math.dist(spots[pair[0]], spots[pair[1]]))
        ahead = (way[a], way[a + 1]) in flow
        if ahead != ((way[a + 1], way[a]) in flow) and math.dist(spots[a], spots[b]) >= 30:
            (x1, y1), (x2, y2) = (spots[a], spots[b]) if ahead else (spots[b], spots[a])
            angle, size = math.atan2(y2 - y1, x2 - x1), 22
            tip = (x1 + x2) / 2 + size * .5 * math.cos(angle), (y1 + y2) / 2 + size * .5 * math.sin(angle)
            pen.poly([tip] + [(tip[0] - size * math.cos(angle + side), tip[1] - size * math.sin(angle + side)) for side in (.5, -.5)], LINES[net.kind][0], PLOT, 2)


def _symbol(pen, part, lang, size):
    """Draw a part; its lines stop at its outline."""
    s, name, state = part.spot, part.type, part.state
    edge = MUTED if state == 'off' else INK
    draw = lambda *points, colour=edge, width=5, dash=None: pen.poly([s(*point) for point in points], stroke=colour, width=width, closed=False, dash=dash)
    fill = lambda *points, colour=edge: pen.poly([s(*point) for point in points], colour, colour, 2)
    disc = lambda along, across, r, colour=FACE, width=4: pen.circle(*s(along, across), r, colour, edge, width)
    letter = lambda along, across, text, high: pen.text(*s(along, across), text, high, edge, weight=700)
    x0, y0, x1, y1 = part.box
    if part.access is FREE:
        _box_symbol(pen, part, edge)
    elif name == 'junction':
        return
    elif name in PUMPS:
        if name == 'engine_pump':
            draw((-5, -26), (-5, -48), width=4)
            draw((5, -26), (5, -48), width=4)
            draw((-15, -48), (15, -48), width=6)
        elif name == 'electric_pump':
            disc(0, -45, 16)
            letter(0, -45, 'M', 21)
        elif name == 'hand_pump':
            draw((0, -26), (20, -52), width=6)
            pen.circle(*s(20, -54), 7, edge)
        disc(0, 0, 26)
        fill((25, 0), (-7, 19), (-7, -19))
    elif name == 'hydraulic_motor':   # the triangle of a motor points inwards, from the side of the pressure
        for across in (-5, 5):
            draw((across, -26), (across, -48), width=4)
        disc(0, 0, 26)
        fill((2, 0), (-22, 14), (-22, -14))
    elif name == 'restrictor':
        draw((-HALF, 0), (HALF, 0))
        for side in (-1, 1):
            (a, b), (c, d), (e, f) = s(-17, side * 19), s(0, side * -5), s(17, side * 19)
            pen.path(f'M{a:.1f} {b:.1f}Q{c:.1f} {d:.1f} {e:.1f} {f:.1f}', stroke=edge, width=5)
    elif name == 'shuttle_valve':   # the ball rests on the seat of the source that it shuts
        shut = 1 if state == 'first' else -1
        pen.poly([s(*point) for point in ((-15, -34), (15, -34), (15, 34), (-15, 34))], FACE, edge, 4)
        draw((0, -shut * 34), (0, 0), (HALF, 0))
        for side in (-1, 1):
            for along in (-1, 1):
                draw((along * 13, side * 26), (along * 7, side * 32), width=4)
        pen.circle(*s(0, shut * 21), 9, INK, PLOT, 2)
    elif name == 'valve':
        disc(0, 0, 26)
        draw(*(((-25, 0), (25, 0)) if state == 'open' else ((0, -25), (0, 25))), width=9)
    elif name == 'check_valve':
        draw((-HALF, 0), (HALF, 0))
        fill((-18, -19), (-18, 19), (13, 0))
        draw((16, -22), (16, 22), width=6)
    elif name == 'filter':
        pen.poly([s(*point) for point in ((-HALF, 0), (0, -HALF), (HALF, 0), (0, HALF))], FACE, edge, 4)
        draw((0, -22), (0, 22), dash='7 8', width=4)
    elif name in ('relief_valve', 'priority_valve'):
        draw((-9, -26), (9, -31), (-9, -36), (9, -41), (-9, -46), width=3.5)
        pen.poly([s(*point) for point in ((-26, -26), (26, -26), (26, 26), (-26, 26))], FACE, edge, 4)
        lane = -8 if name == 'priority_valve' else 0
        if state == 'open':
            draw((-26, lane), (10, lane))
            fill((25, lane), (6, lane - 11), (6, lane + 11))
        else:
            for side in (-1, 1):
                draw((side * 25, lane), (side * 9, lane))
                draw((side * 9, lane - 11), (side * 9, lane + 11))
        if name == 'priority_valve':
            letter(0, 14, 'P', 20)
    elif name == 'ptu':
        draw((-10, -5), (10, -5), width=4)
        draw((-10, 5), (10, 5), width=4)
        for side in (-1, 1):
            disc(side * 31, 0, 22)
            fill((side * 52, 0), (side * 28, 15), (side * 28, -15))
    elif name == 'selector':
        gap, reach = part.pair, 34
        pen.rect(x0, y0, x1 - x0, y1 - y0, FACE, edge, 4, 4)
        if state == 'neutral':
            for side in (-1, 1):
                for lane in (-gap, gap):
                    draw((side * reach, lane), (side * 14, lane))
                    draw((side * 14, lane - 11), (side * 14, lane + 11))
        else:
            ends = (-gap, gap) if state == 'extend' else (gap, -gap)   # where the pressure and the return stand on the side of the actuator
            for (a, b), (c, d) in (((-reach, -gap), (reach, ends[0])), ((reach, ends[1]), (-reach, gap))):
                far = math.hypot(c - a, d - b)
                ux, uy = (c - a) / far, (d - b) / far
                draw((a, b), (c - 16 * ux, d - 16 * uy))
                fill((c - 2 * ux, d - 2 * uy), (c - 20 * ux + 9 * uy, d - 20 * uy - 9 * ux), (c - 20 * ux - 9 * uy, d - 20 * uy + 9 * ux))
    elif name == 'actuator':
        far = part.pair + 18
        draw((0, 0), (far + 24, 0), width=9)
        disc(far + 26, 0, 8)
        pen.poly([s(*point) for point in ((-far, -24), (far, -24), (far, 24), (-far, 24))], FACE, edge, 4)
        draw((0, 0), (far, 0), width=9)
        draw((0, -20), (0, 20), width=11)
    elif name == 'accumulator':
        pen.rect(x0, y0, x1 - x0, y1 - y0, FACE, edge, 4, 22)
        pen.path(f'M{x0 + 2} {part.y}V{y1 - 22}A20 20 0 0 0 {x1 - 2} {y1 - 22}V{part.y}Z', FLUID)
        pen.line(x0, part.y, x1, part.y, edge, 4)
        pen.poly([(part.x - 9, part.y - 22), (part.x + 9, part.y - 22), (part.x, part.y - 7)], stroke=edge, width=3)
    elif name == 'gauge':
        disc(0, 0, 26)
        for degrees in range(-120, 121, 60):
            a, b = math.sin(math.radians(degrees)), -math.cos(math.radians(degrees))
            pen.line(part.x + 17 * a, part.y + 17 * b, part.x + 22 * a, part.y + 22 * b, edge, 3)
        pen.line(part.x, part.y, part.x + 12, part.y - 11, edge, 5)
        pen.circle(part.x, part.y, 5, edge)
    elif name == 'sensor':
        pen.rect(part.x - 26, part.y - 26, 52, 52, FACE, edge, 4, 10)
        pen.circle(part.x - 12, part.y + 12, 6, edge)
        for r in (15, 27):
            pen.path(f'M{part.x - 12:.1f} {part.y + 12 - r:.1f}a{r} {r} 0 0 1 {r} {r}', stroke=edge, width=4)
    elif name == 'generator':
        disc(0, 0, 27)
        pen.text(part.x, part.y - 5, 'G', 28, edge, weight=700)
        _wave(pen, part.x, part.y + 15, edge)
    elif name == 'rat':
        disc(0, 0, 27)
        for side in (-1, 1):
            pen.path(f'M{part.x} {part.y}q{side * 11} {-side * 4} {side * 6} {-side * 22}q{-side * 12} {side * 6} {-side * 6} {side * 22}Z', edge, edge, 2)
        pen.circle(part.x, part.y, 6, edge)
    elif name == 'battery':
        pen.rect(x0 + 8, y0 + 4, 10, 8, edge)
        pen.rect(x1 - 18, y0 + 4, 10, 8, edge)
        pen.rect(x0 + 1, y0 + 11, x1 - x0 - 2, y1 - y0 - 13, FACE, edge, 4, 4)
        for x, bars in ((part.x - 13, ((1, 0),)), (part.x + 13, ((1, 0), (0, 1)))):
            for a, b in bars:
                pen.line(x - 7 * a, part.y + 5 - 7 * b, x + 7 * a, part.y + 5 + 7 * b, edge, 4)
    elif name in ('tru', 'inverter'):
        pen.poly([s(*point) for point in ((-26, -26), (26, -26), (26, 26), (-26, 26))], FACE, edge, 4)
        draw((-26, 26), (26, -26), width=3)
        for spot, wave in ((s(-11, -12), name == 'tru'), (s(11, 12), name == 'inverter')):
            if wave:
                _wave(pen, *spot, edge)
            else:
                pen.line(spot[0] - 9, spot[1] - 4, spot[0] + 9, spot[1] - 4, edge, 3.5)
                pen.line(spot[0] - 9, spot[1] + 4, spot[0] + 9, spot[1] + 4, edge, 3.5)
    elif name == 'contactor':
        draw((-26, 0), *(((26, 0),) if state == 'closed' else ((17, -25),)), width=6)
        disc(-26, 0, 6, INK, 2)
        disc(26, 0, 6, INK, 2)
    elif name == 'breaker':
        lift = 0 if state == 'closed' else -13
        (a, b), (c, d), (e, f) = s(-26, lift - 2), s(0, lift - 34), s(26, lift - 2)
        pen.path(f'M{a:.1f} {b:.1f}Q{c:.1f} {d:.1f} {e:.1f} {f:.1f}', stroke=edge, width=6)
        draw((0, lift - 18), (0, lift - 25), width=5)
        disc(-26, 0, 6, INK, 2)
        disc(26, 0, 6, INK, 2)
    elif name == 'fuse':
        pen.poly([s(*point) for point in ((-HALF, -14), (HALF, -14), (HALF, 14), (-HALF, 14))], FACE, edge, 4)
        for points in (((-HALF, 0), (HALF, 0)),) if state == 'intact' else (((-HALF, 0), (-12, 0), (-7, -8)), ((HALF, 0), (12, 0), (7, 8))):
            draw(*points, width=4)
    if part.failed:
        a, b, c, d = (x0, y0, x1, y1) if part.access is FREE else (part.x - 29, part.y - 29, part.x + 29, part.y + 29)
        for colour, width in ((PLOT, 10), (RED, 6)):
            pen.line(a, b, c, d, colour, width)
            pen.line(a, d, c, b, colour, width)
    if part.access is FREE:
        rows = part.rows[lang]
        for i, (row, colour) in enumerate(rows):
            x = part.x + (8 if part.type in ('engine', 'apu', 'external') else 0)
            y = part.y + (i - (len(rows) - 1) / 2) * size * 1.2 + (5 if part.type == 'tank' else 0)
            pen.text(x, y, row, size, colour, weight=600, halo=FACE if part.failed else None)


def _wave(pen, x, y, colour):
    pen.path(f'M{x - 10:.1f} {y:.1f}q5 -9 10 0t10 0', stroke=colour, width=3.5)


def _box_symbol(pen, part, edge):
    x0, y0, x1, y1 = part.box
    wide, high, dash = x1 - x0, y1 - y0, '12 8' if part.state == 'off' else None
    if part.type == 'tank':
        pen.rect(x0, y0, wide, high, FACE, 'none', 0, 8)
        pen.path(f'M{x0:.1f} {y0 + 13:.1f}H{x1:.1f}V{y1 - 8:.1f}q0 8 -8 8H{x0 + 8:.1f}q-8 0 -8 -8Z', FLUID, opacity=.75)
        pen.line(x0, y0 + 13, x1, y0 + 13, CYAN, 3)
        pen.rect(x0, y0, wide, high, 'none', edge, 4, 8)
    elif part.type in ('engine', 'apu'):   # a nacelle, intake on the left
        pen.path(f'M{x0:.1f} {y0 + 5:.1f}Q{x0 + wide * .4:.1f} {y0 - 5:.1f} {x1:.1f} {y0 + high * .24:.1f}V{y1 - high * .24:.1f}Q{x0 + wide * .4:.1f} {y1 + 5:.1f} {x0:.1f} {y1 - 5:.1f}Z', FACE, edge, 4, dash)
        pen.line(x0 + 12, y0 + 5, x0 + 12, y1 - 5, edge, 4)
    elif part.type == 'external':   # a plug on the left
        pen.rect(x0 + 16, y0, wide - 16, high, FACE, edge, 4, 4)
        for side in (-1, 1):
            pen.line(x0, part.y + side * high * .22, x0 + 14, part.y + side * high * .22, edge, 7, cap='butt')
    else:
        filled = part.type in ('bus', 'manifold')
        pen.path(f'M{x0:.1f} {y0:.1f}H{x1:.1f}V{y1:.1f}H{x0:.1f}Z', '#31506f' if filled else FACE, edge, 6 if filled else 4, dash)
        if part.type == 'pack':
            pen.rect(x0 + 7, y0 + 6, wide - 14, high - 12, 'none', edge, 2)


def _names(board, pieces, lang):
    """Find a clear place beside every symbol for its name: [(part, side, rows, box)]."""
    size, gap = board.size, 1.14
    solid = [(part, part.box) for part in board.parts.values()]
    clear = lambda box: box[0] > board.left + 3 and box[1] > board.top + 3 and box[2] < -board.left - 3 and box[3] < board.top + board.height + 2 and not any(
        _overlap(box, (min(a, c), min(b, d), max(a, c), max(b, d)), 8) for (a, b), (c, d) in pieces)
    waiting, placed = [], []
    for part in board.parts.values():
        if part.access is FREE or not (part.names[lang] or part.notes(lang)):
            continue
        letter = len(part.names[lang]) == 1
        choices = []
        for count in (1, 2, 3):
            name = _wrapped(part.names[lang], count) if part.names[lang] else []
            if name is None or count > 1 and not name:
                break
            rows = [(row, INK) for row in name] + part.notes(lang)
            wide = max([_breadth(row, size) for row, _ in rows] + [46 if letter else 0])
            high = len(rows) * size * gap + (20 if letter else 0)
            x0, y0, x1, y1 = part.box
            for shift in range(0, 100, 6):
                for sign in (1, -1) if shift else (1,):
                    k = shift * sign
                    for side, a, b in (('right', x1 + 8, part.y + k - high / 2), ('left', x0 - 8 - wide, part.y + k - high / 2),
                                       ('below', part.x + k - wide / 2, y1 + 5), ('above', part.x + k - wide / 2, y0 - 5 - high)):
                        symbol, text = (y1 - y0, high) if side in ('right', 'left') else (x1 - x0, wide)
                        box = (a, b, a + wide, b + high)
                        if shift < (symbol + text) / 2 - .5 * min(symbol, text) and clear(box) and not any(_overlap(box, other, 10) for owner, other in solid if owner is not part):
                            cost = {'right': 0, 'left': 6, 'below': 8, 'above': 8}[side] + shift + wide * .12 + 10 * count + 14 * (count > 1 and min(map(len, name)) < 3)
                            choices.append((cost, side, box, rows))
        choices.sort(key=lambda choice: choice[0])
        waiting.append((part, choices))
    while waiting:
        waiting = [(part, [c for c in choices if not any(_overlap(c[2], box, 7) for *_, box in placed)]) for part, choices in waiting]
        part, choices = waiting.pop(min(range(len(waiting)), key=lambda i: len(waiting[i][1])))
        if not choices:
            raise _NoRoom(f'no room for the name of {part.id!r} ({part.names[lang]}): shorten it or leave a free cell beside it')
        _, side, box, rows = choices[0]
        placed.append((part, side, rows, box))
    return placed


def _write(pen, board, placed):
    size = board.size
    for part, side, rows, (a, b, c, d) in placed:
        x, anchor = {'right': (a, 'start'), 'left': (c, 'end')}.get(side, ((a + c) / 2, 'middle'))
        y = b
        for i, (row, colour) in enumerate(rows):
            if len(row) == 1 and not i:
                pen.marker(a + 23 if side == 'right' else c - 23 if side == 'left' else x, y + 23, row)
                y += 20 + size * 1.14
            else:
                pen.text(x, y + size * .57, row, size, colour, anchor, 600)
                y += size * 1.14


def _legend(parts, links, crossed, lang):
    """What explains the lines and the marks of this figure, and only them: [(drawing, how, text, width of the drawing)]."""
    kinds = {kind for kind, *_ in links}
    items = [(kind, None, LINES[kind][5 + lang], 50) for kind in LINES if kind in kinds] if len(kinds) > 1 else []
    if crossed:
        items += [('dot', None, ('Raccord', 'Joined')[lang], 50), ('hop', None, ('Sans raccord', 'Not joined')[lang], 50)]
    if ways := sorted({bool(part.way[1]) for part in parts.values() if part.type == 'valve'}):   # lying, then upright: only what the figure shows
        fluid = next(kind for kind, a, b, _ in links if 'valve' in (a.type, b.type))
        icon = 58 * (False in ways) + 26 * (True in ways) + 12 * (len(ways) - 1)
        items += [('open', (fluid, ways), ('Ouverte', 'Open')[lang], icon), ('closed', (fluid, ways), ('Fermée', 'Closed')[lang], icon)]
    if any(part.state == 'neutral' for part in parts.values()):
        items.append(('neutral', None, ('Sélecteur au neutre', 'Selector in neutral')[lang], 50))
    return items


def _split(items, most, wide):
    """The items on as few rows as possible, and the size of their text, smaller when the rows are too few."""
    for rows in range(1, most + 1):
        length = math.ceil(len(items) / rows) or 1
        split = [items[i:i + length] for i in range(0, len(items), length)]
        size = min([22] + [22 * (wide - sum(icon + 8 for *_, icon in row)) / sum(_breadth(text, 22) + 26 for _, _, text, _ in row) for row in split])
        if size == 22:
            break
    return split, size


def _draw_legend(pen, rows, size, top):
    gap = 26 * size / 22
    for i, row in enumerate(rows):
        x, y = (gap - sum(icon + 8 + _breadth(text, size) + gap for _, _, text, icon in row)) / 2, top + (i + .5) * LEGEND
        for what, how, text, icon in row:
            if what in LINES:
                _stroke(pen, [(x + 2, y), (x + 48, y)], what)
            elif what in ('dot', 'hop'):
                pen.line(x + 25, y - 14, x + 25, y + 14, MUTED, 4, cap='butt')
                if what == 'dot':
                    pen.line(x + 4, y, x + 46, y, MUTED, 4)
                    pen.circle(x + 25, y, 8, INK)
                else:
                    pen.line(x + 4, y + 3, x + 15, y + 3, MUTED, 4)
                    pen.line(x + 35, y + 3, x + 46, y + 3, MUTED, 4)
                    pen.path(f'M{x + 15:.1f} {y + 3:.1f}a10 10 0 0 1 20 0', stroke=PLOT, width=11, cap='butt')
                    pen.path(f'M{x + 15:.1f} {y + 3:.1f}a10 10 0 0 1 20 0', stroke=MUTED, width=4)
            elif what == 'neutral':
                pen.rect(x + 6, y - 14, 38, 28, FACE, INK, 3, 3)
                for side in (-1, 1):
                    for lane in (-7, 7):
                        pen.line(x + 25 + side * 19, y + lane, x + 25 + side * 7, y + lane, INK, 3, cap='butt')
                        pen.line(x + 25 + side * 7, y + lane - 4, x + 25 + side * 7, y + lane + 4, INK, 3, cap='butt')
            else:
                _legend_valve(pen, x, y, what == 'open', *how)
            pen.text(x + icon + 8, y, text, size, INK, 'start')
            x += icon + 8 + _breadth(text, size) + gap


def _legend_valve(pen, x, y, opened, fluid, ways):
    """A valve on its pipe, in each direction that the figure uses: the bar is read against the pipe."""
    colour = LINES[fluid][0]
    for upright in ways:
        middle, half, r = (x + 13, 17, 10) if upright else (x + 29, 28, 13)
        x += 70
        pipe, bar = (middle, y - half, middle, y + half) if upright else (middle - half, y, middle + half, y), r - 1
        pen.line(*pipe, colour, 6, cap='butt')
        pen.circle(middle, y, r, FACE, INK, 3)
        pen.line(*((middle, y - bar, middle, y + bar) if upright == opened else (middle - bar, y, middle + bar, y)), INK, 6)


def _crossings(nets):
    """Points where a line goes straight over another one."""
    count = defaultdict(int)
    for net in nets:
        for point in net.near:
            count[point] += isinstance(point[0], int)
    return {point for point, lines in count.items() if lines > 1}


def _plan(parts, links, size, legend):
    """Everything that depends on the size of the text; the same in both languages, or refused in both."""
    board, nets = _Board(parts, links, size, legend), _nets(links)
    _route(board, nets)
    crossings = _crossings(nets)
    ways = [_lay(board, net, crossings) for net in nets]
    pieces = [(spots[a], spots[b]) for lines in ways for _, spots, corners, _ in lines for a, b in zip(corners, corners[1:])]
    return board, nets, ways, bool(crossings), [_names(board, pieces, lang) for lang in (0, 1)]


def _largest(parts, links, legend):
    """The plan with the largest text that leaves every name clear, and the size of this text."""
    for size in SIZES:
        try:
            return size, _plan(parts, links, size, legend)
        except _NoRoom as problem:
            reason = problem
    raise ValueError(f'system: {reason}')


def system(pen, p, t):
    """Parts on a grid, and the lines that this module finds between them."""
    lang = t(0, 1)
    parts, links = _read(p)
    _orient(parts, links)
    *_, columns, _, wide = _grid(parts)
    width = max(columns * wide, 800)
    every = [_legend(parts, links, True, other) for other in (0, 1)]
    rows = max(math.ceil(sum(84 + _breadth(text, 22) for what, _, text, _ in items if what != 'neutral') / (WIDTH - 40)) for items in every)
    while True:
        room = rows * LEGEND + 6
        size, (board, nets, ways, crossed, names) = _largest(parts, links, room)
        legends = [_split(_legend(parts, links, crossed, other), rows, width - 20) for other in (0, 1)]
        if min(high for _, high in legends) >= 17:   # smaller, nobody reads it on a phone: one more row, and less room for the parts
            break
        rows += 1
    height = max(board.height + room, 450)
    pen.rect(-width / 2, -height / 2, width, height, PLOT, radius=14)
    for net, lines in zip(nets, ways):
        _wire(pen, board, net, lines)
    for part in parts.values():
        _symbol(pen, part, lang, size)
    for net in nets:
        for point in net.near:
            shown = point[-1] == 'joint' and parts[point[1]].names[0]   # a point of a line that the question names
            if shown or len(_lines_at(net, point)) > 2:
                pen.circle(*(net.ends.get(point) or board.at(point)), 10, INK, PLOT, 2)
    _write(pen, board, names[lang])
    _draw_legend(pen, *legends[lang], board.top + board.height)
    return width, height
