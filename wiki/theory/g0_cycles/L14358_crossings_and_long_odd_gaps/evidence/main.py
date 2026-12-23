"""Check the finite crossing bounds for L14358.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L14358_crossings_and_long_odd_gaps/evidence/main.py

Both modes check all eight predecessor trees, the two parity counts,
first descent below one million and the joint bounds for gaps 3 to 7.
Allow a few seconds for exact Python integers and fractions. Only the
standard library and the repository checker are needed. No instance of
a nontrivial cycle or general reduction to the tables is tested.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction as F
from functools import cache
from itertools import product

from tools import Checker, evidence_parser

CAP = F(5057, 100)
BINARY = (1, 2)
GAPS = tuple(range(1, 8))
FORWARD = {3: (2, 1), 5: (2, 2, 1)}
LABELS = {3: (6, 9), 5: (24, 18, 27)}


@dataclass(frozen=True)
class Node:
    """The two paths read forwards, with all numerators over a common D."""

    left: tuple[int, ...]
    right: tuple[int, ...]
    labels: tuple[tuple[int, int], ...]
    den: int

    def children(self):
        (a, b), (c, d) = self.labels[-2:]
        old = tuple((3 * s, 3 * t) for s, t in self.labels)
        den = 3 * self.den
        for g, f in product(BINARY, repeat=2):
            x = (a << g, (b << g) - self.den)
            y = (c << f, (d << f) - self.den)
            if (x[0] * y[1] - y[0] * x[1]) % den:
                continue
            labels = old + (x, y)
            if any(
                81 * s >= 4096 * u and 81 * t - 4096 * v >= den
                for s, t in (x, y)
                for u, v in labels
            ):
                continue
            if any(
                81 * s >= 4096 * u and 81 * t - 4096 * v >= den
                for s, t in old
                for u, v in (x, y)
            ):
                continue
            yield Node((g,) + self.left, (f,) + self.right, labels, den)


def tree(h, k):
    """Expand all surviving branches, retaining depth 44 to detect failure."""
    level = [Node((), (), ((1 << h, k), (1, 0)), 1)]
    rows = list(level)
    for _ in range(44):
        level = [child for row in level for child in row.children()]
        rows.extend(level)
        if not level:
            break
    return rows


@dataclass(frozen=True)
class Record:
    """One choice of the arm on which the first long gap occurs."""

    h: int
    on_x: bool
    word: tuple[int, ...]
    a: int
    b: int
    c: int
    t: int
    den: int
    least: int
    largest: int

    def fits(self, longest):
        if longest[:len(self.word)] != self.word:
            return False
        if not self.on_x:
            return True
        tail = longest[len(self.word):]
        forced = FORWARD[self.h]
        return tail[:len(forced)] == forced[:len(tail)]

    def binary_class(self):
        modulus = 2 * self.a
        return modulus, (self.a + self.b) * pow(self.den, -1, modulus) % modulus


def records(trees, parity):
    for h in (3, 5):
        for row in trees[h, 1]:
            x, y = row.labels[-2:]
            sizes = [s for s, _ in row.labels] + [s * row.den for s in LABELS[h]]
            for on_x, word, (a, b), (c, d) in (
                (True, row.left, x, y), (False, row.right, y, x)
            ):
                t, remainder = divmod(a * d - b * c, row.den)
                if remainder:
                    raise ArithmeticError('A surviving determinant is not integral')
                if (c * (-1)**parity + t) % 3:
                    yield Record(
                        h, on_x, word, a, b, c, t, row.den, min(sizes), max(sizes)
                    )


@cache
def extensions(residue, first):
    """All extreme nominal numerators over 81 for four further steps."""
    states = [(residue, 1, 1, 1)]
    for choices in (first, GAPS, GAPS, GAPS):
        children = []
        for v, slope, low, high in states:
            for g in choices:
                parent, rem = divmod((v << g) - 1, 3)
                if rem or parent % 3 == 0:
                    continue
                size = slope << g
                children.append((parent, size, min(3 * low, size), max(3 * high, size)))
        states = children
    return {(low, high) for _, _, low, high in states}


def candidates(pool, u):
    """Add the opposite path and retain intervals for the common minimum."""
    rows = set()
    for rec in pool:
        v = (rec.c * u + rec.t) * pow(rec.a, -1, 243) % 243
        first = GAPS if rec.on_x else BINARY
        key = (rec.h, len(rec.word), rec.on_x)
        scale = 81 * rec.a
        for low, high in extensions(v, first):
            least = min(81 * rec.least, rec.c * low)
            largest = max(81 * rec.largest, rec.c * high)
            if 100 * largest <= 5057 * least:
                rows.add((
                    rec.binary_class(), key, F(largest, scale) / CAP, F(least, scale)
                ))
    return rows


def joint_bound(pool, e):
    """Keep a common residue, charged path, binary class and height."""
    best = 1 + int(e == 4)
    for u in range((-1)**e % 3, 243, 3):
        rows = candidates(pool, u)
        for modulus, residue in {row[0] for row in rows}:
            compatible = [
                (key, lo, hi) for (m, v), key, lo, hi in rows
                if m <= modulus and residue % m == v
            ]
            for low, high in extensions(u, (e,)):
                left, right = F(high, 81) / CAP, F(low, 81)
                if left > right:
                    continue
                points = {left} | {lo for _, lo, _ in compatible if left <= lo <= right}
                for z in points:
                    keys = {key for key, lo, hi in compatible if lo <= z <= hi}
                    extra = int(36 * z <= 2**e) + int(e == 4 and 6 * z <= 1)
                    best = max(best, len(keys) + extra)
    return best


def first_descent():
    """Return the largest first descent time or the failure value 177."""
    largest = 0
    for start in range(3, 10**6, 2):
        x = start
        for count in range(1, 177):
            x = (3 * x + 1) // 2 if x % 2 else x // 2
            if x < start:
                largest = max(largest, count)
                break
        else:
            return 177
    return largest


def main() -> int:
    """Check depth, multiplicity and the minimum estimate separately."""
    evidence_parser(__doc__).parse_args()
    chk = Checker()
    trees = {
        (h, k): tree(h, k)
        for h in range(1, 6) for k in range(1, 2**h, 2) if 3 * k + 1 < 2**h
    }
    expected = {
        (3, 1): (154, 43), (4, 1): (154, 43), (4, 3): (14, 6),
        (5, 1): (3, 2), (5, 3): (5, 4), (5, 5): (2, 1),
        (5, 7): (12, 9), (5, 9): (3, 2),
    }
    counts = {pair: (len(rows), max(len(r.left) for r in rows)) for pair, rows in trees.items()}
    chk.check('All predecessor trees and last open depths', counts == expected, str(counts))
    pools = [list(records(trees, parity)) for parity in (0, 1)]
    for parity, pool in enumerate(pools):
        maximum = max(
            len({(r.h, len(r.word)) for r in pool if r.fits(row.word)})
            for row in pool
        )
        chk.check(
            f'Parity {parity}, record count and common prefixes',
            (len(pool), maximum) == (174, 6 + parity), str((len(pool), maximum))
        )
    chk.check('First descent on every odd start from 3 through 999999', first_descent() == 176)
    chk.check('Nominal spread', F(4096, 81) * F(3000001, 3000000)**95 < CAP)
    for e, limit in enumerate((5, 4, 5, 5, 6), start=3):
        best = joint_bound(pools[e % 2], e)
        chk.check(f'Joint maximum at gap {e} is {limit}', best == limit, str(best))
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
