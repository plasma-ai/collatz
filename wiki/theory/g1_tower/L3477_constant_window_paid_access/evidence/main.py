"""Check explicit paid constant-window approximants by exact rational arithmetic.

Default: n=1,2,4,8,12, both constant bits, and zero/one/mixed prefixes,
with deterministic mixed futures. Checks integer Q,P, paid divisibility,
all contacts, full costs, six error coefficients and an interior mutation.
About half a minute. --quick uses n=1,2,4. The all-order and all-tail
conclusions are mathematical arguments, not consequences of this finite test.
"""

from __future__ import annotations

import json
import random
from fractions import Fraction as F

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)
QBASE = F(2**36, 3**29)
ZBASE = F(2**19, 3**18)
U = F(8, 9)


def ck(ok, label):
    CHECKER.check(label, bool(ok))
    if not ok:
        raise ArithmeticError(label)


def valuation_two(x):
    x = F(x)
    ck(x != 0, 'valuation input is nonzero')
    top = abs(x.numerator)
    bottom = x.denominator
    return (top & -top).bit_length() - (bottom & -bottom).bit_length()


def source(bits):
    counts = [0]
    for bit in bits:
        counts.append(counts[-1] + bit)
    coefficients = [
        QBASE ** (k * (k - 1) // 2)
        * ZBASE**k
        * U ** counts[k]
        * (1 - U ** (7 * k + bits[k] + 1))
        for k in range(len(bits))
    ]
    return counts, coefficients


def check_window(n, epsilon, prefix):
    rng = random.Random(8129 + n)
    bits = [rng.randrange(2) for _ in range(5 * n + 8)]
    if prefix != 'mixed':
        bits[: 2 * n] = [int(prefix == 'ones')] * (2 * n)
    bits[2 * n : 5 * n] = [epsilon] * (3 * n)
    counts, h = source(bits)
    m, dimension = 4 * n, 2 * n + 1
    coefficients = [F(1)]
    for k in range(m, m + n):
        for root in (QBASE**k, U**7 * QBASE**k):
            old = coefficients
            coefficients = [
                (old[j] if j < len(old) else F(0)) - (root * old[j - 1] if j else F(0))
                for j in range(len(old) + 1)
            ]
    clearing = 261 * n * n - 31 * n - 1 + 2 * counts[2 * n] + 4 * epsilon * n
    qq = [
        3**clearing
        * (ZBASE * U**epsilon) ** j
        * QBASE ** (-j * (j + 1) // 2)
        * coefficients[j]
        for j in range(dimension)
    ]
    ck(all(x.denominator == 1 for x in qq), 'Q is integral')
    qq = [int(x) for x in qq]
    weights = []
    for j in range(dimension):
        s = m * j + (j - 1) ** 2 // 4 - j * (j + 1) // 2
        c = 36 * s + 19 * j + 21 * (j // 2)
        k = m - 1 - j
        b = 29 * k * (k - 1) // 2 + 32 * k + 2 * counts[k + 1] + 2
        weights.append(2**c * 3**b)
    ck(all(x % w == 0 for x, w in zip(qq, weights)), 'every coordinate is fully paid')
    u = [x // w for x, w in zip(qq, weights)]
    ck(
        all(valuation_two(x) == 3 * epsilon * j for j, x in enumerate(u)),
        'coordinate-dependent dyadic guard',
    )

    def coefficient(k, values):
        return sum((qq[j] * values[k - j] for j in range(min(k, 2 * n) + 1)), F(0))

    ck(all(coefficient(k, h) == 0 for k in range(m, m + n)), 'all contact equations')
    pp = [coefficient(k, h) for k in range(m)]
    ck(all(x.denominator == 1 for x in pp), 'complete prefix P is integral')
    error = 414 * n * n - 10 * n + 3 * counts[2 * n] + 9 * epsilon * n
    tail = [coefficient(5 * n + t, h) for t in range(6)]
    ck(valuation_two(tail[0]) == error, 'exact first error valuation')
    ck(
        all(valuation_two(x) > error for x in tail[1:]),
        'later tested coefficients cost more bits',
    )
    qnorm = sum(abs(x) for x in qq)
    cost = qnorm + sum(abs(int(x)) for x in pp)
    ck(3 * qnorm <= 4 * 3**clearing, 'ordinary Q bound')
    ck(cost < 2 * 3**clearing, 'full coefficient cost bound')
    ck(cost < 2**error, 'finite positive gain before bank height')
    mutant = bits.copy()
    mutant[3 * n] = 1 - mutant[3 * n]
    _, changed = source(mutant)
    broken = sum(coefficient(k, changed) != 0 for k in range(m, m + n))
    ck(broken > 0, 'interior change breaks the constant-window contacts')
    return {
        'n': n,
        'epsilon': epsilon,
        'prefix': prefix,
        'prefix_ones': counts[2 * n],
        'error_v2': error,
        'full_norm_bits_upper': cost.bit_length(),
        'gain_certified': error - cost.bit_length(),
        'mutated_nonzero_contacts': broken,
    }


def main():
    args = evidence_parser(__doc__).parse_args()
    ck(3**29 < 2**46, 'positive quadratic three budget')
    ck(5**261 > 2**414, 'negative quadratic five budget')
    for n in (1, 2, 4) if args.quick else (1, 2, 4, 8, 12):
        for epsilon in (0, 1):
            for prefix in ('zeros', 'ones', 'mixed'):
                print(json.dumps(check_window(n, epsilon, prefix)), flush=True)
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
