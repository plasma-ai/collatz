"""Exact first tests of quadratic-gap P5 carry series and perturbed Padé forms.

Infinite conclusions are stated and proved in L4985. This script checks the
algebra, clearing denominators, valuations, and several explicitly fixed words.
It never searches a range of ordinary Collatz sources.
"""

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


HERE = Path(
    os.environ.get(
        'P5_PRECISION_OUTPUT', Path(__file__).resolve().parents[1] / 'output'
    )
)
HERE.mkdir(parents=True, exist_ok=True)
REPO = next(
    p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()
)
BASE = Q(8, 9)
TAIL = Q(16, 27)


def vp(x, p=2):
    require(x, 'x')
    x = Q(x)

    def vi(n):
        n = abs(n)
        k = 0
        while n % p == 0:
            n //= p
            k += 1
        return k

    return vi(x.numerator) - vi(x.denominator)


def gaussians(n, q):
    row = [Q(1)]
    for m in range(1, n + 1):
        row = (
            [Q(1)] + [row[j] + q ** (m - j) * row[j - 1] for j in range(1, m)] + [Q(1)]
        )
    return row


def evaluate(coeffs, t):
    out = Q(0)
    for c in reversed(coeffs):
        out = out * t + c
    return out


def primitive_pair(p, q):
    den = lcm(p.denominator, q.denominator)
    a, b = int(den * p), int(den * q)
    g = gcd(a, b)
    a, b = a // g, b // g
    if b < 0:
        a, b = -a, -b
    return a, b


def series_mod(coeffs, t, bits):
    mod = 2**bits
    out, power = 0, Q(1)
    for c in coeffs:
        x = c * power
        require(x.denominator % 2, 'x.denominator % 2')
        out = (out + x.numerator * pow(x.denominator, -1, mod)) % mod
        power *= t
    return out


