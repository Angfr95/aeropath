"""Logic gates with their distinctive ANSI shapes: isolated symbols, or a small circuit read from left to right.

The state of the output is what a question asks: it is neither accepted, nor computed, nor drawn.
"""
import math
from types import SimpleNamespace
from . import systems
from .graphs import PLOT
from .pen import CYAN, INK
from .systems import FACE, LEFT, LEGEND, RIGHT

SHAPES = {'and': ('and', False), 'or': ('or', False), 'not': ('not', True), 'nand': ('and', True), 'nor': ('or', True)}   # outline, round of inversion
KEYS = {'figure': {'gates', 'inputs', 'output', 'source', 'source_en'}, 'gate': {'id', 'type', 'in', 'name'}, 'input': {'id', 'name', 'name_en', 'state'}, 'output': {'name', 'name_en'}}
BACK, TIP, HIGH, ROUND = -52, 44, 48, 13   # sides of a gate, half of its height, radius of its round
STEP = 26   # of the mesh where the lines run, and between the middle of a gate and its outer inputs
PLACES = (7, 5, 5), (8, 5, 5), (8, 6, 6), (9, 6, 7), (11, 7, 8)   # steps between two columns, between two gates of a column, before the first gate
SIZE, STATE = 28, 52   # of the names; room for the state of an input


def _keys(what, data, kind):
    if unknown := set(data) - KEYS[kind]:
        raise ValueError(f'logic: {what} has an unknown key {", ".join(sorted(unknown))}; allowed: {", ".join(sorted(KEYS[kind]))}')


def _names(what, data):
    if not data.get('name'):
        raise ValueError(f'logic: {what} needs a name')
    return data['name'], data.get('name_en') or data['name']


def _letter(gate):
    name = gate.get('name')
    if name is not None and not (isinstance(name, str) and len(name) == 1 and name.isalpha()):
        raise ValueError(f'logic: the name of a gate is one letter, never its function (got {name!r})')
    return name


def _gates(p):
    """The gates, once what they share in both sorts of figures is checked."""
    _keys('the figure', p, 'figure')
    if not p.get('gates'):
        raise ValueError('logic: give at least one gate')
    for gate in p['gates']:
        if 'state' in gate:
            raise ValueError('logic: the state of a gate is for the reader to find, it cannot be given')
        _keys(f'gate {gate.get("id") or gate.get("name")!r}', gate, 'gate')
        if gate.get('type') not in SHAPES:
            raise ValueError(f'logic: the type of a gate must be one of {", ".join(SHAPES)} (got {gate.get("type")!r})')
        _letter(gate)
    return p['gates']


