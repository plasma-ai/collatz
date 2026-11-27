"""Exact adjacent-window connection; distinguishes transport from new forms."""

from __future__ import annotations

import json
import math
import time
from pathlib import Path

from flint import fmpq, fmpq_mat, fmpq_poly, fmpz_mat

from .core import vp
from .exact import require
from .field_descent import ONE, ZERO, inv, monomial, mul, power, project
from .weighted_source import PI, E, field_data


def identity():
    return [[ONE if i == j else ZERO for j in range(3)] for i in range(3)]


def mm(A, B):
    return [
        [sum((mul(A[i][k], B[k][j]) for k in range(3)), ZERO) for j in range(3)]
        for i in range(3)
    ]


def inverse(A):
    B = [row[:] for row in A]
    C = identity()
    for i in range(3):
        pivot = next(k for k in range(i, 3) if B[k][i])
        B[i], B[pivot] = (B[pivot], B[i])
        C[i], C[pivot] = (C[pivot], C[i])
        q = inv(B[i][i])
        B[i] = [mul(q, x) for x in B[i]]
        C[i] = [mul(q, x) for x in C[i]]
        for k in range(3):
            if k == i:
                continue
            factor = B[k][i]
            B[k] = [x - mul(factor, y) for x, y in zip(B[k], B[i])]
            C[k] = [x - mul(factor, y) for x, y in zip(C[k], C[i])]
    require(
        B == identity() and mm(A, C) == identity(),
        'Exact obligation: B == identity() and mm(A, C) == identity()',
    )
    return C


def determinant(A):
    return sum(
        (
            mul(
                A[0][i],
                mul(A[1][(i + 1) % 3], A[2][(i + 2) % 3])
                - mul(A[1][(i + 2) % 3], A[2][(i + 1) % 3]),
            )
            for i in range(3)
        ),
        ZERO,
    )


def windows(h, m, a):
    r = monomial(26, a)
    z0 = monomial(295, a**11)
    z1 = z0 * fmpq(a, 2)
    roots = [[mul(power(r, -k), inv(z)) for z in (z0, z1)] for k in (m, m + h + 1)]
    sm, sp = [row[0] + row[1] for row in roots]
    pm, pp = [mul(row[0], row[1]) for row in roots]
    return (r, sm, pm, sp, pp)


def move_m(h, m, a):
    N = 2 * h
    r, sm, pm, sp, pp = windows(h, m, a)
    q = power(r, N + 2)
    minus_one = [
        mul(inv(pm), sm + mul(q, pp)),
        -mul(inv(pm), ONE + mul(q, sp)),
        mul(inv(pm), q),
    ]
    return [
        [mul(power(r, -N), x) for x in minus_one],
        [power(r, -N - 1), ZERO, ZERO],
        [ZERO, power(r, -N - 2), ZERO],
    ]


def move_h(h, m, a):
    N = 2 * h
    r, sm, pm, sp, pp = windows(h, m, a)
    values = identity()
    for j in range(2):
        q = power(r, -N - j - 3)
        weights = [mul(q, pm), -mul(q, sm) - pp, q + sp]
        values.append(
            [
                sum((mul(weights[k], values[j + k][i]) for k in range(3)), ZERO)
                for i in range(3)
            ]
        )
    return [
        [
            values[j + 2][i] - mul(sp, values[j + 1][i]) + mul(pp, values[j][i])
            for i in range(3)
        ]
        for j in range(3)
    ]


