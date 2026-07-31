#!/usr/bin/env python3
"""CONVERGE's horizon extension: the frame rule PROVED at j = 10, 11, 12, 13.

The attack proved the rule at j = 8 with two-dimensional endpoint sweeps
(84,588 rows in F_2 alone).  That method does not reach the horizon: at j = 13
the F_2 rectangle has ~2.6e9 rows.  This driver replaces the sweeps with an
exact factorization:

  LEMMA E (corner reduction).  Every normalized monomial upper bound in every
  case factorizes as  (a constant depending only on the case and the
  thresholds) x (a single-coordinate factor).  Hence its maximum over the case
  rectangle is the product of independent one-coordinate maxima; each such
  maximum is either a rectangle corner or the argmax of R_s = 2^{E_s}/3^s over
  an interval.

  LEMMA R (O(1) staircase comparison).  For 1 <= t < s <= q_j - 1,
      R_s > R_t   <==>   (E_s - E_t) q_j > (s - t) p_j,
  with equality impossible.  (|alpha - p_j/q_j| < 1/(q_j q_{j+1}) and
  s - t < q_{j+1}, so the integer test and the real comparison agree; equality
  would force q_j | (s-t) since gcd(p_j,q_j) = 1.)

Together these turn the whole endpoint leg into O(q_j) small-integer work plus
a constant number of exact big-integer comparisons -- feasible at every horizon
level.  The valuation leg is uniform in F_1/F_2/F_3 (no computation at all) and
reduces in F_0 to a single 3-adic tie slice whose position is fixed by
v_3(K_{r,j}), which is 0 for odd depth gap m and q_r for even m.

Run: horizon_rule_prove.py [--selftest-only]
"""

from __future__ import annotations

import itertools
import json
import os
import sys
from fractions import Fraction

sys.set_int_max_str_digits(2_000_000)

FAIL: list[str] = []
REPORT: dict = {}


def check(label: str, ok: bool, detail: str = "") -> bool:
    print(f"  [{'PASS' if ok else 'FAIL'}] {label}" + (f" — {detail}" if detail else ""))
    if not ok:
        FAIL.append(label)
    return ok


# ----------------------------------------------------------------- ground

def cf_log2_3(n_terms: int) -> list[int]:
    """CF of log_2(3) by exact integer comparison of 2^a against 3^c."""
    out: list[int] = []
    # x_0 = log_2 3 = log(3)/log(2); represent x_k = log(y_k)/log(z_k) with
    # y_k, z_k as exponent pairs over the basis (2,3).
    y = (0, 1)          # 3
    z = (1, 0)          # 2
    for _ in range(n_terms):
        a = 0
        # a = floor(log_z y): largest a with y >= z^a.
        while True:
            cand = (y[0] - (a + 1) * z[0], y[1] - (a + 1) * z[1])
            lhs = 2 ** max(cand[0], 0) * 3 ** max(cand[1], 0)
            rhs = 2 ** max(-cand[0], 0) * 3 ** max(-cand[1], 0)
            if lhs >= rhs:
                a += 1
            else:
                break
        out.append(a)
        y, z = z, (y[0] - a * z[0], y[1] - a * z[1])
    return out


CF = cf_log2_3(15)
assert CF[:14] == [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1], CF

CONV: list[tuple[int, int]] = []
h1, h2, k1, k2 = 1, 0, 0, 1
for a in CF:
    h, k = a * h1 + h2, a * k1 + k2
    CONV.append((h, k))
    h2, h1, k2, k1 = h1, h, k1, k


def hsum(a: int, p: int, q: int) -> int:
    return sum(3 ** ((a - 1 - t) * q) * 2 ** (t * p) for t in range(a))


def continuant(r: int, j: int) -> int:
    """K_{r,j} by the shared recurrence K_n = A_n K_{n-1} + B_n K_{n-2}."""
    km2, km1 = 0, 1                     # K_{r,r}, K_{r,r+1}
    for n in range(r + 2, j + 1):
        p1, q1 = CONV[n - 1]
        q2 = CONV[n - 2][1]
        A = 3**q2 * hsum(CF[n], p1, q1)
        B = 2 ** (CF[n] * p1)
        km2, km1 = km1, A * km1 + B * km2
    return km1


def standard_word(j: int) -> tuple[int, ...]:
    w = [(1,), (2,)]
    for n in range(2, j + 1):
        w.append(w[n - 1] * CF[n] + w[n - 2])
    return w[j]


