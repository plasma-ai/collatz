"""Exact finite obligations; called by the adjacent evidence entry point."""

from bank_paths import ROOT
from phase_guard import require
from collections import Counter, defaultdict
import json
from pathlib import Path
import sys
from flint import fmpq, fmpq_mat, ctx
from phase_orbits import orbit, complete, full_pd, step
from phase_windows import basis, gram, optimize, quad

ctx.threads = 1


def val2(x):
    x = abs(x)
    require(x, "x")
    return (x & -x).bit_length() - 1


def encode(x):
    return {"exact": str(x), "approx": float(x)}


def transport(xs, a=3, c=1):
    """Check the actual four-state transitions, not only their formulas."""
    N = len(xs) - 1
    count = inherited = zero = repeated = odd = 0
    max_chain = 0
    inherited_types = Counter()
    witnesses = []
    for h in range(1, N):
        groups = defaultdict(list)
        for t in range(N - h):
            groups[xs[t + h] - xs[t]].append(t)
        for delta, starts in groups.items():
            for i, t in enumerate(starts):
                for u in starts[i + 1 :]:
                    count += 1
                    if xs[t] == xs[u]:
                        repeated += 1
                        continue
                    if delta == 0:
                        zero += 1
                        continue
                    successor_equal = (
                        xs[t + h + 1] - xs[t + 1] == xs[u + h + 1] - xs[u + 1]
                    )
                    predicted = delta % 2 == 0 and xs[t] % 2 == xs[u] % 2
                    require(
                        successor_equal == predicted, "successor_equal == predicted"
                    )
                    odd += delta % 2 != 0
                    inherited += successor_equal
                    if successor_equal:
                        e = xs[t] % 2
                        next_delta = xs[t + h + 1] - xs[t + 1]
                        require(
                            2 * next_delta == a**e * delta,
                            "2 * next_delta == a ** e * delta",
                        )
                        inherited_types[str(fmpq(a**e, 4))] += 1
                    life = 0
                    while (
                        u + h + life < len(xs)
                        and xs[t + h + life] - xs[t + life]
                        == xs[u + h + life] - xs[u + life]
                    ):
                        life += 1
                    require(life <= val2(delta) + 1, "life <= val2(delta) + 1")
                    max_chain = max(max_chain, life)
                    if len(witnesses) < 12:
                        witnesses.append(
                            dict(
                                h=h,
                                t=t,
                                u=u,
                                delta=delta,
                                states=[xs[t], xs[t + h], xs[u], xs[u + h]],
                                persists=successor_equal,
                                observed_length=life,
                                upper_length=val2(delta) + 1,
                            )
                        )
    return dict(
        N=N,
        collisions=count,
        repeated_start_state=repeated,
        zero_difference_with_distinct_starts=zero,
        eligible=count - repeated - zero,
        odd_difference=odd,
        inherited_one_step=inherited,
        max_chain=max_chain,
        inherited_normalized_ratios=dict(inherited_types),
        witnesses=witnesses,
    )


def matrix_window(n, a, c, A, B, r):
    tail, K, p = complete(n, a, c)
    xs = orbit(n, max(B + 4, len(tail)), a, c)
    V = 3 if (a, c) == (3, -1) else 2
    starts = full_pd(xs, K, p, V=V)
    lam = fmpq(1, 4**r)
    ds_A = basis(xs[:A], starts, r)
    ds_B = basis(xs[:B], starts, r)
    require(set(ds_A) <= set(ds_B), "set(ds_A) <= set(ds_B)")
    G_A, q_A, b_A = optimize(xs[:A], ds_A, lam)
    G_old, q_old, b_old = optimize(xs[:B], ds_A, lam)
    G_B, q_B, b_B = optimize(xs[:B], ds_B, lam)
    tangent = quad(q_A, G_old - G_A)
    old_curvature = quad(q_A - q_old, G_old)
    gain = b_old - b_B
    embed_old = fmpq_mat([[q_old[ds_A.index(d), 0] if d in ds_A else 0] for d in ds_B])
    require(gain >= 0 and old_curvature >= 0, "gain >= 0 and old_curvature >= 0")
    require(gain == quad(embed_old - q_B, G_B), "gain == quad(embed_old - q_B, G_B)")
    require(
        b_B - b_A == tangent - old_curvature - gain,
        "b_B - b_A == tangent - old_curvature - gain",
    )
    born = [d for d in ds_B if d not in ds_A]
    if born:
        ix_old = [ds_B.index(d) for d in ds_A]
        ix_born = [ds_B.index(d) for d in born]
        C = fmpq_mat([[G_B[i, j] for j in ix_born] for i in ix_old])
        D = fmpq_mat([[G_B[i, j] for j in ix_born] for i in ix_born])
        S = D - C.transpose() * G_old.solve(C)
        z = C.transpose() * q_old
        schur_gain = (z.transpose() * S.solve(z))[0, 0]
        require(schur_gain == gain, "schur_gain == gain")
    else:
        require(gain == 0, "gain == 0")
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
        A_full_pd=A in starts,
        B_full_pd=B in starts,
        dimensions=[len(ds_A), len(ds_B)],
        b_A=encode(b_A),
        b_B=encode(b_B),
        old_reoptimized_loss=encode(b_old),
        tangent=encode(tangent),
        old_curvature=encode(old_curvature),
        new_support_gain=encode(gain),
        increment=encode(b_B - b_A),
    )


