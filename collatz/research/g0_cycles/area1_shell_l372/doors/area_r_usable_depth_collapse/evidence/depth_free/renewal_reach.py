#!/usr/bin/env python3
"""CONVERGE 2.9 NEW WORK: the low-run renewal reach (Theorem R), and the
finite-prefix generalization of the C2 obstruction.

Two new results, both exact-integer:

R (renewal reach).  C7 reaches a renewal digit across a fixed horizon m at the
price of m iterations of L328, whose exponent gamma = 133/10 compounds to
gamma^m -- hence its envelope J_m <= 7m+15, i.e. a renewal digit certifies
level j only if it sits in the last ~1/7 of the prefix.  But the horizon that
matters is precisely the one whose digits are ALREADY KNOWN to be <= 2 (the
low-digit run after the last renewal digit).  On that horizon L328 is needed
only ONCE -- for the single unknown digit a_{j+1} -- and the intervening growth
is explicit:  q_i <= 2q_{i-1}+q_{i-2} <= 3q_{i-1}.  This replaces gamma^m by
(8/5)m and turns the (W2) reach from linear-in-j into linear-in-N (i.e.
exponential in r); (G) then becomes the binding constraint.

O (obstruction, generalized).  C2's countermodel is stated for the first TEN
certified digits.  For ANY prefix length n whose digits are all <= 358, the
same 2-tail construction satisfies L328's inequality (via the
badly-approximable estimate 1/((A+2)q^2)) and kills every W-admissible depth
beyond an explicit level.  So no argument from L328 plus ANY finite certified
prefix can prove DE(b).

Certified CF digits are produced from rigorous rational brackets for ln2 and
ln3 (atanh series with explicit tail bounds), never from floats.
"""

from __future__ import annotations

import json
from fractions import Fraction as F

GAMMA = F(133, 10)
LOG2_3_UPPER = F(8, 5)          # certified in the corpus (L328's window)


# ---------------------------------------------------------------- CF digits --

def ln_bounds(x_num, x_den, scale, terms):
    """Bounds on scale*2*atanh(x) for x = x_num/x_den, with explicit tail.

    2*atanh(x) = 2*sum_{k>=0} x^(2k+1)/(2k+1).  All terms positive, so the
    partial sum is a lower bound; the tail is bounded by the first omitted
    term times 1/(1-x^2).
    """
    total = 0
    for k in range(terms):
        e = 2 * k + 1
        total += F(2 * scale * x_num ** e, x_den ** e * e)
    e = 2 * terms + 1
    tail = F(2 * scale * x_num ** e, x_den ** e * e) / (1 - F(x_num ** 2, x_den ** 2))
    return total, total + tail          # (lower, upper)


def certified_cf(n_terms, scale_bits=2400, series_terms=900):
    """Certified partial quotients of log2(3) = ln3/ln2.

    ln2 = 2 atanh(1/3);  ln3 = ln2 + 2 atanh(1/5).
    Only digits identical for both bracket endpoints are returned, so every
    returned digit is proved.
    """
    scale = 1 << scale_bits
    l2_lo, l2_hi = ln_bounds(1, 3, scale, series_terms)
    a5_lo, a5_hi = ln_bounds(1, 5, scale, series_terms)
    l3_lo, l3_hi = l2_lo + a5_lo, l2_hi + a5_hi
    lo = l3_lo / l2_hi              # < log2 3
    hi = l3_hi / l2_lo              # > log2 3
    assert lo < hi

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
    return common[:n_terms], (lo, hi)


def ladder(cf):
    P, Q = [cf[0]], [1]
    pm, qm = 1, 0
    for a in cf[1:]:
        P.append(a * P[-1] + pm)
        Q.append(a * Q[-1] + qm)
        pm, qm = P[-2], Q[-2]
    return P, Q


# ------------------------------------------------------- the corpus predicates

def bl(x):
    return x.bit_length()