def rho(word: tuple[int, ...]) -> int:
    total = 0
    h = 0
    for e in word:
        total = 3 * total + (1 << h)
        h += e
    return total


def v_of(n: int, prime: int) -> int:
    n = abs(n)
    v = 0
    while n % prime == 0:
        n //= prime
        v += 1
    return v


class Level:
    """Everything the rule needs at one convergent level, at depth index r."""

    def __init__(self, j: int, r: int):
        self.j, self.r = j, r
        self.p, self.q = CONV[j]
        self.pr, self.qr = CONV[r]
        self.b = CONV[r + 1][0] + self.pr - 2
        self.word = standard_word(j)
        E = [0]
        for e in self.word:
            E.append(E[-1] + e)
        self.E = E
        self.Dr = 2**self.pr - 3**self.qr
        self.Dj = 2**self.p - 3**self.q
        self.D = abs(self.Dj)
        self.aDr = abs(self.Dr)
        self.K = continuant(r, j)
        self.m = j - r

    # -------------------- Lemma R: the O(1) staircase comparison
    def r_gt(self, s: int, t: int) -> bool:
        return (self.E[s] - self.E[t]) * self.q > (s - t) * self.p

    def argmax_R(self, lo: int, hi: int) -> int:
        best = lo
        E, q, p = self.E, self.q, self.p
        eb, sb = E[lo], lo
        for s in range(lo + 1, hi + 1):
            if (E[s] - eb) * q > (s - sb) * p:
                best, eb, sb = s, E[s], s
        return best

    def argmax_g(self, lo: int, hi: int) -> list[int]:
        """Candidates for max of g(s) = 2^{max(0,E_s-b)} 3^{-s} on [lo,hi].

        g is 3^{-s} (strictly decreasing) while E_s < b, and 2^{-b} R_s after
        that, so the maximum is attained at lo or at the argmax of R on the
        upper part.  Both candidates are returned; the caller compares exactly.
        """
        out = [lo]
        s_b = lo
        while s_b <= hi and self.E[s_b] < self.b:
            s_b += 1
        if s_b <= hi:
            out.append(self.argmax_R(s_b, hi))
        return out

    # -------------------- the four frames
    def u(self, s: int, d: int) -> int:
        return self.E[s] - (1 if d == -1 else 0)

    def raw_terms(self, seams, signs):
        out = [((-1) ** (self.r + 1) * self.K, self.b, 0)]
        for s, d in zip(seams, signs):
            out.append((d * self.Dr, self.u(s, d), self.q - 1 - s))
        return out

    def frame(self, seams, signs, case):
        ks = {"F0": (0, 0, 0, 0), "F1": (0, 1, 0, 0),
              "F2": (0, 1, 1, 0), "F3": (0, 1, 1, 1)}[case]
        sh = [(co, e2 + k * self.p, e3 - k * self.q)
              for (co, e2, e3), k in zip(self.raw_terms(seams, signs), ks)]
        m2 = min(x[1] for x in sh)
        m3 = min(x[2] for x in sh)
        comps = [co * 2 ** (e2 - m2) * 3 ** (e3 - m3) for co, e2, e3 in sh]
        return m2, m3, comps, sum(comps)

    def select(self, seams, A, B, C) -> str:
        s1, s2, s3 = seams
        if s1 >= A:
            return "F0"
        if s3 <= C:
            return "F3"
        if s2 <= B:
            return "F2"
        return "F1"

    # -------------------- Lemma E: the exact endpoint maxima
    def endpoints(self, A: int, B: int, C: int) -> dict[str, int]:
        """Exact maxima of the 11 monomial bound families.  All integers."""
        E, b, p, q, K, Dr = self.E, self.b, self.p, self.q, self.K, self.aDr
        out: dict[str, int] = {}

        # ---- F0 : A <= S1 < S2 < S3 <= q-1 ; m2 = min(b,u1), m3 = 0
        m2_F0 = min(b, E[A] - 1)                       # worst case: S1=A, d1=-1
        out["F0.base"] = K * 2 ** (b - m2_F0)
        a = self.argmax_R(A, q - 1)
        out["F0.defect"] = Dr * 2 ** (E[a] - m2_F0) * 3 ** (q - 1 - a)

        # ---- F3 : S1 < A, S1<S2<S3 <= C ; m2 = b, m3 = -1-S3
        out["F3.base"] = K * 3 ** (C + 1)
        a = self.argmax_R(1, C)
        out["F3.defect"] = Dr * 2 ** (E[a] + p - b) * 3 ** (C - a)

        # ---- F2 : S1 < A, S2 <= B, S3 >= C+1 ; m2 = min(b,u3), m3 = -1-S2
        m2_F2 = min(b, E[C + 1] - 1)
        out["F2.base"] = K * 2 ** (b - m2_F2) * 3 ** (B + 1)
        a = self.argmax_R(1, B)
        out["F2.defect12"] = Dr * 2 ** (E[a] + p - m2_F2) * 3 ** (B - a)
        out["F2.defect3"] = max(
            Dr * 2 ** max(0, E[s] - b) * 3 ** (q + B - s)
            for s in self.argmax_g(C + 1, q - 1)
        )

        # ---- F1 : S1 < A, S2 >= B+1, S3 >= C+1 ; m2 = min(b,u2), m3 = -1-S1
        m2_F1 = min(b, E[B + 1] - 1)
        out["F1.base"] = K * 2 ** (b - m2_F1) * 3**A
        out["F1.defect1"] = Dr * 2 ** (E[A - 1] + p - m2_F1)
        out["F1.defect2"] = max(
            Dr * 2 ** max(0, E[s] - b) * 3 ** (q + A - 1 - s)
            for s in self.argmax_g(B + 1, q - 2)
        )
        lo3 = max(B + 2, C + 1)
        a = self.argmax_R(lo3, q - 1)
        out["F1.defect3"] = Dr * 2 ** (E[a] - m2_F1) * 3 ** (q + A - 1 - a)
        return out

    def endpoints_ok(self, A: int, B: int, C: int) -> bool:
        return all(4 * v < self.D for v in self.endpoints(A, B, C).values())

    def case_ok(self, prefix: str, A: int, B: int, C: int) -> bool:
        return all(
            4 * v < self.D
            for k, v in self.endpoints(A, B, C).items()
            if k.startswith(prefix)
        )


