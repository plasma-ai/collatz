"""Exact finite controls for the two nonlocal PF-H2 payment attempts.

Run through the owner's evidence/main.py, or run this file directly with
uv run --no-sync python. Stdlib rational arithmetic and tools.Checker;
no inputs, files written, random choices, caches or optional dependencies.
Every expanding binary period of length at most nine is checked as a
formal real tail and as one actual positive finite prefix. Such a prefix
is not claimed to retain that period forever. The quadratic band is
checked for 256 blocks with proved analytic tail brackets, not a truncated
tail verdict. Five exact rotated-prefix joins and mutation controls are
included. None of these checks establishes an infinite integer realizer,
H2 forcing, or the missing positive renewal payment.
"""

from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser


def step(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def carry(word):
    value = 0
    for t, bit in enumerate(word):
        value = 3**bit * value + bit * (1 << t)
    return value


def actual(seed, word, endpoint):
    value = seed
    for bit in word:
        if value % 2 != bit:
            return False
        value = step(value)
    return value == endpoint


def table(bit, q, eta):
    if not bit:
        return -(q % 2)
    if q % 2:
        return 0 if eta < Fraction(2, 3) else 2
    return -1 if eta < Fraction(1, 3) else 1


def period_control(word):
    count, length = sum(word), len(word)
    scale, power = 1 << length, 3**count
    error = Fraction(carry(word), power - scale)
    first_error = error
    seed = (-carry(word) * pow(power, -1, scale)) % scale + scale
    value, multiplier, normalized = seed, Fraction(1), Fraction(seed)
    defects = []
    valid = True
    for bit in word:
        q = error.numerator // error.denominator
        eta = error - q
        next_error = (3**bit * error - bit) / 2
        next_q = next_error.numerator // next_error.denominator
        defect = 2 * next_q - 3**bit * q + bit
        next_value = step(value)
        normalized += Fraction(bit, 3) / multiplier
        multiplier *= Fraction(3**bit, 2)
        valid &= (
            value % 2 == bit
            and error >= 1
            and defect == table(bit, q, eta)
            and defect in {-1, 0, 1, 2}
            and 2 * (next_value + next_q) == 3**bit * (value + q) + defect
            and next_value / multiplier == normalized
            and next_value + next_error == (seed + first_error) * multiplier
        )
        value, error = next_value, next_error
        defects.append(defect)
    valid &= error == first_error
    if not any(defects):
        valid &= (seed + first_error.numerator // first_error.denominator) % scale == 0
    return valid, first_error, defects


def horizon(h):
    left, right, k = 64, 27 * h**3, 1
    while left <= right:
        left *= 32
        right *= 27
        k += 1
    return k


def band_control():
    cutoff = 256
    clocks, depths = [Fraction(1)], []
    valid = True
    for j in range(cutoff):
        depth = 2 if j < 74 or clocks[-1] < (j + 2) ** 2 else 1
        depths.append(depth)
        clocks.append(clocks[-1] * Fraction(3**depth, 2 ** (depth + 1)))
        if j >= 74:
            valid &= Fraction((j + 2) ** 2, 2) < clocks[j] < 2 * (j + 2) ** 2
    valid &= Fraction((cutoff + 2) ** 2, 2) < clocks[-1] < 2 * (cutoff + 2) ** 2
    valid &= all(
        5 * d + 2 - 3 * nxt >= 1 and 7 - 3 * nxt >= 1
        for d, nxt in zip(depths, depths[1:])
    )
    # Bounds for the entire normalized tail beyond cutoff, derived from
    # b/A between 1/(6(j+2)^2) and 10/(9(j+2)^2) and integral comparison.
    lower = Fraction(1, 6 * (cutoff + 2))
    upper = Fraction(10, 9 * (cutoff + 1))
    for j in range(cutoff - 1, 73, -1):
        contribution = (1 - Fraction(2, 3) ** depths[j]) / clocks[j]
        lower += contribution
        upper += contribution
        valid &= clocks[j] * lower >= Fraction(j + 2, 12)
        valid &= clocks[j] * upper <= Fraction(20 * (j + 2) ** 2, 9 * (j + 1))
    return valid


def rotation_control(a):
    n, m, endpoint = 62739 + 472392 * a, 34815 + 262144 * a, 70582 + 531441 * a
    source = [1, 1, 0]
    candidate = [1] * 11 + [0, 1] + [0] * 5
    y = m
    for _ in range(10):
        y = step(y)
    z = step(step(y))
    source_middle = step(n)
    k = n.bit_length()  # ceil(log2(n+1)) for positive integers
    return (
        actual(n, source, endpoint)
        and actual(m, candidate, endpoint)
        and 0 < m < n
        and min(source_middle, step(source_middle), endpoint) > n
        and n % 9 == 0
        and 9 * n + 5 == 8 * endpoint
        and carry(candidate) == 529393
        and 3**12 * m + carry(candidate) == 2**18 * endpoint
        and 16 * n + 9 == 3**10 * (17 + 128 * a)
        and (2**5 * carry(source) - carry([1, 0, 1])) // 9 == 17
        and y != source_middle
        and z != n
        and abs(source_middle - y) >= 4
        and (source_middle - y) % 4 == 0
        and (z - n) % 2 == 0
        and 10 < k and 5 < 7 * k and 2 < 4 * k
    )


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    count, valid = 0, True
    for length in range(1, 10):
        for word in product((0, 1), repeat=length):
            if 3 ** sum(word) > 2**length:
                count += 1
                valid &= period_control(word)[0]
    checker.check(f'{count} expanding periods: real tail, rounding and actual finite prefixes', valid)
    checker.check('1110 mixed-sign defects', period_control((1, 1, 1, 0))[1:] == (
        Fraction(19, 11), [2, -1, 1, -1]
    ))
    checker.check('110 integral minus-map control', period_control((1, 1, 0))[1:] == (
        Fraction(5), [0, 0, 0]
    ))
    checker.check('exact threshold boundaries', all(
        table(bit, q, eta) == 2 * ((3**bit * (q + eta) - bit) // 2) - 3**bit * q + bit
        for bit in (0, 1) for q in range(1, 9)
        for eta in (Fraction(0), Fraction(1, 3), Fraction(2, 3), Fraction(999, 1000))
    ))
    checker.check('wrong completion sign rejected', (3 * Fraction(19, 11) + 1) / 2 != Fraction(23, 11))
    checker.check('fixed horizon dominates the integer divisibility reserve', all(
        2 ** horizon(h) > 2 ** (v + 1) * h
        for v in range(9)
        for h in (2 ** (v + 1) + 1, 2 ** (v + 1) + 3, 2 ** (v + 3) + 1)
    ))
    checker.check('exact logarithm and quadratic-band base certificates',
                  32**4 < 2 * 27**4 and 3**5 < 2**8
                  and 9**73 < 8**73 * 75**2 and 9**74 > 8**74 * 76**2
                  and 8 * 77**2 < 9 * 76**2 and 2 * 77**2 < 3 * 76**2)
    checker.check('quadratic band and non-truncated remainder brackets', band_control())
    checker.check('five positive rotated-prefix joins', all(rotation_control(a) for a in (0, 1, 2, 7, 1000)))
    candidate = [1] * 11 + [0, 1] + [0] * 5
    checker.check('mutated smaller seed rejected', not actual(34816, candidate, 70582))
    checker.check('fixed macroletter signed density control', 3**16 == 43046721 > 33554432 == 2**25)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
