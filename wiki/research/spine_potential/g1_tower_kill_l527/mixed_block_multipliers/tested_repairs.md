---
name: research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/tested_repairs
title: Complete-source construction tests and their exact limits
desc: Primitive homogeneous minors, a field-degree-paid cyclotomic repair, coupled reset identities and growing original-bidisk corrections leave a cumulative source estimate open.
tags: []
sources: []
created: 2026-10-27T15:52:06Z
updated: 2026-10-27T15:52:06Z
---

# Complete-source construction tests and their exact limits

All results here are author-recorded. The
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/_index|complete sketch]]
has one open source estimate. The tests below decide between proposed
inputs to that estimate; none closes the whole line. The
[evidence](evidence/_index.md) retains exact inputs and runnable checks.

## Complete returns and upper bounds

For n=2^d-1, retain the odd run, its full following halving run, and the
next odd state. At d=8,16,24,32,40 the prefix lengths are respectively
14,23,30,40,46. Every tested equal-lag difference is unique, so the fourth
moment is 2N^2-N. Direct full products supply the moments for the
[[theory/g1_tower/L3718_logarithmic_moment_upper_bounds/_index|Hermite logarithmic majorant]].
The resulting mass upper bounds are approximately
2.4621734, 2.9207228, 3.1723197, 3.4482668 and 3.5833997;
the evidence retains exact rational upper bounds.

These bounds concern exp(M) in the parameter class. They are not energies
of particular original-bidisk multipliers. Varying d varies the source;
it does not give cofinal cuts of one n. An isolated convex block also
does not provide a mass comparison with all the intervening blocks in
a longer original prefix. That full-prefix comparison is unproved.

## Primitive content and a cyclotomic repair

On a nonconstant homogeneous block write x_j=C r^j+x_* with C>0,
r>0 and r!=1. A permutation term of the size-k Hankel determinant
has exponent k x_*+C sum_(i<k) r^i r^pi(i). Strict rearrangement
gives unique maximal and minimal assignments, identity and reversal.
Their coefficients are +1 and (-1)^(k(k-1)/2). The integer polynomial
is therefore nonzero and primitive, independently of the block's depth.
This also covers a halving block; C=0 is a separate fixed state.

Thus a depth-driven coefficient-content gain is false on this class.
The evidence additionally checks sizes 2 through 6 at the initial,
boundary-spanning and terminal windows of the five complete returns
above. Their content is one too; no theorem about arbitrary mixed
windows is inferred from that finite list.

A root-of-unity repair must pay its field degree. For n=2^d-1 and
2k-2<=d, the homogeneous determinant satisfies

    Delta_k(u)=u^(-k) P_k(u^(2^(d-2k+2))),
    P_k(v)=sum_pi sign(pi) v^(sum_i 3^(i+pi(i)) 2^(2k-2-i-pi(i))).

P_k is independent of d. At a primitive root of order 2^(d+ell),
the non-monomial part lies in order 2^(ell+2k-2). For fixed k,ell,
increasing d therefore does not change the norm per embedding. If the
value is zero this statement is interpreted as a root, not a finite
valuation. At ell=-1,0,1 the nonzero norm valuations divided by degree are

| k | ell=-1 | ell=0 | ell=1 |
|---|---:|---:|---:|
| 2 | 1 | 1/2 | 1/4 |
| 3 | 1 | 1/2 | 1/4 |
| 4 | 3/4 | 3/8 | 3/16 |

Exact resultants and direct reduction modulo the cyclotomic polynomial
check this scaling at d=8,16,40. The proposed fixed-size depth gain
fails. A valuation estimate for growing minors across many actual mixed
blocks remains unproved; this identity does not rule it out.

## One coupled equation and an orbit-selected phase

For one source and its even and odd subgraphs E_N,O_N,

    F_N(s,u^2)=u^(2n)+s[E_N(s,u)+u^c O_N(s,u^a)]-s^N u^(2x_N).