def W_holds_exact(P, Q, r, j):
    """Corpus (W) at (r,j), decided by exact integer comparison.

    N = 2(p_{r+1}-p_r) - b - 23 >= 0  and  2^N q_{r+1}^4 > (q_j(q_j+q_{j+1})9^(m-2))^4.
    2^N is never materialized: we compare bit-length bounds, which is a
    SUFFICIENT test (bl(x)-1 <= log2 x < bl(x)).
    """
    m = j - r
    b = P[r + 1] + P[r] - 2
    N = 2 * (P[r + 1] - P[r]) - b - 23
    if N < 0:
        return False, N
    rhs = Q[j] * (Q[j] + Q[j + 1]) * 9 ** (m - 2)
    # sufficient: N + 4*(bl(q_{r+1})-1) >= 4*bl(rhs)
    return N + 4 * (bl(Q[r + 1]) - 1) >= 4 * bl(rhs), N


def G_holds(Q, r, j):
    return Q[j] > 2 ** (j - r + 1)


# ------------------------------------------------------------------ Theorem R

def theorem_R_reach(P, Q, r, j):
    """The explicit low-run sufficient condition of Theorem R.

    Hypotheses: a_{r+1} >= 3 (so W1 holds) and a_i <= 2 for r+2 <= i <= j.
    Then, with m = j-r and L2Q = an integer upper bound for log2 q_{r+1}:

      log2 q_j    <  log2 q_{r+1} + (8/5)(m-1)                      [3^(m-1) growth]
      log2 q_{j+1} < 9 + gamma*log2 q_j                              [ONE L328 step]
      L = log2( q_j (q_j+q_{j+1}) 9^(m-2) / q_{r+1} )
        <  gamma*log2 q_{r+1} + (8/5)(1+gamma)(m-1) + 4m + 2
      (W2) holds as soon as  N > 4L.
    """
    m = j - r
    b = P[r + 1] + P[r] - 2
    N = 2 * (P[r + 1] - P[r]) - b - 23
    L2Q = F(bl(Q[r + 1]))                      # > log2 q_{r+1}
    L_bound = (GAMMA * L2Q
               + LOG2_3_UPPER * (1 + GAMMA) * (m - 1)
               + 4 * m + 2)
    return N > 4 * L_bound, N, L_bound


def theorem_R_max_m(P, Q, r):
    """Largest m for which Theorem R's (W2) bound and (G) both hold at r."""
    b = P[r + 1] + P[r] - 2
    N = 2 * (P[r + 1] - P[r]) - b - 23
    if N < 0:
        return 0, 0
    L2Q = F(bl(Q[r + 1]))
    # N > 4( gamma*L2Q + (8/5)(1+gamma)(m-1) + 4m + 2 )
    c1 = LOG2_3_UPPER * (1 + GAMMA)            # 8/5 * 143/10 = 1144/50
    # N/4 - gamma*L2Q - 2 > c1*(m-1) + 4m
    slack = F(N, 4) - GAMMA * L2Q - 2
    m_w2 = int((slack + c1) / (c1 + 4))        # largest m with the bound
    # (G): q_{r+1} * F_m > 2^(m+1) using the minimum (all-ones) growth
    fa, fb = 1, 1                              # F_1, F_2
    m_g = 1
    while Q[r + 1] * fa > 2 ** (m_g + 1):
        fa, fb = fb, fa + fb
        m_g += 1
    return m_w2, m_g - 1


