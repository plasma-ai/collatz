"""Complete constant-height twisted graphs for L1082, H=1,...,20.

Exact integers, complete reachable-set closure, and a return-path check for
every height-sign reversal; no period cutoff or external inputs.
"""

from __future__ import annotations

from collections import deque
from fractions import Fraction

from tools import Checker, evidence_parser

EXPECTED = (
    (0, 0),
    (0, 0),
    (4, 0),
    (2, 0),
    (23, 1),
    (4, 0),
    (119, 1),
    (89, 0),
    (431, 0),
    (320, 0),
    (1853, 1),
    (396, 0),
    (7111, 2),
    (5031, 1),
    (29287, 0),
    (19490, 0),
    (118385, 2),
    (8673, 0),
    (469889, 1),
    (313981, 1),
)


def valuation(n: int) -> int:
    """Return the exact 2-adic valuation of a nonzero integer."""
    if n == 0:
        raise ValueError('a zero transition has no 2-adic valuation')
    return (abs(n) & -abs(n)).bit_length() - 1


def parameter(height: int) -> int:
    """Remove precisely the 3-part of the height forcing."""
    c = 2**height - 1
    while c % 3 == 0:
        c //= 3
    return c


def successors(x: int, height: int, c: int) -> tuple[int, ...]:
    """List the normal edge and every permitted height-sign reversal."""
    n = 3 * x - c
    alpha = valuation(n)
    y = n // 2**alpha
    return (y, -y) if alpha > height else (y,)


def graph(height: int, limit: int = 1_000_000) -> dict[int, tuple[int, ...]]:
    """Close the seed-reachable graph, failing on unfinished exploration."""
    c = parameter(height)
    pending = deque(range(1, (c - 1) // 3 + 1, 2))
    edges: dict[int, tuple[int, ...]] = {}
    while pending:
        x = pending.popleft()
        if x in edges:
            continue
        if len(edges) >= limit:
            raise RuntimeError('reachable graph is not closed at the resource ceiling')
        edges[x] = successors(x, height, c)
        pending.extend(y for y in edges[x] if y not in edges)
    return edges


def reaches(edges: dict[int, tuple[int, ...]], start: int, target: int) -> bool:
    """Decide reachability in an explicitly closed finite graph."""
    pending = [start]
    seen: set[int] = set()
    while pending:
        x = pending.pop()
        if x == target:
            return True
        if x in seen:
            continue
        seen.add(x)
        pending.extend(edges[x])
    return False


def rho(word: list[int]) -> int:
    """Compute the forcing-one numerator of an odd-step word."""
    out = exponent = 0
    for e in word:
        out = 3 * out + 2**exponent
        exponent += e
    return out


def forcing_control(checker: Checker) -> None:
    """Preserve an integer constant-height cycle with forcing 59."""
    w = [1, 1, 1, 1, 1, 5]
    t, a, height, force = 3, 5, 2, 59
    delta = 2 ** (2 * a) - 3 ** (2 * t)
    xs = [Fraction(force * rho(w[i:] + w[:i]), delta) for i in range(2 * t)]
    hs = [sum((w + w)[i : i + t]) - a for i in range(2 * t)]
    us = [
        Fraction(2) ** (-min(h, 0)) * (xs[i] - Fraction(2) ** h * xs[(i + t) % (2 * t)])
        for i, h in enumerate(hs)
    ]
    ws = [int((1 if h > 0 else -1) * u / 3) for h, u in zip(hs, us, strict=True)]
    checker.check(
        'forcing control is an integer cycle', all(x.denominator == 1 for x in xs)
    )
    checker.check(
        'forcing control has constant height two', all(abs(h) == height for h in hs)
    )
    checker.check(
        'forcing control has integral scaled differences',
        all((u / 3).denominator == 1 for u in us),
    )
    checker.check(
        'forcing-one plus conductor fails on control', rho(w) % (2**a + 3**t) != 0
    )
    reversal = False
    for i in range(2 * t):
        alpha = w[i] + min(hs[(i + 1) % (2 * t)], 0) - min(hs[i], 0)
        sign = 1 if hs[i] == hs[(i + 1) % (2 * t)] else -1
        checker.check(
            'forcing control transition',
            2**alpha * ws[(i + 1) % (2 * t)] == sign * (3 * ws[i] - force),
        )
        if sign == -1:
            reversal = True
            checker.check('forcing control switch threshold', alpha > height)
    checker.check(
        'forcing control has a closed switched walk', reversal and ws[t:] == ws[:t]
    )


def main() -> int:
    """Check the complete declared height range and the control cases."""
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker(quiet=True)
    checker.check('return detector finds a cycle', reaches({1: (2,), 2: (1,)}, 2, 1))
    checker.check(
        'return detector rejects a transient edge',
        not reaches({1: (2,), 2: (2,)}, 2, 1),
    )
    try:
        graph(4, limit=1)
    except RuntimeError:
        checker.check('unfinished exploration fails', True)
    else:
        checker.check('unfinished exploration fails', False)
    for height, expected in enumerate(EXPECTED, 1):
        c = parameter(height)
        edges = graph(height)
        flips = [(x, yy[1]) for x, yy in edges.items() if len(yy) == 2]
        checker.check(f'H={height} exact counts', (len(edges), len(flips)) == expected)
        checker.check(
            f'H={height} all crossing seeds included',
            all(x in edges for x in range(1, (c - 1) // 3 + 1, 2)),
        )
        for x, yy in edges.items():
            alpha = valuation(3 * x - c)
            normal = yy[0]
            checker.check(
                'odd nonzero vertex and exact normal edge',
                x % 2 == normal % 2 == 1
                and x != 0
                and normal != 0
                and 2**alpha * normal == 3 * x - c,
            )
            checker.check('reachable graph closed', all(y in edges for y in yy))
            checker.check(
                'all and only permitted switches',
                (len(yy) == 2) == (alpha > height)
                and (len(yy) == 1 or yy[1] == -normal),
            )
        for x, y in flips:
            checker.check(
                f'H={height} reversed edge is transient', not reaches(edges, y, x)
            )
        print(f'H={height}: {len(edges)} vertices, {len(flips)} reversal edges, closed')
    forcing_control(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
