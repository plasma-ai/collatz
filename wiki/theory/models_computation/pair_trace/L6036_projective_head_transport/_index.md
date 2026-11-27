---
name: theory/models_computation/pair_trace/L6036_projective_head_transport
desc: "Projective head costs transport exactly across original endpoints and converge uniformly on gaining heads; bounded cost still permits an infinite unit inverse ray."
tags: []
sources: []
id: L6036
statement: |
  For the shortcut positive 3x+1 map and a positive integer n, let
  x_t=T^t(n), A_t=3^O_t/2^t, J_t=(x_t+1)/A_t, and fix a nonnegative
  integer H and R>=J_H. On every positive integer
  incoming head at t<=H, let z be a backward state, k its suffix clock,
  gamma=k/A_t, Y=R/gamma-z, p=gamma(z+1), rho=Y/z, and
  psi=(Y-1)/(z+1)=R/p-1. Both rho and psi are nondecreasing backwards.
  Appending the original suffix from t to u<=H preserves every old
  state (z,gamma,Y) and the maximum of each projective cost on the
  complete head. A strict gain gamma_final>1 satisfies m+1<J_t and
  stays in p>2 and rho<R-1. Increasing R by Delta>0 changes psi by
  Delta/p<Delta/2 and rho by less than Delta on every gaining head.
  Nevertheless at endpoint 7 with A=1 and R=8 there is an infinite
  legal inverse ray with infinitely many odd unit states, gamma tending
  to zero, and rho<=15/101 throughout; endpoint 7 has no gaining head.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T15:22:09Z
updated: 2026-10-27T15:22:09Z
---

# theory/models_computation/pair_trace/L6036_projective_head_transport

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6036_projective_head_transport/_proof|_proof]]: Exact price recurrences prove projective transport and uniform horizon control; a guarded unit ray disproves finiteness of the resulting corridor.

[[theory/models_computation/pair_trace/L6036_projective_head_transport/evidence/_index|evidence/]]: Exact full-conductor tests of complete projective transport, long incoming heads, horizon shifts, a unit escape ray and both control maps.

***

The [proof](_proof.md) removes the added-tail cost of an absolute
negative-anchor cap. It retains the entire incoming ternary conductor
and one literal positive integer source. Its infinite unit ray shows
why the repaired projective bound is not a finite-search theorem or a
source supplier.

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/source_entry/_index|The source-entry argument]]
uses this transport to separate geometry from the remaining lower
bound on newly arriving integer sources. Source-weighted summability
and variable-block identities do not supply that lower bound.

## Verification

Author-recorded, tier 0. The [evidence](evidence/_index.md) checks full
guards, twelve transported heads, both long witnesses of L6035,
an 80-block unit ray and the control maps. The proof supplies the
universal quantifiers; no independent review or Lean proof is claimed.

## Roadmap

The stated transport and infinite-ray construction are closed at
author standing. A source-conditioned estimate forcing a new gaining
head remains open and is not part of the theorem.
