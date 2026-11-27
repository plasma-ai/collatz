"""Actual A-dependent polynomial interpolation module and its full integral price."""

import sys
import json
import math
import time

from flint import fmpq, fmpq_poly, fmpq_mat, fmpz_mat
from util.asymmetric_windows import (
    ONE,
    ZERO,
    coords,
    monomial,
    mul,
    inv,
    power,
    require,
    vp_int,
)
from util.field_descent import project
from util.covolume_dual import build, logq
from util.mixed_congruences import short_U
from util.rational_grid import evaluate


def degree(row):
    return max((i for P in row for i, c in enumerate(P) if c), default=-1)


def subtract(P, Q, c):
    n = max(len(P), len(Q))
    V = [
        (P[i] if i < len(P) else ZERO) - mul(c, Q[i] if i < len(Q) else ZERO)
        for i in range(n)
    ]
    while len(V) > 1 and not V[-1]:
        V.pop()
    return V


def times_linear(P, x):
    out = [ZERO] * (len(P) + 1)
    for i, c in enumerate(P):
        out[i] -= mul(x, c)
        out[i + 1] += c
    return out


def det3(M):
    return (
        mul(M[0][0], mul(M[1][1], M[2][2]) - mul(M[1][2], M[2][1]))
        - mul(M[0][1], mul(M[1][0], M[2][2]) - mul(M[1][2], M[2][0]))
        + mul(M[0][2], mul(M[1][0], M[2][1]) - mul(M[1][1], M[2][0]))
    )


def field_norm(x):
    return abs(fmpq_mat([coords(mul(monomial(e), x)) for e in range(20)]).det())


def residual_ideal(ds, a, bezout=False):
    live = [i for i, x in enumerate(ds) if x]
    vals = [ds[i] for i in live]
    rows = [coords(mul(monomial(e), x)) for x in vals for e in range(20)]
    den = math.lcm(*(int(c.q) for row in rows for c in row))
    mat = fmpz_mat([[int(c * den) for c in row] for row in rows])
    HH = mat.hnf()
    idealdet = fmpq(math.prod(abs(int(HH[i, i])) for i in range(20)), den**20)
    losses = []
    for x in ds:
        if not x:
            losses.append(None)
            continue
        idx = field_norm(x) / idealdet
        require(idx.q == 1 and idx > 0, 'exact chosen-pivot ideal index')
        away = int(idx)
        for p in (2, a):
            away //= p ** vp_int(away, p)
        losses.append(away)
    certificate = None
    if bezout:
        reduced, HT = mat.lll(transform=True)
        require(
            HT * mat == reduced,
            'short residual ideal generators have exact original-row representations',
        )
        ids = [
            i for i in range(reduced.nrows()) if any(reduced[i, j] for j in range(20))
        ]
        require(len(ids) == 20, 'twenty-dimensional residual ideal')
        H = fmpz_mat([[reduced[i, j] for j in range(20)] for i in ids])
        reverse = fmpq_mat(mat) * fmpq_mat(H).inv()
        require(
            all(x.q == 1 for x in reverse.entries()),
            'reverse membership certifies the full residual ideal',
        )
        multipliers = fmpz_mat([[HT[ids[0], j] for j in range(len(rows))]])
        etas = [ZERO] * 3
        for ii, j in enumerate(live):
            etas[j] = fmpq_poly([multipliers[0, 20 * ii + e] for e in range(20)])
        gamma = fmpq_poly([fmpq(H[0, j], den) for j in range(20)])
        require(
            sum((mul(x, y) for x, y in zip(etas, ds)), ZERO) == gamma,
            'fully paid exact Bezout representation',
        )
        genidx = field_norm(gamma) / idealdet
        require(
            genidx.q == 1 and genidx > 0, 'exact short-generator principal ideal index'
        )
        maxcoef = max(abs(int(x)) for x in multipliers.entries())
        certificate = dict(
            generator_index_log=logq(genidx), bezout_coefficient_log=logq(fmpq(maxcoef))
        )
    return losses, certificate, etas if bezout else None


