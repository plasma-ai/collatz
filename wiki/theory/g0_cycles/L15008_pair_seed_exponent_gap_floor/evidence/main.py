"""Check the exponent-gap floors of L15008 with exact integers.

Run from the repository root with the repository Python environment. All
phases are multiplied by q0 = 2^24 - 3^15, so every state is an integer and
the odd map becomes N -> oddpart(3N + q0). The full run enumerates every
exponent word of length 15 and sum 24. The quick run keeps the certificate,
the arc tables, the 220 words of gap 1550 and the named words.
"""

from __future__ import annotations

from collections import Counter
from collections.abc import Iterator
from itertools import combinations, pairwise
from math import gcd

from tools import Checker, evidence_parser

P = 186793
Q0 = 13 * P
ORDER = 46698
LOG_MINUS_ONE = ORDER // 2
K, A = 15, 24

LONG_SOURCE = (*(1,) * 12, 2, 3, 7)
ESCAPE_SOURCE = (1, 2, 1, 2, 1, 2, 2, 1, 1, 2, 2, 2, 1, 1, 3)
BALANCED_SOURCE = (1, 2, 1, 2, 1, 2, 2, 1, 2, 1, 2, 2, 1, 2, 2)
LOST_PRIME_WORD = (1, 1, 1, 3, 1, 1, 1, 1, 1, 2, 1, 2, 1, 2, 5)

# (primitive period, maximum) of the entered cycle at forcing q0 -> words
GAP_1550_OUTCOMES = {
    (1, Q0): 24,
    (1, P): 103,
    (5, 557 * P): 1,
    (5, 653 * P): 2,
    (5, 665 * P): 3,
    (5, 761 * P): 12,
    (5, 797 * P): 3,
    (5, 905 * P): 10,
    (5, 1121 * P): 9,
    (15, 1853 * P): 53,
}
SUM_FLOORS = {
    1550: 165,
    1551: 1230,
    1552: 4689,
    1553: 11751,
    1554: 20384,
    1555: 15306,
    1556: 951,
}
DIFFERENCE_FLOORS = {3109: 6435, 3110: 18017, 3111: 21879, 3112: 8127, 3113: 18}


def oddpart(n: int) -> int:
    """Remove every factor two from a positive integer."""
    return n >> ((n & -n).bit_length() - 1)


def centred(n: int) -> int:
    """Return the representative of least absolute value modulo the order."""
    n %= ORDER
    return n if n <= ORDER // 2 else n - ORDER


def compositions(total: int, parts: int) -> Iterator[tuple[int, ...]]:
    """List the ordered sums of ``parts`` positive integers."""
    for cuts in combinations(range(1, total), parts - 1):
        marks = (0, *cuts, total)
        yield tuple(b - a for a, b in pairwise(marks))


def phases(word: tuple[int, ...]) -> list[int]:
    """Return q0 times the phases of the cycle with the given word."""
    # evaluate the closed cycle formula once, then follow the rows
    value, clock = 0, 0
    for j, e in enumerate(word):
        value += 3 ** (K - 1 - j) << clock
        clock += e
    out = [value]
    for e in word:
        value, rest = divmod(3 * value + Q0, 1 << e)
        if rest or not value & 1:
            raise ValueError(f'{word} is not a literal word')
        out.append(value)
    if out.pop() != out[0]:
        raise ValueError(f'{word} does not close')
    return out


def entered(seed: int) -> tuple[int, int]:
    """Follow a native seed to its cycle and return (period, maximum)."""
    seen: dict[int, int] = {}
    states: list[int] = []
    n = oddpart(seed)
    while n not in seen:
        if len(states) > 100_000:
            raise RuntimeError('the seed did not close within the limit')
        seen[n] = len(states)
        states.append(n)
        n = oddpart(3 * n + Q0)
    cycle = states[seen[n] :]
    return len(cycle), max(cycle)


def arc_extremes(word: tuple[int, ...]) -> tuple[int, int]:
    """Return the largest four-term and least seven-term cyclic sums."""
    double = word + word
    return (
        max(sum(double[i : i + 4]) for i in range(K)),
        min(sum(double[i : i + 7]) for i in range(K)),
    )


