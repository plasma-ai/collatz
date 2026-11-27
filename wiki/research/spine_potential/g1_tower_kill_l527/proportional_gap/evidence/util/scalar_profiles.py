"""Actual scalar quotients; floating proposals are checked with exact Gram arithmetic."""

from __future__ import annotations

import json
import math
import sys
import time

import mpmath as mp
from flint import fmpq, fmpq_mat, fmpz_mat

from util import scalar_common as Q
from util.asymmetric_transfer import scale


def rows(M):
    return [[M[i, j] for j in range(M.ncols())] for i in range(M.nrows())]


def nzhnf(M):
    H = M.hnf()
    return fmpz_mat([r for r in rows(H) if any(r)])


def kernel(M):
    H, T = M.hnf(transform=True)
    if not (T * M == H and abs(T.det()) == 1):
        raise ValueError('exact scalar obligation: T * M == H and abs(T.det()) == 1')
    return fmpz_mat([rows(T)[i] for i in range(H.nrows()) if not any(rows(H)[i])])


def profile(G, label):
    r = G.nrows()
    mean = Q.log2q(G.det()) / (2 * r)
    U = fmpz_mat(r, r, [int(i == j) for i in range(r) for j in range(r)])
    for it in range(7):
        dl = [Q.log2q(G[i, i]) / 2 for i in range(r)]
        print(
            label,
            it,
            round(mean, 3),
            round(min(dl), 3),
            round(max(dl), 3),
            file=sys.stderr,
            flush=True,
        )
        if max(dl) < mean + 7 and it > 0:
            break
        sh = int(max(dl) - 2 * mean + 100)
        mp.mp.dps = int(0.7 * r * max(max(dl) - mean, 10)) + int(abs(max(dl)) / 3) + 450
        gm = mp.matrix([[mp.mpf(int(x.p)) / int(x.q) for x in row] for row in rows(G)])
        ch = mp.cholesky(gm)
        zz = fmpz_mat(
            [
                [int(mp.nint(ch[i, j] * mp.mpf(2) ** sh)) for j in range(r)]
                for i in range(r)
            ]
        )
        _, T = zz.lll(transform=True)
        if not abs(T.det()) == 1:
            raise ValueError('exact scalar obligation: abs(T.det()) == 1')
        U = T * U
        G = fmpq_mat(T) * G * fmpq_mat(T.transpose())
    dl = [Q.log2q(G[i, i]) / 2 for i in range(r)]
    invG = G.inv()
    lb = -Q.log2q(sum((invG[i, i] for i in range(r)))) / 2
    return (
        dict(
            rank=r,
            mean=mean,
            lower_first=lb,
            upper_last=max(dl),
            diag_min=min(dl),
            diag_max=max(dl),
        ),
        G,
        U,
    )