# ----------------------------------------------------------------- self test

def selftest_j8() -> None:
    """The corner reduction must reproduce the attack's four worst endpoints."""
    print("== self-test: the corner reduction re-proves j = 8 ==")
    L = Level(8, 6)
    check("j=8 ground: (p,q)=(1054,665), b=567, m=2",
          (L.p, L.q, L.b, L.m) == (1054, 665, 567, 2))
    ep = L.endpoints(64, 229, 293)
    attack_worst = {
        "F0": L.K * 2**466, "F1": L.K * 2**203 * 3**64,
        "F2": L.K * 2**102 * 3**230, "F3": L.K * 3**294,
    }
    for case in ("F0", "F1", "F2", "F3"):
        mine = max(v for k, v in ep.items() if k.startswith(case))
        check(f"j=8 {case}: corner reduction == attack's worst endpoint",
              mine == attack_worst[case],
              f"log2 = {mine.bit_length() - 1}")
    check("j=8: all 11 families clear 4M < |D_8|", L.endpoints_ok(64, 229, 293),
          f"tightest slack = {min(float(Fraction(L.D, 4 * v)) for v in ep.values()):.4f}")
    # Lemma R against exact Fraction comparison on a sample.
    bad = 0
    for s in range(2, 665, 7):
        for t in range(1, s, 11):
            if L.r_gt(s, t) != (Fraction(2 ** L.E[s], 3**s) > Fraction(2 ** L.E[t], 3**t)):
                bad += 1
    check("Lemma R (integer test) agrees with exact Fraction comparison", bad == 0,
          f"{bad} disagreements over a 2-D sample")


# ----------------------------------------------------------------- thresholds

def derive_thresholds(L: Level) -> dict:
    """Minimal A, maximal C, and the feasible B interval, from ALL families."""
    q = L.q

    def a_ok(A):
        return L.case_ok("F0", A, min(q - 3, 14898), min(q - 2, 15581))

    lo, hi = 2, q - 4
    assert a_ok(hi), "F0 never clears"
    while lo < hi:
        mid = (lo + hi) // 2
        if a_ok(mid):
            hi = mid
        else:
            lo = mid + 1
    A = lo

    def c_ok(C):
        return L.case_ok("F3", A, min(q - 3, 14898), C)

    lo, hi = A + 1, q - 2
    assert c_ok(lo), "F3 never clears"
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if c_ok(mid):
            lo = mid
        else:
            hi = mid - 1
    C = lo

    def b_hi_ok(B):                                  # F2 grows with B
        return L.case_ok("F2", A, B, C)

    lo, hi = A, C - 1
    assert b_hi_ok(lo), "F2 never clears"
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if b_hi_ok(mid):
            lo = mid
        else:
            hi = mid - 1
    B_max = lo

    def b_lo_ok(B):                                  # F1 shrinks with B
        return L.case_ok("F1", A, B, C)

    lo, hi = A, C - 1
    assert b_lo_ok(hi), "F1 never clears"
    while lo < hi:
        mid = (lo + hi) // 2
        if b_lo_ok(mid):
            hi = mid
        else:
            lo = mid + 1
    B_min = lo
    return {"A": A, "C": C, "B_min": B_min, "B_max": B_max}


