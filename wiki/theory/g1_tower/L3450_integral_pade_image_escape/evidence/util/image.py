import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path
from flint import fmpq_mat, fmpz_mat

sys.set_int_max_str_digits(0)
import time
from .series import binary_series, series, sparse_control

OUTPUT = Path(__file__).resolve().parents[1] / 'output'

CHECKER = None


def check(condition, label):
    if CHECKER is not None:
        CHECKER.check(label, bool(condition))
    if not condition:
        raise ArithmeticError(label)


def dot(u, v, c):
    return u[0] * v[0] + c * c * u[1] * v[1]


def gauss(rows, c):
    b = [list(r) for r in rows]
    u = [[1, 0], [0, 1]]
    while True:
        if dot(b[1], b[1], c) < dot(b[0], b[0], c):
            b.reverse()
            u.reverse()
        z = round(F(dot(b[1], b[0], c), dot(b[0], b[0], c)))
        if not z:
            return (b, u)
        b[1] = [a - z * d for a, d in zip(b[1], b[0])]
        u[1] = [a - z * d for a, d in zip(u[1], u[0])]


def burst_series(n, irregular=False):
    cs = [0] * (n + 1)
    cs[0] = 1
    e = j = 0
    block = 0
    while e <= n:
        count = 7 * block + (block.bit_count() % 2 if irregular else 0)
        for _ in range(count):
            e += 2
            j += 1
            if e > n:
                return cs
            cs[e] = 2**j
        block += 1
        e += 15 * block + 3
        j += 1
        if e <= n:
            cs[e] = 2**j
    return cs


def coefficients(kind, n):
    return (
        sparse_control(n)
        if kind == 'sparse_ctl'
        else binary_series(n)
        if kind == 'binary'
        else burst_series(n, kind == 'burst_irreg')
        if kind in ('burst', 'burst_irreg')
        else series(kind, n)
    )


