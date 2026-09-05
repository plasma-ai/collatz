#!/usr/bin/env python3
"""CONVERGE 2.9 NEW WORK (2): the DE(b) depth-existence question, decided
exactly on certified continued-fraction digits, plus the generalised C2
obstruction.

The plan's pose asks for exact per-level certificates on the finite range
8 <= j < j_0, and `selector_reduction.md` records only a MEASURED claim ("an
admissible depth always exists") for j <= 30.  Here that question is DECIDED,
for every level in the certified-digit range, by scanning EVERY admissible
depth with exact integer predicates:

    (W)  N = 2(p_{r+1}-p_r) - b - 23 >= 0  and
         2^N q_{r+1}^4 > ( q_j (q_j+q_{j+1}) 9^(m-2) )^4
    (G)  q_j > 2^(m+1)

2^N is never materialised; the comparison is done on exact bit-length bounds,
which makes every YES a proof and every NO a proof (both directions are
bracketed, and any undecided row is reported rather than guessed).

Certified digits come from rigorous rational brackets for ln2/ln3 (atanh series
with explicit tail bounds).  No floats anywhere.
"""

from __future__ import annotations

import json
from fractions import Fraction as F

GAMMA = F(133, 10)


def ln_bounds(x_num, x_den, scale, terms):
    total = 0
    for k in range(terms):
        e = 2 * k + 1
        total += F(2 * scale * x_num ** e, x_den ** e * e)
    e = 2 * terms + 1
    tail = F(2 * scale * x_num ** e, x_den ** e * e) / (
        1 - F(x_num ** 2, x_den ** 2))
    return total, total + tail


def certified_cf(n_terms, scale_bits=2400, series_terms=900):
    scale = 1 << scale_bits
    l2_lo, l2_hi = ln_bounds(1, 3, scale, series_terms)
    a5_lo, a5_hi = ln_bounds(1, 5, scale, series_terms)
    lo = (l2_lo + a5_lo) / l2_hi
    hi = (l2_hi + a5_hi) / l2_lo

    def euclid(fr, count):
        num, den = fr.numerator, fr.denominator
        out = []
        for _ in range(count):
            a = num // den
            out.append(a)
            num, den = den, num - a * den
            if den == 0:
                break
        return out

    tl, th = euclid(lo, n_terms + 8), euclid(hi, n_terms + 8)
    common = []
    for x, y in zip(tl, th):
        if x != y:
            break
        common.append(x)
    return common[:n_terms]


def ladder(cf):
    P, Q = [cf[0]], [1]
    pm, qm = 1, 0
    for a in cf[1:]:
        P.append(a * P[-1] + pm)
        Q.append(a * Q[-1] + qm)
        pm, qm = P[-2], Q[-2]
    return P, Q


def N_of(P, r):
    b = P[r + 1] + P[r] - 2
    return 2 * (P[r + 1] - P[r]) - b - 23


def W_decide(P, Q, r, j):
    """Decide (W) exactly.  Returns True / False / None (undecided bracket)."""
    N = N_of(P, r)
    if N < 0:
        return False
    m = j - r
    rhs = Q[j] * (Q[j] + Q[j + 1]) * 9 ** (m - 2)
    lhs_lo = N + 4 * (Q[r + 1].bit_length() - 1)     # <= log2(2^N q^4)
    lhs_hi = N + 4 * Q[r + 1].bit_length()
    rhs_lo = 4 * (rhs.bit_length() - 1)
    rhs_hi = 4 * rhs.bit_length()
    if lhs_lo >= rhs_hi:
        return True
    if lhs_hi <= rhs_lo:
        return False
    return None                                       # too close to call


def G_holds(Q, r, j):
    return Q[j] > 2 ** (j - r + 1)


