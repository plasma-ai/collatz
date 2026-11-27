"""Exact author evidence for L1063.

Checks every binary decoration of lengths 1 through 10 on two bases;
the local residual and alternating descent; mechanical rotation-unit
identities; a literal perturbed grid and its adaptive repair; a failure
outside the size premise; and the sign and multiplier controls.

Inputs are the explicit parameters below. Uses integer/Fraction arithmetic
and tools.Checker. Expected runtime is a few seconds; full mode only.
From the repository root:
uv run --no-sync python wiki/theory/g0_cycles/L1063_binary_carry_residual_or_descent/evidence/main.py

Finite author checks do not establish the unbounded theorem or independent
verification. The accompanying proof establishes the infinite statement.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import product
from math import gcd

from tools import Checker, evidence_parser

checker = Checker(quiet=True)


def require(condition: bool, label: str) -> None:
    """Retain every obligation under optimized Python as well."""
    if not checker.check(label, bool(condition)):
        raise ValueError(label)


def rotations(
    word: list[int], multiplier: int = 3, offset: int = 1
) -> tuple[int, list[int]]:
    """Reconstruct full numerators by Horner and exact rotations."""
    numerator = exponent_sum = 0
    for exponent in word:
        numerator = multiplier * numerator + offset * (1 << exponent_sum)
        exponent_sum += exponent
    delta = (1 << exponent_sum) - multiplier ** len(word)
    require(delta != 0, 'nonzero conductor')
    values = [numerator]
    for exponent in word[:-1]:
        nxt = multiplier * values[-1] + offset * delta
        require(nxt % (1 << exponent) == 0, 'exact rotation division')
        values.append(nxt >> exponent)
    require(
        multiplier * values[-1] + offset * delta == values[0] << word[-1],
        'word recurrence closes',
    )
    require(all(value % 2 for value in values), 'all full numerators odd')
    return delta, values


def mechanical(t: int, a: int) -> list[int]:
    """Return the lower mechanical exponent word."""
    return [((j + 1) * a) // t - (j * a) // t for j in range(t)]


def literal_word(base: list[int], bits: list[int]) -> list[int]:
    """Apply only the stated changes at copy-end positions."""
    word = []
    for j, bit in enumerate(bits):
        word.extend(base[:-1])
        word.append(base[-1] + bits[(j + 1) % len(bits)] - bit)
    require(min(word) >= 1, 'literal decoration is admissible')
    require(sum(word) == len(bits) * sum(base), 'total exponent preserved')
    return word


def boundaries(base: list[int], bits: list[int]) -> tuple[int, list[int]]:
    """Compute copy-start numerators without constructing all rotations."""
    x, y = 2 ** sum(base), 3 ** len(base)
    _, rb = rotations(base)
    r = rb[0]
    delta = x ** len(bits) - y ** len(bits)
    numerator = 0
    xp = 1
    for bit in bits:
        numerator = y * numerator + r * xp * 2**bit
        xp *= x
    start = numerator
    out = []
    for bit in bits:
        require(numerator % 2**bit == 0, 'boundary scaling is integral')
        out.append(numerator // 2**bit)
        numerator, rem = divmod(y * numerator + r * 2**bit * delta, x)
        require(rem == 0, 'scaled boundary recurrence exact')
    require(numerator == start, 'boundary recurrence closes')
    require(all(n % 2 for n in out), 'boundary full numerators odd')
    return delta, out


def check_pattern(
    base: list[int], bits: list[int], expect_small: bool = True
) -> tuple[int, list[int], list[tuple[int, int]]]:
    """Check every local choice and classify the remaining patterns."""
    delta, ns = boundaries(base, bits)
    x, y = 2 ** sum(base), 3 ** len(base)
    _, rb = rotations(base)
    u, c = F(y, x), F(rb[0], x)
    bound = c * (1 - u)
    if expect_small:
        require(bound < 1, 'exact size premise')
    d = len(bits)
    patterns = []
    for j, s in enumerate(bits):
        if bits[(j + 1) % d] == s and bits[(j + 2) % d] != s:
            inds = [j, (j + 1) % d, (j + 2) % d]
            coeffs = [2**s, -(2 ** (s + 1)), 2 ** (1 - s)]
            n = sum(k * ns[i] for k, i in zip(coeffs, inds))
            increment = F(2**s * (ns[(j + 1) % d] - ns[j]), delta)
            require(F(n, delta) == (u - 1) * increment, 'second difference identity')
            require(n % 2 == 1, 'odd full-conductor residual')
            require(0 < abs(F(n, delta)) < bound, 'strict nonzero local bound')
            require((n > 0) == (s == 0), 'local sign')
            patterns.append((j, n))
    if not patterns:
        if len(set(bits)) == 1:
            require(all(F(n, delta) == F(rb[0], x - y) for n in ns), 'constant descent')
        else:
            require(d % 2 == 0, 'alternation has even length')
            require(
                all(bits[j] != bits[(j + 1) % d] for j in range(d)),
                'alternating classification',
            )
            numerator = ns[0] + 2 * ns[1] if bits[0] == 0 else 2 * ns[0] + ns[1]
            require(
                F(numerator, delta) == F(3 * rb[0], x - y),
                'alternating descent identity',
            )
            require(gcd(x - y, 3) == 1, 'base denominator prime to three')
    return delta, ns, patterns


def check_mechanical(t: int, a: int) -> None:
    """Check the intercept formula and each consecutive single-unit difference."""
    word = mechanical(t, a)
    delta, ns = rotations(word)
    g = gcd(t, a)
    if g > 1:
        primitive = mechanical(t // g, a // g)
        dp, np = rotations(primitive)
        require(word == primitive * g, 'mechanical repeated base')
        require(F(ns[0], delta) == F(np[0], dp), 'repeated base has same fixed point')
        return
    by_intercept = {j * a % t: ns[j] for j in range(t)}
    require(len(by_intercept) == t, 'all mechanical intercepts occur')
    for k in range(t - 1):
        j = ((t - 1 - k) * pow(a, -1, t)) % t
        require(0 < j < t, 'unique changed prefix is noninitial')
        term = 3 ** (t - 1 - j) * 2 ** ((j * a + k) // t)
        require(
            by_intercept[k + 1] - by_intercept[k] == term,
            'single-unit rotation difference',
        )
        require(gcd(term, abs(delta)) == 1, 'difference is a conductor unit')


def perturbation() -> None:
    """Reconstruct the failed fixed indices and the new local repair."""
    t, a, p = 41, 65, 4
    q, d = p + 1, 2 * p * (p + 1)
    base = mechanical(t, a)
    bits = [
        int((j % 2 == 0 and (j // 2) % p == 0) or (j % 2 == 1 and (j // 2) % q == 0))
        for j in range(d)
    ]
    delta, ns = boundaries(base, bits)
    indices, signs = [32, 16, 14, 4, 34], [1, 1, -1, -1, 1]
    original = F(sum(s * ns[j] for s, j in zip(signs, indices)), delta)
    require(F(13, 100) < original < F(14, 100), 'original five-term certificate')
    bits[0] = 0
    delta2, ns2, patterns = check_pattern(base, bits)
    require(delta2 == delta, 'bit defect retains full conductor')
    failed = F(sum(s * ns2[j] for s, j in zip(signs, indices)), delta)
    require(10 < failed < 11, 'fixed five-index certificate fails')
    require(len(patterns) == 8 and patterns[0][0] == 6, 'adaptive local selection')
    repair = F(patterns[0][1], delta)
    require(F(2, 100) < repair < F(3, 100), 'adaptive repair below one')
    direct_delta, direct_ns = rotations(literal_word(base, bits))
    require(
        direct_delta == delta and direct_ns[::t] == ns2, 'direct whole-word cross-check'
    )
    require(min(direct_ns) > delta, 'all perturbed rotations exceed one')
    print('one-bit defect: fixed residual in (10,11), adaptive residual in (0.02,0.03)')


def controls() -> None:
    """Preserve every required integer cycle and its odd linear combinations."""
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
        values = [F(n, delta) for n in ns]
        require(values[0] == start, 'control start')
        require(
            all(v.denominator == 1 and v.numerator % 2 for v in values),
            'integer control orbit',
        )
        if multiplier == 3:
            require(delta < 0, 'sign control fails positive conductor')
        else:
            require(
                gcd(len(word), sum(word)) == 1,
                'control admits no repeated-copy decomposition',
            )
            balanced = mechanical(len(word), sum(word))
            require(
                all(word != balanced[j:] + balanced[:j] for j in range(len(word))),
                'control base is not mechanical',
            )
        for j in range(len(word)):
            for coeffs in ((1, -2, 2), (2, -4, 1)):
                residual = sum(
                    k * values[(j + h) % len(word)] for h, k in enumerate(coeffs)
                )
                require(
                    residual.denominator == 1 and residual.numerator % 2,
                    'control residual stays odd integral',
                )
                require(abs(residual) >= 1, 'control residual cannot be small')
    print('sign and multiplier controls retained')


def main() -> int:
    """Run finite checks; the companion proof establishes the infinite claim."""
    evidence_parser('Exact author evidence for L1063.', quick=False).parse_args()
    total = 0
    for t, a in ((5, 8), (41, 65)):
        base = mechanical(t, a)
        for d in range(1, 11):
            for bits_tuple in product((0, 1), repeat=d):
                check_pattern(base, list(bits_tuple))
                total += 1
        for bits in ([0], [1, 0], [0, 0, 1], [1, 1, 0, 0]):
            delta, ns = boundaries(base, bits)
            direct_delta, direct_ns = rotations(literal_word(base, bits))
            require(
                delta == direct_delta and ns == direct_ns[::t],
                'small literal word cross-check',
            )
    require(total == 4092, 'complete binary census count')
    print('checked', total, 'binary decorations')
    for t in range(1, 33):
        for a in range(t, 2 * t + 1):
            check_mechanical(t, a)
    for t, a in ((41, 65), (306, 485), (10, 16), (12, 24)):
        check_mechanical(t, a)
    for t in (1, 2, 8):
        base = [2] * t
        delta, ns, _ = check_pattern(base, [0, 1])
        require(0 < F(ns[1], delta) < 1, 'alternating lift of trivial cycle excluded')
        delta, ns, _ = check_pattern(base, [1, 1, 1])
        require(all(n == delta for n in ns), 'constant trivial cycle retained')
    perturbation()
    delta, _, patterns = check_pattern([10] + [1] * 8 + [2], [0, 0, 1], False)
    require(F(patterns[0][1], delta) > 16, 'counterexample without size premise')
    controls()
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
