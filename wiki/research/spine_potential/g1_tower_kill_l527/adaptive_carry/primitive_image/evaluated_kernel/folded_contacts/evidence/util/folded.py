"""Direct block-sum contacts, with no unproved finite functional closure."""

from checks import require
import json
import sys
from math import gcd, lcm, log2
from free_images import OUT, Q, fmpq_mat, parts_for, dot, shortest, make_tape, record


def fast_source(ds, H):
    C = o = t = 0
    mod = 1 << H
    for d in ds:
        used = min(d, H - t)
        p = 3**used
        C = (p * C + (1 << t) * (p - (1 << used))) % mod
        o += used
        t += used
        if t == H:
            return -C * pow(pow(3, o, mod), -1, mod) % mod
        t += 1
        if t == H:
            return -C * pow(pow(3, o, mod), -1, mod) % mod
    raise ValueError("word too short")


def fast_series(ds, H):
    mod = 1 << H
    S = 0
    C = 1
    for k, d in enumerate(ds[1:], 1):
        S += d
        if S + k >= H:
            S -= d
            return C * pow(pow(3, S, mod), -1, mod) % mod
        C = (3**d * C + (1 << S + k)) % mod
    raise ValueError("series too short")


def case(L, m):
    require(m % L == 0, "m % L == 0")
    n = m // L
    parts = parts_for("tm", 0)
    ell = len(parts)
    head = m + L - 1
    order = ell * m + n
    end = L * order - 1
    moments = [
        [
            (Q(-1) if s and k.bit_count() % 2 else Q(1)) * x ** (k * k) * y**k
            for k in range(end + 1)
        ]
        for _, s, x, y in parts
    ]
    mat = [
        [
            sum((moments[i][t - k] for t in range(L * j, L * (j + 1))))
            for i in range(ell)
            for k in range(m + 1)
        ]
        for j in range(n + 1, order)
    ]
    weights = [v[0] for v in parts]
    for i in range(1, ell):
        row = [Q(0)] * (ell * (m + 1))
        for k in range(m + 1):
            row[k] = -weights[i] / weights[0]
            row[i * (m + 1) + k] = Q(1)
        mat.append(row)
    print(
        "construct",
        L,
        m,
        "matrix",
        len(mat),
        len(mat[0]),
        "last moment",
        end,
        flush=True,
    )
    red, rank = fmpq_mat(mat).rref()
    nc = ell * (m + 1)
    piv = [next((j for j in range(nc) if red[i, j])) for i in range(rank)]
    free = [j for j in range(nc) if j not in piv]
    require(len(free) == 2, "len(free) == 2")
    print("rref done", L, m, flush=True)
    horizon = max(60000, 30 * (end + 1) ** 2)
    ds, pre = make_tape("tm", 0)
    sv = fast_source(ds, horizon)
    Fv = fast_series(ds, horizon)
    require(
        (81 * (sv + 1) + 16 * Fv) % (1 << horizon) == 0,
        "(81 * (sv + 1) + 16 * Fv) % (1 << horizon) == 0",
    )
    lifts = []
    pairs = []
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
        U = sum(bs[: m + 1]) / weights[0]
        V = -sum(
            (
                bs[i * (m + 1) + k] * sum(moments[i][: head - k + 1])
                for i in range(ell)
                for k in range(m + 1)
            )
        )
        pairs.append([-81 * U, -81 * U + 16 * V])
        lifts.append(bs)
        basis_records.append(record(U, V, Fv, 1 << horizon, 4, pre, sv))
    inv = fmpq_mat(pairs).inv()
    T0 = [
        [sum((lifts[j][k] * inv[i, j] for j in range(2))) for i in range(2)]
        for k in range(nc)
    ]
    ww = [
        (Q(162) / abs(weights[0]) if i == 0 else Q(0))
        + 16 * sum((abs(t) for t in moments[i][: head - k + 1]))
        for i in range(ell)
        for k in range(m + 1)
    ]
    T = [[w * x for x in row] for w, row in zip(ww, T0)]
    den = lcm(*(int(x.q) for row in T for x in row))
    Ti = [tuple((int(x * den) for x in row)) for row in T]
    H = max((row["prec"] for row in basis_records))
    require(H + 100 < horizon, "H + 100 < horizon")
    rho = sv % (1 << H)
    records = []
    for tag, metric, div in [("ordinary", [(1, 0), (0, 1)], 1), ("paid", Ti, den)]:
        pair, raw, cert = shortest(metric, rho, H)
        bs = [dot(row, pair) for row in T0]
        require(
            all((dot(row, bs) == 0 for row in mat)),
            "all((dot(row, bs) == 0 for row in mat))",
        )
        U = sum(bs[: m + 1]) / weights[0]
        V = -sum(
            (
                bs[i * (m + 1) + k] * sum(moments[i][: head - k + 1])
                for i in range(ell)
                for k in range(m + 1)
            )
        )
        require(
            (-81 * U, -81 * U + 16 * V) == pair, "(-81 * U, -81 * U + 16 * V) == pair"
        )
        rr = record(U, V, Fv, 1 << horizon, 4, pre, sv)
        charge = sum((w * abs(c) for w, c in zip(ww, bs)))
        require(
            charge >= sum((abs(v) for v in pair)),
            "charge >= sum((abs(v) for v in pair))",
        )
        if tag == "paid":
            require(charge == Q(raw, div), "charge == Q(raw, div)")
        clearing = lcm(*(int(x.q) for x in bs))
        require(
            gcd(*(clearing * x for x in pair)) == clearing,
            "gcd(*(clearing * x for x in pair)) == clearing",
        )
        rr.update(
            kind=tag,
            H=H,
            cutoff_surplus=H - rr["height"],
            paid_cost=str(charge),
            paid_surplus=H - log2(int(charge.p)) + log2(int(charge.q)),
            clearing=str(clearing),
            coefficients=list(map(str, bs)),
            **cert,
        )
        records.append(rr)
    result = dict(
        family="tm",
        L=L,
        m=m,
        n=n,
        head=head,
        order=order,
        H=H,
        weights=list(map(str, ww)),
        bases=basis_records,
        forms=records,
    )
    (OUT / f"folded_{L}_{m}.json").write_text(json.dumps(result))
    print(
        "folded",
        L,
        m,
        "H",
        H,
        "basis",
        [round(x["surplus"], 3) for x in basis_records],
        "ordinary paid",
        round(records[0]["paid_surplus"], 3),
        "best paid",
        round(records[1]["paid_surplus"], 3),
        flush=True,
    )


if __name__ == "__main__":
    L, m = map(int, sys.argv[1:])
    case(L, m)
