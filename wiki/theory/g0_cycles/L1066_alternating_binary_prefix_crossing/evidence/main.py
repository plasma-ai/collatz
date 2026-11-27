"""Exact author checks of L1066; uniformity is proved in the companion text.

Generate literal two-copy words, reconstruct the full rational cycle,
check every comparison recurrence and the selected odd residual. Exercise
arbitrary binary prefix patterns and nonmechanical bases, and retain the
integer sign/multiplier controls. No data files or optional dependencies.
Expected runtime: a few seconds. Full mode only. From repository root:
uv run --no-sync python wiki/theory/g0_cycles/L1066_alternating_binary_prefix_crossing/evidence/main.py
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser

checker = Checker(quiet=True)


def require(condition: bool, label: str) -> None:
    """Keep exact obligations active under optimized Python."""
    if not checker.check(label, bool(condition)):
        raise ValueError(label)


def mechanical(t: int, a: int) -> list[int]:
    """Lower mechanical exponent word."""
    return [((i + 1) * a) // t - (i * a) // t for i in range(t)]


def rotations(
    word: list[int], multiplier: int = 3, offset: int = 1
) -> tuple[int, list[int]]:
    """Full conductor and rotated numerators, with exact closure checks."""
    num = exponent = 0
    for e in word:
        num = multiplier * num + offset * 2**exponent
        exponent += e
    delta = 2**exponent - multiplier ** len(word)
    require(delta != 0, 'nonzero conductor')
    nums = [num]
    for e in word[:-1]:
        new = multiplier * nums[-1] + offset * delta
        require(new % 2**e == 0, 'exact numerator rotation')
        nums.append(new // 2**e)
    require(
        multiplier * nums[-1] + offset * delta == nums[0] * 2 ** word[-1],
        'cyclic closure',
    )
    require(all(n % 2 for n in nums), 'all rotation numerators odd')
    return delta, nums


def witness(v: list[int], d0: list[int], d1: list[int]) -> Fraction | None:
    """Check an admissible literal instance and return its crossing residual."""
    t, a = len(v), sum(v)
    require(2**a > 3**t, 'positive base conductor')
    require(d0[0] == d1[0] == d0[t] == d1[t] == 0, 'endpoint carries vanish')
    ds = (d0, d1)
    word = [
        e + ds[b][i + 1] - ds[b][i] + ((1 - 2 * b) if i == t - 1 else 0)
        for b in range(2)
        for i, e in enumerate(v)
    ]
    if min(word) < 1:
        return None
    require(sum(word[:t]) == a + 1 and sum(word[t:]) == a - 1, 'half totals')
    delta, nums = rotations(word)
    require(delta == 2 ** (2 * a) - 3 ** (2 * t), 'full conductor retained')
    zs = [2 ** d0[i] * nums[i] - 2 ** (1 + d1[i]) * nums[t + i] for i in range(t)]
    zs.append(-zs[0])
    require(zs[0] > 0 > zs[-1], 'antiperiodic endpoint signs')
    require(all(z != 0 for z in zs), 'no zero comparison')
    for i in range(t):
        forcing = 2 ** d0[i] - 2 ** (1 + d1[i])
        require(
            2 ** v[i] * zs[i + 1] == 3 * zs[i] + forcing * delta,
            'exact comparison recurrence including final letter',
        )
    crossing = next((i for i in range(t) if zs[i] > 0 > zs[i + 1]), None)
    require(crossing is not None, 'a strict sign crossing exists')
    if crossing is None:
        raise ValueError('no crossing')
    h = 1 + d1[crossing] - d0[crossing]
    require(h in (1, 2), 'crossing scale is two or four')
    n = nums[crossing] - 2**h * nums[t + crossing]
    require(n % 2 == 1, 'residual full-conductor numerator odd')
    require(0 < 3 * n < (2**h - 1) * delta, 'strict crossing bound')
    require(0 < n < delta, 'nonzero full-conductor certificate')
    require(nums[0] % delta != 0, 'literal word is not integral')
    return Fraction(n, delta)


def one_carry_cases() -> None:
    """The named two-type tests, including all carry-position pairs."""
    for t, a, expected in ((5, 8, 12), (12, 20, 72), (41, 65, 600)):
        v = mechanical(t, a)
        count = 0
        maximum = Fraction(0)
        for p, q in product([None, *range(1, t)], repeat=2):
            d0, d1 = [0] * (t + 1), [0] * (t + 1)
            if p is not None:
                d0[p] = 1
            if q is not None:
                d1[q] = 1
            residual = witness(v, d0, d1)
            if residual is not None:
                count += 1
                maximum = max(maximum, residual)
        require(count == expected, 'complete admissible one-carry count')
        print('one-carry base', (t, a), 'admissible pairs', count, 'max R', maximum)
    require(2**19 < 3**12 < 2**20, 'positive t=12 test uses exponent 20')


def binary_cases() -> None:
    """Finite arbitrary-binary diagnostics, without a mechanical restriction."""
    bases = [
        mechanical(t, a)
        for t in range(2, 8)
        for a in range(t + 1, 2 * t)
        if 2**a > 3**t
    ]
    count = 0
    for v in bases:
        t = len(v)
        choices = [[0, *b, 0] for b in product((0, 1), repeat=t - 1)]
        for d0, d1 in product(choices, repeat=2):
            if witness(v, d0, d1) is not None:
                count += 1
    require(count == 4240, 'complete small mechanical binary count')
    nonmechanical = 0
    for v in ([2], [7, 1, 1, 2], [2, 3], [4, 1, 2, 1]):
        choices = [[0, *b, 0] for b in product((0, 1), repeat=len(v) - 1)]
        for d0, d1 in product(choices, repeat=2):
            if witness(v, d0, d1) is not None:
                nonmechanical += 1
    require(nonmechanical > 0, 'nonmechanical and one-letter cases checked')
    print('arbitrary binary cases', count, 'additional base cases', nonmechanical)


def controls() -> None:
    """Actual control cycles survive the hypotheses and integer obstruction."""
    cases = [
        (3, -1, [1, 2], 5),
        (3, -1, [1, 1, 1, 2, 1, 1, 4], 17),
        (3, 1, [1], -1),
        (3, 1, [1, 2], -5),
        (3, 1, [1, 1, 1, 2, 1, 1, 4], -17),
        (5, 1, [1, 1, 5], 13),
        (5, 1, [1, 3, 3], 17),
    ]
    for multiplier, offset, word, start in cases:
        delta, ns = rotations(word, multiplier, offset)
        values = [Fraction(n, delta) for n in ns]
        require(values[0] == start, 'control start')
        require(all(x.denominator == 1 and x.numerator % 2 for x in values), 'odd control')
        if multiplier == 3:
            require(delta < 0, 'sign controls fail positive conductor')
        for x, y in product(values, repeat=2):
            for h in (1, 2):
                residual = x - 2**h * y
                require(abs(residual) >= 1, 'integer controls have no small residual')
        doubled = word * 2
        t = len(word)
        require(sum(doubled[:t]) == sum(doubled[t:]), 'repeated controls have equal halves')
    print('all sign and multiplier controls retained')


def main() -> int:
    """Run finite exact diagnostics; the paper proof supplies uniformity."""
    evidence_parser('Exact author evidence for L1066.', quick=False).parse_args()
    one_carry_cases()
    binary_cases()
    controls()
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
