#!/usr/bin/env python3
"""R3: reducing the 154.1 blocker (TC) to a prefix-discrepancy
bound.

ATTACK's second blocker is the unproved tail-cap bridge

  (TC)   S(V) - (3^{k_r} - 2^{k_r})  <  min( 2^{a_r} - 2^{k_r-1},
                                             (3^{k_r+1} - 2^{k_r+1})/2 )

which must hold before the universal-prefix lemma (a candidate proof with a
refutation-failed independent review and no claim tier) can be invoked on the
moving tail.  adjudication.md sec.5 item 1 files it as an unowned obligation
whose "first construction step" is to prove it at the corner outright.

This file reduces it.  Two exact ingredients, both already held:

  (SPLIT)  for any split of a cell-(K,A) word at halving-index n, with f odd
           steps before the split and residual cell (k,a) = (K-f, A-n),
                 S(w) = 3^k * S(P) + 2^n * S(V),
           where S(P) is the prefix carry in cell (f,n) and S(V) the tail carry
           in cell (k,a).  [proved below, verified exhaustively at toys]

  (BAND)   every live corner target obeys  S(w) = x*Delta <= (767/500) 3^K.
           [the universal_ladder_lemma corner corollary's own input: x <= X*
            with X*/t0 < 767/500]

  (FLOOR)  S(P) >= 3^f - 2^f, the cell-(f,n) spectrum minimum.  [L371(ii)]

Together they cap the tail carry, and (TC) becomes a ONE-SIDED DISCREPANCY
BOUND on the crossing prefix:  with rho_r := 3^{f_r} / 2^{n_r} = 2^{-delta_r},
delta_r := n_r - f_r*log2(3),

    (TC) holds whenever  f_r >= 2, k_r >= 3, and
         rho_r  <  ( 5/2 - 2*(2/3)^{k_r} ) / ( 267/500 + (2/3)^{f_r} )
    -> in the corner limit,  rho_r < 1250/267 = 4.6816...,
       i.e.  delta_r > -log2(1250/267) = -2.2270...

and the HEIGHT branch of (TC) is UNCONDITIONAL for f_r >= 2.
The companion bound delta_r <= log2(767/500) = 0.6175 is already forced by
(BAND) itself, so the whole obligation is a two-sided strip of width 2.845 bits
about the line of slope log2(3) -- a bounded-remainder condition on the parity
word, not a new localization theorem.

Exact rational arithmetic only; standard library only.

Amendment: `--control band` drops the (BAND) filter from the
R3.3 sweep.  The criterion's derivation consumes the band, so on out-of-band
rows it must fire on (TC)-false rows and the run must end
`CONVERGE_TC_REDUCTION_FAIL` with exit 1.  A control run that exits 0 refutes
the sweep's liveness.
"""

from __future__ import annotations

import argparse
import itertools
import json
from fractions import Fraction
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("--control", choices=["band"], default=None,
                help="planted mutation: 'band' drops the (BAND) filter; "
                     "the run must then FAIL (nonzero exit)")
args = ap.parse_args()

FAILS: list[str] = []


def check(name: str, cond: bool, detail: str = "") -> None:
    if not cond:
        FAILS.append(name)
    print(f"  [{'OK  ' if cond else 'FAIL'}] {name}{(' :: ' + detail) if detail else ''}")


def carry(word) -> int:
    k = len(word)
    return sum(3 ** (k - 1 - i) * 2**q for i, q in enumerate(word))


# ==========================================================================
print("=" * 78)
print("R3.1  THE SPLIT IDENTITY   S(w) = 3^k S(P) + 2^n S(V)")
print("=" * 78)
print("""
  Proof.  Write w = (q_0 < ... < q_{K-1}) and split at halving-index n, so the
  prefix indices are i < f (q_i < n) and the tail indices i >= f (q_i >= n).
      S(w) = sum_{i<f} 3^{K-1-i} 2^{q_i}  +  sum_{i>=f} 3^{K-1-i} 2^{q_i}
           = 3^{K-f} sum_{i<f} 3^{f-1-i} 2^{q_i}
             + 2^n sum_{i>=f} 3^{(K-f)-1-(i-f)} 2^{q_i - n}
           = 3^k S(P) + 2^n S(V),   k = K-f.
  Both regrouped sums are literal carries of the prefix word in cell (f,n) and
  the shifted tail word in cell (k, A-n).  No hypothesis is used.  QED
""")
split_checks = 0
for (A, K) in [(8, 5), (9, 4), (11, 7), (10, 6), (12, 5)]:
    for w in itertools.combinations(range(A), K):
        s = carry(w)
        for n in range(1, A):
            pre = tuple(q for q in w if q < n)
            tail = tuple(q - n for q in w if q >= n)
            f, k = len(pre), K - len(pre)
            assert s == 3**k * carry(pre) + 2**n * carry(tail), (A, K, w, n)
            split_checks += 1
check(f"split identity verified exhaustively", split_checks > 10000,
      f"{split_checks} (word, split) pairs over 5 cells")

