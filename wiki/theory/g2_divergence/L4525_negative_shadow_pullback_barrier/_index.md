---
name: theory/g2_divergence/L4525_negative_shadow_pullback_barrier
title: "An all-length odd-step obstruction at repeated depth-two targets"
desc: "A rational negative shadow reduces every lower-height ancestor with no extra odd steps to 21 exact candidates, all excluded."
tags: []
sources: []
id: L4525
statement: |
  Let T be the positive shortcut Collatz map, d(n)=v2(n+1),
  J(n)=2^d(n)((n+1)/2^d(n))^9, and
  B(x)=x+T(x)+T^2(x)-T^4(x)-T^5(x). Let k>=0 and let
  n be a positive integer with literal parity prefix
  111110 (110)^(k+2) 11, where concatenation is intended.
  Put y=B(T^(6+3k)(n)). Every positive integer m with
  T^ell(m)=y and J(m)<J(n) uses more than 5+2k odd
  steps among its first ell steps. The conclusion holds for
  every ell>=0, without an intermediate-height or word-length bound.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:25:00Z
updated: 2026-12-09T08:08:24Z
---

# An all-length odd-step obstruction at repeated depth-two targets

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4525_negative_shadow_pullback_barrier/_proof|_proof]]: Integrality bounds the shadow denominator; a signed-orbit product bound makes all possible smaller-height shadows finite.

[[theory/g2_divergence/L4525_negative_shadow_pullback_barrier/evidence/_index|evidence/]]: A complete 21-candidate rational replay, integral profile-change families, a failed tenth delay and signed/quinary controls.

***

**Standing.** Author-recorded proof, tier 0. The analytic reduction and
the 21 finite rational orbits are given in the [proof](_proof.md) and
[[theory/g2_divergence/L4525_negative_shadow_pullback_barrier/evidence/_index|exact executable evidence]].
No independent review or whole-target proof is asserted.

The original prefix contains $5+2k$ odd steps before the transformed
endpoint is formed. Thus moving the B endpoint through arbitrarily
many consecutive depth-two returns cannot produce a smaller-$J$
ancestor within that odd-step allowance. A new ternary divisibility
condition, a change of profile, or a different operation is necessary
for this particular construction. The claim does not exclude those
repairs, ancestors using more odd steps, or other endpoints.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/weighted_source_order|weighted-source sketch]]
uses this obstruction to distinguish a genuine original-source gap from
an insufficient finite inverse search.

## How to verify

Read the proof and run:

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L4525_negative_shadow_pullback_barrier/evidence/main.py
~~~

The finite replay checks first entry into $5$ or a complete disjoint
signed cycle. It assumes no conjecture about all signed rational orbits.

## Roadmap

The stated negative-shadow pullback exclusion on all-depth-two runs is closed at author standing (tier 0; no independent review or Lean formalization). Constructing descent operations using profile changes, additional ternary divisibility, or extra odd steps in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/weighted_source_order|the weighted-source-order sketch]] remains open.