def affine_ramp(a, b, ns):
    q, t = BASE**a, TAIL * BASE ** (2 * a + b)
    rows = []
    prev_pair = None
    for n in ns:
        gb = gaussians(n, q)
        qc = [(-1) ** j * q ** (n * j) * gb[j] for j in range(n + 1)]
        fc = [q ** (k * (k - 1) // 2) for k in range(2 * n + 8)]
        pc = [sum(qc[j] * fc[k - j] for j in range(k + 1)) for k in range(n + 1)]
        for k in range(n + 1, 2 * n + 1):
            require(
                sum(qc[j] * fc[k - j] for j in range(n + 1)) == 0,
                'sum((qc[j] * fc[k - j] for j in range(n + 1))) == 0',
            )
        for k in range(2 * n + 1, 2 * n + 7):
            residual = sum(qc[j] * fc[k - j] for j in range(n + 1))
            formula = (-1) ** n * q ** (k * (k - 1) // 2 + (3 * n * n + n) // 2 - n * k)
            for ell in range(n + 1, 2 * n + 1):
                formula *= 1 - q ** (k - ell)
            require(residual == formula, 'residual == formula')
        pp, qq = evaluate(pc, t), evaluate(qc, t)
        den_power = 2 * a * n * n + (4 * a + 2 * b + 3) * n
        den = 3**den_power
        require(
            (den * pp).denominator == (den * qq).denominator == 1,
            '(den * pp).denominator == (den * qq).denominator == 1',
        )
        require(qq > 0, 'qq > 0')
        expected = 3 * a * n * (3 * n + 1) // 2 + (6 * a + 3 * b + 4) * (2 * n + 1)
        truncation = sum(fc[k] * t**k for k in range(len(fc)))
        residual = qq * truncation - pp
        require(vp(residual) == expected, 'vp(residual) == expected')
        require((residual > 0) == (n % 2 == 0), '(residual > 0) == (n % 2 == 0)')
        aa, bb = primitive_pair(pp, qq)
        margin = vp(bb * truncation - aa) - max(abs(aa).bit_length(), bb.bit_length())
        if prev_pair:
            require(
                aa * prev_pair[1] != bb * prev_pair[0],
                'aa * prev_pair[1] != bb * prev_pair[0]',
            )
        prev_pair = aa, bb
        rows.append(
            dict(
                n=n,
                clearing_power_of_3=den_power,
                exact_residual_v2=expected,
                primitive_height_bits=max(abs(aa).bit_length(), bb.bit_length()),
                primitive_margin_bits=margin,
                real_error_sign=(-1) ** n,
            )
        )
    return dict(a=a, b=b, q=str(q), t=str(t), rows=rows)


def solve(matrix, rhs):
    m = [list(row) + [v] for row, v in zip(matrix, rhs)]
    n = len(m)
    for j in range(n):
        pivot = next((i for i in range(j, n) if m[i][j]), None)
        if pivot is None:
            return None
        m[j], m[pivot] = m[pivot], m[j]
        div = m[j][j]
        m[j] = [v / div for v in m[j]]
        for i in range(n):
            if i != j and m[i][j]:
                fac = m[i][j]
                m[i] = [u - fac * v for u, v in zip(m[i], m[j])]
    return [row[-1] for row in m]


def perturbations():
    t = TAIL * BASE**2
    variants = {
        'unperturbed': lambda j: 0,
        'thue_morse': lambda j: j.bit_count() % 2,
        'square_indicator': lambda j: int(int(j**0.5) ** 2 == j),
    }
    all_rows = []
    for name, eps in variants.items():
        ee = [eps(j) for j in range(1, 100)]
        cumulative = [0]
        for e in ee:
            cumulative.append(cumulative[-1] + e)
        fc = [
            BASE ** (k * (k - 1) // 2 + cumulative[k + 1] - cumulative[1])
            for k in range(90)
        ]
        bits = 4096
        require(vp(fc[-1] * t**89) > bits, 'vp(fc[-1] * t ** 89) > bits')
        fullmod = series_mod(fc, t, bits)
        for n in range(1, 10):
            sol = solve(
                [[fc[k - j] for j in range(1, n + 1)] for k in range(n + 1, 2 * n + 1)],
                [-fc[k] for k in range(n + 1, 2 * n + 1)],
            )
            if sol is None:
                all_rows.append(dict(word=name, n=n, singular=True))
                continue
            qc = [Q(1)] + sol
            pc = [sum(qc[j] * fc[k - j] for j in range(k + 1)) for k in range(n + 1)]
            for k in range(n + 1, 2 * n + 1):
                require(
                    sum(qc[j] * fc[k - j] for j in range(n + 1)) == 0,
                    'sum((qc[j] * fc[k - j] for j in range(n + 1))) == 0',
                )
            aa, bb = primitive_pair(evaluate(pc, t), evaluate(qc, t))
            require(bb, 'bb')
            err = (bb * fullmod - aa) % 2**bits
            require(err, 'err')
            val = vp(err)
            height = max(abs(aa).bit_length(), bb.bit_length())
            all_rows.append(
                dict(
                    word=name,
                    n=n,
                    exact_error_v2=val,
                    primitive_height_bits=height,
                    margin_bits=val - height,
                    denominator_using_unperturbed_clear_P=(
                        3 ** (2 * n * n + 7 * n) * evaluate(pc, t)
                    ).denominator,
                    denominator_using_unperturbed_clear_Q=(
                        3 ** (2 * n * n + 7 * n) * evaluate(qc, t)
                    ).denominator,
                )
            )
    return all_rows


def rectangular_repair():
    """Refit the numerator/denominator degrees after the diagonal height loss."""
    t = TAIL * BASE**2
    ee = [j.bit_count() % 2 for j in range(1, 100)]
    cumulative = [0]
    for e in ee:
        cumulative.append(cumulative[-1] + e)
    fc = [
        BASE ** (k * (k - 1) // 2 + cumulative[k + 1] - cumulative[1])
        for k in range(90)
    ]
    bits = 4096
    fullmod = series_mod(fc, t, bits)
    rows = []
    for n in (3, 6, 9):
        candidates = []
        for degree in range(n, 3 * n + 1):
            sol = solve(
                [
                    [fc[k - j] for j in range(1, n + 1)]
                    for k in range(degree + 1, degree + n + 1)
                ],
                [-fc[k] for k in range(degree + 1, degree + n + 1)],
            )
            if sol is None:
                continue
            qc = [Q(1)] + sol
            pc = [
                sum(qc[j] * fc[k - j] for j in range(min(k, n) + 1))
                for k in range(degree + 1)
            ]
            for k in range(degree + 1, degree + n + 1):
                require(
                    sum(qc[j] * fc[k - j] for j in range(n + 1)) == 0,
                    'sum((qc[j] * fc[k - j] for j in range(n + 1))) == 0',
                )
            aa, bb = primitive_pair(evaluate(pc, t), evaluate(qc, t))
            if not bb:
                continue
            err = (bb * fullmod - aa) % 2**bits
            require(err, 'err')
            val = vp(err)
            height = max(abs(aa).bit_length(), bb.bit_length())
            candidates.append(
                dict(
                    numerator_degree=degree,
                    denominator_degree=n,
                    exact_error_v2=val,
                    primitive_height_bits=height,
                    margin_bits=val - height,
                )
            )
        rows.append(
            dict(
                denominator_degree=n,
                tested=len(candidates),
                best=max(candidates, key=lambda r: r['margin_bits']),
                diagonal=next(r for r in candidates if r['numerator_degree'] == n),
            )
        )
    return rows


def carry_dictionary():
    # Direct block carry and q-series must agree at every requested 2-adic cut.
    rows = []
    for a, b in ((1, 0), (2, 1), (1, -1)):
        q, t = BASE**a, TAIL * BASE ** (2 * a + b)
        gaps = [a * j + b for j in range(1, 25)]
        word = tuple(d for gap in gaps for d in (2,) * gap + (3,))
        J = K = A = 0
        for d in word:
            A = 3**d * A + (2**J if d == 3 else 0)
            J += d + 1
            K += d
        direct = Q(A, 3**K)
        series = (
            BASE ** (a + b)
            / 27
            * sum(q ** (k * (k - 1) // 2) * t**k for k in range(24))
        )
        require(direct == series, 'direct == series')
        bits = min(J, 4096)
        r = (direct.numerator * pow(direct.denominator, -1, 2**bits)) % 2**bits
        rows.append(
            dict(
                a=a,
                b=b,
                blocks=len(word),
                cost=J,
                odd=K,
                compared_binary_digits=bits,
                residue_mod_65536=r % 65536,
            )
        )
    return rows


def main():
    require(3**4 < 2**9 < 5**4, '3 ** 4 < 2 ** 9 < 5 ** 4')
    n = 64
    v = 3 * n * (3 * n + 1) // 2 + 10 * (2 * n + 1)
    d = 2 * n * n + 7 * n
    require(2**v < 5**d, '2 ** v < 5 ** d')
    out = dict(
        dictionary=carry_dictionary(),
        ramps=[
            affine_ramp(1, 0, list(range(1, 17)) + [24, 32]),
            affine_ramp(2, 1, [1, 2, 4, 8]),
            affine_ramp(1, -1, [1, 2, 4, 8]),
        ],
        perturbed=perturbations(),
        rectangular=rectangular_repair(),
        controls=dict(
            ternary_numerator=3**4,
            threshold=2**9,
            quinary_numerator=5**4,
            quinary_unreduced_height_failure_n=n,
            quinary_error_v2=v,
            quinary_clearing_power_of_5=d,
        ),
    )
    (HERE / 'pade_forms.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
    raise SystemExit(CHECKER.finish())
