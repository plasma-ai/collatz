---
name: theory/g2_divergence/L4825_nonzero_return_average_obstruction
title: "Uniform averages along a nonzero return cannot pay the scale budget"
desc: "Injective positive increments force a linear full-successor energy cost for uniform symmetric averages along any nonzero spatial phase."
tags: []
sources: []
id: L4825
statement: |
  Let x_0,...,x_(N-1), N>=3, be consecutive positive states of the shortcut
  3x+1, 3x-1 or 5x+1 map, and F=sum_(t<N)s^t u^(x_t). For arbitrary
  h>=1, delta!=0 and m>=1 put z=s^h u^delta and
  q=1-(1/(2m))sum_(j=1)^m(z^j+z^(-j)). Then
  ||Fq||_2^2 >= [(3m+1)N-(5m+3)]/(8m) >= (3N-5)/8.
  For lambda>0, even optimizing a scalar multiple of q gives cost
  ||1-aq||_2^2+lambda||Faq||_2^2 at least
  lambda(3N-5)/(8+lambda(3N-5)).
  Consequently trials of this form alone cannot yield a bounded sum over
  scales lambda=4^(-r), even if h, delta and m vary with the cut and scale.
  This is a restriction on uniform one-direction trials, not on general
  weighted or multidirectional phase filters.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T19:11:37Z
updated: 2026-10-27T19:16:50Z
---

# Uniform averages along a nonzero return cannot pay the scale budget

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4825_nonzero_return_average_obstruction/_proof|_proof]]: Author proof of L4825: Injective positive increments force a linear full-successor energy cost for uniform symmetric averages along any nonzero spatial phase.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or formal verification is claimed.


The statement applies to the full actual successor Q_N because its states are another consecutive segment of the same positive orbit. Both time and spatial phases, and every cross term, remain in the proof.

At the positive cycle source 1 and cut 256, the original phase (1,1) occurs at 128 full-pd starts. Its successor trial with m=1 has exact energy 130. Thus a periodic-style boundary payment N-a(1,1)<=C+h cannot hold for this nonzero displacement along all late cuts of that same cycle.

The [proof](_proof.md) uses positivity and exact forcing. It works equally for signed three and quinary five and is therefore not a ternary arithmetic distinction. The joint product repair lies outside its stated trial class.


The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/evidence/_index|shared exact evidence]] rebuilds the finite inputs and checks the stated identities. It does not infer an infinite supplier from finite successes.

## Roadmap

The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/_index|signed-tail and joint-product sketch]] states the remaining fixed-source arithmetic link toward L528.
