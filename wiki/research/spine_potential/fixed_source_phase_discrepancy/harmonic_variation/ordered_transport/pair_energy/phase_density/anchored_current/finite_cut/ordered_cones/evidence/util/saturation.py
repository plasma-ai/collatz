"""Exact odd-denominator saturation of positive graph-flow certificates.

All checks execute identically with and without Python optimization.
"""

from fractions import Fraction as F
from math import gcd, lcm

from .checks import check
from .cycles import graph, orbit, vp


def phase_data(m, M, h):
    xs = orbit(m, M + h)
    es = [x & 1 for x in xs[:-1]]
    oo = [0]
    for e in es:
        oo.append(oo[-1] + e)
    lam = [F(3**o, 2**j) for j, o in enumerate(oo)]
    inj = [F(e, 3) / lam[j] for j, e in enumerate(es)]
    phase = [
        3 ** max((oo[i + j] - oo[j] - oo[i] for i in range(M + 1)))
        for j in range(h + 1)
    ]
    reps, _ = graph(es, M, h)
    return (xs, es, oo, lam, inj, phase, reps)


def flow(m, M, h, tail):
    xs, es, oo, lam, inj, phase, reps = phase_data(m, M, h)
    prefix = es[h : h + M]
    a, b = (M, len(tail))
    ee = prefix + [tail[j % b] for j in range(b + M)]
    r = F(2**b, 3 ** sum(tail))
    check(r < 1, "contracting periodic tail")
    lams = [F(1)]
    for e in ee:
        lams.append(lams[-1] * F(3**e, 2))
    z = [F(0)] * h
    gamma = F(0)
    missing = []
    for j in range(a + b):
        edge = tuple(ee[j : j + M + 1])
        beta = 1 / lams[j] if j < a else 1 / lams[j] / (1 - r)
        gamma += beta * F(ee[j], 3)
        if edge not in reps:
            missing.append(edge)
        else:
            z[reps[edge]] += lam[reps[edge]] / lam[h] * beta
    if missing:
        return {"missing": missing, "tail": tail}
    check(
        all(
            (
                sum((z[j] * (inj[i + j] - inj[i + j + 1]) for j in range(h)))
                == inj[i + h]
                for i in range(M)
            )
        ),
        "exact graph cone",
    )
    u = [-z[0]] + [z[j - 1] - z[j] for j in range(1, h)] + [1 + z[-1]]
    t = gamma.denominator
    alpha = t * lam[h]
    f = [alpha * u[j] / (phase[j] * lam[j]) for j in range(h + 1)]
    check(all((ff.denominator % 2 for ff in f)), "odd denominator phase row")
    check(
        sum((f[j] * phase[j] * xs[j] for j in range(h + 1)))
        == t * xs[h] + gamma.numerator,
        "pole evaluation",
    )
    for i in range(M):
        check(
            sum(
                (
                    f[j]
                    * es[i + j]
                    * 3 ** (vp(phase[j], 3) + oo[i + 1] - oo[i + j + 1] + oo[j])
                    for j in range(h + 1)
                )
            )
            == 0,
            "phase carry equation",
        )
    return {"gamma": gamma, "f": f, "alpha": alpha, "z": z, "u": u}


def ceil(x):
    return -(-x.numerator // x.denominator)


def case(m, M, h, tail=(0, 1, 1)):
    xs, es, oo, lam, inj, phase, reps = phase_data(m, M, h)
    f1 = flow(m, M, h, [1])
    f2 = flow(m, M, h, list(tail))
    row = {"m": m, "M": M, "h": h, "H": M + h, "alternative_tail": list(tail)}
    if "missing" in f1 or "missing" in f2:
        row["standing"] = "graph support absent for this pair"
        row["missing"] = [f.get("missing", []) for f in (f1, f2)]
        return row
    s1, t1 = (f1["gamma"].numerator, f1["gamma"].denominator)
    s2, t2 = (f2["gamma"].numerator, f2["gamma"].denominator)
    Delta = t1 * s2 - t2 * s1
    if Delta == 0:
        row["standing"] = "coincident poles"
        return row
    R = vp(Delta, 2)
    check(R >= M, "sharp two-adic determinant")
    row["H"] = h + R
    row["extra_phase_bits"] = R - M
    if (t1 * xs[h] + s1) % 2**R or (t2 * xs[h] + s2) % 2**R:
        row["standing"] = "extra common phase is not the actual source phase"
        return row
    A1, A2 = (t1 * 3 ** oo[h], t2 * 3 ** oo[h])
    ch = 2**h * xs[h] - 3 ** oo[h] * m
    B1, B2 = (t1 * ch + 2**h * s1, t2 * ch + 2**h * s2)
    J1, J2 = (F(A1 * m + B1, A1), F(A2 * m + B2, A2))
    D = 2 ** (R + h)
    low, high = (min(J1, J2), max(J1, J2))
    aa = max(1, ceil(D / high))
    aa += 1 - aa % 2
    bb = D - aa * m
    row.update(
        {
            "poles": [str(f1["gamma"]), str(f2["gamma"])],
            "determinant": Delta,
            "interval": [str(low), str(high)],
        }
    )
    if not (low <= F(D, aa) <= high and bb >= 0):
        row["standing"] = (
            "no unit-valued primitive source pair at the first odd coefficient"
        )
        return row
    det = A1 * B2 - A2 * B1
    n1 = F(aa * B2 - bb * A2, det)
    n2 = F(bb * A1 - aa * B1, det)
    check(n1 >= 0 and n2 >= 0, "positive mixture")
    check(n1.denominator % 2 and n2.denominator % 2, "odd mixing cost")
    ff = [n1 * x + n2 * y for x, y in zip(f1["f"], f2["f"])]
    check(all((f.denominator % 2 for f in ff)), "odd full phase cost")
    alpha = n1 * f1["alpha"] + n2 * f2["alpha"]
    up = [ff[j] * phase[j] * lam[j] for j in range(h + 1)]
    check(sum(up) == alpha == F(aa, 2**h), "source coefficient")
    check(all((sum(up[: j + 1]) <= 0 for j in range(h))), "ordered-prefix cone")
    check(
        sum((ff[j] * phase[j] * xs[j] for j in range(h + 1))) == 2**R, "unit evaluation"
    )
    multiplier = lcm(*(f.denominator for f in ff))
    check(multiplier % 2, "integer clearing is free in binary precision")
    integer_row = [int(multiplier * f) for f in ff]
    check(
        all(
            (
                sum(
                    (
                        integer_row[j]
                        * es[i + j]
                        * 3 ** (vp(phase[j], 3) + oo[i + 1] - oo[i + j + 1] + oo[j])
                        for j in range(h + 1)
                    )
                )
                == 0
                for i in range(M)
            )
        ),
        "integer carry equations",
    )
    check(gcd(aa, bb) == 1, "primitive source pair")
    check(gcd(multiplier * aa, multiplier * bb) == multiplier, "whole source content")
    row.update(
        {
            "standing": "exact positive ordered certificate at the unit congruence floor",
            "primitive_source_pair": [aa, bb],
            "source_value": D,
            "mixture": [str(n1), str(n2)],
            "odd_clearing_multiplier": multiplier,
            "integer_row": integer_row,
            "terminal_charge": integer_row[-1] * phase[-1] * xs[h],
            "normalized_center": str(F(D, aa)),
            "interval_upper_price_ratio": str(aa * high / D),
        }
    )
    return row
