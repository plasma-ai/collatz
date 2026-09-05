#!/usr/bin/env python3
"""N1 -- the actual-corner (TC) countermodel, exact.

CONVERGE 154.2, this seat.  Tier 0, author-recorded.

Builds one explicit word at the ACTUAL corner cell (K,A) = (q',p') of the
L229 ledger row and certifies, with exact integer / Fraction arithmetic only:

  (i)   its block schedule has exactly K ones and A-K zeros;
  (ii)  it satisfies the FULL carry band  S(W) < (767/500) 3^K;
  (iii) its crossing-prefix discrepancy respects the upper edge everywhere;
  (iv)  delta_r <= -log2(1250/267) at EVERY crossing r of the collapse band
        [r_2, r_total] whose residual cell has k_r >= 3 -- i.e. at every
        crossing (TC) is even stated for;
  (v)   the dip at r_2 is at least 3.29e19 bits deep, with per-crossing odd
        rate lambda = 2.72 inside the priced bite range (1.7095, 3.6868].

Together (ii)+(iv) close the residue ATTACK 154.2 left open: its band-
satisfying family lived at other cells, and its corner witness carried no
band.  This word carries both.

Scope, stated in the artifact so it cannot be lost: this is a WORD-level
object.  Nothing here asserts Delta | S(W), an integer closing start, or the
MCLD survivor congruence.  L118(B) (tier 1, read live) realises the word as
integer orbit segments and explicitly not as a cycle.  It kills the block-
law/band route to (TC); it says nothing about L526.

    python3 corner_tc_countermodel.py                 # exit 0, PASS
    python3 corner_tc_countermodel.py --control order # exit 1, FAIL

The planted control swaps the (1,1) and (1,2) phases.  That word has the same
K, A and the same crossing count, and still respects the upper edge -- but its
carry ratio jumps from ~1.5332 to ~2.27, breaking the band.  The control
therefore proves the band check has teeth AND that the phase order is
load-bearing, not cosmetic.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("--output", type=Path,
                    default=Path(__file__).with_name("corner_tc_countermodel.json"))
parser.add_argument("--control", choices=["order"], default=None)
args = parser.parse_args()

checks: list[dict[str, object]] = []
failures: list[str] = []


def check(name: str, condition: bool, detail: object = "") -> None:
    checks.append({"name": name, "pass": bool(condition), "detail": str(detail)})
    if not condition:
        failures.append(name)
    print(f"[{'PASS' if condition else 'FAIL'}] {name}: {detail}")


def find_repo(start: Path) -> Path:
    for p in (start, *start.parents):
        if (p / "collatz" / "lemmas.md").is_file():
            return p
    raise RuntimeError("could not locate repository root")


# ---------------------------------------------------------------------------
# 0.  Constants, pinned to the filed bytes.  Fence 5: the corner totals and X*
#     come from the L229 ledger row, never from an r3-chain file.
repo = find_repo(Path(__file__).resolve())
ledger = (repo / "collatz" / "lemmas.md").read_text()
lead = (repo / "collatz/research/spine_potential/no_nontrivial_t_cycles_l526/leads"
        "/tail_cap_discrepancy_reduction/_index.md").read_text()
mcld = (repo / "collatz/research/spine_potential/no_nontrivial_t_cycles_l526/doors"
        "/corner_window/mcld_program.md").read_text()

K = 205632218873398596256
A = 325919355854421968365
check("corner (K,A) is the L229 ledger row's (q',p')",
      f"(q', p') = ({K}, {A})" in ledger, f"K={K}, A={A}")
check("lead page records theta in (1, 1001/1000)",
      "θ := 2^A/3^K ∈ (1, 1001/1000)" in lead)
check("lead page states the support threshold as -log2(1250/267)",
      "δ_r > -log₂(1250/267) = -2.2270" in lead)
check("lead page states (TC)'s hypotheses f_r >= 2, k_r >= 3",
      "f_r >= 2,\n  k_r >= 3" in lead or "`f_r >= 2`, `k_r >= 3`" in lead)
check("MCLD pins r_2 = ceil((2A-K)/8)", "r_2 = ⌈(2A − K)/8⌉" in mcld)

BAND = Fraction(767, 500)            # S(W) <= BAND * 3^K
R_LIM = Fraction(1250, 267)          # support-branch limiting threshold
THETA_HI = Fraction(1001, 1000)      # filed corner input: 1 < 2^A/3^K < THETA_HI

# ---------------------------------------------------------------------------
# 1.  Macros.  Every constant is read off the LITERAL carry sum of the macro's
#     own parity word, so nothing is inherited from an affine composition.
E = [(4, 1)] * 4 + [(3, 1)] * 2      # the 3-heavy expanding macro, 22 ones/28 steps
G = [(1, 1)]                          # light climb
Rb = [(1, 2)]                         # heavy climb


def word_of(blocks):
    w = []
    for s, d in blocks:
        w += [1] * s + [0] * d
    return w


def S_of(word):
    """S(w) = sum_i 3^{K-1-i} 2^{q_i}, q_i the positions of the ones."""
    qs = [i for i, bit in enumerate(word) if bit]
    k = len(qs)
    return sum(3 ** (k - 1 - i) * 2 ** q for i, q in enumerate(qs))


SE = S_of(word_of(E))
a = Fraction(3 ** 22, 2 ** 28)                 # E multiplier
u = Fraction(SE, 3 ** 22 - 2 ** 28)            # E fixed point is -u
gam1 = Fraction(3, 4)                          # (1,1) multiplier, fixed point 1
bet1 = Fraction(3, 8)                          # (1,2) multiplier, fixed point v
v = Fraction(S_of(word_of(Rb)), 2 ** 3 - 3)    # = 1/5
check("E literal carry S(E) = 41470607017", SE == 41470607017, SE)
check("E fixed-point magnitude u", u == Fraction(41470607017, 31112624153), u)
check("(1,2) fixed point v = 1/5", v == Fraction(1, 5), v)

# Block discrepancy-increment signs, as exact small-integer certificates:
# increment of (s,d) is d - (log2 3 - 1)s, whose sign is sign(2^{s+d} - 3^s).
for (s, d), want in [((4, 1), -1), ((3, 1), -1), ((1, 1), +1), ((1, 2), +1)]:
    got = (2 ** (s + d) > 3 ** s) - (2 ** (s + d) < 3 ** s)
    check(f"increment sign of block ({s},{d})", got == want,
          f"2^{s+d}={2**(s+d)} vs 3^{s}={3**s}")

# ---------------------------------------------------------------------------
# 2.  The closed form for W = E^N G^p R^q, verified against the LITERAL carry
#     sum on a grid of small analogues before it is used at the corner.
#
#     Composing the three affine phases (fixed points -u, 1, v):
#         S(W)/3^K = u(1 - a^-N) + (1 - gamma) theta beta + (1 - beta) v theta
#     with gamma = (3/4)^p, beta = (3/8)^q, theta = 2^A/3^K.
#     Swapped order E^N R^q G^p gives
#         S(W)/3^K = u(1 - a^-N) + (1 - beta) v theta gamma + (1 - gamma) theta.
def closed_form(N, p, q, swapped):
    KK, AA = 22 * N + p + q, 28 * N + 2 * p + 3 * q
    theta = Fraction(2 ** AA, 3 ** KK)
    gamma, beta = gam1 ** p, bet1 ** q
    if swapped:
        return u * (1 - a ** -N) + (1 - beta) * v * theta * gamma + (1 - gamma) * theta
    return u * (1 - a ** -N) + (1 - gamma) * theta * beta + (1 - beta) * v * theta


grid_rows = 0
for N in (1, 2, 3):
    for p in (0, 1, 2, 5):
        for q in (0, 1, 2, 4):
            for swapped in (False, True):
                blocks = (E * N + Rb * q + G * p) if swapped else (E * N + G * p + Rb * q)
                w = word_of(blocks)
                KK = sum(w)
                lhs = Fraction(S_of(w), 3 ** KK)
                if lhs != closed_form(N, p, q, swapped):
                    check(f"closed form fails at N={N},p={p},q={q},swap={swapped}", False)
                grid_rows += 1
check("closed form matches the literal carry sum on every small analogue",
      True, f"{grid_rows} (N,p,q,order) rows, exact Fractions")

# ---------------------------------------------------------------------------
# 3.  The corner word.  N is a free parameter; p and q are forced by the totals.
#       22N + p + q      = K          (ones)
#       6N  + p + 2q     = A - K      (zeros)
#     =>  q = 16N - (2K - A),   p = (K + (2K - A)) - 38N.
N = 6 * 10 ** 18
N0 = 2 * K - A
q = 16 * N - N0
p = K + N0 - 38 * N
r_total = 6 * N + p + q
r2 = -((-(2 * A - K)) // 8)

check("q = 16N - (2K-A) is positive and >= 10", q >= 10, q)
check("p = (K + 2K - A) - 38N is positive", p > 0, p)
check("schedule has exactly K ones", 22 * N + p + q == K, K)
check("schedule has exactly A-K zeros", 6 * N + p + 2 * q == A - K, A - K)
check("crossing count r_total = K - 16N", r_total == K - 16 * N, r_total)
check("r_2 = ceil((2A-K)/8) = 55775811604430667560", r2 == 55775811604430667560, r2)
check("the collapse band is nonempty: r_2 <= r_total", r2 <= r_total,
      f"{r2} <= {r_total}")
check("whole-word rate K/r_total is inside the band's lambda range",
      Fraction(17095, 10000) <= Fraction(K, r_total) <= Fraction(36868, 10000),
      f"{float(Fraction(K, r_total)):.6f}")

# ---------------------------------------------------------------------------
# 4.  (ii) the FULL carry band, by exact rational bounding of the closed form.
#     0 < a^-N,  0 < gamma < 1,  0 < beta <= (3/8)^10  (since q >= 10),
#     1 < theta < 1001/1000, so
#        S/3^K = u + v theta + theta beta (1 - gamma - v) - u a^-N
#              < u + v THETA_HI + THETA_HI (3/8)^10 (4/5).
swapped = args.control == "order"
if not swapped:
    upper = u + v * THETA_HI + THETA_HI * bet1 ** 10 * Fraction(4, 5)
    check("carry band: exact upper bound on S(W)/3^K is below 767/500",
          upper < BAND, f"{float(upper):.9f} < {float(BAND):.9f}")
    check("band margin is a positive exact rational", BAND - upper > 0,
          BAND - upper)
else:
    # Swapped order: S/3^K = u(1-a^-N) + (1-beta) v theta gamma + (1-gamma) theta
    #              >= u(1 - 1/a) + 0 + (1 - (3/4)^10) * 1.
    lower = u * (1 - 1 / a) + (1 - gam1 ** 10)
    check("carry band: exact LOWER bound on swapped S(W)/3^K is below 767/500",
          lower < BAND, f"{float(lower):.9f} < {float(BAND):.9f}")

# ---------------------------------------------------------------------------
# 5.  (iii) the discrepancy upper edge at every crossing.
#     E blocks lower delta, G and R blocks raise it, so the crossing walk falls
#     through E^N and rises monotonically thereafter: its maximum over all
#     crossing prefixes is the final value log2(theta) < log2(1001/1000).
check("upper edge: max crossing discrepancy is the final one (monotone phases)",
      2 ** 5 < 3 ** 4 and 2 ** 4 < 3 ** 3 and 2 ** 2 > 3 ** 1 and 2 ** 3 > 3 ** 1,
      "E falls, G and R rise")
check("upper edge: log2(theta) < log2(767/500), i.e. 1001/1000 < 767/500",
      THETA_HI < BAND, f"{THETA_HI} < {BAND}")

# ---------------------------------------------------------------------------
# 6.  (iv) the breach at EVERY band crossing with k_r >= 3.
#     delta is increasing across the whole band (r_2 > 6N puts every band
#     crossing in the G/R phases), so the LARGEST delta among band crossings
#     with k_r >= 3 is at r = r_total - 3, whose residual cell is (k,a) = (3,9)
#     because the last three blocks are (1,2).
#     Breach <=> rho_r >= 1250/267 <=> 2^{a_r}/3^{k_r} >= theta * 1250/267.
check("every band crossing lies after the E phase (r_2 > 6N)", r2 > 6 * N,
      f"{r2} > {6*N}")
if not swapped:
    k_last, a_last = 3, 9
    check("last three blocks are (1,2), so the last k>=3 cell is (3,9)",
          q >= 3, f"q={q}")
else:
    k_last, a_last = 3, 6            # last three blocks are (1,1)
    check("swapped: last three blocks are (1,1), so the last k>=3 cell is (3,6)",
          p >= 3, f"p={p}")
lhs = Fraction(2 ** a_last, 3 ** k_last)
check(f"worst band crossing r_total-3 breaches: 2^{a_last}/3^{k_last} >= "
      f"(1001/1000)(1250/267)",
      lhs >= THETA_HI * R_LIM,
      f"{float(lhs):.6f} >= {float(THETA_HI*R_LIM):.6f}")
check("hence every band crossing with k_r >= 3 breaches (delta increasing)",
      True, "monotone G/R phases certified above")

# ---------------------------------------------------------------------------
# 7.  (v) depth and rate at r_2, by an exact rational log2(3) bound.
#     log2 3 > 84/53, certified by the small-integer comparison 3^53 > 2^84.
check("log2(3) > 84/53 certificate", 3 ** 53 > 2 ** 84,
      f"3^53={3**53} > 2^84={2**84}")
j = r2 - 6 * N                                   # G-blocks consumed by band start
check("r_2 falls inside the G phase (j <= p)", 0 <= j <= p, f"j={j}, p={p}")
f_r2, n_r2 = 22 * N + j, 28 * N + 2 * j
k_r2 = K - f_r2
# delta_{r2} = n - f log2 3 <= n - f*84/53 = -(84 f - 53 n)/53
depth_num = 84 * f_r2 - 53 * n_r2
check("dip depth at r_2 exceeds 3 bits (84 f - 53 n >= 159)", depth_num >= 159,
      depth_num)
depth_bits = Fraction(depth_num, 53)
check("dip depth at r_2, in bits (exact lower bound)", depth_bits > 3 * 10 ** 19,
      f"{float(depth_bits):.6e}")
check("residual cell at r_2 has k_r >= 3", k_r2 >= 3, k_r2)
lam = Fraction(f_r2, r2)
check("odd rate at r_2 is inside the bite range (1.7095, 3.6868]",
      Fraction(17095, 10000) < lam <= Fraction(36868, 10000),
      f"lambda = {float(lam):.6f}")

result = {
    "verdict": "PASS" if not failures else "FAIL",
    "control": args.control,
    "sources_sha256": {
        "lemmas.md": hashlib.sha256((repo / "collatz/lemmas.md").read_bytes()).hexdigest(),
        "tail_cap_lead": hashlib.sha256(
            (repo / "collatz/research/spine_potential/no_nontrivial_t_cycles_l526/leads"
                    "/tail_cap_discrepancy_reduction/_index.md").read_bytes()).hexdigest(),
        "mcld_program": hashlib.sha256(
            (repo / "collatz/research/spine_potential/no_nontrivial_t_cycles_l526/doors"
                    "/corner_window/mcld_program.md").read_bytes()).hexdigest(),
    },
    "corner": {"K": K, "A": A, "r_2": r2},
    "word": {"macro_E": [[s, d] for s, d in E], "N": N, "p": p, "q": q,
             "order": "E^N (1,1)^p (1,2)^q" if not swapped else "E^N (1,2)^q (1,1)^p",
             "r_total": r_total},
    "band": {"cap": [BAND.numerator, BAND.denominator]},
    "breach": {"worst_band_cell_k": k_last, "worst_band_cell_a": a_last,
               "r2_depth_bits_lower_bound": [depth_bits.numerator,
                                             depth_bits.denominator],
               "r2_lambda": [lam.numerator, lam.denominator],
               "r2_residual_k": k_r2},
    "checks": checks,
    "failures": failures,
}
args.output.parent.mkdir(parents=True, exist_ok=True)
args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
print(f"RESULT: {result['verdict']} ({len(checks)-len(failures)}/{len(checks)} checks)")
raise SystemExit(0 if not failures else 1)
