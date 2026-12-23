"""Check the two inverse tests for extra cycles.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14193_two_inverse_tests_for_extra_cycles/evidence/main.py
Allow a few seconds. Use the repository environment and exact integers
and fractions. No input files are needed. Both modes check the numerical
bounds and the altered odd steps for 2 <= K <= 17 and 1 <= d <= 3.
Full mode also tests all words through length nine at targets 3 through
79, keeping 1 and 2 separate. Use --quick to skip this enumeration.
These checks cover no extra cycle of the original map and no limit.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import product

from tools import Checker, class_word, evidence_parser, syr_step, t_step, word_affine


def reverse(word: tuple[int, ...], y: int, c: int = 1) -> int | None:
    """Recover the source by testing integrality at every inverse step."""
    v = y
    for bit in reversed(word):
        v *= 2
        if bit:
            v, rest = divmod(v - c, 3)
            if rest:
                return None
    return v


def replay(x: int, t: int, c: int = 1) -> tuple[int, list[int], F]:
    """Read the actual departure sites and multiply their corrections."""
    sites = []
    mark = F(1)
    for _ in range(t):
        sites.append(x)
        if x % 2:
            mark *= F(3 * x, 3 * x + c)
        x = t_step(x, b=c)
    return x, sites, mark


def gap_identity(x: int, y: int, t: int, j: int, a: int) -> bool:
    """Read the forward odd gaps, then compute the offset in reverse order."""
    v = x
    gaps = []
    for _ in range(j):
        v, g = syr_step(v)
        gaps.append(g)
    h = 0
    offset = F(0)
    for i, g in enumerate(reversed(gaps)):
        h += g
        offset += F(3**i, 1 << h)
    return (
        v == y
        and h == t
        and offset == F(a, 1 << t)
        and (y * offset.denominator - offset.numerator) % 3**j == 0
        and (1 - offset / y) / x == F(3**j, y << t)
    )


def check_words(checker: Checker) -> None:
    """Compare the word test with all positive forward arrivals in range."""
    accepted = set()
    excluded = {1: 0, 2: 0}
    counts = [0] * 10
    odd = [0] * 10
    rejected = 0
    for t in range(10):
        for word in product((0, 1), repeat=t):
            j, a = word_affine(word)
            for y in range(1, 80):
                x = reverse(word, y)
                source, rest = divmod((y << t) - a, 3**j)
                if rest:
                    if x is not None:
                        checker.check(f'Failed congruence at {(word, y)}', False)
                        return
                    rejected += y >= 3
                    continue
                if x is None or x != source or x <= 0:
                    checker.check(f'Positive inverse at {(word, y)}', False)
                    return
                last, sites, mark = replay(x, t)
                if (
                    last != y
                    or tuple(v % 2 for v in sites) != word
                    or 1 - mark != F(a, y << t)
                    or mark / x != F(3**j, y << t)
                ):
                    checker.check(f'Forward mark and weight at {(x, word, y)}', False)
                    return
                if y < 3:
                    excluded[y] += 1
                    continue
                if len(set(sites + [y])) != t + 1 or mark <= F(20, 29):
                    checker.check(f'First visit in the sample at {(x, t, y)}', False)
                    return
                accepted.add((x, t, y))
                counts[t] += 1
                if x % 2 and y % 2:
                    if not gap_identity(x, y, t, j, a):
                        checker.check(f'Odd gap identity at {(x, t, y)}', False)
                        return
                    odd[t] += 1

    # Every eligible source is at most 79 * 2^9, including the upper endpoint.
    forward = set()
    for x in range(1, (79 << 9) + 1):
        v = x
        for t in range(10):
            if 3 <= v <= 79:
                forward.add((x, t, v))
            v = t_step(v)
    checker.check(
        'All 3776 arrivals at targets 3 through 79, with no duplicate triples',
        accepted == forward
        and (40448, 9, 79) in accepted
        and len(accepted) == sum(counts) == 3776
        and counts == [77, 102, 136, 180, 239, 318, 423, 562, 746, 993],
    )
    checker.check(
        'Reversed gaps for all 493 odd-source, odd-target pairs',
        sum(odd) == 493 and odd == [39, 13, 17, 22, 30, 38, 51, 66, 91, 126],
    )
    checker.check(
        '74995 failures in the box and the two excluded targets',
        rejected == 74995
        and len(accepted) + rejected == 77 * (2**10 - 1)
        and excluded == {1: 65, 2: 90},
    )


def check_cycles(checker: Checker) -> None:
    """Test the altered cycles and the agreement of initial parity bits."""
    examples = set()
    cases = 0
    for k in range(2, 18):
        p = (3**k).bit_length()
        b = (1 << p) - 3**k
        word = (1,) * (k - 1) + (0,) * (p - k) + (1,)
        for d in range(1, 4):
            a = pow(b, -1, 6**d)
            c = a * b
            y = a * word_affine(word)[1]
            last, sites, mark = replay(y, p, c)
            if (
                c % 6**d != 1
                or y % 6 != 5
                or reverse(word, y, c) != y
                or last != y
                or tuple(v % 2 for v in sites) != word
                or len(set(sites)) != p
                or mark != F(3**k, 1 << p)
                or mark > F(3 * y, 3 * y + c)
            ):
                checker.check(f'Altered lap at {(k, d)}', False)
                return
            for x in range(1 << d):
                if class_word(x, d) != class_word(x, d, b=c):
                    checker.check(f'Initial bits at {(k, d, x)}', False)
                    return
            examples.add((c, y))
            cases += 1
    checker.check(
        'Altered steps at 48 parameter choices and 41 distinct pairs (c,y)',
        cases == 48 and len(examples) == 41,
    )


def check_bounds(checker: Checker) -> None:
    """Check the rational comparisons in the tail, mean and occupation bounds."""
    ratio = 6 * F(3, 4) ** 8
    checker.check(
        'Tail bounds at the smallest box and gap exponent',
        ratio < F(601, 1000)
        and F(3, 4) ** 48 / (1 - ratio) + F(3000000, 3**25) < F(1, 100)
        and F(220000, 3**21) < F(1, 1000),
    )
    a = F(20, 29)
    checker.check(
        'Odd mass and offset mean',
        F(99, 100) * a * 3 * F(25, 26) > F(196, 100)
        and F(26, 25) / (1 + a) == F(754, 1225)
        and 1 - F(754, 1225) - F(1, 196) > F(3, 8),
    )
    checker.check(
        'Shortcut period and offset mean',
        16**4 < 2**7 * 5**4
        and F(37, 33) / (F(37, 33) + a) == F(1073, 1733)
        and 1 - F(1073, 1733) * F(1000, 999) > F(37, 100),
    )
    checker.check(
        'Binary entropy at three fifths is below 49/50',
        2**5 > 3**3 and (5**5) ** 10 < 2**49 * (3**3 * 2**2) ** 10,
    )


def main() -> int:
    """Run the bounds and altered cycles, adding the full word grid by default."""
    args = evidence_parser('Check two inverse tests for extra cycles.').parse_args()
    checker = Checker()
    check_bounds(checker)
    check_cycles(checker)
    if not args.quick:
        check_words(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
