#!/usr/bin/env python3
"""Independent, refutation-first audit of the prefix-collision candidate proof."""
from __future__ import annotations
import argparse
from collections import Counter, defaultdict
from decimal import Decimal, getcontext
import itertools
import json
import math
from pathlib import Path
import time


def compositions(total: int, length: int, prefix=()):
    if length == 1:
        yield prefix + (total,)
        return
    for x in range(1, total - length + 2):
        yield from compositions(total - x, length - 1, prefix + (x,))


def Ecanon(g: int) -> int:
    return (3**g).bit_length()


def admissible(w) -> bool:
    V = 0
    for t, v in enumerate(w[:-1], 1):
        V += v
        if V < (3**t).bit_length():
            return False
    return True


def address(w) -> int:
    g = len(w)
    E = sum(w)
    mod = 1 << (E + 1)
    c = 0
    V = 0
    for v in w:
        c = (3 * c + (1 << V)) % mod
        V += v
    return (((1 << E) - c) * pow(3**g, -1, mod)) % mod


def clipped(w, d: int):
    rem = d
    out = []
    for v in w:
        if v >= rem:
            out.append(rem)
            return tuple(out)
        out.append(v)
        rem -= v
    # This branch is used only at d=E+1 and returns the full word.
    return tuple(out)


def cycle_minimum_rotation(w):
    g = len(w)
    E = sum(w)
    V = 0
    scores = [(0, 0)]
    for t, v in enumerate(w[:-1], 1):
        V += v
        scores.append((g * V - t * E, t))
    _, r = min(scores)  # deterministic: first minimum
    y = w[r:] + w[:r]
    return r, y


def first_partition_conflict(words, addrs, d):
    mask = (1 << d) - 1
    a_to_c = {}
    c_to_a = {}
    for i, w in enumerate(words):
        a = addrs[i] & mask
        c = clipped(w, d)
        if a in a_to_c and a_to_c[a][0] != c:
            j = a_to_c[a][1]
            return {"direction": "address_implies_code", "d": d,
                    "w": words[j], "w_prime": w, "address_residue": a,
                    "code": a_to_c[a][0], "code_prime": c}
        a_to_c[a] = (c, i)
        if c in c_to_a and c_to_a[c][0] != a:
            j = c_to_a[c][1]
            return {"direction": "code_implies_address", "d": d,
                    "w": words[j], "w_prime": w,
                    "address_residue": c_to_a[c][0], "address_residue_prime": a,
                    "code": c}
        c_to_a[c] = (a, i)
    return None


def dp_counts(g: int, E: int):
    """Independent cumulative-sum DP; returns K and exact P_d for all d."""
    lower = [0] + [Ecanon(t) for t in range(1, g)] + [E]
    F = [[0] * (E + 1) for _ in range(g + 1)]
    F[0][0] = 1
    for t in range(1, g + 1):
        lo = E if t == g else lower[t]
        hi = E - (g - t)
        for V in range(lo, hi + 1):
            F[t][V] = sum(F[t - 1][:V])
    # Q[t][V] = number of suffixes after a valid t-prefix of total V.
    Q = [[0] * (E + 1) for _ in range(g + 1)]
    Q[g][E] = 1
    for t in range(g - 1, -1, -1):
        nt = t + 1
        lo_bar = E if nt == g else lower[nt]
        hi = E - (g - nt)
        for V in range(E + 1):
            lo = max(V + 1, lo_bar)
            Q[t][V] = sum(Q[nt][W] for W in range(lo, hi + 1))
    assert F[g][E] == Q[0][0]
    K = F[g][E]
    rows = {}
    for d in range(2, E + 1):
        P = 0
        for t in range(g):
            nt = t + 1
            lo_bar = E if nt == g else lower[nt]
            hi = E - (g - nt)
            for V in range(0, min(d - 1, E) + 1):
                f = F[t][V]
                if not f:
                    continue
                lo = max(V + 1, d, lo_bar)
                b = sum(Q[nt][W] for W in range(lo, hi + 1))
                P += f * b * b
        rows[d] = P
    rows[E + 1] = K
    return K, rows