# ==========================================================================
print()
print("=" * 78)
print("R3.2  THE EXACT (TC) SUFFICIENT CRITERION")
print("=" * 78)
print("""
  From (SPLIT) + (FLOOR):   2^n S(V) = S(w) - 3^k S(P) <= S(w) - 3^k(3^f - 2^f)
                                     = S(w) - 3^K + 3^k 2^f.
  With (BAND) S(w) <= (767/500) 3^K:

      S(V)  <=  3^k * rho * ( 267/500 + (2/3)^f ),      rho = 3^f / 2^n.       (T)

  Divide (TC) by 3^k, writing theta = 2^A / 3^K (so 2^a = theta * 3^k * rho):

      LHS/3^k  <=  rho*(267/500 + (2/3)^f) - 1 + (2/3)^k
      D_H/3^k   =  theta*rho - (1/2)(2/3)^k
      D_L/3^k   =  3/2 - (2/3)^k

  HEIGHT branch:  rho*(267/500 + (2/3)^f - theta)  <  1 - (3/2)(2/3)^k.
     At the corner theta > 1, and 267/500 + (2/3)^f < 1 as soon as f >= 2
     (0.534 + 0.4444 = 0.9784), so the left coefficient is NEGATIVE and the
     branch holds for EVERY rho > 0 once k >= 3.  UNCONDITIONAL.

  SUPPORT branch:  rho*(267/500 + (2/3)^f)  <  5/2 - 2*(2/3)^k,
     i.e.  rho  <  (5/2 - 2(2/3)^k) / (267/500 + (2/3)^f)  ->  1250/267.
""")

theta_corner_hi = Fraction(1001, 1000)     # 2^A/3^K < 1001/1000 at the corner


def height_branch_coefficient(f: int) -> Fraction:
    """267/500 + (2/3)^f - theta ; negative => unconditional height branch."""
    return Fraction(267, 500) + Fraction(2, 3) ** f - 1   # theta > 1


for f in range(1, 8):
    coef = height_branch_coefficient(f)
    print(f"      f = {f}: 267/500 + (2/3)^f - 1 = {coef} = {float(coef):+.4f}"
          f"{'   <- unconditional' if coef < 0 else '   <- NOT unconditional'}")
check("height branch unconditional exactly for f >= 2",
      all(height_branch_coefficient(f) < 0 for f in range(2, 40))
      and height_branch_coefficient(1) > 0)

rho_limit = Fraction(5, 2) / Fraction(267, 500)
print(f"\n      support-branch corner limit rho < (5/2)/(267/500) = {rho_limit}"
      f" = {float(rho_limit):.4f}")
check("support-branch corner threshold is 1250/267",
      rho_limit == Fraction(1250, 267), f"{rho_limit}")

# delta form
import math
d_lo = -math.log2(1250 / 267)
d_hi = math.log2(767 / 500)
print(f"      in discrepancy form  delta = n - f*log2(3):")
print(f"        (TC)   needs  delta > -log2(1250/267) = {d_lo:.4f}")
print(f"        (BAND) forces delta <=  log2(767/500) = {d_hi:.4f}")
print(f"        strip width = {d_hi - d_lo:.4f} bits about the slope-log2(3) line")

# The (BAND) companion: S(w) >= 2^n * (3^k - 2^k) forces rho >= (3^k-2^k)/... .
# Exactly: 2^n S(V) <= S(w) and S(V) >= 3^k - 2^k  =>  2^n <= S(w)/(3^k-2^k)
#          <= (767/500) 3^K / (3^k - 2^k)  =>  rho >= (3^k-2^k)*500/(767*3^k).
print(f"      companion derivation: 2^n (3^k - 2^k) <= 2^n S(V) <= S(w)"
      f" <= (767/500)3^K")
print(f"        => rho = 3^f/2^n >= (500/767)(1 - (2/3)^k) -> 500/767"
      f" = {float(Fraction(500,767)):.4f}, i.e. delta <= {d_hi:.4f}")

# ==========================================================================
print()
print("=" * 78)
print("R3.3  EXHAUSTIVE TOY CONFIRMATION OF THE CRITERION")
print("=" * 78)
print("""  For every toy cell with Delta > 0, every word, and every split point, the
  criterion is tested against the literal (TC).  A criterion that ever says
  'holds' while (TC) fails would refute R3.2.
""")

tested = fired = viol = 0
band_rows = 0
tc_false_exposed = 0
if args.control == "band":
    print("  [CONTROL] (BAND) filter dropped -- the criterion is now fed rows its")
    print("  derivation does not cover; it MUST fire on (TC)-false rows.")
