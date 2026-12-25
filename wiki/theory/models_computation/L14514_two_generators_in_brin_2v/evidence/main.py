"""Check the signs, component cycles, tape witnesses and eight-leaf diagrams.

Run uv run --no-sync python main.py here. Allow a second in either mode.
--quick skips only the finite group enumeration. All inputs are below.
Only exact integer and string operations and the repository harness are used.
The passage to arbitrary configurations and words is proved on paper.
"""

from __future__ import annotations

from collections import defaultdict
from math import lcm

from tools import Checker, evidence_parser

Perm = tuple[int, ...]
Partition = frozenset[tuple[int, ...]]


def then(first: Perm, second: Perm) -> Perm:
    """Compose in order of application."""
    return tuple(second[i] for i in first)


def order(perm: Perm) -> int:
    """Take the least common multiple of the cycle lengths."""
    remaining = set(range(len(perm)))
    result = 1
    while remaining:
        start = i = min(remaining)
        length = 0
        while i in remaining:
            remaining.remove(i)
            length += 1
            i = perm[i]
        if i != start:
            raise ValueError('Not a permutation')
        result = lcm(result, length)
    return result


def check_tree(checker: Checker) -> None:
    """Build level permutations from the three sections in L14491, Theorem 4A."""
    # Each entry gives the root permutation and the sections in input order.
    rules = {
        'a': ((1, 0, 2), '..a'),
        'b': ((0, 1, 2), 'd..'),
        'c': ((0, 2, 1), 'b..'),
        'd': ((0, 2, 1), 'c..'),
    }
    level = dict.fromkeys('.abcd', (0,))
    signs = [1] * 4
    for depth in range(1, 4):
        width = 3 ** (depth - 1)
        level = {
            name: tuple(root[i] * width + j for i in range(3) for j in level[secs[i]])
            for name, (root, secs) in rules.items()
        } | {'.': tuple(range(3 * width))}
        if depth >= 2:
            checker.check(
                f'level {depth} involutions', all(order(level[g]) == 2 for g in 'abcd')
            )
            swaps = [sum(i < j for i, j in enumerate(level[g])) for g in 'abcd']
            expected = [4, 1, 3, 4] if depth == 2 else [13, 4, 10, 12]
            checker.check(f'level {depth} transpositions', swaps == expected, str(swaps))
            signs = [s * (-1) ** k for s, k in zip(signs, swaps)]
    checker.check('product of level signs on a,b,c,d', signs == [-1, -1, -1, 1])
    a, b, c, d = (level[g] for g in 'abcd')
    x = then(b, a)
    checker.check(
        'level three d = bc and Xd = ac', d == then(c, b) and then(d, x) == then(c, a)
    )
    orders = (order(x), order(d), order(then(d, x)))
    checker.check('level three orders of X,Y,XY', orders == (4, 2, 12), str(orders))


# L14491, Section 2. Rows by state, columns by symbol. Write on the last tick.
RULES = (
    ((2, 1, 2), (3, 1, 1), (3, 2, 1)),
    ((0, 2, 1), (0, 0, 1), (3, 0, 2)),
    ((0, 1, 2), (1, 1, 1), (1, 2, 1)),
    ((2, 2, 1), (2, 0, 1), (1, 0, 2)),
)
HEADS = ((0, 0, 0), (0, 0, 1), (0, 0, 2), (1, 1, 2))
CODE = ('0', '10', '11')


def trace(
    head: int, values: str, colors: str, dates: int
) -> tuple[str, list[tuple[str, str]]]:
    """Read values from -2, colors from -3 and pad both tapes by zeros."""
    val = defaultdict(int, enumerate(map(int, values), -2))
    col = defaultdict(int, enumerate(map(int, colors), -3))
    p = 0
    state, pause, symbol = HEADS[head]
    if symbol != val[p]:
        raise ValueError('Head and initial symbol disagree')
    tags = ''
    points = []

    def required(cells: range) -> list[int]:
        seed = col[cells.start - 1]
        result = []
        for i in cells:
            seed = (seed + 1) % 3 if i < p and val[i] == 0 else 0
            result.append(seed)
        return result

    for date in range(dates):
        # Record sheet zero in recentered coordinates, with infinite zero tails.
        h = HEADS.index((state, pause, val[p]))
        if date:
            cells = {i: CODE[col[i]] + CODE[val[i]] for i in set(col) | set(val)}
            left = ''.join(cells[i] for i in range(p - 1, min(cells) - 1, -1))
            right = f'0{h:02b}' + CODE[col[p]]
            right += ''.join(cells[i] for i in range(p + 1, max(cells) + 1))
            points.append((left.rstrip('0'), right.rstrip('0')))

        window = range(p - 2, p + 1)
        old = required(window)
        tags += str(col[p - 1]) if old == [col[i] for i in window] else 'W'
        if date + 1 == dates:
            break
        for _ in range(4):
            target, write, duration = RULES[state][val[p]]
            pause += 1
            if pause == duration:
                val[p], state, pause = write, target, 0
                p += 1 if target < 2 else -1
        # A wall cuts an edge but does not reset the color errors.
        for i, x, y in zip(window, old, required(window)):
            col[i] = (col[i] + y - x) % 3
    return tags, points


