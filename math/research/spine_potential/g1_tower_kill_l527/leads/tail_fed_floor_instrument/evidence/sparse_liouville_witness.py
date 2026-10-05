#!/usr/bin/env python3
"""The sparse 110/101 witness: a valid parity word whose real Bernstein value
is a Liouville number although every natural partial sum satisfies (VII).

Construction (the page's sparse-block control paragraph).  Divide the parity
word into length-three blocks; use 101 at block indices M_1 = 1,
M_{j+1} = 100(j+1)M_j, and 110 elsewhere.  Every block has exactly two ones,
so the exceptional blocks change no later one's index.  The real value is

    B = 5 + (2/9) * sum_{j>=1} (8/9)^{M_j},

and truncating to periodic 110 after the j-th exceptional block gives a
rational r_j with exact reduced denominator q_j = 9^{M_j + 1} and

    0 < B - r_j < q_j^{-j}    for every j >= 1,

which makes B irrational and Liouville.  Meanwhile every natural partial sum
S^(p) of the same word has exact reduced denominator 3^{p+1} and tail
T_p q_p >= 2^{p+1}/3, i.e. the word satisfies (VII)'s bounds at every p.

The witness refutes only the inference from natural-partial-sum bounds to
the Diophantine quality of the limit.  It is NOT asserted to satisfy H1,
and nothing here touches L527 itself.

All arithmetic is exact (integers and Fraction).  Every check is
exit-determining.  The script ignores unknown CLI arguments (main.py passes
an --output-dir it does not need).
"""

from __future__ import annotations

import sys
from fractions import Fraction
from math import gcd

FAILS: list[str] = []
NCHECK = 0


def check(name: str, ok: bool, detail: str) -> None:
    global NCHECK
    NCHECK += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}: {detail}")
    if not ok:
        FAILS.append(name)


# ---- the exceptional-block schedule -------------------------------------
M = [1]
for j in range(1, 4):
    M.append(100 * (j + 1) * M[-1])
check("W1_schedule", M == [1, 200, 60000, 24000000],
      f"M_1..M_4 = {M}; M_(j+1) = 100(j+1)M_j, strictly increasing")

# ---- the word and its ones ----------------------------------------------
NBLOCKS = 250


def block_bits(b: int) -> tuple[int, int]:
    """One-positions inside block b (offsets 0..2)."""
    return (0, 2) if b in set(M) else (0, 1)


ones: list[int] = []
for b in range(NBLOCKS):
    ones += [3 * b + o for o in block_bits(b)]
check("W2_valid_word", all(y > x for x, y in zip(ones, ones[1:]))
      and all(len(block_bits(b)) == 2 for b in range(NBLOCKS)),
      f"{NBLOCKS} blocks explicit through both first special blocks; every "
      "block is 110 or 101 with exactly two ones; one-positions strictly "
      "increasing")

# ---- (VII)'s bounds hold at every natural partial sum --------------------
ok_den = ok_tail = True
for p in range(0, 2 * NBLOCKS - 2):
    e = ones[: p + 2]
    n_p = sum((1 << e[q]) * 3 ** (p - q) for q in range(p + 1))
    ok_den = ok_den and gcd(n_p, 3) == 1
    ok_tail = ok_tail and e[p + 1] >= p + 1
check("W3_vii_denominator_exact", ok_den,
      f"N_p is coprime to 3 for p = 0..{2 * NBLOCKS - 3}, so the reduced "
      "denominator of S^(p) is exactly 3^(p+1)")
check("W3_vii_tail_bound", ok_tail,
      "e_(p+1) >= p+1 (strictly increasing non-negative integers), so "
      "T_p >= 2^(e_(p+1))/3^(p+2) >= 2^(p+1)/3^(p+2) and T_p q_p >= 2^(p+1)/3; "
      "the all-p argument needs only these two invariants")