def least_gaps(numbers: list[int], logs: dict[int, int]) -> tuple[int, int]:
    """Find both least cancelling gaps by discrete logarithms, not by arcs."""
    inverse = pow(numbers[0], -1, P)
    ell = [logs[n * inverse % P] for n in numbers]
    differences = [ell[j] - ell[i] for i, j in combinations(range(K), 2)]
    return (
        min(abs(centred(d + LOG_MINUS_ONE)) for d in differences),
        min(abs(centred(d)) for d in differences),
    )


def check_certificate(checker: Checker) -> None:
    """Recompute the arithmetic modulo p and the short-period exclusion."""
    checker.check('q0 = 2^24 - 3^15', Q0 == 2**A - 3**K)
    checker.check('p is prime', all(P % d for d in range(2, 433)) and P < 433**2)
    checker.check('2^46698 = 1', pow(2, ORDER, P) == 1)
    checker.check('46698 = 2*3*43*181', ORDER == 2 * 3 * 43 * 181)
    checker.check(
        'the order is not smaller',
        all(pow(2, ORDER // r, P) != 1 for r in (2, 3, 43, 181)),
    )
    checker.check('2^6228 = 3', pow(2, 6228, P) == 3)
    checker.check('2^23349 = -1', pow(2, LOG_MINUS_ONE, P) == P - 1)
    checker.check('3 + q0 < 2^22', 3 + Q0 < 2**22)
    checker.check(
        'no exponent sum below 22k closes a period k < 15',
        all(6228 * k % ORDER >= 22 * k for k in range(1, K)),
    )
    checker.check(
        'period 15 forces sum 24', 6228 * K % ORDER == A and A + ORDER > 22 * K
    )


def check_tables(checker: Checker) -> None:
    """Check the 140 arc residues for sums and for differences."""
    arcs = [(r, s) for r in range(1, K) for s in range(r, r + 10)]
    sums = {(r, s): centred(6228 * r + LOG_MINUS_ONE - s) for r, s in arcs}
    differences = {(r, s): centred(6228 * r - s) for r, s in arcs}
    checker.check(
        'A_r - s and B_r - s stay centred, largest absolute value 21799',
        all(
            sums[r, s] == centred(6228 * r + LOG_MINUS_ONE) - s
            and differences[r, s] == centred(6228 * r) - s
            for r, s in arcs
        )
        and max(abs(v) for v in [*sums.values(), *differences.values()]) == 21799,
    )
    checker.check(
        'four and eleven letters give 1563 - s for sums',
        all(sums[4, s] == 1563 - s for s in range(4, 14))
        and all(sums[11, s] == -(1539 + s) for s in range(11, 21)),
    )
    checker.check(
        'every other sum residue is at least 4668',
        min(abs(v) for (r, _), v in sums.items() if r not in (4, 11)) == 4668,
    )
    checker.check(
        'seven and eight letters give 3102 + s for differences',
        all(differences[7, s] == -(3102 + s) for s in range(7, 17))
        and all(differences[8, s] == 3126 - s for s in range(8, 18)),
    )
    checker.check(
        'every other difference residue is at least 6218',
        min(abs(v) for (r, _), v in differences.items() if r not in (7, 8)) == 6218,
    )
    checker.check(
        'only (4,13) and (11,11) give gap 1550',
        [arc for arc, v in sums.items() if abs(v) <= 1550] == [(4, 13), (11, 11)],
    )


def check_named(checker: Checker, logs: dict[int, int]) -> None:
    """Check both floors and the named seeds on four explicit words."""
    # (word, largest four-term sum, least seven-term sum)
    rows = (
        ('long', LONG_SOURCE, 13, 7),
        ('escape', ESCAPE_SOURCE, 7, 10),
        ('balanced', BALANCED_SOURCE, 7, 11),
    )
    for name, word, top, low in rows:
        n = phases(word)
        checker.check(
            f'{name} word is a source', len(set(n)) == K and all(x % P for x in n)
        )
        checker.check(f'{name} word arc sums', arc_extremes(word) == (top, low))
        checker.check(
            f'{name} word least gaps by logarithms',
            least_gaps(n, logs) == (1563 - top, 3102 + low),
        )
        # evaluate every seed below the floors directly modulo p
        kept_sums = all(
            (pow(2, h, P) * x + y) % P
            for i, x in enumerate(n)
            for j, y in enumerate(n)
            if i != j
            for h in range(1563 - top)
        )
        kept_differences = all(
            (pow(2, h, P) * x - y) % P
            for i, x in enumerate(n)
            for j, y in enumerate(n)
            if i != j
            for h in range(3102 + low)
        )
        checker.check(f'{name} word sums below its floor keep p', kept_sums)
        checker.check(
            f'{name} word differences below its floor keep p', kept_differences
        )
    n = phases(LONG_SOURCE)
    seeds = (
        (1550, 11, 0, (15, 346127429)),
        (1550, 12, 1, (15, 346127429)),
        (1551, 13, 2, (5, 142149473)),
        (1553, 14, 3, (1, 186793)),
    )
    for gap, i, j, target in seeds:
        seed = (n[i] << gap) + n[j]
        checker.check(
            f'long source seed 2^{gap} x_{i} + x_{j}',
            gcd(seed, Q0) == P and entered(seed) == target,
        )
    checker.check('period 5 maximum is 761/13', 761 * Q0 == 142149473 * 13)
    lost = phases(LOST_PRIME_WORD)
    checker.check(
        'the entered period-15 cycle has unit denominator 13 and maximum 1853/13',
        max(lost) == 346127429 == 1853 * P and all(gcd(x, Q0) == P for x in lost),
    )


def check_retained(checker: Checker) -> None:
    """Follow seeds below both floors and test the entered cycles."""
    n = phases(LONG_SOURCE)
    pairs = list(combinations(range(K), 2))
    for sign, gaps in ((1, (0, 1, 1549)), (-1, (0, 1, 3108))):
        for gap in gaps:
            cycles = [entered(abs((n[i] << gap) + sign * n[j])) for i, j in pairs]
            checker.check(
                f'sign {sign:+d} gap {gap}: entered cycles keep p and period >= 15',
                all(period >= K and top % P for period, top in cycles),
            )


def check_gap_1550(checker: Checker) -> None:
    """Follow the seed of gap 1550 for all 220 words with eleven ones."""
    outcomes: Counter[tuple[int, int]] = Counter()
    sources, cancels = True, True
    words = [(*(1,) * 11, *tail) for tail in compositions(13, 4)]
    for word in words:
        n = phases(word)
        sources &= len(set(n)) == K and all(x % P for x in n)
        seed = (n[11] << 1550) + n[0]
        cancels &= seed % P == 0
        outcomes[entered(seed)] += 1
    checker.check('there are 220 words', len(words) == 220)
    checker.check('all 220 words are sources', sources)
    checker.check('all 220 seeds lose p', cancels)
    checker.check('entered cycles', outcomes == GAP_1550_OUTCOMES, str(outcomes))


def check_census(checker: Checker, logs: dict[int, int]) -> None:
    """Compare both floors with direct logarithms on every source."""
    sum_floors: Counter[int] = Counter()
    difference_floors: Counter[int] = Counter()
    lost = []
    agree = True
    for word in compositions(A, K):
        # keep one rotation of each primitive word
        rotations = [word[i:] + word[:i] for i in range(K)]
        if word != min(rotations) or word in rotations[1:]:
            continue
        n = phases(word)
        if n[0] % P == 0:
            lost.append(word)
            continue
        top, low = arc_extremes(word)
        gaps = least_gaps(n, logs)
        agree &= gaps == (1563 - top, 3102 + low)
        sum_floors[gaps[0]] += 1
        difference_floors[gaps[1]] += 1
    checker.check('both floor formulas hold on every source', agree)
    checker.check('least sum gaps', sum_floors == SUM_FLOORS, str(sum_floors))
    checker.check(
        'least difference gaps',
        difference_floors == DIFFERENCE_FLOORS,
        str(difference_floors),
    )
    checker.check('there are 54476 sources', sum_floors.total() == 54476)
    checker.check(
        'one primitive word has lost p',
        lost == [min(LOST_PRIME_WORD[i:] + LOST_PRIME_WORD[:i] for i in range(K))],
        str(lost),
    )


def main() -> int:
    """Run the certificate, the tables, the seeds and the full census."""
    args = evidence_parser('Check the exponent-gap floors of L15008.').parse_args()
    checker = Checker()
    logs = {pow(2, h, P): h for h in range(ORDER)}
    checker.check('the powers of 2 are distinct', len(logs) == ORDER)
    check_certificate(checker)
    check_tables(checker)
    check_named(checker, logs)
    check_retained(checker)
    check_gap_1550(checker)
    if not args.quick:
        check_census(checker, logs)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
