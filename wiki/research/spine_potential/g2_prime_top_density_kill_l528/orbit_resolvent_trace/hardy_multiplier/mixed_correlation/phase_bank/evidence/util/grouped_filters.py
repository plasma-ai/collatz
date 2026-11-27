"""Exact finite obligations; called by the adjacent evidence entry point."""

from bank_paths import ROOT
from phase_guard import require
from collections import Counter
import importlib.util
import json
from pathlib import Path
import sys
from flint import fmpq, fmpq_mat, ctx
from phase_orbits import orbit, complete, full_pd
from phase_windows import basis

ctx.threads = 1


def autocorrelation(xs, span):
    ac = Counter({(0, 0): len(xs)})
    for h in range(1, min(span + 1, len(xs))):
        for t in range(len(xs) - h):
            d = xs[t + h] - xs[t]
            ac[h, d] += 1
            ac[-h, -d] += 1
    return ac


def inner_form(f, g, ac, lam):
    return sum(
        (
            x * y * (int(a == b) + lam * ac[a[0] - b[0], a[1] - b[1]])
            for a, x in f.items()
            for b, y in g.items()
        )
    )


def rational_loss(features, ac, lam):
    chosen = [{(0, 0): 1}]
    all_coords = sorted({v for f in features for v in f} | {(0, 0)})
    vectors = []
    rank = 0
    for f in features:
        v = [f.get(c, 0) for c in all_coords]
        candidate = fmpq_mat(vectors + [v])
        newrank = candidate.rank()
        if newrank > rank:
            vectors.append(v)
            chosen.append(f)
            rank = newrank
    G = fmpq_mat([[inner_form(f, g, ac, lam) for g in chosen] for f in chosen])
    target = fmpq_mat([[1]] + [[0]] * (len(chosen) - 1))
    coeff = G.solve(target)
    loss = 1 - coeff[0, 0]
    require(0 <= loss < 1, "0 <= loss < 1")
    q = Counter()
    for j, f in enumerate(chosen):
        for v, x in f.items():
            q[v] += coeff[j, 0] * x
    value = 1 - 2 * q[0, 0] + inner_form(q, q, ac, lam)
    require(value == loss, "value == loss")
    return (loss, len(chosen))


def test(xs, starts, r):
    N = len(xs)
    H = min(N - 1, max(N.bit_length(), 1 << r))
    ds = basis(xs, starts, r)
    ac = autocorrelation(xs, 2 * H)
    lam = fmpq(1, 4**r)
    pos = [v for v in ds if v[0] > 0]
    collapsed = {}
    for h, d in pos:
        collapsed[h, d] = ac[h, d]
        collapsed[-h, -d] = ac[h, d]
    collapsed_loss, collapsed_dim = rational_loss(
        [collapsed] if collapsed else [], ac, lam
    )
    cutoffs = sorted(
        {H, min(H, 1 << r)} | {1 << j for j in range(H.bit_length()) if 1 << j <= H}
    )
    grouped = []
    for L in cutoffs:
        for delta in sorted({d for h, d in pos if h <= L}):
            f = {}
            for h, d in pos:
                if d == delta and h <= L:
                    f[h, d] = ac[h, d]
                    f[-h, -d] = ac[h, d]
            grouped.append(f)
    grouped_loss, dim = rational_loss(grouped, ac, lam)
    require(grouped_loss <= collapsed_loss, "grouped_loss <= collapsed_loss")
    return dict(
        N=N,
        r=r,
        H=H,
        full_dimension=len(ds),
        compressed_dimension=dim,
        collapsed_loss=str(collapsed_loss),
        grouped_loss=str(grouped_loss),
        approx=dict(collapsed=float(collapsed_loss), grouped=float(grouped_loss)),
        normalized_grouped=float(grouped_loss * (1 << r)),
    )


