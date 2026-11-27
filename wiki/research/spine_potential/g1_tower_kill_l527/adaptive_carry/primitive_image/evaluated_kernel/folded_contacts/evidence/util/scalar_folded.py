"""First tests of the scalar block-contact repair at all required anchors."""

from checks import require
import json
from math import gcd, lcm, log2
from free_images import Q, fmpq_mat, OUT, make_tape, dot, shortest, record
from folded import fast_source, fast_series


def case(anchor, m, L):
    ds, pre = make_tape("tm", anchor)
    D = ds[anchor]
    aa, bb, t = pre
    p = m + L - 1
    starts = [p + 1 + r * L for r in range(m)]
    limit = starts[-1] + 5
    es = [0]
    for d in ds[anchor + 1 : anchor + limit + 1]:
        es.append(es[-1] + d - D)
    moments = [
        Q(2) ** (es[k] + (D + 1) * k) / Q(3) ** (es[k] + D * k)
        for k in range(limit + 1)
    ]
    C = [
        [sum((moments[t - i] for t in range(s, s + L))) for i in range(m + 1)]
        for s in starts[:-1]
    ]
    head = [sum(moments[: p - i + 1]) for i in range(m + 1)]
    red, rank = fmpq_mat(C).rref()
    require(rank == m - 1, "rank == m - 1")
    piv = [next((j for j in range(m + 1) if red[i, j])) for i in range(rank)]
    free = [j for j in range(m + 1) if j not in piv]
    lifts = []
    pairs = []
    horizon = 60000
    sv = fast_source(ds, horizon + t + D)
    bank = (aa * sv + bb) % (1 << horizon + t + D)
    require(bank % (1 << t) == 0, "bank % (1 << t) == 0")
    bank //= 1 << t
    numer = -(3**D) * (bank + 1)
    require(numer % (1 << D) == 0, "numer % (1 << D) == 0")
    Fv = fast_series(ds[anchor:], horizon)
    require(
        Fv == numer // (1 << D) % (1 << horizon),
        "Fv == numer // (1 << D) % (1 << horizon)",
    )
    basis = []
    for fc in free:
        b = [Q(0)] * (m + 1)
        b[fc] = 1
        for i, pc in enumerate(piv):
            b[pc] = -red[i, fc]
        U = sum(b)
        V = -dot(head, b)
        pairs.append(
            [-(3**D) * aa * U, -(3**D) * (bb + (1 << t)) * U + (1 << t + D) * V]
        )
        lifts.append(b)
        basis.append(record(U, V, Fv, 1 << horizon, D, pre, sv % (1 << horizon)))
    inv = fmpq_mat(pairs).inv()
    T0 = [
        [sum((lifts[j][k] * inv[i, j] for j in range(2))) for i in range(2)]
        for k in range(m + 1)
    ]
    weights = [3**D * (aa + bb + (1 << t)) + (1 << t + D) * v for v in head]
    T = [[w * x for x in row] for w, row in zip(weights, T0)]
    den = lcm(*(int(x.q) for row in T for x in row))
    Ti = [[int(x * den) for x in row] for row in T]
    H = max((r["prec"] for r in basis))
    pair, raw, cert = shortest(Ti, sv % (1 << H), H)
    coeff = [dot(row, pair) for row in T0]
    require(
        all((dot(row, coeff) == 0 for row in C)),
        "all((dot(row, coeff) == 0 for row in C))",
    )
    U = sum(coeff)
    V = -dot(head, coeff)
    rr = record(U, V, Fv, 1 << horizon, D, pre, sv % (1 << horizon))
    require(
        [int(rr["A"]), int(rr["B"])] == list(pair),
        "[int(rr['A']), int(rr['B'])] == list(pair)",
    )
    cost = sum((w * abs(c) for w, c in zip(weights, coeff)))
    require(
        cost == Q(raw, den) and cost >= sum((abs(x) for x in pair)),
        "cost == Q(raw, den) and cost >= sum((abs(x) for x in pair))",
    )
    clear = lcm(*(int(x.q) for x in coeff))
    require(
        gcd(*(clear * x for x in pair)) == clear,
        "gcd(*(clear * x for x in pair)) == clear",
    )
    rr.update(
        anchor=anchor,
        m=m,
        L=L,
        H=H,
        paid_cost=str(cost),
        paid_surplus=H - log2(int(cost.p)) + log2(int(cost.q)),
        coefficients=list(map(str, coeff)),
        clearing=str(clear),
        **cert,
    )
    print(
        "scalar",
        anchor,
        m,
        L,
        "H",
        H,
        "paid",
        round(rr["paid_surplus"], 3),
        "ordinary",
        round(rr["surplus"], 3),
        flush=True,
    )
    return rr


if __name__ == "__main__":
    rows = [
        case(a, m, L) for a in (12, 20, 40) for m in (2, 4, 8) for L in (1, 2, 4, 8)
    ]
    (OUT / "scalar_folded.json").write_text(json.dumps(rows))
