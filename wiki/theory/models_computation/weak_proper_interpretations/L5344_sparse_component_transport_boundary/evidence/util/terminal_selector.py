"""Exact finite examples; the universal argument is in the owning proof."""


def run(check):

    INF = None
    A = (
        ((1, 1, INF), (INF, INF, INF), (INF, INF, 2)),
        ((1, INF, INF), (INF, INF, INF), (INF, INF, 2)),
    )
    alpha = (0, INF, 0)
    beta = (INF, 0, 0)

    def W(n):
        row = list(alpha)
        for bit in bin(n)[3:]:
            mat = A[int(bit)]
            new = []
            for j in range(3):
                vals = [
                    row[i] + mat[i][j]
                    for i in range(3)
                    if row[i] is not None and mat[i][j] is not None
                ]
                new.append(min(vals) if vals else INF)
            row = new
        vals = [
            row[j] + beta[j]
            for j in range(3)
            if row[j] is not None and beta[j] is not None
        ]
        return min(vals)

    for n in range(1, 8192):
        L = n.bit_length() - 1
        check(W(n) == L * (1 + n % 2), "terminal value formula")
    rows = []
    for t in range(1, 7):
        mod = 3 ** (t + 1)
        k = 4 * (2 * 3**t)
        n = (1 << k + 1) - 1
        j = 3**t
        check((pow(2, j, mod) * (n % mod) + 1) % mod == 0, "inverse congruence")
        x = (1 << t) * ((1 << j) * n + 1) // 3**t - 1
        check(
            x % 2 == 1 and W(x) == 2 * (x.bit_length() - 1), "expensive inverse readout"
        )
        rows.append(
            {
                "t": t,
                "source_length": x.bit_length() - 1,
                "source_rate": 2,
                "global_min_rate": 1,
            }
        )
    matched = []
    for K in (2, 4, 8, 16):
        r = 3
        b = (1 << 3 * K) + 1
        a = (1 << r) * b
        x = (1 << K) * a - 1
        y = 3**K * a - 1
        check(x % 2 == y % 2 == 1, "matched odd terminal classes")
        check(W(x) < W(y), "matched finite comparison violates weakness")
        matched.append(
            {
                "K": K,
                "tail_y": r,
                "tail_x": K + r,
                "Lx": x.bit_length() - 1,
                "Ly": y.bit_length() - 1,
                "Wx": W(x),
                "Wy": W(y),
            }
        )
    support = []
    z = [b is not None for b in beta]
    for r in range(8):
        reach = z[:]
        changed = True
        while changed:
            changed = False
            for i in range(3):
                if any(
                    (
                        A[b][i][j] is not None and reach[j]
                        for b in range(2)
                        for j in range(3)
                    )
                ) and (not reach[i]):
                    reach[i] = True
                    changed = True
        support.append(
            {"r": r, "cheap_eligible": reach[0], "fallback_eligible": reach[2]}
        )
        z = [any((A[1][i][j] is not None and z[j] for j in range(3))) for i in range(3)]
    check(
        support[0]["cheap_eligible"]
        and all(
            (not q["cheap_eligible"] and q["fallback_eligible"] for q in support[1:])
        ),
        "terminal-compatible component selection",
    )
    report = {
        "unmatched_inverse": rows,
        "matched_odd_stretch": matched,
        "eligible_components": support,
    }
