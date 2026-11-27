---
name: theory/models_computation/source_elimination/L5278_noncanonical_branch_and_complement/_proof
title: "Proof: Noncanonical siblings and their complete valuation complement"
desc: "A noncanonical sibling is essential at rank 11548; a guarded affine family pays, while a short macro leaves nine exact valuation strata."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Proof: Noncanonical siblings and their complete valuation complement

Verification record: author-recorded. Exact finite witnesses are
recomputed by the shared guarded-word evidence. No independent review
or formal verification is claimed.

For the shortcut map T(n)=n/2 on even n and T(n)=(3n+1)/2 on odd
n, put kappa(a)=2^v3(a)*a/3^v3(a). Let S be the positive even integers
not divisible by 3. Write R=2^i*w in S, with gcd(w,6)=1. Its canonical
odd head R-1 reaches the first even endpoint Psi(R)=3^i*w-1 by i odd
steps. The unique parent P is the first positive-time return on endpoints
congruent to 2 modulo 6. Its formulas and literal even costs are

    P(R)=(3^i*w+1)/2, c=1, if 3^i*w=3 mod4;
    P(R)=(3^(i-1)*w+1)/2, c=2, if i>=2 and 3^i*w=1 mod4;
    P(R)=kappa((R+2)/4), c=2, if i=1 and w=3 mod4.

The complete inverse children at X=2^i*w are

    B_s(X)=kappa(2X-1), cost1, if X=2 mod3,
      where s=v3(2X-1);
    S_0(X)=kappa(4X-2), cost2;
    S_j(X)=4(3/2)^j X-2, cost2, 1<=j<i.

Thus S_0(X)=4X-2 for X=1 mod3, and S_0(X)=2B_s(X) otherwise.
The complete finite minimum is

    M_d(X)=min(X,min_(Q,c in Child(X),c<=d) M_(d-c)(Q)).

It is the least canonical rank of a literal incoming odd head at Psi(X)
using at most d inverse doublings and any number of legal inverse odd
steps. The referenced parent and minimum theorems supply these interfaces;
the new deductions follow below. All budgets d are nonnegative integers.

## A complete finite counterexample

At X=11548 the
only children are S_0(X)=46190 and S_1(X)=69286. Complete recursion gives

    M_7(11548)=11392, M_5(46190)=46190.

The only paying root branch at allowance 7 is the noncanonical sibling:

    11548 -> 69286 -> 277142 -> 72992 -> 97322 -> 11392
              S1       S0       B5       B1        B7,

with costs 2,2,1,1,1. A smaller immediate child does not dominate the whole
subtree of a larger one.

The uniform scheme S1,S0,B5,B1,B7 gives

    F(X)=(524288X-301952)/531441<X                         (8)

under X>0, 4|X, v3(4096X-2359)=12. Write N=4096X-2359. The identities
256(16X-7)=N+567 and 4(1024X-529)=N+243 force the B valuations 5,1,7.
The guard forces X=1 mod3; all literal intermediate states are positive.
The progression X=11548+12754584t gives F(X)=11392+12582912t and
preserves v2(X)=2. Uniqueness of the paying root branch is asserted only
at the base.

Retain the whole first valuation complement. For EVERY canonical X with
4|X,

    X --S1--> 6X-2 --S0--> 24X-10 --B_(r+1)--> H,
    r=v3(16X-7), w=(16X-7)/3^r, H=2^(r+1)w.              (9)

Cost is 5. For X>=4,

    H<X iff r>=9.                                        (10)

For r>=9 the slope 32(2/3)^r is below 1. For 0<=r<=8,

    H-X=[(2^(r+5)-3^r)X-7*2^(r+1)]/3^r>0,

already at X=4 since (3/2)^r<28.5. This supplies a paying guard and its
entire nine-case valuation complement.

## Scope of residual-unit descent

For r>=3
the unit w is below X, but the supplied co-orbit rank is 2^(r+1)w, not w.
The unit can be odd and is then not even a rank in S. No literal operation
has removed this binary factor. Indeed

    3^(r+1)w=48X-21=3 mod4,

so H is precisely in the B-parent class where the local half-rank lemma does not apply.
Following parents just retraces H,24X-10,6X-2,X. The apparent quotient
decrease erased original-rank debt. The longer side-descendant path (8)
repairs part of the r=4 stratum but does not cover all residual units for
r=0,...,8. A rank-preserving decoder or a whole-branch payment of this
binary factor remains missing.

## Controls and scope

All deductions concern literal positive integer trajectories of 3x+1.
The native 3x-1 cycles through 5 and 17 and the 5x+1 cycles through
13 and 17 remain in the evidence as controls. Lower bounds and scoped
families give no universal convergence conclusion for those maps.
For the word decoder, equal-constant algebra also holds with the
opposite sign, so it is native guard coverage that would need to
separate that control. For multiplier 5, the
[[theory/models_computation/source_elimination/L5282_guarded_twelve_ancestor_payment/_index|two long words]]
have different constants. The unresolved global coverage is explicit in
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/guarded_source_words|the complete argument]].