def critical_count(xs, starts, r):
    N = len(xs)
    lam = fmpq(1, 4**r)
    ds = basis(xs, starts, r)
    ac = defaultdict(int)
    for h in range(1, min(N, max(N.bit_length(), 1 << r) + 1)):
        for t in range(N - h):
            ac[h, xs[t + h] - xs[t]] += 1
    R = sum((ac[d] ** 2 for d in ds if d[0] > 0))
    upper_schur = 2 * lam**2 * R
    lower_S = 1 + lam * N - upper_schur
    lower_loss = 1 - 1 / lower_S if lower_S > 1 else fmpq(0)
    return dict(
        N=N,
        r=r,
        H=min(N - 1, max(N.bit_length(), 1 << r)),
        dimension=len(ds),
        R=R,
        schur_upper=encode(upper_schur),
        certified_loss_lower=encode(lower_loss),
    )


def run():
    local = []
    for a, c in [(3, 1), (3, -1), (5, 1)]:
        checks = 0
        for delta in range(-30, 31):
            if not delta:
                continue
            for x in range(max(1, 1 - delta), 80):
                for y in range(x + 1, 80):
                    actual = step(x + delta, a, c) - step(x, a, c) == step(
                        y + delta, a, c
                    ) - step(y, a, c)
                    expected = delta % 2 == 0 and x % 2 == y % 2
                    require(actual == expected, "actual == expected")
                    checks += 1
        local.append(dict(a=a, c=c, checks=checks))
    result = dict(local_algebra=local, transport={}, windows=[], critical=[])
    for name, n, a, c, N in [
        ("s27", 27, 3, 1, 128),
        ("s16", 16, 3, 1, 64),
        ("odd_completion", (4**8 - 1) // 3, 3, 1, 64),
        ("power", 2**14, 3, 1, 64),
        ("signed", 5, 3, -1, 64),
        ("quinary_cycle", 13, 5, 1, 64),
        ("quinary_prefix", 7, 5, 1, 128),
    ]:
        result["transport"][name] = transport(orbit(n, N + 1, a, c), a, c)
    configs = [
        (1, 3, 1, 4, 8),
        (1, 3, 1, 8, 16),
        (1, 3, 1, 16, 32),
        (16, 3, 1, 4, 8),
        (16, 3, 1, 8, 16),
        (16, 3, 1, 16, 32),
        (27, 3, 1, 64, 70),
        (27, 3, 1, 70, 128),
        (2**14, 3, 1, 4, 8),
        ((4**8 - 1) // 3, 3, 1, 4, 8),
        (5, 3, -1, 8, 16),
        (13, 5, 1, 16, 32),
    ]
    for cfg in configs:
        for r in [0, 2, 4]:
            row = matrix_window(*cfg, r)
            result["windows"].append(row)
    for n, a, c in [
        (1, 3, 1),
        (16, 3, 1),
        (27, 3, 1),
        (5, 3, -1),
        (13, 5, 1),
        (2**64, 3, 1),
        ((4**33 - 1) // 3, 3, 1),
    ]:
        tail, K, p = complete(n, a, c)
        xs = orbit(n, max(260, len(tail)), a, c)
        V = 3 if (a, c) == (3, -1) else 2
        starts = full_pd(xs, K, p, V=V)
        for r in [2, 3, 4]:
            row = critical_count(xs[: 4**r], starts, r)
            row.update(n=n, a=a, c=c, K=K, p=p, V=V)
            result["critical"].append(row)
    for r in [2, 3, 4]:
        N = 4**r
        xs = [4 * (t + 5) ** 2 + 1 for t in range(N)]
        row = critical_count(xs, list(range(N)), r)
        row.update(control="quadratic_nonorbit")
        result["critical"].append(row)
    return result