def source_line(w, Li):
    W = fmpq_mat(
        [[c for x in w for c in coords(mul(monomial(e), x))] for e in range(20)]
    )
    M = W * Li
    den = math.lcm(*(int(x.q) for x in M.entries()))
    HH = fmpz_mat([[int(M[i, j] * den) for i in range(20)] for j in range(60)]).hnf()
    H = fmpq_mat([[HH[i, j] for j in range(20)] for i in range(20)])
    G = H.inv().transpose() * den
    Z = G * M
    require(all(x.q == 1 for x in Z.entries()), 'full saturated source line membership')
    phys = G * W
    Aorder = min(
        (
            vp_int(int(phys[i, j]), 2)
            for i in range(20)
            for j in range(20)
            if phys[i, j]
        ),
        default=10**12,
    )
    hdet = ONE[0]
    for i in range(20):
        hdet *= H[i, i]
    return (
        fmpz_mat([[int(Z[i, j]) for j in range(60)] for i in range(20)]),
        fmpq(den) ** 20 / abs(hdet),
        Aorder,
    )


def run(h, a, jets=False, ideals=False, bezout=False):
    start = time.monotonic()
    r = h - h // 6
    q = monomial(26, a)
    z = monomial(295, a**11)
    beta = ONE * fmpq(a, 2)
    data = build(h, a)
    Li = data['L'].inv()
    C = []
    for i in range(60):
        A = fmpq_poly([data['L'][i, j] for j in range(20)])
        C.append(
            [
                int(project(mul(A, monomial(e))) - wt * project(A))
                for e, wt in zip([3, 8, 11, 15, 16], [1, 2, 2, 2, 2])
            ]
        )
    C = fmpz_mat(C)
    CH = C.hnf()
    image_det = abs(fmpz_mat([[CH[i, j] for j in range(5)] for i in range(5)]).det())
    source_det = abs(data['L'].det())
    base = logq(data['Q'].det()) / 2
    base_order = min(
        vp_int(int(data['L'][i, j]), 2)
        for i in range(60)
        for j in range(20)
        if data['L'][i, j]
    )
    variants = [('increasing', None), ('center_out', None)]
    if ideals:
        variants = [('ideal_pivot', None)]
    if jets:
        variants = [('increasing', n) for n in (2 * h, 4 * h, 5 * h)]
    for ordering, jet in variants:
        ks = list(range(1 - r, r + 1))
        if ordering == 'center_out':
            ks.sort(key=lambda k: (abs(k), k))
        points = []
        for k in ks:
            char = ONE if k % 2 == 0 else mul(monomial(3), power(q, (k - 1) // 2))
            c = mul(power(beta, 2 * k - 12), char)
            U = short_U(k, q, z, beta, c)
            points.append((power(q, -k), [-U, -c, ONE]))
        E = [[[ONE if i == j else ZERO] for j in range(3)] for i in range(3)]
        if jet is not None:
            for s in range(2):
                zs = z if s == 0 else mul(z, beta)
                E[0][s + 1] = [
                    sum(
                        (
                            mul(power(q, j * (j - 1) // 2), power(zs, j))
                            for j in range(jet + 1)
                        ),
                        ZERO,
                    )
                ]
        product = ONE
        pivot_losses = []
        for x, v in points:
            ds = [
                sum((mul(evaluate(P, x), y) for P, y in zip(row, v)), ZERO) for row in E
            ]
            live = [i for i in range(3) if ds[i]]
            losses, certificate, etas = (
                residual_ideal(ds, a, bezout) if ideals else (None, None, None)
            )
            pivot = min(
                live, key=lambda i: (degree(E[i]), losses[i] if ideals else i, i)
            )
            if ideals:
                original = min(live, key=lambda i: (degree(E[i]), i))
                if bezout:
                    row = []
                    for j in range(3):
                        n = max(len(E[i][j]) for i in range(3))
                        row.append(
                            [
                                sum(
                                    (
                                        mul(
                                            etas[i],
                                            E[i][j][k] if k < len(E[i][j]) else ZERO,
                                        )
                                        for i in range(3)
                                    ),
                                    ZERO,
                                )
                                for k in range(n)
                            ]
                        )
                    certificate.update(
                        combined_row_degree=degree(row),
                        minimum_row_degree=min(degree(E[i]) for i in live),
                    )
                pivot_losses.append(
                    dict(
                        chosen=pivot,
                        first=original,
                        chosen_away_log=logq(fmpq(losses[pivot])),
                        first_away_log=logq(fmpq(losses[original])),
                        bezout=certificate,
                    )
                )
            for i in range(3):
                if i != pivot and ds[i]:
                    c = mul(ds[i], inv(ds[pivot]))
                    E[i] = [subtract(P, Q, c) for P, Q in zip(E[i], E[pivot])]
            E[pivot] = [times_linear(P, x) for P in E[pivot]]
            product = mul(product, beta - x)
        for x, v in points:
            for row in E:
                require(
                    sum((mul(evaluate(P, x), y) for P, y in zip(row, v)), ZERO) == ZERO,
                    'all A-dependent interpolation conditions',
                )
        ws = [[evaluate(P, beta) for P in row] for row in E]
        require(
            det3(ws) == product and bool(product),
            'exact interpolation determinant with multiplicities',
        )
        raw_lines = [source_line(w, Li) for w in ws]
        lines = [L for L, g, v in raw_lines]
        Z = fmpz_mat([[L[i, j] for j in range(60)] for L in lines for i in range(20)])
        norm = abs(
            fmpq_mat([coords(mul(monomial(e), product)) for e in range(20)]).det()
        )
        idx = norm / source_det
        for L, g, v in raw_lines:
            idx *= g
        require(idx.q == 1 and idx > 0, 'factored exact full-source index')
        HH = (Z * C).hnf()
        image_prime = abs(
            fmpz_mat([[HH[i, j] for j in range(5)] for i in range(5)]).det()
        )
        image_index = fmpq(image_prime, image_det)
        require(
            image_index.q == 1 and image_index > 0, 'exact five-dimensional image index'
        )
        # Index multiplicativity in 0 -> Y -> N -> image(C) -> 0.
        idy = idx / image_index
        require(
            idy.q == 1 and idy > 0,
            'exact descended index without a huge kernel determinant',
        )
        local_orders = [vp_int(int(idy), p) for p in (2, a)]
        away = int(idy) // (2 ** local_orders[0] * a ** local_orders[1])
        print(
            json.dumps(
                dict(
                    stage='three_source_interpolation',
                    h=h,
                    a=a,
                    ordering=ordering,
                    jet=jet,
                    degrees=[degree(row) for row in E],
                    full_source_index_log=logq(idx),
                    descended_index_log=logq(idy),
                    actual_quotient_mean_log=base / 55,
                    A_two_orders=[v for L, g, v in raw_lines],
                    actual_A_two_order=base_order,
                    pivot_losses=pivot_losses,
                    descended_two_a_orders=local_orders,
                    descended_away_index_log=logq(fmpq(away)),
                    two_a_saturated_mean_log=(base + logq(fmpq(away))) / 55,
                    interpolated_quotient_mean_log=(base + logq(idy)) / 55,
                    seconds=time.monotonic() - start,
                )
            ),
            flush=True,
        )


if __name__ == '__main__':
    run(
        int(sys.argv[1]),
        int(sys.argv[2]) if len(sys.argv) > 2 else 3,
        'jets' in sys.argv,
        'ideals' in sys.argv or 'bezout' in sys.argv,
        'bezout' in sys.argv,
    )
