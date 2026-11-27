"""Rational Hermite majorants and exact full-moment replay."""

from fractions import Fraction as Q
from math import comb, exp
import time
import polynomials as ex
from polynomials import require
from moment_arithmetic import full_moments, log_bounds


def trim(p):
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def add(p, q):
    r = [Q(0)] * max(len(p), len(q))
    for i, a in enumerate(p):
        r[i] += a
    for i, a in enumerate(q):
        r[i] += a
    return trim(r)


def scale(p, c):
    return trim([a * c for a in p])


def mul(p, q):
    r = [Q(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return trim(r)


def value(p, x):
    z = Q(0)
    for c in reversed(p):
        z = z * x + c
    return z


def derivative(p):
    return [i * p[i] for i in range(1, len(p))] or [Q(0)]


def remainder(p, q):
    r = p[:]
    while len(r) >= len(q) and r != [0]:
        k, c = (len(r) - len(q), r[-1] / q[-1])
        for j, a in enumerate(q):
            r[k + j] -= c * a
        trim(r)
    return r


def roots(p, right, count):
    sturm = [p, derivative(p)]
    while len(sturm[-1]) > 1:
        r = scale(remainder(sturm[-2], sturm[-1]), -1)
        require(r != [0], "r != [0]")
        sturm.append(scale(r, 1 / abs(r[-1])))

    def variations(x):
        signs = [1 if v > 0 else -1 for f in sturm if (v := value(f, x))]
        return sum((a != b for a, b in zip(signs, signs[1:])))

    left, right = (Q(0), Q(right))
    require(
        value(p, left) and variations(left) - variations(right) == count,
        "value(p, left) and variations(left) - variations(right) == count",
    )
    todo = [(left, right, variations(left), variations(right))]
    intervals = []
    while todo:
        lo, hi, vl, vh = todo.pop()
        if vl == vh:
            continue
        if vl - vh == 1 and hi - lo < Q(1, 10**14):
            intervals.append((lo, hi))
            continue
        mid = (lo + hi) / 2
        vm = variations(mid)
        todo.extend([(lo, mid, vl, vm), (mid, hi, vm, vh)])
    intervals.sort()
    require(
        len(intervals) == count and all((lo > 0 for lo, _ in intervals)),
        "len(intervals) == count and all((lo > 0 for lo, _ in intervals))",
    )
    return [(lo + hi) / 2 for lo, hi in intervals]


def upper_certificate(moments, m, bound):
    G = [[moments[i + j] for j in range(m)] for i in range(m)]
    rhs = [-moments[m + i] for i in range(m)]
    p = ex.solve_bareiss(G, rhs) + [Q(1)]
    nodes = roots(p, bound, m)
    pieces, upper = ([], Q(0))
    for j, z in enumerate(nodes):
        lagrange = [Q(1)]
        for k, other in enumerate(nodes):
            if k != j:
                lagrange = mul(lagrange, [-other / (z - other), 1 / (z - other)])
        slope = value(derivative(lagrange), z)
        square = mul(lagrange, lagrange)
        H = mul(square, [1 + 2 * slope * z, -2 * slope])
        K = mul(square, [-z, Q(1)])
        for k, other in enumerate(nodes):
            require(value(H, other) == int(j == k), "value(H, other) == int(j == k)")
            require(
                value(derivative(H), other) == 0, "value(derivative(H), other) == 0"
            )
            require(value(K, other) == 0, "value(K, other) == 0")
            require(
                value(derivative(K), other) == int(j == k),
                "value(derivative(K), other) == int(j == k)",
            )
        aa = sum((c * moments[i] for i, c in enumerate(H)))
        bb = sum((c * moments[i] for i, c in enumerate(K)))
        lo, hi = log_bounds(z)
        upper += aa * (hi if aa >= 0 else lo) + bb / z
        pieces.append(
            {"node": str(z), "log_weight": str(aa), "derivative_weight": str(bb)}
        )
    precision = 10**18
    upper = Q((upper * precision).__ceil__(), precision)
    den = 10**6
    numerator = max(1, int(exp(float(upper)) * den) + 1)
    while log_bounds(Q(numerator, den))[0] < upper:
        numerator += 1
    return {
        "level": m,
        "orthogonal_polynomial": [str(c) for c in p],
        "node_basis": pieces,
        "mass_upper": str(upper),
        "energy_upper": str(Q(numerator, den)),
        "energy_upper_decimal": numerator / den,
        "node_decimals": [float(z) for z in nodes],
    }


def run(n, N, a=3, c=1, seed="odd", period=None, max_level=3):
    started = time.monotonic()
    xs = ex.orbit(n, a, c, N)
    B = {
        (t, Q((a - 2) * x + c if seed != "switch" or x % 2 else (a - 2) * x)): 1
        for t, x in enumerate(xs)
    }
    q = {(0, Q(1)): 1, (1, Q(a, 2)): -1}
    if seed == "switch":
        q = ex.mul(q, {(0, Q(1)): 1, (1, Q(1, 2)): -1})
    if seed == "periodic":
        q = {(0, Q(1)): 1, (period, Q(1)): -1}
    g = ex.mul(q, B)
    ident = {(0, Q(1)): 1}
    qp, gp = ([ident], [ident])
    moments = [1]
    sizes = []
    for k in range(1, 2 * max_level):
        qp.append(ex.mul(qp[-1], q))
        gp.append(ex.mul(gp[-1], g))
        total, maximum = (0, 0)
        for j in range(k + 1):
            f = ex.mul(qp[k - j], gp[j])
            maximum = max(maximum, len(f))
            total += comb(k, j) * ex.norm(f)
        moments.append(total)
        sizes.append(maximum)
    require(
        moments[:4] == full_moments(q, B, 3)[0],
        "moments[:4] == full_moments(q, B, 3)[0]",
    )
    bound = (
        sum((abs(v) for v in q.values())) ** 2 + sum((abs(v) for v in g.values())) ** 2
    )
    answers = [upper_certificate(moments, m, bound) for m in range(2, max_level + 1)]
    row = {
        "n": n,
        "N": N,
        "a": a,
        "c": c,
        "seed": seed,
        "period": period,
        "moments": moments,
        "max_product_support_by_order": sizes,
        "certificates": answers,
        "elapsed_seconds": time.monotonic() - started,
    }
    return row
