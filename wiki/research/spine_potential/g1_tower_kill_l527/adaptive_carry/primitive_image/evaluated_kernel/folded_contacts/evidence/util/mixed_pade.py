"""Type-I two-point forms constrained to the actual P2 source combination.

Different denominator polynomials may be used at the two points, but their
values at one must have the exact ratio kappa. All denominator and content
costs are paid after this constraint, before inspecting original height.
"""

from checks import require
import json
from repairs import OUT, Q, fmpq_mat, make_tape, record, residue, source


def main():
    mod = 1 << 30000
    t = Q(2, 3)
    D = 4
    z = 2 * t**D
    q = t**6
    u0 = t**4 * z * z
    u1 = t**3 * u0
    kap = t * z
    g = [[q ** (k * (k - 1) // 2) * u**k for k in range(120)] for u in [u0, u1]]
    ds, pre = make_tape("p2", 0)
    sv = source(ds, 30000)
    e = lambda k: k * (k + 1) // 2 + k // 2 * ((k + 1) // 2)
    Fv = (
        sum(
            (residue(t ** e(k) * z**k, mod) for k in range(250) if e(k) + 5 * k < 30000)
        )
        % mod
    )

    def at(i, k):
        return g[i][k] if k >= 0 else Q(0)

    rows = []
    for n in [2, 4, 6, 8, 10, 12, 14]:
        now = []
        for m in range(0, 2 * n + 1, 2):
            r = 2 * n - m
            for p in sorted({n, max(m, r), 2 * n}):
                mat = []
                for j in range(p + 1, p + 2 * n + 1):
                    mat.append(
                        [at(0, j - k) for k in range(m + 1)]
                        + [at(1, j - k) for k in range(r + 1)]
                    )
                mat.append([-kap] * (m + 1) + [Q(1)] * (r + 1))
                red, rank = fmpq_mat(mat).rref()
                nc = 2 * n + 2
                piv = []
                for i in range(rank):
                    piv.append(next((j for j in range(nc) if red[i, j])))
                free = [j for j in range(nc) if j not in piv]
                require(len(free) == 1, (n, m, p, rank))
                bs = [Q(0)] * nc
                bs[free[0]] = Q(1)
                for i, pivcol in enumerate(piv):
                    bs[pivcol] = -red[i, free[0]]
                require(
                    all((sum((x * y for x, y in zip(row, bs))) == 0 for row in mat)),
                    "all((sum((x * y for x, y in zip(row, bs))) == 0 for row in mat))",
                )
                b, c = (bs[: m + 1], bs[m + 1 :])
                U = sum(b)
                require(sum(c) == kap * U, "sum(c) == kap * U")
                V = -sum(
                    (
                        sum((b[k] * at(0, j - k) for k in range(m + 1)))
                        + sum((c[k] * at(1, j - k) for k in range(r + 1)))
                        for j in range(p + 1)
                    )
                )
                if not U and (not V):
                    row = dict(n=n, m=m, r=r, p=p, zero_image=True)
                else:
                    row = record(U, V, Fv, mod, D, pre, sv)
                    row.update(n=n, m=m, r=r, p=p, zero_image=False)
                now.append(row)
        rows += now
        live = [x for x in now if not x["zero_image"]]
        best = max(live, key=lambda x: x["surplus"])
        print(
            "mixed",
            n,
            "count",
            len(now),
            "zero",
            len(now) - len(live),
            "best",
            best["m"],
            best["r"],
            best["p"],
            best["prec"],
            round(best["height"], 3),
            round(best["surplus"], 3),
            flush=True,
        )
    (OUT / "mixed_pade.json").write_text(json.dumps(rows))


if __name__ == "__main__":
    main()