An odd-only subtraction has the exact residual

    F_N(s,u^2)-s u^c F_N(s,u^a)
      =u^(2n)+sum_(1<=t<N,x_(t-1) even)
         s^t[u^x_(t-1)-u^(a x_(t-1)+c)]
         -s^N u^(a x_(N-1)+c).

For nonfixed positive states its squared norm is 2+2m, where m counts
internal even states. The complete-return values above are
12,14,12,16,12. Every reset and terminal coefficient remains. Apart
from the signed fixed state, an infinite all-odd positive tail would
require 2^j to divide one fixed nonzero shifted integer for every j,
which is impossible. Thus reset counts grow on a nonfixed infinite
tail, including periodic controls. A periodic multiplier repairs those
controls; the H1 case has no such known repair. A second separate
finite dilation equation for this same source series is unproved.

The ternary source identity also gives, after t>=bitlength(n),

    2^t x_t=3^o_t n+C_t,
    x_t=(C_t 2^(-t) mod 3^o_t),

where the second value is the least nonnegative residue. A bound for
independent powers at a fixed modulus does not automatically estimate
the changing pair (C_t,3^o_t) on orbit-selected times. For source 27,
times 33,34,35 have states 319,479,719, all -1 modulo 16. Their
shifted dyadic phase average is exactly one. The evidence gives four
such actual-source windows. A suitably toll-conditioned, moving-modulus
estimate remains open; this example refutes no unrestricted class of
exponential-sum methods.

## Adaptive factors and simultaneous source batches

For the complete pair f=(h,hF_N) and a nonconstant bidisk monomial z,
let E=||f||^2 and c=<f,zf>. With real coefficients,

    h_new=h(1-(c/E)z),       E_new=E-c^2/E.

Translation is an isometry, and a nonzero finite array cannot be
proportional to its nontrivial translate. Hence |c|<E. Every factor
preserves the origin coefficient one, and the complete product is
charged at every step. Four largest-correlation factors give:

| source | N | initial E | E after four factors, approximately |
|---|---:|---:|---:|
| 65535 | 23 | 24 | 23.8320175 |
| 27 | 24 | 25 | 24.8387064 |
| signed 5 | 30 | 31 | 5.9590775 |
| quinary 13 | 28 | 29 | 11.3908024 |

The simultaneous repair uses all source-difference monomials
q_i=(p_i,d_i) with p_i>0,d_i>=0. If c(q) is the complete source
autocorrelation, its matrix has diagonal N+1 and off-diagonal
c(q_i-q_j), with b_i=c(q_i). The normalized minimizer is
h=1-sum_i(G^(-1)b)_i s^p_i u^d_i and E=N+1-b^T G^(-1)b.
The multiplier norm makes G positive definite. Full convolution and
every normal equation are checked on the retained rational witnesses:

| source | N | directions | complete E, approximately |
|---|---:|---:|---:|
| 255 | 14 | 53 | 13.0138747 |
| 65535 | 23 | 199 | 19.8783529 |
| 27 | 24 | 241 | 20.6566372 |
| signed 5 | 30 | 39 | 6.1207928 |
| quinary 13 | 28 | 78 | 11.7563688 |

These spaces grow with the source cut. A sufficient cumulative estimate
for the factor construction, with rho_(N,j)=c_(N,j)/E_(N,j), is

    sum_(j<m(N)) -log(1-rho_(N,j)^2)
      >=log(N+1)-(1/2-epsilon)log J_n,3(N)-C

on cofinal cuts of one H1 source, for fixed epsilon>0 and C. It would
give E=o(sqrt J). No such source-dependent bound is proved. The
[[theory/g1_tower/L3720_affine_carry_cycle_corrections/source_transport|exact signed prefix accounting]]
and [[theory/g1_tower/L3720_affine_carry_cycle_corrections/_proof|paid affine carry cycles]]
provide a more structured continuation: couple those relations across
mixed returns while retaining the complete gradient. Their finite first
tests escape the one-window residue restriction, but their cumulative
estimate is the same open link.
