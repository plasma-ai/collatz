"""Exact height/content first tests for the rectangular Padé repair."""

import os
from tools import Checker

CHECKER = Checker(quiet=True)


def require(condition, name):
    if not CHECKER.check(name, bool(condition)):
        raise RuntimeError(name)


from fractions import Fraction as Q
from math import gcd, lcm
from pathlib import Path
import json
import time

from pade_forms import BASE, TAIL, solve, evaluate, primitive_pair, vp

HERE = Path(
    os.environ.get(
        'P5_PRECISION_OUTPUT', Path(__file__).resolve().parents[1] / 'output'
    )
)
HERE.mkdir(parents=True, exist_ok=True)
REPO = next(
    p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()
)


def fit(m, n, eps):
    start = time.monotonic()
    tail = m + n + 12
    ee = [0]
    for j in range(1, tail + 2):
        ee.append(ee[-1] + eps(j))
    delta = [ee[k + 1] - ee[1] for k in range(tail + 1)]
    exponents = [k * (k - 1) // 2 + delta[k] for k in range(tail + 1)]
    # Diagonal rescaling removes the enormous m^2 factors before elimination.
    scales = [BASE ** (m * j - j * (j + 1) // 2) for j in range(1, n + 1)]
    matrix = [
        [
            BASE ** (exponents[k - j] - exponents[k] + m * j - j * (j + 1) // 2)
            for j in range(1, n + 1)
        ]
        for k in range(m + 1, m + n + 1)
    ]
    sol = solve(matrix, [-Q(1)] * n)
    if sol is None:
        return dict(m=m, n=n, singular=True)
    qc = [Q(1)] + [x * s for x, s in zip(sol, scales)]
    for k in range(m + 1, m + n + 1):
        require(
            1
            + sum(
                qc[j] * BASE ** (exponents[k - j] - exponents[k])
                for j in range(1, n + 1)
            )
            == 0,
            '1 + sum((qc[j] * BASE ** (exponents[k - j] - exponents[k]) for j in range(1, n + 1))) == 0',
        )
    t = TAIL * BASE**2
    prefixes = []
    partial = Q(0)
    for k in range(m + 1):
        partial += BASE ** exponents[k] * t**k
        prefixes.append(partial)
    pp = sum(qc[j] * t**j * prefixes[m - j] for j in range(n + 1))
    qq = evaluate(qc, t)
    aa, bb = primitive_pair(pp, qq)
    require(bb, 'bb')
    height = max(abs(aa).bit_length(), bb.bit_length())

    def v2(x):
        require(x, 'x')
        x = Q(x)
        return (abs(x.numerator) & -abs(x.numerator)).bit_length() - (
            x.denominator & -x.denominator
        ).bit_length()

    qvals = [v2(x) if x else None for x in qc]

    def term_bound(k):
        return min(
            v + 3 * exponents[k - j] + 10 * k
            for j, v in enumerate(qvals)
            if v is not None
        )

    residual = Q(0)
    for k in range(m + n + 1, tail):
        coeff = sum(qc[j] * BASE ** exponents[k - j] for j in range(n + 1))
        residual += coeff * t**k
        if residual and term_bound(k + 1) > v2(residual):
            break
    else:
        raise AssertionError('The finite coefficient check did not dominate the tail')
    # Each individual term bound strictly increases thereafter, since the
    # exponent increments are k+eps(k+2)>=k. No uncomputed cancellation can
    # change this nonzero valuation.
    error_v = v2(residual) + v2(Q(bb) / qq)
    den = lcm(pp.denominator, qq.denominator)
    content = gcd(int(den * pp), int(den * qq))
    return dict(
        m=m,
        n=n,
        exact_error_v2=error_v,
        height_bits=height,
        margin_bits=error_v - height,
        raw_denominator_bits=den.bit_length(),
        content_bits=content.bit_length(),
        coefficient_denominator_bits=lcm(*(v.denominator for v in sol)).bit_length(),
        last_remainder_coefficient=k,
        tail_lower_bound=term_bound(k + 1),
        seconds=round(time.monotonic() - start, 3),
    )


def main():
    variants = {
        'thue_morse': lambda j: j.bit_count() % 2,
        'square_indicator': lambda j: int(__import__('math').isqrt(j) ** 2 == j),
    }
    rows = []
    for name, m, n in [
        ('thue_morse', 36, 12),
        ('thue_morse', 48, 16),
        ('thue_morse', 72, 24),
        ('square_indicator', 36, 12),
        ('thue_morse', 18 * 12, 12),
        ('thue_morse', 18 * 16, 16),
        ('thue_morse', 18 * 24, 24),
    ]:
        row = dict(word=name, **fit(m, n, variants[name]))
        rows.append(row)
        print(json.dumps(row), flush=True)
        (HERE / 'rectangles.json').write_text(json.dumps(rows, indent=2) + '\n')


if __name__ == '__main__':
    main()
    raise SystemExit(CHECKER.finish())
