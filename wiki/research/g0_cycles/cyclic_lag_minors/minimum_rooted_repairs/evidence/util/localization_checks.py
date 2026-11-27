"""Exact localization, exchange, pair and interior-conductor checks."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
from common import (need, norm, cycle_of, rotate_to_min, prefix_S,
                    first_contraction, L2171, contexts, christoffel)
ASSETS = Path(__file__).resolve().parents[1] / "assets"

def pair_test(word, mu=3, forcing=1):
    word, _ = rotate_to_min(word, mu, forcing)
    _, _, x = cycle_of(word, mu, forcing)
    best = None
    count = 0
    for i in range(len(word)):
        for j in range(i + 1, len(word)):
            z = x[i] - x[j]
            need(z != 0, "primitive labels")
            val = norm(z)
            count += val < 1
            if best is None or val < best[0]:
                best = val, i, j, contexts(word, i, j, 2 * len(word)), z
    return dict(minimum=str(x[0]), best_norm=str(best[0]), pair=best[1:3],
                common_context=best[3], difference=str(best[4]), subunit_pairs=count)


def certificate_tests():
    results = {}
    cases = {"19/5": [1, 1, 3], "5/7": [1, 3],
             "length17": [4, 1, 1, 1, 1, 2, 2, 1, 2, 1, 1, 2, 1, 1, 1, 2, 3],
             "306": list(L2171)}
    for name, w in cases.items():
        results[name] = pair_test(w)
    need(F(results["19/5"]["best_norm"]) == F(1, 5), "exact 19/5 pair norm")
    need(F(results["5/7"]["best_norm"]) == F(1, 7), "exact 5/7 pair norm")
    need(F(results["length17"]["minimum"]) == F(207736163, 5077565),
         "declared length17 minimum")
    need(results["length17"]["pair"] == (4, 16)
         and F(results["length17"]["difference"]) == F(-33941748, 5077565)
         and F(results["length17"]["best_norm"]) == F(2828479, 5077565),
         "declared exact length17 certificate")
    need(F(1478, 1000) < F(results["306"]["best_norm"]) < F(1479, 1000),
         "exact enclosure of the smallest 306 pair norm")
    need(F(results["length17"]["best_norm"]) < 1, "length17 exact pair excludes")
    need(F(results["306"]["best_norm"]) > 1, "306 defeats all bare pair norms")
    w, m = rotate_to_min(list(L2171))
    _, _, x = cycle_of(w)
    need(1438 < m < 1439, "declared original minimum enclosure")
    need([w[j % len(w)] for j in range(-1, 7)] == [2, 1, 1, 1, 1, 1, 2, 1],
         "eight-row quadratic context")
    Q = x[-1] * x[4] - 3 * x[0] * x[2]
    need(Q == -(m + 65) / 48, "partial quadratic identity")
    need(norm(Q) == (m + 65) / 1536 < 1, "306 partial quadratic excludes")
    q = m.denominator
    need(norm(q * q * Q) == q * q * norm(Q) >= 1, "quadratic clearing charge")
    results["306"]["quadratic_norm"] = str(norm(Q))
    results["306"]["quadratic_threshold"] = 1471
    results["306"]["cleared_forcing"] = str(q)
    native = [([1, 2], 3, -1), ([1, 1, 1, 2, 1, 1, 4], 3, -1),
              ([1, 2], 3, 1), ([1, 1, 1, 2, 1, 1, 4], 3, 1),
              ([1, 1, 5], 5, 1), ([1, 3, 3], 5, 1),
              ([1, 1, 3], 3, 5), ([1, 3], 3, 7)]
    for w, mu, c in native:
        row = pair_test(w, mu, c)
        need(F(row["best_norm"]) >= 1, "native nonzero integral norm floor")
    return results


def exchange_tests():
    count = 0
    for k in range(2, 161):
        for a in range((3 ** k).bit_length(), (3 ** k).bit_length() + 3):
            if gcd(k, a) != 1:
                continue
            w = christoffel(k, a)
            h = pow(a, -1, k)
            v = w[h:] + w[:h]
            b = [0]
            bp = [0]
            for e, ep in zip(w, v):
                b.append(b[-1] + e)
                bp.append(bp[-1] + ep)
            t = k - h
            need(all(bp[i] - b[i] == (i == t) for i in range(k + 1)),
                 "single prefix transfer")
            D, S, x = cycle_of(w)
            _, Sp, xp = cycle_of(v)
            need(Sp - S == 3 ** (k - 1 - t) * 2 ** b[t], "monomial exchange")
            need(D > 1 and gcd(D, Sp - S) == 1, "positive primitive class excluded")
            need(xp[0] == x[h], "actual cyclic rotation")
            count += 1
    # Native negative conductor is not excluded by |D|=1.
    D, S, x = cycle_of([1, 2], 3, -1)
    need(D == -1 and x == [F(5), F(7)], "native minus cycle survives")
    # A changed forcing pays the same conductor.
    w = christoffel(5, 8)
    D, _, x = cycle_of(w)
    _, _, cleared = cycle_of(w, 3, D)
    need(all(y.denominator == 1 for y in cleared), "offset mechanical realization")
    need(count == 288, "complete declared mechanical-word domain")
    need(w == [1, 2, 1, 2, 2] and D == 13
         and cleared == list(map(F, [319, 485, 367, 557, 421])),
         "literal forcing-13 mechanical control")
    return dict(mechanical_cases=count, k_max=160, extra_exponents=2,
                offset_word=w, offset_forcing=D, offset_labels=[str(x) for x in cleared])


def localization_gap_tests():
    p = 1
    for j in range(1, 12001):
        p *= 3
        b = p.bit_length()
        need(6 * (2 ** b - p) > j, "exact small localization gap")
    # The written tail uses these integer inequalities, not floating logs.
    need(3 ** 12 > 2 ** 19, "lower slope 19/12")
    need(3 ** 17 < 2 ** 27, "upper slope 27/17")
    need(F(27, 17) + F(1, 12000) < F(8, 5), "tail lies in sector")
    need(12000 < 2 ** 14 and 57000 > 55299 + 17 * 14,
         "base of cubed gap inequality")
    need(12001 ** 17 < 27 * 12000 ** 17, "tail monotonicity")
    return dict(exact_j_max=12000, tail="conditional on L2921 first assertion")


def cycles_for(c, upper=4000, cap=4000):
    """Enumerate the declared forcing/minimum domain using resolved basins."""
    resolved = set()
    cycles = {}
    for seed in range(1, upper, 2):
        if seed in resolved:
            continue
        path, seen, x = [], {}, seed
        while x not in resolved and x not in seen and len(path) < cap:
            seen[x] = len(path)
            path.append(x)
            y = 3 * x + c
            x = y >> ((y & -y).bit_length() - 1)
        if x in seen:
            cyc = path[seen[x]:]
            m = min(cyc)
            if m < upper:
                at = cyc.index(m)
                cyc = cyc[at:] + cyc[:at]
                w = [((3 * n + c) & -(3 * n + c)).bit_length() - 1 for n in cyc]
                cycles[m] = cyc, w
        if x in resolved or x in seen:
            resolved.update(path)
    return list(cycles.values())


def interior_tests():
    seam, inner = 0, 0
    rows = []
    for c in range(1, 400, 2):
        if c % 3 == 0:
            continue
        for x, w in cycles_for(c):
            m, k = x[0], len(w)
            j, b = first_contraction(w)
            need(j is not None, "positive forcing closure contracts")
            if j == k:
                seam += 1
                continue
            inner += 1
            kap = (x[j] - m) // 2
            s1, _ = prefix_S(w, j)
            s2, e2 = prefix_S(w[j:], k - j)
            d1, d2 = 2 ** b - 3 ** j, 2 ** e2 - 3 ** (k - j)
            D = 2 ** sum(w) - 3 ** k
            need(kap > 0 and d2 > 0, "interior positivity")
            need(c * s1 == d1 * m + 2 ** (b + 1) * kap, "prefix identity")
            need(c * s2 == d2 * m - 2 * 3 ** (k - j) * kap, "suffix identity")
            need(c * (d2 * s1 - d1 * s2) == 2 * D * kap, "cross determinant")
            z1, z2 = F(c * s1, d1), F(c * s2, d2)
            q1, q2 = d1 // gcd(d1, kap), d2 // gcd(d2, kap)
            need((z1.denominator, z2.denominator) == (q1, q2), "split denominators")
            need(0 < z2 < m < z1, "strict rational target")
            fw, h = contexts(w, 0, j, k)
            mod = 2 ** (fw + 1) * 3 ** h
            need((2 * kap) % mod == 0, "shared context divisor")
            need(6 * kap < c * j, "charged gap window")
            need(2 * kap < F(c * s1, 2 ** b), "exact prefix gap window")
            rows.append(dict(c=c, m=m, K=k, j=j, kappa=kap, future=fw, past=h,
                             q1=str(q1), q2=str(q2), word=w,
                             unit_gap_window=6 * kap < j,
                             normalized_min_above_33=m > 33 * c))
    need((seam, inner) == (440, 405), "declared census, with period cap 4000")
    summary = dict(seam=seam, interior=inner, forcing_upper=400,
                   minimum_upper=4000, odd_period_cap=4000,
                   suffix_nonintegral=sum(r["q2"] != "1" for r in rows),
                   both_nonintegral=sum(r["q1"] != "1" and r["q2"] != "1" for r in rows),
                   context_empty=sum(r["future"] == r["past"] == 0 for r in rows),
                   unit_window=sum(r["unit_gap_window"] for r in rows),
                   unit_window_examples=[r for r in rows if r["unit_gap_window"]][:5],
                   split_example=next(r for r in rows if r["c"] == 19 and r["m"] == 5))
    need((summary["suffix_nonintegral"], summary["both_nonintegral"],
          summary["context_empty"]) == (374, 240, 226),
         "declared interior denominator and empty-context counts")
    for witness in json.loads((ASSETS / "interior_witnesses.json").read_text()):
        rec = next(r for r in rows if r["c"] == witness["c"] and r["m"] == witness["m"])
        need(rec["word"] == witness["word"], "retained interior word")
        need(rec["j"] == witness["j"] and rec["kappa"] == witness["kappa"],
             "retained interior gap and first contraction")
    return summary