def _read(p):
    """Inputs, gates and output of a circuit by id, with the column of each: every slip of an author is refused here."""
    gates, inputs, output = _gates(p), p.get('inputs'), p.get('output')
    if not inputs or output is None:
        raise ValueError('logic: a circuit has inputs and an output: give both, or neither for isolated gates')
    if len(gates) > 4:
        raise ValueError(f'logic: {len(gates)} gates; four gates at most stay readable')
    if len(inputs) > 5:
        raise ValueError(f'logic: {len(inputs)} inputs; five inputs at most stay readable')
    if 'state' in output:
        raise ValueError('logic: the state of the output is the answer, the figure never shows it: remove it')
    _keys('the output', output, 'output')
    parts = {}
    for kind, items in (('input', inputs), ('gate', gates)):
        for item in items:
            if not item.get('id') or item['id'] in parts:
                raise ValueError(f'logic: every input and every gate needs its own id (got {item.get("id")!r})')
            parts[item['id']] = SimpleNamespace(kind=kind, id=item['id'], sources=item.get('in') or [], column=0)
            if kind == 'gate':
                parts[item['id']].type, parts[item['id']].letter = item['type'], _letter(item)
                continue
            _keys(f'input {item["id"]!r}', item, 'input')
            state = item.get('state')
            if state is not None and (type(state) is not int or state not in (0, 1)):
                raise ValueError(f'logic: the state of the input {item["id"]!r} must be 0 or 1 (got {state!r})')
            parts[item['id']].names, parts[item['id']].state = _names(f'input {item["id"]!r}', item), state
    used = set()
    for part in parts.values():
        if part.kind == 'input':
            continue
        if missing := [name for name in part.sources if name not in parts]:
            raise ValueError(f'logic: {missing[0]!r}, at the gate {part.id!r}, is neither an input nor a gate')
        if len(part.sources) != 1 if part.type == 'not' else len(part.sources) not in (2, 3) or len(set(part.sources)) != len(part.sources):
            raise ValueError(f'logic: the gate {part.id!r} ({part.type}) takes {"one input" if part.type == "not" else "two or three different inputs"} (got {part.sources})')
        used.update(part.sources)
    for _ in parts:   # a gate stands on the right of all that feeds it
        for part in parts.values():
            part.column = 1 + max((parts[name].column for name in part.sources), default=-1)
    if max(part.column for part in parts.values()) > len(gates):
        raise ValueError('logic: gates feed one another in a circle')
    if idle := [part.id for part in parts.values() if part.id not in used and part.kind == 'input']:
        raise ValueError(f'logic: the input {idle[0]!r} feeds nothing')
    last = [part.id for part in parts.values() if part.id not in used]
    if len(last) != 1:
        raise ValueError(f'logic: one gate gives the output, not {len(last)}: {", ".join(last)} feed no other gate')
    parts[''] = SimpleNamespace(kind='output', id='', sources=last, column=1 + parts[last[0]].column, names=_names('the output', output))
    return parts


def _heights(parts, apart):
    """Middle of each part in steps of the mesh: an input per row, a gate halfway between its sources, clear of its neighbours."""
    inputs = [part for part in parts.values() if part.kind == 'input']
    for i, part in enumerate(inputs):
        part.j = i * (5 if len(inputs) < 5 else 4)
    for column in range(1, parts[''].column + 1):
        row = [part for part in parts.values() if part.column == column]
        ideal = {part.id: sum(parts[name].j for name in part.sources) / len(part.sources) for part in row}
        row.sort(key=lambda part: ideal[part.id])
        for i, part in enumerate(row):
            part.j = max(ideal[part.id], row[i - 1].j + apart) if i else ideal[part.id]
        shift = sum(part.j - ideal[part.id] for part in row) / len(row)
        for part in row:
            part.j = round(part.j - shift)
    top = min(part.j for part in parts.values()) - 3   # above a gate, one line may pass
    for part in parts.values():
        part.j -= top
    return max(part.j for part in parts.values()) + 3


def _rows(name):
    """A name on one to three lines, as narrow as it reads well."""
    choices = [rows for count in (1, 2, 3) if (rows := systems._wrapped(name, count))]
    wide = lambda rows: max(systems._breadth(row, SIZE) for row in rows)
    for most in (180, 230):
        if found := next((rows for rows in choices if wide(rows) <= most), None):
            return found, wide(found)
    raise ValueError(f'logic: the name {name!r} is too long: shorten it')


