"""Exact all-scale test of bounded residue lifts on integer source cycles.

Complete small-period target census uses a bound on the least odd phase,
not a cutoff on orbit values or exponents.  Scale matching uses rational
half-open intervals and a proved normalization of target binary powers.
"""

import json
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path

from util.changed import cycle, gauge, need
from util.quotient import attempt, oddstep


def output_path(name):
    root = Path(__file__).resolve().parents[1] / "output"
    root.mkdir(parents=True, exist_ok=True)
    return root / name


def least_phase_bound(k, m, d):
    a = 1
    while 2**a <= m**k:
        a += 1

    def possible(n):
        return (m * n + d) ** k >= 2**a * n**k

    lo, hi = 0, 1
    while possible(hi):
        hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if possible(mid):
            lo = mid
        else:
            hi = mid
    need(possible(lo) and not possible(lo + 1), "least-phase bound brackets root")
    return lo


def census(kmax, m, d):
    bounds = [least_phase_bound(k, m, d) for k in range(1, kmax + 1)]
    found = {}
    for seed in range(1, max(bounds) + 1, 2):
        xs, es, x = [], [], F(seed)
        for j in range(kmax):
            xs.append(x)
            step = oddstep(x, m, d)
            if step is None:
                break
            x, e = step
            es.append(e)
            if x == seed:
                need(cycle(tuple(es), m, d) == tuple(xs), "census literal closure")
                key = tuple(sorted(xs))
                if key not in found:
                    found[key] = tuple(es)
                break
            if x < seed:
                break
    return bounds, [(w, cycle(w, m, d)) for w in found.values()]


def intersect(left, right):
    i = j = 0
    out = []
    while i < len(left) and j < len(right):
        low = max(left[i][0], right[j][0])
        high = min(left[i][1], right[j][1])
        if low < high:
            out.append((low, high))
        if left[i][1] < right[j][1]:
            i += 1
        else:
            j += 1
    return out


def merge(intervals):
    out = []
    for lo, hi in sorted(intervals):
        if not lo < hi:
            continue
        if out and lo <= out[-1][1]:
            out[-1] = out[-1][0], max(hi, out[-1][1])
        else:
            out.append((lo, hi))
    return out


def ranges(q, y, halfwidth, bound):
    out = []
    power = 1
    while power * y - halfwidth < bound * q:
        out.append(
            (
                max(F(0), (power * y - halfwidth) / q),
                min(bound, (power * y + halfwidth) / q),
            )
        )
        power *= 2
    return merge(out)


def match(qs, target, radius, return_all=False):
    halfwidth = F(2 * radius + 1, 2)
    bound = (max(target) + halfwidth) / min(qs)
    k, n = len(target), len(qs)
    cache = [[ranges(q, y, halfwidth, bound) for q in qs] for y in target]
    hits = []
    for indices in combinations(range(n), k):
        for shift in range(k):
            sel = indices[shift:] + indices[:shift]
            intervals = [(F(0), bound)]
            for j, i in enumerate(sel):
                intervals = intersect(intervals, cache[j][i])
                if not intervals:
                    break
            if intervals:
                row = dict(indices=sel, intervals=intervals, bound=bound)
                if not return_all:
                    return row
                hits.append(row)
    return hits if return_all else None


def dyadic_inside(lo, hi):
    q = 2
    while True:
        p = lo.numerator * q // lo.denominator + 1
        if not p % 2:
            p += 1
        if F(p, q) < hi:
            return p, q
        q *= 2


def first_radius(qs, target):
    if match(qs, target, 0):
        return 0
    hi = 1
    while match(qs, target, hi) is None:
        hi *= 2
    lo = 0
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if match(qs, target, mid) is None:
            lo = mid
        else:
            hi = mid
    return hi


def optimal_error(qs, target, successful_radius):
    """Minimax error over every scale, embedding and binary target lift.

    Normalization bounds the scale at an already successful half-width.
    Any better tuple is therefore in this finite interval-pruned search.
    """
    h = F(2 * successful_radius + 1, 2)
    bound = (max(target) + h) / min(qs)
    k, n = len(target), len(qs)
    best = None
    checked = 0
    for indices in combinations(range(n), k):
        for shift in range(k):
            sel = indices[shift:] + indices[:shift]

            def visit(j, lo, hi, centers):
                nonlocal best, checked
                if j == k:
                    checked += 1
                    error = max(
                        abs(centers[a] * qs[sel[b]] - centers[b] * qs[sel[a]])
                        / (qs[sel[a]] + qs[sel[b]])
                        for a in range(k)
                        for b in range(k)
                    )
                    alpha_lo = max((v - error) / qs[i] for v, i in zip(centers, sel))
                    alpha_hi = min((v + error) / qs[i] for v, i in zip(centers, sel))
                    need(alpha_lo == alpha_hi or error == 0, "exact minimax scale")
                    if best is None or error < best["error"]:
                        best = dict(
                            error=error,
                            scale=(alpha_lo + alpha_hi) / 2,
                            indices=sel,
                            centers=centers,
                        )
                    return
                q, y = qs[sel[j]], target[j]
                p = 1
                while p * y - h < hi * q:
                    newlo = max(lo, (p * y - h) / q)
                    newhi = min(hi, (p * y + h) / q)
                    if newlo < newhi:
                        visit(j + 1, newlo, newhi, centers + (p * y,))
                    p *= 2

            visit(0, F(0), bound, ())
    need(best is not None, "minimax candidate exists")
    best["feasible_lift_tuples"] = checked
    need(
        (best["error"] + F(1, 2)).numerator // (best["error"] + F(1, 2)).denominator
        == successful_radius,
        "minimax agrees with least integral radius",
    )
    return best


