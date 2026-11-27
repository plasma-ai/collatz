---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/image_geometry
title: "Source-zero image geometry and coefficient height"
desc: "Exact relative-image normal form, Euclidean plateau and fully lifted coefficient-height repair on fixed originals."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T07:07:29Z
---

# Source-zero image geometry and coefficient height

***

## Relative image geometry

Use the kernel of L8191 on one unchanged original, writing Z=z_0=n_0+1. Let I be its
rank-two integer affine image, with the common denominator retained:
(A,B) maps to G(X)=AX+B. The unimodular change of coordinates
(A,B) -> (e,A)=(AZ+B,A) puts a basis of I in the form

    (d,r), (0,h),                 d,h positive integers.

Consequently the source-zero image has generator (h,-hZ). Its primitive
polynomial is X-Z, regardless of the dynamics that produced I. This
does not make its native preimage cheap. The calculation retains the
integer kernel combination that produces it, including every offset and
conductor. A low image coefficient height is not a bound on that lift.

Suppose Euclidean LLL selects this source-zero generator as its first
vector, and w=(a,b) is the second vector, oriented so that aZ+b=d.
The determinant condition forces this evaluation to be d, rather than
an arbitrary multiple of d. Size reduction gives the exact decomposition

    w = d/(Z^2+1) (Z,1) + theta h (1,-Z),
    theta = (a-Zb)/(h(Z^2+1)),     |theta| <= 1/2.

In particular

    | (|a|+|b|)/d - (Z+1)/(Z^2+1) | <= h(Z+1)/(2d).       (P1)

Let g=gcd(a,b) and odd(m)=m/2^v_2(m). The actual primitive gain is

    v_2(d) - log2(|a|+|b|) + log2 odd(g).

Thus, as h/d tends to zero for this fixed Z, its geometric part tends to
log2((Z^2+1)/(Z+1)), with the additional term
log2(odd(g)/odd(d)) <= 0. The inequality follows from g dividing d.
For example, when epsilon=h(Z^2+1)/(2d)<1, P1 bounds this gain above by

    log2((Z^2+1)/(Z+1)) - log2(1-epsilon) + log2(odd(g)/odd(d)).

This is a proved explanation of a particular Euclidean basis plateau.
It is not a barrier for every choice of image row. No native carry sign
is used in this two-dimensional calculation.

## Nested native tests, without changing the original

The first test used nineteen prefixes on four unchanged originals.
Each bank uses t=floor(J/3), n=J-t and a full integer TW kernel;
unimodular transformations retain both the image and all its lifts.
Every included prefix has distinct burst endpoints and exact valuations.
Some longer prefixes go below their original: they are not noncontracting
evidence and are explicitly marked in the output by min_bits.

| Original n_0 | J values | Selected result |
| --- | --- | --- |
| 27 | 8,12,16 | Euclidean gains approach about 4.7586, the P1 value log2(785/29); source price is log2(28) |
| 703 | 8,12,20,24 | Gains approach about 9.4574, the P1 value log2(495617/705); source price is log2(704) |
| 2^61-1 | 12,24,32,48,64,96 | Guaranteed gains approximately 7.49,24.94,39.10,60.99,61,61; source-zero becomes the first reduced vector at J=48, after descent below the original |
| 2^127-1 | 12,24,32,48,64,96 | Guaranteed gains approximately 0,21.08,38.89,60.39,91.49,127; source-zero becomes first at J=96, again after descent below the original |

All nineteen satisfy the original integer ceiling strictly, checked as
the exact rational comparison

    Z ((|a|+|b|)/g) / 2^v_2((aZ+b)/g) > 1.                 (P2)

The displays rounded to 61 or 127 are not equalities. For the final
127-bit bank, the exact source-zero lift has maximum coefficient height
about 1032.98 bits; at J=48 it is about 1199.53 bits. The native source
has not been replaced, and the large lifts have not been discarded.
P1, the determinant evaluation d, and the exact ceiling were checked
with rational/integer arithmetic; decimal logs only summarize size.

This test rules out the inference that the earlier near-price image
rows independently establish an unbounded native gain. It does not
refute an estimate for hypothetical infinite divergent trajectories.
Every tested trajectory here is finite and eventually descends.

## Repair the Euclidean plateau by minimizing coefficient height

