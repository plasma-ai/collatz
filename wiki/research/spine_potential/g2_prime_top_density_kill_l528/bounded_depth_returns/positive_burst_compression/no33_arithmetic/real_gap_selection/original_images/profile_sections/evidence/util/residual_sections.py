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

import residual


def bits_for(n, name):
    from common import bits_for as bf

    if name == "edgeL":
        return [int(j == 6 * n + 1) for j in range(9 * n + 2)]
    return bf(n, name)


def lifted(F, ctx):
    out = []
    for i in range(F.nrows()):
        v = [0] * len(ctx["coords"])
        for j, f in enumerate(ctx["free"]):
            v[f] = int(F[i, j])
        for f, rest in reversed(ctx["hist"]):
            v[f] = sum(a * v[w] for w, a in rest.items())
        out.append(v)
    return fmpz_mat(out)


def operator(ctx, n):
    """Exact signed free-to-full map; not a path-count proxy."""
    T = [{} for _ in ctx["coords"]]
    for j, f in enumerate(ctx["free"]):
        T[f] = {j: 1}
    for f, rest in reversed(ctx["hist"]):
        out = {}
        for w, a in rest.items():
            for j, b in T[w].items():
                out[j] = out.get(j, 0) + a * b
        T[f] = {j: a for j, a in out.items() if a}
    block = [0] * (2 * n + 1)
    col = [[0] * len(ctx["free"]) for _ in range(2 * n + 1)]
    for (k, e), row in zip(ctx["coords"], T):
        block[k] += sum(abs(a) for a in row.values())
        for j, a in row.items():
            col[k][j] += abs(a)
    Psign = max(block)
    weights = [max(row[j] for row in col) for j in range(len(ctx["free"]))]
    require(all(w >= 1 for w in weights), "Free identity coordinates")
    require(Psign <= ctx["maxpath"], "Signed substitution improves path bound")
    return Psign, weights


def conditioning(F, L, ctx, n):
    GF = F * F.transpose()
    GL = L * L.transpose()
    A = fmpq_mat(GF).solve(fmpq_mat(GL))
    trace = sum(A[i, i] for i in range(A.nrows()))
    # Lift squared norm / residual squared norm <= trace(GF^-1 GL).
    width = max(sum(kk == k for kk, e in ctx["coords"]) for k in range(2 * n + 1))
    effective = trace * width * len(ctx["free"])
    return trace, effective, width


