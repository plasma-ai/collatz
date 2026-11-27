"""First paid type-I test of TM's exact signed-theta decomposition."""

from checks import require
import json
from repairs import OUT, Q, fmpq_mat, make_tape, record, residue, source


def main():
    q = Q(2, 3)
    z = 2 * q**4
    X = q**12
    initial = [
        (Q(1), False, X, q**3 * z**4),
        (q**9 * z**3, False, X, q**21 * z**4),
        (q * z * (1 + q) / 2, False, X, q**9 * z**4),
        (q**4 * z * z * (1 + q) / 2, False, X, q**15 * z**4),
        (q * z * (1 - q) / 2, True, X, q**9 * z**4),
        (q**4 * z * z * (1 - q) / 2, True, X, q**15 * z**4),
    ]
    mod = 1 << 60000
    ds, pre = make_tape("tm", 0)
    es = [0]
    for d in ds[1:401]:
        es.append(es[-1] + d - 4)
    Fv = (
        sum(
            (
                residue(q ** es[k] * z**k, mod)
                for k in range(401)
                if es[k] + 5 * k < 60000
            )
        )
        % mod
    )
    require(es[-1] + 2000 > 60000, "es[-1] + 2000 > 60000")
    sv = source(ds, 60000)
    result = []
    for level, ns in [(0, [1, 2, 3]), (1, [1, 2])]:
        parts = initial
        for _ in range(level):
            parts = [
                v
                for w, s, x, y in parts
                for v in [
                    (w, s, x**4, y * y),
                    (w * x * y * (-1 if s else 1), s, x**4, x**4 * y * y),
                ]
            ]
        ell = len(parts)
        for n in ns:
            order = (ell + 1) * n + 1
            moments = [
                [
                    (Q(-1) if s and k.bit_count() % 2 else Q(1)) * x ** (k * k) * y**k
                    for k in range(order + 1)
                ]
                for _, s, x, y in parts
            ]
            mat = [
                [moments[i][j - k] for i in range(ell) for k in range(n + 1)]
                for j in range(n + 1, order)
            ]
            weights = [v[0] for v in parts]
            for i in range(1, ell):
                row = [Q(0)] * (ell * (n + 1))
                for k in range(n + 1):
                    row[k] = -weights[i] / weights[0]
                    row[i * (n + 1) + k] = Q(1)
                mat.append(row)
            red, rank = fmpq_mat(mat).rref()
            nc = ell * (n + 1)
            piv = [next((j for j in range(nc) if red[i, j])) for i in range(rank)]
            free = [j for j in range(nc) if j not in piv]
            require(len(free) == 1, "complete one-dimensional automatic kernel")
            live = []
            for fc in free:
                bs = [Q(0)] * nc
                bs[fc] = Q(1)
                for i, pc in enumerate(piv):
                    bs[pc] = -red[i, fc]
                require(
                    all((sum((x * y for x, y in zip(row, bs))) == 0 for row in mat)),
                    "all((sum((x * y for x, y in zip(row, bs))) == 0 for row in mat))",
                )
                b = [bs[i * (n + 1) : (i + 1) * (n + 1)] for i in range(ell)]
                U = sum(b[0]) / weights[0]
                require(
                    all((sum(b[i]) == weights[i] * U for i in range(ell))),
                    "all((sum(b[i]) == weights[i] * U for i in range(ell)))",
                )
                V = -sum(
                    (
                        b[i][k] * sum(moments[i][: n - k + 1])
                        for i in range(ell)
                        for k in range(n + 1)
                    )
                )
                if not U and (not V):
                    continue
                row = record(U, V, Fv, mod, 4, pre, sv)
                row.update(
                    level=level,
                    n=n,
                    components=ell,
                    formal_order=order,
                    free_count=len(free),
                    free_column=fc,
                )
                live.append(row)
            result += live
            if live:
                best = max(live, key=lambda x: x["surplus"])
                print(
                    "automatic",
                    level,
                    n,
                    "components",
                    ell,
                    "free",
                    len(free),
                    "live",
                    len(live),
                    "prec",
                    best["prec"],
                    "h",
                    round(best["height"], 3),
                    "surplus",
                    round(best["surplus"], 3),
                    flush=True,
                )
            else:
                print(
                    "automatic",
                    level,
                    n,
                    "components",
                    ell,
                    "free",
                    len(free),
                    "zero image",
                    flush=True,
                )
    (OUT / "automatic_pade.json").write_text(json.dumps(result))


if __name__ == "__main__":
    main()