def full_sources(h, m, a):
    r = monomial(26, a)
    z0 = monomial(295, a**11)
    zs = [z0, z0 * fmpq(a, 2)]
    H = [ONE]
    for z in zs:
        for k in range(m + 1, m + h + 1):
            root = mul(power(r, -k), inv(z))
            new = [ZERO] * (len(H) + 1)
            for i, value in enumerate(H):
                new[i] -= mul(root, value)
                new[i + 1] += value
            H = new
    partial = []
    for z in zs:
        sums = [ZERO]
        for k in range(m + 1):
            sums.append(sums[-1] + mul(power(r, k * (k - 1) // 2), power(z, k)))
        partial.append(sums)
    result = []
    for j in range(3):
        av = [
            mul(value, power(r, -(i + j) * (i + j + 1) // 2))
            for i, value in enumerate(H)
        ]
        result.append(
            [sum(av, ZERO)]
            + [
                sum(
                    (
                        mul(value, partial[s][m - i - j + 1])
                        for i, value in enumerate(av)
                    ),
                    ZERO,
                )
                for s in range(2)
            ]
        )
    return result


def transition(h, a=3):
    m = 4 * h + 4
    T = move_h(h, m, a)
    for step in range(4):
        T = mm(move_m(h + 1, m + step, a), T)
    return T


def check_lattice_recurrence(h, T, a, eta):
    """Rebuild the next integer lattice from the connection, not its theta sums."""
    fd = field_data(h, 2, 4 * h + 4, a, eta)
    constraints = fmpq_mat(
        [
            [
                project(mul(monomial(f), mul(monomial(e), A)))
                - PI[f] * project(mul(monomial(e), A))
                for f in E[1:]
            ]
            for A, C in fd
            for e in range(20)
        ]
    )
    lift = fmpq_mat(
        [
            [mul(monomial(e), T[i][j])[k] for j in range(3) for k in range(20)]
            for i in range(3)
            for e in range(20)
        ]
    )
    shifted = lift * constraints
    old_out = fmpq_mat(
        [
            [project(mul(monomial(e), A)), -project(mul(monomial(e), C))]
            for A, C in fd
            for e in range(20)
        ]
    )
    rec_out = lift * old_out
    rec_D = math.lcm(*(int(rec_out[i, j].q) for i in range(60) for j in range(2)))
    rec_integer = fmpz_mat(
        [[int(rec_out[i, j] * rec_D) for j in range(2)] for i in range(60)]
    )
    new_fd = field_data(h + 1, 2, 4 * h + 8, a, eta)
    direct_constraints = fmpq_mat(
        [
            [
                project(mul(monomial(f), mul(monomial(e), A)))
                - PI[f] * project(mul(monomial(e), A))
                for f in E[1:]
            ]
            for A, C in new_fd
            for e in range(20)
        ]
    )
    direct_out = fmpq_mat(
        [
            [project(mul(monomial(e), A)), -project(mul(monomial(e), C))]
            for A, C in new_fd
            for e in range(20)
        ]
    )
    require(
        shifted == direct_constraints and shifted.rank() == 5,
        'Exact obligation: shifted == direct_constraints and shifted.rank() == 5',
    )
    require(
        rec_out == direct_out and rec_integer == rec_out * rec_D,
        'Exact obligation: rec_out == direct_out and rec_integer == rec_out * rec_D',
    )
    return dict(
        rank=55,
        denominator_bits=rec_D.bit_length(),
        exact_lattice_and_output_recovered=True,
    )


def output(h, U, a=3, eta=1):
    fd = field_data(h, 2, 4 * h + 4, a, eta)
    outs = [
        (project(mul(monomial(e), A)), -project(mul(monomial(e), C)))
        for A, C in fd
        for e in range(20)
    ]
    D = math.lcm(*(int(x.q) for row in outs for x in row))
    A = sum((mul(U[j], fd[j][0]) for j in range(3)), ZERO)
    C = sum((mul(U[j], fd[j][1]) for j in range(3)), ZERO)
    coeff = [int(-D * project(C)), int(D * project(A))]
    ct = math.gcd(*coeff)
    primitive = [x // ct for x in coeff]
    if primitive[1] < 0:
        primitive = [-x for x in primitive]
    k = 5 * h + 5
    L = 2 * h + 2
    tail20 = 26 * (k * (k - 1) // 2 - k * L) + 275 * (k - L) - 200
    K = vp(D, 2) - -(tail20 - 3) // 20
    return (
        primitive,
        dict(
            K=K,
            lower=K - vp(ct, 2),
            content_v2=vp(ct, 2),
            H=sum(map(abs, primitive)).bit_length(),
            Ubits=max(abs(int(x)) for u in U for x in u).bit_length(),
        ),
    )


def run(h, a=3, eta=1):
    start = time.monotonic()
    old = full_sources(h, 4 * h + 4, a)
    require(
        mm(move_h(h, 4 * h + 4, a), old) == full_sources(h + 1, 4 * h + 4, a),
        'Exact obligation: mm(move_h(h, 4 * h + 4, a), old) == full_sources(h + 1, 4 * h + 4, a)',
    )
    require(
        mm(move_m(h, 4 * h + 4, a), old) == full_sources(h, 4 * h + 5, a),
        'Exact obligation: mm(move_m(h, 4 * h + 4, a), old) == full_sources(h, 4 * h + 5, a)',
    )
    r, sm, pm, sp, pp = windows(h, 4 * h + 4, a)
    R = power(r, -h - 1)
    u0 = mul(power(r, -4 * h - 4), inv(monomial(295, a**11)))
    u1 = u0 * fmpq(2, a)
    det_h = mul(
        power(r, -4 * h - 7),
        mul(pm, mul(power(R - ONE, 2), mul(mul(R, u0) - u1, mul(R, u1) - u0))),
    )
    require(
        determinant(move_h(h, 4 * h + 4, a)) == det_h and det_h,
        'Exact obligation: determinant(move_h(h, 4 * h + 4, a)) == det_h and det_h',
    )
    require(
        determinant(move_m(h, 4 * h + 4, a)) == mul(power(r, -4 * h - 1), inv(pm)),
        'Exact obligation: determinant(move_m(h, 4 * h + 4, a)) == mul(power(r, -4 * h - 1), inv(pm))',
    )
    T = transition(h, a)
    new = full_sources(h + 1, 4 * h + 8, a)
    require(mm(T, old) == new, 'Exact obligation: mm(T, old) == new')
    Ti = inverse(T)
    denominator = math.lcm(*(int(x.q) for row in Ti for field in row for x in field))
    height = max(
        abs(int(x * denominator)) for row in Ti for field in row for x in field
    ).bit_length()
    rec = dict(
        h=h,
        a=a,
        eta=eta,
        inverse_denominator_bits=denominator.bit_length(),
        inverse_denominator_v2=vp(denominator, 2),
        inverse_numerator_bits=height,
    )
    rec['saturated_connection'] = check_lattice_recurrence(h, T, a, eta)
    witness_path = (
        Path(__file__).resolve().parents[1]
        / 'assets'
        / f'weighted_witness_h{h}_{a}_{eta}.json'
    )
    if a == 3 and eta == 1 and (h in (4, 6)):
        require(
            witness_path.exists(),
            'The filed transport test requires its saved integer input',
        )
    if witness_path.exists():
        saved = json.loads(witness_path.read_text())
        best = max(
            (x for row in saved['records'] for x in row['best']),
            key=lambda x: x['margin'],
        )
        U = [fmpq_poly(best['coefficients'][20 * j : 20 * j + 20]) for j in range(3)]
        transported = [
            sum((mul(U[i], Ti[i][j]) for i in range(3)), ZERO) for j in range(3)
        ]
        clear = math.lcm(*(int(x.q) for u in transported for x in u))
        transported = [u * clear for u in transported]
        content = math.gcd(*(int(x) for u in transported for x in u))
        transported = [u / fmpq(content) for u in transported]
        require(
            all(int(x.q) == 1 for u in transported for x in u),
            'Exact obligation: all((int(x.q) == 1 for u in transported for x in u))',
        )
        pold, old_record = output(h, U, a, eta)
        pnew, new_record = output(h + 1, transported, a, eta)
        require(pold == pnew, 'Exact obligation: pold == pnew')
        rec.update(
            old=old_record, transported=new_record, same_primitive_polynomial=True
        )
    rec['seconds'] = round(time.monotonic() - start, 2)
    print(json.dumps(rec), flush=True)
    return rec