class _Board:
    """Places of the parts and mesh of the lines, as the router of the system schematics reads them."""

    def __init__(self, parts, pitch, apart, lead):
        self.parts, self.dx, self.dy = parts, STEP, STEP
        self.last = lead + 5 + pitch * (parts[''].column - 2), _heights(parts, apart)
        labels = {part.id: [_rows(name) for name in part.names] for part in parts.values() if part.kind != 'gate'}
        room = max(wide for name, both in labels.items() if name for _, wide in both) + 10
        states = self.states = STATE * any(part.kind == 'input' and part.state is not None for part in parts.values())   # room kept beside every input
        beyond = max(wide for _, wide in labels['']) + 12
        self.width, self.height = room + states + self.last[0] * STEP + beyond, self.last[1] * STEP
        self.left, self.top = room + states - self.width / 2, -self.height / 2
        self.closed, self.beside = set(), set()
        for part in parts.values():
            part.x, part.y = self.at((lead + pitch * (part.column - 1), part.j))
            if part.kind == 'gate':
                part.box = part.x + BACK, part.y - HIGH, part.x + TIP + 2 * ROUND * SHAPES[part.type][1], part.y + HIGH
                for more, nodes in ((4, self.closed), (20, self.beside)):
                    nodes.update(self._inside(part.box, more))
            else:
                part.rows = [rows for rows, _ in labels[part.id]]
                x = self.left if part.kind == 'input' else self.left + self.last[0] * STEP
                part.x, part.box = x, (x - room - states, part.y - 40, x, part.y + 40) if part.kind == 'input' else (x, part.y - 40, x + beyond, part.y + 40)
            part.cells = part.x, part.y, part.x, part.y

    def at(self, node):
        return self.left + node[0] * STEP, self.top + node[1] * STEP

    def _inside(self, box, more):
        near = lambda low, high, start: range(math.ceil((low - more - start) / STEP), math.floor((high + more - start) / STEP) + 1)
        return [(i, j) for i in near(box[0], box[2], self.left) for j in near(box[1], box[3], self.top)]

    def ports(self, part, name):
        """The one place where a line meets a part; its end is hidden under the symbol, drawn afterwards."""
        if part.kind == 'input':
            return [((1, part.j), RIGHT, (part.x - self.states * (part.state is None), part.y), 0)]
        if part.kind == 'output':
            return [((self.last[0] - 1, part.j), LEFT, (part.x, part.y), 0)]
        if name == 'out':
            return [((math.ceil((part.box[2] + 5 - self.left) / STEP), part.j), RIGHT, (part.box[2] - ROUND, part.y), 0)]
        above = sorted(part.sources, key=lambda source: (self.parts[source].j, self.parts[source].column))   # the lines arrive in the order of their sources
        j = part.j + (0 if len(above) == 1 else round((above.index(name) / (len(above) - 1) - .5) * 2))
        return [((math.floor((part.box[0] - 5 - self.left) / STEP), j), LEFT, (part.x + BACK + 28, self.at((0, j))[1]), 0)]


def _plan(p):
    """Board, lines and points where they cross; wider apart when the lines find no way."""
    parts = _read(p)
    for places in PLACES:
        board, nets = _Board(parts, *places), []
        for source in parts.values():
            net = systems._Net('electrical')
            net.links = [((source.id, 'out'), (part.id, source.id), False) for part in parts.values() if source.id in part.sources]
            nets += [net] if net.links else []
        try:
            systems._route(board, nets)
        except systems._NoRoom as problem:
            reason = problem
            continue
        return board, nets, systems._crossings(nets)
    raise ValueError(f'logic: {reason}')


def _gate(pen, x, y, kind, k=1):
    """One symbol, its inputs on the left. The hollow back of OR and the round of an inverting gate are all that tells them apart."""
    shape, inverted = SHAPES[kind]
    at = lambda a, b: f'{x + a * k:.1f} {y + b * k:.1f}'
    if shape == 'and':
        outline = f'M{at(BACK, -HIGH)}L{at(TIP - HIGH, -HIGH)}A{HIGH * k:.1f} {HIGH * k:.1f} 0 0 1 {at(TIP - HIGH, HIGH)}L{at(BACK, HIGH)}Z'
    elif shape == 'or':
        outline = f'M{at(BACK, -HIGH)}L{at(-30, -HIGH)}Q{at(18, -HIGH)} {at(TIP, 0)}Q{at(18, HIGH)} {at(-30, HIGH)}L{at(BACK, HIGH)}Q{at(BACK + 40, 0)} {at(BACK, -HIGH)}Z'
    else:
        outline = f'M{at(BACK + 6, -HIGH + 4)}L{at(TIP, 0)}L{at(BACK + 6, HIGH - 4)}Z'
    pen.path(outline, FACE, INK, 5 * k ** .5)
    if inverted:
        pen.circle(x + (TIP + ROUND) * k, y, ROUND * k, PLOT, INK, 5 * k ** .5)