def run(name, n, t, offset, do_condition=True):
    bits = bits_for(n, name)
    with contextlib.redirect_stdout(io.StringIO()):
        info, rows = residual.eliminate(n, bits, t)
    ctx = residual.captured
    require(rows, "Nonzero initial lattice")
    F = fmpz_mat(ctx["base"])
    L = lifted(F, ctx)
    require(
        L == fmpz_mat([[int(R[k][e]) for k, e in ctx["coords"]] for R in rows]),
        "Capture equals the complete lifted residual basis",
    )
    path = ctx["maxpath"]
    signed, weights = operator(ctx, n)
    ph = phi_bits(n, bits)
    e0 = ph[1 - n] + bits[7 * n]
    B = 3 * e0 + offset
    valuations = [3 * (e + ph[n + 1 - k]) for k, e in ctx["coords"]]
    divisors = [2 ** max(0, B - m) for m in valuations]
    index = 1
    for k, q in enumerate(divisors):
        if q == 1:
            continue
        col = fmpz_mat([[L[i, k]] for i in range(L.nrows())])
        H, U = col.hnf(transform=True)
        require(U * col == H and abs(U.det()) == 1, "Complete residual congruence HNF")
        nz = [i for i in range(H.nrows()) if H[i, 0]]
        if not nz:
            continue
        require(len(nz) == 1, "One value direction")
        i = nz[0]
        m = q // math.gcd(q, abs(int(H[i, 0])))
        if m == 1:
            continue
        F = U * F
        L = U * L
        for k in range(F.ncols()):
            F[i, k] *= m
        for k in range(L.ncols()):
            L[i, k] *= m
        index *= m
    FR, FT = F.lll(transform=True)
    require(FT * F == FR and abs(FT.det()) == 1, "Residual LLL transform")
    F = FR
    L = FT * L
    vals = [
        sum(int(L[i, k]) // divisors[k] for k, m in enumerate(valuations) if m <= B)
        for i in range(L.nrows())
    ]
    odds = [i for i, v in enumerate(vals) if v % 2]
    rec = dict(
        word=name,
        n=n,
        t=t,
        offset=offset,
        B=B,
        dim=F.nrows(),
        free=F.ncols(),
        residual_rows=info["residual_rows"],
        weighted_index=index,
        path_factor=path,
        path_bits=math.log2(path),
        signed_factor=signed,
        signed_bits=math.log2(signed),
        credit=credit(n, t),
        odd_rows=len(odds),
    )
    if not odds:
        print(json.dumps(rec), flush=True)
        return
    pick = min(odds, key=lambda i: max(abs(int(F[i, k])) for k in range(F.ncols())))
    r = fmpz_mat([[F[pick, k] for k in range(F.ncols())]])
    even = fmpz_mat(
        [[2 * int(r[0, k]) for k in range(r.ncols())]]
        + [
            [int(F[i, k]) - (vals[i] % 2) * int(r[0, k]) for k in range(F.ncols())]
            for i in range(F.nrows())
            if i != pick
        ]
    )
    evenR = even.lll()
    choices = [("basis", r), ("residual_coset", reduce_affine(r, evenR))]
    rw = fmpz_mat([[int(r[0, k]) * weights[k] for k in range(r.ncols())]])
    ew = fmpz_mat(
        [
            [int(evenR[i, k]) * weights[k] for k in range(evenR.ncols())]
            for i in range(evenR.nrows())
        ]
    )
    rw = reduce_affine(rw, ew)
    require(
        all(int(rw[0, k]) % weights[k] == 0 for k in range(rw.ncols())),
        "Weighted section stays in scaled lattice",
    )
    choices.append(
        (
            "weighted_residual_coset",
            fmpz_mat([[int(rw[0, k]) // weights[k] for k in range(rw.ncols())]]),
        )
    )
    eff = None
    if do_condition:
        tr, eff, width = conditioning(F, L, ctx, n)
        rec.update(
            condition_trace=[int(tr.numerator), int(tr.denominator)],
            effective_factor_sq=[int(eff.numerator), int(eff.denominator)],
            effective_bits=(
                math.log2(int(eff.numerator)) - math.log2(int(eff.denominator))
            )
            / 2,
            max_window=width,
        )
    pr = Pricer(n, t, bits)
    out = []
    for label, f in choices:
        lift = lifted(f, ctx)
        R = from_vector(lift, ctx["coords"], n)
        require(
            poly_kernel_ok(n, ph, R) and window_ok(n, t, R),
            "Full equation and boundary check",
        )
        require(
            all(int(lift[0, k]) % q == 0 for k, q in enumerate(divisors)),
            "Every weighted coefficient congruence",
        )
        chi = sum(
            int(lift[0, k]) // divisors[k] for k, m in enumerate(valuations) if m <= B
        )
        require(chi % 2 == 1, "Odd weighted character after residual reduction")
        Fmax = max(abs(int(x)) for x in f.entries())
        hh = l1(R)
        weighted_bound = sum(abs(int(f[0, k])) * weights[k] for k in range(f.ncols()))
        require(
            hh <= Fmax * signed <= Fmax * path and hh <= weighted_bound,
            "Complete path and signed lift price",
        )
        if eff is not None:
            require(
                hh * hh * int(eff.denominator) <= Fmax * Fmax * int(eff.numerator),
                "Exact rational conditioning bound",
            )
        D = max(p.degree() for p in R)
        cert = tail_cert(n, bits, R, pr.rv(R, 3, D))
        require(
            cert[0] == cert[2] and cert[0] < cert[1],
            "Cancellation-free weighted certificate",
        )
        A, B0 = pr.profile_pair(R)
        native3 = pr.native(R, 3)[2]
        native5 = pr.native(R, 5)[2]
        require(native5 < 0, "Fully charged native-five control")
        out.append(
            dict(
                label=label,
                F=Fmax,
                F_bits=math.log2(Fmax),
                H=hh,
                H_bits=math.log2(hh),
                path_bound_bits=math.log2(Fmax * path),
                signed_bound_bits=math.log2(Fmax * signed),
                weighted_bound_bits=math.log2(weighted_bound),
                effective_bound_bits=math.log2(Fmax) + rec["effective_bits"]
                if eff is not None
                else None,
                chi=chi,
                native3=native3,
                native5=native5,
                free_vector=[int(x) for x in f.entries()],
                row=encode(R),
                originals=[A, B0],
            )
        )
    (OUTPUT / f"residual_sections_{name}_{n}_{t}_{offset}.json").write_text(
        json.dumps(
            dict(
                rec,
                prefix=bits,
                free_positions=[ctx["coords"][f] for f in ctx["free"]],
                sections=out,
            )
        )
    )
    rec["sections"] = [
        {
            k: v
            for k, v in x.items()
            if k not in ("row", "originals", "free_vector", "H", "F", "chi")
        }
        for x in out
    ]
    print(
        json.dumps(
            {
                k: v
                for k, v in rec.items()
                if k
                not in (
                    "condition_trace",
                    "effective_factor_sq",
                    "path_factor",
                    "signed_factor",
                )
            }
        ),
        flush=True,
    )


if __name__ == "__main__":
    for spec in sys.argv[1:]:
        name, ns, ts, offs = spec.split(":")
        run(name, int(ns), int(ts), int(offs))
