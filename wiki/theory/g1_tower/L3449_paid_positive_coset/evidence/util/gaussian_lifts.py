import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path
from flint import fmpq_mat, fmpz_mat

sys.set_int_max_str_digits(0)
import importlib.util

SOURCE = (
    Path(__file__).resolve().parents[3]
    / 'L3442_gaussian_pencil_height/evidence/main.py'
)
spec = importlib.util.spec_from_file_location('gaussian_source', SOURCE)
pc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pc)
OUTPUT = Path(__file__).resolve().parents[1] / 'output'

CHECKER = None


def check(condition, label):
    if CHECKER is not None:
        CHECKER.check(label, bool(condition))
    if not condition:
        raise ArithmeticError(label)


def lg(value):
    value = abs(F(value))
    return (
        -math.inf
        if not value
        else math.log2(value.numerator) - math.log2(value.denominator)
    )


def run(n):
    m = 2 * n
    basis = [pc.basis(n, m, t) for t in range(3)]
    lifts = [pc.combine(basis[i], basis[j]) for i, j in ((0, 1), (0, 2), (1, 2))]
    raw = [pc.evaluate(*v, m) for v in lifts]
    pairs = [pc.primitive(v) for v in raw]
    scales = [F(v[1], r[1]) for v, r in zip(pairs, raw)]
    matrix = fmpz_mat([[a, 243 * b] for a, b in pairs])
    hh, tt = matrix.hnf(transform=True)
    ids = [i for i in range(3) if hh[i, 0] or hh[i, 1]]
    small, reduction = fmpz_mat([[hh[i, j] for j in range(2)] for i in ids]).lll(
        transform=True
    )
    lift_transform = reduction * fmpz_mat([[tt[i, j] for j in range(3)] for i in ids])
    check(lift_transform * matrix == small, 'lift_transform * matrix == small')
    u = [int(small[0, j]) for j in range(2)]
    v = [int(small[1, j]) for j in range(2)]
    check(
        sum((a * a for a in u)) <= sum((a * a for a in v)),
        'sum((a * a for a in u)) <= sum((a * a for a in v))',
    )
    check(
        2 * abs(sum((a * b for a, b in zip(u, v)))) <= sum((a * a for a in u)),
        '2 * abs(sum((a * b for a, b in zip(u, v)))) <= sum((a * a for a in u))',
    )
    E = 112 * n * n - 4 * n - 9
    fmod = pc.bank_mod(E + 64)
    freal_lower = sum(
        (
            pc.Z**k * pc.H ** (k * (k - 1)) * (1 + pc.C * pc.H**k)
            for k in range(2 * n + 2)
        ),
        F(0),
    )
    output = []
    witnesses = []
    for i in range(2):
        a, bw = (int(small[i, 0]), int(small[i, 1]))
        check(bw % 243 == 0, 'bw % 243 == 0')
        b = bw // 243
        co = [int(lift_transform[i, j]) for j in range(3)]
        q0 = [
            sum((co[j] * scales[j] * lifts[j][0][k] for j in range(3)), F(0))
            for k in range(n + 1)
        ]
        q1 = [
            sum((co[j] * scales[j] * lifts[j][1][k] for j in range(3)), F(0))
            for k in range(n + 1)
        ]
        check(sum(q0) == sum(q1) == b, 'sum(q0) == sum(q1) == b')
        check(pc.evaluate(q0, q1, m) == (a, b), 'pc.evaluate(q0, q1, m) == (a, b)')
        ell = m + 2 * n - 1
        check(
            all((pc.coefficient(q0, q1, k) == 0 for k in range(m, ell))),
            'all((pc.coefficient(q0, q1, k) == 0 for k in range(m, ell)))',
        )
        tail_bound = 2 * sum(
            (
                abs(q0[j]) * pc.Z ** (ell - j) * pc.H ** ((ell - j) * (ell - j - 1))
                + pc.C
                * abs(q1[j])
                * (pc.Z * pc.H) ** (ell - j)
                * pc.H ** ((ell - j) * (ell - j - 1))
                for j in range(n + 1)
            ),
            F(0),
        )
        check(
            pc.Z * pc.H ** (2 * (ell - n)) < F(1, 2),
            'pc.Z * pc.H ** (2 * (ell - n)) < F(1, 2)',
        )
        error = (a - b * fmod) % 2 ** (E + 64)
        actual_e = pc.valuation(error, 2) if error else E + 64
        check(actual_e >= E, 'Gaussian lifted row retains the stated precision floor')
        check(
            2**actual_e > abs(a) + 243 * abs(b),
            'Gaussian finite row pays its value norm',
        )
        check(
            tail_bound >= abs(b) * (243 + freal_lower),
            'the tested absolute-tail certificate fails',
        )
        if n == 3 and i == 0:
            check(
                [(v > 0) - (v < 0) for v in co] == [1, -1, 1]
                and [abs(v).bit_length() for v in co] == [2084, 2178, 2316],
                'specified first Gaussian lift has mixed signs and full coefficient costs',
            )
        output.append(
            dict(
                row=i,
                sign=1 if a * b > 0 else -1 if a * b < 0 else 0,
                root=float(-F(a, 243 * b)) if b else None,
                margin=actual_e - lg(abs(a) + 243 * abs(b)),
                real_certificate=tail_bound < abs(b) * (243 + freal_lower),
                log2_kappa=lg(tail_bound) - lg(abs(b) * (243 + freal_lower)),
                lift_signs=[(v > 0) - (v < 0) for v in co],
                lift_bits=[abs(v).bit_length() for v in co],
            )
        )
        witnesses.append(
            dict(
                a=str(a),
                b=str(b),
                lift=[str(v) for v in co],
                tail_bound=[str(tail_bound.numerator), str(tail_bound.denominator)],
            )
        )
    target = OUTPUT / f'gaussian_lift_{n}.json'
    target.write_text(
        json.dumps(
            dict(N=n, generators=[[str(a), str(b)] for a, b in pairs], rows=witnesses)
        )
    )
    return dict(N=n, rows=output)