def main() -> int:
    failures, rep = [], {}

    NT = 120
    cf, (lo, hi) = certified_cf(NT)
    rep["certified_digits_returned"] = len(cf)
    rep["cf_first_20"] = cf[:20]
    rep["bracket_width_bits"] = -(hi - lo).numerator.bit_length() + \
        (hi - lo).denominator.bit_length()
    # sanity: the certified prefix must match the corpus-known head
    known = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55, 1, 4, 3]
    rep["matches_known_head"] = cf[:len(known)] == known
    if cf[:len(known)] != known:
        failures.append(f"certified CF head disagrees: {cf[:len(known)]}")
    if len(cf) < 60:
        failures.append(f"only {len(cf)} certified digits -- raise precision")

    P, Q = ladder(cf)
    JMAX = len(cf) - 2

    # ---------- the {1,2}-run structure of the actual CF -------------------
    runs, cur = [], 0
    for i, a in enumerate(cf):
        if i == 0:
            continue
        if a <= 2:
            cur += 1
        else:
            if cur:
                runs.append({"end_index": i - 1, "length": cur})
            cur = 0
    if cur:
        runs.append({"end_index": len(cf) - 1, "length": cur})
    rep["low_run_summary"] = {
        "longest_run_of_digits_le_2": max(r["length"] for r in runs),
        "runs_at_least_5": [r for r in runs if r["length"] >= 5],
        "digits_ge_3_positions": [i for i, a in enumerate(cf) if a >= 3],
    }

    # ---------- per-level comparison: C7's (P) vs Theorem R vs exact -------
    rows, p_cert, r_cert, exact_cert = [], 0, 0, 0
    first_gap_P, first_gap_R = None, None
    for j in range(8, JMAX):
        # C7's (P): some m>=2 with 7m+15 <= j and a_{j-m+1} >= 3
        P_ok = any(cf[j - m + 1] >= 3
                   for m in range(2, (j - 15) // 7 + 1)
                   if j - m + 1 >= 1)
        # the natural depth: r+1 = last index <= j with a_{r+1} >= 3
        idx = [i for i in range(1, j + 1) if cf[i] >= 3]
        if not idx:
            rows.append({"j": j, "no_renewal_digit": True})
            continue
        rplus1 = idx[-1]
        r = rplus1 - 1
        low_run_ok = all(cf[i] <= 2 for i in range(r + 2, j + 1))
        R_w2, N, Lb = theorem_R_reach(P, Q, r, j) if r >= 3 and j >= r + 2 \
            else (False, 0, 0)
        R_ok = bool(R_w2 and G_holds(Q, r, j) and low_run_ok and r >= 3
                    and j >= r + 2)
        ex_w, _ = W_holds_exact(P, Q, r, j) if r >= 3 and j >= r + 2 \
            else (False, 0)
        ex_ok = bool(ex_w and G_holds(Q, r, j))
        p_cert += P_ok
        r_cert += R_ok
        exact_cert += ex_ok
        if not P_ok and first_gap_P is None:
            first_gap_P = j
        if not R_ok and first_gap_R is None:
            first_gap_R = j
        rows.append({"j": j, "r": r, "m": j - r, "a_rplus1": cf[rplus1],
                     "low_run_ok": low_run_ok, "P_certifies": P_ok,
                     "R_certifies": R_ok, "exact_W_and_G": ex_ok})
    rep["levels_tested"] = len(rows)
    rep["C7_P_certified"] = p_cert
    rep["theoremR_certified"] = r_cert
    rep["exact_W_G_certified"] = exact_cert
    rep["first_level_P_fails"] = first_gap_P
    rep["first_level_R_fails"] = first_gap_R
    rep["levels_R_wins"] = [x["j"] for x in rows
                            if x.get("R_certifies") and not x.get("P_certifies")]
    rep["levels_exact_wins_over_R"] = [
        x["j"] for x in rows
        if x.get("exact_W_and_G") and not x.get("R_certifies")]
    rep["levels_neither"] = [x["j"] for x in rows
                            if not x.get("exact_W_and_G")
                            and not x.get("P_certifies")]
    rep["sample_rows"] = rows[:6] + rows[-6:]

    # Theorem R must never certify something the exact predicates refuse.
    unsound = [x["j"] for x in rows
               if x.get("R_certifies") and not x.get("exact_W_and_G")]
    rep["theoremR_unsound_levels"] = unsound
    if unsound:
        failures.append(f"Theorem R certifies where (W)/(G) fail: {unsound[:5]}")

    # ---------- the reach comparison, depth by depth ------------------------
    reach = []
    for r in range(3, min(40, len(cf) - 3)):
        if P[r + 1] - 3 * P[r] - 21 < 0:
            continue
        m_w2, m_g = theorem_R_max_m(P, Q, r)
        c7_m = max(0, (r - 15) // 6)          # C7: 7m+15 <= j = r+m
        reach.append({"r": r, "a_rplus1": cf[r + 1],
                      "R_reach_from_W2": m_w2, "R_reach_from_G": m_g,
                      "R_reach": min(m_w2, m_g), "C7_reach": c7_m,
                      "improvement_factor": (min(m_w2, m_g) / c7_m)
                      if c7_m else None})
    rep["reach_comparison"] = reach

    # (the generalized obstruction is carried by de_b_scan.py, not here)

    rep["status"] = "pass" if not failures else "fail"
    rep["failures"] = failures
    print(json.dumps(rep, indent=2, sort_keys=True))
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
