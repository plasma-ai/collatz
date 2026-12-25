"""Check the balanced-minimum strip of L15011 with exact integers.

Run from the repository root with the repository Python environment.
The full run enumerates every word of every cell with A <= 16 and
compares Q with M, and the bounds of clause (c) with those of
L13573(b), on every cell with A <= 300; --quick uses A <= 12 and
A <= 80 and drops the pin at the cell (24727, 15601). The full run
takes about a minute and the quick run a few seconds. Clauses (a),
(b) and (c) are tested on those cells, both signs; on
cells with 2^A > 3^K the only closing words in range come from the
cycle {1, 2}, so the count there is tested on that cycle only, and
the claim for all cells rests on the proof. Exact integer arithmetic.
"""

from __future__ import annotations

from decimal import Decimal, localcontext
from fractions import Fraction as F
from itertools import combinations
from math import prod

from tools import Checker, evidence_parser

# the cutoffs X_0 of the conditional sentence of clause (c); the program
# checks first that every positive integer up to the largest reaches 1
CUTOFFS = (*range(31), 1000)


def carry(word: tuple[int, ...]) -> int:
    """Return S(w), the sum of 2^i 3^(letters 1 after i) over letters 1."""
    total, later = 0, 0
    for i in range(len(word) - 1, -1, -1):
        if word[i]:
            total += 2**i * 3**later
            later += 1
    return total


