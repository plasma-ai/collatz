---
name: theory/g2_divergence/L4521_periodic_constant_source_descent
title: "Original-source descent from a periodic negative constant"
desc: "A literal seventy-step pullback contracts the original source on a specified binary cylinder with 3^38 dividing the source; the exponent is sharp for one uniform inverse word at this endpoint."
tags: []
sources: []
id: L4521
statement: |
  Let T be the shortcut 3x+1 map. For every positive integer n with
  n=15775 mod16384 and 3^38 dividing n, put
  y=(37179n-677)/16384 and
  m=(1224979098644774912/1350851717672992089)n-5.
  Then m is a positive integer smaller than n and its literal parity
  word W=11(011)^18 10001011110010 has length70 and T^70(m)=y.
  The source coefficient is less than91/100 and the peak original
  inverse price along this word is51/2, starting at37179/16384.
  If T^9(n) has an entire divergent unit-gap return sequence of
  depths in {2,3}, then m is also divergent H2. Thus a least positive
  divergent H2 source cannot satisfy these joint hypotheses.
  Moreover38 is the least b>=0 for which a single fixed inverse word
  at y gives an integral affine source Cn+B with 0<C<1 for every
  positive n in n=15775 mod16384, n=0 mod3^b. This optimality does
  not cover words selected by additional digits or other endpoints.
status: proved
tier: 0
depends_on: [L4500]
created: 2026-10-27T01:20:00Z
updated: 2026-10-27T01:31:01Z
---

# Original-source descent from a periodic negative constant

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4521_periodic_constant_source_descent/_proof|_proof]]: A negative periodic affine constant gives a positive literal source on an exact original congruence; a complete bounded-word reduction proves the guard optimum.

***

**Standing.** Author-recorded proof and exact finite computation, tier 0.
No independent review or whole-target proof is asserted.

The arithmetic construction is unconditional on its stated congruences.
Its H2 consequence uses
[[theory/g2_divergence/L4500_restricted_return_phase_descent/_index|L4500 to provide the literal divergent bounded-run orbit from the entire depth-two/three tail]].
An ordinary least-source contradiction suffices; this consequence does
not require a finite-completion premise.

## How to verify

The [proof](_proof.md) gives the word identity, integrality, positivity,
H2 implication and the finite reduction for optimality. Run from the
repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/evidence/main.py
~~~

The driver literally replays four fixed positive sources, checks both
controls, and exhausts the 162915-node dyadic-constant tree with at most
44 odd and 24 even inverse steps. An incomplete search is a failure.
The computed optimality concerns one uniform word on the whole named
arithmetic cylinder, not an arbitrary H2 source supplier.

## Roadmap

The stated restricted descent and uniform-word optimum are complete at
author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/periodic_constants|periodic-constant construction]]
leaves availability of suitable endpoints, constants and original-source
guards open for arbitrary H2 profiles.
