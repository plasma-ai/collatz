"""Exact full source ideals, syzygy suppliers, and all-prime divisibility."""

from __future__ import annotations

import math

from flint import fmpq, fmpq_mat, fmpz_mat

from .core import vp
from .exact import require
from .field_descent import inv, monomial, mul, project, v20
from .image_exterior import data, lattice_index
from .source_connection import determinant, full_sources
from .weighted_source import field_data


def certificate(h, a=3, eta=1, verify_index=False):
    fd = field_data(h, 2, 4 * h + 4, a, eta)
    d = (234 * h * h + 804 * h + 78 + 19) // 20
    D = 2**d * a ** (28 * h + 60)
    alpha0 = h * (2 * h + 1)
    sA = fmpq(2**d, a**alpha0)
    WAs = [A * sA for A, C in fd]
    require(
        all(x.q == 1 for A in WAs for x in A), 'integral normalized leading sources'
    )
    norms = []
    mat = []
    for A in WAs:
        mm = [[int(mul(monomial(e), A)[k]) for k in range(20)] for e in range(20)]
        mat += mm
        norms.append(abs(int(fmpz_mat(mm).det())))
    AI = lattice_index(fmpz_mat(mat))
    lead_factor = int(fmpq(D) / sA)
    wvalues = []
    for j, k in ((0, 1), (0, 2), (1, 2)):
        W = mul(WAs[j], fd[k][1]) - mul(WAs[k], fd[j][1])
        for e in range(20):
            val = D * project(mul(monomial(e), W))
            require(val.q == 1, 'integral pure-constant syzygy output')
            wvalues.append(abs(int(val)))
    NB = math.gcd(*wvalues)
    require(NB > 0, 'nonzero pure-constant supplier')
    K = d + (65 * h * h + 890 * h + 622 + 19) // 20
    require(
        vp(AI, 2) == 20 * d - (234 * h * h + 804 * h + 78), 'exact dyadic ideal index'
    )
    require(math.gcd(AI, a) == 1, 'ideal index coprime to multiplier')
    require(
        K <= vp(NB, 2) <= 2 * d + (-169 * h * h + 86 * h + 599 + 19) // 20 <= K + 4,
        'bounded dyadic constant-supplier excess',
    )
    require(vp(NB, a) == 2 * h + 1, 'sampled prime-multiplier order')
    if verify_index:
        record, basis, Kmin = data(h, a, eta, raw=True)
        Jmin = abs(int(fmpz_mat(basis).det()))
        J = Jmin * 2 ** (2 * (K - Kmin))
        require(
            (lead_factor * AI * NB) % J == 0, 'complete actual-image upper divisibility'
        )
        for j, Aj in enumerate(WAs):
            adj = inv(Aj) * norms[j]
            require(
                all(c.q == 1 for c in adj), 'integral multiplication adjugate input'
            )
            require(
                mul(adj, fd[j][0]) == fmpq(norms[j]) / sA,
                'adjugate produces rational leading source',
            )
    if a == 3:
        n = 2 * h
        G = 1
        for L in range(1, n + 1):
            G *= (
                math.gcd(a ** (9 * L) - 1, 2 ** (9 * L) - 1)
                * math.gcd(a ** (15 * L) - 1, 2 ** (15 * L) - 1)
            ) ** (n // L)
        B5 = 20 * (n // 4 + vp(math.factorial(n // 4), 5))
        upper = 5**B5 * math.factorial(n) ** 20 * G**40
        require(
            upper % (AI // (AI & -AI)) == 0,
            'full multiplicity divisor at all odd primes',
        )
    return dict(
        h=h,
        a=a,
        eta=eta,
        K=K,
        index_upper_log=math.log2(lead_factor * AI * NB),
        source_ideal_log=math.log2(AI),
        v2_constant=vp(NB, 2),
    )


def least_orders(h, a, eta):
    fd = field_data(h, 2, 4 * h + 4, a, eta)
    av = [v20(fd[j][0]) for j in range(3)]
    require(
        av == [-(234 * h * h + 804 * h) - 13 * j * (j + 1) for j in range(3)],
        'three exact least source orders',
    )
    W = mul(fd[1][0], fd[2][1]) - mul(fd[2][0], fd[1][1])
    require(v20(W) == -169 * h * h + 86 * h + 599, 'unique least W12 order')


def collision_counterexample(h):
    def norm(x):
        return fmpq_mat(
            [[mul(monomial(e), x)[k] for k in range(20)] for e in range(20)]
        ).det()

    def strip(n):
        n = abs(int(n))
        return n // 2 ** vp(n, 2) // 3 ** vp(n, 3)

    fd = field_data(h, 2, 4 * h + 4, 3, 1)
    W = mul(fd[0][0], fd[1][1]) - mul(fd[1][0], fd[0][1])
    dw = strip(norm(W).p)
    df = strip(norm(determinant(full_sources(h, 4 * h + 4, 3))).p)
    rest = dw
    while True:
        g = math.gcd(rest, df)
        if g == 1:
            break
        rest //= g
    require(
        rest > 1 and math.gcd(rest, df) == 1,
        'Wronskian has a prime outside collision factors and 2a',
    )
    expected = {1: 1113, 2: 2015, 4: 4595}
    require(rest.bit_length() == expected[h], 'exact specified counterexample scope')
    return dict(h=h, outside_bits=rest.bit_length())
