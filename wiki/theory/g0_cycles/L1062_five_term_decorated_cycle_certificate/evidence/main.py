"""Exact author evidence for L1062.

Reconstructs three decorated cycle words and checks the five specified
rotation indices, the separated-grid identity, both positive residual
terms, the full-conductor odd numerator, and the size bound. A fourth
base demonstrates failure without the size hypothesis. Checks the
3x-1, negative 3x+1, and 5x+1 integer control cycles directly.

Inputs are the explicit word parameters below. Arithmetic is exact
integer/Fraction arithmetic; dependencies are the standard library and
tools.Checker. Expected runtime is a few seconds, full mode only.
From the repository root:
uv run --no-sync python wiki/theory/g0_cycles/L1062_five_term_decorated_cycle_certificate/evidence/main.py

These finite checks do not establish the infinite theorem or independent
verification. The accompanying proof supplies the unbounded argument.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import product

from tools import Checker, evidence_parser

checker = Checker(quiet=True)


def require(condition: bool, label: str) -> None:
    """Fail on an unmet obligation, including under optimized Python."""
    if not checker.check(label, bool(condition)):
        raise ValueError(label)


def rotations(
    word: list[int], multiplier: int = 3, offset: int = 1
) -> tuple[int, list[int]]:
    """Horner numerator, then the exact affine rotation recurrence."""
    numerator = exponent_sum = 0
    for exponent in word:
        numerator = multiplier * numerator + offset * (1 << exponent_sum)
        exponent_sum += exponent
    delta = (1 << exponent_sum) - multiplier ** len(word)
    require(delta != 0, 'nonzero conductor')
    values = [numerator]
    for exponent in word[:-1]:
        next_numerator = multiplier * values[-1] + offset * delta
        require(next_numerator % (1 << exponent) == 0, 'exact rotation division')
        values.append(next_numerator >> exponent)
    require(
        multiplier * values[-1] + offset * delta == values[0] << word[-1],
        'cyclic recurrence closes',
    )
    require(all(value % 2 for value in values), 'all rotated numerators odd')
    return delta, values


def decorated(base: list[int], p: int) -> tuple[list[int], list[int]]:
    """Build the binary pulse decoration and its literal exponent word."""
    q = p + 1
    d = 2 * p * q
    pulses = [
        int((j % 2 == 0 and (j // 2) % p == 0) or (j % 2 == 1 and (j // 2) % q == 0))
        for j in range(d)
    ]
    word = []
    for j in range(d):
        word.extend(base[:-1])
        word.append(base[-1] + pulses[(j + 1) % d] - pulses[j])
    require(min(word) >= 1, 'decorated word admissible')
    require(len(word) == len(base) * d, 'decorated length')
    require(sum(word) == sum(base) * d, 'decoration preserves exponent sum')
    return pulses, word


def copy_index(i: int, h: int, p: int) -> int:
    """Locate a separated-grid pair among the even copy positions."""
    q = p + 1
    s = (i + p * (((h - i) * pow(p, -1, q)) % q)) % (p * q)
    require(s % p == i and s % q == h, 'CRT grid index')
    return 2 * s


def check_grid(base: list[int], p: int, expect_small: bool) -> None:
    """Compare the explicit residual with the original word recurrence."""
    t, a = len(base), sum(base)
    require(p >= 4 and base[-1] >= 2, 'grid construction hypotheses')
    base_delta, base_values = rotations(base)
    x, y = 2**a, 3**t
    require(base_delta == x - y > 0, 'base has positive conductor')
    u, c = F(y, x), F(base_values[0], x)
    q = p + 1
    pulses, word = decorated(base, p)
    delta, values = rotations(word)
    require(delta == x ** (2 * p * q) - y ** (2 * p * q), 'full conductor')
    grid = [(0, 1), (0, 3), (p - 1, 2), (p - 2, 2), (p - 3, 2)]
    signs = [1, 1, -1, -1, 1]
    indices = [t * copy_index(i, h, p) for i, h in grid]
    require(len(set(indices)) == 5, 'five distinct original coordinates')
    require([pulses[i // t] for i in indices] == [1, 1, 0, 0, 0], 'row scaling')
    residual = sum(sign * values[i] for sign, i in zip(signs, indices))
    term_f = c * u ** (2 * p - 7) * (1 - u**2) * (1 - u**4) / (1 - u ** (2 * p))
    term_g = c * (1 - u**2) ** 2 / (2 * (1 - u ** (2 * q)))
    require(F(residual, delta) == term_f + term_g, 'exact five-term residual')
    require(0 < term_f < c * (1 - u**2), 'positive bounded F residual')
    require(0 < term_g < c * (1 - u**2) / 2, 'positive bounded G residual')
    require(residual > 0 and residual % 2 == 1, 'positive odd full numerator')
    upper = F(3, 2) * c * (1 - u**2)
    require(F(residual, delta) < upper, 'strict total size bound')
    for i, h in grid:
        j = copy_index(i, h, p)
        fi = c * u ** (2 * p - 1 if i == 0 else 2 * i - 1) / (1 - u ** (2 * p))
        gh = c * u ** (2 * q - 2 if h == 0 else 2 * h - 2) / (1 - u ** (2 * q))
        require(
            F((2 ** pulses[j]) * values[t * j], delta) == c / (1 - u) + fi + gh,
            'separated grid agrees with direct rotation',
        )
    if expect_small:
        require(upper < 1 and residual < delta, 'certificate below full conductor')
        require(c < F(t, 3), 'mechanical base numerator bound')
    else:
        require(upper > 1 and residual > delta, 'size hypothesis cannot be dropped')
    print(
        'grid',
        (t, a, p),
        'indices',
        indices,
        'certificate below conductor',
        expect_small,
    )


def controls() -> None:
    """Preserve each sign and multiplier control as an integer cycle."""
    cases = [
        (3, -1, [1], 1),
        (3, -1, [1, 2], 5),
        (3, -1, [1, 1, 1, 2, 1, 1, 4], 17),
        (3, 1, [1], -1),
        (3, 1, [1, 2], -5),
        (3, 1, [1, 1, 1, 2, 1, 1, 4], -17),
        (5, 1, [1, 1, 5], 13),
        (5, 1, [1, 3, 3], 17),
    ]
    for multiplier, offset, word, start in cases:
        delta, numerators = rotations(word, multiplier, offset)
        require(F(numerators[0], delta) == start, 'control start')
        values = [F(value, delta) for value in numerators]
        require(
            all(value.denominator == 1 and value.numerator % 2 for value in values),
            'control odd integer values',
        )
        if multiplier == 3:
            require(delta < 0, 'sign control violates positive conductor')
        for coefficients in product((-1, 0, 1), repeat=len(word)):
            if sum(coefficient != 0 for coefficient in coefficients) % 2:
                signed_sum = sum(c * value for c, value in zip(coefficients, values))
                require(abs(signed_sum) >= 1, 'control has no odd-support small sum')
    print('all sign and multiplier controls retained')


def main() -> int:
    """Run all finite checks; the infinite proof is on the claim page."""
    evidence_parser('Exact author evidence for L1062.', quick=False).parse_args()
    for t, a, p in ((5, 8, 4), (41, 65, 4), (306, 485, 6)):
        base = [((i + 1) * a) // t - (i * a) // t for i in range(t)]
        check_grid(base, p, True)
    check_grid([10] + [1] * 8 + [2], 4, False)
    controls()
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
