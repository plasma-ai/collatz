---
name: theory/g0_cycles/L2430_complete_short_return_fold/consumer
desc: "The unresolved full-language consumer, its exact finite survivors, the rank-break bound and signed gap transport."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-12-09T06:46:49Z
---

# theory/g0_cycles/L2430_complete_short_return_fold/consumer

The fold is proved, but its exclusion consumer is open. This page
distinguishes exact identities and finite diagnostics from missing
ordinary-source inputs.

## The full carry count is too large for the available comparison

At slope gamma=c/n the bound in [the grammar](grammar.md) has
exponential weight

    Q(gamma)=(8/5)^(1-gamma)(75/16)^gamma.

Spacing against this bound produces the asymptotic minimum exponent
e(gamma)=(2+gamma)log3/log Q(gamma). It is less than 3 throughout
9/22<gamma<1/2. Checking the endpoints of the affine logarithmic
comparison suffices, and reduces to

    3^53<(8/5)^39(75/16)^27,
    3^5<(15/2)^3.

This is below the exponent 17/3 in
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|the all-cycle
minimum bound]]. It identifies the failure of this upper-bound consumer;
it is not a lower bound for the actual language of an integer cycle.
The two omitted down decorations cannot be removed merely because the
[[theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion/_index|P/R/V consumer]]
works without them.

## A finite first test and its exact remainder

Put C_l=17(l+1)(15/2)^(l/2), N_l=floor(C_l)+1 and
S_l=(27/4)3^(2l+floor(9l/22)). On N_l<=n<N_(l+1), spacing gives
m>S_l. With a=2log3-3log2, b_0=2log2-log3 and beta=a/b_0,
the defect identity gives the necessary strip

    beta<c/n<beta+5/(6 b_0 S_l), gcd(c,n)=1.          (1)

The evidence uses rational atanh bounds and a jumped Stern--Brocot
enumerator to cover every strip l=1,...,23 and the smaller initial
periods. The enumerator is compared with direct enumeration through
denominator 120 before the larger ranges. It produces 10379 pairs,
of which 5025 survive the coarse spacing comparison.

For a specified (n,c), the exact mechanical factors can be read at
starting residues {-jc mod n:0<=j<=l}. Applying the full matrix count
to each distinct factor leaves 90 pairs. The largest surviving minimum
cap is 984572810980 at (n,c)=(79080,32377), with
(K,A_tot)=(190537,301994); the best exact context length used is eight.

These are necessary numerical candidates, not constructed cycles.
The loop neither excludes the 90 pairs nor addresses the remaining
infinite tail. No finite descent computation up to this large minimum
cap is assumed. The retained script recomputes the whole exploratory
remainder; its scope is the stated finite range only.

## Rank breaks and the exact missing input

Let B count the cyclic adjacent sorted-rank pairs carrying different
full labels. A length-l context at rank i reads labels at
i,i+c,...,i+(l-1)c mod n. Its changes can occur only at the union
of l translates of the B break positions, so

    p(l)<=max(1,Bl).                                 (2)

An ordinary-source bound making B sufficiently small would strengthen
the language estimate. None is proved here. The rational controls in
the evidence have B=11,7,36,8,12,8,11 at respective expanded periods
12,12,39,12,12,12,12. Real closure and rank rotation alone therefore
do not supply a small-break premise. These finitely many examples do
not prove that every ternary decoration has a closed realization.

## The signed gap cycle is an induced permutation

Write v_0<...<v_(n-1), a=n-c and g_i=v_(i+1)-v_i, 0<=i<n-1.
Let beta_i and gamma_i be the up and down carries. The exact equations are

    8 g_(i+c)=9g_i+beta_(i+1)-beta_i             (i<a-1),
    32 g_(i+c-n)=27g_i+gamma_(i+1)-gamma_i       (i>=a),
    256 g_(c-1)=243g_(a-1)+9gamma_a-27beta_(a-1)
                            +32beta_0-8gamma_(n-1).  (3)

The successor is i+c mod n except that a-1 goes to c-1. It is
the first-return permutation of the n-rank rotation after deleting
rank n-1, hence one cycle on n-1 gaps. Its multiplier remains
3^K/2^A_tot. The evidence checks all equations on seven exact rational
cycles, without rounding or scaling away their denominators.

The proposed inference that increasing gaps would give another rank
rotation is false. Even if gaps were strictly increasing in their
original indices, the successor shifts modulo n-1 would be c, c-1,
and 2c-1. At n=12,c=5 these are 5,4,9. This is a failure of that
combinatorial inference, not a Collatz countercycle. The n=39 rational
control has twenty distinct gap-rank shifts.

The forcing terms in (3) are signed. Their cyclic sum is not a new
positive unit-forcing equation. A purported smoothing assumption
m much larger than n^3 is also unproved; a lower bound of order
n^2.7 would not imply it. Closing (3) produces a sum of powers of
two and three with bounded signed coefficients at label changes.
With B of order n, this is not a short sum, and no decreasing
conductor or carry norm follows here.

The repaired problem is to use the induced three-piece permutation and
the signed carry differences together with one ordinary source, or to
find a stronger full-language argument. It cannot be repaired by
repeating the invalid rank-rotation inference. All these questions
remain below the still-open whole cycle target in scope, without an
independently confirmed strictly weaker keystone classification.