def _wires(pen, board, nets, crossings):
    """Every line, then a bridge where two cross, always for the horizontal one, and a dot where the branches of one line meet."""
    colour, width, *_ = systems.LINES['electrical']
    for net in nets:
        for _, spots, corners, _ in systems._lay(board, net, crossings):
            pen.poly([spots[i] for i in corners], stroke=colour, width=width, closed=False)
    for x, y in map(board.at, sorted(crossings)):
        r = 9
        pen.rect(x - r, y - r - 7, 2 * r, r + 7 + width / 2, PLOT)
        pen.line(x, y, x, y + width, colour, width, cap='butt')
        pen.path(f'M{x - r} {y}A{r} {r} 0 0 1 {x + r} {y}', stroke=colour, width=width)
    for net in nets:
        for point in net.near:
            if len(systems._lines_at(net, point)) > 2:
                pen.circle(*board.at(point), 10, INK, PLOT, 2)


def _isolated(pen, gates):
    """Symbols side by side, each with its letter and the stubs of its lines."""
    letters = [_letter(gate) for gate in gates]
    if any('in' in gate for gate in gates):
        raise ValueError('logic: an isolated gate has no "in"; for a circuit, give the inputs and the output')
    if len(gates) > 5:
        raise ValueError(f'logic: {len(gates)} isolated gates; five at most stay readable')
    if len(gates) > 1 and (None in letters or len(set(letters)) < len(letters)):
        raise ValueError('logic: isolated gates need each their own letter')
    first = len(gates) if len(gates) < 4 else math.ceil(len(gates) / 2)
    rows, k, wide, high = [row for row in (gates[:first], gates[first:]) if row], 1.7, 360, 290
    colour, width, *_ = systems.LINES['electrical']
    size = max(first * wide, 760), max(len(rows) * high, 400)
    pen.rect(-size[0] / 2, -size[1] / 2, *size, PLOT, radius=14)
    for r, row in enumerate(rows):
        for i, gate in enumerate(row):
            x, y = (i - (len(row) - 1) / 2) * wide, (r - (len(rows) - 1) / 2) * high - (30 if gate.get('name') else 0)
            for pin in (0,) if gate['type'] == 'not' else (-STEP, STEP):
                pen.line(x - 86 * k, y + pin * k, x + (BACK + 28) * k, y + pin * k, colour, width * 1.4, cap='butt')
            pen.line(x + 30 * k, y, x + 96 * k, y, colour, width * 1.4, cap='butt')
            _gate(pen, x, y, gate['type'], k)
            if gate.get('name'):
                pen.marker(x, y + HIGH * k + 38, gate['name'], r=25)
    return size


def logic(pen, p, t):
    """Isolated gates, or a circuit when the figure has inputs and an output."""
    if 'inputs' not in p and 'output' not in p:
        return _isolated(pen, _gates(p))
    lang = t(0, 1)
    board, nets, crossings = _plan(p)
    room = (LEGEND + 6) * bool(crossings)
    width, height = max(board.width + 40, 760), max(board.height + 2 * room, 400)
    pen.rect(-width / 2, -height / 2, width, height, PLOT, radius=14)
    _wires(pen, board, nets, crossings)
    for part in board.parts.values():
        if part.kind == 'gate':
            _gate(pen, part.x, part.y, part.type)
            if part.letter:
                pen.marker(part.x + {'and': -8, 'or': 2, 'not': -20}[SHAPES[part.type][0]], part.y, part.letter, r=18)
        elif part.kind == 'input':
            if part.state is not None:
                pen.rect(part.x - 42, part.y - 21, 42, 42, FACE, CYAN, 3, 6)
                pen.text(part.x - 21, part.y, part.state, 32, INK, weight=700)
            pen.lines(part.x - board.states - 10, part.y, part.rows[lang], SIZE, INK, 'end', 600, 1.14)
        else:
            pen.lines(part.x + 12, part.y, part.rows[lang], SIZE, INK, 'start', 600, 1.14)
    if crossings:
        systems._draw_legend(pen, [[('dot', None, t('Raccord', 'Joined'), 50), ('hop', None, t('Sans raccord', 'Not joined'), 50)]], 22, board.top + board.height)
    return width, height