def component(tags: str, fixed: str) -> int:
    """Check one full cycle, crossing the labeled edge before flipping sheets."""
    stops = 'W' + fixed
    if tags[0] not in stops or tags[-1] not in stops:
        return 0
    size = 2 * (len(tags) - 1)
    edge = list(range(size))
    for i, label in enumerate(tags[1:-1], 1):
        if label not in stops:
            edge[2 * i - 1], edge[2 * i] = 2 * i, 2 * i - 1
    cycle = [0, *range(1, size, 2), *range(size - 2, 0, -2)]
    if [edge[i] ^ 1 for i in cycle] != cycle[1:] + [0]:
        return 0
    return size


def check_orders(checker: Checker) -> None:
    """Check the legal run bounds, path shapes and two cut configurations."""
    # Leave multiples of nine free. At arguments 1 to 12 the only one is 9.
    labels = ''.join('0' if i % 3 else '1' if i % 9 else '?' for i in range(1, 15))
    checker.check(
        'b and c cuts modulo nine',
        all('0' in labels[i : i + 2] and '1' in labels[i : i + 6] for i in range(9)),
    )
    short, long = labels[1:4], labels[5:12].replace('?', '2')
    checker.check('ab at arguments 2 to 4', short == '010' and component(short, '0') == 4)
    orders = [component(long, '1')]
    checker.check('ac at arguments 6 to 12', long == '1002001' and orders == [12])
    periods = [component('W' + long[1:i] + 'W', '1') for i in range(1, 7)]
    checker.check('one through six pairs', periods == [2, 4, 6, 8, 10, 12])
    witnesses = (
        (3, '22212', '022', 'W020W', ('011001111', '0010011')),
        (2, '202', '10101', '10000W', ('0111', '01100111')),
    )
    for h, values, colors, expected, start in witnesses:
        tags, points = trace(h, values, colors, len(expected))
        n = 2 * (len(expected) - 1)
        checker.check(f'{n} points, tags {expected}', tags == expected, tags)
        checker.check(f'{n} points, first pair', points[0] == start, str(points[0]))
        checker.check(f'{n} points, distinct dates', 2 * len(set(points)) == n)
        orders.append(component(tags, '1'))
        checker.check(f'ac cycle of length {n}', orders[-1] == n)
    checker.check('full ac order', lcm(*periods) == lcm(*orders) == 120)


def split(*indices: int) -> Partition:
    """Represent each unsplit cylinder by its two children in prefix order."""
    cells = []
    for i in range(4):
        if i in indices:
            cells.extend([(2 * i,), (2 * i + 1,)])
        else:
            cells.append((2 * i, 2 * i + 1))
    return frozenset(cells)


def image(perm: Perm, part: Partition) -> Partition:
    """Keep the order within each block so a hidden child swap fails."""
    return frozenset(tuple(perm[i] for i in cell) for cell in part)


def targets(first: Perm, second: Perm, source: Partition) -> list[Partition]:
    """Apply the factors in written order, keeping every required split."""
    result = []
    part = source
    for _ in range(4):
        part = frozenset(
            tuple(i for i in cell if i in block)
            for cell in part
            for block in source
            if set(cell).intersection(block)
        )
        part = image(second, image(first, part))
        result.append(part)
    return result


def check_diagrams(checker: Checker, quick: bool) -> None:
    """Test the eight leaves, independently of the tree and tape examples."""
    g = (2, 3, 4, 5, 0, 1, 6, 7)
    h = (1, 0, 4, 5, 6, 7, 2, 3)
    gi = tuple(g.index(i) for i in range(8))
    hi = tuple(h.index(i) for i in range(8))
    x, y = split(), split(0)
    checker.check('invariant diagrams', image(g, x) == x and image(h, y) == y)
    orders = tuple(map(order, (g, h, then(g, h), then(h, g))))
    checker.check('orders of g,h,gh,hg', orders == (3, 6, 4, 4), str(orders))
    # Y refines X, so the intermediate partition in either product is Y.
    s, d = image(gi, y), image(hi, y)
    checker.check('one-step sources', s == split(2) and d == split(0))
    t = targets(g, h, s)
    r = targets(h, g, d)
    checker.check('gh targets', t == [split(0)] + [split(0, 2)] * 3)
    checker.check('hg targets', r == [split(1)] + [split(0, 1)] * 3)
    checker.check(
        'fourth targets exchanged', image(g, t[-1]) == r[-1] and image(h, r[-1]) == t[-1]
    )
    checker.check('valid cancellation', image(h, r[-1]) == image(gi, r[-1]))
    checker.check(
        'reversed cancellation fails',
        image(g, r[-1]) == split(1, 2) != split(0, 3) == image(hi, r[-1]),
    )
    if quick:
        print('Quick mode omits the eight-leaf group enumeration.')
        return
    pending = [tuple(range(8))]
    group = set(pending)
    while pending:
        current = pending.pop()
        for f in (g, h):
            element = then(current, f)
            if element not in group:
                group.add(element)
                pending.append(element)
    checker.check('order of the eight-leaf group', len(group) == 192, str(len(group)))


def main() -> int:
    """Replay the finite calculations for the two examples."""
    args = evidence_parser('Check the two generators and eight leaves.').parse_args()
    checker = Checker()
    check_tree(checker)
    check_orders(checker)
    check_diagrams(checker, args.quick)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
