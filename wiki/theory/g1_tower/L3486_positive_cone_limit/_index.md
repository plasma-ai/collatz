---
name: theory/g1_tower/L3486_positive_cone_limit
title: The positive-cone bound converges to rational height
desc: |
  The exact same-sign lattice minimum tends to positive-rational height, or to infinity outside the positive rationals.
tags: []
sources: []
id: L3486
statement: |
  For alpha in Z_2 let mu_nu=min{a+b:a,b>=0 integers, (a,b)!=(0,0),
  a alpha+b=0 mod 2^nu}, and B_nu=2^nu/mu_nu, nu>=1.
  Then B_nu is nondecreasing. If alpha=p/q>0 is reduced with q odd and
  H=max(p,q), then B_nu<=H; if 2^nu>=pq, mu_nu<2^nu/H+H.
  If B_nu<=B0<2^(nu/2-1), there are a,b>=1 with
  min(a,b)<=B0, max(a,b)<2B0^2, and a alpha=b mod 2^nu.
  Consequently lim B_nu=max(p,q) at such a positive rational and infinity
  otherwise. The supremum of all-degree weighted same-sign certificate
  bounds is that same limit; this does not bound signed root-free auxiliaries.
status: proved
tier: 0
depends_on:
  - L3483
  - L3485
created: 2026-10-26T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# The positive-cone bound converges to rational height

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3486_positive_cone_limit/_proof|_proof]]: Complete author-recorded argument with its hypotheses and scope.

***

The [[theory/g1_tower/L3486_positive_cone_limit/_proof|proof establishes the stated clauses]] at author-recorded tier 0. No independent review or Lean proof is claimed.

This is a theorem about a fixed 2-adic integer. It neither excludes an H1 realizer nor forces every certificate method to exclude positive rational values. The vector (3,-4) at alpha=4/3 is an explicit counterexample to that broader method claim.

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/signed_values/_index|signed-value research argument locates this result in the whole-target sketch]]. The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/signed_values/evidence/_index|re-runnable exact evidence checks the declared finite domains and controls]]. Finite computations do not replace the general proof or establish a cofinal H1 gain.

**Verification record.** The statement and proof are author-recorded. The linked checker reconstructs the finite examples with integer and rational arithmetic; it confers no independent verification tier.

## Roadmap

The stated positive-cone limit characterization for fixed 2-adic integers is closed at author standing (tier 0; no independent review or Lean formalization). Obtaining a cofinal H1 gain on actual orbits in [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/signed_values/_index|the signed-values sketch]] remains open.
