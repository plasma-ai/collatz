---
name: theory/g2_divergence/L4281_continuous_positive_integer_commutant
title: L4281 — positive-integer rigidity of continuous commuting maps
desc: |
  A continuous map on the 2-adic integers that commutes with shortcut
  Collatz and sends its positive basin of 1 to positive integers is a
  forward iterate. Compactness reduces the claim to finite-block rigidity.
tags: []
sources: []
id: L4281
statement: |
  Let T:Z_2 -> Z_2 be T(x)=x/2 for even x and (3x+1)/2 for odd x,
  and let B={n in Z_{>0}: T^m(n)=1 for some m>=0}.
  If H:Z_2 -> Z_2 is continuous in the 2-adic topology, H o T=T o H,
  and H(B) is contained in Z_{>0}, then H=T^j on all Z_2 for some
  integer j>=0. Conversely every T^j has these properties.
  No assertion that B=Z_{>0} is assumed. [map: shortcut T]
status: proved
tier: 0
depends_on: [L4280]
created: 2026-10-26T08:49:52Z
updated: 2026-10-26T08:49:52Z
---

# L4281 — positive-integer rigidity of continuous commuting maps

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4281_continuous_positive_integer_commutant/_proof|_proof]]: Compactness makes the zeroth output bit depend on a uniform finite
prefix; shift commutation propagates the same rule to every position.

***

**Standing.** Author-recorded corollary, tier 0, by Plasma AI. The
[proof](_proof.md) reduces a continuous shift-commuting map to one finite
sliding-block rule and then applies
[[theory/g2_divergence/L4280_finite_block_positive_integer_rigidity/_index|L4280's basin-preserving rigidity theorem]],
also at author standing. Neither result has independent verification or a
Lean warrant.

The domain of H is all of \(\mathbb Z_2\). Its preservation hypothesis is
required at every positive integer known by its own orbit to reach 1.
Continuity on one specified orbit, or positivity only along that orbit,
does not supply these hypotheses.

## Consequence for descent

If \(S\) is a nonempty forward-invariant subset of the positive integers,
then \(T^j(\min S)\in S\) and therefore \(T^j(\min S)\ge\min S\).
Consequently a map satisfying the stated hypotheses cannot strictly lower
that least element. The obstruction includes all continuous commuting maps
with the preservation property, whether or not a finite window was supplied
as part of their definition.

This does not settle
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528's divergent bounded-depth horn]]
or classify an operation required to preserve only the orbit under attack.
The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/run_end_reconstruction/_index|run-end reconstruction route]]
also retains its distinct rational-origin obligation.

## How to verify

Read the compactness argument in the proof, including the total domain and
the uniform choice of prefix length, and L4280's arithmetic proof. No finite
test is offered for the compactness inference. The exact arithmetic controls
belong to L4280 and do not certify either theorem's unbounded quantifiers.

## Roadmap

The stated corollary is complete at author standing. Independent adversarial
verification remains unprovided. An orbit-specific construction still needs
its own positive-integer, divergence, horn-preservation and strict-descent
arguments.
