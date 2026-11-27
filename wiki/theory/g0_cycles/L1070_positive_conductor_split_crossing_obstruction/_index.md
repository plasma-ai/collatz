---
name: theory/g0_cycles/L1070_positive_conductor_split_crossing_obstruction
desc: "A two-point transported crossing needs two positive-conductor arc totals; the cell (K,A)=(306,485) admits no such split."
tags: []
sources: []
id: L1070
statement: |
  Let w have positive integer exponents, length K, total A, and
  positive conductor Delta=2^A-3^K. Let x_k be its positive rational
  cycle values. For 1<=tau<K and c in Z put
  R_k=x_k-2^(S_k(tau)-c)*x_(k+tau), where S_k(tau) is the
  cyclic tau-arc exponent sum. If R has both signs, necessarily
  2^c>3^tau and 2^(A-c)>3^(K-tau). In particular, in the cell
  (K,A)=(306,485), every such R has constant strict sign for every
  word, every tau, and every c: this cell has no split satisfying
  both inequalities. For each tau it suffices to test the least
  integer c with 2^c>3^tau; its complementary inequality fails.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T21:48:31Z
updated: 2026-10-24T21:48:31Z
---

# theory/g0_cycles/L1070_positive_conductor_split_crossing_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1070_positive_conductor_split_crossing_obstruction/_proof|_proof]]: Positive arc numerators force constant signs outside the two-positive-conductor region; an exact finite check closes the named cell.

[[theory/g0_cycles/L1070_positive_conductor_split_crossing_obstruction/evidence/_index|evidence/]]: The complete 305 integer comparisons excluding every positive-conductor split of the (306,485) cell.

***

The [proof](_proof.md) uses positivity of both arc numerators. The
cell assertion is reduced to 305 exact integer comparisons, checked
by the evidence. It applies to every ordering in that cell, including
the supplied coprime fixtures, with no minimum-size hypothesis.

**Standing.** Author-recorded proof with a complete finite remainder,
tier 0. The obstruction is to sign changes of the displayed transported
two-point comparisons. It does not prohibit small two-point values
without crossings, multipoint comparisons, or integer-only surgery.

**Evidence.** From the repository root, run
`uv run --no-sync python wiki/theory/g0_cycles/L1070_positive_conductor_split_crossing_obstruction/evidence/main.py`.
No search cutoff or floating-point logarithm enters the 305 comparisons.

## Roadmap

The stated obstruction has no remaining proof obligation. The
[[research/g0_cycles/uniform_gcd_cycle_exclusion/shift_crossings/_index|coprime
reconstruction problem]] needs another forcing principle; a four-point
certificate for one fixture remains finite evidence rather than a
uniform replacement.
