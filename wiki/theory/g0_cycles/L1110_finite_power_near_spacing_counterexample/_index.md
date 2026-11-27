---
name: theory/g0_cycles/L1110_finite_power_near_spacing_counterexample
title: "A near counterword passes every anchor for powers one through forty"
desc: "A primitive (65,41) rational cycle satisfies original spacing and all primitive source-aware transform bounds for the finite power family."
tags: []
sources: []
id: L1110
statement: "For the primitive word 10011010000110011101001100100110011111101110111111111011110111100 at (A,K)=(65,41), the least Bezout choice is (h,u)=(12,19), Delta=D=420491770248316829>0, and 3^h>2^u. Its minimum original two-sided spacing ratio is 971770115286581163/D>1. For every odd anchor and every j=1,...,40, the transform (1-M^j)v with primitive integer-coefficient normalization has positive coordinates and nonzero pair differences, and all complete-source two-sided spacing ratios pass. The minimum over that entire transformed family is 1005650126581194120/D>1, attained at j=1. At j=1 every anchor has at least four pairs with a nonempty matched source context. Thus the all-anchor supplier remains false when strengthened by exactly these powers 1 through K-1."
status: proved
tier: 0
depends_on: [L1090]
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T19:43:35Z
---

# A near counterword passes every anchor for powers one through forty

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1110_finite_power_near_spacing_counterexample/_proof|_proof]]: A direct power-coefficient construction, its integer interface, and all pair comparisons for forty powers at forty-one anchors.

[[theory/g0_cycles/L1110_finite_power_near_spacing_counterexample/evidence/_index|evidence/]]: The exact (65,41) all-anchor witness for every power from one through forty, with all source labels and controls.

***

## Statement and conventions

The word and exact conclusions are in the frontmatter. Original states are
those of the source-one shortcut map. For a pair, r is the maximal common
future parity length and o counts ones in its maximal common past parity
block; the original ratio is abs(n_s-n_t)/(2^r*3^o).

At an odd anchor take q_0=0, C_i=floor(Ai/K), d_i=q_i-C_i,
v_i=2^d_i*y_i, U f_i=2^(C_(i+1)-C_i)*f_(i+1), and M=2^u U^(-h).
Extend C and q to integer indices, with d periodic. Clear the dyadic
coefficients of (1-M^j)v and divide by the gcd of all integer coefficient
entries; apply the same factor to its source. The resulting recurrence is
2^c_i*x_(i+1)=3*x_i+b_i. Match complete pairs (c_i,b_i), not c alone.
The transformed ratio is abs(x_i-x_l)/(2^s*3^t), where s is the
c-sum of the maximal common future label block and t is the length of
the maximal common past label block. Only nonzero differences are tested.

**Dependency role.**
[[theory/g0_cycles/L1090_full_tail_head_nonvanishing/_index|L1090 supplies
the actual weighted-shift transform and source recurrence]]. The power and
primitive coefficient construction is written explicitly in the proof.

## Standing and scope

Author-recorded finite counterexample, tier 0, in [_proof.md](_proof.md).
No independent verification or Lean warrant is asserted. This is a statement
about j=1,...,40, not all positive integer powers. The word has denominator
D>1 and is not an integer cycle.

[[theory/g0_cycles/L1109_all_anchor_near_spacing_counterexample/_index|The
smaller (27,17) word]] already refutes the power-one supplier; the present
word also tests nonempty matched contexts at every anchor and passes the
stated finite power strengthening. Neither word excludes the near
integer-cycle branch.

## Evidence

Run `uv run --no-sync python wiki/theory/g0_cycles/L1110_finite_power_near_spacing_counterexample/evidence/main.py`
from the repository root. Its default run checks the full finite power
family, all original pairs, every odd anchor, and the retained signed and
multiplier controls. The exact replay covers 1344800 transformed pairs for
this word. `--quick` retains the same coverage for this claim.

## Roadmap

The finite witness is complete. The
[[research/g0_cycles/all_anchor_near_spacing/_index|all-anchor spacing
argument]] records the failed supplier and the remaining arithmetic gap.
No statement about the unlimited power family is established here.
