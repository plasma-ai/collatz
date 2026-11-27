"""Exact first tests of past-series and equal-weight coefficient repairs.

Run with no arguments for the distinguished triangle and native controls;
with 'census' for every equal-weight distinct-block triangle at lags 3..8.
"""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import gcd
import json
import sys
from arithmetic import cycle, N, core6, v
from triangle_identities import block, CE, det3
from minor_windows import L2171


def past(w, i, h, mult=3, offset=1):
    """x_i = P + t*x_(i-h), exactly, including cyclic seams."""
    E = 0
    P = F(0)
    for j in range(h):
        E += w[(i - j - 1) % len(w)]
        P += F(offset * mult**j, 1 << E)
    return (P, F(mult**h, 1 << E))


def future(w, i, h, mult=3, offset=-1):
    """x_i = P + t*x_(i+h); the real convergent expansion when D<0."""
    E = 0
    P = F(0)
    for j in range(h):
        P -= F(offset * (1 << E), mult ** (j + 1))
        E += w[(i + j) % len(w)]
    return (P, F(1 << E, mult**h))


def shared_past(w, rows):
    h = 0
    while h < len(w) and len({w[(i - h - 1) % len(w)] for i in rows}) == 1:
        h += 1
    return h


def coeffs(w, rows, lag, mult=3, offset=1):
    ce = [CE(block(w, i, lag), mult, offset) for i in rows]
    if not len({t[1] for t in ce}) == 1:
        raise RuntimeError("exact evidence obligation failed")
    C = [t[0] for t in ce]
    return ((C[1] - C[2], C[2] - C[0], C[0] - C[1]), ce[0][1])


def bound(w, x, rows, c, E, h, expansion=past, mult=3, offset=1):
    terms = [expansion(w, i, h, mult, offset) for i in rows]
    A = sum((ci * pt[0] for ci, pt in zip(c, terms))) / (1 << E)
    tail_exact = sum(
        (
            ci * pt[1] * x[(i - h if expansion is past else i + h) % len(w)]
            for i, ci, pt in zip(rows, c, terms)
        )
    ) / (1 << E)
    theta = sum((ci * x[i] for ci, i in zip(c, rows))) / (1 << E)
    if not A + tail_exact == theta:
        raise RuntimeError("exact evidence obligation failed")
    m, M = (min(x), max(x))
    positive = sum((ci * pt[1] for ci, pt in zip(c, terms) if ci > 0)) / (1 << E)
    negative = sum((ci * pt[1] for ci, pt in zip(c, terms) if ci < 0)) / (1 << E)
    lower = A + positive * m + negative * M
    upper = A + positive * M + negative * m
    if not lower <= theta <= upper:
        raise RuntimeError("exact evidence obligation failed")
    return (A, max(abs(lower), abs(upper)), lower > 0 or upper < 0)


def detailed():
    w = L2171
    D, S, x = cycle(w)
    rows, lag = ((256, 262, 266), 5)
    c, E = coeffs(w, rows, lag)
    theta = det3([(1, x[i], x[(i + lag) % len(w)]) for i in rows])
    if not theta == sum((ci * x[i] for ci, i in zip(c, rows))) / (1 << E):
        raise RuntimeError("exact evidence obligation failed")
    print(
        "DISTINGUISHED",
        dict(
            rows=rows,
            lag=lag,
            c=c,
            E=E,
            shared_past=shared_past(w, rows),
            norm=float(N(theta)),
            denominator=theta.denominator,
            D=D,
        ),
        flush=True,
    )
    for h in (0, 1, 2, 3, 4, 8, 9, 10, 16, 32, 64, 128, 306, 612, 1224):
        A, H, nz = bound(w, x, rows, c, E, h)
        ell = min(h + min((v(ci, 3) for ci in c if ci)), v(A.numerator, 3))
        b = v(theta.numerator, 2) - v(theta.denominator, 2)
        print(
            "PAST",
            h,
            "v3_bound",
            ell,
            "prefix_zero",
            not A,
            "bound_norm",
            float(H / (2**b * 3**ell)),
            "nonzero_interval",
            nz,
            flush=True,
        )
    controls = [
        ("minus5", [1, 2], 3, -1),
        ("minus17", [1, 1, 1, 2, 1, 1, 4], 3, -1),
        ("five13", [1, 1, 5], 5, 1),
        ("five17", [1, 3, 3], 5, 1),
        ("negative17", [1, 1, 1, 2, 1, 1, 4], 3, 1),
        ("offset5", [1, 1, 3], 3, 5),
    ]
    for name, word, mult, offset in controls:
        D, _, xx = cycle(word, mult, offset)
        rho = F(mult ** len(word), 2 ** sum(word))
        for i in range(len(word)):
            for h in range(1, 2 * len(word) + 1):
                P, t = past(word, i, h, mult, offset)
                if not xx[i] == P + t * xx[(i - h) % len(word)]:
                    raise RuntimeError("exact evidence obligation failed")
                P, t = future(word, i, h, mult, offset)
                if not xx[i] == P + t * xx[(i + h) % len(word)]:
                    raise RuntimeError("exact evidence obligation failed")
        print(
            "CONTROL",
            name,
            "past_period_multiplier",
            str(rho),
            "past_real_converges",
            rho < 1,
            "future_real_converges",
            rho > 1,
            flush=True,
        )


