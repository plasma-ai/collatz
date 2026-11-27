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


def bits_for_test(n, name):
    if name == "edgeL":
        return [int(j == 6 * n + 1) for j in range(9 * n + 2)]
    return bits_for(n, name)


def matrows(rows, coords):
    return fmpz_mat([[int(R[k][e]) for k, e in coords] for R in rows])


def save(name, data):
    (OUTPUT / name).write_text(json.dumps(data))


def weighted(name, n, t, j):
    bits = bits_for_test(n, name)
    ph = phi_bits(n, bits)
    principal = ph[1 - n] + bits[7 * n]
    level = principal + j
    old = el.system

    def constrained(n, ph, t):
        coords, eq = old(n, ph, t)
        for i, (k, e) in enumerate(coords):
            if e + ph[n + 1 - k] < level:
                eq[("tail_floor", k, e)] = 1 << i
        return coords, eq

    el.system = constrained
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            info, rows = el.eliminate(n, bits, t)
    finally:
        el.system = old
    coords, _ = system(n, ph, t)
    vals = [
        sum(
            int(R[k][level - ph[n + 1 - k]])
            for k in range(2 * n + 1)
            if level >= ph[n + 1 - k]
        )
        for R in rows
    ]
    g = math.gcd(*vals)
    rec = dict(
        word=name,
        n=n,
        t=t,
        j=j,
        level=level,
        dim=len(rows),
        content=g,
        credit=credit(n, t),
    )
    if not g:
        print(json.dumps(rec), flush=True)
        save(f"weighted_{name}_{n}_{t}_{j}.json", dict(rec, prefix=bits))
        return
    L = matrows(rows, coords)
    H, U = fmpz_mat([[x] for x in vals]).hnf(transform=True)
    require(
        abs(U.det()) == 1 and U * fmpz_mat([[x] for x in vals]) == H,
        "Integral character HNF",
    )
    hit = [i for i in range(H.nrows()) if H[i, 0]]
    require(len(hit) == 1 and abs(int(H[hit[0], 0])) == g, "Character content")
    UL = U * L
    h = hit[0]
    r = fmpz_mat([[UL[h, k] for k in range(UL.ncols())]])
    K = (
        fmpz_mat(
            [[UL[i, k] for k in range(UL.ncols())] for i in range(UL.nrows()) if i != h]
        )
        if len(rows) > 1
        else fmpz_mat(0, UL.ncols())
    )
    exact = reduce_affine(r, K)
    even = fmpz_mat(
        [[2 * r[0, k] for k in range(r.ncols())]]
        + [[K[i, k] for k in range(K.ncols())] for i in range(K.nrows())]
    )
    odd = reduce_affine(r, even)
    pr = Pricer(n, t, bits)
    out = []
    qualifying = [i for i, v in enumerate(vals) if (v // g) % 2]
    best = min(qualifying, key=lambda i: l1(rows[i]))
    for label, v in [
        ("content", exact),
        ("parity", odd),
        ("basis_odd", fmpz_mat([[L[best, k] for k in range(L.ncols())]])),
    ]:
        R = from_vector(v, coords, n)
        require(
            poly_kernel_ok(n, ph, R) and window_ok(n, t, R),
            "Complete profile equations",
        )
        require(
            all(
                not p[e]
                for k, p in enumerate(R)
                for e in range(p.degree() + 1)
                if e + ph[n + 1 - k] < level
            ),
            "Termwise floor",
        )
        chi = sum(
            int(R[k][level - ph[n + 1 - k]])
            for k in range(2 * n + 1)
            if level >= ph[n + 1 - k]
        )
        require(chi % g == 0 and (chi // g) % 2, "Odd character coset")
        D = max(p.degree() for p in R)
        cert = tail_cert(n, bits, R, pr.rv(R, 3, D))
        A, B = pr.profile_pair(R)
        out.append(
            dict(
                label=label,
                H=l1(R),
                bits=math.log2(l1(R)),
                chi=chi,
                v2chi=(abs(chi) & -abs(chi)).bit_length() - 1,
                tail_excess=cert[0] - cert[2],
                certified=cert[0] < cert[1],
                native3=pr.native(R, 3)[2],
                native5=pr.native(R, 5)[2],
                originals=[A, B],
                row=encode(R),
            )
        )
    save(f"weighted_{name}_{n}_{t}_{j}.json", dict(rec, prefix=bits, sections=out))
    rec["sections"] = [
        {k: v for k, v in x.items() if k not in ("row", "originals", "H", "chi")}
        for x in out
    ]
    print(json.dumps(rec), flush=True)


def jet(name, n, t):
    bits = bits_for_test(n, name)
    ph = phi_bits(n, bits)
    with contextlib.redirect_stdout(io.StringIO()):
        info, rs = el.eliminate(n, bits, t)
        prev_info, prev = el.eliminate(n, bits, t - 1)
    coords, _ = system(n, ph, t)
    L = matrows(rs, coords)
    J = fmpz_mat(
        [[int(R[k][n * n - k * k // 4]) for k in range(2 * n + 1)] for R in rs]
    )
    H, U = J.hnf(transform=True)
    require(U * J == H and abs(U.det()) == 1, "Full jet HNF")
    UL = U * L
    nz = [i for i in range(H.nrows()) if any(H[i, k] for k in range(H.ncols()))]
    zz = [i for i in range(H.nrows()) if i not in nz]
    K = fmpz_mat([[UL[i, k] for k in range(UL.ncols())] for i in zz])
    require(K.nrows() == len(prev), "Jet-kernel rank")
    K = K.lll()
    d0 = int((K * K.transpose()).det()) if len(prev) else 1
    d1 = int((L * L.transpose()).det())
    if (name, n, t) == ("expensive", 10, 2):
        require(len(prev) == 1 and len(rs) == 12, "Complete expensive fixture ranks")
        require(max(l1(R) for R in rs) < 2**44, "Complete basis below 2^44")
        require(d1 < d0 * 2**136, "Projected determinant below 2^68")
    slope = (math.log2(d1) - math.log2(d0)) / 2
    out = []
    for h in nz:
        r = fmpz_mat([[UL[h, k] for k in range(UL.ncols())]])
        v = reduce_affine(r, K)
        lower = None
        exact_sq = None
        if K.nrows() == 1:
            dot = sum(int(r[0, k]) * int(K[0, k]) for k in range(r.ncols()))
            norm = sum(int(K[0, k]) ** 2 for k in range(K.ncols()))
            a = dot // norm
            candidates = [
                sum((int(r[0, k]) - z * int(K[0, k])) ** 2 for k in range(r.ncols()))
                for z in (a, a + 1)
            ]
            exact_sq = min(candidates)
            lower = (math.log2(exact_sq) - math.log2(2 * n + 1)) / 2
        R = from_vector(v, coords, n)
        require(poly_kernel_ok(n, ph, R) and window_ok(n, t, R), "Lift equation check")
        require(
            [int(R[k][n * n - k * k // 4]) for k in range(2 * n + 1)]
            == [int(H[h, k]) for k in range(H.ncols())],
            "Complete jet preserved",
        )
        out.append(
            dict(
                jet=[int(H[h, k]) for k in range(H.ncols())],
                lift_H=l1(R),
                lift_bits=math.log2(l1(R)),
                euclidean_min_sq=exact_sq,
                H_lower_bits=lower,
                row=encode(R),
            )
        )
    rec = dict(
        word=name,
        n=n,
        t=t,
        dim=len(rs),
        previous_dim=len(prev),
        jet_rank=len(nz),
        slope=slope,
        max_basis_H_bits=max(math.log2(l1(R)) for R in rs),
        max_jet_lift_bits=max(x["lift_bits"] for x in out),
        max_certified_H_lower=max(
            (x["H_lower_bits"] for x in out if x["H_lower_bits"] is not None),
            default=None,
        ),
    )
    save(
        f"jet_{name}_{n}_{t}.json",
        dict(
            rec,
            prefix=bits,
            jets=out,
            det_gram=d1,
            previous_det_gram=d0,
            kernel_rows=[
                encode(
                    from_vector(
                        fmpz_mat([[K[i, k] for k in range(K.ncols())]]), coords, n
                    )
                )
                for i in range(K.nrows())
            ],
        ),
    )
    print(json.dumps(rec), flush=True)


def adic(name, n, t, rs):
    """Full coefficient congruences, not a formal power-series truncation."""
    bits = bits_for_test(n, name)
    ph = phi_bits(n, bits)
    with contextlib.redirect_stdout(io.StringIO()):
        info, rows = el.eliminate(n, bits, t)
    coords, _ = system(n, ph, t)
    L0 = matrows(rows, coords)
    pr = Pricer(n, t, bits)
    principal = ph[1 - n] + bits[7 * n]
    allout = []
    for rlevel in rs:
        B = 3 * principal + rlevel
        weights = [3 * (e + ph[n + 1 - k]) for k, e in coords]
        div = [2 ** max(0, B - m) for m in weights]
        L = L0
        index = 1
        for k, q in enumerate(div):
            if q == 1:
                continue
            col = fmpz_mat([[L[i, k]] for i in range(L.nrows())])
            H, U = col.hnf(transform=True)
            require(U * col == H and abs(U.det()) == 1, "Congruence HNF")
            nz = [i for i in range(H.nrows()) if H[i, 0]]
            if not nz:
                continue
            require(len(nz) == 1, "One column HNF")
            h = nz[0]
            multiplier = q // math.gcd(q, abs(int(H[h, 0])))
            if multiplier == 1:
                continue
            L = U * L
            for c in range(L.ncols()):
                L[h, c] *= multiplier
            index *= multiplier
        L = L.lll()
        require(
            all(
                int(L[i, k]) % q == 0
                for i in range(L.nrows())
                for k, q in enumerate(div)
            ),
            "Full coefficient divisibility",
        )
        chars = [
            sum(int(L[i, k]) // div[k] for k, m in enumerate(weights) if m <= B)
            for i in range(L.nrows())
        ]
        hits = [i for i, x in enumerate(chars) if x % 2]
        rec = dict(
            word=name,
            n=n,
            t=t,
            offset=rlevel,
            B=B,
            dim=L.nrows(),
            sublattice_index=index,
            odd_count=len(hits),
        )
        if hits:
            candidates = []
            for i in hits:
                R = from_vector(
                    fmpz_mat([[L[i, k] for k in range(L.ncols())]]), coords, n
                )
                candidates.append((l1(R), i, R))
            hh, i, R = min(candidates, key=lambda x: x[0])
            require(
                poly_kernel_ok(n, ph, R) and window_ok(n, t, R), "Weighted profile row"
            )
            D = max(p.degree() for p in R)
            cert = tail_cert(n, bits, R, pr.rv(R, 3, D))
            require(
                cert[0] == cert[2], "Odd weighted coefficient certifies no cancellation"
            )
            A, B0 = pr.profile_pair(R)
            rec.update(
                H=hh,
                H_bits=math.log2(hh),
                chi=chars[i],
                certified=cert[0] < cert[1],
                tail_excess=cert[0] - cert[2],
                native3=pr.native(R, 3)[2],
                native5=pr.native(R, 5)[2],
                row=encode(R),
                originals=[A, B0],
            )
        allout.append(rec)
        print(
            json.dumps(
                {
                    k: v
                    for k, v in rec.items()
                    if k not in ("row", "originals", "H", "chi")
                }
            ),
            flush=True,
        )
    save(f"adic_{name}_{n}_{t}.json", dict(prefix=bits, rows=allout))


def shift_drop(name, n, t):
    bits = bits_for_test(n, name)
    ph = phi_bits(n, bits)
    with contextlib.redirect_stdout(io.StringIO()):
        _, old = el.eliminate(n, bits, t - 1)
        _, new = el.eliminate(n, bits, t)
    coords, _ = system(n, ph, t)
    O = matrows(old, coords)
    N = matrows(new, coords)
    shifts = [[p * P([0, 1]) for p in R] for R in old]
    G = matrows(old + shifts, coords)
    HG, UG = G.hnf(transform=True)
    HN = N.hnf()
    require(UG * G == HG and abs(UG.det()) == 1, "Shift generating HNF transform")
    nz = [i for i in range(HG.nrows()) if any(HG[i, k] for k in range(HG.ncols()))]
    zz = [i for i in range(HG.nrows()) if i not in nz]
    HH = fmpz_mat([[HG[i, k] for k in range(HG.ncols())] for i in nz])
    require(HH == HN, "Shift sum is the WHOLE integral lattice: index one")
    UU = fmpz_mat([[UG[i, k] for k in range(UG.ncols())] for i in nz])
    UK = fmpz_mat([[UG[i, k] for k in range(UG.ncols())] for i in zz])
    coeff = (
        fmpq_mat(HH * HH.transpose()).solve(fmpq_mat(HH * N.transpose())).transpose()
    )
    cc = fmpz_mat(
        [[int(coeff[i, k]) for k in range(coeff.ncols())] for i in range(coeff.nrows())]
    )
    require(fmpq_mat(cc) == coeff and cc * HH == N, "Integral HNF coordinates")
    C0 = cc * UU
    reduced = []
    for i in range(C0.nrows()):
        r = fmpz_mat([[C0[i, k] for k in range(C0.ncols())]])
        reduced.append(reduce_affine(r, UK))
    C = fmpz_mat([[r[0, k] for k in range(r.ncols())] for r in reduced])
    require(C * G == N, "Explicit original/shifted-row combinations")
    dg = int((O * O.transpose()).det())
    h = max(l1(R) for R in new)
    strict = dg > ((2 * n + 1) * h * h) ** len(old)
    require(strict, "New basis upper bound below old last-minimum lower bound")
    rec = dict(
        word=name,
        n=n,
        t=t,
        old_dim=len(old),
        new_dim=len(new),
        shift_index=1,
        old_det_gram=dg,
        new_max_H=h,
        new_max_bits=math.log2(h),
        old_last_H_lower_bits=(math.log2(dg) / len(old) - math.log2(2 * n + 1)) / 2,
        strict_minimum_drop=strict,
        combination_max_l1=max(
            sum(abs(int(C[i, k])) for k in range(C.ncols())) for i in range(C.nrows())
        ),
    )
    save(
        f"shift_drop_{name}_{n}_{t}.json",
        dict(
            rec,
            prefix=bits,
            old_rows=[encode(R) for R in old],
            new_rows=[encode(R) for R in new],
            combinations=[
                [int(C[i, k]) for k in range(C.ncols())] for i in range(C.nrows())
            ],
        ),
    )
    print(json.dumps({k: v for k, v in rec.items() if k != "old_det_gram"}), flush=True)


def rank_check(name, n, t):
    bits = bits_for_test(n, name)
    with contextlib.redirect_stdout(io.StringIO()):
        info, rows = el.eliminate(n, bits, t)
    jets = [[int(R[k][n * n - k * k // 4]) for k in range(2 * n + 1)] for R in rows]
    pr = Pricer(n, t, bits)
    pairs = [list(pr.profile_pair(R)) for R in rows]
    rec = dict(
        word=name,
        n=n,
        t=t,
        dim=len(rows),
        jet_rank_Q=fmpz_mat(jets).rank(),
        jet_rank_mod2=nmod_mat(jets, 2).rank(),
        point_rank=info["point_rank"],
        original_rank=fmpz_mat(pairs).rank(),
    )
    require(
        rec["jet_rank_mod2"] < rec["point_rank"],
        "Mod-two jet certificate is not necessary",
    )
    good = next(R for R, pair in zip(rows, pairs) if pair[1])
    shifted = [p * P([0, 1]) for p in good]
    bp = Pricer(n, t + 1, bits).profile_pair(shifted)[1]
    require(not shifted[0][n * n] and bp != 0, "Zero J0 need not mean zero B")
    rec["v2_B_equals_v2_J0_counterexample"] = True
    save(
        f"rank_check_{name}_{n}_{t}.json",
        dict(rec, prefix=bits, rows=[encode(R) for R in rows]),
    )
    print(json.dumps(rec), flush=True)


def zero_control(n):
    from constant_blocks import family

    bits = [0] * (9 * n + 2)
    rows = family(n, 0, 0)
    pr = Pricer(n, 0, bits)
    for R in rows:
        require(
            window_ok(n, 0, R) and poly_kernel_ok(n, phi_bits(n, bits), R),
            "Zero-word Gaussian equations",
        )
    pairs = [pr.profile_pair(R) for R in rows]
    require(
        pairs[0][0] * pairs[1][1] - pairs[0][1] * pairs[1][0] != 0,
        "Two useful original directions already at t=0",
    )
    rec = dict(
        n=n,
        t=0,
        heights=[l1(R) for R in rows],
        pair_rank=2,
        native3=[pr.native(R, 3)[2] for R in rows],
        native5=[pr.native(R, 5)[2] for R in rows],
    )
    save(
        f"zero_control_{n}.json", dict(rec, prefix=bits, rows=[encode(R) for R in rows])
    )
    print(json.dumps(rec), flush=True)


if __name__ == "__main__":
    mode = sys.argv[1]
    for spec in sys.argv[2:]:
        name, ns, ts, *js = spec.split(":")
        if mode == "jet":
            jet(name, int(ns), int(ts))
        elif mode == "shift":
            shift_drop(name, int(ns), int(ts))
        elif mode == "rank":
            rank_check(name, int(ns), int(ts))
        elif mode == "zero":
            zero_control(int(ns))
        elif mode == "adic":
            adic(name, int(ns), int(ts), list(map(int, js[0].split(","))))
        else:
            for j in map(int, js[0].split(",")):
                weighted(name, int(ns), int(ts), j)
