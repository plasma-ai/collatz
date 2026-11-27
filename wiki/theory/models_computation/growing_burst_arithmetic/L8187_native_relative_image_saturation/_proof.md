---
name: theory/models_computation/growing_burst_arithmetic/L8187_native_relative_image_saturation/_proof
title: "L8187: Native relative images and their lift price \u2014 argument"
desc: "Exact argument and limitations at author standing."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T02:57:58Z
---

# L8187: Native relative images and their lift price — argument

***

Use the finite native convention of L8182 throughout. In particular V is
an odd positive integer from one original, D=D_n is the full earlier
odd denominator, I=D Phi(K) is the entire integer image, and beta is the
uniform native certificate. No primitive row is freely added to I.

## Relative quotient and exact fibers

The transformation (a,c)->(aV+c,a) is an integer unimodular map. The HNF
of its rank-two image therefore has rows (d,r),(0,h) with d,h>0 and
0<=r<h. Every row of evaluation j d has the form

    a=j r+k h, c=j d-aV, k in Z.                         (1)

Thus d is the gcd of all evaluations, the source-zero image is generated
by h(1,-V), and det I=d h. An integral HNF transformation gives polynomial
lifts p_e,p_z of these two rows. If Z=ker Phi on K, then

    K intersect ker(evaluation at V)=Z+Z p_z,
    {p in K: D Phi(p)(V)=d}=p_e+Z p_z+Z.                 (2)

For a proof, subtract the appropriate integer multiple of p_z to kill
the image of a source-zero polynomial. The remainder is in Z. Subtract
p_e first to obtain the second identity. This proves the integer equalities,
not just their rational spans.

The native certificate gives I subset C_beta(V), so v2(d)>=beta.
Odd saturation removes exactly the odd part of the index. It equals
C_beta(V) if and only if v2(h)+v2(d)-beta=0. Equivalently the full image
has rank two modulo 2 in coordinates (a,(aV+c)/2^beta). This criterion
also applies to arbitrary conductors; it is not an automatic consequence
of a good rational minor.

## Balanced odd-minor specialization

Suppose the paired prefix consists of complete (3,1),(2,1) or
(2,1),(3,1) bursts, indexed by epsilon_j=0 or 1. Let

    P=243, Q=128, lambda=Q/P, T=2m,
    z_j=(x_(2j)+1)/4, v_j=34+9 epsilon_j.

The integral final z_T is an explicit hypothesis; all earlier z_j are
integral from their native k=2 or 3. The paired affine identity gives

    Q z_(j+1)=P z_j+v_j,       z_j=v_j mod2 for j<T.       (3)

After common nonzero row scales, the native kernel constraints are

    sum_i p_i v_(n+s-i)=0,       1<=s<=t.                (4)

Here n=T-t-1 and D=P^(n+1). Put b=7T+2-k_0 for the moment. Directly from
all native endpoint valuations,

    a=D sum_i p_i lambda^i,
    (aV+c)/2^b=P^(-t) sum_i p_i z_(T-i).                 (5)

The last expression has only odd denominators, and for p in K it is an
integer because aV+c is integral and the expression is 2-adically integral.
The first form in (5) is p_0 modulo 2. Delete column 0 from (4) and the
last form; select columns i=n-j, 0<=j<m. They all satisfy 1<=i<=n.
By (3), the resulting t+1 rows reduce modulo 2 to the first t+1 rows of

    H=(v_(1+i+j))_(i,j<m).

Since det H is odd, they have full row rank. With the first form in (5),
the augmented system has rank t+2. An odd minor therefore solves arbitrary
source-relative integer coordinates with odd-denominator polynomial
coefficients. Clearing that odd denominator gives a polynomial in K
whose image is an odd multiple of the desired row of C_b(V). The reverse
inclusion follows from (5), proving odd-saturation(I)=C_b(V).

All k_(2j) in the aspect are at least two. The rank calculation ensures
some v_(T-i) is odd with i>=1, and its native k_(2(T-i)) is then two.
Using a_(2j)=7j+k_(2j)-k_0 shows beta=b. Hence v2(d)=beta and h is odd,
which proves the stated specialization at every aspect.

## Price of every integral lift

Set q_T'=q_(2T), and write

    e-(V+q_T')a
      =D sum_i p_i lambda^i(q_(2(T-i))-q_T').

Taking absolute values proves the asserted bound with
R=max_i|lambda^i(q_(2(T-i))-q_T')|. Rank two implies R>0, since R=0
would make the two affine forms proportional. For a lift of the nonzero
source-zero generator this gives

    ||p_z||_1 >= (V+q_(2T))h/(D R).                     (6)

In the positive balanced class the finite increment formula
u_j=c lambda^j v_j, c=4/(P*2^k_0), implies

    R <= 43c lambda^T/(1-lambda).

Thus (6) retains the scale V h P^t/Q^T. It is a lower bound, not the
source-conditioned upper bound needed to construct a useful escaping lift.

## Native limits on quotient selection

The odd hypothesis cannot be weakened to a merely nonzero minor. The
native paired word 0001, original 2056813735, has determinant 306. At
m=2,t=1 its relative index det I/2^beta is 74358, with 2-adic valuation 1.
The retained evidence reconstructs the entire image to check this scope.

The native example of L8186 also refutes choosing the least positive
evaluation as a positive-gain supplier. For t=0,...,10 its full relative
HNF has h=243,r=0, with d=2^167 for t=0 and d=9*2^167 otherwise; hV>2d.
Every row of evaluation d has a=k h and c=d-aV. In full original
coordinates x_0=2^k_0 V-1 the coefficients are

    (a,2^k_0 d-a x_0).

If a is nonzero their l1 height is at least
2^k_0(hV-d)>2^k_0 d. Their full gcd has odd part dividing the odd part
of d. Even using the exact valuation of their nonzero evaluation, their
primitive gain is therefore strictly negative. If a=0 the primitive row
is constant and its gain is zero. This proves the upper bound for ALL
lifts of this entire fiber. At t=11 the residue r=3402 is nonzero;
with delta=min(r,h-r), delta V>2d gives the uniform upper bound
log2(d/(delta V-d)), approximately -10.91682.

This corollary is a finite native obstruction to the selection rule, not
a refutation of the hypothetical divergent-source estimate. Arbitrary
multiples of d can and do produce better primitive rows. Reducing the
full original image lattice and lifting its unimodular combinations
integrally is an available operation; its sourcewise relative-minimum
bound is not proved here.

## Evidence and verification limits

The complete small-word image domains and arbitrary-conductor controls
are declared by the shared evidence. The saturation proof is the parity
argument above, not an extrapolation from those domains. All HNF images
use the whole integral kernel, with full transformation and minor checks.
The lift identity and primitive original prices are exact. LLL and nearest
plane provide candidate upper bounds on coefficient size, never claims
of global optimality or a bound on every affordable vector.

This is an author proof. No independent review or Lean verification is
claimed. It neither excludes the entire balanced calibration class nor
supplies a bridge from arbitrary divergent conductors into that class.
