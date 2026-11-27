import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path
from flint import fmpq_mat, fmpz_mat

sys.set_int_max_str_digits(0)
from .series import binary_series, series, sparse_control
from .ladder import ladder, product_q, solve_pade, v2

ROOT = Path(__file__).resolve().parents[1] / 'assets'

CHECKER = None


def check(condition, label):
    if CHECKER is not None:
        CHECKER.check(label, bool(condition))
    if not condition:
        raise ArithmeticError(label)


def dilation_checks():
    out = []
    for path in sorted(ROOT.glob('dilate_*.json')):
        d = json.loads(path.read_text())
        D, L, J = (d['D'], d['L'], d['J'])
        cs = (
            sparse_control(L + D)
            if d['kind'] == 'sparse_ctl'
            else binary_series(L + D)
            if d['kind'] == 'binary'
            else series(d['kind'], L + D)
        )
        P, Q = (d['P'], d['Q'])
        check(
            P == [sum((Q[j] * cs[n - j] for j in range(n + 1))) for n in range(D + 1)],
            'P convolution',
        )
        check(
            all(
                (
                    sum((Q[j] * cs[n - j] for j in range(D + 1))) == 0
                    for n in range(D + 1, L)
                )
            ),
            'Q contact',
        )
        x = F(2, 3)
        tau = sum((abs(Q[j]) * x**j for j in range(1, D + 1)), F(0))
        check(Q[0] > tau, 'strict cone witness')
        A = sum((P[i] * 2**i * 3 ** (D - i) for i in range(D + 1)))
        B = sum((Q[i] * 2**i * 3 ** (D - i) for i in range(D + 1)))
        check(
            A > 0 and B > 0 and ([str(A), str(B)] == d['evaluated']),
            'evaluated positive pair',
        )
        check(
            (A + 243 * B < 2**L) == (d['kind'] != 'sparse_ctl'),
            'paid bank-one norm, including control',
        )
        cols = d['allowed_columns']
        check(
            cols == [0] + list(range(J + 1, D + 1)), 'declared coefficient coordinates'
        )
        kernel_rows = [d['particular_Q']] + d['homogeneous_Q']
        check(
            all(len(q) == len(cols) for q in kernel_rows), 'complete coefficient rows'
        )
        check(d['particular_Q'][0] == d['h0'] > 0, 'actual constant generator')
        check(all(q[0] == 0 for q in d['homogeneous_Q']), 'homogeneous constants')
        constraints = fmpz_mat([[cs[n - j] for n in range(D + 1, L)] for j in cols])
        kernel = fmpz_mat(kernel_rows)
        check(
            not any(a for row in (kernel * constraints).tolist() for a in row),
            'all radius rows have actual contact',
        )
        check(
            kernel.rank() == len(cols) - constraints.rank(),
            'full rational radius-kernel rank',
        )
        normal = kernel.transpose().hnf()
        nonzero = [row for row in normal.tolist() if any(row)]
        check(
            abs(int(fmpz_mat(nonzero).det())) == 1,
            'full primitive integral radius kernel',
        )
        weights = [2**j * 3 ** (D - j) for j in cols]
        R = fmpq_mat([[a * w for a, w in zip(q, weights)] for q in d['homogeneous_Q']])
        t = fmpq_mat([[a * w for a, w in zip(d['particular_Q'], weights)]])
        gram = R * R.transpose()
        pr = t - t * R.transpose() * gram.inv() * R
        delta1 = sum((abs(a) for a in pr.tolist()[0][1:])) / 3**D
        delta1 = F(int(delta1.numerator), int(delta1.denominator))
        bound1 = F(*map(int, d['delta1_upper']))
        check(delta1 <= bound1, 'l1 affine bound')
        if (d['kind'], D, L, J) == ('binary', 160, 317, 0):
            delta2 = (
                sum(a * a for a in pr.tolist()[0]) - d['h0'] ** 2 * 3 ** (2 * D)
            ) / 3 ** (2 * D)
            check(
                D * delta2 >= d['h0'] ** 2,
                'Euclidean sufficient real gap fails while l1 works',
            )
        stars = []
        for i, row in enumerate(R.tolist()):
            v = row[:]
            for star in stars:
                coeff = sum((a * b for a, b in zip(row, star))) / sum(
                    (a * a for a in star)
                )
                v = [a - coeff * b for a, b in zip(v, star)]
            stars.append(v)
        rad = sum((abs(a) for row in stars for a in row[1:])) / (2 * 3**D)
        rad = F(int(rad.numerator), int(rad.denominator))
        rad_bound = F(*map(int, d['R1_upper']))
        check(rad <= rad_bound, 'l1 covering radius')
        k = d['certified_k_l1']
        if k is not None:
            check(
                k * bound1 + rad_bound < k * d['h0'], 'dilated l1 covering inequality'
            )
            vector = [k * a for a in t.tolist()[0]]
            for row, star in reversed(list(zip(R.tolist(), stars))):
                coefficient = sum(a * b for a, b in zip(vector, star)) / sum(
                    a * a for a in star
                )
                nearest = round(
                    F(int(coefficient.numerator), int(coefficient.denominator))
                )
                vector = [a - nearest * b for a, b in zip(vector, row)]
            check(
                all(
                    a.denominator == 1 and int(a) % w == 0
                    for a, w in zip(vector, weights)
                ),
                'rounded certificate has an integral polynomial lift',
            )
            certified_Q = [0] * (D + 1)
            for j, a, w in zip(cols, vector, weights):
                certified_Q[j] = int(a) // w
            certified_P = [
                sum(certified_Q[j] * cs[n - j] for j in range(n + 1))
                for n in range(D + 1)
            ]
            certified_tau = sum(abs(certified_Q[j]) * x**j for j in range(1, D + 1))
            check(
                certified_Q[0] == k * d['h0'] and certified_tau < certified_Q[0],
                'reconstructed pair at the guaranteed constant is in the cone',
            )
            ca, cb = [
                sum(pol[j] * 2**j * 3 ** (D - j) for j in range(D + 1))
                for pol in (certified_P, certified_Q)
            ]
            check(
                ca > 0
                and cb > 0
                and ((ca + 243 * cb < 2**L) == (d['kind'] != 'sparse_ctl')),
                'guaranteed-constant pair pays the norm exactly where stated',
            )
        out.append(
            dict(
                file=path.name,
                cone=True,
                paid=d['kind'] != 'sparse_ctl',
                certified_h=d['certified_k'] * d['h0'],
            )
        )
    return out


