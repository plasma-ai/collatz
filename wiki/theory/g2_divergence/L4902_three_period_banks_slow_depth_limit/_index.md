---
name: theory/g2_divergence/L4902_three_period_banks_slow_depth_limit
title: Three specified primitive banks fail on slow-depth excursions
desc: A formal H2 family has exact complete contents 1, 3 and 9 in three specified banks, with
  all their surpluses below 16 and tending to minus infinity.
tags: []
sources: []
id: L4902
statement: Let D_j=8+floor(sqrt(j)) and r_j=D_j+1. Stage j has four deep blocks 1^d0 with depths
  (D_j,D_j+1,D_j+2,D_j+3), allowing the middle two to be interchanged, followed by (110)^r_j
  and e_j extra zeros. Choose e_j as the largest positive integer congruent to 2 modulo 6 for
  which lambda_j=3^(6D_j+8)/2^(7D_j+13+e_j)>=4/3. Every such infinite tape is non-eventually-periodic,
  H2 and DIV*. For the three original-seed forms specified in Conventions (all-ones at the stage
  start, first deep period at that start, and 110 at the shallow cut), the complete gcds are
  respectively 1, 3 for j>=1 and 1 for j=0, and 9. Their exact seed valuations are respectively
  t_j+D_j, t_j+2D_j+1, and q_j+3r_j. Each primitive surplus is strictly below 16 for every j
  and tends to minus infinity. This bound concerns only these forms and cuts, not other periods,
  other cuts, Hankel forms or joint linear combinations; it makes no rationality or integer-realizability
  assertion.
status: proved
tier: 0
depends_on: []
created: '2026-10-26T05:48:17Z'
updated: 2026-10-26T05:55:32Z
---

# Three specified primitive banks fail on slow-depth excursions

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4902_three_period_banks_slow_depth_limit/_proof|_proof]]: A complete author-recorded argument with exact coefficient normalization and explicit scope.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. There is no
independent whole-statement examination or Lean warrant. The exact finite
checks support only their declared ranges; the infinite assertions rest
on the written proof. L528 remains open.

**Conventions.** Bits and depths have the shortcut meaning: in z=x+1
coordinates the branches are `3z/2` and `(z+1)/2`. Formal pd, H2 and
DIV* have the definitions in the proof. At the full stage-start prefix
write `2^t z_t=3^O z_0+E`, put `Delta=3^D-2^(D+1)`, and at the first
110 cut write `q=t+4D+10`, `O_q=O+4D+6` and
`2^q z_q=3^O_q z_0+E_q`. The raw pairs are

```text
(3^O, E),
(Delta*3^O, Delta*E+2^(t+D)),
(3^O_q, E_q+4*2^q).
```

Divide each pair by its complete positive gcd. Its primitive height is
`|A|+|B|` and its surplus is `M-log_2(|A|+|B|)` at the exact valuation M.
This is a counterexample to a proposed supplier made only from those
three banks. It is not an obstruction to an unrestricted supplier.

**How to verify.** Read the [proof](_proof.md) and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/balanced_excursions/evidence/_index|shared exact evidence over its stated finite domains]].

## Roadmap

The stated result is complete at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/balanced_excursions/_index|full-H2 supplier interface]]
requires a structural estimate beyond these prescribed tapes or banks.
