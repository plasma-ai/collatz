"""Exact moments and analytic-strip coefficients for one actual circuit.

Source 97, complete heads 0,2,4,8,9,14.  Coordinates w,z,a,b
are independent characters; the new head is w*z**2, not a free phase.
Every residual dipole includes its terminal row.  No H1 assertion.
"""


def need(ok, why):
    if not ok:
        raise RuntimeError(why)


from collections import defaultdict


def mul(p, q):
    out = defaultdict(int)
    for x, c in p.items():
        for y, d in q.items():
            out[tuple((a + b for a, b in zip(x, y)))] += c * d
    return {x: c for x, c in out.items() if c}


def moment(p, k):
    power = {(0,) * len(next(iter(p))): 1}
    out = []
    for j in range(1, k + 1):
        power = mul(power, p)
        out.append(
            dict(k=j, value=sum((c * c for c in power.values())), terms=len(power))
        )
    return out


def exact():
    old = {
        (0, 0, 0, 0): 1,
        (2, 0, 0, 0): -1,
        (0, 0, 1, 0): 1,
        (2, 0, 1, 0): -1,
        (0, 1, 0, 0): 1,
        (4, 1, 0, 0): -1,
        (0, 0, 0, 1): 1,
        (1, 0, 0, 1): -1,
    }
    new = dict(old)
    new[1, 2, 0, 0] = 1
    new[6, 2, 0, 0] = -1
    free = {x + (0,): c for x, c in old.items()}
    free[0, 0, 0, 0, 1] = 1
    free[5, 0, 0, 0, 1] = -1
    rows = dict(old=moment(old, 8), actual=moment(new, 8), independent=moment(free, 8))
    rows["strip_coefficients"] = {
        label: [
            sum(
                abs(c * d) * (x[i] - y[i]) ** 2
                for x, c in poly.items()
                for y, d in poly.items()
            )
            for i in range(len(next(iter(poly))))
        ]
        for label, poly in (("actual", new), ("independent", free))
    }
    for a, b in zip(rows["actual"], rows["independent"]):
        a["actual_minus_independent"] = a["value"] - b["value"]
    return rows