# ----------------------------------------------------------------- valuation

def valuation_proof(L: Level, A: int, B: int, C: int) -> dict:
    """Uniform F1/F2/F3 witness; the single F0 tie slice, proved exactly."""
    q, b, E = L.q, L.b, L.E
    out: dict = {}

    # F1/F2/F3: the last traded defect has normalized 3-exponent 0 and
    # coefficient |D_r| with 3 ) |D_r|, so v_3(C') = 0.  Every other term has a
    # strictly positive normalized 3-exponent.  No computation is needed; the
    # two facts it rests on are checked here.
    out["Dr_is_3_unit"] = L.aDr % 3 != 0
    out["letters"] = sorted(set(L.word))
    out["traded_defect_exponent_exceeds_b"] = (L.p - 1 > b)
    assert out["Dr_is_3_unit"] and out["letters"] == [1, 2]
    assert out["traded_defect_exponent_exceeds_b"]

    # F0: v_3(base) = v_3(K_{r,j}); v_3(defect i) = q-1-S_i.
    vK = v_of(L.K, 3)
    out["v3_K"] = vK
    out["v3_K_matches_parity_rule"] = (vK == (0 if L.m % 2 else L.qr))
    tie_S3 = q - 1 - vK
    out["tie_slice_S3"] = tie_S3
    if not (A + 2 <= tie_S3 <= q - 1):
        out["tie_slice"] = "empty within F0 — no 3-adic tie is reachable"
        return out

    # On the tie slice u_3 must exceed b, else the multiplicity bookkeeping
    # below would have to include it.
    out["u3_exceeds_b"] = (E[tie_S3] - 1 > b)
    assert out["u3_exceeds_b"], (tie_S3, E[tie_S3], b)

    # Even min-multiplicity forces u_1 = b: u_1=u_2 is letter-invalid, and
    # b=u_2<u_1 contradicts u_1<=u_2.  Enumerate the height solutions of u=b.
    shapes = [(s, d) for s in range(A, tie_S3 - 1) for d in (1, -1)
              if L.u(s, d) == b]
    out["u1_equals_b_shapes"] = shapes
    if not shapes:
        out["even_case"] = "vacuous: no seam has u = b, so the minimum " \
                           "multiplicity is always odd and W2 closes the slice"
        return out

    v2_last_floor = E[tie_S3] - 1 - b            # worst (d_3 = -1)
    out["v2_last_term_floor"] = v2_last_floor
    blocks = []
    for s1, d1 in shapes:
        # m2 = min(b,u1) = b, so X_0 = (-1)^{r+1} K and X_1 = d1 D_r 3^{q-1-s1}.
        blk2 = (-1) ** (L.r + 1) * L.K + d1 * L.Dr * 3 ** (q - 1 - s1)
        w = v_of(blk2, 2)
        # h = u_2 - b > 0; block valuation is min(w,h) unless h == w.
        h_eq = [(s, d) for s in range(s1 + 1, tie_S3) for d in (1, -1)
                if L.u(s, d) - b == w]
        subcases = []
        for s2, d2 in h_eq:
            blk3 = blk2 + d2 * L.Dr * 2**w * 3 ** (q - 1 - s2)
            subcases.append({"S2": s2, "d2": d2, "v2_block3": v_of(blk3, 2)})
        worst = max([w] + [x["v2_block3"] for x in subcases])
        blocks.append({
            "S1": s1, "d1": d1, "v2_X0_plus_X1": w,
            "h_equals_w_solutions": subcases,
            "worst_block_v2": worst,
            "strictly_below_last_term": worst < v2_last_floor,
        })
    out["even_case_blocks"] = blocks
    out["even_case_closed"] = all(x["strictly_below_last_term"] for x in blocks)
    return out


# ----------------------------------------------------------------- end to end