# ---- the approximants and their exact reduced denominators ---------------
# r_j = 5 + (2/9) sum_{h<=j} (8/9)^{M_h}, built the long way in Fraction
for j in (1, 2):
    r_j = Fraction(5) + sum(Fraction(2, 9) * Fraction(8, 9) ** M[h]
                            for h in range(j))
    q_j = 9 ** (M[j - 1] + 1)
    check(f"W4_reduced_denominator_j{j}", r_j.denominator == q_j,
          f"q_{j} = 9^(M_{j}+1): the h = {j} correction contributes "
          "2*8^(M_j), coprime to 3, while 5 and all older corrections are "
          "divisible by 3 at that scale")
    # Liouville bound by exact integer cross-multiplication:
    #   2 (8/9)^(M_{j+1}) < q_j^(-j)  <=>  2 * 8^(M_{j+1}) * q_j^j < 9^(M_{j+1})
    check(f"W5_liouville_bound_j{j}",
          2 * 8 ** M[j] * q_j ** j < 9 ** M[j],
          f"2*8^{M[j]}*q_{j}^{j} < 9^{M[j]} exactly")

# ---- the all-j bound ------------------------------------------------------
# 2(8/9)^6 < 1 and 9 < 2^4 reduce the general bound to
#   1 - 16(j+1)M_j + 4j(M_j + 1) <= 0,
# whose M_j-coefficient -(12j + 16) is negative, so the maximum over
# M_j >= 1 is 1 - 16(j+1) + 8j = -15 - 8j < 0 for every j >= 1.
check("W6_contraction_seed", 2 * 8 ** 6 < 9 ** 6 and 9 < 2 ** 4,
      "2*8^6 = 524288 < 531441 = 9^6 and 9 < 16")
check("W6_all_j_coefficient",
      all(1 - 16 * (j + 1) + 8 * j == -15 - 8 * j for j in range(1, 80)),
      "at M_j = 1 the exponent margin is -15-8j < 0; the M_j-coefficient "
      "-(12j+16) is negative, so every M_j >= 1 satisfies the bound")
check("W6_floor_slack",
      all(100 * (j + 1) * mj // 6 >= 16 * (j + 1) * mj
          for j in range(1, 6) for mj in (1, 2, 5, 200, 60000)),
      "floor(M_(j+1)/6) >= 16(j+1)M_j on a spot grid (exact inequality "
      "100/6 - 16 = 2/3 > 0 gives the general case)")

# ---- the tail is positive and geometrically dominated ---------------------
# 0 < B - r_j = (2/9) sum_{h>j} (8/9)^(M_h) <= 2 (8/9)^(M_{j+1}) since the
# M_h are strictly increasing integers; check the first partial tails
tail_ok = True
for j in (1, 2):
    partial_tail = sum(Fraction(2, 9) * Fraction(8, 9) ** M[h]
                       for h in range(j, len(M)))
    ceiling = 2 * Fraction(8, 9) ** M[j]
    tail_ok = tail_ok and 0 < partial_tail < ceiling
check("W7_tail_positive_dominated", tail_ok,
      "0 < B - r_j (first omitted term) and the geometric ceiling "
      "2*(8/9)^(M_(j+1)) dominates the partial tails exactly")

print()
print("NOTE: irrationality and the Liouville conclusion follow as on the "
      "page: r_j != B with |B - r_j| < q_j^(-j) and q_j -> infinity forces "
      "any rational B = a/b into b > q_j^(j-1) -> infinity; hence B is "
      "irrational, and the displayed bounds make it Liouville.")
print("NOTE: the witness is NOT asserted to satisfy H1; it refutes the "
      "natural-partial-sum-to-limit inference only, not L527.")

print()
print(f"{NCHECK} checks, {len(FAILS)} failures")
if FAILS:
    print("FAILED: " + ", ".join(FAILS))
    sys.exit(1)
print("VERDICT SPARSE WITNESS CHECKS GREEN")
