---
name: theory/models_computation/tao_power_rate/L1159_stationary_collision_growth
title: 'L1159: the stationary offset law has growing collision energy'
desc: The stationary Syracuse law is absolutely continuous but has no square-integrable density; its fine-level collision increments have positive lower limit.
tags: []
sources: []
id: L1159
statement: Let mu be the law on Z_3 of X=sum_{j>=1}3^(j-1)2^(-A_j), with iid P(a_j=a)=2^(-a), A_j=sum_{i<=j}a_i. With Haar probability lambda, mu=f lambda for some f in L1 but no density in L2. For independent copies put T_n=3^n P(X=Xprime mod 3^n), T_0=1. Then T_n-T_(n-1)=3^n P(a_1!=aprime_1, X=Xprime mod 3^n), liminf_n(T_n-T_(n-1))>0, and T_n>=c n-C for some c>0 and finite C.
status: proved
tier: 0
depends_on: []
created: '2026-10-24T15:42:17Z'
updated: 2026-10-24T15:50:50Z
---

# L1159: the stationary offset law has growing collision energy

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L1159_stationary_collision_growth/_proof|_proof]]: Self-similarity forces overlap of branch supports, preventing an L2 density and giving positive collision increments.

***

## Statement and scope

Use the iid geometric increments and reversed offsets in
[[theory/models_computation/tao_power_rate/notation|the offset-size notation]]. The series
`X=sum_(j>=1) 3^(j-1)2^(-A_j)` converges in the 3-adic integers.
Let `mu` be its law and let `lambda` be additive Haar probability.
Then `mu=f lambda` with `f in L1(lambda)`, but no density of `mu`
belongs to `L2(lambda)`.

For two independent complete increment sequences set

    T_n=3^n P(X=Xprime mod 3^n),       T_0=1.

The exact collision identity and its qualitative lower bound are

    T_n-T_(n-1)
      =3^n P(a_1!=aprime_1, X=Xprime mod 3^n),
    liminf_(n -> infinity) (T_n-T_(n-1))>0.

Consequently `T_n>=c n-C` for some `c>0`. No numerical value of `c`,
limiting increment, or upper linear growth bound is asserted.

## Standing and verification

**Proved, author-recorded (tier 0).** Read the
[[theory/models_computation/tao_power_rate/L1159_stationary_collision_growth/_proof|branch-density and martingale proof]].
The absolute-continuity input is the published fine-scale mixing statement
of [[../library/tao_2019_almost_all_orbits/proposition_1_14|Tao's Proposition 1.14]].
Its library record has status claims checked, proof not verified; that
source limitation is inherited here. The passage from that statement to
absolute continuity, and the collision-growth argument, are given in full.
The no-L2 assertion itself does not use Tao's theorem. No numerical
collision scan is a premise and no separate computation is needed.

This excludes decay of the full law's L2 fine-level energy. It does not
exclude exponential L1 oscillation, exponential decay of the largest
primitive Fourier coefficient, or the split-head argument of L1150.
The sign control negates `X` and leaves all conclusions unchanged.
These are distribution statements, not constraints on one positive orbit.

## Roadmap

The stated proof has no remaining author-level obligation. Independent
review is not retained. The
[[research/models_computation/tao_power_rate/_index|power-density sketch]] keeps the Fourier and positive
kernel routes open despite this L2 obstruction.