def census_one(w, name, lags, mult=3, offset=1):
    D, _, x = cycle(w, mult, offset)
    q = x[0].denominator
    if not all((xx.denominator == q for xx in x)):
        raise RuntimeError("exact evidence obligation failed")
    n = [int(q * xx) for xx in x]
    K = len(w)
    reports = []
    for lag in lags:
        blocks = [block(w, i, lag) for i in range(K)]
        CE_all = [CE(b, mult, offset) for b in blocks]
        byE = defaultdict(list)
        for i, (_, E) in enumerate(CE_all):
            byE[E].append(i)
        count = zero = raw_success = normalized_success = bound_success = (
            prefix_zero
        ) = 0
        gaps = Counter()
        by_signature = defaultdict(Counter)
        best_raw = best_normalized = best_bound = None
        samples = []
        for E, rr in byE.items():
            for rows in combinations(rr, 3):
                if len({blocks[i] for i in rows}) != 3:
                    continue
                count += 1
                C = [CE_all[i][0] for i in rows]
                c = (C[1] - C[2], C[2] - C[0], C[0] - C[1])
                z = sum((ci * n[i] for ci, i in zip(c, rows)))
                if not z:
                    zero += 1
                    continue
                raw = F(core6(z), q)
                g = gcd(*c)
                normalized = raw / core6(g)
                raw_success += raw < 1
                normalized_success += normalized < 1
                if best_raw is None or raw < best_raw[0]:
                    best_raw = (raw, rows)
                if best_normalized is None or normalized < best_normalized[0]:
                    best_normalized = (normalized, rows, g, c)
                h = shared_past(w, rows)
                if h:
                    Fpast = sum((w[(rows[0] - j - 1) % K] for j in range(h)))
                    tailvals = [n[(i - h) % K] for i in rows]
                    H = F(
                        3**h * sum((ci for ci in c if ci > 0)) * (max(n) - min(n)),
                        q * (1 << E + Fpast),
                    )
                    prefix_zero += 1
                    ell = h + min((v(ci, 3) for ci in c if ci))
                    b = v(z, 2) - E
                    B = H / F(2 ** max(b, 0) * 3**ell, 2 ** max(-b, 0))
                    bound_success += B < 1
                    if best_bound is None or B < best_bound[0]:
                        best_bound = (B, rows, h)
                tropical = max(
                    (
                        min(
                            (
                                v(c[j], 3) + v(n[rows[j]] - n[rows[k]], 3)
                                for j in range(3)
                                if j != k and c[j]
                            )
                        )
                        for k in range(3)
                    )
                )
                excess = v(z, 3) - tropical
                if not excess >= 0:
                    raise RuntimeError("exact evidence obligation failed")
                gaps[excess] += 1
                one_two = all(
                    (
                        set(b) <= {1, 2} and b.count(2) == 1
                        for b in (blocks[i] for i in rows)
                    )
                )
                if one_two:
                    positions = tuple((blocks[i].index(2) for i in rows))
                    sig = (positions, h, tuple((v(ci, 3) for ci in c)))
                    by_signature[sig][excess] += 1
                    if len(samples) < 5 and excess == 0:
                        samples.append((rows, positions, h, c, v(z, 3), tropical))
        report = dict(
            name=name,
            lag=lag,
            count=count,
            zero=zero,
            raw_success=raw_success,
            normalized_success=normalized_success,
            shared_past_nonzero=prefix_zero,
            shared_past_bound_success=bound_success,
            best_raw=best_raw,
            best_normalized=best_normalized,
            best_bound=best_bound,
            tropical_excess_hist=dict(sorted(gaps.items())),
            one_two_signatures=len(by_signature),
            signatures_with_exact_bound=sum((0 in cc for cc in by_signature.values())),
            signatures_with_mixed_excess=sum(
                (len(cc) > 1 for cc in by_signature.values())
            ),
            exact_bound_examples=samples,
        )
        reports.append(report)
        print(json.dumps(report, default=str), flush=True)
    return reports


if __name__ == "__main__":
    if len(sys.argv) == 1:
        detailed()
    elif sys.argv[1] in ("census", "controls"):
        if sys.argv[1] == "census":
            census_one(L2171, "L2171", range(3, 9))
        controls = (
            (61, 235, 41),
            (29, 7055, 41),
            (29, 3811, 41),
            (23, 41, 26),
            (49, 25, 22),
            (17, 23, 18),
            (53, 103, 17),
            (5, 347, 17),
            (5, 187, 17),
            (55, 41, 16),
        )
        for offset, start, expected in controls:
            seen = {}
            orbit = []
            yy = start
            while yy not in seen and len(orbit) < 10000 and (yy < 10**15):
                seen[yy] = len(orbit)
                orbit.append(yy)
                yy = 3 * yy + offset
                while yy % 2 == 0:
                    yy //= 2
            if not yy in seen:
                raise RuntimeError(("control did not close", offset, start))
            orbit = orbit[seen[yy] :]
            if not (len(orbit) == expected and min(orbit) == start):
                raise RuntimeError("exact evidence obligation failed")
            w = [v(3 * yy + offset, 2) for yy in orbit]
            reports = census_one(
                w,
                f"3x+{offset},min{min(orbit)},K{len(w)}",
                range(3, min(7, len(w))),
                3,
                offset,
            )
            if not all(
                (r["raw_success"] == r["normalized_success"] == 0 for r in reports)
            ):
                raise RuntimeError("exact evidence obligation failed")
