---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/short_values
title: "Short auxiliary polynomials and the zero-value kernel"
desc: "An elementary pigeonhole bound produces short auxiliary polynomials but forces their source values to vanish; finite saturated and residue tests retain the precise missing input."
tags: []
sources: []
created: 2026-10-28T17:07:03Z
updated: 2026-10-28T17:07:03Z
---

# Short auxiliary polynomials and the zero-value kernel

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/_index|..]]

***

Let F_m
have coefficients of absolute value at most 1. Write

    P(X,Z)=sum_(j=0)^K sum_(i=0)^d c_ij X^i Z^j,
    N=(d+1)(K+1)>=2m,       B=binom(m+K,K).

The m conditions P(X,F_m)=0 modulo X^m are homogeneous integer equations
with entries bounded by B, by counting compositions in coefficients of
F_m^j. Put Q=2NB. The (Q+1)^N vectors in {0,...,Q}^N have fewer possible
images: each image coordinate lies in [-NBQ,NBQ], and

    (Q+1)^N >= ((Q+1)^2)^m > (2NBQ+1)^m.

A difference of two vectors gives a nonzero integer kernel vector with
max |c_ij|<=Q. This is a direct pigeonhole proof; no external Siegel lemma
is needed. If an ordinary source supplies A+MF_m(b/a)=0 modulo b^m,
M!=0, a odd and b=2^t<a, then the homogenized value satisfies

    J=a^d M^K P(b/a,-A/M) is an integer,
    b^m divides J,
    |J| <= (d+1)Q a^d (|A|+|M|)^K.                 (S)

This does not divide a congruence by M and is valid when M is even.
For fixed H=ceil(log2(|A|+|M|))>=1 choose

    epsilon=1/(8(H+2)),
    d+1=16(H+2),       K=floor(epsilon*m).

For sufficiently large m, K>=1 and N>=2m. The limiting base-two price
per m in (S) is at most

    epsilon*[H+log2(e*(1+epsilon)/epsilon)] < 1/2.

Indeed log2(e(8H+17))<3H+8 for H>=1 proves this bound. The fixed
term d log2(a) and logarithmic factors divided by m tend to zero.
Consequently (S)'s upper bound is below b^m for all sufficiently large m,
with the original fixed source H fully paid, however large it is.

The conclusion is **J=0**, not a contradiction. For every finite actual
integer prefix, every polynomial below its paid bound has J=0. An
infinite-path argument must add structure forcing one such value to be
nonzero. This is the escaping coefficient supplier. Controlling the
first short vector does not control that supplier, so the coefficient question remains open.

Exact control: for the infinite complete-digit map

    2 w'=3w+e, e=w mod 2, w_0=1,

at (m,d,K)=(128,42,5), the saturated formal kernel has dimension 130.
Its computed LLL basis has 129 rows below the paid threshold 2^128,
and all 129 have J=0. Their specialized polynomials at X=2/3 have gcd
Z+3. The remaining row has J=2^128 and a paid bound of bit length 131.
Every coefficient and formal equation is checked exactly. LLL supplies a
witness basis, not an optimal escaping lift. This realizes the hyperplane
concentration that the proposed size-only argument must overcome.

The equal-(m,d,K) sparse comparison also ran. At fixed w_0=9264,
(a,b,M)=(9,4,1), the 19 valid digits are 0011111010010000110, followed
by a forbidden digit. Compare its (m,d,K)=(19,4,7) kernel with the
complete-digit (3,2,1) orbit of that same source. Neither returned basis
has a below-price or zero-valued row. More decisively, minimizing

    d log2(9)+K log2(83377),  K>=1, (d+1)(K+1)>=38,

gives more than 70 bits at (d,K)=(12,2), already above 38 available bits with
coefficient bound 1. This finite sparse fixture cannot enter the proposed
Siegel regime. It says nothing about the zero locus of a hypothetical
infinite sparse word at fixed source and growing order.

Standing: **proved** short-vector existence and paid vanishing; **open**
escaping-vector construction. The sparse comparison fails for insufficient
precision at this source, not because it refutes GE_bin.


## Saturated linear tests

At m=2h the B-kernel satisfies sum_(i=0)^h B_i e_(n-i)=0 for
h<n<2h. HNF with a unimodular transform constructs its saturated integer
kernel; LLL returns a witness basis. For a rank-two lattice the covolume
is the Euclidean norm of its primitive Pluecker vector. Two independent
vectors of coordinate l1 norm at most C have parallelogram area at most
C^2, so C is at least the square root of that covolume.

For the fixed Thue-Morse and lcg_1 words, all three literal alphabets
have rank two at m=32,64,96,128. The norm-bit lengths of the returned
pairs are respectively 9,15,18,21 and 9,25,36,54. They are below 8^m
at these finite orders, but do not pay the unchanged original source
heights. The complete-digit controls retain their original powers
3^nu with nu=5,11,23 and satisfy their actual t=1 paid inequalities.
No asymptotic supplier or optimal-height bound follows from these tests.

## A finite digit array adds no new congruence

For a normalized binary word, with a odd, M=a-b odd, and b=2^t,
the original root satisfies exactly

    y_0=-M sum_(j<m) e_j b^j a^(-j-1) mod b^m.

Distinct words give distinct residues: the first different digit at
position j gives valuation tj. Every later triangular relation at cut k
and length ell with k+ell<=m follows by iterating the same recurrence;
conversely the array includes the original relation at k=0,ell=m.
CRT adds the actual coset 106 mod115, giving ordinary positive realizers
of every finite binary word. It supplies no fixed root for infinitely
many separately realized words.

The finite check covers all 1,024 length-ten words and 56,320 triangular
constraints. An exhaustive tree through length 18 gives least positive
root 2608289966896035103518189240573311 in the actual coset. Its binary
lifetime is exactly 18. The corresponding (a,b,M) controls (5,4,1),
(7,4,3) and (15,8,7) have length-18 minima 401907, 562468 and 54739102071.
Their roots differ with the horizon; no uniform exclusion is inferred.

The constant-free lifetime estimate S<=log_(b/2)(y_0) is false. The
(a,b,M)=(5,4,1) source 163 has S=11, and the (15,8,7) source 2184
has S=10, while 163<2^11 and 2184<4^10. Their exact state lists are

    source 163, code 10111100110:
    163,204,255,319,399,499,624,780,975,1219,1524,1905

    source 2184, code 0111100101:
    2184,4095,7679,14399,26999,50624,94920,177975,333704,625695,1173179

Each last state has no allowed next binary digit. An unspecified additive
constant repair is neither proved nor refuted by these two examples.

## Evidence and remaining input

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/evidence/joint/_index|exact evidence]] reconstructs all of these
checks from the retained original-power fixtures and explicit ordinary
control sources. Its exact integer obligations remain active under Python
optimization. The source-zero phenomenon is a concrete failure of a
first-short-vector argument, not a proof that no improved sparse-source
construction exists. The missing input is a fully paid vector outside
that kernel at one fixed ordinary source and growing order.
