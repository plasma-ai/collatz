---
name: theory/g0_cycles/L9059_three_type_common_slope_restriction
desc: "Three context states with one smooth slope and all same-cell transitions supply only shifts."
tags: []
sources: []
id: L9059
statement: |
  Use T_w(x)=(3^K x+N(w))/2^A, with cell (K,A) given by length
  and total exponent.
  Let the three source blocks be C_0=12, C_1=112 and C_2=122.
  For i=0,1,2 let phi_i(x)=alpha*x+beta_i with a common alpha>0
  and all coefficients in Z[1/6]. Require for all nine ordered pairs
  (i,j) a positive-exponent word Y_ij in the same cell as C_i such
  that T_(Y_ij) phi_i=phi_j T_(C_i).
  Then all three phi_i are equal and the common map is exactly one
  of x, (3x+1)/2, or (4x-1)/3. All nine target words are binary.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T12:21:05Z
---

# theory/g0_cycles/L9059_three_type_common_slope_restriction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9059_three_type_common_slope_restriction/_proof|_proof]]: Three context states with one smooth slope and all same-cell transitions supply only shifts.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is the
mathematical warrant; the exact executable checks are author evidence,
not independent verification.

The [[research/g0_cycles/recursive_denominator_targets/cyclic_anchors/_index|cyclic-anchor account]]
explains this claim's role in the complete ordinary-source supplier sketch
and preserves the failed stronger inferences. It does not settle the
arbitrary binary or nonbinary supplier.

**How to verify.** Read the proof and run the command in the
[[research/g0_cycles/recursive_denominator_targets/cyclic_anchors/evidence/_index|shared evidence account]],
which states the exact finite coverage and its limitations.

## Roadmap

The stated result is complete at author standing. The research account names
the additional source-selection hypotheses needed for a uniform supplier.
