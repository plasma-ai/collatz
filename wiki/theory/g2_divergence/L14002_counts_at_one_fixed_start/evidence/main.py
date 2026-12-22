"""Compare forward and reverse counts for both meeting deadlines.

Run from the claim directory with
uv run --no-sync python evidence/main.py

Both modes take a few seconds. All comparisons are finite. The proof
gives the estimates for arbitrarily large times and the escape case.
"""

from __future__ import annotations

from collections.abc import Iterator
from itertools import combinations

from tools import Checker, evidence_parser


def clock(x: int, t: int) -> tuple[int, int]:
    """Return the endpoint and number of odd departures."""
    j = 0
    for _ in range(t):
        if x % 2:
            j += 1
            x = 3 * x + 1
        x //= 2
    return x, j


def predecessors(z: int, t: int, j: int) -> Iterator[int]:
    """Reverse exactly t shortcuts from z, retaining units with j odd steps."""
    if j == 0:
        yield z << t
        return
    for d in range(t - j + 1):
        v = z << d
        if v % 9 in (2, 8):
            yield from predecessors((2 * v - 1) // 3, t - d - 1, j - 1)


def twice_delay() -> tuple[int, int, int, int]:
    """Compare all starts through the inclusive cutoff, including even starts."""
    rows = matches = even = boundary = 0
    for x in range(1, 32, 2):
        if x % 3 == 0:
            continue
        for k in range(2, 11):
            z, j = clock(x, k)
            limit = k << k
            direct = [
                y
                for y in range(1, limit + 1)
                if y % 3 and clock(y, 2 * k) == clock(x << k, 2 * k)
            ]
            reverse = sorted(y for y in predecessors(z, 2 * k, j) if y <= limit)
            if direct != reverse:
                raise ValueError((x, k, direct, reverse))
            rows += 1
            matches += len(direct)
            even += sum(y % 2 == 0 for y in direct)
            boundary += limit in direct
    return rows, matches, even, boundary


def lists(total: int, length: int) -> Iterator[tuple[int, ...]]:
    """Generate positive gap lists with prescribed sum."""
    for cuts in combinations(range(1, total), length - 1):
        yield tuple(b - a for a, b in zip((0, *cuts), (*cuts, total), strict=True))


def lifts(z: int, h: int, j: int, length: int) -> Iterator[int]:
    """Select a class modulo a power of three for each initial gap list."""
    for g in range(length, h - j + length + 1):
        for gaps in lists(g, length):
            added = sum(3 ** (length - 1 - i) << sum(gaps[:i]) for i in range(length))
            modulus = 3 ** (length + 1)
            residue = (added + 3**length) * pow(2, -g, modulus) % modulus
            for v in predecessors(z, h - g, j - length):
                if v % 2 and v % modulus == residue:
                    yield ((v << g) - added) // 3**length


def ternary() -> tuple[int, int]:
    """Compare every interior split against direct starts equal to one mod six."""
    rows = matches = 0
    for z in range(1, 24, 2):
        if z % 3 == 0:
            continue
        for j in range(2, 7):
            for h in range(2 * j - 2, 2 * j + 3):
                limit = (z << h) // 3**j
                direct = [y for y in range(1, limit + 1, 6) if clock(y, h) == (z, j)]
                for length in range(1, j):
                    if sorted(lifts(z, h, j, length)) != direct:
                        raise ValueError((z, h, j, length))
                    rows += 1
                    matches += len(direct)
    return rows, matches


def odd_return(v: int) -> int:
    """Take one step on the odd sites."""
    v = 3 * v + 1
    return v // (v & -v)


def first_depth(x: int, y: int, n: int) -> bool:
    """Check the first common odd depth directly."""
    for _ in range(n):
        if x == y:
            return False
        x, y = odd_return(x), odd_return(y)
    return x == y


def intermediate() -> tuple[int, int, int]:
    """Cut at t, impose both counts and check the first depth when v differs."""
    rows = matches = alternatives = 0
    for x in (1, 7, 19, 31, 37, 73, 97, 127):
        for k, t in ((1, 5), (2, 10), (3, 15), (4, 20)):
            s = t - k
            b = clock(x, s)[0]
            for r in range(5):
                z, j = clock(x, s + r)
                limit = (z << (t + r)) // 3**j
                direct = [
                    y
                    for y in range(1, limit + 1, 2)
                    if y % 3 and clock(y, t + r) == (z, j)
                ]
                found = []
                for i in range(min(j, r) + 1):
                    for v in predecessors(z, r, i):
                        q = j - i
                        for y in range(1, (v << t) // 3**q + 1, 2):
                            if not y % 3 or clock(y, t) != (v, q):
                                continue
                            found.append(y)
                            if v != b:
                                a = next(
                                    d
                                    for d in range(1, r + 1)
                                    if clock(v, d)[0] == clock(b, d)[0]
                                )
                                n = clock(x, s + a)[1]
                                if not first_depth(x, y, n):
                                    raise ValueError((x, y, n))
                                alternatives += 1
                if sorted(found) != direct:
                    raise ValueError((x, k, t, r))
                rows += 1
                matches += len(direct)
    return rows, matches, alternatives


def main() -> int:
    """Check all three finite comparisons and their sample sizes."""
    evidence_parser(__doc__).parse_args()
    chk = Checker()
    chk.check(
        'Twice the delay, including even starts and ties',
        twice_delay() == (99, 455, 358, 8),
    )
    chk.check('Prescribed ternary classes', ternary() == (600, 184))
    chk.check('Intermediate sites and first depths', intermediate() == (160, 624, 194))
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