def run():
    for word, m, d, target in (
        ((1, 1, 5), 5, 1, (F(1), F(3))),
        ((1, 3, 3), 5, 1, (F(1), F(3))),
        ((1, 1, 1, 2, 1, 1, 4), 3, -1, (F(5), F(7))),
    ):
        _, control_qs = gauge(word, cycle(word, m, d))
        witness = match(control_qs, target, 0)
        need(
            witness is not None, "all-scale matcher retains native radius-zero control"
        )
        p, q = dyadic_inside(*witness["intervals"][0])
        outputs, why = attempt(word, m, d, p, q, 0)
        need(
            why == "checked"
            and any(set(z["target_values"]) == set(target) for z in outputs),
            "native interval witness decoded by the literal constructor",
        )
    m, d = 3, 295
    w = (1, 1, 2, 2, 1, 3)
    xs = cycle(w, m, d)
    pp, qs = gauge(w, xs)
    bounds, targets = census(len(w), m, d)
    eligible = [(u, ys) for u, ys in targets if (len(u), max(ys)) < (len(w), max(xs))]
    need(len(targets) == 24 and len(eligible) == 5, "complete stated cycle counts")
    print(
        "CENSUS",
        "least_phase_bounds",
        bounds,
        "cycles",
        len(targets),
        "rank_eligible",
        len(eligible),
        "nonfixed",
        sum(len(u) > 1 for u, _ in eligible),
        "Q",
        tuple(map(str, qs)),
        flush=True,
    )
    records = []
    for u, ys in eligible:
        r = first_radius(qs, ys)
        row = match(qs, ys, r)
        p, q = dyadic_inside(*row["intervals"][0])
        outputs, why = attempt(w, m, d, p, q, r)
        need(
            why == "checked"
            and any(set(z["target_values"]) == set(ys) for z in outputs),
            "all-scale interval witness passes source-only constructor",
        )
        optimum = optimal_error(qs, ys, r)
        rec = dict(
            word=u, values=ys, least_radius=r, p=p, q=q, selection=row, optimum=optimum
        )
        records.append(rec)
        print("TARGET", json.dumps(rec, default=str), flush=True)
    need(any(u == (1, 1, 3) for u, _ in eligible), "retained period-three mate present")
    supplied = cycle((1, 1, 3), m, d)
    selected = (0, 1, 2)
    lifts = []
    for i, y in zip(selected, supplied):
        residue = qs[i] - 2 * y
        centered = -(int(qs[i]) % 2)
        lift = (residue - centered) / 2
        need(
            lift.denominator == 1 and (qs[i] - residue) / 2 == y,
            "unrestricted lift representation has exact integral rows",
        )
        need((2 * y + residue) / pp[i] == xs[i], "representation inverse")
        lifts.append(int(lift))
    need(lifts == [-144, -1022, -1607], "representation control lifts")
    nonfixed = [row for row in records if len(row["word"]) > 1]
    expected_errors = {
        (1, 1, 3): F(13275, 1204),
        (1, 2, 2): F(47495, 4506),
        (1, 2, 1, 2, 2, 2): F(174050, 4521),
    }
    need(
        {row["word"]: row["optimum"]["error"] for row in nonfixed} == expected_errors,
        "all three exact all-scale optima",
    )
    need(
        min(row["least_radius"] for row in nonfixed) == 11,
        "all scales fail for every nonfixed lower-rank target at radius ten",
    )
    delta = min(row["optimum"]["error"] for row in nonfixed)
    scaling = []
    for factor in (1, 3, 9, 27, 81):
        expected = (factor * delta + F(1, 2)).numerator // (
            factor * delta + F(1, 2)
        ).denominator
        need(
            all(
                match(
                    tuple(factor * q for q in qs),
                    tuple(factor * y for y in row["values"]),
                    expected - 1,
                )
                is None
                for row in nonfixed
            ),
            "scaled lower-radius impossibility",
        )
        winner = min(nonfixed, key=lambda row: row["optimum"]["error"])
        need(
            match(
                tuple(factor * q for q in qs),
                tuple(factor * y for y in winner["values"]),
                expected,
            )
            is not None,
            "sharp scaled-radius existence",
        )
        scaling.append(dict(factor=factor, forcing=factor * d, least_radius=expected))
    print("SCALING", "sharp_error", str(delta), json.dumps(scaling), flush=True)
    report = dict(
        source=w,
        source_values=xs,
        source_q=qs,
        bounds=bounds,
        census=[dict(word=u, values=ys) for u, ys in targets],
        eligible=records,
        sharp_nonfixed_error=delta,
        scaling=scaling,
    )
    output_path("windows.json").write_text(
        json.dumps(report, default=str, indent=2) + "\n"
    )
