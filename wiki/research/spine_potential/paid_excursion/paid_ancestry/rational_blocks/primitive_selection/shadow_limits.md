---
name: research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/primitive_selection/shadow_limits
title: "Native shadow limits and automatic crossings"
desc: "The coupled shadow requires its native congruence; unrestricted torus width, interval uniqueness and follower crossing do not provide emptiness."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Native shadow limits and automatic crossings

***

[[theory/spine_potential/paid_excursion/L11421_native_coupled_shadow/_index|L11421]]
gives the native sign-coupled arcs and their inverse with Z_0=r mod(p-q),
Z_0>r. Reflection changes this lattice in general. Omitting the guard
is not an equivalent reformulation of the three native exclusions.

[[theory/spine_potential/paid_excursion/L11422_unrestricted_torus_shadow_width/_index|L11422]]
shows that an integer multiplier G with G(p/q)!=0 cannot narrow the
unrestricted binary shadow below2/p on the torus. A real l1 bound alone
would fail at G=p-qz, whose shadow is integral. The theorem concerns all
words, so restrictions from an actual source remain outside its scope.

The [[../library/flatto_lagarias_pollington_1995_fractional_parts/theorem_1_2|partial-decoupling theorem]]
states uniqueness in each unit interval under a non-wrapped interval
hypothesis; it does not state emptiness. Its statement and Section2 proof
were examined locally on printed pages128,135,136,137. No source-card
standing is changed and no interval-exclusion result is a premise of
the two claims above. The local reconstruction uses pg_n mod q as in
the proof's cases; printed display(2.24) instead writes g_n and the
following summation repeats its index. These print discrepancies are
not used as mathematical input.

For9/8 the native symmetric arc has width2/9 and wraps at zero.
Centering an interval gives s=7/18,t=2/9, but the theorem's left
condition qt-1<=(p-q)s fails because7/9>7/18. Translating the
sequence by1/2 also introduces affine drift(1-rho)/2=-1/16, so it
does not remain a pure rational-power sequence. The generic coupled-arc
exclusion under p<q^2 is false at3/2 by L11421's positive control.
The Dubickas width1/p result remains contextual and is not re-derived
or consumed here.

For a binary follower u define

    A(u)=((p-q)/p^2)sum_(j>=0)u_j beta^j, 0<=A(u)<=1/p.

The shadow values are A(u) after0 and A(v)-1/p after1. At any01
followed later by0, the two followers are1v and v, and

    A(1v)-A(v)=((p-q)/p)(1/p-A(v))>0.

Every word that is not ultimately constant has such an occurrence.
This crossing is automatic and supplies no native arithmetic or
non-Sturmian conclusion. Even(01)^infinity has followers1/(p+q)
and q/(p(p+q)), and real spread2/(p+q)>1/p.

The paired Thue--Morse test certifies the crossing at positions0,1
with80-digit rational tail enclosures. Two32-row windows have a
33-row original union. The two retained certificates have K63 and127;
their selected C sizes are120 and116 bits and g=2^24 and1. Actual
originals and endpoints are paid. No improved asymptotic price follows.
The exact evidence also checks3744 non-annihilating multipliers,30
delayed fractional coefficients and six annihilator controls. These
finite checks test the exposed algebra, not the native exclusion.
