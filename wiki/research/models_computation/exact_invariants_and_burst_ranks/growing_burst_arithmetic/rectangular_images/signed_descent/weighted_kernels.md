---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/weighted_kernels
title: "Weighted kernels and the last independent direction"
desc: "A full-span source consumer, rational shift decomposition, exact native obstructions and the open weighted saturation estimate."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T05:12:07Z
---

# Weighted kernels and the last independent direction

***

The target remains exclusion of every divergent positive Collatz orbit.
The finite operation in
[[theory/models_computation/growing_burst_arithmetic/L8188_weighted_hankel_source_consumer/_index|L8188]]
removes a selected-vector escape assumption: the whole kernel cannot vanish
at the unchanged source. Its maximum weighted cost remains uncontrolled.
All arguments on this page are author-recorded; no independent tier or
strictly weaker keystone classification is claimed.

## The precise consumer and the open input

Put P=243, Q=128, rho=P/Q. The paired binary class has exact recurrence
Qy_(j+1)=Py_j+115epsilon_j, y_j=106 modulo 115, with each complete
native conductor guarded. For det H_m nonzero, 1<=t<m and
n=2m-t-1, form M_(h,i)=epsilon_(h+i), h<t, i<=n. An integer
family spanning ker_Q M, of maximum weighted cost
B=max_c sum_i |c_i|rho^i, gives

    y_0+1>Q^t/B.

The proof retains all source-zero directions and every original coefficient;
it neither selects an image without its lift nor discards odd indices.
An unbounded value of 7t-log2 B along common cofinal good orders would
therefore exclude a fixed infinite positive source in this class.

Such a source has cofinal good orders. Indeed an eventually periodic tail
with period l and nonnegative carry C would force Q^(ls) to divide the
fixed positive integer (P^l-Q^l)y_start+C for every s. This is
impossible. An eventual rational linear recurrence for a finite-alphabet
sequence makes its finite-length states deterministic and hence eventually
periodic. The elementary leading-Hankel-minor argument in
[[theory/models_computation/growing_burst_arithmetic/L8177_two_place_hankel_nonvanishing/_index|L8177]]
then supplies cofinal good orders, without a waiting-time bound or an
application of the reciprocal premise.

At t=floor(2m/3), a sufficient finite construction would have

    log2(B/rho^n)<=kappa m+o(m),
    kappa<14/3-(4/3)log2(243/128).

The right-hand threshold is approximately 3.43358 bits per m. The o(m)
bound in this proposed universal construction is uniform over the good
binary words. This is an open input, not an established estimate. The
weaker exact requirement is merely cofinal unbounded 7t-log2 B;
a strict linear margin is sufficient, not necessary.

Fundamental integer circuits from t independent columns give the general
bound B<=(t+1)t^(t/2)rho^n by Hadamard. They rationally span the
kernel even when they are not saturated. Its t log t price does not
close the displayed inequality. This failure of an upper construction is
not a lower barrier against better Hankel-specific representatives.

## Two generators give the rational span

For a fixed good word of length 2m-1 define

    V_s={c in Q[z]: deg c<=2m-s-1,
         sum_i c_i epsilon_(i+h)=0 for 0<=h<s},  0<=s<=m.

The first s rows of H_m are independent. Therefore dim V_s=2(m-s)
and V_m=0. For s<=m-2,

    V_(s+1)+zV_(s+1) subset V_s,
    V_(s+1) intersect zV_(s+1)=zV_(s+2).

To prove the intersection, write c=zq. Membership of q imposes shifts
0,...,s and membership of c imposes shifts 1,...,s+1; the degree
bound on q is exactly that of V_(s+2). Dimensions make the containment
an equality. Induction shows that, for any integral rational basis p,q
of V_(m-1), the 2(m-t) vectors

    p,zp,...,z^(m-t-1)p, q,zq,...,z^(m-t-1)q

form a rational basis of V_t. No nonzero-minor hypothesis below order m
is needed. If B_top=max(w(p),w(q)), their maximum cost is exactly
rho^(m-t-1)B_top. Their paid gain is

    7t-log2 B_shift
      =7(m-1)-log2 B_top-(m-t-1)log2 P.

Thus shifting alone loses log2 P at each level. Any improvement must
price different integral representatives or a better terminal pair.

## The integral shift span need not be saturated

For epsilon=0011010, m=4, det H_4=3. A full terminal integer basis is

    p=(-2,1,-1,1,0),  q=(1,-1,0,0,1).

