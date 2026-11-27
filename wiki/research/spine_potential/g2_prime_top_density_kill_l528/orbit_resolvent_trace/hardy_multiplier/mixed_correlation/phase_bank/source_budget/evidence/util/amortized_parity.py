"""Exact multi-window parity cross accounting on the ordinary cycle 1,2.

Closed integer counts allow large finite cuts without allocating an orbit.
This tests a bounded accumulated cross-error repair, not just local signs.
"""

from budget_paths import require
from flint import ctx, fmpq, fmpq_mat

ctx.threads = 1
LABELS = ["ee", "eo", "oe", "oo", "source", "minus_terminal"]


def basis(N, r):
    H = min(N - 1, max(N.bit_length(), 1 << r))
    ds = [(h, h % 2) for h in range(1, min(H, N - 3) + 1)]
    return sorted([(0, 0)] + ds + [(-h, -d) for h, d in ds])


def ac(N, h, d):
    if h < 0:
        return ac(N, -h, -d)
    if h >= N:
        return 0
    if h % 2 == 0:
        return N - h if d == 0 else 0
    return (N - h + 1) // 2 if d == 1 else (N - h) // 2 if d == -1 else 0


def part(N, h, d, key):
    if h < 0:
        return part(N, -h, -d, {"eo": "oe", "oe": "eo"}.get(key, key))
    if h >= N:
        return 0
    if key == "source":
        return int(d == h % 2)
    if key == "minus_terminal":
        terminal = 1 + N % 2 - (1 + (N - h) % 2)
        return -int(d == terminal)
    n = N - h
    if h % 2 == 0:
        return (
            n // 2
            if key == "ee" and d == 0
            else (n + 1) // 2
            if key == "oo" and d == 0
            else 0
        )
    return (
        n // 2
        if key == "eo" and d == 1
        else (n + 1) // 2
        if key == "oe" and d == -1
        else 0
    )


def gram(N, ds, lam):
    G = fmpq_mat(
        [
            [
                int(i == j) + lam * ac(N, u[0] - v[0], u[1] - v[1])
                for j, v in enumerate(ds)
            ]
            for i, u in enumerate(ds)
        ]
    )
    e = fmpq_mat([[int(u == (0, 0))] for u in ds])
    q = G.solve(e)
    return (G, q, 1 - q[ds.index((0, 0)), 0])


def window(A, B, r):
    sa, sb = (basis(A, r), basis(B, r))
    require(set(sa) <= set(sb), "amortized_parity: set(sa) <= set(sb)")
    lam = fmpq(1, 4**r)
    Ga, qa, ba = gram(A, sa, lam)
    Go, qo, bo = gram(B, sa, lam)
    G, q, b = gram(B, sb, lam)
    T = (qa.transpose() * (Go - Ga) * qa)[0, 0]
    K = ((qa - qo).transpose() * Go * (qa - qo))[0, 0]
    born = [v for v in sb if v not in sa]
    parts = [
        fmpq_mat(
            [[lam * part(B, u[0] - v[0], u[1] - v[1], key) for v in born] for u in sa]
        )
        for key in LABELS
    ]
    cross = sum(parts, fmpq_mat(len(sa), len(born)))
    direct = fmpq_mat([[G[sb.index(u), sb.index(v)] for v in born] for u in sa])
    require(cross == direct, "amortized_parity: cross == direct")
    if born:
        D = fmpq_mat([[G[sb.index(u), sb.index(v)] for v in born] for u in born])
        Sigma = D - cross.transpose() * Go.solve(cross)
        Z = fmpq_mat(
            [
                [
                    sum((parts[j][i, k] * qo[i, 0] for i in range(len(sa))))
                    for j in range(6)
                ]
                for k in range(len(born))
            ]
        )
        terms = Z.transpose() * Sigma.solve(Z)
        gain = sum((terms[i, j] for i in range(6) for j in range(6)))
        diag = sum((terms[i, i] for i in range(6)))
        cross_sum = gain - diag
        bulk = sum((terms[i, j] for i in range(4) for j in range(4)))
        endpoints = sum((terms[i, j] for i in [4, 5] for j in [4, 5]))
        paired_cross = gain - bulk - endpoints
        require(
            bulk >= 0 and 0 <= endpoints <= 32 * lam,
            "amortized_parity: bulk >= 0 and 0 <= endpoints <= 32 * lam",
        )
    else:
        gain = diag = cross_sum = bulk = endpoints = paired_cross = fmpq(0)
    require(
        gain == bo - b and gain >= 0, "amortized_parity: gain == bo - b and gain >= 0"
    )
    require(b - ba == T - K - gain, "amortized_parity: b - ba == T - K - gain")
    return dict(
        A=A,
        B=B,
        r=r,
        dimension=[len(sa), len(sb)],
        b_A=str(ba),
        b_B=str(b),
        T=str(T),
        K=str(K),
        gain=str(gain),
        separate=str(diag),
        cross=str(cross_sum),
        bulk=str(bulk),
        paired_endpoints=str(endpoints),
        paired_cross=str(paired_cross),
    )


def run():
    for N in range(2, 19):
        for h in range(-N, N + 1):
            for d in range(-3, 4):
                val = sum(
                    (
                        1
                        for i in range(N)
                        for j in range(N)
                        if j - i == h and 1 + j % 2 - (1 + i % 2) == d
                    )
                )
                require(ac(N, h, d) == val, "amortized_parity: ac(N, h, d) == val")
                require(
                    ac(N, h, d) == sum((part(N, h, d, key) for key in LABELS)),
                    "amortized_parity: ac(N, h, d) == sum((part(N, h, d, key) for key in LABELS))",
                )
    out = dict(adjacent=[], long=[])
    for r in [0, 2, 4]:
        sums = {
            key: fmpq(0)
            for key in [
                "T",
                "K",
                "gain",
                "separate",
                "cross",
                "bulk",
                "paired_endpoints",
                "paired_cross",
            ]
        }
        for k in range(3, 33):
            row = window(1 << k - 1, 1 << k, r)
            for key in sums:
                sums[key] += fmpq(row[key])
            row["cumulative"] = {key: str(value) for key, value in sums.items()}
            out["adjacent"].append(row)
        for k in [4, 8, 16, 32]:
            row = window(4, 1 << k, r)
            out["long"].append(row)
    return out
