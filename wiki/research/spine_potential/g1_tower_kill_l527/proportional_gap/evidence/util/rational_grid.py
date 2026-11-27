"""First test of balanced rational interpolation, with full actual lattice cost."""

import sys
import json
import math
import time

from flint import fmpq, fmpq_mat, fmpz_mat
from util.asymmetric_windows import (
    ONE,
    ZERO,
    coords,
    inv,
    monomial,
    mul,
    power,
    require,
)
from util.covolume_dual import logq
from util.mixed_congruences import shift
from util.coordinate_divisors import run as source_lattice


def nullvector(M):
    M = [list(row) for row in M]
    piv = []
    rank = 0
    n = len(M[0])
    for j in range(n):
        p = next((i for i in range(rank, len(M)) if M[i][j]), None)
        if p is None:
            continue
        M[rank], M[p] = M[p], M[rank]
        sc = inv(M[rank][j])
        M[rank] = [mul(x, sc) for x in M[rank]]
        for i in range(len(M)):
            if i != rank and M[i][j]:
                cf = M[i][j]
                M[i] = [x - mul(cf, y) for x, y in zip(M[i], M[rank])]
        piv.append(j)
        rank += 1
        if rank == len(M):
            break
    free = next(j for j in range(n) if j not in piv)
    v = [ZERO] * n
    v[free] = ONE
    for i, j in enumerate(piv):
        v[j] = -M[i][free]
    return v, rank


def evaluate(xs, x):
    v = ZERO
    for c in xs[::-1]:
        v = c + mul(x, v)
    return v


def parity_vandermonde(ks, du, dv, q, beta):
    k0 = ks[0]
    s = k0 % 2
    require(ks == [k0 + 2 * j for j in range(len(ks))], 'one complete parity grid')
    Q = power(q, -2)
    x0 = power(q, -k0)
    char = ONE if s == 0 else mul(monomial(3), power(q, (k0 - 1) // 2))
    nu = mul(power(beta, 2 * k0 - 12), char)
    R = mul(power(beta, 4), power(q, s))
    nodes = [power(Q, i) for i in range(dv + 1)] + [
        mul(R, power(Q, i)) for i in range(du + 1)
    ]
    weights = []
    for i, x in enumerate(nodes):
        d = ONE
        for j, y in enumerate(nodes):
            if i != j:
                d = mul(d, x - y)
        require(bool(d), 'distinct Vandermonde nodes for both a controls')
        weights.append(inv(d))
    B = [mul(weights[i], power(x0, -i)) for i in range(dv + 1)]
    A = [-mul(mul(weights[dv + 1 + i], inv(nu)), power(x0, -i)) for i in range(du + 1)]
    return A + B


def line_cost(Z, w):
    W = fmpq_mat(
        [[c for x in w for c in coords(mul(monomial(e), x))] for e in range(20)]
    )
    M = W * fmpq_mat(Z).inv()
    den = math.lcm(*(int(x.q) for x in M.entries()))
    I = fmpz_mat([[int(M[i, j] * den) for i in range(20)] for j in range(40)])
    HH = I.hnf()
    H = fmpq_mat([[HH[i, j] for j in range(20)] for i in range(20)])
    gamma = H.inv().transpose() * den
    B = gamma * W
    require(all(x.q == 1 for x in B.entries()), 'exact saturated actual line integral')
    require(
        all(x.q == 1 for x in (gamma * M).entries()),
        'exact saturated actual line membership',
    )
    B = fmpz_mat([[int(B[i, j]) for j in range(40)] for i in range(20)])
    Br, U = B.lll(transform=True)
    require(U * B == Br and abs(U.det()) == 1, 'unimodular line reduction')
    G = Br * Br.transpose()
    GI = fmpq_mat(G).inv()
    lo = 1 / max(GI[i, i] for i in range(20))
    hi = max(G[i, i] for i in range(20))
    return dict(
        first_lower_log=logq(lo) / 2,
        basis_upper_log=logq(fmpq(hi)) / 2,
        mean_log=logq(fmpq(G.det())) / 40,
    )


def run(h, a, parity=False):
    start = time.monotonic()
    r = h - h // 6
    q = monomial(26, a)
    z = monomial(295, a**11)
    beta = ONE * fmpq(a, 2)
    Z = source_lattice(h, a)
    kappa = (ONE - power(q, r)) * a**r
    variants = [(False, list(range(1 - r, r + 1))), (True, list(range(1 - r, r + 1)))]
    if parity:
        variants = [
            (True, [k for k in range(1 - r, r + 1) if k % 2 == s]) for s in (0, 1)
        ]
    for compressed, ks in variants:
        nodes = [power(q, -k) for k in ks]
        cs = []
        for k in ks:
            if compressed:
                char = ONE if k % 2 == 0 else mul(monomial(3), power(q, (k - 1) // 2))
                cs.append(mul(power(beta, 2 * k - 12), char))
            else:
                cs.append(shift(k, q, z)[0])
        n = len(ks)
        degrees = [((n - 1) // 2, n - 1 - (n - 1) // 2)]
        if degrees[0][0] != degrees[0][1]:
            degrees.append(degrees[0][::-1])
        for du, dv in degrees:
            M = []
            for x, c in zip(nodes, cs):
                M.append(
                    [-mul(c, power(x, j)) for j in range(du + 1)]
                    + [power(x, j) for j in range(dv + 1)]
                )
            v, rank = nullvector(M)
            require(
                all(
                    sum((mul(x, y) for x, y in zip(row, v)), ZERO) == ZERO for row in M
                ),
                'exact rational interpolation nullspace',
            )
            if parity:
                vv = parity_vandermonde(ks, du, dv, q, beta)
                require(
                    all(
                        sum((mul(x, y) for x, y in zip(row, vv)), ZERO) == ZERO
                        for row in M
                    ),
                    'factored Vandermonde interpolation formula',
                )
                ii = next(i for i, x in enumerate(v) if x)
                require(
                    all(mul(v[j], vv[ii]) == mul(vv[j], v[ii]) for j in range(len(v))),
                    'Vandermonde and exact Gaussian kernels agree projectively',
                )
            A = evaluate(v[: du + 1], beta)
            B = evaluate(v[du + 1 :], beta)
            require(A or B, 'interpolated line does not vanish at actual beta')
            result = line_cost(Z, (A, mul(kappa, B)))
            intrinsic = line_cost(
                fmpz_mat([[int(i == j) for j in range(40)] for i in range(40)]),
                (A, mul(kappa, B)),
            )
            print(
                json.dumps(
                    dict(
                        stage='rational_interpolation',
                        h=h,
                        a=a,
                        compressed=compressed,
                        parity=ks[0] % 2 if parity else None,
                        degrees=[du, dv],
                        rank=rank,
                        seconds=time.monotonic() - start,
                        intrinsic_mean_log=intrinsic['mean_log'],
                        actual_membership_price=result['mean_log']
                        - intrinsic['mean_log'],
                        **result,
                    )
                ),
                flush=True,
            )


if __name__ == '__main__':
    run(
        int(sys.argv[1]),
        int(sys.argv[2]) if len(sys.argv) > 2 else 3,
        'parity' in sys.argv,
    )
