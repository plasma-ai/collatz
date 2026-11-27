"""Check the exact cancellation witnesses for L5111 without a solver.

From the repository root:
uv run --no-sync python wiki/theory/models_computation/L5111_no_separated_burst_rank/evidence/main.py

Recompute twelve positive integer bursts and their weighted marginal balances,
two quotient paths, each representative of their source fibers, and four
control cycles. Inputs are embedded and all arithmetic is integral. Requires
only the standard library and tools.Checker; runtime is a few seconds or less.
The proof explains why these finite balances exclude all component functions.
No classification of an unresolved orbit or proof of Collatz is attempted.
"""

from collections import Counter
from math import gcd

from tools import Checker, evidence_parser


ROWS = ((3, 7, 13), (1, 11, 13), (3, 47, 121), (2, 159, 607),
        (4, 55, 47), (2, 25, 19), (1, 207, 263), (2, 37, 7),
        (3, 91, 103), (1, 99, 7), (1, 65, 49), (3, 121, 91))


def coordinates(n, a=3, c=1):
    if n <= 0 or n % 2 == 0:
        raise ValueError('positive odd integer required')
    x = (a - 2) * n + c
    if x <= 0:
        raise ValueError('nonzero positive translated coordinate required')
    k = (x & -x).bit_length() - 1
    u = x >> k
    s, v = 0, u
    while v % a == 0:
        s += 1
        v //= a
    return (k, u), (k + s, v)


def burst(n, a=3, c=1):
    if n <= 0 or n % 2 == 0:
        raise ValueError('positive odd integer required')
    odd_steps = 0
    while n % 2:
        n = (a * n + c) // 2
        odd_steps += 1
        if n <= 0 or odd_steps > 1000:
            raise RuntimeError('invalid or unfinished witness burst')
    even_steps = 0
    while n % 2 == 0:
        n //= 2
        even_steps += 1
        if even_steps > 1000:
            raise RuntimeError('unfinished witness halving run')
    return n, odd_steps


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker(quiet=True)
    source = [Counter(), Counter()]
    target = [Counter(), Counter()]
    odd_charge = 0
    for weight, n, expected in ROWS:
        end, count = burst(n)
        check.check(f'actual burst from {n}', end == expected and n > 1 and weight > 0)
        before, _ = coordinates(n)
        after, _ = coordinates(expected)
        check.check(f'exact odd count at {n}', count == before[0])
        odd_charge += weight * count
        for axis in (0, 1):
            source[axis][before[axis]] += weight
            target[axis][after[axis]] += weight
    check.check('both coordinate marginals cancel', source == target)
    check.check('displayed run-length marginal', source[0] == {1: 8, 2: 5, 3: 7, 4: 4, 5: 2})
    check.check('displayed unit marginal', source[1] ==
                {1: 3, 3: 4, 5: 2, 7: 4, 13: 3, 19: 2, 23: 3, 25: 1, 33: 1, 61: 3})
    check.check('nonzero burst and odd-step charges', sum(source[0].values()) == 26 and odd_charge == 65)

    paths = ((37, 7, 13), (223, 425, 319, 911))
    expected_coordinates = (((1, 19), (3, 1), (1, 7)),
                            ((5, 7), (2, 71), (6, 5), (5, 19)))
    for path, expected in zip(paths, expected_coordinates):
        check.check(f'quotient coordinates on path {path[0]}',
                    tuple(coordinates(n)[1] for n in path) == expected)
        for n, following in zip(path, path[1:]):
            check.check(f'quotient-path burst {n}', burst(n)[0] == following)
            j, v = coordinates(n)[1]
            check.check(f'primitive quotient unit at {n}', gcd(v, 6) == 1)
            for k in range(1, j + 1):
                representative = 2**k * 3**(j - k) * v - 1
                check.check(f'equal successor at {n}, representative {k}',
                            coordinates(representative)[1] == (j, v)
                            and burst(representative)[0] == following)

    controls = ((3, -1, (5, 5), ((2, 1), (2, 1))),
                (3, -1, (17, 41, 17), ((4, 1), (3, 5), (4, 1))),
                (5, 1, (13, 13), ((4, 1), (4, 1))),
                (5, 1, (17, 27, 17), ((2, 13), (1, 41), (2, 13))))
    for a, c, path, expected in controls:
        check.check(f'control quotient at {a},{c},{path[0]}',
                    tuple(coordinates(n, a, c)[1] for n in path) == expected)
        for n, following in zip(path, path[1:]):
            check.check(f'control burst {a},{c},{n}', burst(n, a, c)[0] == following)
            j, v = coordinates(n, a, c)[1]
            for k in range(1, j + 1):
                numerator = 2**k * a**(j - k) * v - c
                valid = numerator % (a - 2) == 0
                check.check(f'integral control representative {a},{c},{n},{k}', valid)
                if not valid:
                    continue
                representative = numerator // (a - 2)
                check.check(f'control equal successor {a},{c},{n},{k}',
                            burst(representative, a, c)[0] == following)
    print('Exact marginal cancellation, crossing quotient paths, and all four controls.')
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