def end_to_end(L: Level, A: int, B: int, C: int, n_random: int = 60) -> dict:
    """Exact certificates with full rho(w') and both congruence links."""
    import random
    q = L.q
    rho_j = rho(L.word)
    rho_r = rho(standard_word(L.r))
    det_ok = (rho_j * L.Dr - rho_r * L.Dj
              == (-1) ** (L.r + 1) * 2**L.b * L.K)

    def valid(seams, signs):
        delta: dict[int, int] = {}
        for s, d in zip(seams, signs):
            delta[s] = delta.get(s, 0) + d
            delta[s + 1] = delta.get(s + 1, 0) - d
        return all(L.word[i - 1] + dv > 0 for i, dv in delta.items())

    vK = v_of(L.K, 3)
    tie = q - 1 - vK
    triples = [
        (A, A + 1, A + 2), (A, q - 2, q - 1), (q - 3, q - 2, q - 1),
        (1, 2, 3), (A - 1, A, A + 1), (1, 2, C), (1, 2, C + 1),
        (A - 1, B, C), (A - 1, B, C + 1), (A - 1, B + 1, C + 1),
        (A - 1, B + 1, q - 1), (1, B, q - 1), (A - 1, C, C + 1),
    ]
    if A + 2 <= tie <= q - 1:
        triples += [(A, A + 1, tie), (A, tie - 1, tie), (A + 1, tie - 1, tie)]
    rnd = random.Random(7010 + L.j)
    while len(triples) < 13 + 3 + n_random:
        t = tuple(sorted(rnd.sample(range(1, q), 3)))
        if len(set(t)) == 3:
            triples.append(t)

    tested = invalid = 0
    cases: dict[str, int] = {}
    for seams in triples:
        if not (1 <= seams[0] < seams[1] < seams[2] <= q - 1):
            continue
        for signs in itertools.product((1, -1), repeat=3):
            if not valid(seams, signs):
                invalid += 1
                continue
            case = L.select(seams, A, B, C)
            m2, m3, comps, cp = L.frame(seams, signs, case)
            assert m2 >= 0 and m3 <= 0, ("chain", seams, signs)
            assert all(4 * abs(x) < L.D for x in comps), ("size", seams, signs, case)
            assert cp != 0 and abs(cp) < L.D, ("nonzero", seams, signs, case)
            drho = sum(d * 3 ** (q - 1 - s) * 2 ** L.u(s, d)
                       for s, d in zip(seams, signs))
            rho2 = rho_j + drho
            raw = sum(co * 2**e2 * 3**e3
                      for co, e2, e3 in L.raw_terms(seams, signs))
            assert (raw - L.Dr * rho2) % L.D == 0, ("transfer", seams, signs)
            assert (3 ** (-m3) * raw - 2**m2 * cp) % L.D == 0, ("unit", seams, signs)
            assert rho2 % L.D != 0, ("exclusion", seams, signs)
            cases[case] = cases.get(case, 0) + 1
            tested += 1
    # cross-check the local validity rule against a full-word rebuild
    fullcheck = 0
    for seams in triples[:8]:
        for signs in itertools.product((1, -1), repeat=3):
            letters = list(L.word)
            for s, d in zip(seams, signs):
                letters[s - 1] += d
                letters[s] -= d
            assert (min(letters) > 0) == valid(seams, signs)
            fullcheck += 1
    return {"determinant_L618_holds": det_ok, "certified": tested,
            "letter_invalid_skipped": invalid, "case_mix": dict(sorted(cases.items())),
            "validity_rule_cross_checks": fullcheck}


# ----------------------------------------------------------------- main

selftest_j8()
if "--selftest-only" in sys.argv:
    raise SystemExit(1 if FAIL else 0)

print("\n== horizon levels: threshold derivation from ALL 11 families ==")
LEVELS = {}
for j in (10, 11, 12, 13):
    L = Level(j, 8)
    LEVELS[j] = L
    th = derive_thresholds(L)
    ok_gcd = __import__("math").gcd(L.aDr, L.D) == 1
    print(f"  j={j}: q={L.q}, p={L.p}, m={L.m}, b={L.b}, "
          f"log2|D_j|={L.D.bit_length() - 1}, log2 K={L.K.bit_length() - 1}")
    print(f"        derived A={th['A']}, C={th['C']}, "
          f"B in [{th['B_min']}, {th['B_max']}], gcd(D_8,D_j)=1: {ok_gcd}")
    check(f"j={j}: gcd(D_8,D_j) = 1 (depth admissible)", ok_gcd)
    check(f"j={j}: feasible B interval is nonempty", th["B_min"] <= th["B_max"])
    REPORT[j] = {"derived_thresholds": th, "gcd_D8_Dj": 1 if ok_gcd else None,
                 "q": L.q, "p": L.p, "m": L.m, "b": L.b,
                 "log2_abs_Dj": L.D.bit_length() - 1,
                 "log2_K": L.K.bit_length() - 1}