def build(h, a=3, eta=1, safe=False):
    m = 18 * h // 5
    D = h // 6
    k = m + h + 1
    fs = []
    ratios = []
    for delta in range(-D, D + 2):
        A, C, bs, _ = Q.forms(h, m, delta, a, eta)
        _, psc = Q.primitive([A, C])
        ssc = scale(h, m, delta, a)
        ratios.append(str(ssc / psc))
        sc = ssc if safe else psc
        A *= sc
        C *= sc
        if not all((c.q == 1 for x in (A, C) for c in Q.coords(x))):
            raise ValueError(
                'exact scalar obligation: all((c.q == 1 for x in (A, C) for c in Q.coords(x)))'
            )
        X = max((abs(int(c)) for x in (A, C) for c in Q.coords(x))).bit_length()
        V = 26 * (k * (k - 1) // 2 - 2 * h * k) + 275 * (k - 2 * h) - 200
        V += 20 * (Q.vp_int(sc.p, 2) - Q.vp_int(sc.q, 2))
        fs.append((A, C, V, X))
    X0 = min((x[3] for x in fs))
    n = 20 * len(fs)
    wt = [1 << fs[i // 20][3] - X0 for i in range(n)]
    phi = fmpz_mat(
        [
            [int(c) for x in (A, C) for c in Q.coords(Q.mul(Q.monomial(j), x))]
            for A, C, _, _ in fs
            for j in range(20)
        ]
    )
    B40 = nzhnf(phi)
    if not B40.nrows() == 40:
        raise ValueError('exact scalar obligation: B40.nrows() == 40')

    def elem(row, off=0):
        return sum((fmpq(row[off + j]) * Q.monomial(j) for j in range(20)), Q.ZERO)

    er = [3, 8, 11, 15, 16]
    ew = [1, 2, 2, 2, 2]
    cons = fmpz_mat(
        [
            [
                int(
                    Q.project(Q.mul(elem(row), Q.monomial(e)))
                    - w * Q.project(elem(row))
                )
                for e, w in zip(er, ew)
            ]
            for row in rows(B40)
        ]
    )
    K = kernel(cons)
    if not K.nrows() == 35:
        raise ValueError('exact scalar obligation: K.nrows() == 35')
    B = K * B40
    wp = fmpq_mat([[fmpq(phi[i, j], wt[i]) for j in range(40)] for i in range(n)])
    M = wp.transpose() * wp
    G = fmpq_mat(B) * M.solve(fmpq_mat(B.transpose()))
    O = fmpz_mat(
        [[int(Q.project(elem(row))), int(Q.project(elem(row, 20)))] for row in rows(B)]
    )
    B2 = nzhnf(O)
    if not B2.nrows() == 2:
        raise ValueError('exact scalar obligation: B2.nrows() == 2')
    M2 = fmpq_mat(O.transpose()) * G.solve(fmpq_mat(O))
    G2 = fmpq_mat(B2) * M2.inv() * fmpq_mat(B2.transpose())
    K0 = kernel(fmpz_mat([row[:20] for row in rows(B)]))
    B0 = K0 * B
    G0 = fmpq_mat(K0) * G * fmpq_mat(K0.transpose())
    return locals()


def main(h, a, eta, safe=False):
    begin = time.monotonic()
    s = build(h, a, eta, safe)
    G = s['G']
    G2 = s['G2']
    G0 = s['G0']
    p, Gr, U = profile(G, 'Q35')
    pd, _, _ = profile(Gr.inv(), 'D35')
    p2, G2r, U2 = profile(G2, 'Q2')
    pd2, _, _ = profile(G2r.inv(), 'pencil')
    p0, _, _ = profile(G0, 'Q0')
    B = U * s['B']
    O = U * s['O']
    B2 = U2 * s['B2']
    precision = max(4096, max((f[2] for f in s['fs'])) // 20 + 1000)
    rho = Q.bank(a, eta, 10, precision)

    def outdata(O):
        out = []
        for row in rows(O):
            c1, c0 = map(int, row)
            g = math.gcd(c1, c0)
            if not g:
                out.append(None)
                continue
            n1, n0 = (c1 // g, c0 // g)
            e = (n1 * rho - n0) % (1 << precision)
            if not e:
                raise ValueError('exact scalar obligation: e')
            v = Q.vp_int(e, 2)
            H = (abs(n1) + abs(n0)).bit_length()
            out.append(
                [
                    v,
                    H,
                    v - H,
                    Q.vp_int(c1, a) if c1 else None,
                    Q.vp_int(c0, a) if c0 else None,
                ]
            )
        return out

    crows = [row[20:] for row in rows(s['B0'])]
    C0 = nzhnf(fmpz_mat(crows))
    if not C0.nrows() == 20:
        raise ValueError('exact scalar obligation: C0.nrows() == 20')
    idx = abs(int(C0.det()))
    n2 = Q.vp_int(idx, 2)
    na = Q.vp_int(idx, a)
    Pi = Q.ONE
    for j in range(1, h - h // 6):
        Pi = Q.mul(Pi, a**j * Q.ONE - Q.monomial(26 * j))
    den = math.lcm(
        *(
            int(c.q)
            for row in crows
            for c in Q.coords(
                Q.mul(
                    sum((fmpq(row[j]) * Q.monomial(j) for j in range(20)), Q.ZERO),
                    Q.inv(Pi),
                )
            )
        )
    )
    pi_matrix = fmpz_mat(
        [[int(c) for c in Q.coords(Q.mul(Q.monomial(j), Pi))] for j in range(20)]
    )
    residual = fmpq(idx, 2**n2 * a**na * abs(int(pi_matrix.det())))
    output = dict(
        h=h,
        a=a,
        eta=eta,
        safe=safe,
        X0=s['X0'],
        Vmin=min((f[2] for f in s['fs'])) / 20,
        safe_to_primitive=s['ratios'],
        Q35=p,
        dual35=pd,
        Q2=p2,
        pencil=pd2,
        Q0=p0,
        C0_index_log2=Q.bigl2(idx),
        C0_two_order=n2,
        C0_a_order=na,
        C0_away_log2=Q.bigl2(idx) - n2 - na * math.log2(a),
        Pi_division_denominator=str(den),
        outputs35=outdata(O),
        outputs2=outdata(B2),
        seconds=time.monotonic() - begin,
    )
    output['C0_residual'] = str(residual)
    if a == 3 and h in (6, 12):
        expected = fmpq(5**4 * 7**2, 19**4) if h == 6 else fmpq(5**4 * 7**9 * 23, 19**4)
        if residual != expected:
            raise ValueError('exact A-null residual content')
    keep = {
        k: s[k]
        for k in (
            'fs',
            'wt',
            'phi',
            'B',
            'M',
            'G',
            'O',
            'B2',
            'M2',
            'G2',
            'B0',
            'G0',
            'ratios',
            'X0',
        )
    }
    keep.update(Bred=B, Gred=Gr, Ored=O, B2red=B2, G2red=G2r)
    print(json.dumps(output), flush=True)
    return (output, keep)
