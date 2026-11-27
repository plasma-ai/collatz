---
name: theory/models_computation/source_elimination/L5282_guarded_twelve_ancestor_payment/_proof
title: "Proof: A source-quarter payment above twelve actual ancestors"
desc: "A fixed pair of length-28 words yields an infinite guarded class with all twelve actual ancestors above the original and an incoming source of rank R/4."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Proof: A source-quarter payment above twelve actual ancestors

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

The constant-fiber lemma applies to the following explicit pair:

    W = EOEEEOEOOOEEEEOEEEOOEOEEEEEO
    V = EOEOOEOEEEOOEEEOEOEEOOEEOOEE
    L=28, B=422849469, o_W=10, o_V=12, D_W=18, D_V=16.       (24)

It has guard U=8680203 mod2^28. Strengthening to mod2^29 fixes the
last endpoint's next parity bit and all complete P returns. The table
lists every actual ancestor along W as A_k=alpha_k U+beta_k:

| k | Prefix length | D_k | alpha_k | beta_k |
|---|---:|---:|---:|---:|
| 1 | 2 | 1 | 1/2 | 1/2 |
| 2 | 4 | 3 | 1/8 | 5/8 |
| 3 | 6 | 4 | 3/32 | 31/32 |
| 4 | 10 | 5 | 9/128 | 157/128 |
| 5 | 12 | 7 | 81/2048 | 2437/2048 |
| 6 | 15 | 9 | 81/8192 | 6533/8192 |
| 7 | 17 | 11 | 243/65536 | 52367/65536 |
| 8 | 20 | 12 | 729/262144 | 288173/262144 |
| 9 | 22 | 13 | 6561/2097152 | 3642133/2097152 |
| 10 | 24 | 15 | 6561/8388608 | 7836437/8388608 |
| 11 | 26 | 17 | 2187/16777216 | 8204551/16777216 |
| 12 | 28 | 18 | 19683/134217728 | 140949823/134217728 |

These follow by kappa normalization of the corresponding prefix shifts.
Their ternary valuations are [1,1,1,3,1,2,1,2,1,1,2,1]. For i>=23,
the constant's valuation is strictly smaller than i plus the prefix odd
count, so there is no unaccounted cancellation. The stronger binary
guard fixes the full odd runs and hence the twelve return positions.

For every odd i>=23, all beta_k are positive and

    A_k/R > min(alpha_k)(3/2)^i
           >=3^30/2^47>1,
    yet M_16(A_12)<=R/4.                                   (25)

This is a side-source payment before any canonical forward payment
among those twelve ancestors. Arbitrarily large i are included.

For any d>=1 this family can ALSO have R=2 mod3^(2d). With q=2^29,
m=3^(2d), choose w by

    w=8680203*3^(-i) mod q,
    w=2^(1-i) mod m.                                      (26)

The moduli are coprime. The first congruence gives w=1 mod8 for odd i;
the second gives 3 not dividing w. All positive solutions give canonical
originals. Thus (25) coexists with M_(d+1)(A_1)=R from the positive-ghost minimum theorem.
One ancestor and one bounded allowance do not decide the full supplier.

Literal CRT instances include i=23 and i=103, as well as i=25,31,101. The uniform statements use the affine-word decoder in
[[theory/models_computation/source_elimination/L5281_constant_fiber_rescheduling/_index|L5281]]
and the displayed parent table and congruences, not numerical extrapolation. The exact words, parent table and test inputs are retained.

## Controls and scope

All deductions concern literal positive integer trajectories of 3x+1.
The native 3x-1 cycles through 5 and 17 and the 5x+1 cycles through
13 and 17 remain in the evidence as controls. Lower bounds and scoped
families give no universal convergence conclusion for those maps.
For the word decoder, equal-constant algebra also holds with the
opposite sign, so it is native guard coverage that would need to
separate that control. For multiplier 5 the two long words have
different constants. The unresolved global coverage is explicit in
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/guarded_source_words|the complete argument]].
