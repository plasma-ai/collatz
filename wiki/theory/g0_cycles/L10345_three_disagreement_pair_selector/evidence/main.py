"""Check the finite remainder and extremizers for the pair selector.

From the claim folder run uv run --no-sync python evidence/main.py.
Allow tens of seconds. With --quick omit the four-mark enumeration but still
check all displayed words. Use only Python integers and fractions, the
standard library and the repository tools. The reduction to K < 2048
and the necessary inequalities at consecutive marks are proved on paper.
"""

from __future__ import annotations

from collections.abc import Iterator
from fractions import Fraction
from itertools import accumulate, combinations
from math import gcd

from tools import Checker, evidence_parser

Word = tuple[int, ...]
FIRST = (1, 1, 1, 1, 4)
SECOND = (1, 1, 2, 1, 3)
FOUR = (1, 1, 1, 1, 1, 1, 4, 1, 1, 1, 6, 2, 1, 1, 1, 1, 2)
FIVE = (1, 1, 1, 1, 1, 1, 4, 1, 1, 5, 2, 2, 1, 1, 1, 1, 2)
THREE_BOUND = Fraction(7, 13)
FOUR_BOUND = Fraction(5043041, 5077565)


def core(n: int) -> int:
    """Strip every factor of two and three from a nonzero difference."""
    return abs(n) // gcd(n, 6 ** n.bit_length())


