"""Two free, source-aligned automatic directions with their complete lift cost.

The norm is explicitly an auxiliary-polynomial coefficient norm.  It is not
the carry norm.  Exact frontier optimization uses only the given original
word, divides the complete image content and retains both roots.
"""

from checks import require
import json
import sys
from math import gcd, isqrt, lcm, log2
from pathlib import Path
from repairs import Q, fmpq_mat, make_tape, primitive, record, residue, source, val2
from flint import fmpz

OUT = Path(__file__).resolve().parents[1] / "output"


def dot(v, w):
    return sum((x * y for x, y in zip(v, w)))


def add(v, w, k=1):
    return tuple((x + k * y for x, y in zip(v, w)))


def mul(k, v):
    return tuple((k * x for x in v))


def apply(T, z):
    return tuple((dot(row, z) for row in T))


def norm(v):
    return sum((abs(x) for x in v))


def shortest(T, rho, H):
    """Exact l1 minimization, A odd, 3|A and 3 not|B."""
    T = [tuple((fmpz(x) for x in row)) for row in T]
    z1, z2 = ((3, -3 * rho), (0, 1 << H))
    v1, v2 = (apply(T, z1), apply(T, z2))
    q1, q2, cross = (dot(v1, v1), dot(v2, v2), dot(v1, v2))
    steps = 0
    while True:
        if q2 < q1:
            q1, q2, z1, z2 = (q2, q1, z2, z1)
        c = int((2 * cross + q1) // (2 * q1))
        if not c:
            break
        q2 = q2 - 2 * c * cross + c * c * q1
        cross = cross - c * q1
        z2 = add(z2, z1, -c)
        steps += 1
    v1, v2 = (apply(T, z1), apply(T, z2))
    require(
        (dot(v1, v1), dot(v2, v2), dot(v1, v2)) == (q1, q2, cross),
        "(dot(v1, v1), dot(v2, v2), dot(v1, v2)) == (q1, q2, cross)",
    )
    breaks = sorted(((Q(-y, x), abs(x)) for x, y in zip(v1, v2) if x))
    total = sum((w for _, w in breaks))
    accum = 0
    lo = hi = None
    for point, w in breaks:
        accum += w
        if lo is None and 2 * accum >= total:
            lo = point
        if 2 * accum > total:
            hi = point
            break

    def candidates(j):
        centers = {int((p * j).floor()) for p in (lo, hi)}
        for center in centers:
            for i in range(center - 7, center + 8):
                z = add(mul(i, z1), z2, j)
                if z[0] % 2 != 1 or z[0] % 3 or z[1] % 3 == 0:
                    continue
                v = add(mul(i, v1), v2, j)
                yield (norm(v), z, i, j)

    best = min((row for j in range(-7, 8) for row in candidates(j)))
    gram = dot(v1, v1) * dot(v2, v2) - dot(v1, v2) ** 2
    require(gram > 0, "gram > 0")
    bound = isqrt(best[0] ** 2 * dot(v1, v1) // gram)
    require(bound <= 1000, ("enumeration bound", bound))
    for j in range(-bound, bound + 1):
        for row in candidates(j):
            best = min(best, row)
    cost, z, _, _ = best
    if z[0] < 0:
        z = mul(-1, z)
    require(
        gcd(*z) == 1 and dot(z, (rho, 1)) % (1 << H) == 0,
        "gcd(*z) == 1 and dot(z, (rho, 1)) % (1 << H) == 0",
    )
    require(norm(apply(T, z)) == cost, "norm(apply(T, z)) == cost")
    return (z, cost, dict(gauss_steps=steps, second_bound=bound))


def parts_for(kind, level):
    q = Q(2, 3)
    z = 2 * q**4
    if kind == "p2":
        r = q**3
        parts = [
            (Q(1), False, r**2, r * q * z * z),
            (q * z, False, r**2, r * r * q * z * z),
        ]
        parts = [(w, s, q**3, y / q**3) for w, s, _, y in parts]
    else:
        X = q**12
        parts = [
            (Q(1), False, X, q**3 * z**4),
            (q**9 * z**3, False, X, q**21 * z**4),
            (q * z * (1 + q) / 2, False, X, q**9 * z**4),
            (q**4 * z * z * (1 + q) / 2, False, X, q**15 * z**4),
            (q * z * (1 - q) / 2, True, X, q**9 * z**4),
            (q**4 * z * z * (1 - q) / 2, True, X, q**15 * z**4),
        ]
    for _ in range(level):
        parts = [
            v
            for w, s, x, y in parts
            for v in [
                (w, s, x**4, y * y),
                (w * x * y * (-1 if s else 1), s, x**4, x**4 * y * y),
            ]
        ]
    return parts


def case(kind, level, n):
    parts = parts_for(kind, level)
    ell = len(parts)
    order = (ell + 1) * n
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
    require(len(free) == 2, "len(free) == 2")
    lifts = []
    pairs = []
    mod = 1 << 60000
    ds, pre = make_tape(kind, 0)
    sv = source(ds, 60000)
    q = Q(2, 3)
    z = 2 * q**4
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
    basis_records = []
    for fc in free:
        bs = [Q(0)] * nc
        bs[fc] = Q(1)
        for i, pc in enumerate(piv):
            bs[pc] = -red[i, fc]
        require(
            all((dot(row, bs) == 0 for row in mat)),
            "all((dot(row, bs) == 0 for row in mat))",
        )
        U = sum(bs[: n + 1]) / weights[0]
        V = -sum(
            (
                bs[i * (n + 1) + k] * sum(moments[i][: n - k + 1])
                for i in range(ell)
                for k in range(n + 1)
            )
        )
        AA = -81 * U
        BB = -81 * U + 16 * V
        lifts.append(bs)
        pairs.append([AA, BB])
        basis_records.append(record(U, V, Fv, mod, 4, pre, sv))
    inv = fmpq_mat(pairs).inv()
    T0 = [
        [sum((lifts[j][k] * inv[i, j] for j in range(2))) for i in range(2)]
        for k in range(nc)
    ]
    ww = [
        (Q(162) / abs(weights[0]) if i == 0 else Q(0))
        + 16 * sum((abs(t) for t in moments[i][: n - k + 1]))
        for i in range(ell)
        for k in range(n + 1)
    ]
    T = [[w * x for x in row] for w, row in zip(ww, T0)]
    den = lcm(*(int(x.q) for row in T for x in row))
    Ti = [tuple((int(x * den) for x in row)) for row in T]
    H = max((row["prec"] for row in basis_records))
    rho = sv % (1 << H)
    rows = []
    for tag, metric, div in [("ordinary", [(1, 0), (0, 1)], 1), ("paid", Ti, den)]:
        pair, raw, cert = shortest(metric, rho, H)
        coeff = [dot(row, pair) for row in T0]
        require(
            all((dot(row, coeff) == 0 for row in mat)),
            "all((dot(row, coeff) == 0 for row in mat))",
        )
        U = sum(coeff[: n + 1]) / weights[0]
        V = -sum(
            (
                coeff[i * (n + 1) + k] * sum(moments[i][: n - k + 1])
                for i in range(ell)
                for k in range(n + 1)
            )
        )
        require(
            (-81 * U, -81 * U + 16 * V) == pair, "(-81 * U, -81 * U + 16 * V) == pair"
        )
        rr = record(U, V, Fv, mod, 4, pre, sv)
        require(
            [int(rr["A"]), int(rr["B"])] in [list(pair), list(mul(-1, pair))],
            "[int(rr['A']), int(rr['B'])] in [list(pair), list(mul(-1, pair))]",
        )
        actualcost = sum((w * abs(c) for w, c in zip(ww, coeff)))
        require(
            actualcost >= sum((abs(v) for v in pair)),
            "actualcost >= sum((abs(v) for v in pair))",
        )
        if tag == "paid":
            require(actualcost == Q(raw, div), "actualcost == Q(raw, div)")
        clearing = lcm(*(int(x.q) for x in coeff))
        require(
            gcd(*(clearing * x for x in pair)) == clearing,
            "gcd(*(clearing * x for x in pair)) == clearing",
        )
        rr.update(
            kind=tag,
            H=H,
            cutoff_surplus=H - rr["height"],
            paid_cost=str(actualcost),
            paid_surplus=H - log2(int(actualcost.p)) + log2(int(actualcost.q)),
            clearing=str(clearing),
            coefficients=list(map(str, coeff)),
            **cert,
        )
        rows.append(rr)
    out = dict(
        family=kind,
        level=level,
        n=n,
        components=ell,
        order=order,
        H=H,
        free_count=2,
        weights=list(map(str, ww)),
        bases=basis_records,
        forms=rows,
    )
    (OUT / f"{kind}_{level}_{n}.json").write_text(json.dumps(out))
    print(
        kind,
        level,
        n,
        "H",
        H,
        "basis surplus",
        [round(x["surplus"], 3) for x in basis_records],
        "ordinary",
        round(rows[0]["surplus"], 3),
        "ordinary paid",
        round(rows[0]["paid_surplus"], 3),
        "best paid",
        round(rows[1]["paid_surplus"], 3),
        flush=True,
    )
    return out


if __name__ == "__main__":
    for kind, level, n in [
        ("p2", 0, 2),
        ("p2", 0, 4),
        ("p2", 0, 8),
        ("tm", 0, 1),
        ("tm", 0, 2),
        ("tm", 0, 3),
        ("tm", 1, 1),
    ]:
        case(kind, level, n)
