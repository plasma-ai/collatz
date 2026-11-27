"""Replay finite combined-source Pade inputs before descent.

All lattice coordinates are the coefficients of A, never its affine image.
Exact full-field tail equations and five descent equations are imposed.
"""

from __future__ import annotations

import json
import math
import time
from pathlib import Path

from flint import fmpq, fmpq_poly, fmpz_mat

from .core import bank, evalmod, vp
from .exact import require
from .field_descent import ONE, ZERO, monomial, mul, project, v20

E = [3, 8, 11, 15, 16]
PI = {3: 1, 8: 2, 11: 2, 15: 2, 16: 2}


def run(N, m, a=3, eta=1, slack=1):
    start = time.monotonic()
    degree = N + slack
    dim = 20 * (degree + 1)
    require(m >= degree, 'Exact obligation: m >= degree')

    def term(k):
        if k == 0:
            return ONE * fmpq(eta, a**10)
        return (
            monomial(13 * k * k + 282 * k, a ** (k * (k + 21) // 2 + 10))
            * eta
            * (1 - fmpq(a, 2) ** (k + 10))
        )

    w = [term(k) for k in range(m + N + 3)]
    partial = [ZERO]
    for v in w:
        partial.append(partial[-1] + v)
    cols = []
    outs = []
    for i in range(degree + 1):
        for e in range(20):
            te = monomial(e)
            col = []
            for k in range(m + 1, m + N + 1):
                v = mul(te, w[k - i])
                col.extend(v[j] for j in range(20))
            col.extend(project(mul(te, monomial(f))) - PI[f] * project(te) for f in E)
            cols.append(col)
            outs.append((project(te), -project(mul(te, partial[m - i + 1]))))
    equations = []
    for j in range(len(cols[0])):
        row = [cols[i][j] for i in range(dim)]
        if not any(row):
            continue
        den = math.lcm(*(int(x.q) for x in row))
        ir = [int(x * den) for x in row]
        g = math.gcd(*ir)
        equations.append([v // g for v in ir])
    mat = fmpz_mat(
        [[equations[j][i] for j in range(len(equations))] for i in range(dim)]
    )
    # Replay explicit integer preimages, not the expensive discovery reduction.
    # They span the rational kernel; no shortest-vector or saturation assertion
    # is inferred from this finite set.
    witness = (
        Path(__file__).resolve().parents[1]
        / 'assets'
        / f'coupled_preimages_n{N}_a{a}.json'
    )
    data = json.loads(witness.read_text())
    require((data['N'], data['m'], data['a']) == (N, m, a), 'coupled input domain')
    coefficients = data['coefficients']
    require(
        len(coefficients) == 35
        and all(
            len(row) == dim and all(type(x) is int for x in row) for row in coefficients
        ),
        'complete coupled integer inputs',
    )
    red = fmpz_mat(coefficients)
    require(
        dim - mat.rank() == 35 and red.rank() == 35,
        'exact coupled rational kernel rank',
    )
    require(
        red * mat == fmpz_mat(35, len(equations)),
        'every full-source and descent constraint',
    )
    gram = red * red.transpose()
    logcov = math.log2(abs(int(gram.det()))) / 2
    D = math.lcm(*(int(v.q) for row in outs for v in row))
    rho = bank(a, eta, 10, 20000)
    mod = 1 << 20000
    records = []
    for j in range(red.nrows()):
        coeff = [int(red[j, k]) for k in range(dim)]
        A = [fmpq_poly(coeff[20 * i : 20 * (i + 1)]) for i in range(degree + 1)]
        mu = sum((outs[k][0] * coeff[k] for k in range(dim)), fmpq(0))
        const = sum((outs[k][1] * coeff[k] for k in range(dim)), fmpq(0))
        c1, c0 = (int(mu * D), int(const * D))
        if not c1 and (not c0):
            continue
        k = m + N + 1
        tail = min(
            v20(A[i]) + 13 * (k - i) ** 2 + 262 * (k - i) - 200
            for i in range(degree + 1)
            if A[i]
        )
        K = vp(D, 2) - -(tail - 3) // 20
        ct = math.gcd(c1, c0)
        c1 //= ct
        c0 //= ct
        K -= vp(ct, 2)
        height = (abs(c0) + abs(c1)).bit_length()
        val = evalmod([c0, c1], rho, mod)
        obs = vp(val, 2)
        require(obs >= K and obs < 20000, 'Exact obligation: obs >= K and obs < 20000')
        records.append(
            dict(
                preimage_bits=max(abs(x) for x in coeff).bit_length(),
                K=K,
                H=height,
                margin=K - height,
                obs=obs,
                escape=c1 % a == 0 and c0 % a != 0,
                c1_order=vp(c1, a),
                c0_residue=c0 % a,
            )
        )
    rec = dict(
        N=N,
        m=m,
        degree=degree,
        a=a,
        eta=eta,
        rank=red.nrows(),
        log2covol=round(logcov, 2),
        mean_bits=round(logcov / red.nrows(), 2),
        den_bits=D.bit_length(),
        best=sorted(records, key=lambda x: -x['margin'])[:3],
        seconds=round(time.monotonic() - start, 2),
    )
    print(json.dumps(rec), flush=True)
    return rec
