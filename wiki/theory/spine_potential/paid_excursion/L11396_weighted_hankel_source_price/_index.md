---
name: theory/spine_potential/paid_excursion/L11396_weighted_hankel_source_price
title: "L11396: Weighted Hankel source price"
desc: "A delayed integer right inverse pays a linear weighted cost at the unchanged positive original."
tags: []
sources: []
id: L11396
statement: |
  Let p>q>1 be coprime integers, beta=q/p and rho=p/q. Suppose
  qZ_(s+1)=pZ_s+(p-q)e_s holds in positive integers from Z_0,
  with e_s in {0,1}, through an admitted finite horizon N.
  For integers K>=h>=1 let A=(e_(i+j+1))_(i<h,j<K), and suppose
  B is an integer K by h matrix, C>0 is an integer, and AB=C I_h.
  Put V=sum_(j<K) beta^(K-1-j) sum_(i<h)|B_ji|,
  Lambda=max(C,V), and tau=min{a>=1:beta^a V<C}.
  If tau+K+h<=N, then
  Lambda > q^h beta^K/[2rho(Z_0+1)].
status: proved
tier: 0
depends_on: [L11390]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T10:45:49Z
---

# L11396: Weighted Hankel source price

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L11396_weighted_hankel_source_price/_proof|_proof]]: A delayed integer right inverse pays a linear weighted cost at the unchanged positive original.

***

This is a tier 0 author argument. The [proof](_proof.md) constructs the
actual target after paying delay and retains every selected endpoint.
**Dependency role.** [[theory/spine_potential/paid_excursion/L11390_dominant_window_certificate/_index|L11390 supplies the integer window identity and positive dominance]].

The [[theory/spine_potential/paid_excursion/L11399_native_weighted_hankel_lifting/_index|open weighted upper estimate]] would contradict this lower price on one
unchanged source. Normalization alone does not supply that upper estimate.

## Verification

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/evidence/_index|exact local evidence]] replays 244 weighted certificates, their original sources,
full literal native words and terminal states. Another 244 certificates
check the polynomial/window identity and the unweighted linear corollary.
These finite checks confer no asymptotic rate or independent tier.

## Roadmap

The conditional consumer is proved at author standing. Constructing
subcritical weighted prices remains the mathematical gap.
