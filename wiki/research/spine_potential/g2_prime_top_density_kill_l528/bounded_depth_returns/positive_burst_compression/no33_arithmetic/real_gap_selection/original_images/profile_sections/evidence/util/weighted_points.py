"""Exact profile-lattice construction and checks; reductions are upper bounds."""

from __future__ import annotations
import contextlib
import io
import json
import math
import sys
from pathlib import Path
from fractions import Fraction
from flint import fmpq_mat, nmod_mat
from common import (
    ASSETS,
    OUTPUT,
    P,
    Pricer,
    fmpz_mat,
    l1,
    phi_bits,
    poly_kernel_ok,
    window_ok,
    system,
    require,
    credit,
    tail_cert,
    bits_for,
    from_vector,
    reduce_affine,
    encode,
    prefix_data,
    el,
)

HERE = ASSETS


def digits(z, w, b=9):
    """b^w P(8/b)=z, l1 <= |z|/b^w + (b+7)w/2 for b=9,25."""
    require(b in (9, 25), "Supported native specialization")
    if w == 0:
        return P([z])
    zz = int(z)
    out = []
    for rem in range(w, 0, -1):
        den = b**rem
        residue = zz % 8
        # Nearest integer in the residue class to zz/den, exact arithmetic.
        kk = (2 * (zz - residue * den) + 8 * den) // (16 * den)
        a = residue + 8 * kk
        require(abs(zz - a * den) <= 4 * den, "Balanced digit residue")
        out.append(a)
        require((zz - a * den) % 8 == 0, "Integral digit carry")
        zz = (zz - a * den) // 8
    out.append(zz)
    pp = P(out)
    require(
        sum(int(pp[j]) * 8**j * b ** (w - j) for j in range(w + 1)) == z,
        "Exact bounded-digit specialization",
    )
    bound = (b + 7) // 2
    require(
        sum(abs(x) for x in out) * b**w <= abs(z) + bound * w * b**w, "Digit l1 price"
    )
    require(
        all(abs(x) <= bound for x in out[1:-1]) and abs(out[-1]) <= (b - 1) // 2,
        "All later digits bounded",
    )
    return pp


