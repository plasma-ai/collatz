---
name: theory/g0_cycles/shifted_gcd/L10119_common_coast_closing_divisor/_proof
title: "Closing arithmetic for the common-coast family"
desc: "Exact cyclic divisibility and full-coast finite-block exclusions."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T12:14:26Z
---

# Closing arithmetic for the common-coast family

***

Fix

    N=11839660693375499763094865902530833059878748532867040171455559530,
    h=N/3^82, k=50005/2^17,
    A_t=3^(107+t)/2^(263+t), R_t(u)=A_t*(u+h)+k, t>=0.

These are the explicitly defined affine maps in the statement.

## Closing divisor

The family is a concrete stress test for closure arithmetic. Set

    x=u+h, L=h+k=K/(2^17*3^82),
    K=1551848006402113504948370330097145984603738386486617026684794267558205.

Every return becomes x'=A_t*x+L, with 0<K<2^230. A positive closing word
of m returns, with total coast T, necessarily has

    P=3^(107m+T), Q=2^(263m+T), D=Q-P>0.

For an ordered word t_0,...,t_(m-1), let

    S=Q*(1+A_(m-1)+A_(m-1)*A_(m-2)+...+A_(m-1)*...*A_1).

Here A_i means A_(t_i). This is an integer. The closing equation is

    D*x=L*S.

Since u is an ordinary integer, multiplication by 2^17*3^82 gives
D | K*S. The powers of two and three are units modulo D. In particular
Q_(t_0) divides S and is coprime to D, so

    D | K*(S/Q_(t_0)).                         (exact cyclic divisor)

For one return this reduces to D | K. Positivity permits only 0<=t<=159.
The exact comparison 8*3^266<7*2^422 gives D>Q/8>=2^260>K, impossible.

For two returns, rotate so the last coast t is the smaller. Necessarily
s+t<=319 and t<=159. The divisor reduces to

    D | K*(Q_t+P_t).

Since 8*3^533<7*2^845, D>2^(523+s+t), while
K*(Q_t+P_t)<2^(494+t). Thus all positive ordinary two-return cycles are
excluded, without a coast cap. Exact fixed-point divisibility tests cover
all 160 one-return and 51,360 two-return contracting words as a separate
check of these formulas.

There is a useful all-length necessary estimate. Rotate a word of product
less than one so all its backward proper partial products are at most one
(the elementary cyclic partial-sum lemma, applied to log A). Then S<=mQ.
The positive integer S/Q_(t_0) and the exact divisor imply

    (1-P/Q)*2^263 <= K*m.                     (necessary size inequality)

For each m, its smallest possible positive 1-P/Q occurs at the largest
integer T_m with 3^(107m+T_m)<2^(263m+T_m). The exact test
`evidence/main.py` verifies that the necessary inequality fails for every
1<=m<=1000; it uses exact integer inequalities to certify T_m and the gap.
Floating point only seeds a search, and never decides a comparison.
This excludes arbitrary coast choices within that block-count range,
not just sampled words. `evidence/assets/thresholds.json` retains the
thresholds; the check reconstructs every power and inequality.

## Exact remaining gap

The unbounded cyclic divisor D | K*(S/Q_(t_0)) is open. The size relaxation
alone cannot be a uniform proof: for m>=9550798378 its right side after
division by 2^263 is at least one, so it is automatically satisfied whenever
0<P/Q<1. Neither this fact nor the finite-prefix family supplies an ordinary
closing counterexample. A valid continuation must use the exact cyclic sum,
its phases and original-source congruences, or a new cycle-conditioned
constraint. Other boundary return families and the other failure cells
remain open separately. This is a tested full-closing repair, not a claim
that the boundary method or the shifted-gcd target has been settled.

The basic source residue is not an independent new obstruction: reducing
one integral return equation modulo 243 already gives
u_next=50005/2^17=2 mod 243. Thus simply adding that residue to a fully
integral closing word buys nothing. The missing input must constrain the
unbounded cyclic sum or impose a stronger genuinely cycle-dependent
condition; keeping source data prevents false splicing but does not by
itself prove nondivisibility.

The sign and multiplier are used in the exact physical rows and constants
3,5,14. The source supply, dyadic cylinders and cyclic-divisor implication
use ordinary integrality at every adjacent row and at closure. Rational
controls are preserved because the ordinary divisibility implication need
not hold for them. The held q5, q13, q47, offset-five/59, sign and multiplier
controls are retained in L10115's evidence; the nonclosed 169-prefix
remains nonclosed. No changed-map exclusion is inferred.