for (A, K) in [(8, 5), (9, 6), (11, 7), (12, 8), (13, 8), (14, 9), (15, 10)]:
    delta = 2**A - 3**K
    if delta <= 0:
        continue
    theta = Fraction(2**A, 3**K)
    band_hi = Fraction(767, 500) * 3**K
    for w in itertools.combinations(range(A), K):
        s = carry(w)
        if args.control != "band" and not (s <= band_hi):   # (BAND) hypothesis
            continue
        band_rows += 1
        for n in range(1, A):
            pre = tuple(q for q in w if q < n)
            tail = tuple(q - n for q in w if q >= n)
            f, k, a = len(pre), K - len(pre), A - n
            if f < 2 or k < 3:
                continue
            sv = carry(tail)
            dh = Fraction(2**a - 2 ** (k - 1))
            dl = Fraction(3 ** (k + 1) - 2 ** (k + 1), 2)
            tc_true = Fraction(sv - (3**k - 2**k)) < min(dh, dl)
            rho = Fraction(3**f, 2**n)
            crit = (
                rho * (Fraction(267, 500) + Fraction(2, 3) ** f)
                - 1
                + Fraction(2, 3) ** k
                < min(theta * rho - Fraction(1, 2) * Fraction(2, 3) ** k,
                      Fraction(3, 2) - Fraction(2, 3) ** k)
            )
            tested += 1
            if not tc_true:
                tc_false_exposed += 1
            if crit:
                fired += 1
                if not tc_true:
                    viol += 1
                    if viol <= 3:
                        print(f"    VIOLATION (A,K)={(A,K)} w={w} n={n} "
                              f"S(V)={sv} rho={rho}")
                    elif viol == 4:
                        print("    ... (further violations suppressed; "
                              "exact count below)")
label = "words swept over 7 toy cells (band off)" if args.control == "band" \
    else "band-admissible words over 7 toy cells "
print(f"  {label}: {band_rows}")
print(f"  (word, split) rows tested with f>=2,k>=3: {tested}")
print(f"  (TC)-false rows exposed to the criterion: {tc_false_exposed}")
print(f"  rows where the criterion fires          : {fired}")
print(f"  rows where it fires but (TC) is FALSE   : {viol}")
check("the criterion never fires on a (TC)-false row", viol == 0)
check("the criterion is not vacuous at toys", fired > 0, f"{fired} firings")
check("the sweep exposed the criterion to (TC)-false rows",
      tc_false_exposed > 0, f"{tc_false_exposed} rows")

# ==========================================================================
print()
print("=" * 78)
print("R3.4  WHAT REMAINS, AND WHERE IT LANDS")
print("=" * 78)
lam_bound = (Fraction(1250, 267))
print(f"""
  (TC) is therefore NOT a missing localization theorem.  Given the band it is
  exactly the one-sided prefix-discrepancy bound

        delta_r = n_r - f_r*log2(3)  >  -{-d_lo:.4f}          (for f_r >= 2, k_r >= 3)

  whose companion  delta_r <= {d_hi:.4f}  the band already supplies.  Two
  immediate consequences:

  (i) Each crossing block contributes at least one halving, so
      n_r >= f_r + r and delta_r >= r - (log2(3)-1) f_r.  Hence (TC) is
      AUTOMATIC whenever
            f_r  <  ( r + {-d_lo:.4f} ) / {math.log2(3)-1:.7f}
                 =  {1/(math.log2(3)-1):.4f} r + {-d_lo/(math.log2(3)-1):.4f}.
      With the MCLD program's own per-crossing odd-step rate lambda = f_r/r,
      that is  lambda <~ {1/(math.log2(3)-1):.4f}  -- and the program's band
      allows lambda up to K/r_2 = 3.6868, so the condition bites only on
      3-heavy prefixes.

  (ii) Requiring the strip at EVERY crossing of the collapse band is a
      bounded-remainder condition on the halving necklace: the (n_r, f_r)
      trajectory stays in a strip of width {d_hi-d_lo:.4f} bits about the
      slope-log2(3) line.  That is the same family as L367's Christoffel
      clause (tier 0: no nontrivial positive T-cycle has a 1-balanced halving
      necklace at any slope) -- weaker than 1-balance, so no kill follows, but
      it places (TC) inside an in-tree barrier family instead of leaving it as
      an unowned new theorem.
""")

out = {
    "R3_1_split_identity_checks": split_checks,
    "R3_2_height_branch_unconditional_for_f_at_least": 2,
    "R3_2_support_branch_corner_threshold_rho": [1250, 267],
    "R3_2_discrepancy_window_bits": [d_lo, d_hi],
    "R3_3_rows_tested": tested,
    "R3_3_tc_false_rows_exposed": tc_false_exposed,
    "R3_3_criterion_firings": fired,
    "R3_3_violations": viol,
    "control": args.control,
    "verdict": "CONVERGE_TC_REDUCTION_FAIL" if FAILS
               else "CONVERGE_TC_REDUCTION_OK",
}
out_name = ("tc_reduction_control.json" if args.control
            else "tc_reduction.json")
Path(__file__).with_name(out_name).write_text(
    json.dumps(out, indent=2, sort_keys=True) + "\n"
)

print("=" * 78)
if FAILS:
    print(f"CONVERGE_TC_REDUCTION_FAIL: {FAILS}")
    raise SystemExit(1)
print("CONVERGE_TC_REDUCTION_OK")
