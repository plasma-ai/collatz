"""First test of changing both endpoints after the exact local-retuning failure."""

import importlib.util
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("free_pair", HERE / "pairs.py")
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)


def need(x, msg):
    if not x:
        raise ArithmeticError(msg)


def panel(m, cap=16):
    n = 2**m - 1
    end = m + 128
    future = end + 15 * (m + end)
    xs = []
    ds = []
    rows = []
    x = n
    s = 0
    c = 0
    descent = None
    for t in range(future):
        xs.append(x)
        ds.append(((x + 1) & -(x + 1)).bit_length() - 1)
        if t <= end:
            need(3**s * n + c == 2**t * x, "original row")
            rows.append(dict(N=t, X=x, s=s, C=c))
            if descent is None and x < n:
                descent = t
        if x % 2:
            if t <= end:
                c = 3 * c + 2**t
                s += 1
            x = (3 * x + 1) // 2
        else:
            x //= 2
    envelope = [0] * (future + 1)
    for t in range(future - 1, -1, -1):
        envelope[t] = max(3 * ds[t], envelope[t + 1] - 2)
    # For any queried t<=end, x_t+1<=2^(m+end), so the omitted
    # future starts at a relative time >=15*(m+end), where all scores are <0.
    quiet = [
        z
        for z in rows
        if z["N"] >= m + 4
        and (descent is None or z["N"] < descent)
        and envelope[z["N"]] == 3 * ds[z["N"]]
        and ds[z["N"]] <= 3
    ][:cap]
    best = None
    best_new = None
    count = 0
    pair_count = 0
    for u, v in combinations(quiet, 2):
        if u["s"] == v["s"]:
            continue
        pair_count += 1
        neg, pos = base.bounds(u, v)
        for d in range(1 - neg, pos):
            a, b, nu, q, g = base.data(u, v, d)
            count += 1
            z = dict(
                N=[u["N"], v["N"]],
                s=[u["s"], v["s"]],
                depth=[ds[u["N"]], ds[v["N"]]],
                d=d,
                A=a,
                B=b,
                nu=nu,
                Q=q,
                g=g,
            )
            if best is None or q > best["Q"]:
                best = z
            if (a, b) not in ((1, 1), (-1, -1)) and (
                best_new is None or q > best_new["Q"]
            ):
                best_new = z

    def encode(z):
        return dict(z, Q=str(z["Q"])) if z else None

    return dict(
        m=m,
        n=n,
        cut_limit=end,
        full_future_horizon=future,
        first_descent=descent,
        candidate_cuts=[z["N"] for z in quiet],
        pairs=pair_count,
        weights=count,
        old_Q=2 ** (m - 1),
        best=encode(best),
        best_new=encode(best_new),
    )
