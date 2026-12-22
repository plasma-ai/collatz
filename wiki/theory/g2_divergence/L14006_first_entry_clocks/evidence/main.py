"""Check first entry by shortcut date, odd count and site.

Run from the claim directory with
uv run --no-sync python evidence/main.py

Both modes keep a shortcut cutoff, including for zero odd cost.
The full run uses twelve steps and --quick uses seven.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from collections.abc import Iterator
from fractions import Fraction

from tools import Checker, evidence_parser

SITES = ((1,), (1, 2), (1, 5, 8), (7, 11, 13))
CLOCKS = ((1, 1), (0, 1), (2, 3))
Entry = tuple[int, int, int, int]
Rows = tuple[Counter[Entry], dict[Entry, Fraction]]


def step(v: int) -> int:
    """Take one shortcut."""
    return (3 * v + 1) // 2 if v % 2 else v // 2


def forward(sites: tuple[int, ...], limit: int) -> Rows:
    """Every hit by the cutoff starts at most 2**limit times its site."""
    hits: Counter[Entry] = Counter()
    mass: dict[Entry, Fraction] = defaultdict(Fraction)
    for x in range(1, (max(sites) << limit) + 1):
        v = x
        departures = []
        for t in range(limit + 1):
            if v in sites:
                hits[x, t, sum(departures), v] += 1
                for p, q in CLOCKS:
                    cost = sum(p if odd else q for odd in departures)
                    mass[p, q, cost, v] += Fraction(1, x)
                break
            departures.append(v % 2)
            v = step(v)
    return hits, mass


def inverse(z: int, limit: int, *, strict: bool) -> Iterator[tuple[int, int, int]]:
    """Read parents backwards, optionally enforcing the strict prefix tilt."""
    stack = [(z, 0, 0)]
    while stack:
        v, t, i = stack.pop()
        if strict and t and v**128 <= z**128 << t:
            continue
        yield v, t, i
        if t < limit:
            stack.append((2 * v, t + 1, i))
            if v % 3 == 2:
                stack.append(((2 * v - 1) // 3, t + 1, i + 1))


def boundary(z: int, sites: tuple[int, ...], limit: int) -> Iterator[Entry]:
    """Give sign, date, odd count and site for the two suffixes."""
    v, i = z, 0
    entered = expired = False
    for d in range(limit + 1):
        if v**128 << d < z**128:
            expired = True
        if expired and not entered:
            return
        if v in sites:
            if expired:
                yield -1, d, i, v
                return
            if not entered:
                yield 1, d, i, v
                entered = True
        i += v % 2
        v = step(v)


def grouped(sites: tuple[int, ...], limit: int) -> Rows:
    """Combine strict prefixes with the signed shifts at each origin once."""
    origins = {z for y in sites for z, _, _ in inverse(y, limit, strict=False)}
    hits: Counter[Entry] = Counter()
    mass: dict[Entry, Fraction] = defaultdict(Fraction)
    for z in origins:
        for sign, d, j, y in boundary(z, sites, limit):
            for x, t, i in inverse(z, limit - d, strict=True):
                hits[x, t + d, i + j, y] += sign
                for p, q in CLOCKS:
                    cost = p * i + q * (t - i) + p * j + q * (d - j)
                    mass[p, q, cost, y] += Fraction(sign, x)
    return hits, {key: value for key, value in mass.items() if value}


def main() -> int:
    """Compare signed source multiplicities and reciprocal clock weights."""
    args = evidence_parser(__doc__).parse_args()
    limit = 7 if args.quick else 12
    chk = Checker()
    chk.check(
        'Entry at 5, internal visit at 8, expiry at 2 and return at 1',
        list(boundary(3, (1, 5, 8), limit)) == [(1, 1, 1, 5), (-1, 5, 2, 1)],
    )
    chk.check(
        'Repeated visits on the cycle with and without expiry',
        list(boundary(1, (1, 2), limit)) == [(1, 0, 0, 1)]
        and list(boundary(2, (1, 2), limit)) == [(1, 0, 0, 2), (-1, 1, 0, 1)],
    )
    for sites in SITES:
        direct, weights = forward(sites, limit)
        signed, projected = grouped(sites, limit)
        chk.check(
            f'First entries by source, date, odd count and site for {sites}',
            direct == signed,
        )
        chk.check(f'Three clock weights by site for {sites}', weights == projected)
        if sites == (1, 5, 8):
            chk.check(
                'Starts 5 and 3 enter at dates zero and one with no even steps',
                projected.get((0, 1, 0, 5)) == Fraction(8, 15),
            )
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