def rho_minus(a: int, k: int) -> int:
    """Return the carry of the word with letters 1 at floor(jA/K)."""
    return sum(3 ** (k - 1 - j) * 2 ** ((j * a) // k) for j in range(k))


def at_most_m(a: int, k: int, m: int) -> bool:
    """Return whether the integer m >= 1 is at most M (L13573, Lemma 1.1)."""
    if 2**a > 3**k:
        return 2**a * m**k <= (3 * m + 1) ** k
    return (3 * m - 1) ** k <= 2**a * m**k


def m_value(a: int, k: int) -> int:
    """Return M exactly: a decimal guess, then exact tests at M and M + 1."""
    with localcontext() as ctx:
        ctx.prec = 60
        ratio = Decimal(2) ** (Decimal(a) / Decimal(k))
        m = int(1 / abs(ratio - 3))
    while m > 0 and not at_most_m(a, k, m):
        m -= 1
    while at_most_m(a, k, m + 1):
        m += 1
    return m


def odd_count(q: int) -> int:
    """Return the number of odd integers in [1, q] for q >= 0."""
    return (q + 1) // 2


def strip_count(q: int, x_0: int) -> int:
    """Return max(0, ceil(q/2) - ceil(x_0/2)), the factor in clause (c)."""
    return max(0, odd_count(q) - odd_count(x_0))


def proof_rotation(word: tuple[int, ...]) -> int:
    """Return the start p_i of the proof's rotation: i maximizes K p_i - A i."""
    a = len(word)
    ones = [i for i in range(a) if word[i]]
    k = len(ones)
    best = max(range(k), key=lambda i: k * ones[i] - a * i)
    return ones[best]


def reaches_one(n: int) -> bool:
    """Return whether n reaches 1 under T within 10000 steps."""
    for _ in range(10000):
        if n == 1:
            return True
        n = n // 2 if n % 2 == 0 else (3 * n + 1) // 2
    return False


def check_words(checker: Checker, top: int) -> None:
    """Enumerate every word of every cell with A <= top, both signs."""
    words = 0
    rotation_fail: list[tuple[int, int]] = []
    proof_fail: list[tuple[int, int]] = []
    sharp_fail: list[tuple[int, int]] = []
    least_fail: list[tuple[int, int, int]] = []
    count_fail: list[tuple[int, int, int]] = []
    cutoff_fail: list[tuple[int, int, int, int]] = []
    closing_positive: list[tuple[int, int]] = []
    rows: dict[tuple[int, int], tuple[int, list[int], int]] = {}
    for a in range(1, top + 1):
        for k in range(1, a + 1):
            delta = 2**a - 3**k
            d = abs(delta)
            rho = rho_minus(a, k)
            q = rho // d
            best, h, least = 0, 0, set()
            for ones in combinations(range(a), k):
                word = tuple(1 if i in ones else 0 for i in range(a))
                words += 1
                carries = [carry(word[t:] + word[:t]) for t in range(a)]
                low = min(carries)
                best = max(best, low)
                if low > rho:
                    rotation_fail.append((a, k))
                if carries[proof_rotation(word)] > rho:
                    proof_fail.append((a, k))
                if carries[0] % d == 0:
                    h += 1
                    least.add(low // d)
            if best != rho:
                sharp_fail.append((a, k))
            for m in least:
                if m % 2 == 0 or m > q:
                    least_fail.append((a, k, m))
            if h > a * odd_count(q):
                count_fail.append((a, k, h))
            if delta > 0 and h > 0:
                closing_positive.append((a, k))
            if delta > 0 and a != 2 * k:
                for x_0 in CUTOFFS:
                    if h > a * strip_count(q, x_0):
                        cutoff_fail.append((a, k, h, x_0))
            rows[(a, k)] = (h, sorted(least), q)
    # every word of length 1..top with at least one letter 1, once
    checker.check(
        f'words enumerated, A <= {top}',
        words == 2 ** (top + 1) - 2 - top,
        f'{words}',
    )
    checker.check(
        '(a) every word has a rotation with carry at most rho_minus',
        not rotation_fail,
        f'{rotation_fail[:3]}',
    )
    checker.check(
        '(a) the proof rotation has carry at most rho_minus',
        not proof_fail,
        f'{proof_fail[:3]}',
    )
    checker.check(
        'the largest least rotation carry of a word is rho_minus',
        not sharp_fail,
        f'{sharp_fail[:3]}',
    )
    checker.check(
        '(a) least elements of the cycles met are odd and at most Q',
        not least_fail,
        f'{least_fail[:3]}',
    )
    checker.check(
        '(c) H <= A ceil(Q/2) on every cell', not count_fail, f'{count_fail[:3]}'
    )
    checker.check(
        '(c) cutoff sentence, every cutoff, where Delta > 0 and A != 2K',
        not cutoff_fail,
        f'{cutoff_fail[:3]}',
    )
    # no nontrivial cycle is known, so closing at Delta > 0 is only A = 2K
    checker.check(
        'closing words at Delta > 0 occur exactly on the cells A = 2K',
        closing_positive == [(2 * k, k) for k in range(1, top // 2 + 1)],
        f'{closing_positive}',
    )
    # witness rows: H, the least elements of the cycles met, and Q
    checker.check('row (3, 2): H = 3, least 5, Q = 5', rows[(3, 2)] == (3, [5], 5))
    checker.check(
        'row (11, 7): H = 11, least 17, Q = 27', rows[(11, 7)] == (11, [17], 27)
    )
    checker.check('row (8, 4): H = 2, least 1, Q = 1', rows[(8, 4)] == (2, [1], 1))


def check_counts(checker: Checker) -> None:
    """Test the factor of clause (c) against a direct count of odd integers."""
    count_fail: list[tuple[int, int]] = []
    zero_fail: list[tuple[int, int]] = []
    for q in range(201):
        for x_0 in CUTOFFS:
            odd = [n for n in range(x_0 + 1, q + 1) if n % 2 == 1]
            if strip_count(q, x_0) != len(odd):
                count_fail.append((q, x_0))
            # with X_0 odd the factor is 0 at Q = X_0 + 1 as well
            if (strip_count(q, x_0) == 0) != (q <= x_0 + x_0 % 2):
                zero_fail.append((q, x_0))
    checker.check(
        '(c) the factor counts the odd integers in (X_0, Q], Q <= 200',
        not count_fail,
        f'{count_fail[:3]}',
    )
    checker.check(
        '(c) the factor is 0 exactly when Q <= X_0, or X_0 is odd and Q = X_0 + 1',
        not zero_fail,
        f'{zero_fail[:3]}',
    )


def check_cells(checker: Checker, top: int, phase_top: int, strip_pin: int) -> None:
    """Compare Q with M on every cell with A <= top, both signs."""
    m_fail: list[tuple[int, int]] = []
    real_fail: list[tuple[int, int]] = []
    phase_fail: list[tuple[int, int]] = []
    product_fail: list[tuple[int, int]] = []
    compare_fail: list[tuple[int, int, int]] = []
    strip: tuple[int, int, int] | None = None
    strip_two: list[int] = []
    cells = 0
    for a in range(1, top + 1):
        for k in range(1, a + 1):
            cells += 1
            delta = 2**a - 3**k
            d = abs(delta)
            rho = rho_minus(a, k)
            q = rho // d
            # (b) as an exact test: Q = 0, or Q passes the test for M
            if q > 0 and not at_most_m(a, k, q):
                m_fail.append((a, k))
            # the bounds of (c) against A M and A max(0, M - X_0) of L13573(b)
            m = m_value(a, k)
            if odd_count(q) > m:
                compare_fail.append((a, k, -1))
            for x_0 in CUTOFFS:
                if strip_count(q, x_0) > max(0, m - x_0):
                    compare_fail.append((a, k, x_0))
            # the unrounded step: rho/D <= 1/|2^(A/K) - 3| when Q >= 1
            if q > 0:
                if delta > 0:
                    ok = 2**a * rho**k <= (3 * rho + d) ** k
                else:
                    ok = (3 * rho - d) ** k <= 2**a * rho**k
                if not ok:
                    real_fail.append((a, k))
            # the one-phases of the balanced word have carry at least rho
            if a <= phase_top:
                pos = [(j * a) // k for j in range(k)]
                word = tuple(1 if i in pos else 0 for i in range(a))
                phases = [carry(word[p:] + word[:p]) for p in pos]
                if carry(word) != rho or any(s < rho for s in phases):
                    phase_fail.append((a, k))
                # (3.1): the product of 1 + Delta/(3 S) over the one-phases
                if 3**k * prod(3 * s + delta for s in phases) != 2**a * prod(
                    3 * s for s in phases
                ):
                    product_fail.append((a, k))
            # the smallest Q on a strip cell, 4/7 < K/A < log_3 2
            if delta > 0 and 7 * k > 4 * a:
                if strip is None or q < strip[0]:
                    strip = (q, a, k)
                if q == 2:
                    strip_two.append(m)
    checker.check(f'cells compared, A <= {top}', cells == top * (top + 1) // 2)
    checker.check('(b) Q <= M on every cell', not m_fail, f'{m_fail[:3]}')
    checker.check(
        '(c) the two bounds are at most those of L13573(b)',
        not compare_fail,
        f'{compare_fail[:3]}',
    )
    checker.check(
        '(b) rho_minus/D <= 1/|2^(A/K) - 3| where Q >= 1',
        not real_fail,
        f'{real_fail[:3]}',
    )
    checker.check(
        f'one-phases of the balanced word, A <= {phase_top}',
        not phase_fail,
        f'{phase_fail[:3]}',
    )
    checker.check(
        f'(3.1) the product over the one-phases, A <= {phase_top}',
        not product_fail,
        f'{product_fail[:3]}',
    )
    checker.check(
        'smallest Q on a strip cell is 2, first at (12, 7)',
        strip == (2, 12, 7),
        f'{strip}',
    )
    checker.check(
        f'{strip_pin} strip cells have Q = 2, each with M <= 4',
        len(strip_two) == strip_pin and all(m <= 4 for m in strip_two),
        f'{len(strip_two)}, {sorted(set(strip_two))}',
    )


def check_pins(checker: Checker, quick: bool) -> None:
    """Pin Q and M at named cells, with M computed exactly."""
    pins = [
        (3, 2, 5, 5),
        (11, 7, 27, 35),
        (8, 5, 24, 31),
        (65, 41, 867, 1192),
        (485, 306, 72058, 99780),
    ]
    if not quick:
        pins.append((24727, 15601, 206178386, 285817586))
    for a, k, q_pin, m_pin in pins:
        q = rho_minus(a, k) // abs(2**a - 3**k)
        m = m_value(a, k)
        checker.check(
            f'pin ({a}, {k}): Q = {q_pin}, M = {m_pin}', (q, m) == (q_pin, m_pin)
        )
    if not quick:
        ratio = F(206178386, 285817586)
        checker.check(
            'Q/M at (24727, 15601) lies in (0.7213, 0.7214)',
            F(7213, 10000) < ratio < F(7214, 10000),
        )


def main() -> int:
    """Run the four legs."""
    args = evidence_parser('Check the balanced-minimum strip of L15011.').parse_args()
    checker = Checker()
    checker.check(
        f'every positive integer up to {max(CUTOFFS)} reaches 1 under T',
        all(reaches_one(n) for n in range(1, max(CUTOFFS) + 1)),
    )
    check_words(checker, 12 if args.quick else 16)
    check_counts(checker)
    if args.quick:
        check_cells(checker, 80, 30, 53)
    else:
        check_cells(checker, 300, 60, 802)
    check_pins(checker, args.quick)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
