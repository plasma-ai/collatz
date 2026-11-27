---
name: theory/g2_divergence/L4781_uniform_extra_place_price/_refutation
title: "An exact growing-dimensional interval-form counterfamily"
desc: "Geometric pulse relations produce an unbounded extra-place fee without large form coefficients; the formal source does not have the asserted literal code."
tags: []
sources: []
created: 2026-10-28T04:10:00Z
updated: 2026-10-28T04:10:00Z
---

# An exact growing-dimensional interval-form counterfamily

***

Use the zero baseline of L4778, with m=2k, N=20 and the formal code
epsilon=(1,0)^k. Set

    A=805*3^(20+5m),  I=2187*3^(5m),
    X_i=91080*128^(2i)*243^(m-1-2i),  0<=i<k,
    S_j=A+I+sum_(i<j) X_i,  0<=j<=k.

These are positive integer coordinates with the original source gap;
all their nonempty subsums are nonzero. Their common three-power is
3^7. The primitive height is H=A/3^7. The code is **not** the future of
Z_20: v_2(S_k)=3. This is a counterexample to a proposed general
product-to-price lemma, not an orbit counterexample or a refutation
of D12.

The last pulse has three-valuation seven, and every other coordinate
has at least that valuation. There is no other common prime since
gcd(805,2187)=1. Source dominance makes A/3^7 the primitive height.
Also A+I is divisible by sixteen, X_0 has two-valuation three,
and each later pulse has two-valuation at least seventeen.
This proves q_2=3 for every k, not just the finite test values.

At eleven, replace the coordinate forms by I, S_0, and the following
k interval-sum forms. For j=1,...,k choose h_j=1 when j<5, and
otherwise the largest number 5*11^e<=j; use S_j-S_(j-h_j).
In the basis (I,S_0,...,S_k), each new row has diagonal coefficient
one and its only other entry lies earlier. Both basis changes have
determinant of absolute value one. In the original coordinates the
interval rows have coefficients zero or one. No large form
coefficient has been concealed.

The exact arithmetic is

    ord_11(128/243)=10,
    v_11(243^10-128^10)=1,
    v_11(S_j-S_i)=1,                         5 does not divide j-i,
    v_11(S_j-S_i)=2+v_11((j-i)/5),           5 divides j-i,
    v_11(S_0)=1.

The difference of two partial sums is a geometric sum of the X_i;
the two displayed valuation cases follow from its ratio
(128/243)^2 and elementary lifting at eleven. The eleven-valuation
of the original coordinate product is k. Its replacement has
valuation k+J_k, where

    J_k=1+sum_(e>=0) max(0,k+1-5*11^e)
       =k log_11(k)+O(k).                              (P11)

Keeping the old forms at every other place gives the exact product

    7*2^(-3)*11^(-J_k)/H^(k+2).

Thus, for any fixed epsilon,c,C, the proposed general inference

    q_2+J_k log_2(11) <= epsilon log_2(H)+c k+C          (PX)

is false: its left side grows as k log_2(k), and the right side is
O(k). This remains false with exact power source, source dominance,
fixed places, coefficients of height one, and nonzero subsums.
It is not a contradiction to the fixed-dimension Subspace Theorem.

Exact vectors were checked at k=4,8,16,32,64,128. For larger k the
proved formula was evaluated without materializing enormous vectors.
At k=1000000 it gives J_k=5114227. The elementary inequalities
log_2(11)>3 and log_2(H)<10+2(20+10k) certify an excess greater
than 2342678 bits over (1/20)log_2(H)+12k. The asymptotic formula,
not this one finite excess, refutes an arbitrary constant C.

**Exact reason and repair.** These points have bank-only relations

    243^2 X_(i+1)-128^2 X_i=0.

An exception-aware theorem must first handle these relations and
charge the resulting coefficients. The apparent k log k bonus
cannot be counted again after their elimination. Their quotient is
a period-two geometric bank with denominator 243^2-128^2=42665.
The period-difference construction of L4778 performs this quotient
explicitly while retaining the power. This is a repair of this
particular exceptional branch, not a classification of all branches.
