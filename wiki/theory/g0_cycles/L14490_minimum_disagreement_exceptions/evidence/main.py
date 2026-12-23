"""Classify failures of the minimum-disagreement pair test through three marks.

Run from the claim folder with uv run --no-sync python evidence/main.py.
Both modes exhaust the same finite search with integer arithmetic.
The gap bound and the cutoff at 2048 are proved on paper.
"""

from __future__ import annotations

from collections.abc import Iterator
from itertools import accumulate, combinations
from math import gcd

from tools import Checker, evidence_parser

Word = tuple[int, ...]
COUNTS = {1: (0, 0, 0), 2: (8, 28, 14), 3: (70, 1381, 746)}
EXCEPTIONS: dict[int, dict[Word, tuple[int, ...]]] = {
    1: {},
    2: {
        (1, 1, 1, 3, 2): (13, 17, 4, 1, 1, 4),
        (1, 1, 3, 1, 2): (13, 25, 3, 1, 1, 3),
    },
    3: {
        (1, 1, 1, 2, 1, 1, 1, 5, 1, 2): (6487, 7097, 4, 205, 0, 4),
        (1, 1, 1, 3, 1, 1, 4, 1, 1, 2): (6487, 8879, 7, 13, 1, 4),
        (1, 1, 1, 3, 1, 2, 1, 1, 1, 4): (6487, 7067, 4, 13, 1, 6),
        (1, 1, 1, 1, 1, 1, 5, 1, 1, 1, 1, 6, 1, 1, 1, 1, 2): (
            5077565,
            5266919,
            12,
            515749,
            2,
            7,
        ),
    },
}


def supports(m: int) -> Iterator[tuple[int, int, set[int]]]:
    """List marked sets passing the consecutive gap inequalities."""
    for k in range(m + 1, 2048):
        power = 3**k
        for total in range(power.bit_length(), 2 * k):
            d = (1 << total) - power
            if d << (k // 10) >= m << total:
                break
            for tail in combinations(range(1, k), m - 1):
                long_gaps = 0
                for s, t in zip((0, *tail), (*tail, k)):
                    if d << (t + long_gaps) >= m * 3**s << total:
                        break
                    long_gaps += t > s + 1
                else:
                    yield k, total, {0, *tail}


def words(k: int, total: int, marks: set[int], shift: int) -> Iterator[Word]:
    """Group equal entries and test the whole difference from one agreement."""
    group = list(range(k))
    for i in range(k):
        if i not in marks and (i + 1) % k not in marks:
            a, b = group[i], group[(i + shift) % k]
            group = [a if g == b else g for g in group]
    order = sorted(set(group), key=group.count, reverse=True)
    weights = [group.count(g) for g in order]
    positions = [order.index(g) for g in group]
    values = [1] * len(order)
    start = next(i for i in range(k) if i not in marks)

    def assign(index: int, left: int) -> Iterator[Word]:
        if index < len(order):
            weight = weights[index]
            for extra in range(left // weight + 1):
                values[index] = extra + 1
                yield from assign(index + 1, left - extra * weight)
        elif not left:
            word = tuple(values[g] for g in positions)
            delta = 0
            for i in range(start, start + k):
                if (delta != 0) != (i % k in marks):
                    return
                delta += word[i % k] - word[(i + shift) % k]
            yield min(word[i:] + word[:i] for i in range(k))

    yield from assign(0, total - k)


def classify(word: Word, m: int) -> tuple[int, ...] | None:
    """Compute the least minimum-support core and the shortest repair."""
    k = len(word)
    d = 2 ** sum(word) - 3**k
    rows = [list(accumulate(word[i:] + word[:i], initial=0))[:-1] for i in range(k)]
    values = [sum(2**p * 3 ** (k - 1 - j) for j, p in enumerate(row)) for row in rows]
    if min(values) <= d or len(set(values)) != k:
        return None
    pairs = []
    for i, j in combinations(range(k), 2):
        count = sum(x != y for x, y in zip(rows[i], rows[j]))
        z = abs(values[i] - values[j])
        pairs.append((count, z // gcd(z, 6 ** z.bit_length()), i, j))
    mu, least, _, _ = min(pairs)
    if mu != m or least < d:
        return None
    repair = min(pair for pair in pairs if pair[1] < d)
    return (d, least, *repair)


def main() -> int:
    """Check every exceptional class, including the repair witnesses."""
    evidence_parser(__doc__).parse_args()
    chk = Checker()
    for m in range(1, 4):
        rows = assignments = 0
        classes = set()
        for k, total, marks in supports(m):
            rows += 1
            for h in range(1, k // 2 + 1):
                for word in words(k, total, marks, h):
                    assignments += 1
                    classes.add(word)
        exceptions = {}
        for word in sorted(classes):
            result = classify(word, m)
            if result is not None:
                exceptions[word] = result
        counts = (rows, assignments, len(classes))
        chk.check(f'{m} marks, counts {counts}', counts == COUNTS[m])
        chk.check(
            f'{m} marks, {len(exceptions)} exceptions and shortest repairs',
            exceptions == EXCEPTIONS[m],
            str(exceptions),
        )
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
