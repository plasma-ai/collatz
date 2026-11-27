---
name: theory/g2_divergence/L4821_persistent_source_mass_lower_bound
title: "Completed sources retain unbounded source-dependent mass charges"
desc: "Powers of two and their odd completions have logarithmic mass lower bounds at every later cut, ruling out even delayed seed-uniform mass bounds."
tags: []
sources: []
id: L4821
statement: |
  For the shortcut 3x+1 history of a positive integer n put
  F_N(s,u)=sum_(0<=t<N)s^t u^(T^t(n)) and
  M_N=integral_(T^2) log(1+|F_N|^2), with normalized Haar measure.
  If n=2^m and m>=128 is an integer, then for every N>=m,
  M_N>=(1/12)log(1+m/8).
  If n=(2^m-1)/3 with even m>=202, then for every N>=m,
  M_N>=(1/12)log(1+(m-1)/8).
  Both families are bounded H2(1) histories. Consequently no finite
  constant independent of n bounds M_N along some unbounded sequence
  of cuts for every ordinary H2 source, even if the cuts and a starting
  delay may depend on n.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T17:05:33Z
updated: 2026-10-27T17:05:33Z
---

# Completed sources retain unbounded source-dependent mass charges

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4821_persistent_source_mass_lower_bound/_proof|_proof]]: Author proof of L4821: Powers of two and their odd completions have logarithmic mass lower bounds at every later cut, ruling out even delayed seed-uniform mass bounds.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or formal verification is claimed.

These are actual positive integers with their complete original histories. The lower bound persists after entry into the ordinary cycle and holds for all later cuts; it is not merely an obstruction at a long transient prefix. The conclusion requires a permanent source-dependent allowance in the mass supplier. It does not assert that M_N diverges for any one fixed n.

The [proof](_proof.md) is complete at author standing. The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/evidence/_index|shared exact evidence]] checks the stated finite witnesses and algebraic identities; it does not establish an infinite conclusion by extrapolation.

## Roadmap

The stated proposition is complete at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/_index|The same-source budget sketch]] identifies the remaining arithmetic estimate needed for L528.
