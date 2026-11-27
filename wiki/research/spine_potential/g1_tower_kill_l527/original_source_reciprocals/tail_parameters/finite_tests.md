---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/tail_parameters/finite_tests
desc: "Complete sliding-tail, polynomial-weight and joint parameter-contact prices, with exact finite scopes and surviving height gaps."
tags: []
sources: []
created: 2026-10-28T20:23:41Z
updated: 2026-10-28T20:23:41Z
---

# research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/tail_parameters/finite_tests

***

The source and notation are defined in [source.md](source.md). In the tables, V is the exact valuation v2(P(xi)), norm bits is the binary bit length of the complete integer norm ||P||_1, and gain is (V-log2||P||_1)/deg(P). Each P has its full coefficient content removed.

## Sliding and nonuniform cutoffs

Taking J_k=k+L or choosing the J_k independently avoids the common-terminal factorization. The root
guard continues to hold. The cost is the numerator of every g_k, which
becomes a denominator of the weight; its full contribution is kept in
row clearing and coefficient content. The retained Thue-Morse tests have:

| N | L | common-cut V / norm bits | sliding-cut V / norm bits |
| --- | --- | --- | --- |
| 2 | 1 | 276 / 415 | 256 / 269 |
| 4 | 1 | 1850 / 5470 | 1206 / 1607 |
| 4 | 2 | 2204 / 7133 | 1441 / 2783 |
| 6 | 1 | 5715 / 26223 | 3145 / 4653 |
| 6 | 2 | 6510 / 31789 | 3638 / 8344 |

These are exact finite costs, not an all-order upper bound. In particular
the fixed-start common-terminal bound must not be applied to sliding or independently chosen cutoffs.
The live gap for those families is simultaneous numerator-factor
cancellation and source precision after full primitive division.

## Repair 2: polynomial reciprocal weights remove new tail denominators

To avoid dividing by the full g_k, put

    ell_k=c0 r^E_k q^binom(k,2) z0^k <0,
    u_k=(h_(k+L)-h_k)/ell_k-1 <-1,
    S_m(u)=sum_(j=0..m)(-u)^j,
    W_k=-S_m(u_k)/ell_k >0.

The rational denominators now come from the explicit source primes and
powers of c0; no reciprocal of a new large tail numerator is introduced.
All denominators are nevertheless fully paid in the original polynomial.
The exact identity is

    (1+u)S_m(u)=1-(-u)^(m+1).

Writing delta_k=sum_(j>=k+L)f_j/ell_k, its source value is

    W_k B_k(xi)=c[1-(-u_k)^(m+1)+delta_k S_m(u_k)].    (T6)

This exposes both remainders; neither can be omitted in the contact order.
For L=1, -u_k=beta b^k with beta=c1/|c0|>0 and b=32/27.
The factor S_m(-beta b^k) is a positive sum of geometric sequences,
hence log-convex by the elementary Cauchy--Schwarz inequality. Multiplying
the native weight by this factor preserves its adjacent-entry lower
bound. Thus the complete leading and constant pencils have the same
all-order negative-root guard, for every m>=0 when L=1.
For L>1 the retained instances satisfy the exact margin individually;
no all-order guard is asserted without that extra verification.

The fully primitive Thue-Morse tests include:

| N | L | m | V | norm bits |
| --- | --- | --- | --- | --- |
| 4 | 1 | 0 | 1171 | 1029 |
| 4 | 1 | 1 | 1206 | 1234 |
| 4 | 1 | 3 | 1206 | 1640 |
| 4 | 2 | 3 | 1441 | 2837 |
| 6 | 1 | 0 | 3090 | 2910 |
| 6 | 1 | 1 | 3145 | 3276 |
| 6 | 2 | 3 | 3638 | 6260 |
| 6 | 4 | 7 | 4771 | 22770 |

The m=0 family is the native pencil up to a harmless fixed/geometric
weight and serves as a control. Increasing m can leave binary precision
unchanged while its full ternary/ordinary price grows. This is the exact
failure point of the tested repairs; it is not a uniform bound on every
polynomial reciprocal weight.

## Repair 3: a ternary-priced positive parameter

For L=1 replace S_1 by 1-Au, A a nonnegative rational. This positive two-geometric sum keeps
the same all-order root guard. Its source identity is

    W_k B_k(xi)
       =c[1+(1-A)u_k-Au_k^2+delta_k(1-Au_k)].        (T7)

The parameter can buy ternary divisibility, but changing it also moves
the cheap binary rank-one term through 1-A. Testing A=3^b,
b=0,2,8,24,64, at N=4 and N=8 keeps all costs. At N=8 the respective
(V,norm bits) pairs are (6393,6810), (6320,6790), (6322,6809),
(6322,6812), (6325,7113). None improves the native N=8 gain.
This tests powers of three only, not every positive rational or integer
parameter and not a cofinal optimization.

The complete coefficient ideal at four orders is classified by [[theory/g1_tower/L10750_positive_parameter_coefficient_ideal/_index|the projective resultant and residue-cell reduction]]. No all-order positive-height estimate or actual-H1 selector is proved.

## Coupled parameter construction

The joint construction combines a source-root ball with a ternary content
leaf and the quinary condition S+T=0 mod5. Each condition is a
projective linear congruence. CRT gives a primitive vector (s0,t0)
modulo m. With d=gcd(s0,m), the resulting integer lattice has basis

    (d, t0*(s0/d)^(-1) mod(m/d)), (0,m/d).

Its determinant is m. This formula retains mixed local charts;
it does not divide by a parameter that is nonunit at one of the primes.
After exact Gauss reduction, a bounded strip of lattice points and
its intersections with the positive coordinate axes were inspected.
Every retained pair is positive and coprime and satisfies all three
local requirements. This is an explicit construction of candidates,
not a proof that the shortest positive direction was found.

For every source-root branch, local contact depths 32,128,512 were
tested, both at a native-level ternary leaf and at a maximal ternary
leaf. The complete original polynomial was formed, its full gcd
removed, and its actual source value resolved. The best retained
joint candidates compare as follows; gains are rounded only for
display, while valuations and norms are exact.

| N | native gain | best joint V | best joint norm bits | best joint gain |
| --- | --- | --- | --- | --- |
| 2 | 23.5802 | 231 | 219 | 6.0975 |
| 4 | 35.5340 | 1096 | 1089 | 1.8911 |
| 6 | 30.0916 | 2974 | 3059 | -14.0889 |
| 8 | 9.3876 | 6160 | 6517 | -44.5519 |

The odd-content conditions were actually attained, not estimated.
None of these joint constructions improves the native gain. The
source-only positive lattice tests also fail to improve it. This
does not prove an all-parameter optimum, an all-order negative bound,
or the failure of every positive matrix construction.

The exact remaining failure point is now explicit: one needs an
all-order estimate for the original positive height of rational
approximants to these parameter roots, coupled to the complete
coefficient ideal. Merely producing a high-contact direction, or
merely maximizing its content, is insufficient. The finite reduction
does not supply an arbitrary-H1 word selector either.

## Current verification scope

All comparisons are author calculations. Full coefficient vectors are
recomputed, all coefficient gcds are removed, and the complete source is
evaluated at sufficient exact binary precision and replayed at 97 additional
digits. The coupled lattice strip is a candidate construction, not a proof
of a globally shortest positive vector. None of the finite losses is an
all-order or all-family negative result. The formal xi is not asserted
to be an ordinary positive integer.
