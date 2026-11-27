---
name: theory/g2_divergence/L4833_integer_window_and_shell_bounds
title: "Integer forcing bounds for past windows and shell occupancy"
desc: "Exact affine words identify past decoding with a binary size cutoff; a separate ternary entropy charge gives summable reciprocals on distinct positive histories."
tags: []
sources: []
id: L4833
statement: |
  For T_(a,c)(x)=x/2 on even nonnegative integers and (ax+c)/2 on
  odd integers, where a>=3 is odd and c is either 1 or -1, a length-h
  parity word with integer h>=1 and k odd steps at j_0<...<j_(k-1) has
  2^h T^h(x)=a^k x+B, B=c sum_(i<k)a^(k-1-i)2^j_i,
  with |B|<=2^(h-k)(a^k-2^k)/(a-2)<=a^h.
  A fixed displacement delta at length h has x<=2^h|delta|+a^h
  and at most one state for each parity word. It occurs at most 2^h
  times on a distinct-state history. A past word of integer length ell>=1 with k
  odd steps determines T^ell(x) modulo a^k, and
  T^ell(x)<a^k if and only if x<2^ell.
  For a distinct positive shortcut 3x+1 history, the number N_m of
  visits to [2^m,2^(m+1)) obeys N_m<=(m+3)2^(49m/50) for m>=98.
  Consequently sum_t 1/x_t is finite. If o_t counts the odd steps
  before t, then x_t=(3^o_t/2^t)sigma_t for a positive increasing
  sigma_t converging to a finite positive limit.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T21:30:00Z
updated: 2026-10-27T21:33:25Z
---

# Integer forcing bounds for past windows and shell occupancy

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4833_integer_window_and_shell_bounds/_proof|_proof]]: Author proof of L4833: Exact affine words identify past decoding with a binary size cutoff; a separate ternary entropy charge gives summable reciprocals on distinct positive histories.

***

**Standing.** Author-recorded proof, tier 0. The integer statements do not imply the conditional-product payment.

Past-word congruence is useful only together with its archimedean cutoff. That cutoff is exactly the finite binary size condition on the earlier state; no additional compression from shallow membership is established.

The shell saving uses positivity, distinctness and bounded-interval parity-word injectivity. Its entropy argument is ternary: the analogous quinary threshold is below one half. Signed positive cycles do not meet the distinctness hypothesis and remain allowed.

The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/evidence/_index|exact evidence checks all affine words through length twelve, complete-source windows and the local reciprocal-payment counterexample]].

## Roadmap

The stated bounds are proved at author standing. [[theory/g2_divergence/L4832_conditional_source_payment/_index|Coupling reciprocal forcing to the conditional-density denominators remains open]]; the literal coefficient-one local payment is false on a complete positive source.