At t=2 their four shifts have index 3 in the full integer kernel.
The constant polynomial 1 belongs to that full kernel but not the shift
span, whereas 3=-p-zp+q. Solving the free-coordinate equations forces
coefficients -1/3,-1/3,1/3,0 for a representation of 1. The native
original is 14257861169085607, and all fourteen complete conductors are
replayed. This refutes automatic integral generation, not rational spanning.
It locates the proposed repair in the saturation of a concrete two-polynomial
shift lattice. Its index alone does not bound its last necessary height.

The native order-96 construction of
[[theory/models_computation/growing_burst_arithmetic/L8189_constant_eight_weighted_kernel_bound/_index|L8189]]
forces B>8rho^n for every integral spanning family. Its full column
image has index 2^91, so no unimodular pivot minor exists. Larger
constant or polynomial overhead, the allowed exponential overhead, and
source-conditioned cofinal gain are all still open.

## An exact bounded-cost triangular case

Suppose epsilon_0=...=epsilon_(m-2)=0 and epsilon_(m-1)=1, with
arbitrary binary tail. Then det H_m is a unit. The pivot columns
m-t,...,m-1 in decreasing order form a unit lower triangular Toeplitz
matrix. Put b_0=1, b_j=epsilon_(m-1+j), and let a_j be the
coefficients of the reciprocal of sum b_j z^j. With Fibonacci numbers
F_0=0,F_1=1,

    a_0=1,  a_j=-sum_(k=1)^j b_k a_(j-k),  |a_j|<=F_j (j>=1).

For the last bound, let U,V be the positive and absolute negative mass
among earlier a_i. A new coefficient is the negative of a subset sum,
so its size is at most max(U,V). After adjoining it, the sorted masses
are at most (U+V,max(U,V)). Starting from (1,0), induction bounds
the sorted masses after order j by (F_(j+1),F_j). The binary sequence
b_j=1 for odd j, zero for even j, attains |a_j|=F_j.

Set each free coordinate in turn to 1, the others to zero, and solve the
unit pivot system. These rows form the full integer kernel. The early
free columns j<m-t are zero columns and give unit vectors. For j>=m,
the pivot at index m-1-h has magnitude at most
sum_(k=0)^h |a_k|<=F_(h+2). With z0=128/243 and
1-z0-z0^2>0, the weighted row norm is at most

    rho^j+rho^(m-1)sum_(h>=0)F_(h+2)z0^h
      <= C0 rho^j,
    C0=1+z0(1+z0)/(1-z0-z0^2)=59049/11561.

This explicit full integer basis satisfies B<=C0 rho^n. The eighteen
retained cases use random, Fibonacci-extremal and all-one tails through
m=128. They check the full free-coordinate identity, original conductors,
source evaluations and coefficient pullback. Large unweighted inverse
entries do not invalidate this weighted bound.

This structural class cannot occur at cofinal m in one nonconstant word.
Its initial zero run already forces Q^(m-1) to divide y_0, giving a
stronger direct source bound. No theorem reduces a general native bank to
this class with paid coefficients; L8189 excludes a universal unit pivot.
The construction is a local elimination mechanism, not a full-source win.

## Finite tests and the full-target bridge

The retained full-basis first tests include ten seeded random and
period-with-defect words at m=8,16,32,48,64, with complete unimodular
weighted reduction, integer-span checks and unchanged-source certificates.
These are changing finite realizers, not one infinite integer. A period-t
word with only its final bit flipped has Hankel rank at most t+1;
when t+1<m it cannot refute the proposed good-order estimate.

The fixed P,Q consumer also works for bounded nonnegative integer carries
b_j, with price y_0+C/(P-Q)>=Q^t/B. It can treat guarded macroblocks
with the same total odd count and literal length. Arbitrary conductors
have variable products, unbounded carries and no proved paid decomposition
into such blocks. A weighted saturation theorem for this binary class
would therefore be a calibration milestone with a separate full-L529 bridge.

The next mathematical input is a bound on the actual weighted integral
representatives in the nonunit saturation of the shift family, or a
source-specific replacement at nested good orders. It must control the
last required direction, not only a determinant, first minimum or attractive
selected vector. The direct joint image/lift construction remains available:
embed p as (G_X(p),G_0(p),w p_0,...,w p_n), reduce the whole lattice
unimodularly, and retain every polynomial preimage. Choosing w and proving
cofinal costs is still open; a finite basis reduction alone supplies neither.

The unrestricted burst consumer only needs a bounded critical residual
(log2(3)-1)C_r-E_r along cofinal prefixes under the reciprocal premise.
Fixed-dimensional estimates and counts of exceptional subspaces do not
control these growing heights. content_crosslevel receives no delayed-zero
membership, variable_gap no cheaper original or common future, and
pair_trace_r5 no cofinal arrival or occupation estimate from this work.
The actual signed and quinary cycle controls remain at their native
multipliers and affine constants; no finite five-map trace proves divergence.
