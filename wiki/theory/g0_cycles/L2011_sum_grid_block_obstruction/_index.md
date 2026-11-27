---
name: theory/g0_cycles/L2011_sum_grid_block_obstruction
desc: "An ordinary denominator forces long blocks to distinguish sum phases; exact counting excludes a large height-37 family."
tags: []
sources: []
id: L2011
statement: |
  Let alpha be a positive word of length t, total a, primitive period d,
  and D=2^a-3^t>0. Let z_i=rho(rotation_i(alpha))/D and let delta_D be
  their common reduced denominator. If distinct phases among the d
  phases share an L-letter forward block of total S, then
  2^S divides delta_D(z_i-z_j), and
  2^S <= abs(delta_D(z_i-z_j)) < delta_D max_i z_i.
  If 0<a-t log_2(3)<1, epsilon=D/2^a, and
  P=max_i(E_i-ai/t)-min_i(E_i-ai/t), then
  max_i z_i < 2^(P+1)t/(3 epsilon) and S>=aL/t-P.
  Consequently, if the latter lower bound is at least
  log_2(delta_D max_i z_i), all L-blocks on the d phases are distinct.
  For H=s=37, set lambda=17893411524264,
  p=7424487058133643226760315326773094104089923645409653507784052165424058333411159500681369602,
  q=4684329789982734508069668273531137423535988313371414820725252763148986544730991453819737163,
  t=lambda q, a=lambda p, and r=(a-t)/37-1.
  Every word alpha_i=1+37b_i+e_i with b_i in {0,1},
  sum b_i=r, e_i nonnegative integers and sum e_i=37 fails
  D | (2^37+1)rho(alpha) in either of these two cases:
  (i) e_i=0 wherever b_i=0 and P<=731; or (ii) P<=74 without that
  support restriction. Case (ii) includes every allocation of the 37
  extras on the mechanical skeleton b_i=floor((i+1)r/t)-floor(ir/t).
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T13:03:18Z
---

# theory/g0_cycles/L2011_sum_grid_block_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2011_sum_grid_block_obstruction/_proof|_proof]]: Repeated forward blocks force a power-of-two gap on the integer sum grid, and exact word counts contradict it.

***

The general grid lemma retains the common denominator of all phases. Its
height-37 applications handle all distributions of the exceptional divisions,
including placements at normal letters that escape the all-normal-one theorem.

The fixed result is source-free: its exact word count and logarithm certificate
exclude the full sum divisibility without factoring or expanding its enormous
return denominator. It does not supply a profile bound for arbitrary sources.

**Standing.** Author-recorded, tier 0. No independent review or whole-target
exclusion is asserted.

**How to verify.** Read the [proof](_proof.md), then run the command at
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/coupled_blocks/evidence/_index|the shared evidence entry point]].
The fixed large parameters are checked by exact integer and rational
arithmetic; no enormous source word is expanded.

## Roadmap

The stated result is complete at author standing.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/coupled_blocks/_index|The consuming argument]] retains the missing implication
for general forcing-one sources.