def main() -> int:
    failures, rep = [], {}
    cf = certified_cf(120)
    rep["certified_digits"] = len(cf)
    rep["max_digit_in_range"] = max(cf)
    P, Q = ladder(cf)
    JMAX = len(cf) - 2
    rep["j_range"] = [8, JMAX - 1]

    # ---------------- DE(b) decided at every level, all depths -------------
    rows, ok_levels, bad_levels, undecided = [], [], [], []
    for j in range(8, JMAX):
        cert, w_only, g_only, unk = [], 0, 0, 0
        for r in range(3, j - 1):
            w = W_decide(P, Q, r, j)
            g = G_holds(Q, r, j)
            if w is None:
                unk += 1
                continue
            if w and g:
                cert.append(r)
            elif w and not g:
                w_only += 1
            elif g and not w:
                g_only += 1
        rows.append({"j": j, "certifying_depths": cert,
                     "n_certifying": len(cert),
                     "W_but_not_G": w_only, "G_but_not_W": g_only,
                     "undecided": unk})
        if cert:
            ok_levels.append(j)
        else:
            bad_levels.append(j)
        if unk:
            undecided.append(j)

    rep["levels_tested"] = len(rows)
    rep["levels_with_a_certifying_depth"] = len(ok_levels)
    rep["levels_with_NONE"] = bad_levels
    rep["levels_with_undecided_brackets"] = undecided
    rep["all_levels_certified"] = not bad_levels
    rep["depth_multiplicity"] = {
        "min": min(x["n_certifying"] for x in rows),
        "max": max(x["n_certifying"] for x in rows),
    }
    rep["sample_rows"] = rows[:5] + rows[-5:]
    # which leg does the work: the largest certifying depth per level
    rep["largest_certifying_depth_gap"] = [
        {"j": x["j"], "r_max": max(x["certifying_depths"]),
         "m": x["j"] - max(x["certifying_depths"])}
        for x in rows if x["certifying_depths"]
    ][:12]

    # Cond_3 status per level -- (H1) scoping: which levels even need this
    cond3_fail = []
    for j in range(8, JMAX):
        d = Q[j] - 3 * Q[j - 1]
        if d < 0:
            cond3_fail.append(j)
            continue
        # second disjunct 3^d < 49^4 q_{j+1}^4, compared in log2 via exact
        # bit-length brackets (d can be astronomically large, so 3^d is never
        # materialised): log2(3^d) > d*(3/2) and log2(rhs) < 4*6 + 4*bl(q).
        rhs_hi = 24 + 4 * Q[j + 1].bit_length()
        if d * 3 // 2 < rhs_hi:
            # small d: decide exactly
            if 3 ** d < 49 ** 4 * Q[j + 1] ** 4:
                cond3_fail.append(j)
    rep["cond3_failing_levels_count"] = len(cond3_fail)
    rep["cond3_failing_levels"] = cond3_fail[:25]
    rep["uncovered_levels_all_certified"] = all(
        j in ok_levels for j in cond3_fail)
    if not rep["uncovered_levels_all_certified"]:
        rep["uncovered_levels_not_certified"] = [
            j for j in cond3_fail if j not in ok_levels]

    # ---------------- the {1,2}-run structure ------------------------------
    runs, cur = [], 0
    for i, a in enumerate(cf):
        if i == 0:
            continue
        if a <= 2:
            cur += 1
        else:
            if cur:
                runs.append({"end": i - 1, "len": cur})
            cur = 0
    if cur:
        runs.append({"end": len(cf) - 1, "len": cur})
    rep["low_runs"] = {
        "longest": max(r["len"] for r in runs),
        "histogram": {str(L): sum(1 for r in runs if r["len"] == L)
                      for L in range(1, max(r["len"] for r in runs) + 1)},
        "renewal_positions_count": sum(1 for a in cf[1:] if a >= 3),
    }

    # ---------------- O: the generalised obstruction ------------------------
    obs = []
    for n in (10, 12, 15, 20, 30, 60, 120):
        if n > len(cf):
            continue
        prefix = cf[:n]
        A = max(prefix)
        beta = prefix + [2] * (4 * n + 260)
        Pb, Qb = ladder(beta[:min(len(beta), 4 * n + 200)])
        # 1. the 2-tail kills W1 for every depth past the prefix (a proof):
        #    a_{r+1} = 2 gives N_r = -p_r + p_{r-1} - 21 < 0.
        tail_kills = all(N_of(Pb, rr) < 0
                         for rr in range(n, len(Pb) - 2))
        adm = [rr for rr in range(3, len(Pb) - 2) if N_of(Pb, rr) >= 0]
        obs.append({
            "prefix_length": n,
            "max_prefix_digit": A,
            "badly_approximable_constant_A_plus_2": A + 2,
            "L328_dominated": A + 2 <= 358,
            "tail_kills_all_W1_past_prefix": tail_kills,
            "w1_admissible_depths": adm,
            "admissible_count_finite": len(adm),
            "all_admissible_inside_prefix": all(rr < n for rr in adm),
        })
        if not tail_kills:
            failures.append(f"prefix {n}: 2-tail does not kill W1")
        if A + 2 > 358:
            failures.append(f"prefix {n}: digit {A} too large for the estimate")
    rep["generalised_obstruction"] = obs

    # exhibit an explicit killing level for the n=10 witness (C2's j*=950),
    # and for one longer prefix by bisection on the largest admissible depth.
    def first_dead_level(Pb, Qb, adm, hi):
        loj = max(adm) + 2
        # W2's right side strictly increases in j, so once every depth fails it
        # stays failed; bisect on "some depth still passes".
        def alive(jj):
            return any(W_decide(Pb, Qb, rr, jj) is not False for rr in adm)
        if not alive(loj):
            return loj
        if alive(hi):
            return None
        while hi - loj > 1:
            mid = (loj + hi) // 2
            if alive(mid):
                loj = mid
            else:
                hi = mid
        return hi

    kills = []
    for n in (10, 12):
        prefix = cf[:n]
        beta = prefix + [2] * 6000
        Pb, Qb = ladder(beta)
        adm = [rr for rr in range(3, n + 30) if N_of(Pb, rr) >= 0]
        jd = first_dead_level(Pb, Qb, adm, 5500)
        kills.append({"prefix_length": n, "admissible": adm,
                      "first_level_with_no_W_depth": jd,
                      "cond3_first_disjunct_negative_there":
                          (Qb[jd] - 3 * Qb[jd - 1] < 0) if jd else None})
    rep["explicit_killing_levels"] = kills

    rep["status"] = "pass" if not failures else "fail"
    rep["failures"] = failures
    print(json.dumps(rep, indent=2, sort_keys=True))
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
