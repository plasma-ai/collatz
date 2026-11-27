"""Exact finite obligations; called by the adjacent evidence entry point."""

from bank_paths import ROOT
from phase_guard import require
from collections import Counter
from pathlib import Path
import importlib.util
import json
import sys
from flint import fmpq, fmpq_mat, ctx
from phase_orbits import orbit, complete, full_pd, depth
from phase_windows import basis
from grouped_filters import (
    autocorrelation,
    inner_form,
    rational_loss,
    periodic_certificate,
)

ctx.threads = 1


def current_features(xs, starts, r):
    N = len(xs)
    H = min(N - 1, max(N.bit_length(), 1 << r))
    ds = basis(xs, starts, r)
    ac = autocorrelation(xs, 2 * H)
    pos = [v for v in ds if v[0] > 0]
    cuts = sorted(
        {H, min(H, 1 << r)} | {1 << j for j in range(H.bit_length()) if 1 << j <= H}
    )
    features = []
    for L in cuts:
        for delta in sorted({d for h, d in pos if h <= L}):
            f = {}
            for h, d in pos:
                if d == delta and h <= L:
                    f[h, d] = ac[h, d]
                    f[-h, -d] = ac[h, d]
            features.append(f)
    return (features, ac, ds)


def independent_extension(old, features):
    coords = sorted({v for f in old + features for v in f})
    bank = old.copy()
    vectors = [[f.get(v, 0) for v in coords] for f in old]
    rank = len(vectors)
    require(fmpq_mat(vectors).rank() == rank, "fmpq_mat(vectors).rank() == rank")
    for f in features:
        row = [f.get(v, 0) for v in coords]
        if fmpq_mat(vectors + [row]).rank() > rank:
            bank.append(f)
            vectors.append(row)
            rank += 1
    return bank


def matrix(bank, ac, lam):
    return fmpq_mat([[inner_form(f, g, ac, lam) for g in bank] for f in bank])


def solve(G):
    e = fmpq_mat([[1]] + [[0]] * (G.nrows() - 1))
    q = G.solve(e)
    return (q, 1 - q[0, 0])


def quad(q, G):
    return (q.transpose() * G * q)[0, 0]


def run_bank(xs, starts, r, cuts, K=None, p=None):
    bank = [{(0, 0): 1}]
    lam = fmpq(1, 4**r)
    rows = []
    previous = None
    for N in cuts:
        features, ac, ds = current_features(xs[:N], starts, r)
        extended = independent_extension(bank, features)
        require(
            {v for f in extended for v in f} <= set(ds),
            "{v for f in extended for v in f} <= set(ds)",
        )
        G = matrix(extended, ac, lam)
        q, b = solve(G)
        grouped, groupdim = rational_loss(features, ac, lam)
        require(b <= grouped, "b <= grouped")
        row = dict(
            N=N,
            r=r,
            full_dimension=len(ds),
            bank_dimension=len(extended),
            current_group_dimension=groupdim,
            bank_cost=str(b),
            grouped_cost=str(grouped),
            approx=dict(bank_cost=float(b), grouped_cost=float(grouped)),
        )
        if previous:
            A, oldG, oldq, oldb = previous
            m = len(bank)
            GN = fmpq_mat([[G[i, j] for j in range(m)] for i in range(m)])
            qo, bo = solve(GN)
            tangent = quad(oldq, GN - oldG)
            oldcurv = quad(oldq - qo, GN)
            gain = bo - b
            embed = fmpq_mat([[qo[i, 0] if i < m else 0] for i in range(len(extended))])
            require(
                gain == quad(embed - q, G) and gain >= 0,
                "gain == quad(embed - q, G) and gain >= 0",
            )
            require(
                b - oldb == tangent - oldcurv - gain,
                "b - oldb == tangent - oldcurv - gain",
            )
            row["window"] = dict(
                A=A,
                B=N,
                A_pd=A in starts,
                B_pd=N in starts,
                tangent=str(tangent),
                old_curvature=str(oldcurv),
                new_group_gain=str(gain),
                increment=str(b - oldb),
                gain_approx=float(gain),
            )
        if K is not None:
            cert = periodic_certificate(xs[:N], starts, K, p, r)
            require(b <= fmpq(cert["trial_cost"]), "b <= fmpq(cert['trial_cost'])")
            row["bounded_certificate"] = cert
        bank = extended
        previous = (N, G, q, b)
        rows.append(row)
    return rows


def run():
    data = {}
    cuts = [4, 8, 16, 32, 64, 128, 256]
    for name, n, a, c in [
        ("s1", 1, 3, 1),
        ("s16", 16, 3, 1),
        ("s27", 27, 3, 1),
        ("power", 2**14, 3, 1),
        ("odd_completion", (4**8 - 1) // 3, 3, 1),
        ("signed5", 5, 3, -1),
        ("quinary13", 13, 5, 1),
    ]:
        tail, K, p = complete(n, a, c)
        xs = orbit(n, max(260, len(tail)), a, c)
        V = 3 if c == -1 else 2
        starts = full_pd(xs, K, p, V)
        data[name] = dict(n=n, a=a, c=c, K=K, p=p, V=V, rows=[])
        for r in range(5):
            data[name]["rows"] += run_bank(xs, starts, r, cuts, K, p)
    for name in ["quadratic", "nonorbit_123", "formal_marking"]:
        if name == "quadratic":
            xs = [4 * (t + 5) ** 2 + 1 for t in range(260)]
            starts = list(range(260))
        elif name == "nonorbit_123":
            xs = [1, 2, 3]
            starts = list(range(3))
        else:
            path = (
                ROOT
                / "wiki/research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/evidence/util/source_mass_controls.py"
            )
            spec = importlib.util.spec_from_file_location("marking", path)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            bits = []
            j = 0
            while len(bits) < 260:
                bits += module.stage(j, "L4901_k1")["word"]
                j += 1
            xs = [2 - b for b in bits[:260]]
            starts = [t for t in range(259) if xs[t] == 1 or xs[t + 1] == 2]
        data[name] = dict(rows=[])
        for r in range(5):
            data[name]["rows"] += run_bank(
                xs, starts, r, [2, 3] if name == "nonorbit_123" else cuts
            )
    term = fmpq(1)
    exp_lower = term
    for j in range(1, 7):
        term *= fmpq(7, 5 * j)
        exp_lower += term
    require(exp_lower > 4, "exp_lower > 4")
    for block in data.values():
        block["scale_budgets"] = []
        for N in sorted({row["N"] for row in block["rows"]}):
            J = 0
            while 4**J <= N:
                J += 1
            rows = [row for row in block["rows"] if row["N"] == N and row["r"] < J]
            require(len(rows) == J, "len(rows) == J")
            R = sum((fmpq(row["bank_cost"]) for row in rows), fmpq(0))
            tail = fmpq(N, 4**J)
            upper = fmpq(7, 5) * R + tail
            block["scale_budgets"].append(
                dict(
                    N=N,
                    J=J,
                    R=str(R),
                    tail=str(tail),
                    rational_mass_upper=str(upper),
                    upper_approx=float(upper),
                )
            )
    return data
