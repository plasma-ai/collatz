"""Exact source clocks and separate raw-chart Hankel polynomials.

For a word given as blocks (d_j, g_j): d_j steps R->aR/2, then g_j steps
R->(R+1)/2. Anchor j is the start of block j, with R_j(X) =
(a^O_j X + v_j)/2^t_j affine in the bank X. D_n(X) = det(R_(i+j+s)(X)),
cleared to a primitive integer polynomial P_n. Records exact
V_n = v2(P_n(beta)), H_n = bitlength ||P_n||_1, deg, margin (V-H)/deg.
For an actual seed M the lemma forces 2^V <= ||P||_1 M^deg.
"""

from support import check
import json
import math
import sys
from fractions import Fraction as F


def word_data(blocks, a):
    t, O, v = 0, 0, 0
    anchors, parities = [], []
    for d, g in blocks:
        anchors.append((t, O, v))
        for _ in range(d):
            parities.append(0)
            v *= a
            O += 1
            t += 1
        for _ in range(g):
            parities.append(1)
            v += 1 << t
            t += 1
    return anchors, parities, t


def seed_mod(parities, a):
    # beta mod 2^T from required parities of R_t = (a^O beta + v_t)/2^t
    b, t, O, v = 0, 0, 0, 0
    for p in parities:
        num = pow(a, O) * b + v
        check(num % (1 << t) == 0, "num % (1 << t) == 0")
        cur = (num >> t) & 1
        if cur != p:
            b += 1 << t
        if p == 0:
            v *= a
            O += 1
        else:
            v += 1 << t
        t += 1
    return b, t


def det_frac(M):
    n = len(M)
    A = [row[:] for row in M]
    det = F(1)
    for c in range(n):
        piv = next((r for r in range(c, n) if A[r][c] != 0), None)
        if piv is None:
            return F(0)
        if piv != c:
            A[c], A[piv] = A[piv], A[c]
            det = -det
        det *= A[c][c]
        inv = 1 / A[c][c]
        for r in range(c + 1, n):
            if A[r][c]:
                f = A[r][c] * inv
                A[r] = [x - f * y for x, y in zip(A[r], A[c])]
    return det


def interp(xs, ys):
    n = len(xs)
    coeffs = [F(0)] * n
    for i in range(n):
        basis = [F(1)]
        den = F(1)
        for j in range(n):
            if j == i:
                continue
            basis = [F(0)] + basis
            for k in range(len(basis) - 1):
                basis[k] -= xs[j] * basis[k + 1]
            den *= xs[i] - xs[j]
        for k in range(n):
            coeffs[k] += ys[i] * basis[k] / den
    return coeffs


def v2(x):
    return (x & -x).bit_length() - 1


def hankel_poly(anchors, a, n, s):
    seq = [(F(pow(a, O), 1 << t), F(v, 1 << t)) for t, O, v in anchors]
    xs = list(range(n + 1))
    ys = []
    for x in xs:
        M = [
            [seq[i + j + s][0] * x + seq[i + j + s][1] for j in range(n)]
            for i in range(n)
        ]
        ys.append(det_frac(M))
    c = interp([F(x) for x in xs], ys)
    while len(c) > 1 and c[-1] == 0:
        c.pop()
    if all(x == 0 for x in c):
        return None
    L = 1
    for x in c:
        L = L * x.denominator // math.gcd(L, x.denominator)
    ints = [int(x * L) for x in c]
    g = 0
    for x in ints:
        g = math.gcd(g, x)
    return [x // g for x in ints]


def evaluate(P, b, T, M):
    deg = len(P) - 1
    H = sum(abs(x) for x in P).bit_length()
    mod = 1 << T
    val = sum(c * pow(b, k, mod) for k, c in enumerate(P)) % mod
    V = v2(val) if val else None
    out = {"deg": deg, "H": H, "V": V, "V_exact": val != 0, "T": T}
    if V is not None and deg > 0:
        out["margin"] = (V - H) / deg
    if M is not None:
        PM = sum(c * M**k for k, c in enumerate(P))
        out["PM_nonzero"] = PM != 0
        if PM:
            out["V_at_M"] = v2(abs(PM))
            out["ceiling_ok"] = (1 << out["V_at_M"]) <= sum(abs(x) for x in P) * M**deg
    return out


def actual_blocks(M, a, nblocks):
    R, blocks = M, []
    while len(blocks) < nblocks:
        d = v2(R)
        if d == 0:
            raise ValueError("anchor expected")
        R >>= d
        R *= a**d
        g = 0
        while R % 2 == 1:
            R = (R + 1) // 2
            g += 1
        blocks.append((d, g))
    return blocks


def balanced_blocks(a, nblocks):
    # L3375 clock: d_j = 2+floor(log2(j)/2), t_j = ceil(log2(a^O_j j))
    blocks, O = [], 0
    ts = []
    for j in range(1, nblocks + 2):
        val = a**O * j
        tj = (val - 1).bit_length() if val > 1 else 0
        ts.append(tj)
        d = 2 + (j.bit_length() - 1) // 2
        blocks.append([d, None])
        O += d
    for j in range(nblocks):
        blocks[j][1] = ts[j + 1] - ts[j] - blocks[j][0]
        check(blocks[j][1] >= 1, "blocks[j][1] >= 1")
    return [tuple(b) for b in blocks[:nblocks]]


def tape_blocks(d, nblocks):
    return [(d + -(-j // 3), 1) for j in range(nblocks)]


def run(name, blocks, a, M, nmax, shifts, beta_blocks=None):
    anchors, parities, T = word_data(blocks, a)
    _, par_long, _ = word_data(beta_blocks or blocks, a)
    b, T2 = seed_mod(par_long, a)
    if M is not None:
        check(b == M % (1 << T2), "b == M % (1 << T2)")
    rows = []
    for s in shifts:
        for n in range(1, nmax + 1):
            if 2 * n - 1 + s > len(anchors):
                break
            P = hankel_poly(anchors, a, n, s)
            if P is None:
                rows.append({"n": n, "s": s, "zero": True})
                continue
            r = evaluate(P, b, T2, M)
            r.update({"n": n, "s": s})
            rows.append(r)
    return {"name": name, "a": a, "M": M, "blocks": blocks[:12], "rows": rows}


def random_blocks(seed, nblocks, a):
    import random

    rng = random.Random(seed)
    return [
        (2 + (j + 1).bit_length() - 1, rng.choice((1, 1, 2, 3))) for j in range(nblocks)
    ]