def run(kind, D, L, J=0, c=None):
    start = time.monotonic()
    c = (27 if kind in ('burst', 'burst_irreg') else 243) if c is None else c
    cs = coefficients(kind, 4 * L + 100)
    cols = [0] + list(range(J + 1, D + 1))
    mat = fmpz_mat([[cs[n - j] for n in range(D + 1, L)] for j in cols])
    hh, tt = mat.hnf(transform=True)
    ids = [
        i for i in range(hh.nrows()) if not any((hh[i, j] for j in range(hh.ncols())))
    ]
    qs = [[int(tt[i, j]) for j in range(len(cols))] for i in ids]
    weights = [2**j * 3 ** (D - j) for j in range(D + 1)]
    pe = [sum((cs[n - j] * weights[n] for n in range(j, D + 1))) for j in cols]
    vals = fmpz_mat(
        [
            [
                sum((q[j] * pe[j] for j in range(len(cols)))),
                sum((q[j] * weights[cols[j]] for j in range(len(cols)))),
            ]
            for q in qs
        ]
    )
    hh, tt = vals.hnf(transform=True)
    ids = [i for i in range(hh.nrows()) if any((hh[i, j] for j in range(2)))]
    if len(ids) < 2:
        return dict(kind=kind, D=D, L=L, J=J, rank=len(ids))
    qb = [
        [
            sum((int(tt[i, k]) * qs[k][j] for k in range(len(qs))))
            for j in range(len(cols))
        ]
        for i in ids
    ]
    hnf = [[int(hh[i, j]) for j in range(2)] for i in ids]
    b, u = gauss(hnf, c)
    qb = [
        [sum((u[i][k] * qb[k][j] for k in range(2))) for j in range(len(cols))]
        for i in range(2)
    ]
    det = b[0][0] * b[1][1] - b[0][1] * b[1][0]
    centre = [sum((abs(row[j]) for row in b)) for j in range(2)]
    ab = [
        round(F(centre[0] * b[1][1] - centre[1] * b[1][0], det)),
        round(F(b[0][0] * centre[1] - b[0][1] * centre[0], det)),
    ]
    value = [sum((ab[i] * b[i][j] for i in range(2))) for j in range(2)]
    check(all(value), 'all(value)')
    check(all((v > 0 for v in value)), 'all((v > 0 for v in value))')
    check(
        all((2 * v <= 3 * w for v, w in zip(value, centre))),
        'all((2 * v <= 3 * w for v, w in zip(value, centre)))',
    )
    q = [sum((ab[i] * qb[i][j] for i in range(2))) for j in range(len(cols))]
    Q = [0] * (D + 1)
    for j, v in zip(cols, q):
        Q[j] = v
    P = [sum((Q[j] * cs[n - j] for j in range(n + 1))) for n in range(D + 1)]
    check(
        all(
            (
                sum((Q[j] * cs[n - j] for j in range(D + 1))) == 0
                for n in range(D + 1, L)
            )
        ),
        'all((sum((Q[j] * cs[n - j] for j in range(D + 1))) == 0 for n in range(D + 1, L)))',
    )
    check(
        [sum((z * w for z, w in zip(p, weights))) for p in (P, Q)] == value,
        '[sum((z * w for z, w in zip(p, weights))) for p in (P, Q)] == value',
    )
    content = math.gcd(*P, *Q)
    pairgcd = math.gcd(*value)
    maxbits = max((abs(a).bit_length() for a in P + Q))
    e = L
    floor = min(
        (
            n
            + j
            + (abs(q) & -abs(q)).bit_length()
            - 1
            + (cs[n] & -cs[n]).bit_length()
            - 1
            for j, q in enumerate(Q)
            if q
            for n in range(L - j, len(cs))
            if cs[n]
        )
    )
    precision = max(floor, L) + 80
    modulus = 2**precision
    check(precision <= len(cs), 'precision <= len(cs)')
    fm = (
        sum(
            (
                a * pow(2, n, modulus) * pow(3, -n, modulus)
                for n, a in enumerate(cs[:precision])
                if a
            )
        )
        % modulus
    )
    error = (value[0] - value[1] * fm) % modulus
    exact_e = None if not error else (error & -error).bit_length() - 1
    check(
        exact_e is None or exact_e >= floor >= L,
        'exact_e is None or exact_e >= floor >= L',
    )
    image_errors = [(a - bb * fm) % modulus for a, bb in b]
    image_precision = min(((z & -z).bit_length() - 1 for z in image_errors if z))
    check(image_precision >= L, 'image_precision >= L')
    escape_index = next((i for i in range(2) if b[i][0] % 3), None)
    escaped = {}
    if escape_index is not None:
        sign = 1 if b[escape_index][0] % 3 == 1 else -1
        Evalue = [sign * z for z in b[escape_index]]
        EQ = [0] * (D + 1)
        for j, v in zip(cols, qb[escape_index]):
            EQ[j] = sign * v
        EP = [sum((EQ[j] * cs[n - j] for j in range(n + 1))) for n in range(D + 1)]
        check(Evalue[0] % 3 == 1, 'Evalue[0] % 3 == 1')
        check(
            [sum((z * w for z, w in zip(p, weights))) for p in (EP, EQ)] == Evalue,
            '[sum((z * w for z, w in zip(p, weights))) for p in (EP, EQ)] == Evalue',
        )
        escaped = dict(
            escape_index=escape_index,
            escape_value=[str(a) for a in Evalue],
            escape_margin=L - math.log2(abs(Evalue[0]) + c * abs(Evalue[1])),
            escape_uniform_margin=image_precision
            - math.log2(abs(Evalue[0]) + c * abs(Evalue[1])),
            escape_Q=EQ,
            escape_P=EP,
        )
    if kind == 'sparse_ctl':
        check((fm + c) % modulus == 0, '(fm + c) % modulus == 0')
        check(value[0] + c * value[1] >= 2**L, 'value[0] + c * value[1] >= 2 ** L')
    firstnorm = dot(b[0], b[0], c)
    secondnorm = dot(b[1], b[1], c)
    out = dict(
        kind=kind,
        D=D,
        L=L,
        J=J,
        bank_multiplier=c,
        rank=2,
        kernel_rank=len(qs),
        determinant_log=math.log2(abs(det)),
        determinant_2part=(abs(det) & -abs(det)).bit_length() - 1,
        determinant_oddpart=str(abs(det) // (abs(det) & -abs(det))),
        image_hnf=[[str(a) for a in row] for row in hnf],
        minimum_log=math.log2(firstnorm) / 2,
        second_basis_log=math.log2(secondnorm) / 2,
        sign0=b[0][0] * b[0][1] > 0,
        sign1=b[1][0] * b[1][1] > 0,
        margin=L - math.log2(value[0] + c * value[1]),
        exact_e=exact_e,
        exact_margin=None
        if exact_e is None
        else exact_e - math.log2(value[0] + c * value[1]),
        image_precision=image_precision,
        certificate_margin=L - math.log2(F(3, 2) * (centre[0] + c * centre[1])),
        preimage_coefficient_bits=maxbits,
        coefficient_content=str(content),
        evaluation_content=str(pairgcd),
        seconds=time.monotonic() - start,
    )
    out.update(
        {
            k: v
            for k, v in escaped.items()
            if k not in ('escape_Q', 'escape_P', 'escape_value')
        }
    )
    (OUTPUT / f'projected_{kind}_{D}_{L}_{J}.json').write_text(
        json.dumps(
            dict(
                **out,
                Q=Q,
                P=P,
                positive_evaluation=[str(a) for a in value],
                image_basis=[[str(a) for a in row] for row in b],
                image_basis_Q=qb,
                allowed_columns=cols,
                positive_combination=ab,
                gauss_transform=u,
                escape_witness=escaped,
            )
        )
    )
    return out