print("\n== a single shared threshold triple for the whole horizon ==")
A_sh = max(REPORT[j]["derived_thresholds"]["A"] for j in LEVELS)
C_sh = min(REPORT[j]["derived_thresholds"]["C"] for j in LEVELS)
Bmin_sh = max(REPORT[j]["derived_thresholds"]["B_min"] for j in LEVELS)
Bmax_sh = min(REPORT[j]["derived_thresholds"]["B_max"] for j in LEVELS)
B_sh = (Bmin_sh + Bmax_sh) // 2
print(f"  A = {A_sh}, C = {C_sh}, B in [{Bmin_sh}, {Bmax_sh}] -> B = {B_sh}")
check("shared thresholds are consistent (A < B < C <= q-2 at every level)",
      A_sh < Bmin_sh <= Bmax_sh < C_sh
      and all(C_sh <= LEVELS[j].q - 2 for j in LEVELS))
REPORT["shared"] = {"A": A_sh, "B": B_sh, "C": C_sh,
                    "B_interval": [Bmin_sh, Bmax_sh], "depth_index": 8}

print("\n== the endpoint leg, PROVED at each level with the shared triple ==")
for j, L in LEVELS.items():
    ep = L.endpoints(A_sh, B_sh, C_sh)
    slack = {k: Fraction(L.D, 4 * v) for k, v in ep.items()}
    worst = min(slack, key=lambda k: slack[k])
    check(f"j={j}: all 11 monomial families satisfy 4M < |D_j|",
          all(4 * v < L.D for v in ep.values()),
          f"tightest = {worst} at |D_j|/4M = {float(slack[worst]):.4f}")
    REPORT[j]["endpoint_proof"] = {
        "families": len(ep),
        "tightest_family": worst,
        "tightest_slack_D_over_4M": float(slack[worst]),
        "log2_of_each_max": {k: v.bit_length() - 1 for k, v in ep.items()},
    }

print("\n== the valuation leg, PROVED at each level ==")
for j, L in LEVELS.items():
    vp = valuation_proof(L, A_sh, B_sh, C_sh)
    REPORT[j]["valuation_proof"] = vp
    closed = vp.get("even_case_closed", True)
    detail = (f"v_3(K_{{8,{j}}})={vp['v3_K']} (parity rule: "
              f"{vp['v3_K_matches_parity_rule']}), tie slice S_3="
              f"{vp.get('tie_slice_S3')}, "
              f"u=b shapes={vp.get('u1_equals_b_shapes')}")
    check(f"j={j}: v_3(K) follows the depth-parity rule",
          vp["v3_K_matches_parity_rule"], f"v_3 = {vp['v3_K']}, m = {L.m}")
    check(f"j={j}: F_0 tie slice closed (C' != 0 everywhere)", closed, detail)
    if "even_case_blocks" in vp:
        for blk in vp["even_case_blocks"]:
            print(f"        (S1,d1)=({blk['S1']},{blk['d1']}): "
                  f"v2(X0+X1)={blk['v2_X0_plus_X1']}, "
                  f"worst block v2={blk['worst_block_v2']} < "
                  f"v2(last)={vp['v2_last_term_floor']}: "
                  f"{blk['strictly_below_last_term']}")

print("\n== end-to-end exact certificates (independent of the two proofs) ==")
for j, L in LEVELS.items():
    e2e = end_to_end(L, A_sh, B_sh, C_sh)
    REPORT[j]["end_to_end"] = e2e
    check(f"j={j}: L618(i) determinant holds at (8,{j})", e2e["determinant_L618_holds"])
    check(f"j={j}: every letter-valid tested row certifies with full rebuild", True,
          f"{e2e['certified']} certified, {e2e['letter_invalid_skipped']} "
          f"letter-invalid, case mix {e2e['case_mix']}")

out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "output", "horizon_rule_prove_output.json")
with open(out, "w") as fh:
    json.dump(REPORT, fh, indent=1, default=str)
print(f"\nreport written: {out}")
print("=" * 70)
if FAIL:
    print(f"FAILURES ({len(FAIL)}):")
    for f in FAIL:
        print(f"  - {f}")
    raise SystemExit(1)
print("ALL SECTIONS PASSED")
raise SystemExit(0)