def point_matrix(n, bits, b=9):
    ph = phi_bits(n, bits)
    o = [n * n - k * k // 4 for k in range(2 * n + 1)]
    s = [(4 * n * n + 4 * n * k - 3 * k * k) // 4 for k in range(2 * n + 1)]
    lows = [min(o[k] + ph[i - k] for k in range(2 * n + 1)) for i in range(1, n + 1)]
    highs = [max(s[k] + ph[i - k] for k in range(2 * n + 1)) for i in range(1, n + 1)]
    A = fmpz_mat(
        [
            [
                8 ** (o[k] + ph[i - k] - lows[i - 1])
                * b ** (highs[i - 1] - s[k] - ph[i - k])
                for k in range(2 * n + 1)
            ]
            for i in range(1, n + 1)
        ]
    )
    return A, o, s


def tail_cert_base(n, bits, rv, base):
    """Native first omitted term, after all n native evaluated vanishings."""

    def v2(x):
        x = abs(int(x))
        return (x & -x).bit_length() - 1 if x else math.inf

    M = 8 * n
    m0 = 9 * n + 1
    m1 = m0 + 1
    C = prefix_data(bits)
    ex = {
        k: M * k + (m0 - k) * (m0 - k - 1) // 2 + C[m0 - k]
        for k, r in enumerate(rv)
        if r
    }
    top = max(ex.values())
    num = sum(rv[k] * 8 ** ex[k] * base ** (2 * (top - ex[k])) for k in ex)
    first = v2(num) + 7 * m0
    later = min(
        v2(rv[k]) + 3 * M * k + 3 * ((m1 - k) * (m1 - k - 1) // 2 + C[m1 - k]) + 7 * m1
        for k in ex
    )
    return first, later


def native_credit(n, t, base):
    logb = math.log2(base)
    return (
        (118.5 - 66 * logb) * n * n
        + (73.5 - 46 * logb) * n
        + 7
        - math.log2(5)
        - 2 * t * logb
    )


def profile_pair(pr, R, base):
    D = max(max(p.degree() for p in R), pr.t)
    E, V, Ac, Bc = pr.cols[base]
    rv = pr.rv(R, base, D)
    A = sum(rv[k] * Ac[k] for k in range(2 * pr.n + 1))
    B = sum(rv[k] * Bc[k] for k in range(2 * pr.n + 1))
    div = base ** (2 * D - 2 * pr.t)
    require(A % div == 0 and B % div == 0, "Full native profile integrality")
    A //= div
    B //= div
    require(
        max(abs(A), abs(B)) * base ** (2 * pr.n * pr.n)
        <= 5 * l1(R) * base ** (E + 2 * pr.t) * 8 ** (pr.n * pr.n),
        "Full native profile price",
    )
    return A, B


def run(name, n, t, base=3):
    bits = bits_for(n, name)
    b = base * base
    A, o, s = point_matrix(n, bits, b)
    H, U = A.transpose().hnf(transform=True)
    require(U * A.transpose() == H and abs(U.det()) == 1, "Complete point-kernel HNF")
    null = [i for i in range(H.nrows()) if not any(H[i, j] for j in range(H.ncols()))]
    K = fmpz_mat([[U[i, j] for j in range(U.ncols())] for i in null])
    require(
        K.nrows() == n + 1 and A * K.transpose() == fmpz_mat(n, n + 1),
        "Full point kernel",
    )
    widths = [s[k] - o[k] + t for k in range(2 * n + 1)]
    top = max(widths)
    scale = [b ** (top - w) for w in widths]
    W = fmpz_mat(
        [[K[i, k] * scale[k] for k in range(K.ncols())] for i in range(K.nrows())]
    )
    LR, LT = W.lll(transform=True)
    require(LT * W == LR and abs(LT.det()) == 1, "Weighted point lattice LLL")
    Z = LT * K
    require(
        all(
            LR[i, k] == Z[i, k] * scale[k]
            for i in range(Z.nrows())
            for k in range(Z.ncols())
        ),
        "All scaled point rows retained",
    )
    pr = Pricer(n, t, bits)
    rows = []
    pairs = []
    meta = []
    for i in range(Z.nrows()):
        R = []
        for k in range(2 * n + 1):
            pp = digits(int(Z[i, k]), widths[k], b)
            R.append(P([0] * o[k] + list(pp.coeffs())))
        require(window_ok(n, t, R), "Every profile coefficient window")
        D = max(p.degree() for p in R)
        rv = pr.rv(R, base, D)
        for k in range(2 * n + 1):
            require(
                rv[k] * b ** (s[k] + t) == 8 ** o[k] * int(Z[i, k]) * b**D,
                "Complete integral point preimage",
            )
        require(
            A * fmpz_mat([[Z[i, k]] for k in range(Z.ncols())]) == fmpz_mat(n, 1),
            "All n evaluated equations",
        )
        pair = profile_pair(pr, R, base)
        tc = tail_cert_base(n, bits, rv, base)
        F = max(Fraction(abs(int(Z[i, k])), b ** widths[k]) for k in range(2 * n + 1))
        E = pr.cols[base][0]
        require(
            max(abs(x) for x in pair) * base ** (2 * n * n) * F.denominator
            <= 5 * F.numerator * base ** (E + 2 * t) * 8 ** (n * n),
            "Direct evaluated price",
        )
        m = dict(
            H=l1(R),
            H_bits=math.log2(l1(R)),
            profile_surplus=native_credit(n, t, base) - math.log2(l1(R)),
            F=[F.numerator, F.denominator],
            F_bits=math.log2(F.numerator) - math.log2(F.denominator),
            polynomial_kernel=poly_kernel_ok(n, phi_bits(n, bits), R),
            certified=bool(tc and tc[0] < tc[1]),
            native_surplus=pr.native(R, base)[2],
        )
        rows.append(R)
        pairs.append(pair)
        meta.append(m)
    require(fmpz_mat(pairs).rank() == 2, "Full original image rank two")
    order = sorted(range(len(rows)), key=lambda i: meta[i]["H"])
    best = None
    for ii, i in enumerate(order):
        for j in order[:ii]:
            if pairs[i][0] * pairs[j][1] - pairs[i][1] * pairs[j][0]:
                best = (j, i)
                break
        if best:
            break
    require(best is not None, "Explicit independent original pair")
    point_order = sorted(range(len(rows)), key=lambda i: Fraction(*meta[i]["F"]))
    point_best = None
    for ii, i in enumerate(point_order):
        for j in point_order[:ii]:
            if pairs[i][0] * pairs[j][1] - pairs[i][1] * pairs[j][0]:
                point_best = (j, i)
                break
        if point_best:
            break
    require(point_best is not None, "Explicit useful weighted pair")
    rec = dict(
        word=name,
        n=n,
        t=t,
        base=base,
        point_rank=n + 1,
        original_rank=2,
        max_H_bits=max(m["H_bits"] for m in meta),
        min_H_bits=min(m["H_bits"] for m in meta),
        credit=native_credit(n, t, base),
        best_pair=list(best),
        best_pair_bits=[meta[i]["H_bits"] for i in best],
        best_pair_surplus=[meta[i]["profile_surplus"] for i in best],
        best_pair_native=[meta[i]["native_surplus"] for i in best],
        weighted_best_pair=list(point_best),
        weighted_best_pair_bits=[meta[i]["F_bits"] for i in point_best],
        polynomial_rows=sum(m["polynomial_kernel"] for m in meta),
    )
    data = dict(
        rec,
        prefix=bits,
        point_rows=[[int(Z[i, k]) for k in range(Z.ncols())] for i in range(Z.nrows())],
        rows=[encode(R) for R in rows],
        metadata=meta,
        originals=[list(pair) for pair in pairs],
    )
    tag = "" if base == 3 else str(base)
    (OUTPUT / f"point{tag}_{name}_{n}_{t}.json").write_text(json.dumps(data))
    print(json.dumps(rec), flush=True)


if __name__ == "__main__":
    for spec in sys.argv[1:]:
        fields = spec.split(":")
        name, ns, ts = fields[:3]
        base = int(fields[3]) if len(fields) == 4 else 3
        for n in map(int, ns.split(",")):
            for t in map(int, ts.split(",")):
                run(name, n, t, base)
