---
name: theory/models_computation/source_elimination/L5271_actual_minimum_transport/_proof
title: "Proof: exact inverse-minimum transport on an original orbit"
desc: "New-branch identities preserve a fixed original threshold and explain bounded-budget plateaus without claiming forced improvement."
tags: []
sources: []
created: 2026-10-27T03:40:00Z
updated: 2026-10-27T03:40:00Z
---

# Proof: exact inverse-minimum transport on an original orbit

***

This is an author-recorded proof. All integer operations and stated scopes are exact.

Throughout, T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n.
For positive odd n put rho(n)=kappa(n+1), where
kappa(a)=2^v3(a)*a/3^v3(a); for even n first take its odd part.
Canonical ranks are the positive even integers prime to3; their canonical
heads are R-1. The exact positive fiber convention is supplied by
[[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|L5150 supplies the positive integer fibers]].

[[theory/models_computation/source_elimination/L5268_complete_even_budget_minimum/_index|L5268 supplies F and its recurrence]]; [[theory/models_computation/source_elimination/L5270_adaptive_shadow_pruning/_index|L5270 supplies H and the safe tail identity]].

Fix canonical n=R-1, z_t=T^t(n), and let D_t count even letters in this actual prefix.

For fixed b>=0 put m_t(b)=F_(D_t+b)(z_t). Reversing the actual prefix
supplies n itself, so m_t(b)<=R. The next actual forward letter preserves
every candidate, giving only

    m_(t+1)(b)<=m_t(b).                                  (10)

For odd x, y=T(x), the Obar chain at y starts with x and B(y)=B(x).
Splitting off the additional initial Ebar choice gives, for d>=1,

    F_d(y)=min(F_d(x),F_(d-1)(3x+1)),                     (11)
    F_0(y)=F_0(x).

The second root is even and 1 mod3, hence for d>=2

    F_(d-1)(3x+1)=F_(d-2)(6x+2).                         (12)

At d=1 this extra term is infinity. In particular both F_0 and F_1 are
invariant through an odd forward edge. A new branch there first needs two
inverse doublings.

For even x=2y, the one-letter recurrence gives

    F_(d+1)(y)=min(F_d(x), y+1 if y odd,
                  F_(d+1)((x-1)/3) if y=2 mod3),          (13)

with absent terms infinity. Without the new base or last branch, equality
is required rather than contradictory. The last branch needs x=4 mod6.

The original n=3 supplies an all-allowance plateau: meetings 3,5,8,4 have
minimum 4 at every allowance large enough to reverse their prefixes. The
only smaller odd head is 1, whose orbit {1,2} contains none of those four
meetings. The forward rank already pays at even meeting 8, since its odd
part is 1; at the later meeting 2 the incoming minimum becomes 2. Incoming
improvement before ordinary forward payment cannot be imposed. The retained complete test
at 123 gives a larger instance of the same early-meeting limitation.

There are arbitrarily long actual odd prefixes whose minima stabilize at a
bounded allowance. For n=2^N-1 and 0<=t<=N,
z_t+1=3^t2^(N-t), D_t=0. For d>=1 and t>H(d), the safe tail identity gives

    F_d(z_t)=F_d(z_(H(d))).                              (14)

The stabilized value may already pay; (14) does not claim otherwise. It
shows exactly why more odd meetings need not give any NEW improvement.
These are finite positive originals, not limiting adic paths.

## Native controls

Native 5x+1 gives an exact persistent-minimum control. Its inverse odd map
(2z-1)/5 strictly decreases legal positive inputs, so bounded-doubling
finiteness and append-persistence still hold. The orbit from 5 enters

    13 -> 33 -> 83 -> 208 -> 104 -> 52 -> 26 -> 13.

The only smaller odd heads, 1 and 3, lie on the disjoint cycle
1 -> 3 -> 8 -> 4 -> 2 -> 1. Its native raw odd-head minimum is therefore
6 at every actual meeting from 5, for every allowance sufficient to
reverse the prefix. It never improves.

For native 3x-1, 5 lies on 5 -> 7 -> 10 -> 5, while lower odd heads 1
and 3 reach the fixed point 1. Again the native minimum is 6. Its inverse
odd map has the fixed point 1; ignore that repetition when asserting raw
word finiteness. No 3x+1 quotient rank is transplanted. Both additional
cycles through 17 were also replayed.

Thus finite minima, positive inputs, and persistence cannot by themselves
force improvement. The coefficient-specific adaptive pruning survives:
it is a finite comparison, not a cycle exclusion. The missing global
theorem must use a further property of 3x+1, not these common facts.
