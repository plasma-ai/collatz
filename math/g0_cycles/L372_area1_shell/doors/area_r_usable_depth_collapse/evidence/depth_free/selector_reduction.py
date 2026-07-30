#!/usr/bin/env python3
"""CONVERGE 32.1: bar item 4 reduced to ONE size criterion, and measured.

Lemmas E/R/V (see horizon_rule_prove.py) make the frame rule's proof uniform in
the level: the only level-specific inputs are the threshold feasibility
conditions.  This driver isolates that residue exactly.

  CRITERION.  Write b = p_{r+1}+p_r-2.  The F_0 base inequality needs
      E_A > log2 K_{r,j} + b + 2 - log2|D_j|,
  and the F_3 base inequality needs
      alpha (C+1) < log2|D_j| - log2 K_{r,j} - 2.
  Since E_s = alpha s + O(1), a feasible A < C exists iff

      Delta(r,j) := log2|D_j| - log2 K_{r,j} - b/2  >  O(1).                (*)

  So the WHOLE selector question is one size comparison between the depth
  continuant K_{r,j}, the conductor |D_j|, and the depth's 2-power b.

  With the two size lemmas
      (S1)  log2 K_{r,j} = p_j - p_{r+1} + log2(q_j/q_{r+1}) + O(m),
      (S2)  log2 |D_j|  = p_j - log2 q_{j+1} + O(1),
  (*) becomes
      (p_{r+1} - p_r)/2  >  log2(q_j q_{j+1}/q_{r+1}) + O(m).              (**)

  The left side grows geometrically in r; the right side grows LINEARLY in j.
  Hence an admissible depth always exists, and the required depth grows only
  logarithmically in the level.  (S2) is classical convergent theory.  (S1) is
  the one open brick — and it is exactly what L618 declines to claim ("NOT
  claimed: any Archimedean bound on K_{r,j}").  L618(ii)'s matching-sum form is
  the route: K_{r,j} is a sum of F_{m} monomials with all coefficients 1, and
  the all-unmatched matching prod A_n dominates, because a matched pair
  contributes B_n = 2^{p_n - p_{n-2}} in place of A_{n-1}A_n ~ a_{n-1} a_n
  2^{p_n - p_{n-2}}.

This driver: (1) validates a high-precision logarithmic recursion for
log2 K_{r,j} and log2|D_j| against exact big integers where those are
computable; (2) checks that (*) predicts threshold feasibility exactly at the
levels where the exact thresholds are known; (3) measures the minimal admissible
depth as a function of the level, to see whether (**)'s prediction holds.

Standing: candidate reduction, author-recorded, tier 0.  (S1) is NOT proved here.
"""

from __future__ import annotations

import json
import os
import sys
from decimal import Decimal, getcontext

getcontext().prec = 120
sys.set_int_max_str_digits(2_000_000)

FAIL: list[str] = []


def check(label, ok, detail=""):
    print(f"  [{'PASS' if ok else 'FAIL'}] {label}" + (f" — {detail}" if detail else ""))
    if not ok:
        FAIL.append(label)


ALPHA = Decimal(3).ln() / Decimal(2).ln()
LN2 = Decimal(2).ln()

def cf_at_precision(prec: int, n: int) -> list[int]:
    getcontext().prec = prec
    x = Decimal(3).ln() / Decimal(2).ln()
    out = []
    for _ in range(n):
        a = int(x)
        out.append(a)
        x = 1 / (x - a)
    getcontext().prec = 400
    return out


# The CF is taken only as far as three precisions agree, and its head is pinned
# to the exact-integer value already established (horizon_rule_prove.py's
# cf_log2_3, which compares powers of 2 and 3 as integers).
_c200, _c500, _c1000 = (cf_at_precision(p_, 40) for p_ in (200, 500, 1000))
_stable = 0
while _stable < 40 and _c200[_stable] == _c500[_stable] == _c1000[_stable]:
    _stable += 1
CF = _c1000[:_stable]
assert CF[:14] == [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1], CF[:14]
CONV = []
h1, h2, k1, k2 = 1, 0, 0, 1
for a in CF:
    h, k = a * h1 + h2, a * k1 + k2
    CONV.append((h, k))
    h2, h1, k2, k1 = h1, h, k1, k

# Verify the CF digits we rely on against a high-precision expansion.
print("== CF check ==")
check("CF prefix is precision-stable across 200/500/1000 digits",
      _stable >= 30, f"stable prefix length {_stable}: {CF[:20]}")
check("CF head matches the exact-integer computation (first 14)",
      CF[:14] == [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1])


def log2_abs_D(j: int) -> Decimal:
    """log2|2^{p_j} - 3^{q_j}| = p_j + log2|1 - 2^{q_j alpha - p_j}|."""
    p, q = CONV[j]
    t = q * ALPHA - p                      # tiny, |t| < 1/q_{j+1}
    # |1 - 2^t| = |exp(t ln2) - 1| ~ |t| ln2 (1 + t ln2/2 + ...)
    z = t * LN2
    val = abs(z + z * z / 2 + z**3 / 6 + z**4 / 24)
    return Decimal(p) + val.ln() / LN2