def supports(m: int, bound: Fraction) -> Iterator[tuple[int, int, set[int]]]:
    """Enumerate periods, totals and marked sets passing every gap test."""
    for k in range(m + 1, 2048):
        power = 3**k
        for total in range(power.bit_length(), 2 * k):
            left = bound.numerator * ((1 << total) - power)
            right = m * bound.denominator << total
            if left << (k // 10) >= right:
                break
            for tail in combinations(range(1, k), m - 1):
                cuts = (0, *tail)
                long_gaps = 0
                for s, t in zip(cuts, (*tail, k)):
                    if left << (t + long_gaps) >= right * 3**s:
                        break
                    long_gaps += t - s >= 2
                else:
                    yield k, total, set(cuts)


def words(k: int, total: int, marks: set[int], shift: int) -> Iterator[Word]:
    """Assign equal letters together and enforce every arc between agreements."""
    group = list(range(k))
    for i in range(k):
        if i not in marks and (i + 1) % k not in marks:
            a, b = group[i], group[(i + shift) % k]
            group = [a if g == b else g for g in group]
    order = sorted(set(group), key=group.count, reverse=True)
    weight = [group.count(g) for g in order]
    letter = [order.index(g) for g in group]

    # Schedule each prefix test when its last variable becomes known.
    tests = [[] for _ in order]
    for start in range(k):
        if start in marks or (start + 1) % k not in marks:
            continue
        row = [0] * len(order)
        i = start
        while True:
            row[letter[i]] += 1
            row[letter[(i + shift) % k]] -= 1
            i = (i + 1) % k
            agreement = i not in marks
            terms = [(g, c) for g, c in enumerate(row) if c]
            if terms:
                g, lead = terms.pop()
                tests[g].append((lead, terms, agreement))
            elif not agreement:
                return
            if agreement:
                break

    # The variables are the exponents minus one. Every prefix row sums to zero.
    extra = [0] * len(order)

    def assign(g: int, left: int) -> Iterator[Word]:
        high, remainder = divmod(left, weight[g])
        last = g + 1 == len(order)
        if last and remainder:
            return
        low = high if last else 0
        excluded = set()
        for lead, terms, agreement in tests[g]:
            rhs = -sum(c * extra[i] for i, c in terms)
            value, remainder = divmod(rhs, lead)
            if agreement:
                if remainder or not low <= value <= high:
                    return
                low = high = value
            elif not remainder:
                excluded.add(value)
        for x in range(low, high + 1):
            if x in excluded:
                continue
            extra[g] = x
            if last:
                yield tuple(1 + extra[i] for i in letter)
            else:
                yield from assign(g + 1, left - weight[g] * x)

    yield from assign(0, total - k)


def numerators(word: Word, d: int) -> list[int]:
    """Compute the first numerator by summation and the others by rotation."""
    n, power = 0, 1
    for e in word:
        n = 3 * n + power
        power <<= e
    values = []
    for e in word:
        values.append(n)
        n, rem = divmod(3 * n + d, 1 << e)
        if rem:
            raise ValueError(f'Inexact rotation for {word}')
    if n != values[0]:
        raise ValueError(f'Rotation failed to close for {word}')
    return values


def census(
    chk: Checker,
    counts: range,
    bound: Fraction,
    expected: tuple[int, int, int, int],
    winners: set[Word],
) -> None:
    """Find every qualifying rotation class meeting or exceeding the bound."""
    rows = assignments = qualifying = retained = 0
    classes = set()
    for m in counts:
        for k, total, marks in supports(m, bound):
            rows += 1
            d = (1 << total) - 3**k
            target = bound.numerator * d
            for h in range(1, k // 2 + 1):
                for word in words(k, total, marks, h):
                    assignments += 1
                    values = numerators(word, d)
                    if min(values) <= d or len(set(values)) < k:
                        continue
                    qualifying += 1
                    if all(
                        bound.denominator * core(a - b) >= target
                        for a, b in combinations(values, 2)
                    ):
                        retained += 1
                        classes.add(min(word[i:] + word[:i] for i in range(k)))
    result = (rows, assignments, qualifying, retained)
    chk.check(f'Counts at {bound} are {expected}', result == expected, str(result))
    chk.check(f'Equality classes at {bound}', classes == winners, str(classes))


def witness(chk: Checker, word: Word, mu: int, minimum: int, ratio: Fraction) -> None:
    """Recompute the two minima over all pairs by direct cyclic sums."""
    k = len(word)
    d = 2 ** sum(word) - 3**k
    prefixes = [list(accumulate(word[i:] + word[:i], initial=0))[:-1] for i in range(k)]
    values = [
        sum(2**p * 3 ** (k - 1 - j) for j, p in enumerate(row)) for row in prefixes
    ]
    chk.check(
        f'Primitive word {word}, minimum numerator {minimum}, D = {ratio.denominator}',
        min(word) > 0
        and min(values) == minimum > d == ratio.denominator > 0
        and len(set(values)) == k,
    )
    chk.check(f'Rotation recurrence for {word}', values == numerators(word, d))
    pairs = []
    for i, j in combinations(range(k), 2):
        count = sum(x != y for x, y in zip(prefixes[i], prefixes[j]))
        pairs.append((core(values[i] - values[j]), count, i, j))
    chk.check(
        f'Word {word} has mu = {mu} and R = {ratio}',
        min(p[1] for p in pairs) == mu and Fraction(min(pairs)[0], d) == ratio,
    )
    if word == FOUR:
        sparse = [c for c, count, _, _ in pairs if count == 4]
        chk.check(
            'Thirteen four-cut pairs', len(sparse) == 13 and min(sparse) == 5820959
        )
        chk.check(
            'Exactly four pairs below D, all with thirteen disagreements',
            [p for p in pairs if p[0] < d]
            == [(5043041, 13, i, i + 5) for i in range(2, 6)],
        )
    if word == FIVE:
        z = values[12] + values[10] - values[11] - values[13]
        chk.check(
            'Four-term certificate at five cuts',
            z == -16688952 and core(z) == 231791 < d,
        )


def main() -> int:
    """Check both sharp thresholds and the failure at five disagreements."""
    args = evidence_parser(__doc__).parse_args()
    chk = Checker()
    witness(chk, FIRST, 1, 211, THREE_BOUND)
    witness(chk, SECOND, 2, 251, THREE_BOUND)
    witness(chk, FOUR, 4, 190489571, FOUR_BOUND)
    witness(chk, FIVE, 5, 214082531, Fraction(6411481, 5077565))
    census(chk, range(1, 4), THREE_BOUND, (185, 4518, 4324, 14), {FIRST, SECOND})
    if args.quick:
        print('Partial check only. Skipped the four-mark enumeration.')
    else:
        census(chk, range(4, 5), FOUR_BOUND, (1280, 646680, 645347, 3), {FOUR})
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
