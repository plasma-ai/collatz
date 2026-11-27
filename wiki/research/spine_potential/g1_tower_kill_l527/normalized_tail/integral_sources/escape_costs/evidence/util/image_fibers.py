"""Exact prescribed-value diagnostics; finite upper bounds, never CVP minima.

The HNF transforms the actual integral source, not an image saturation.
Flat nearest-plane reductions are exactly verified source row operations.
"""

from __future__ import annotations
from checks import require
from fractions import Fraction as Q
from math import gcd, log2
from flint import fmpz_mat, fmpq_mat, fmpz_poly
from source import conv, kernel, reset_source, v2
from lattice2 import minima1
from degree_update import raw_kernel


def log(x):
    x = abs(x)
    if not x:
        return None
    if isinstance(x, Q):
        return log(x.numerator) - log(x.denominator)
    n = max(0, int(x).bit_length() - 53)
    return log2(int(x) >> n) + n


def nearest(x):
    return (2 * x.numerator + x.denominator) // (2 * x.denominator)


def dot(x, y):
    return sum((a * b for a, b in zip(x, y)))


def reduce_coset(row, zero):
    if not zero:
        return (
            row,
            [],
            dict(continuous_bits=log(sum((abs(x) for x in row))), rounding_bits=None),
        )
    K = fmpz_mat(zero)
    R, U = K.lll(transform=True)
    require(
        U * K == R and abs(int(U.det())) == 1, 'U * K == R and abs(int(U.det())) == 1'
    )
    rows = [[int(x) for x in R.tolist()[i]] for i in range(R.nrows())]
    orth = []
    for r in rows:
        s = list(map(Q, r))
        for z in orth:
            f = dot(r, z) / dot(z, z)
            s = [a - f * b for a, b in zip(s, z)]
        orth.append(s)
    out = row[:]
    for r, z in reversed(list(zip(rows, orth))):
        n = nearest(dot(out, z) / dot(z, z))
        out = [a - n * b for a, b in zip(out, r)]
    continuous = list(map(Q, row))
    for z in orth:
        a = dot(row, z) / dot(z, z)
        continuous = [x - a * y for x, y in zip(continuous, z)]
    cnorm = sum((abs(x) for x in continuous))
    rounding = sum((sum((abs(x) for x in z)) for z in orth)) / 2
    require(
        sum((abs(x) for x in out)) <= cnorm + rounding,
        'sum((abs(x) for x in out)) <= cnorm + rounding',
    )
    return (
        out,
        rows,
        dict(
            continuous_bits=log(cnorm),
            rounding_bits=log(rounding),
            zero_basis_max_bits=log(max((sum((abs(x) for x in r)) for r in rows))),
        ),
    )


def bounded_source(count):
    t = -3
    c = []
    for _ in range(count):
        a = t % 2
        c.append(a)
        t = 3 * (t - a) // 2
    return c


def real_interval(c, kind):
    n = len(c)
    value = sum((Q(a * 2**i, 3**i) for i, a in enumerate(c) if a))
    if kind == 'bounded':
        error = 3 * Q(2, 3) ** n
    else:
        last = max((i for i, a in enumerate(c) if a))
        error = 8 * Q(c[last] * 2**last, 3**last)
    return (value, value + error)


