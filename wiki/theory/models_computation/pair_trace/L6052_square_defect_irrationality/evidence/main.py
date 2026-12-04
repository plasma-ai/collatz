"""Check square-defect source guards and exact Pade valuation and height.

From the repository root:
cd wiki/theory/models_computation/pair_trace/L6052_square_defect_irrationality
uv run --no-sync python -O evidence/main.py
Full and quick modes run the same deterministic finite checks.
Normally under one minute and below 1 GiB. No cached output is read.
Infinite statements rely on the owning proof, not this finite domain.
"""

from __future__ import annotations

import json
import math
from fractions import Fraction as F

from tools import Checker, evidence_parser


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def affine(word, a=3, b=1):
    p, c, two = 1, 0, 1
    for bit in word:
        if bit == '1':
            p, c = a * p, a * c + b * two
        two *= 2
    return p, c, two


def quadratic_defect_checks():
    blocks = ['B' if math.isqrt(i) ** 2 == i and i > 0 else 'A' for i in range(3000)]
    word = ''.join('110' if c == 'A' else '1110' for c in blocks)
    markers = [i for i in range(len(word) - 2) if word[i : i + 3] == '111']
    require(
        markers[:40] == [3 * j * j + j - 1 for j in range(1, 41)],
        'quadratic defect marker formula',
    )
    prefix = [0]
    for bit in word:
        prefix.append(prefix[-1] + (bit == '1'))
    best = (-math.inf, None)
    for t in range(2000):
        j = next(j for j in range(1, 60) if 3 * j * j + j - 1 >= t)
        for ell in range(1, 513):
            m = ell
            while t + m < len(word) and word[t + m] == word[t + m - ell]:
                m += 1
            k = m - ell
            require(
                k <= 3 * (j + 1) ** 2 + (j + 1) + 1 - t, 'two-marker repetition bound'
            )
            o = prefix[t + ell] - prefix[t]
            margin = m - (o + prefix[t]) * math.log2(3) + t
            require(
                40 * (m + t - 260) < 63 * (o + prefix[t]),
                'exact margin bound using log2(3)>63/40',
            )
            if margin > best[0]:
                best = (margin, dict(t=t, ell=ell, m=m))
    theta_rows = []
    partial = F(0)
    for j in range(1, 13):
        partial += F(2 ** (3 * j * j + j - 1), 3 ** (2 * j * j + j + 2))
        u = ''.join('110' if c == 'A' else '1110' for c in blocks[: j * j + 1])
        p, c, two = affine(u)
        a = partial * p
        require(
            a.denominator == 1, 'partial theta numerator has full ternary conductor'
        )
        a = int(a)
        require(
            p == 3 ** (2 * j * j + j + 2) and two == 2 ** (3 * j * j + j + 3),
            'partial theta word counts',
        )
        require(c == 5 * p - 5 * two - 36 * a, 'partial theta affine carry identity')
        q = a * pow(p, -1, two) % two
        x = (36 * q - 5) % two
        require(x == -c * pow(p, -1, two) % two, 'same binary realizer, no reseeding')
        next_p, next_c, next_two = affine(u + '11')
        require(
            (36 * q - 5) % next_two == -next_c * pow(next_p, -1, next_two) % next_two,
            'the q-coordinate guard also keeps the next dense entrance',
        )
        theta_rows.append(
            dict(
                j=j,
                length=two.bit_length() - 1,
                odds=2 * j * j + j + 2,
                partial=str(partial) if j <= 3 else 'exact identity checked',
            )
        )
    return dict(finite_max_margin=best[0], at=best[1], partial_theta=theta_rows)


def val2(x):
    if not x:
        return None
    x = F(x)
    a, b = abs(x.numerator), x.denominator
    return (a & -a).bit_length() - (b & -b).bit_length()


def evaluate(coefficients, z):
    result = F(0)
    for c in reversed(coefficients):
        result = result * z + c
    return result


def theta_test():
    r, z = F(8, 9), F(2, 3)
    rows = []
    for n in range(1, 13):
        # B(t)=prod_{i=n+1}^{2n}(1-r^(2i)t), b_j=[t^j]B/r^(j^2).
        polynomial = [F(1)]
        for i in range(n + 1, 2 * n + 1):
            next_coeff = [F(0)] * (len(polynomial) + 1)
            for j, c in enumerate(polynomial):
                next_coeff[j] += c
                next_coeff[j + 1] -= c * r ** (2 * i)
            polynomial = next_coeff
        b = [c / r ** (j * j) for j, c in enumerate(polynomial)]
        a = [r ** (k * k) for k in range(2 * n + 5)]
        p = [
            sum((b[j] * a[k - j] for j in range(min(k, n) + 1)), F(0))
            for k in range(n + 1)
        ]
        for k in range(n + 1, 2 * n + 4):
            coefficient = sum((b[j] * a[k - j] for j in range(n + 1)), F(0))
            expected = r ** (k * k)
            for i in range(n + 1, 2 * n + 1):
                expected *= 1 - r ** (2 * i - 2 * k)
            require(coefficient == expected, 'exact product remainder coefficient')
            if k <= 2 * n:
                require(coefficient == 0, 'Padé order')
        pv, qv = evaluate(p, z), evaluate(b, z)
        require(val2(qv) == 0, 'evaluated denominator is a 2-adic unit')
        exponent = 4 * n * n + 3 * n
        denominator = 3**exponent
        u, v = pv * denominator, qv * denominator
        require(
            u.denominator == v.denominator == 1, 'whole rational denominator clearing'
        )
        u, v = int(u), int(v)
        bound = 5**n * 3 ** (4 * n * n + 2 * n)
        require(
            abs(u) <= 3 * bound and abs(v) <= bound, 'archimedean integer-form height'
        )
        finite_value = sum((a[k] * z**k for k in range(len(a))), F(0))
        residual = v * finite_value - u
        expected_valuation = 9 * n * n + 11 * n + 4
        require(
            val2(residual) == expected_valuation,
            'exact evaluated nonzero error valuation',
        )
        next_term_valuation = 3 * len(a) ** 2 + len(a)
        require(
            next_term_valuation > expected_valuation,
            'omitted infinite terms cannot affect the certified valuation',
        )
        rows.append(
            dict(
                n=n,
                valuation=expected_valuation,
                height_bits=max(abs(u).bit_length(), abs(v).bit_length()),
                cleared_denominator_exponent=exponent,
            )
        )
    require(3**4 < 2**9, 'positive quadratic valuation-height margin')
    require(3**40 > 2**63, 'rational lower bound used in the finite margin check')
    return rows


def periodic_control():
    r, z = F(8, 9), F(2, 3)
    q = [F(1), -r * r]
    for k in range(1, 16):
        coefficient = sum((q[j] * r ** (2 * (k - j)) for j in range(2)), F(0))
        require(coefficient == 0, 'geometric control has exact zero formal remainder')
    require(
        evaluate(q, z) / (1 - r * r * z) - 1 == 0,
        'periodic evaluated remainder is zero and is not called irrational',
    )
    return True


def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    source = quadratic_defect_checks()
    approx = theta_test()
    checker.check('twelve full source guards', len(source['partial_theta']) == 12)
    checker.check(
        'twelve exact nonzero Padé forms',
        len(approx) == 12 and approx[-1]['valuation'] == 1432,
    )
    checker.check('rational periodic control', periodic_control())
    print(json.dumps(dict(source=source, approximants=approx), indent=2))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
