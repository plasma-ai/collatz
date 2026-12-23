"""Check the finite data of the weighted machine and its action in 2V.

Run uv run --no-sync python main.py from this evidence directory. Allow a
few seconds. Both modes use the full local tables, binary prefix rectangles,
specified tree relations and an eight-point orbit. Arithmetic is exact with
the standard library and the repository harness. The induction for arbitrary
words, wall argument and transfer from the tree to valid lines are on paper.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser

A = range(3)
HEADS = ((0, 0, 0), (0, 0, 1), (0, 0, 2), (1, 1, 2))
CODE = ('0', '10', '11')

# Rows by state, columns by symbol. Each entry gives target, write and roof.
SMART = (
    ((2, 1, 2), (3, 1, 1), (3, 2, 1)),
    ((0, 2, 1), (0, 0, 1), (3, 0, 2)),
    ((0, 1, 2), (1, 1, 1), (1, 2, 1)),
    ((2, 2, 1), (2, 0, 1), (1, 0, 2)),
)
BACK = {
    (t, b): (s, a, w) for s, row in enumerate(SMART) for a, (t, b, w) in enumerate(row)
}

# Base phases on the neighbor opposite the incoming direction. Add the pause.
PHASE = (
    ((0, 8, 8), (0, 4, 8), (0, 4, 8)),
    ((7, 7, 7), (11, 11, 11), (11, 3, 3)),
    ((6, 2, 2), (6, 10, 2), (6, 10, 2)),
    ((1, 1, 1), (5, 5, 5), (5, 9, 9)),
)
Tape = dict[int, int]
Rect = tuple[str, str]


def move(s: int, sub: int, p: int, tape: Tape, steps: int) -> tuple[int, int, int]:
    """Run signed roof ticks. Every tape write requires a read at that cell."""
    for _ in range(abs(steps)):
        if steps > 0:
            t, b, roof = SMART[s][tape[p]]
            if sub + 1 < roof:
                sub += 1
            else:
                s, sub, tape[p] = t, 0, b
                p += 1 if s < 2 else -1
        elif sub:
            sub -= 1
        else:
            p -= 1 if s < 2 else -1
            s, tape[p], roof = BACK[s, tape[p]]
            sub = roof - 1
    return s, sub, p


def phase(s: int, sub: int, p: int, tape: Tape) -> int:
    """Read the phase at the current head."""
    return (PHASE[s][tape[p]][tape[p - 1 if s < 2 else p + 1]] + sub) % 12


def check_phase(checker: Checker) -> None:
    """Check the base permutation, suspension and section on every radius-two input."""
    checker.check('base permutation', set(BACK) == set(product(range(4), A)))
    counts = Counter()
    for s, row in enumerate(SMART):
        for a, (_, _, roof) in enumerate(row):
            for sub, left, right, ll, rr in product(range(roof), A, A, A, A):
                tape = {-2: ll, -1: left, 0: a, 1: right, 2: rr}
                before = tape.copy()
                h = phase(s, sub, 0, tape)
                target = move(s, sub, 0, tape, 1)
                counts['step'] += phase(*target, tape) == (h + 1) % 12
                counts['inverse'] += (
                    move(*target, tape, -1) == (s, sub, 0) and tape == before
                )
                counts['section'] += (h % 4 == 0) == ((s, sub, a) in HEADS)
                counts['base'] += (h == 0) == ((s, sub, a) in HEADS and left == 0)
    for key in ('step', 'inverse', 'section', 'base'):
        checker.check(f'1296 phase cases, {key}', counts[key] == 1296, str(counts))


def insert(tape: Tape, p: int) -> Tape:
    """Insert a zero immediately to the left of the head in global coordinates."""
    return {i - (i < p): v for i, v in tape.items()} | {p - 1: 0}


def check_walls(checker: Checker, sign: int) -> None:
    """Use only cells -2 through 0 forward, -2 through 1 backward."""
    counts = Counter()
    n = 36 if sign == 1 else 108
    for (s, sub, a), cells in product(HEADS, product(A, repeat=2 + (sign < 0))):
        tape = {-2: cells[0], -1: cells[1], 0: a}
        if sign < 0:
            tape[1] = cells[2]
        lifted = insert(tape, 0)
        target = move(s, sub, 0, tape, 4 * sign)
        p = target[2]
        counts['local'] += abs(p) <= 1 and (
            tape[-2] == cells[0] or (p == -1 and cells[0] == 0)
        )
        head = (s, sub, 0)
        trace = []
        for j in range(3):
            head = move(*head, lifted, 4 * sign)
            trace.append(head[2])
            if j < 2:
                counts['off base'] += lifted[head[2] - 1] != 0
        counts['insertion'] += head == target and lifted == insert(tape, p)
        if p == -1 and cells[0] == 0:
            counts['left'] += 1
            counts['trace'] += trace == [-1, -2, -1]

    hits = Counter()
    for (s, sub, a), left, right, rr in product(HEADS, A, A, A):
        tape = {-3: left, -2: 0, -1: 0, 0: a, 1: right, 2: rr}
        head = (s, sub, 0)
        for time in (1, 2):
            head = move(*head, tape, 4 * sign)
            if head[2] == -1:
                hits[time] += 1
                break
    checker.check(f'{n} local moves', counts['local'] == n, str(counts))
    checker.check(f'{n} insertions', counts['insertion'] == n, str(counts))
    checker.check(f'{2 * n} intermediate positions', counts['off base'] == 2 * n)
    checker.check(f'{n // 6} left traces', counts['left'] == counts['trace'] == n // 6)
    checker.check(f'first hits, sign {sign}', hits == {1: 81, 2: 27}, str(hits))


def lift(s: int, sub: int, p: int, val: Tape, col: Tape) -> tuple[int, int, int, int]:
    """Translate colors on the three written cells and return the source tag."""
    old = [val[i] for i in range(p - 2, p + 1)]
    target = move(s, sub, p, val, 4)
    before = after = col[p - 3]
    tag = col[p - 1]
    for i, symbol in enumerate(old, p - 2):
        before = (before + 1) % 3 if i < p and symbol == 0 else 0
        after = (after + 1) % 3 if i < target[2] and val[i] == 0 else 0
        if col[i] != before:
            tag = -1
        col[i] = (col[i] - before + after) % 3
    return *target, tag


def rectangle(s: int, sub: int, p: int, val: Tape, col: Tape) -> Rect:
    """Keep the value at -3 and all cells past max(val) in the free suffixes."""
    head = HEADS.index((s, sub, val[p]))
    cells = {i: CODE[col[i]] + CODE[v] for i, v in val.items()}
    left = ''.join(cells[i] for i in range(p - 1, -3, -1)) + CODE[col[-3]]
    right = f'{head:02b}' + CODE[col[p]]
    return left, right + ''.join(cells[i] for i in range(p + 1, max(val) + 1))


def partition(rects: list[Rect]) -> bool:
    """Mark the common binary grid using one integer bit mask per column."""
    width = max(len(u) for u, _ in rects)
    height = max(len(v) for _, v in rects)
    columns = [0] * (1 << width)
    for u, v in rects:
        dx = 1 << (width - len(u))
        dy = 1 << (height - len(v))
        x = int(u, 2) * dx
        mask = ((1 << dy) - 1) << (int(v, 2) * dy)
        for i in range(x, x + dx):
            if columns[i] & mask:
                return False
            columns[i] |= mask
    return all(column == (1 << (1 << height)) - 1 for column in columns)


def check_lift(checker: Checker) -> None:
    """Refine the right prefix by one whole cell exactly on a right move."""
    domain = []
    image = []
    counts = Counter()
    mass = Counter()
    shifts = Counter()
    valid = 0
    mismatches = 0
    for (s, sub, a), left, right in product(HEADS, A, A):
        base = {-2: left, -1: right, 0: a}
        dp = move(s, sub, 0, base.copy(), 4)[2]
        shifts[dp] += 1
        for colors in product(A, repeat=4):
            val = base.copy()
            col = dict(enumerate(colors, -3))
            new_val, new_col = val.copy(), col.copy()
            t, pause, p, tag = lift(s, sub, 0, new_val, new_col)

            # Test the defining equations against actual neighboring colors.
            for head, values, track in ((0, val, col), (p, new_val, new_col)):
                legal = all(
                    track[i]
                    == ((track[i - 1] + 1) % 3 if i < head and values[i] == 0 else 0)
                    for i in (-2, -1, 0)
                )
                mismatches += legal != (tag >= 0)
            valid += tag >= 0

            for v, c in product(A, repeat=2) if dp == 1 else [(0, 0)]:
                if dp == 1:
                    val[1] = new_val[1] = v
                    col[1] = new_col[1] = c
                u, w = rectangle(s, sub, 0, val, col)
                domain.append((u, w))
                image.append(rectangle(t, pause, p, new_val, new_col))
                counts[tag] += 1
                mass[tag] += Fraction(1, 1 << (len(u) + len(w)))
    checker.check('36 moves, 12 right', shifts.total() == 36 and shifts[1] == 12)
    checker.check('108 valid triples, both directions', valid == 108 and not mismatches)
    checker.check('10692 sources', partition(domain) and len(domain) == 10692)
    checker.check('10692 images', partition(image) and len(image) == 10692)
    checker.check('tag counts', counts == {-1: 10296, 0: 364, 1: 28, 2: 4}, str(counts))
    checker.check(
        'tag measures', [256 * mass[j] for j in range(-1, 3)] == [236, 14, 5, 1]
    )


def tree_identity(word: str) -> bool:
    """Close the sections under first letters, with products acting right to left."""
    rules = {
        'a': ('102', '  a'),
        'b': ('012', 'd  '),
        'c': ('021', 'b  '),
        'd': ('021', 'c  '),
    }
    pending = [word]
    seen = {''}
    while pending:
        w = pending.pop()
        if w in seen:
            continue
        seen.add(w)
        for root in A:
            i = root
            section = ''
            for letter in reversed(w):
                perm, sections = rules[letter]
                section = sections[i].strip() + section
                i = int(perm[i])
            if i != root:
                return False
            pending.append(section)
    return True


def check_actions(checker: Checker) -> None:
    """Check selected tree orders and the action of ad between two walls."""
    checker.check(
        'tree involutions and Klein relations',
        all(tree_identity(w) for w in ('aa', 'bb', 'cc', 'dd', 'bcd', 'cbd')),
    )
    for letter, order in zip('bcd', (4, 12, 36), strict=True):
        word = 'a' + letter
        checker.check(
            f'tree order of {word}',
            tree_identity(word * order)
            and all(
                not tree_identity(word * (order // p)) for p in (2, 3) if order % p == 0
            ),
        )
    val = dict.fromkeys(range(-3, 3), 0)
    col = val.copy()
    val[-1] = col[2] = 1
    head = (0, 0, 0)
    tags = []
    triples = []
    for _ in range(5):
        p = head[2]
        triples.append(''.join(str(val[i]) for i in range(p - 2, p + 1)))
        s, sub, p, tag = lift(*head, val, col)
        head = (s, sub, p)
        tags.append(tag)
    checker.check('two walls', tags == [-1, 1, 0, 0, -1], str(tags))
    checker.check('four distinct dates', triples[1:] == ['100', '111', '121', '000'])
    orbit = [0]
    for _ in range(36):
        i = orbit[-1]
        if tags[(i + 1) // 2] in (0, 1):
            i += 1 if i % 2 else -1
        orbit.append(i ^ 1)
    checker.check('eight-cycle of ad', orbit[:9] == [0, 1, 3, 5, 7, 6, 4, 2, 0])
    checker.check('global witness for (ad)^36', orbit[36] == 7)


def main() -> int:
    """Check local dynamics, the prefix partitions and the two actions."""
    evidence_parser('Check the 2V machine and tree data.').parse_args()
    checker = Checker()
    check_phase(checker)
    for sign in (1, -1):
        check_walls(checker, sign)
    check_lift(checker)
    check_actions(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