def case(kind, D):
    L = 19 * D // 10 + 1
    c = (
        reset_source('ramp', 4, 1, 8 * D + 300)
        if kind == 'ramp'
        else bounded_source(8 * D + 300)
    )
    lo, hi = real_interval(c, kind)
    rows, w = kernel(c, D, L)
    K = fmpz_mat(rows)
    arows = [conv(b, c, D + 1) for b in rows]
    image = fmpz_mat([[dot(b, w), dot(a, w)] for b, a in zip(rows, arows)])
    H, U = image.hnf(transform=True)
    require(
        U * image == H and abs(int(U.det())) == 1,
        'U * image == H and abs(int(U.det())) == 1',
    )
    Kt = U * K
    nz = [i for i in range(H.nrows()) if any((H[i, j] for j in range(2)))]
    require(nz == list(range(len(nz))), 'nz == list(range(len(nz)))')
    info = dict(
        kind=kind,
        D=D,
        L=L,
        rank=len(rows),
        image_rank=len(nz),
        image_basis=[[str(H[i, j]) for j in range(2)] for i in nz],
    )
    info['image_forward_bits'] = log(
        max(
            (
                sum((abs(int(U[i, j])) for j in range(U.ncols())))
                for i in range(U.nrows())
            )
        )
    )
    Ui = U.inv()
    require(
        all((x.denominator == 1 for x in Ui)), 'all((x.denominator == 1 for x in Ui))'
    )
    info['image_inverse_bits'] = log(
        max(
            (
                sum((abs(int(Ui[i, j])) for j in range(Ui.ncols())))
                for i in range(Ui.nrows())
            )
        )
    )
    if len(nz) < 2:
        return info
    g, residue, step = (int(H[0, 0]), int(H[0, 1]), int(H[1, 1]))
    require(
        g > 0 and (not H[1, 0]) and (step > 0), 'g > 0 and (not H[1, 0]) and (step > 0)'
    )
    require(step % 2**L == 0, 'step % 2 ** L == 0')
    info.update(
        g_bits=log(g),
        g_v2=v2(g),
        g_odd=str(g >> v2(g)),
        vertical_bits=log(step),
        vertical_v2=v2(step),
        fixed_E1_feasible=3**D % g == 0,
    )
    zero = [[int(Kt[i, j]) for j in range(D + 1)] for i in range(2, Kt.nrows())]
    quotients = []
    for row in zero:
        quotient, rem = divmod(fmpz_poly(row), fmpz_poly([-2, 3]))
        require(not rem, 'not rem')
        cr = [int(quotient[j]) for j in range(D)]
        require(not any(conv(cr, c, L)[D:]), 'not any(conv(cr, c, L)[D:])')
        require(
            sum((abs(x) for x in cr))
            <= sum((abs(x) for x in row))
            <= 5 * sum((abs(x) for x in cr)),
            'sum((abs(x) for x in cr)) <= sum((abs(x) for x in row)) <= 5 * sum((abs(x) for x in cr))',
        )
        quotients.append(cr)
    if quotients:
        small = raw_kernel(c, D - 1, L)
        rr, rk = fmpq_mat(small).rref()
        require(len(quotients) == rk, 'len(quotients) == rk')
        cols = [next((j for j in range(rr.ncols()) if rr[i, j])) for i in range(rk)]
        sq = fmpq_mat([[small[i, j] for j in cols] for i in range(rk)])
        cp = fmpq_mat([[quotients[i][j] for j in cols] for i in range(rk)]) * sq.inv()
        require(
            all((x.denominator == 1 for x in cp)) and abs(cp.det()) == 1,
            'all((x.denominator == 1 for x in cp)) and abs(cp.det()) == 1',
        )
        require(
            cp * fmpq_mat(small) == fmpq_mat(quotients),
            'cp * fmpq_mat(small) == fmpq_mat(quotients)',
        )
    info['integral_factor_kernel_verified'] = True
    targets = [('b_generator', g), ('minimal_constant_E', 3**D * (g // gcd(g, 3**D)))]
    if 3**D % g == 0:
        targets.append(('constant_E1', 3**D))
    _, _, x1, x2 = minima1((g, residue), (0, step))
    targets.extend([('short_image_1', x1[0]), ('short_image_2', x2[0])])
    tests = []
    for name, b in targets:
        mult = b // g
        require(mult * g == b, 'mult * g == b')
        if name.startswith('short_image'):
            x = x1 if name.endswith('1') else x2
            jlo = (x[1] - mult * residue) // step
            require(
                x[1] == mult * residue + jlo * step,
                'x[1] == mult * residue + jlo * step',
            )
        else:
            jlo = nearest((lo * b - mult * residue) / step)
            jhi = nearest((hi * b - mult * residue) / step)
            require(jlo == jhi, 'certified real-nearest image representative')
        row = [mult * int(Kt[0, j]) + jlo * int(Kt[1, j]) for j in range(D + 1)]
        raw_flat_bits = log(sum((abs(x) for x in row)))
        row, zred, rounding_data = reduce_coset(row, zero)
        A = conv(row, c, D + 1)
        a = dot(A, w)
        require(
            dot(row, w) == b and a == mult * residue + jlo * step,
            'dot(row, w) == b and a == mult * residue + jlo * step',
        )
        require(not any(conv(row, c, L)[D + 1 :]), 'not any(conv(row, c, L)[D + 1:])')
        tail_bounds = []
        full_tail = hi - lo
        for m in range(L - D, L + 1):
            trunc = sum(
                (Q(c[i] * 2 ** (i - m), 3 ** (i - m)) for i in range(m, len(c)) if c[i])
            )
            tail_bounds.append(trunc + full_tail * Q(3, 2) ** m)
        tstar = max(tail_bounds)
        norm = sum((abs(x) for x in row))
        rem = max(abs(a - lo * b), abs(a - hi * b))
        rem_bound = Q(2**L, 3 ** (L - D)) * tstar * norm
        require(rem <= rem_bound, 'rem <= rem_bound')
        tests.append(
            dict(
                target=name,
                b=str(b),
                a=str(a),
                character=A[D] % 3,
                **rounding_data,
                raw_flat_bits=raw_flat_bits,
                flat_bits=log(norm),
                flat_half_budget=log(Q(3 ** (L - D), 2 * tstar)),
                unavoidable_error_bits=log(min(abs(a - lo * b), abs(a - hi * b)))
                if (a - lo * b) * (a - hi * b) > 0
                else None,
                real_error_bits=log(rem),
                ARCH_bound_bits=log(rem_bound),
                original_M1_value=str(a + 3 * b),
                original_M1_value_bits=log(a + 3 * b),
                coefficient_bound_closes=abs(b) * (hi + 3) + rem_bound < 2**L,
                exact_real_bound_closes=abs(b) * (hi + 3) + rem < 2**L,
                B=row,
                A=A,
            )
        )
    info['tests'] = tests
    return info
