---
name: theory/models_computation/source_elimination/L5277_whole_subtree_twin_failure/_proof
title: "Proof: A larger twin can contain the only smaller source"
desc: "The source 304 has no smaller inverse descendant at any budget, while its larger twin at parent 770 supplies rank 160."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Proof: A larger twin can contain the only smaller source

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

The exact example is

    304 --c1--> 770 <--c2-- 608 <--c1-- 160.

Since 2*608-1=1215=3^5*5, M_1(608)=160 while M_2(304)=304. At
common allowance 3 from 770 the larger twin pays. Stronger: the executable certificate regenerates and checks terminating traces for
all 101 canonical ranks below 304, none through 304 (longest 24 edges). Unique parenthood and canonical attainment
therefore prove M_d(304)=304 for EVERY finite d. No extra additive
allowance on the smaller branch repairs this domination.

Retaining the larger branch repairs a uniform family:

    R=304+46656t, A=770+118098t, Q=160+24576t, t>=0,
    P(R)=P(2R)=A, P(Q)=2R, Q<R.                            (7)

Here v2(R)=4, v3(4R-1)=5 and Q=kappa(4R-1). Original even cost is 1,
incoming cost 3, so eta=2 suffices at the first actual ancestor. For
h=v2(A) the words are O^4 E O^h and O^5 E O^5 EE O^(h-1). Only the
BASE 304 has the proved unrestricted-subtree equality; do not extend that
equality to the family from finite samples.

More generally a B-child R=1 mod3 has a twin whose B-child is
2^s(4R-1)/3^s, s=v3(4R-1). For R>2 this is below R iff s>=4:
the slope 4(2/3)^s is below 1 for s>=4, while for s<=3 the difference
is positive already at the smallest possible R>=4. The residual s=1,2,3
must remain in the construction.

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