def logratio(P: int, K: int, n: int) -> float:
    return math.log2(P) + n - math.log2(K * K + K * (1 << n))


def ols_slope(rows, key, cutoff=0):
    pts = [(r["g"], r[key]) for r in rows if r["g"] >= cutoff]
    sx = sum(x for x, _ in pts); sy = sum(y for _, y in pts)
    sxx = sum(x*x for x, _ in pts); sxy = sum(x*y for x, y in pts)
    n = len(pts)
    return (n*sxy - sx*sy) / (n*sxx - sx*sx)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-g", type=int, default=12)
    ap.add_argument("--max-seconds", type=float, default=400)
    ap.add_argument("--archive", required=True)
    a = ap.parse_args()
    start = time.monotonic()
    if a.max_g < 12:
        raise SystemExit("max-g must be at least the pre-registered 12")
    archive = Path(a.archive)
    failures = []
    exhaustive_rows = []
    mutation = {
        "wrong_clip_d_minus_1_first_distinguished": None,
        "wrong_clip_d_plus_1_first_distinguished": None,
        "d_minus_3_variable_bits_first_counterexample": None,
        "d_minus_2_boundary_checked": True,
        "position_1_frozen_checked": True,
    }

    for g in range(2, a.max_g + 1):
        E = Ecanon(g)
        all_words = list(compositions(E, g))
        good = [w for w in all_words if admissible(w)]
        addrs = [address(w) for w in good]
        rotation_preimages = Counter()
        rotation_bad = None
        for w in all_words:
            r, y = cycle_minimum_rotation(w)
            # Direct average-barrier and corpus barrier checks.
            V = 0
            avg_ok = True
            for t, v in enumerate(y[:-1], 1):
                V += v
                if V * g < t * E:
                    avg_ok = False
                    break
            if not avg_ok or not admissible(y):
                rotation_bad = {"w": w, "r": r, "image": y,
                                "avg_ok": avg_ok, "admissible": admissible(y)}
                break
            rotation_preimages[y] += 1
        max_mult = max(rotation_preimages.values(), default=0)
        if rotation_bad or max_mult > g or len(good) * g < len(all_words):
            failures.append({"leg": "rotation", "g": g, "bad": rotation_bad,
                             "max_multiplicity": max_mult, "K": len(good),
                             "all": len(all_words)})

        first_conflict = None
        support_checks = 0
        for d in range(2, E + 2):
            conflict = first_partition_conflict(good, addrs, d)
            if conflict is not None:
                conflict["g"] = g
                first_conflict = conflict
                failures.append({"leg": "converse", **conflict})
                break
            # Exact code support bookkeeping for d <= E.
            if d <= E:
                codes = {clipped(w, d) for w in good}
                n = d - 2
                masks = set()
                for code in codes:
                    s = 0; markmask = 0
                    for v in code[:-1]:
                        s += v
                        if not (2 <= s <= d - 1):
                            failures.append({"leg": "boundary", "g": g, "d": d,
                                             "code": code, "partial_sum": s})
                            break
                        markmask |= 1 << (s - 2)
                    masks.add(markmask)
                if any(mask >= (1 << n) for mask in masks):
                    failures.append({"leg": "boundary", "g": g, "d": d,
                                     "reason": "mask exceeds d-2 bits"})
                # Correct Hamming-tail support upper bound.
                kmin = max(0, g + n + 1 - E)
                M = sum(math.comb(n, k) for k in range(kmin, min(g - 1, n) + 1))
                if len(codes) > M:
                    failures.append({"leg": "support", "g": g, "d": d,
                                     "occupied": len(codes), "M": M})
                support_checks += 1
                # Mutated d-3-bit boundary: find an actual mark at position 2,
                # which cannot be encoded after deleting that genuine bit.
                if mutation["d_minus_3_variable_bits_first_counterexample"] is None:
                    for w in good:
                        ps = list(itertools.accumulate(w[:-1]))
                        if 2 in ps and d >= 3:
                            mutation["d_minus_3_variable_bits_first_counterexample"] = {
                                "g": g, "d": d, "word": w, "mark_position": 2}
                            break
                # Off-by-one clipping choices must induce a different partition somewhere.
                correct_classes = defaultdict(list)
                minus_classes = defaultdict(list)
                plus_classes = defaultdict(list)
                for i, w in enumerate(good):
                    correct_classes[clipped(w, d)].append(i)
                    minus_classes[clipped(w, max(1, d - 1))].append(i)
                    plus_classes[clipped(w, d + 1)].append(i)
                canon = sorted(sorted(v) for v in correct_classes.values())
                if mutation["wrong_clip_d_minus_1_first_distinguished"] is None and canon != sorted(sorted(v) for v in minus_classes.values()):
                    mutation["wrong_clip_d_minus_1_first_distinguished"] = {"g": g, "d": d}
                if mutation["wrong_clip_d_plus_1_first_distinguished"] is None and canon != sorted(sorted(v) for v in plus_classes.values()):
                    mutation["wrong_clip_d_plus_1_first_distinguished"] = {"g": g, "d": d}
        exhaustive_rows.append({
            "g": g, "E": E, "all_compositions": len(all_words), "K": len(good),
            "cycle_lower_bound": len(all_words) / g,
            "rotation_image_count": len(rotation_preimages),
            "rotation_max_multiplicity": max_mult,
            "depths_checked": E,
            "support_depths_checked": support_checks,
            "converse_first_counterexample": first_conflict,
        })
        if time.monotonic() - start > a.max_seconds:
            failures.append({"leg": "timeout", "after_g": g})
            break

    # High precision constants, derived independently.
    getcontext().prec = 80
    D = Decimal
    ln2 = D(2).ln()
    alpha = D(3).ln() / ln2
    def H(p):
        return -(p * p.ln() + (D(1)-p) * (D(1)-p).ln()) / ln2
    p = (D("2.5") - alpha) / D("1.5")
    Hp = H(p)
    family_h = alpha * H(D(1) / alpha)
    cstar = D("1.5") * (D(1) - Hp)
    entropy_ok = (family_h > D("1.5") and p > D("0.5") and cstar > 0 and
                  abs(cstar - D("0.05282487968648253")) < D("1e-15"))
    if not entropy_ok:
        failures.append({"leg": "entropy_constants", "cstar": str(cstar)})
    mutation["wrong_global_weight_density"] = str(D(1) / alpha)
    mutation["correct_forced_prefix_tail_density"] = str(p)
    mutation["wrong_density_distinguished"] = abs(D(1)/alpha - p) > D("0.01")

    # Independent exact DP at every archived scale, plus finite Cauchy checks.
    archived = json.loads((archive / "prefix_dp_verdict.json").read_text())
    archived_by_g = {r["g"]: r for r in archived["scales"]}
    dp_rows = []
    dp_mismatches = []
    for g in [25, 30, 40, 50, 75, 100, 150, 200]:
        E = Ecanon(g)
        K, Ps = dp_counts(g, E)
        vals = [(logratio(P, K, d - 2), d, P) for d, P in Ps.items()]
        peak_lr, peak_d, _ = max(vals)
        n = math.floor(1.5 * g); d = n + 2
        kmin = max(0, g + n + 1 - E)
        M = sum(math.comb(n, k) for k in range(kmin, min(g - 1, n) + 1))
        P = Ps[d]
        cauchy_exact = P * M >= K * K
        lower_lr = 2*math.log2(K) - math.log2(M) + n - math.log2(K*K + K*(1 << n))
        row = {"g": g, "E": E, "K": K, "peak_d": peak_d,
               "peak_ratio_log2": peak_lr, "chosen_d": d,
               "chosen_ratio_log2": logratio(P, K, n),
               "cauchy_lower_ratio_log2": lower_lr,
               "cauchy_exact": cauchy_exact,
               "support_M": M, "P_chosen": P}
        dp_rows.append(row)
        ar = archived_by_g[g]
        for key in ("peak_d", "chosen_d"):
            if row[key] != ar[key]:
                dp_mismatches.append({"g": g, "key": key, "new": row[key], "archive": ar[key]})
        for key in ("peak_ratio_log2", "chosen_ratio_log2", "cauchy_lower_ratio_log2"):
            if abs(row[key] - ar[key]) > 1e-10:
                dp_mismatches.append({"g": g, "key": key, "new": row[key], "archive": ar[key]})
        if not cauchy_exact:
            failures.append({"leg": "cauchy", "g": g})
        if time.monotonic() - start > a.max_seconds:
            failures.append({"leg": "timeout", "during_dp_g": g})
            break
    if dp_mismatches:
        failures.append({"leg": "dp_reproduction", "mismatches": dp_mismatches})

    slopes = {
        "predicted_asymptotic_cstar": float(cstar),
        "peak_all": ols_slope(dp_rows, "peak_ratio_log2", 0),
        "chosen_all": ols_slope(dp_rows, "chosen_ratio_log2", 0),
        "chosen_tail_g_ge_100": ols_slope(dp_rows, "chosen_ratio_log2", 100),
        "cauchy_lower_tail_g_ge_100": ols_slope(dp_rows, "cauchy_lower_ratio_log2", 100),
    }
    # Empirical match is deliberately weak: exact chosen-depth ratios should
    # show a positive tail slope within 0.01 bits/g of c*. The proof itself is
    # the entropy calculation, not this regression.
    slope_match = (slopes["chosen_tail_g_ge_100"] > 0 and
                   abs(slopes["chosen_tail_g_ge_100"] - float(cstar)) < 0.01 and
                   slopes["peak_all"] > float(cstar))
    if not slope_match:
        failures.append({"leg": "slope_consistency", "slopes": slopes})

    mutation_ok = all([
        mutation["wrong_clip_d_minus_1_first_distinguished"] is not None,
        mutation["wrong_clip_d_plus_1_first_distinguished"] is not None,
        mutation["d_minus_3_variable_bits_first_counterexample"] is not None,
        mutation["wrong_density_distinguished"],
    ])
    if not mutation_ok:
        failures.append({"leg": "mutation_battery", "mutation": mutation})

    converse_ok = not any(f.get("leg") == "converse" for f in failures)
    rotation_ok = not any(f.get("leg") == "rotation" for f in failures)
    result = {
        "converse_ok": converse_ok,
        "rotation_ok": rotation_ok,
        "entropy_ok": entropy_ok,
        "slope_match": slope_match,
        "refutation_found": bool(failures),
        "memo": ("No counterexample found in the four-leg audit; this supports the candidate proof only at tier-0 lead level."
                 if not failures else "At least one audit leg failed; inspect failures."),
        "exhaustive_max_g": a.max_g,
        "exhaustive_rows": exhaustive_rows,
        "entropy": {"alpha": str(alpha), "p": str(p), "H2_p": str(Hp),
                    "family_entropy_rate": str(family_h), "cstar": str(cstar)},
        "dp_rows": dp_rows,
        "dp_mismatches": dp_mismatches,
        "slopes": slopes,
        "mutation_battery": mutation,
        "mutation_ok": mutation_ok,
        "failures": failures,
        "elapsed_seconds": time.monotonic() - start,
    }
    here = Path(__file__).resolve().parent
    (here / "verdict.json").write_text(json.dumps(result, indent=2, default=list) + "\n")
    with (here / "dp_table.txt").open("w") as f:
        f.write("g E log2_peak chosen_d log2_chosen log2_cauchy_lower\n")
        for x in dp_rows:
            f.write(f"{x['g']} {x['E']} {x['peak_ratio_log2']:.12f} {x['chosen_d']} {x['chosen_ratio_log2']:.12f} {x['cauchy_lower_ratio_log2']:.12f}\n")
    print(json.dumps({k: result[k] for k in ("converse_ok", "rotation_ok", "entropy_ok", "slope_match", "refutation_found", "memo", "slopes", "mutation_ok", "elapsed_seconds")}, indent=2))


if __name__ == "__main__":
    main()
