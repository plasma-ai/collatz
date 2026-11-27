---
name: theory/models_computation/source_elimination/L5268_complete_even_budget_minimum/_proof
title: "Proof: complete inverse minimum with an even budget"
desc: "Finite positive inverse minima, canonical attainment, the full recurrence and its exact one-doubling specialization."
tags: []
sources: []
created: 2026-10-27T03:40:00Z
updated: 2026-10-27T03:40:00Z
---

# Proof: complete inverse minimum with an even budget

***

This is an author-recorded proof. All integer operations and stated scopes are exact.

Throughout, T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n.
For positive odd n put rho(n)=kappa(n+1), where
kappa(a)=2^v3(a)*a/3^v3(a); for even n first take its odd part.
Canonical ranks are the positive even integers prime to3; their canonical
heads are R-1. The exact positive fiber convention is supplied by
[[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|L5150 supplies the positive integer fibers]].

Define F_d(z) as the minimum h+1 over positive odd heads reached from z
by legal inverse words with at most d inverse doublings; an empty minimum
is infinity. Every letter is a literal positive integer inverse.

Use Ebar(z)=2z and Obar(z)=(2z-1)/3, the latter legal when z=2 mod3.
Every legal Obar strictly decreases a positive integer and produces an
odd positive integer. In shifted coordinates a=z+1 the operations are

    Ebar: a->2a-1,       Obar: a->2a/3.

An inverse word with e Ebar and k Obar, ending at positive h, satisfies

    h+1 <= 2^e(2/3)^k(z+1),
    2*3^k <= 2^(d+k)(z+1) when e<=d.

This bounds k for each fixed z,d. Intermediate values are at most 2^d z.
Alternatively the pair (remaining doubling allowance, positive integer)
decreases lexicographically along the recursion. The fixed-even-count filtration also appears in
[[../library/wirsching_1996_predecessor_sets_combinatorial_structure/_index|Wirsching's predecessor-set framework]],
Section 2, display (2.7), as context. The elementary proof here consumes
no theorem or noncyclic-injectivity assumption from that source.

Let v=v3(z+1), q_j=2^j(z+1)/3^j-1 for 0<=j<=v. These are exactly the
initial legal Obar chain. Define B(z)=min{q_j+1: q_j odd}. If z is odd
or v>0 then B(z)=q_v+1; if z is even and v=0, B(z)=infinity. Splitting
at the first Ebar proves the complete recurrence

    F_0(z)=B(z),
    F_d(z)=min(B(z), min_(0<=j<=v)F_(d-1)(2q_j)), d>=1.       (1)

A minimizing head h must be canonical: if 3|h+1, appending its entire
Obar chain strictly lowers h+1 without an additional Ebar. Thus a finite
F_d equals rho(h) for a realizing canonical h. Those appended Obar letters
still count toward the actual merger clock and correction cost. This is
not a reason to drop valuation layers at fixed clocks in L5265.

If j<v, Ebar(q_j) is even and 1 mod3, so another Ebar is required before
an odd terminal head. At allowance one only j=v contributes. With q=q_v
and s=v3(2q+1), this gives the full formula

    F_1(z)=min(B(z), C(q)),
    C(q)=2^s(2q+1)/3^s if s>=1, and infinity otherwise.        (2)

For canonical odd q>1 this improves q+1 exactly when s>=2, equivalently
q=4 mod9: at s=1, C(q)-(q+1)=(q-1)/3>0; at s>=2,
C(q)<=4(2q+1)/9<q+1. For q=1 there is equality. The complement is exact,
but no theorem forces an actual canonical state to enter the paying class.

At L5266's meeting z=2406917045, q=(2z-1)/3 and s=3; formula (2) gives
F_1=950880808, paying original rank 1317690364. At the other retained
meeting z=109766, F_7=12032, realized by canonical head 12031.