def periodic_certificate(xs, starts, K, p, r):
    """Check the proof's explicit trial by multiplying the original graph.

    Integer numerator coefficients preserve all terminal terms; the square
    denominator is applied only after the convolution is complete.
    """
    N = len(xs)
    L = 1 << r
    lam = fmpq(1, 4**r)
    if L < p or N < K + 2 * p + 2 * L:
        loss = lam * N / (1 + lam * N)
        kind = "constant"
    else:
        m = L // p
        a = [N - K - j * p for j in range(1, m + 1)]
        Z = 2 * sum(a)
        qnum = {0: Z}
        ds = set(basis(xs, starts, r))
        for j, v in enumerate(a, 1):
            require(
                (j * p, 0) in ds and (-j * p, 0) in ds,
                "(j * p, 0) in ds and (-j * p, 0) in ds",
            )
            qnum[j * p] = -v
            qnum[-j * p] = -v
        product = Counter()
        for t, x in enumerate(xs):
            for h, coef in qnum.items():
                product[t + h, x] += coef
        error = fmpq(2 * sum((v * v for v in a)), Z * Z)
        norm = fmpq(sum((v * v for v in qnum.values())), Z * Z)
        energy = fmpq(sum((v * v for v in product.values())), Z * Z)
        require(
            error <= fmpq(1, m) and norm <= 2 and (energy <= 2 * K + 2 * L),
            "error <= fmpq(1, m) and norm <= 2 and (energy <= 2 * K + 2 * L)",
        )
        loss = error + lam * energy
        require(
            loss <= fmpq(2 * p + 2, L) + 2 * K * lam,
            "loss <= fmpq(2 * p + 2, L) + 2 * K * lam",
        )
        kind = "normalized_zero_spatial_column"
    bound = fmpq(2 * K + 2 * p + 2, L)
    require(loss <= bound, "loss <= bound")
    return dict(N=N, r=r, kind=kind, trial_cost=str(loss), bound=str(bound))


def run():
    out = {"matched_cycle": [], "controls": {}, "periodic_certificates": {}}
    for m in [4, 8, 16, 32, 64, 256, 1024, 4096]:
        xs = orbit(1, 2 * m)
        ac = autocorrelation(xs, 4)
        v = {(1, 1): m, (-1, -1): m, (2, 0): 2 * m - 2, (-2, 0): 2 * m - 2}
        c = sum((t * t for t in v.values()))
        d = sum(
            (
                x * y * ac[a[0] - b[0], a[1] - b[1]]
                for a, x in v.items()
                for b, y in v.items()
            )
        )
        require(c == 10 * m * m - 16 * m + 8, "c == 10 * m * m - 16 * m + 8")
        require(
            d == 52 * m**3 - 128 * m * m + 112 * m - 32,
            "d == 52 * m ** 3 - 128 * m * m + 112 * m - 32",
        )
        loss = 1 - 1 / (fmpq(1 + 2 * m) - fmpq(c * c, c + d))
        out["matched_cycle"].append(
            dict(N=2 * m, c=c, d=d, loss=str(loss), approx=float(loss))
        )
    for name, n, a, c in [
        ("s1", 1, 3, 1),
        ("s16", 16, 3, 1),
        ("s27", 27, 3, 1),
        ("power", 2**14, 3, 1),
        ("odd_completion", (4**8 - 1) // 3, 3, 1),
        ("signed", 5, 3, -1),
        ("quinary_cycle", 13, 5, 1),
    ]:
        tail, K, p = complete(n, a, c)
        xs = orbit(n, max(260, len(tail)), a, c)
        V = 3 if c == -1 else 2
        starts = full_pd(xs, K, p, V)
        rows = []
        for N in [16, 64, 256]:
            for r in [0, 2, 4]:
                row = test(xs[:N], starts, r)
                row.update(K=K, p=p, V=V)
                rows.append(row)
        out["controls"][name] = rows
        out["periodic_certificates"][name] = [
            periodic_certificate(xs[:N], starts, K, p, r)
            for N in [16, 64, 256]
            for r in range(9)
        ]
    for name in ["quadratic", "nonorbit_123", "formal_marking"]:
        if name == "quadratic":
            xs = [4 * (t + 5) ** 2 + 1 for t in range(257)]
            starts = list(range(257))
        elif name == "nonorbit_123":
            xs = [1, 2, 3]
            starts = list(range(3))
        else:
            path = (
                ROOT
                / "wiki/research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/evidence/util/source_mass_controls.py"
            )
            spec = importlib.util.spec_from_file_location("marking_controls", path)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            bits = []
            j = 0
            while len(bits) < 257:
                bits += module.stage(j, "L4901_k1")["word"]
                j += 1
            xs = [2 - b for b in bits[:257]]
            starts = [t for t in range(256) if xs[t] == 1 or xs[t + 1] == 2]
        out["controls"][name] = []
        for N in [3] if name == "nonorbit_123" else [16, 64, 256]:
            for r in [0, 2, 4]:
                out["controls"][name].append(test(xs[:N], starts, r))
    return out
