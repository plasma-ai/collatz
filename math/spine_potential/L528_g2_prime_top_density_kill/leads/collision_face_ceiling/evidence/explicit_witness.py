#!/usr/bin/env python3
"""The explicit pair-balanced germ with E(d) < infinity (Theorem PB4, section
4b of the lead page).

Verifies, in exact integer arithmetic, the finite legs of Theorem PB4:

  xi* = prod_{n>=1} 1^n 0,   eps* = mu(xi*),   d* = 2 + eps*.

Legs checked here:
  A. Structure of xi*: zeros isolated, zero-gap sequence strictly increasing.
  B. Agreement lemma: for every shift k >= 1 and every start i0, the maximal
     run of consecutive i with xi*_i = xi*_{i+k} has at most ONE zero of xi*
     in [i0, i0+L).  (The proof says "at most one"; this is its finite shadow.)
  C. Anti-agreement lemma: those runs have length <= 8 once i0, i0+k >= 6.
  D. The run bound R^sigma_k(i0) <= gamma*(i0+k) + C0 with the CERTIFIED
     rational gamma < 2c/7, computing C0 exactly as a Fraction.
  E. The block-region bound L <= 2n+4 used to close the tail n >= 32.
  F. A direct measurement of the collision score on d* itself.

gamma is a certified rational LOWER bound for 2c/7, c = (5log2(3)-7)/2:
log2(3) > 15849/10000 because 3^10000 > 2^15849 (the corpus's own certificate
on collision_face_ceiling), so 2c/7 > (5*15849/10000 - 7)/7 > 13211/100000.

Standalone driver (not part of main.py's gate), ~10 seconds. The report
defaults to the system temporary directory, never under evidence/.

Usage: python3 explicit_witness.py [REPORT_JSON]
"""

from __future__ import annotations

import json
import sys
import tempfile
from fractions import Fraction
from pathlib import Path

REPORT = (Path(sys.argv[1]) if len(sys.argv) > 1
          else Path(tempfile.gettempdir()) / "explicit_witness.json")

fails: list[str] = []
notes: dict[str, object] = {}


def check(label: str, cond: bool, detail: object = "") -> None:
    if not cond:
        fails.append(f"{label}: {detail}")
        print(f"FAIL {label}: {detail}")


# The certified rational lower bound for 2c/7.
check("cert.log2_3_lower", 3 ** 10000 > 2 ** 15849, "3^10000 > 2^15849")
GAMMA = Fraction(13211, 100000)
# Sanity: gamma must be < the true 2c/7 = (5 log2 3 - 7)/7.  Equivalent exact
# integer form of gamma < (5 log2 3 - 7)/7:  2^(7*13211 + 7*100000) < 3^(5*100000).
check(
    "cert.gamma_below_true",
    2 ** (7 * 13211 + 7 * 100000) < 3 ** (5 * 100000),
    "gamma certificate",
)

# ---------------------------------------------------------------------------
# Build xi* and its derived words.
# ---------------------------------------------------------------------------
NBLOCK = 400                                   # blocks 1..NBLOCK
xi: list[int] = []
zero_positions: list[int] = []
block_start: list[int] = []                    # block_start[n-1] = a_n
for n in range(1, NBLOCK + 1):
    block_start.append(len(xi))
    xi.extend([1] * n)
    zero_positions.append(len(xi))
    xi.append(0)
LEN = len(xi)
notes["xi_len"] = LEN
notes["xi_prefix_24"] = xi[:24]

# A. structure.
check("A.zeros_isolated",
      all(xi[p - 1] == 1 and (p + 1 >= LEN or xi[p + 1] == 1) for p in zero_positions[:-1] if p >= 1),
      "a zero is adjacent to a zero")