def real_counterexamples():
    phi = {0: 1, 2: 1, 4: 4}
    q = {0: 1, 2: -4}
    product = {
        n: sum((qj * phi.get(n - j, 0) for j, qj in q.items())) for n in range(7)
    }
    check(product[4] == 0 and product[5] == 0, 'small real obstruction contact')
    check(4 * F(2, 3) ** 2 > 1, 'small real obstruction norm')
    data = {0: 1}
    a = 16
    rows = []
    for k in range(1, 3):
        b = 2 * a + 1
        u = (3 ** (a + 1) + 2 ** (a + 1) - 1) // 2 ** (a + 1)
        if u % 2 == 0:
            u += 1
        ca = 2 ** (2 * k - 1)
        data[a] = ca
        data[b] = 2 * ca * u
        N = b - math.isqrt(a)
        D = int(N / math.log2(3))
        while 3 ** (D + 1) <= 2**N:
            D += 1
        while 3**D > 2**N:
            D -= 1
        L = b + 1
        previous = max((n for n in data if n < a))
        check(a + 1 + previous <= D and D < b, 'isolating support positions')
        terms = set(data) | {a + 1 + n for n in data}
        check(
            all(
                (
                    data.get(n, 0) - 2 * u * data.get(n - a - 1, 0) == 0
                    for n in terms
                    if D < n < L
                )
            ),
            'infinite real control prefix contact',
        )
        check(
            2 * u * F(2, 3) ** (a + 1) >= 2,
            'all representatives have mass at least twice h',
        )
        rows.append(dict(a=a, b=b, D=D, L=L, forced_index=a + 1))
        a = b * b
    residues = []
    for k in range(1, 9):
        modulus = 2 ** (3 * k + 1)
        M = 3 * pow(5, -1, modulus) % modulus
        value = M
        for j in range(k):
            check(value % 2 == 1 and (3 * value + 3) % 8 == 0, 'finite reset realizer')
            value = (3 * value + 3) // 8
        check(value % 2 == 1, 'final exact depth')
        residues.append(M)
    return dict(sparse_real_failure=rows, rational_periodic_prefix_realizers=residues)


def ladder_checks():
    n = 10
    m = round(1.618 * n)
    q = product_q('affine', m, n)
    r = F(2, 3) ** 4
    tau = sum((abs(a) for a in q[1:]))
    check(tau > 4 * n * r ** (2 * n), 'proposed uniform q-tail bound is false')
    corrected = (1 + r ** (m - (n + 2) // 2)) ** n - 1
    check(tau <= corrected, 'corrected binomial q-tail bound')
    rows = []
    for N in (4, 8, 12, 16, 20):
        m = round(1.618 * N)
        L = m + N
        cs = ladder('alternating', L + 20)
        q = solve_pade(cs, m, N)
        P = [sum((q[j] * cs[i - j] for j in range(min(i, N) + 1))) for i in range(m)]
        check(
            all(
                (
                    sum((q[j] * cs[i - j] for j in range(N + 1))) == 0
                    for i in range(m, L)
                )
            ),
            'coupled cancellation',
        )
        lead = v2(sum((q[j] * cs[L - j] for j in range(N + 1))))
        stop = 1
        while (
            min(
                (
                    v2(q[j]) + 8 * (L + stop - j) ** 2 + 17 * (L + stop - j)
                    for j in range(N + 1)
                    if q[j]
                )
            )
            <= lead
        ):
            check(
                v2(sum((q[j] * cs[L + stop - j] for j in range(N + 1)))) > lead,
                'later finite error',
            )
            stop += 1
            check(stop < 20, 'tail cutoff found')
        p1, q1 = (sum(P), sum(q))
        K = math.lcm(p1.denominator, q1.denominator)
        A, B = (int(K * p1), int(K * q1))
        g = math.gcd(A, B)
        A //= g
        B //= g
        e = lead + v2(F(K, g))
        check(
            A > 0 and B > 0 and (A + 243 * B > 2**e),
            'fully primitive coupled construction has no norm gain',
        )
        rows.append(
            dict(
                N=N,
                m=m,
                exact_error=e,
                infinite_tail_from=L + stop,
                primitive_margin=e - math.log2(A + 243 * B),
            )
        )
    return dict(affine_tail_bound_counterexample_n=n, coupled=rows)