The most direct repair also received its first test. Add integer
multiples of the exact source-zero vector:

    (a,b) -> (a+mh, b-mhZ),
    c -> c + m c_zero.

The second line is essential: the original kernel lift changes too.
Evaluation remains d (or the previous nonzero evaluation if the first
LLL vector is not source-zero). Minimize the raw coefficient l1 norm
in this coset by testing the floors and ceilings at its two breakpoints
m=-a/h and m=b/(hZ). Convexity proves that these four integer candidates
suffice. Recompute full content, guaranteed valuation and lift height
after choosing the candidate. No primitive coefficient is dropped.

For evaluation d, choosing the integer nearest b/(hZ) gives

    d/Z <= |a+mh|+|b-mhZ| <= d/Z+h(Z+1)/2.                (P3)

Hence the Euclidean plateau is not intrinsic. If the odd-content
penalty vanishes, these rows can approach log2 Z as d/h grows. A
completely generic lattice already does this: take the lattice of
integer forms with AZ+B divisible by 2^k, and the row
A=floor(2^k/Z), B=2^k-ZA. Its evaluation is 2^k, B is bounded by Z-1,
and its primitive gain tends to log2 Z. This example supplies no native
kernel lift; it explains why a near-ceiling image alone is not the
required arithmetic input.

Exact native first tests, retaining and verifying those lifts, gave:

| n_0,J | Euclidean guaranteed gain | l1 guaranteed gain | Exact ratio P2 after l1 reduction |
| --- | --- | --- | --- |
| 27,12 | about 4.75856784865 | about 4.80735492206 | (2^45+27)/2^45 |
| 703,12 | about 9.45738670044 | about 9.45943161861 | (2^45+705)/2^45 |
| 2^61-1,32 | about 39.09971240935, best of two rows | unchanged | strictly greater than one |
| 2^127-1,32 | about 38.88515863858, best of two rows | unchanged | strictly greater than one |

The first two improvements preserve lifts of about 98.45 and 117.16
bits, respectively. All rebuilt coefficient vectors satisfy every
integer kernel equation, and the guaranteed gains do not exceed their
actual primitive gains. This repairs the overly narrow Euclidean
optimization, but approaches a finite source ceiling. It supplies no
cofinal source-independent estimate. Nor does it bound the cost of the
source-zero lift before that lift has been constructed from the original.

## Identify the general twisted kernel with the held normalized sequence

There is also an exact simplification of TW. With the notation of
L8191, put

    C_i=z_i/Pi_i=Z+D_i.

Then, for every native conductor,

    F_{h,i}=Pi_i (C_{i+h+1}-C_{i+h}).                     (P4)

Setting a_i=c_i Pi_i changes the TW equations into the ordinary Hankel
equations sum_i a_i Delta C_{i+h}=0. Moreover
E=sum_i a_i C_i and phi=sum_i a_i. The diagonal change is rational,
not generally unimodular over the integers: all its denominator and
height costs remain. P4 was checked exactly in every nested bank and
again in all four coefficient-height repair banks.

This is the same normalized sequence already present in L8176-L8178:
C_i=2^{k_0} W_i. Under the divergent native-source hypothesis and
L6000 at its existing author standing, C_i has a finite positive real
limit and tends to zero in Q_2, since
v_2(C_i)=S_i+v_2(z_i) tends to infinity. The elementary two-limit
argument in L8177 excludes any eventual rational linear recurrence.
In particular, for each fixed support length n, a nonzero fixed rational
coefficient vector cannot annihilate all sufficiently long Hankel row
prefixes: it would give a recurrence for Delta C, hence for C.
Finite-dimensional descending kernels therefore eventually become zero
at each fixed n. Their extinction time need not be bounded here.

This correctly transports the held rank mechanism to TW. It is not a
new quantitative input. None of these steps bounds extinction time as n
grows, d/h, the minimum native lift of (h,-hZ), or the paid gain of a
nonzero image row. Positive ternary integrality enters the existence
and two-place limits of C, not the image normal form. The actual 3x-1
and 5x+1 cycle controls miss those two-limit hypotheses as recorded in
L8177; P1-P3 alone would transport to any rank-two integer image.
The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/evidence/_index|exact finite evidence]] retains all integer lifts and distinguishes strict ceilings from rounded logarithms.
