---
name: theory/models_computation/L11885_two_minority_native_floor/_proof
desc: "Two minority digits already force a positive native increment sum of at least eight to the depth."
tags: []
sources: []
created: 2026-10-29T22:46:01Z
updated: 2026-10-29T22:46:01Z
---

# theory/models_computation/L11885_two_minority_native_floor/_proof

***

**Proposition T2.** For every positive integer binary native window of N=m+n
digits with m>=1,n>m, if at most two digits are ones or at most two are zeros,

    g_n-g_0 >= 8^m.                                           (T2)

In particular B_(m,n)(g_0)<1 at every such source and scale. This gives an effective exclusion without an exceptional set.

The initial increments f_0,...,f_(n-1) are strictly increasing. Indeed
8(f_(j+1)-f_j)=f_j+delta_j>=0, since f_j is a positive integer and delta>=-1.
Equality forces f_j=1,e_j=1,e_(j+1)=0 and states 7,8,9. Nine admits no next
binary digit. Equality is impossible for j<=N-3, which covers j<=n-2.

Let v be the minority indicator, either e or 1-e, and let
H_(i,j)=v_(i+j), 0<=i<=m,0<=j<n. Its row differences are Q or -Q.
We construct a height-one c in ker Q with nonzero pairing against every
strictly increasing positive vector.

For two atoms at a<b, d=b-a, extend c_j=0 outside [0,n). The equations
Hc=t 1 become

    c_j+c_(j+d)=t,  a-m<=j<=a.                              (PATH)

Their graph is a disjoint union of paths, one for each residue class modulo
d, with outside vertices fixed at zero. An unused interior vertex is isolated.
If a component has no outside vertex, assign alternating +1,-1,+1,... along
it and zero elsewhere. Then Hc=0. Its pairing with an increasing positive
vector is nonzero: for even length group consecutive negative differences;
for odd length retain the first positive term and group positive differences.

If no component is free, H has zero kernel. As n>m and H has m+1 rows,
n=m+1 and H is square invertible. Solve Hc=1. Propagating c_next=1-c from
the outside zeros gives coefficients 0 or 1; consistency follows from
invertibility. This nonzero nonnegative vector has positive pairing.
For one atom either an unused coordinate gives a unit vector in ker H, or
injectivity makes H a permutation matrix and Hc=1 works. With no atoms any
unit coordinate works. Thus the construction covers at most two minorities.

Apply this c to the actual f. Native divisibility and the nonzero pairing give

    8^m <= |<c,f>| <= sum_(j<n) f_j = g_n-g_0.

Since g_n-g_0 <= (r^n-1)(g_0+1), adding the 2n term in B's denominator
makes B<1 strictly. The same original source supplied all states and guards.
Binarity is essential in the strict increment argument; this is not an
arbitrary-alphabet theorem. Real affine roots and changing CRT lifts do not
supply the positive integer increments used here.

The symbolic graph certificate was checked on all 19,180 two-atom graphs with
m=1,...,20 and n in {m+1,2m+1}: 18,459 alternating and 721 nonnegative
certificates, each at both complementary native sources. A separate replay
checks all 96 specified original cylinders and their maximal constant tails,
without re-lifting any prefix. The proof, not this finite scope, proves T2.

## Scope of extension

For three atoms, word0101100 at m=3,n=4 has primitive kernel (1,2,1,1), so height one is impossible. Word1101000 has primitive kernel (1,1,0,-1), whose suffix sums have both signs. Their least positive sources are 485496 and 1927743. These counterexamples refute the corresponding certificate extensions; they do not refute a three-minority source-floor theorem.
