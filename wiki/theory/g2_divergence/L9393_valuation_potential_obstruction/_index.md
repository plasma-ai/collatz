---
name: theory/g2_divergence/L9393_valuation_potential_obstruction
title: "Valuations alone cannot make every paid return descend"
desc: "One positive paid no-descent prefix contains a strictly growing counter step with unchanged binary and ternary valuations, defeating every height-plus-valuation potential on the full guarded graph."
tags: []
sources: []
id: L9393
statement: |
  For the centered counter z=7153s+194439 of L9390, there is no
  real function f on pairs of nonnegative integers for which
  log_2(z)+f(v2(z),v3(z)) is nonincreasing on every admissible
  counter step occurring before original descent on a paid pair
  n=8s_initial-1, m=7s_initial-1. The same assertion holds for
  steps accelerated from one C1 clock to the next, where
  C1(z)=3^13(z-64813)/2^20. A witness has
  s_initial=2373161742373568006, code 111, and consecutive
  counters 25810235167920566107437 and 39243556560158367743277,
  both with v2=0 and v3=13. This does not assert that the
  initial source is a least divergent H2 integer.
status: proved
tier: 0
depends_on: [L9390]
created: 2026-10-28T10:12:00Z
updated: 2026-10-28T10:24:48Z
---

# Valuations alone cannot make every paid return descend

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9393_valuation_potential_obstruction/_proof|_proof]]: A complete paid prefix grows within the same valuation class; Chinese remainder conditions show that binary reserve and ternary valuation can vary independently.

***

**Standing.** Author-recorded proof, tier 0. The
[argument](_proof.md) has no independent examination or Lean warrant.

**Scope.** The obstruction is to a potential on all admissible paid prefixes. A potential using residues, the full integer unit, or an actual least-counterexample hypothesis is not excluded.

**Dependency roles.**
[[theory/g2_divergence/L9390_expanding_pole_grammar/_index|L9390 supplies the exact literal return maps and their binary cylinders]].

## Roadmap

The stated result is proved at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/ordinary_completion|ordinary-completion sketch states the remaining construction obligations]].
The shared
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/evidence/_index|executable evidence replays the exact witnesses and controls]]
from retained inputs; passing it confers no verification tier.
