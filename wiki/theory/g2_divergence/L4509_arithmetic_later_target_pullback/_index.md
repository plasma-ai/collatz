---
name: theory/g2_divergence/L4509_arithmetic_later_target_pullback
title: "Arithmetic pullback to a later transformed target"
desc: "Two odd-congruence pullbacks at original depth prefix 5,2,2 reach a later B target; the guard n=558 mod729 includes sources divisible by three."
tags: []
sources: []
id: L4509
statement: |
  Let T be shortcut 3x+1. If n>0 has parity prefix 11111011011011
  and either n=29 mod81 or n=558 mod729, define respectively
  m=(68n-109)/81 or m=(544n-1017)/729. In both cases m is an
  integer with 0<m<n. Its initial parity word is respectively
  1111101011110010 (length 16) or 1111110101011110010 (length 19),
  and T^L(m)=(17*T^9(n)-75)/32=B(T^9(n)) at that length L, where
  B(x)=x+T(x)+T^2(x)-T^4(x)-T^5(x).
  If in addition the future from T^6(n) is an infinite concatenation
  of 110 and 1110, then m has a divergent H2 orbit. Thus a least
  positive divergent H2 seed cannot satisfy these hypotheses.
status: proved
tier: 0
depends_on: [L4500]
created: 2026-10-26T16:10:19Z
updated: 2026-10-26T16:17:36Z
---

# Arithmetic pullback to a later transformed target

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4509_arithmetic_later_target_pullback/_proof|_proof]]: Exact affine identities, ordinary integrality, literal output and original-source descent for two original arithmetic guards.

***

**Standing.** Author-recorded proof, tier 0, with exact symbolic and
ordinary-integer replay checks. No independent review is asserted.

The finite parity prefix has first return depths 5,2,2 and begins the
next return with two odd steps. The infinite-tail premise is needed only
to transfer divergence and H2 from
[[theory/g2_divergence/L4500_restricted_return_phase_descent/_index|L4500's literal B operation]].
The original source n remains in the comparison, even though the output
joins a later point of the transformed orbit.

The first guard has n=2 mod3 and so is already excluded for a least H2
source by its smaller odd predecessor. The second guard instead has
3 dividing n, where that immediate predecessor does not exist. The first
formula remains an exact pullback identity; only the second adds a case
beyond that elementary least-source restriction.

The [proof](_proof.md) checks the exact carry, source congruence and
positive strict descent.

## How to verify

Run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/evidence/_index|shared evidence's symbolic prefix identity and literal positive histories]].

## Roadmap

The stated conditional pullback is complete at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/prefix_coverage|prefix supplier]]
still lacks coverage of all original sources and arbitrary H2 profiles.
