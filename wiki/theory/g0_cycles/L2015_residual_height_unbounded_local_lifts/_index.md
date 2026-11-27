---
name: theory/g0_cycles/L2015_residual_height_unbounded_local_lifts
desc: "Height-37 ordinary local trajectories keep both actual coordinate denominators and full height order while their sum grows without bound."
tags: []
sources: []
id: L2015
statement: |
  Set H=37, B=2^H, delta=1777, d=616318177, k=(B+1)/delta,
  h=(B-1)/d, U=-25098111511272489809,
  V=-18823583633608446901, and s=205439395.
  For every integer n>=0 put Z=2418019545689862679737750277
  +n*delta*9*2^77, Z_minus=(4Z-delta)/3, Z_plus=(3Z+delta)/2^38.
  At (Z_minus,U),(Z,V),(Z_plus,s), define
  l=(k*Z_i+h*V_i)/2 and sigma=(k*Z_i-h*V_i)/(2B).
  All six inverse phases are positive odd integers prime to 3 and obey
  sigma<l<B^2*sigma. The first transition is a literal 3x+1 step with
  exponents (2,2); the second has exponents (75,1) and swaps orientation.
  At each pair den((l+B*sigma)/(B+1))=delta and
  den((l-B*sigma)/(B-1))=d. Their orders of 2 are 74 and 37.
  The reversal output satisfies 3s>=d, and the central sigma divided by
  k*2^39*3 is unbounded as n grows. No global closure is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T15:20:05Z
---

# theory/g0_cycles/L2015_residual_height_unbounded_local_lifts

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2015_residual_height_unbounded_local_lifts/_proof|_proof]]: A fixed reduced difference path and an explicit affine progression of sum numerators retain every local ordinary phase.

***

The [construction](_proof.md) refutes a size bound inferred only from
adjacent ordinary inverse phases, both reduced coordinate denominators,
full height order, and a large reversal output. It is a finite-window
family, not a cycle or a counterexample to constant-height cycle exclusion.
There is no full-return $D$ or $M$ in its hypotheses.

**Standing.** Author-recorded, tier 0. The
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/evidence/_index|re-runnable evidence]]
checks all six phases and both literal transitions at three parameters.
The positive affine increments in the proof establish the infinite family.

## Roadmap

The local obstruction is complete at author standing. A full-cycle bound
must use global closure beyond these hypotheses. The
[[theory/g0_cycles/L2014_two_sided_ordinary_sum_grid/_index|strong ordinary grid]]
remains valid; this family shows its positive quotient is locally unbounded.