gaps = [zero_positions[i + 1] - zero_positions[i] for i in range(len(zero_positions) - 1)]
check("A.gaps_strictly_increasing", all(gaps[i] < gaps[i + 1] for i in range(len(gaps) - 1)), "")
check("A.gap_formula", all(gaps[n - 1] == n + 2 for n in range(1, len(gaps) + 1)), "gap_n != n+2")
check("A.block_start_formula",
      all(block_start[n - 1] == (n - 1) * (n + 2) // 2 for n in range(1, NBLOCK + 1)), "")
notes["first_gaps"] = gaps[:8]
notes["first_zeros"] = zero_positions[:8]


def run_length(sigma: int, k: int, i0: int, limit: int) -> int:
    """Maximal L with xi_i = sigma XOR xi_{i+k} for all i in [i0, i0+L)."""
    L = 0
    while i0 + L + k < limit and (xi[i0 + L] ^ xi[i0 + L + k]) == sigma:
        L += 1
    return L


# ---------------------------------------------------------------------------
# B/C/D/E.  Sweep the certified finite window.  The theorem's tail argument
# covers block index n >= 32, i.e. i0 >= a_32 = 527; the sweep therefore has to
# cover i0 < 527 for every k up to the point where gamma*(i0+k) alone clears
# the crude bound L <= 2*31+4 = 66, i.e. k >= 66/gamma = 499.  We sweep well
# past both, and additionally sweep deep into the tail as a check on the proof.
# ---------------------------------------------------------------------------
I_MAX = 700
K_MAX = 700
GUARD = LEN - K_MAX - 200                      # keep runs away from the truncation

worst_deficit = Fraction(-10**9)               # max over cases of L - gamma*(i0+k)
worst_case = None
max_anti_run = 0
max_anti_case = None
agreement_zero_violations = 0
max_agreement_run_over_2n4 = None
cases = 0

for k in range(1, K_MAX + 1):
    for i0 in range(0, I_MAX + 1):
        for sigma in (0, 1):
            L = run_length(sigma, k, i0, GUARD)
            cases += 1
            deficit = Fraction(L) - GAMMA * (i0 + k)
            if deficit > worst_deficit:
                worst_deficit = deficit
                worst_case = {"sigma": sigma, "k": k, "i0": i0, "L": L}
            if sigma == 1:
                if L > max_anti_run:
                    max_anti_run = L
                    max_anti_case = {"k": k, "i0": i0, "L": L}
            else:
                # B: at most one zero of xi in the left window [i0, i0+L).
                nz = sum(1 for p in zero_positions if i0 <= p < i0 + L)
                if nz > 1:
                    agreement_zero_violations += 1
                # E: L <= 2n+4 where n is the block index containing i0.
                n_at = 1
                lo, hi = 0, NBLOCK - 1
                while lo <= hi:
                    mid = (lo + hi) // 2
                    if block_start[mid] <= i0:
                        n_at = mid + 1
                        lo = mid + 1
                    else:
                        hi = mid - 1
                slack = (2 * n_at + 4) - L
                if max_agreement_run_over_2n4 is None or slack < max_agreement_run_over_2n4:
                    max_agreement_run_over_2n4 = slack

check("B.agreement_at_most_one_zero", agreement_zero_violations == 0, agreement_zero_violations)
check("C.anti_run_bounded", max_anti_run <= 8, max_anti_case)
check("E.block_bound_L_le_2n+4", max_agreement_run_over_2n4 >= 0, max_agreement_run_over_2n4)
notes["cases_swept"] = cases
notes["max_anti_run"] = max_anti_run
notes["max_anti_case"] = max_anti_case
notes["min_slack_2n4_minus_L"] = max_agreement_run_over_2n4
notes["worst_deficit"] = str(worst_deficit)
notes["worst_case"] = worst_case

C0 = worst_deficit if worst_deficit > 0 else Fraction(0)
notes["C0"] = str(C0)
notes["C0_float"] = float(C0)

# The theorem's tail threshold: gamma*a_n >= 2n+4 must hold for every n >= 32.
tail_ok_from = None
for n in range(2, 4000):
    a_n = Fraction((n - 1) * (n + 2), 2)
    if GAMMA * a_n >= 2 * n + 4:
        tail_ok_from = n
        break
check("E.tail_threshold_is_32", tail_ok_from == 32, tail_ok_from)
notes["tail_threshold_n"] = tail_ok_from
notes["a_32"] = (32 - 1) * (32 + 2) // 2

# Final bound on E: the PB3/theorem constant is exactly
# 7/2 + c + (1+log2 3)/2 = 3*log2(3) + 1/2 = 5.254888... — NOT 21/4 = 5.25
# (certificate that 21/4 is too small: 3^12 > 2^19, i.e. log2 3 > 19/12).
# Report the bound as an exact form plus a certified rational enclosure.
check("PB3.constant_certificate", 3**12 > 2**19, "3^12 vs 2^19")
BL = (3**1000000).bit_length() - 1               # floor(10^6 * log2 3)
check("PB3.log2_3_micro_digits", BL == 1584962, BL)
E_BOUND_LO = 7 * C0 + 3 * Fraction(BL, 10**6) + Fraction(1, 2)
E_BOUND_HI = 7 * C0 + 3 * Fraction(BL + 1, 10**6) + Fraction(1, 2)
notes["E_bound_exact_form"] = "7*C0 + 3*log2(3) + 1/2"
notes["E_bound_enclosure"] = [float(E_BOUND_LO), float(E_BOUND_HI)]

# ---------------------------------------------------------------------------
# F.  Direct measurement of the collision score on d* = 2 + mu(xi*).
# Score(s,t,M) = N_{t+M} - D_t*log2(3); compared exactly as
# 2^(N_{t+M}) vs 3^(D_t) is impossible at these sizes, so use the exact
# coefficient pair and a certified rational enclosure of log2(3).
# LO/HI are certified by exact integer power comparisons.
# ---------------------------------------------------------------------------
LO = Fraction(15849, 10000)
HI = Fraction(15850, 10000)
check("F.log2_3_lower", 3 ** 10000 > 2 ** 15849, "")
check("F.log2_3_upper", 3 ** 10000 < 2 ** 15850, "")

eps = []
for x in xi:
    eps.append(x)
    eps.append(1 - x)
d = [2 + b for b in eps]
D = [0]
N = [0]
for x in d:
    D.append(D[-1] + x)
    N.append(N[-1] + x + 1)

T_MEAS = 3000                                  # eps positions scanned
best = None
for t in range(1, T_MEAS):
    # longest previous factor at t, capped by the scan
    cap = T_MEAS - t
    lpf = 0
    arg_s = None
    for s in range(0, t):
        M = 0
        while M < cap and d[s + M] == d[t + M]:
            M += 1
        if M > lpf:
            lpf = M
            arg_s = s
    if lpf == 0:
        continue
    # Upper bound on the score at this t: N_{t+lpf} - D_t*log2(3) <= ... use LO
    # for log2(3) to get the largest possible score.
    score_hi = Fraction(N[t + lpf]) - Fraction(D[t]) * LO
    if best is None or score_hi > best[0]:
        best = (score_hi, t, lpf, arg_s)
notes["measured_scan_T"] = T_MEAS
notes["measured_max_score_upper"] = str(best[0]) if best else None
notes["measured_max_score_upper_float"] = float(best[0]) if best else None
notes["measured_argmax_t_M_s"] = [best[1], best[2], best[3]] if best else None

# The exhibited collision's exact clocks and its exact score: pair balance
# pins N_300 = 1050 and D_240 = 600, so the score is exactly
# 1050 - 600*log2(3) = 99.02249...  (evaluating at the LO side of the log2 3
# enclosure instead gives 99.06, the OVER-estimate side, not a lower bound).
check("PB4.collision_windows", d[208:268] == d[240:300], "")
check("PB4.exact_clocks", (N[300], D[240]) == (1050, 600), (N[300], D[240]))
SCORE_LO = 1050 - 600 * Fraction(BL + 1, 10**6)
SCORE_HI = 1050 - 600 * Fraction(BL, 10**6)
notes["exhibited_score_exact_form"] = "1050 - 600*log2(3)"
notes["exhibited_score_enclosure"] = [float(SCORE_LO), float(SCORE_HI)]

REPORT.write_text(json.dumps({"fails": fails, "notes": notes}, indent=2, default=str) + "\n")
if fails:
    print(f"EXPLICIT WITNESS CHECKS FAILED: {len(fails)}")
    sys.exit(1)
print("EXPLICIT WITNESS PASS")
print(f"  A structure: gaps 3,4,5,... strictly increasing, zeros isolated ({len(zero_positions)} zeros)")
print(f"  B agreement runs contain at most one zero: 0 violations in {cases} swept cases")
print(f"  C anti-agreement runs bounded: max = {max_anti_run} (<= 8)")
print(f"  D worst deficit L - gamma*(i0+k) = {worst_deficit} at {worst_case}")
print(f"    => C0 = {C0} = {float(C0):.6f}, so E(d*) <= 7*C0 + 3*log2(3) + 1/2 "
      f"in ({float(E_BOUND_LO):.6f}, {float(E_BOUND_HI):.6f})")
print(f"  E tail threshold: gamma*a_n >= 2n+4 first at n = {tail_ok_from} (a_32 = {(31*34)//2})")
print(f"  F scan (UPPER-enclosure scores) over eps positions < {T_MEAS}: argmax "
      f"(s, t, M) = ({best[3]}, {best[1]}, {best[2]}); exact clocks (N_300, D_240) = (1050, 600), "
      f"exact score 1050 - 600*log2(3) in ({float(SCORE_LO):.4f}, {float(SCORE_HI):.4f})")
