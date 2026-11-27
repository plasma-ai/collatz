---
name: theory/g2_divergence/L4823_lag_collision_price_and_finite_lifts
title: "Lag collisions price logarithmic mass; finite lifts vary the source"
desc: "An exact fourth-moment lower bound and finite-cylinder lift lemma distinguish a necessary collision price from a fixed-source supplier."
tags: []
sources: []
id: L4823
statement: |
  For any integer tape x_0,...,x_(N-1), N>=1, put F_N=sum_(t<N)s^t u^(x_t),
  M_N=integral log(1+|F_N|^2), a(h,delta)=#{t:0<=t<t+h<N,
  x_(t+h)-x_t=delta}, and P_N=sum_(h=1)^(N-1)sum_delta binom(a(h,delta),2).
  With normalized Haar measure on the two-torus, E_N=integral |F_N|^4
  =2N^2-N+4P_N and M_N>=(N^2/E_N)log(1+E_N/N).
  Consequently M_N<=C, C>0, forces
  P_N>=[N^2/(4C)]log(1+N)-N^2/2+N/4.
  For the shortcut map with odd a>=3 and c in {-1,1}, fix M>=N and
  0<=r<2^M. All positive lifts n_m=r+2^M m have the same first M parities.
  All but at most binom(N,3) positive integers m have P_N(n_m)=0, hence
  M_N(n_m)>=(N/(2N-1))log(2N).
  This varying-source conclusion does not refute a cofinal bound C(n,V)
  for each fixed ordinary source.
status: proved
tier: 0
lean: Collatz.L4823.claim
depends_on: []
created: 2026-10-27T19:11:37Z
updated: 2026-11-23T20:33:20Z
---

# Lag collisions price logarithmic mass; finite lifts vary the source

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4823_lag_collision_price_and_finite_lifts/_proof|_proof]]: Author proof of L4823: An exact fourth-moment lower bound and finite-cylinder lift lemma distinguish a necessary collision price from a fixed-source supplier.

***

**Standing.** Author-recorded proof, tier 0. The declaration named in the
`lean:` field, `Collatz.L4823.claim`, exists in the Lean corpus and passes the
axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, and no independent
examination is claimed, so the tier stays as recorded.


The fourth moment supplies a necessary price for a bounded mass, not a sufficient estimate of that mass. Two nonnegative distributions with equal first and second moments can have respectively vanishing and divergent logarithmic means; the proof gives explicit examples.

The finite-lift lemma applies to the signed-three and quinary controls as well. Its positive lift parameter eventually vanishes when the original integer is held fixed and the word length grows. Thus neither a source-dependent allowance nor full-future pd membership is removed by this lemma.

The [proof](_proof.md) includes every quantifier and the terminal-depth qualification. Eight retained positive integer lift witnesses have collision-free prefixes of length 1024 and subsequently enter the ordinary cycle. They simultaneously illustrate the finite-lift conclusion and a source-dependent all-cut bound. Their exact seeds are inputs to the shared evidence.


The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/evidence/_index|shared exact evidence]] rebuilds the finite inputs and checks the stated identities. It does not infer an infinite supplier from finite successes.

## Roadmap

The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/_index|signed-tail and joint-product sketch]] states the remaining fixed-source arithmetic link toward L528.