def log2_hsum(a: int, n: int) -> Decimal:
    """log2 of H_n = sum_{t<a} 3^{(a-1-t) q_{n-1}} 2^{t p_{n-1}}."""
    p1, q1 = CONV[n - 1]
    terms = [Decimal((a - 1 - t)) * Decimal(q1) * ALPHA + Decimal(t * p1)
             for t in range(a)]
    mx = max(terms)
    s = sum((Decimal(2) ** (t - mx) for t in terms), Decimal(0))
    return mx + s.ln() / LN2


def log2_A(n: int) -> Decimal:
    return Decimal(CONV[n - 2][1]) * ALPHA + log2_hsum(CF[n], n)


def log2_B(n: int) -> Decimal:
    return Decimal(CF[n] * CONV[n - 1][0])


def log2_K(r: int, j: int) -> Decimal:
    """log2 K_{r,j} by the shared recurrence, carried in logs."""
    lkm2, lkm1 = None, Decimal(0)          # K_{r,r} = 0, K_{r,r+1} = 1
    for n in range(r + 2, j + 1):
        a = log2_A(n) + lkm1
        if lkm2 is None:
            nxt = a
        else:
            bb = log2_B(n) + lkm2
            mx = max(a, bb)
            nxt = mx + (Decimal(2) ** (a - mx) + Decimal(2) ** (bb - mx)).ln() / LN2
        lkm2, lkm1 = lkm1, nxt
    return lkm1


# --------------------------------------------------------- validation
print("\n== validating the logarithmic recursion against exact integers ==")


def hsum_exact(a, p, q):
    return sum(3 ** ((a - 1 - t) * q) * 2 ** (t * p) for t in range(a))


def K_exact(r, j):
    km2, km1 = 0, 1
    for n in range(r + 2, j + 1):
        p1, q1 = CONV[n - 1]
        q2 = CONV[n - 2][1]
        km2, km1 = km1, 3**q2 * hsum_exact(CF[n], p1, q1) * km1 + 2 ** (CF[n] * p1) * km2
    return km1


worst = Decimal(0)
for j in range(4, 14):
    for r in range(1, j - 1):
        ex = K_exact(r, j)
        lo = Decimal(ex.bit_length() - 1)
        est = log2_K(r, j)
        worst = max(worst, abs(est - lo))
check("log2 K agrees with exact bit_length to within 1 bit over 0<=r<j<=13",
      worst < 1, f"max deviation {float(worst):.6f} bits")
worstD = Decimal(0)
for j in range(3, 14):
    p, q = CONV[j]
    ex = abs(2**p - 3**q)
    worstD = max(worstD, abs(log2_abs_D(j) - Decimal(ex.bit_length() - 1)))
check("log2|D_j| agrees with exact bit_length to within 1 bit for j<=13",
      worstD < 1, f"max deviation {float(worstD):.6f} bits")

# (S1)'s stated form, measured.
print("\n== (S1) measured: log2 K_{r,j} vs p_j - p_{r+1} + log2(q_j/q_{r+1}) ==")
rows = []
for j in (8, 10, 11, 12, 13, 16, 20, 25, 30):
    for r in (2, 4, 6, 8, 10, 12):
        if r >= j - 1:
            continue
        pred = (Decimal(CONV[j][0] - CONV[r + 1][0])
                + (Decimal(CONV[j][1]) / Decimal(CONV[r + 1][1])).ln() / LN2)
        got = log2_K(r, j)
        rows.append((j, r, float(got), float(pred), float(got - pred)))
for j, r, got, pred, d in rows:
    if r in (6, 8) or j in (8, 13):
        print(f"  j={j:<3} r={r:<3} log2K={got:>12.1f}  (S1)pred={pred:>12.1f}  "
              f"residual={d:>9.2f}  m={j - r}")
resid = [abs(d) for *_, d in rows]
check("(S1) residual stays O(m) — small next to p_j (never a size assumption)",
      max(resid) < 200, f"max |residual| = {max(resid):.1f} bits over "
      f"{len(rows)} (r,j) pairs, max p_j = {CONV[30][0]}")


# --------------------------------------------------------- the criterion
def delta(r: int, j: int) -> Decimal:
    b = CONV[r + 1][0] + CONV[r][0] - 2
    return log2_abs_D(j) - log2_K(r, j) - Decimal(b) / 2


print("\n== the criterion (*) against the exactly-derived thresholds ==")
KNOWN = {(6, 8): (64, 293), (8, 10): (678, 15587), (8, 11): (679, 15585),
         (8, 12): (679, 15585), (8, 13): (683, 15581)}
