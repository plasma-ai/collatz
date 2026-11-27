"""Exact three-block identities, full constraints and rational cone certificates."""

import itertools
import math
from fractions import Fraction as Q
from functools import reduce

from flint import fmpq_mat, fmpz_poly

from . import arithmetic as ar


def primitive_identity(c, cuts):
    a, b, d = cuts
    H = fmpz_poly(c[:a])
    U = fmpz_poly([0] * a + [c[a]])
    V = fmpz_poly([0] * (a + 1) + c[a + 1 : b + 1])
    W = fmpz_poly([0] * (b + 1) + c[b + 1 : d + 1])
    if not 0 <= ar.value(W) < 2 * ar.value(U):
        return None
    B = [U * U * (U + V), -U * (3 * U + 2 * V), 2 * U - W]
    B = [B[0] - H * B[1] + H * H * B[2], B[1] - 2 * H * B[2], B[2]]
    S = H + U + V + W
    ar.need(
        B[0] + B[1] * S + B[2] * S * S == -W * (V + W) ** 2,
        'B[0] + B[1] * S + B[2] * S * S == -W * (V + W) ** 2',
    )
    g = B[0].gcd(B[1]).gcd(B[2])
    ar.need(ar.value(g) != 0, 'ar.value(g) != 0')
    sign = 1 if ar.value(g) > 0 else -1
    A = []
    for P in B:
        q, r = divmod(P, g)
        ar.need(r.is_zero(), 'r.is_zero()')
        A.append(sign * q)
    ar.need(
        ar.value(A[0]) > 0 and ar.value(A[1]) < 0 and (ar.value(A[2]) > 0),
        'ar.value(A[0]) > 0 and ar.value(A[1]) < 0 and (ar.value(A[2]) > 0)',
    )
    return (
        A,
        dict(
            cuts=cuts,
            gcd=[int(x) for x in g],
            head=[int(x) for x in H],
            ratio=str(ar.value(W) / ar.value(U)),
        ),
    )


def as_rows(polys, width):
    return [[int(p[a]) if a < len(p) else 0 for a in range(width)] for p in polys]


def constraints(P, c, m):
    n = 2 * m - 2
    fs = {1: c, 2: ar.conv(c, c, n)}
    return P[0][m:] + P[1][m - 1 :] + P[2][m - 1 :] + ar.series(P, fs, n)


def qq(x):
    return Q(str(x))


def build(c, m, degree, count, support_cap=0):
    support = [i for i, x in enumerate(c[: 2 * m + 1]) if x]
    if support_cap and len(support) > support_cap:
        support = [
            support[i * (len(support) - 1) // (support_cap - 1)]
            for i in range(support_cap)
        ]
    candidates = []
    for cuts in itertools.combinations(support, 3):
        got = primitive_identity(c, cuts)
        if got is None:
            continue
        A, data = got
        width = max((len(p) for p in A))
        P = as_rows(A, width)
        res = ar.series(P, {1: c, 2: ar.conv(c, c, len(c))}, len(c))
        contact = next((i for i, x in enumerate(res) if x), len(c))
        m0 = max(len(P[0]), len(P[1]) + 1, len(P[2]) + 1)
        m0 = max(A[0].degree() + 1, A[1].degree() + 2, A[2].degree() + 2)
        score = max(0, 2 * m - 2 - contact) + max(0, m0 - m)
        candidates.append(
            (score, m0, -contact, cuts, A, {**data, 'contact': contact, 'm0': m0})
        )
    candidates.sort(key=lambda x: x[:4])
    chosen = candidates[:count] if count else candidates
    gens = [x[4] for x in chosen]
    width = max((max((len(p) for p in A)) for A in gens)) + degree
    constants = [as_rows(A, width) for A in gens]
    free = []
    zfactor = fmpz_poly([-2, 3])
    for A in gens:
        for a in range(degree):
            shift = fmpz_poly([0] * a + [1])
            free.append(as_rows([zfactor * shift * p for p in A], width))
    Fcols = [constraints(P, c, m) for P in free]
    Tcols = [constraints(P, c, m) for P in constants]
    rows = [list(x) for x in zip(*Fcols + Tcols)]
    rows = [row for row in rows if any(row)]
    MM = fmpq_mat(rows)
    red, rank = MM.rref()
    nr = len(free)
    quotient = []
    for i in range(red.nrows()):
        if not any((red[i, j] for j in range(nr))) and any(
            (red[i, j] for j in range(nr, red.ncols()))
        ):
            quotient.append([qq(red[i, j]) for j in range(nr, red.ncols())])
    if not quotient:
        quotient = [[Q(0)] * len(gens)]
    return dict(
        gens=gens,
        records=[x[5] for x in chosen],
        constants=constants,
        free=free,
        width=width,
        rows=rows,
        rref=red,
        rank=rank,
        quotient=quotient,
        n_candidates=len(candidates),
        support=support,
    )


def recover(data, t, m, c):
    red = data['rref']
    nr = len(data['free'])
    r = [Q(0)] * nr
    for i in range(red.nrows()):
        pivot = next((j for j in range(nr) if red[i, j]), None)
        if pivot is not None:
            r[pivot] = -sum((qq(red[i, nr + j]) * t[j] for j in range(len(t))))
    coeff = r + t
    ar.need(
        all((sum((Q(x) * y for x, y in zip(row, coeff))) == 0 for row in data['rows'])),
        "all((sum((Q(x) * y for x, y in zip(row, coeff))) == 0 for row in data['rows']))",
    )
    den = reduce(math.lcm, (x.denominator for x in coeff), 1)
    v = [int(x * den) for x in coeff]
    polys = data['free'] + data['constants']
    full = [
        [sum((vv * PP[j][a] for vv, PP in zip(v, polys))) for a in range(data['width'])]
        for j in range(3)
    ]
    ar.need(not any(constraints(full, c, m)), 'not any(constraints(full, c, m))')
    content = reduce(math.gcd, (x for p in full for x in p), 0)
    ar.need(content > 0, 'content > 0')
    P = [[x // content for x in p[:m]] for p in full]
    ar.need(P[1][-1] == P[2][-1] == 0, 'P[1][-1] == P[2][-1] == 0')
    vals = ar.image(P, m)
    ar.need(
        vals[0] > 0 and vals[1] < 0 and (vals[2] > 0),
        'vals[0] > 0 and vals[1] < 0 and (vals[2] > 0)',
    )
    ar.need(
        not any(ar.series(P, {1: c, 2: ar.conv(c, c, 2 * m - 2)}, 2 * m - 2)),
        'not any(ar.series(P, {1: c, 2: ar.conv(c, c, 2 * m - 2)}, 2 * m - 2))',
    )
    qcoef = [Q(x, content) for x in v]
    norm = ar.norm(P)
    return dict(
        form=P,
        norm=str(norm),
        norm_log2=ar.lg(norm),
        multiplier_coefficients=[str(x) for x in qcoef],
        initial_denominator=str(den),
        complete_content=str(content),
        value_coefficients=list(vals),
        t_support=[i for i, x in enumerate(t) if x],
    )
