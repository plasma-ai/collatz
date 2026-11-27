"""Exact author refutation of the height-two bounded affine-fold supplier.

Generate the literal witnesses and check the unit equations, local repair,
full-conductor factorization, and complete possible-target numerator list.
The proof of completeness is in the companion refutation. No random input.
Expected runtime: several seconds. Full mode only. From repository root:
uv run --no-sync python wiki/theory/g0_cycles/L1067_height_two_unit_fold_supplier/evidence/main.py
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations
from math import gcd

from tools import Checker, evidence_parser

checker = Checker(quiet=True)

BASE = [1, 2, 1, 2, 2, 1, 1, 1, 2, 1, 2, 2, 2, 2, 2, 1, 2, 1, 2, 2, 1, 2, 2]
CARRY0 = [0, 1, 0, 0, 0, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1, 1, 0, 0]
CARRY1 = [0, 1, 1, 2, 2, 1, 1, 1, 1, 2, 2, 1, 1, 1, 1, 1, 1, 2, 2, 1, 0, 0, 0, 0]


def require(condition: bool, label: str) -> None:
    """Retain exact checks under optimized Python."""
    if not checker.check(label, bool(condition)):
        raise ValueError(label)


def numerator(word: list[int], multiplier: int = 3, offset: int = 1) -> int:
    """Affine constant of the complete odd-step word."""
    value = exponent = 0
    for e in word:
        value = multiplier * value + offset * 2**exponent
        exponent += e
    return value


def rotations(
    word: list[int], multiplier: int = 3, offset: int = 1
) -> tuple[int, list[int]]:
    """Full conductor and exact numerator rotations."""
    delta = 2 ** sum(word) - multiplier ** len(word)
    require(delta != 0 and min(word) >= 1, 'nonzero conductor and positive letters')
    ns = [numerator(word, multiplier, offset)]
    for e in word[:-1]:
        new = multiplier * ns[-1] + offset * delta
        require(new % 2**e == 0, 'exact numerator division')
        ns.append(new // 2**e)
    require(
        multiplier * ns[-1] + offset * delta == ns[0] * 2 ** word[-1],
        'full rational cycle closes',
    )
    require(all(n % 2 for n in ns), 'odd numerator at every phase')
    return delta, ns


def literal(v: list[int], d0: list[int], d1: list[int]) -> list[int]:
    """Two actual halves, including their unequal final exponents."""
    t = len(v)
    for ds in (d0, d1):
        require(len(ds) == t + 1, 'one carry per prefix including endpoints')
        require(ds[0] == ds[-1] == 0, 'zero endpoint carries')
        require(all(d in (0, 1, 2) for d in ds), 'height at most two')
    word = [
        e + ds[i + 1] - ds[i] + ((1 - 2 * b) if i == t - 1 else 0)
        for b, ds in enumerate((d0, d1))
        for i, e in enumerate(v)
    ]
    require(min(v) >= 1 and min(word) >= 1, 'literal base and word admissible')
    require(sum(word[:t]) == sum(v) + 1, 'first half total')
    require(sum(word[t:]) == sum(v) - 1, 'second half total')
    return word


def unit_case(
    v: list[int], d0: list[int], d1: list[int], crossing: int
) -> tuple[list[int], int, list[int]]:
    """Check the complete recurrence and the plus-factor cancellation."""
    t, a = len(v), sum(v)
    x, y = 2**a, 3**t
    word = literal(v, d0, d1)
    delta, ns = rotations(word)
    require(x > y and delta == (x - y) * (x + y), 'positive full factorization')
    require(min(ns) > delta, 'all rational states exceed one')
    zs = [2 ** d0[i] * ns[i] - 2 ** (1 + d1[i]) * ns[t + i] for i in range(t)]
    zs.append(-zs[0])
    require(all(z != 0 and z % delta == 0 for z in zs), 'nonzero integral comparisons')
    for i in range(t):
        require(
            2 ** v[i] * zs[i + 1]
            == 3 * zs[i] + (2 ** d0[i] - 2 ** (1 + d1[i])) * delta,
            'exact comparison recurrence',
        )
    require(
        [i for i in range(t) if zs[i] * zs[i + 1] < 0] == [crossing],
        'unique sign crossing',
    )
    require(d0[crossing] == 0 and d1[crossing] == 2, 'relative exponent three')
    require(ns[crossing] - 8 * ns[t + crossing] == delta, 'unit crossing exactly')
    require(all(n % (x + y) == 0 for n in ns), 'plus factor divides every numerator')
    require(
        word[crossing] == 2 and word[crossing + 1] == 1, 'forced first two exponents'
    )
    require(
        ns[crossing + 1] - 2 ** (word[t + crossing] + 1) * ns[t + crossing + 1]
        == -delta,
        'forced next unit relation',
    )
    doubled = word + word
    u = doubled[crossing : crossing + t]
    vv = doubled[crossing + t : crossing + 2 * t]
    require(sum(u) == a + 3 and sum(vv) == a - 3, 'oriented arc totals')
    require(8 * numerator(vv) - numerator(u) == x + y, 'unit arc numerator equation')
    print('unit base', (t, a), 'comparison', [z // delta for z in zs])
    return word, delta, ns


def local_repair() -> None:
    """A true small unit correction must not be mistaken for a uniform rule."""
    v = [1, 2, 2, 1, 2, 2, 1, 2, 2]
    d0 = [0, 2, 1, 0, 1, 0, 0, 0, 1, 0]
    d1 = [0, 2, 1, 2, 2, 1, 0, 0, 0, 0]
    _, delta, ns = unit_case(v, d0, d1, 3)
    target = [1, 2, 1, 1, 3, 2, 1, 1, 3]
    d, target_ns = rotations(target)
    require(delta == 686321335 and d == 13085, 'small witness conductors')
    require(
        Fraction(target_ns[0], d) == Fraction(ns[9], delta) - 2, 'actual affine fold'
    )
    require(Fraction(target_ns[0], d) == Fraction(9923, 2617), 'displayed folded start')
    repeated_d, repeated_ns = rotations(target * 2)
    require(repeated_d == delta, 'fold retains full conductor before compression')
    require(repeated_ns[0] == ns[9] - 2 * delta, 'full-conductor fold identity')


def target_test(start: int, denominator: int, steps: int, total: int) -> bool:
    """Deterministic odd-step map on positive odd numerators."""
    value, used = start, 0
    for _ in range(steps):
        value = 3 * value + denominator
        exponent = (value & -value).bit_length() - 1
        value >>= exponent
        used += exponent
    return value == start and used == total


def bounds(t: int, a: int) -> tuple[int, int]:
    """Sharp numerator interval, proved by prefix bounds in the text."""
    return 3**t - 2**t, 3 ** (t - 1) + 2 ** (a - t + 1) * (3 ** (t - 1) - 2 ** (t - 1))


def check_small_target_interface() -> None:
    """Independently compare the deterministic criterion with all short words."""
    for t, a in ((3, 5), (5, 8), (9, 15)):
        exact = set()
        for cuts in combinations(range(1, a), t - 1):
            points = (0, *cuts, a)
            word = [points[i + 1] - points[i] for i in range(t)]
            exact.add(numerator(word))
        low, high = bounds(t, a)
        require(
            min(exact) == low and max(exact) == high, 'sharp target bounds attained'
        )
        detected = {
            n for n in range(low, high + 1, 2) if target_test(n, 2**a - 3**t, t, a)
        }
        require(
            detected == exact, 'target dynamics equal the complete composition list'
        )


def complete_fold_refutation(delta: int, ns: list[int]) -> None:
    """Enumerate every possible affine target; no free translation cutoff."""
    t, a = len(BASE), sum(BASE)
    minus, plus = 2**a - 3**t, 2**a + 3**t
    require((t, a) == (23, 37) and gcd(t, a) == 1, 'primitive total parameters')
    require((minus, plus) == (43295774645, 231582132299), 'displayed factors')
    require(delta == 10026527811826079758855, 'displayed full conductor')
    require(min(ns) > 5 * delta, 'counterexample has every state above five')
    require(
        Fraction(min(ns), delta) == Fraction(255759507371, 43295774645),
        'displayed exact minimum',
    )
    require(gcd(ns[0], delta) == plus, 'remaining denominator equals the minus factor')
    residues = {
        (sign * 2**k * (n // plus)) % minus
        for n in ns
        for sign in (-1, 1)
        for k in range(4)
    }
    low, high = bounds(t, a)
    require(len(residues) == 260, 'complete distinct affine residue count')
    require((low, high) == (94134790219, 1028188503373849), 'displayed target interval')
    count = accepted = 0
    for residue in sorted(residues):
        first = residue + ((low - residue + minus - 1) // minus) * minus
        if first % 2 == 0:
            first += minus
        require(first % 2 == 1 and first >= low, 'first candidate positive and odd')
        require(first - 2 * minus < low, 'no earlier odd candidate omitted')
        for n in range(first, high + 1, 2 * minus):
            count += 1
            accepted += target_test(n, minus, t, a)
    require(count == 3086958, 'complete possible affine target count')
    require(accepted == 0, 'no signed dyadic affine fold of scale at most eight')
    print('complete target remainder', count, 'accepted', accepted)


def controls() -> None:
    """Preserve actual integer cycles of the two comparison maps and signs."""
    for multiplier, offset, word, start in (
        (3, -1, [1, 2], 5),
        (3, -1, [1, 1, 1, 2, 1, 1, 4], 17),
        (3, 1, [1], -1),
        (3, 1, [1, 2], -5),
        (3, 1, [1, 1, 1, 2, 1, 1, 4], -17),
        (5, 1, [1, 1, 5], 13),
        (5, 1, [1, 3, 3], 17),
    ):
        delta, ns = rotations(word, multiplier, offset)
        values = [Fraction(n, delta) for n in ns]
        require(values[0] == start, 'control start retained')
        require(
            all(x.denominator == 1 for x in values), 'control cycle remains integral'
        )
        if multiplier == 3:
            require(delta < 0, 'sign controls violate positive conductor')
        else:
            require(multiplier != 3, 'five-map controls violate multiplier hypothesis')
        doubled = word * 2
        require(
            sum(doubled[: len(word)]) == sum(doubled[len(word) :]),
            'equal control halves',
        )


def main() -> int:
    """Run exact witnesses, full finite refutation, and the control maps."""
    evidence_parser('Exact author evidence for L1067.', quick=False).parse_args()
    local_repair()
    _, delta, ns = unit_case(BASE, CARRY0, CARRY1, 9)
    check_small_target_interface()
    complete_fold_refutation(delta, ns)
    controls()
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