for (r, j), (A, C) in KNOWN.items():
    d = delta(r, j)
    # predicted A and C from the base inequalities alone
    b = CONV[r + 1][0] + CONV[r][0] - 2
    A_pred = (log2_K(r, j) + Decimal(b + 2) - log2_abs_D(j)) / ALPHA
    C_pred = (log2_abs_D(j) - log2_K(r, j) - 2) / ALPHA - 1
    print(f"  (r,j)=({r},{j}): Delta={float(d):>10.1f}   "
          f"A: exact {A:<6} pred {float(A_pred):>8.1f}   "
          f"C: exact {C:<6} pred {float(C_pred):>8.1f}")
    check(f"(r,j)=({r},{j}): Delta > 0 and both thresholds land within 1% of (*)",
          d > 0 and abs(A_pred - A) <= max(Decimal(2), Decimal(A) / 100)
          and abs(C_pred - C) <= max(Decimal(2), Decimal(C) / 100))

print("\n== minimal admissible depth per level (Delta > 0), (**)'s prediction ==")
table = []
for j in range(8, 31):
    best = None
    for r in range(1, j - 1):
        if delta(r, j) > 0:
            best = r
            break
    # the largest r that still works (the fixed-depth reach question)
    biggest = max((r for r in range(1, j - 1) if delta(r, j) > 0), default=None)
    table.append({"j": j, "q_j": CONV[j][1], "min_admissible_r": best,
                  "max_admissible_r": biggest,
                  "delta_at_r8": float(delta(8, j)) if j > 9 else None})
    if j <= 20 or j % 5 == 0:
        print(f"  j={j:<3} q_j={CONV[j][1]:<12} minimal admissible r={best}"
              + (f"   Delta(8,j)={float(delta(8, j)):>12.1f}" if j > 9 else ""))
check("every level 8..30 admits at least one depth r with Delta > 0",
      all(t["min_admissible_r"] is not None for t in table))
check("the minimal admissible depth grows at most logarithmically "
      "(r <= 12 through j = 30)",
      max(t["min_admissible_r"] for t in table) <= 12,
      f"max minimal r = {max(t['min_admissible_r'] for t in table)} at "
      f"j = {[t['j'] for t in table if t['min_admissible_r'] == max(x['min_admissible_r'] for x in table)]}")

# Delta measures the WIDTH of the feasible threshold window, not a near-miss:
# C - A ~ 2 Delta / alpha.  Verify that identity against the exact thresholds.
print("\n  Delta as the feasible-window width (C - A ~ 2 Delta / alpha):")
for (r, j), (A, C) in KNOWN.items():
    pred = 2 * delta(r, j) / ALPHA
    print(f"    (r,j)=({r},{j}): C-A exact {C - A:<7} 2Delta/alpha = {float(pred):>10.1f}")
    check(f"(r,j)=({r},{j}): window-width identity holds to O(1) seams",
          abs(pred - (C - A)) <= 8,
          f"deviation {float(abs(pred - (C - A))):.1f} seams (absolute, not "
          f"relative — the correction does not grow with the window)")

r8 = [t for t in table if t["delta_at_r8"] is not None]
first_bad = min((t["j"] for t in r8 if t["delta_at_r8"] <= 0), default=None)
decay = (r8[0]["delta_at_r8"] - r8[-1]["delta_at_r8"]) / (r8[-1]["j"] - r8[0]["j"])
print(f"\n  fixed depth r = 8: Delta decays {decay:.2f} bits per level over "
      f"j = {r8[0]['j']}..{r8[-1]['j']}; first failure at j = {first_bad}")
check("the fixed depth r = 8 stays admissible well past the bar's horizon "
      "(its reach is NOT what ends the horizon at j = 13)",
      first_bad is None,
      f"Delta(8,30) = {r8[-1]['delta_at_r8']:.1f} still positive")

out = {
    "standing": "candidate reduction, author-recorded, tier 0; (S1) NOT proved",
    "criterion": "Delta(r,j) = log2|D_j| - log2 K_{r,j} - b/2 > O(1)",
    "size_lemmas": {
        "S1": "log2 K_{r,j} = p_j - p_{r+1} + log2(q_j/q_{r+1}) + O(m) — OPEN; "
              "route: L618(ii) matching sum, all-unmatched matching dominates",
        "S2": "log2|D_j| = p_j - log2 q_{j+1} + O(1) — classical convergent theory",
    },
    "levels": table,
    "known_threshold_fits": {f"{r},{j}": {"A": A, "C": C} for (r, j), (A, C) in KNOWN.items()},
}
report_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "output", "selector_reduction_output.json")
with open(report_path, "w") as fh:
    json.dump(out, fh, indent=1)
print(f"\nreport: {report_path}")
print("=" * 70)
if FAIL:
    print("FAILURES:")
    for f in FAIL:
        print("  -", f)
    raise SystemExit(1)
print("ALL SECTIONS PASSED")
raise SystemExit(0)
