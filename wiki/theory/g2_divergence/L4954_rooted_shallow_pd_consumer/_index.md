---
name: theory/g2_divergence/L4954_rooted_shallow_pd_consumer
title: "A finite pd test and a source-rooted H2 counting criterion"
desc: |
  L4954: The complete pd guard has a finite exact horizon. Uniformly bounded
  rooted third factorial moments imply L528, without a polynomial excursion premise.
tags: []
sources: []
id: L4954
statement: |
  For the positive shortcut 3x+1 map T, put d_s=v2(T^s(x)+1).
  Call x pd iff 3d_s-2s<=3d_0 for every s>=0. Let H(x) be the least
  h>=0 with (x+1)^3 27^h < 2^(3d_0)32^h. It is finite, and x is pd
  iff it passes the tests 0<=s<H(x). For integers b,V,H>=0 and N>=1 let
  F_(b,V)={x in [2^b,2^(b+1)):x is pd, v2(x+1)<=V} and
  P_(b,N,H)={T^h(n) in [2^b,2^(b+1)):1<=n<=N,0<=h<=H}, as sets.
  Let R_(N,V;B,H)(t) sum their difference counts over 0<=b<=B, and
  C3_(N,V;B,H)=sum_t (R_(N,V;B,H)(t))_3 for integer B>=0, where
  (u)_3=u(u-1)(u-2). If for every N>=1,V>=0
  there is finite A_(N,V) bounding C3_(N,V;B,H) for all B,H, then no
  divergent positive orbit has cofinally many pd times of depth at most
  some V (L528). Moreover uniform boundedness of the selected count
  R_(N,V;B,H)(0) for every N,V is equivalent to that exclusion.
  Necessity of the larger full third-moment condition is not asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:40:00Z
updated: 2026-10-27T09:49:46Z
---

# A finite pd test and a source-rooted H2 counting criterion

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4954_rooted_shallow_pd_consumer/_proof|_proof]]: L4954: complete author-recorded argument with its scope and controls.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. No independent
review is claimed. This claim does not prove P5 exclusion or L528.

**Scope.** The pd definition matches
[[theory/spine_potential/L527_g1_tower_kill/_index|L527's discounted-depth convention]],
and the exclusion is exactly the bounded-depth subsequence target of
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]].
Only their definitions are used; neither open claim is taken as a premise.

The [proof](_proof.md) gives the full argument. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/rooted_h2|research account locates the remaining arithmetic obligation]]
retains its finite witnesses and controls.

## Roadmap

The finite test, conditional consumer, and selected-count equivalence are
complete. The bound on the full rooted factorial moment is open. The P5
counting criteria do not supply it, and no strict-weakening classification is claimed.

**How to verify.** Read the proof. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/evidence/_index|exact evidence checks the stated finite witnesses]]
reconstructs its inputs without relying on cached success. Those checks do not
establish an infinite counting estimate.
