---
name: theory/g2_divergence/L4852_two_center_excursion_descent
title: Original-source descent through zero and odd-run centers
desc: |
  A positive affine companion joins P5 blocks to arbitrary common even and
  odd runs, with an explicit smaller original source on its token language.
tags: []
sources: []
id: L4852
statement: |
  Let T be the positive shortcut Collatz map. Put
  E=110000010, E'=100011101, R=001111110110, R'=111101000010,
  F=1110000101, F'=0100111110, U=110000110111011110 and
  U'=010111110100110100. Suppose the entire literal parity tape of an
  ordinary positive integer n is a concatenation of tokens 110, 1110,
  E0^gR and F1^rU, with each g,r a nonnegative integer. Replace these
  tokens by 110, 0111, E'0^gR' and F'1^rU', respectively. According as
  the first token is of these four types, discard the first c=3,4,9,10
  output bits and set m=(17n-75)/32, (51n-133)/64,
  (459n+2431)/2048, (1377n+7753)/4096, respectively. Then m is an
  ordinary integer with 0<m<n and its complete parity tape is the
  remaining output tape. The orbit of m is divergent if and only if the
  orbit of n is divergent, and is H2 if and only if the orbit of n is H2.
  Here H2 means cofinally many present-dominated times of one bounded
  depth v2(T^t(n)+1). Thus a least positive divergent H2 source cannot
  have its entire tape in this token language.
status: proved
tier: 0
depends_on: ["L4553"]
created: 2026-10-27T07:29:46Z
updated: 2026-10-27T07:29:46Z
---

# Original-source descent through zero and odd-run centers

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4852_two_center_excursion_descent/_proof|_proof]]: Eight affine identities, ordinary endpoint guards and four paid initial
sources prove the conditional two-center descent.

[[theory/g2_divergence/L4852_two_center_excursion_descent/evidence/_index|evidence/]]: Reconstruct eight affine transitions, four original-source formulas,
64 positive finite pairs and signed/quinary failures.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives the
integer guards, complete source payment and finite positive affine graph.
No independent examination or Lean verification is claimed.

**Dependency role.**
[[theory/g2_divergence/L4553_finite_affine_h2_transport/_index|L4553 transfers H2 through the finite positive affine companion]].
Divergence also follows directly from the finite positive slope bounds.

**Scope.** This extends the P5 construction of L4294 by allowing arbitrarily
long even and odd runs at explicitly connected states. The input is one
ordinary integer throughout. The token-language hypothesis is not supplied
by H2 or by a census of finite histories. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap|variable-gap argument keeps the remaining original-source coverage gap explicit]].

## How to verify

From the repository root, run:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L4852_two_center_excursion_descent/evidence/main.py
```

The finite checker verifies the eight graph identities, all four acquisition
formulas, 64 ordinary finite pairs and signed/quinary controls. The proof
carries the conditional infinite conclusion.

## Roadmap

The stated conditional construction is proved at author standing. Coverage of
an arbitrary least divergent H2 source remains open on the linked research
page; it is not part of this claim.
