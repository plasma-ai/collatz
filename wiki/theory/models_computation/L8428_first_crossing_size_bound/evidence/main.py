"""Complete author evidence for L8428's first-crossing finite remainder.

Exact integers and fractions, no input files or external theorem dependencies.
Checks K=1..970, the boundary K=971, all odd sources 3..100000, and native
controls. Full coverage, no quick mode, expected runtime a few seconds.
All mathematical checks survive python -O.
"""

import json
from fractions import Fraction

from tools import Checker, evidence_parser

checker = Checker(quiet=True)


def require(condition, label):
    if not checker.check(label, bool(condition)):
        raise ValueError(label)


def size_bounds():
    maximum = 0
    maximizers = []
    A = 1
    for k in range(1, 971):
        A *= 3
        n = A.bit_length()
        D = (1 << n) - A
        require(D > 0, 'positive first-crossing power gap')
        bound = k * A // (3 * D)
        require(bound <= 99729, 'complete input-size cutoff')
        if bound > maximum:
            maximum, maximizers = bound, [k]
        elif bound == maximum:
            maximizers.append(k)
    require((maximum, maximizers) == (99729, [306]), 'exact maximum size bound')
    A *= 3
    n = A.bit_length()
    boundary = 971 * A // (3 * ((1 << n) - A))
    require((n, boundary) == (1539, 330587), 'first uncovered odd-count boundary')
    return dict(
        odd_count_cap=970,
        input_cap=maximum,
        maximizers=maximizers,
        next_odd_count=971,
        next_length=n,
        next_input_bound=boundary,
    )


def ordinary_sources():
    checked = maximum = 0
    for start in range(3, 100001, 2):
        x, A, B, C, k = start, 1, 1, 0, 0
        for n in range(1, 2001):
            bit = x % 2
            if bit:
                x = (3 * x + 1) // 2
                A *= 3
                C = 3 * C + B
                k += 1
            else:
                x //= 2
            B *= 2
            if A < B:
                require(bit == 0 and n == A.bit_length(), 'first crossing length')
                require(B * x == A * start + C, 'literal affine endpoint')
                require(3 * C <= k * A, 'first crossing carry bound')
                require(x < start, 'complete ordinary remainder descends')
                checked += 1
                maximum = max(maximum, n)
                break
        else:
            require(False, 'ordinary source crosses within the enforced cap')
    require((checked, maximum) == (49999, 135), 'complete ordinary source scope')
    return dict(
        odd_sources=checked,
        largest_source=99999,
        step_cap=2000,
        largest_crossing=maximum,
    )


def controls():
    cycles = [
        (Fraction(5, 7), '1100', 3, 1),
        (Fraction(19, 5), '11100', 3, 1),
        (5, '110', 3, -1),
        (17, '11110111000', 3, -1),
        (13, '1110000', 5, 1),
        (17, '1100100', 5, 1),
        (1, '10' * 5, 3, 1),
        (5, '1100', 3, 7),
        (19, '11100', 3, 5),
    ]
    for start, word, multiplier, offset in cycles:
        x = Fraction(start)
        for bit in word:
            require(
                x.denominator % 2 == 1 and x.numerator % 2 == int(bit),
                'native physical parity',
            )
            x = (multiplier * x + offset) / 2 if bit == '1' else x / 2
            require(x > 0, 'positive native control row')
        require(x == start, 'native control closes')
    return len(cycles)


def main():
    evidence_parser(__doc__.splitlines()[0], quick=False).parse_args()
    print(
        json.dumps(
            dict(
                bounds=size_bounds(), ordinary=ordinary_sources(), controls=controls()
            ),
            sort_keys=True,
        )
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
