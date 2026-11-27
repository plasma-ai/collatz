"""Exact finite obligations; called by the adjacent evidence entry point."""

from bank_paths import ROOT
from phase_guard import require
from collections import Counter, defaultdict
from pathlib import Path
import json
import sys
from flint import ctx, fmpq, fmpq_mat
from phase_orbits import orbit, complete, full_pd, step
from phase_windows import basis, optimize, quad

ctx.threads = 1


def encoded(q):
    return dict(exact=str(q), approx=float(q))


def flux(xs, a, c, H):
    N = len(xs) - 1
    require(
        all((step(x, a, c) == y for x, y in zip(xs, xs[1:]))),
        "all((step(x, a, c) == y for x, y in zip(xs, xs[1:])))",
    )
    rows = []
    totals = Counter()
    examples = dict(birth=[], death=[], inherited_odd=[])
    for h in range(1, min(H, N - 1) + 1):
        old = [xs[t + h] - xs[t] for t in range(N - h)]
        new = [xs[t + h + 1] - xs[t + 1] for t in range(N - h)]
        ac_old, ac_new = (Counter(old), Counter(new))
        endpoint = ac_old.copy()
        endpoint[old[0]] -= 1
        endpoint[xs[N] - xs[N - h]] += 1
        require(+endpoint == ac_new, "+endpoint == ac_new")
        branch = Counter()
        for t, d in enumerate(old):
            x, y = (xs[t], xs[t + h])
            e, f = (x % 2, y % 2)
            if e == f:
                numerator = a**e * d
                require(d % 2 == 0, "d % 2 == 0")
            elif e == 0:
                numerator = (a - 1) * x + a * d + c
            else:
                numerator = -(a - 1) * x + d - c
            require(
                numerator % 2 == 0 and numerator // 2 == new[t],
                "numerator % 2 == 0 and numerator // 2 == new[t]",
            )
            branch[new[t]] += 1
        require(branch == ac_new, "branch == ac_new")
        counts = Counter()
        for t in range(N - h):
            for u in range(t + 1, N - h):
                was, now = (old[t] == old[u], new[t] == new[u])
                if was and now:
                    counts["inherited"] += 1
                    if xs[t] != xs[u] and old[t] != 0:
                        require(
                            old[t] % 2 == 0 and xs[t] % 2 == xs[u] % 2,
                            "old[t] % 2 == 0 and xs[t] % 2 == xs[u] % 2",
                        )
                        if xs[t] % 2 and len(examples["inherited_odd"]) < 4:
                            examples["inherited_odd"].append(
                                dict(
                                    h=h,
                                    t=t,
                                    u=u,
                                    delta=old[t],
                                    next_delta=new[t],
                                    states=[xs[t], xs[t + h], xs[u], xs[u + h]],
                                )
                            )
                if now and (not was):
                    counts["birth"] += 1
                    if len(examples["birth"]) < 4:
                        examples["birth"].append(
                            dict(
                                h=h,
                                t=t,
                                u=u,
                                old_deltas=[old[t], old[u]],
                                next_delta=new[t],
                                states=[xs[t], xs[t + h], xs[u], xs[u + h]],
                            )
                        )
                if was and (not now):
                    counts["death"] += 1
                    if len(examples["death"]) < 4:
                        examples["death"].append(
                            dict(
                                h=h,
                                t=t,
                                u=u,
                                delta=old[t],
                                next_deltas=[new[t], new[u]],
                            )
                        )
        pairs_old = sum((k * (k - 1) // 2 for k in ac_old.values()))
        pairs_new = sum((k * (k - 1) // 2 for k in ac_new.values()))
        require(
            pairs_new - pairs_old == counts["birth"] - counts["death"],
            "pairs_new - pairs_old == counts['birth'] - counts['death']",
        )
        require(
            sum((abs(ac_new[d] - ac_old[d]) for d in set(ac_new) | set(ac_old))) <= 2,
            "sum((abs(ac_new[d] - ac_old[d]) for d in set(ac_new) | set(ac_old))) <= 2",
        )
        rows.append(dict(h=h, old_pairs=pairs_old, new_pairs=pairs_new, **counts))
        totals.update(counts)
    return dict(N=N, H=H, totals=dict(totals), examples=examples, rows=rows)


def residual_window(n, a, c, A, B, r):
    tail, K, p = complete(n, a, c)
    xs = orbit(n, max(B + 3, len(tail)), a, c)
    V = (
        max(2, max(((x + 1 & -(x + 1)).bit_length() - 1 for x in tail)))
        if c == -1
        else 2
    )
    starts = full_pd(xs, K, p, V)
    sa, sb = (basis(xs[:A], starts, r), basis(xs[:B], starts, r))
    lam = fmpq(1, 4**r)
    ga, qa, ba = optimize(xs[:A], sa, lam)
    go, qo, bo = optimize(xs[:B], sa, lam)
    gb, qb, bb = optimize(xs[:B], sb, lam)
    tangent = quad(qa, go - ga)
    curvature = quad(qa - qo, go)
    full_gain = bo - bb
    born = [v for v in sb if v not in sa]
    lower_gain = fmpq(0)
    z_norm = fmpq(0)
    numerator_gain = fmpq(0)
    if born:
        io = [sb.index(v) for v in sa]
        ib = [sb.index(v) for v in born]
        cross = fmpq_mat([[gb[i, j] for j in ib] for i in io])
        dn = fmpq_mat([[gb[i, j] for j in ib] for i in ib])
        reg = go.solve(cross)
        sigma = dn - cross.transpose() * reg
        z = cross.transpose() * qo
        z_norm = (z.transpose() * z)[0, 0]
        require(
            (z.transpose() * sigma.solve(z))[0, 0] == full_gain,
            "(z.transpose() * sigma.solve(z))[0, 0] == full_gain",
        )
        weights = [fmpq(1, 1 + abs(v[1])) for v in born]
        scaled_sigma = fmpq_mat(
            [
                [sigma[i, j] * weights[i] * weights[j] for j in range(len(born))]
                for i in range(len(born))
            ]
        )
        scaled_z = fmpq_mat([[z[i, 0] * weights[i]] for i in range(len(born))])
        require(
            (scaled_z.transpose() * scaled_sigma.solve(scaled_z))[0, 0] == full_gain,
            "(scaled_z.transpose() * scaled_sigma.solve(scaled_z))[0, 0] == full_gain",
        )
        if z_norm:
            denominator = (z.transpose() * sigma * z)[0, 0]
            lower_gain = z_norm * z_norm / denominator
            tau = z_norm / denominator
            new_coeff = -tau * z
            old_coeff = qo + tau * reg * z
            trial = fmpq_mat(
                [
                    [
                        old_coeff[sa.index(v), 0]
                        if v in sa
                        else new_coeff[born.index(v), 0]
                    ]
                    for v in sb
                ]
            )
            actual_cost = 1 - 2 * trial[sb.index((0, 0)), 0] + quad(trial, gb)
            require(actual_cost == bo - lower_gain, "actual_cost == bo - lower_gain")
            require(bb <= actual_cost < 1, "bb <= actual_cost < 1")
            numerator_gain = sum((gb[sb.index((0, 0)), i] ** 2 / gb[i, i] for i in ib))
    require(0 <= lower_gain <= full_gain, "0 <= lower_gain <= full_gain")
    paid_upper = ba + tangent - curvature - lower_gain
    require(
        bb <= paid_upper and paid_upper == bo - lower_gain,
        "bb <= paid_upper and paid_upper == bo - lower_gain",
    )
    require(
        bb - ba == tangent - curvature - full_gain,
        "bb - ba == tangent - curvature - full_gain",
    )
    return dict(
        n=n,
        a=a,
        c=c,
        K=K,
        p=p,
        V=V,
        A=A,
        B=B,
        r=r,
        A_pd=A in starts,
        B_pd=B in starts,
        dimensions=[len(sa), len(sb)],
        b_A=encoded(ba),
        b_B=encoded(bb),
        tangent=encoded(tangent),
        old_curvature=encoded(curvature),
        full_gain=encoded(full_gain),
        residual_norm2=encoded(z_norm),
        residual_gain=encoded(lower_gain),
        gain_fraction=encoded(lower_gain / full_gain) if full_gain else None,
        uncentered_diagonal_score=encoded(numerator_gain),
        paid_upper=encoded(paid_upper),
        unpaid_increment=encoded(paid_upper - ba),
    )


def run():
    data = dict(flux={}, windows=[])
    xs = orbit(27, 84)
    tail, K, p = complete(27)
    starts = full_pd(xs, K, p, 2)
    require(
        all((t in starts for t in [6, 7, 66, 67])),
        "all((t in starts for t in [6, 7, 66, 67]))",
    )
    require(
        [xs[t] for t in [6, 14, 66, 74]] == [107, 103, 5, 1],
        "[xs[t] for t in [6, 14, 66, 74]] == [107, 103, 5, 1]",
    )
    require(
        [xs[t] for t in [7, 15, 67, 75]] == [161, 155, 8, 2],
        "[xs[t] for t in [7, 15, 67, 75]] == [161, 155, 8, 2]",
    )
    ds = basis(xs[:80], starts, 3)
    require((8, -4) in ds and (8, -6) in ds, "(8, -4) in ds and (8, -6) in ds")
    G, q, b = optimize(xs[:80], ds, fmpq(1, 64))
    for v in [(8, -4), (8, -6)]:
        require(
            G[ds.index(v), ds.index(v)] == fmpq(9, 4),
            "G[ds.index(v), ds.index(v)] == fmpq(9, 4)",
        )
    data["norm_counterexample"] = dict(
        n=27,
        N=80,
        r=3,
        old_column=[8, -4],
        new_column=[8, -6],
        pd_starts=[6, 7, 66, 67],
        normalized_displacement_ratio="3/4",
        old_gram_norm_squared="9/4",
        new_gram_norm_squared="9/4",
    )
    for name, n, a, c in [
        ("s1", 1, 3, 1),
        ("s16", 16, 3, 1),
        ("s27", 27, 3, 1),
        ("power", 2**14, 3, 1),
        ("odd_completion", (4**8 - 1) // 3, 3, 1),
        ("signed5", 5, 3, -1),
        ("signed17", 17, 3, -1),
        ("quinary13", 13, 5, 1),
        ("quinary1", 1, 5, 1),
    ]:
        data["flux"][name] = flux(orbit(n, 129, a, c), a, c, 16)
    configs = [
        (1, 3, 1, 4, 8),
        (1, 3, 1, 8, 16),
        (1, 3, 1, 16, 32),
        (1, 3, 1, 32, 64),
        (1, 3, 1, 64, 128),
        (16, 3, 1, 4, 8),
        (16, 3, 1, 8, 16),
        (16, 3, 1, 16, 32),
        (27, 3, 1, 32, 64),
        (27, 3, 1, 27, 64),
        (27, 3, 1, 64, 70),
        (27, 3, 1, 70, 128),
        (2**14, 3, 1, 4, 8),
        ((4**8 - 1) // 3, 3, 1, 4, 8),
        (5, 3, -1, 8, 16),
        (5, 3, -1, 7, 16),
        (17, 3, -1, 16, 32),
        (17, 3, -1, 16, 33),
        (13, 5, 1, 16, 32),
        (1, 5, 1, 16, 32),
    ]
    for cfg in configs:
        for r in [0, 2, 4]:
            row = residual_window(*cfg, r)
            data["windows"].append(row)
    return data
