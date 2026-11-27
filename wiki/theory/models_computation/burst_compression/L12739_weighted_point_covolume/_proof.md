---
name: theory/models_computation/burst_compression/L12739_weighted_point_covolume/_proof
title: "A uniform quadratic covolume bound for evaluated profiles \u2014 argument"
desc: "Exact argument, qualifications and finite evidence for the stated proposition."
tags: []
sources: []
created: 2026-10-30T01:34:00Z
updated: 2026-10-30T01:34:00Z
---

# A uniform quadratic covolume bound for evaluated profiles — argument

***

Use the [statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/profile_sections/conventions|the complete profile conventions]].

Let D=diag(h^(-w_k)) and I be the gcd of the maximal minors of A.
Cauchy--Binet for complementary primitive minors gives

    covol(Lambda D)=det(D)*sqrt(det(A D^(-2) A^T))/I.

For k=2a and k=2a+1, the two successive increments of o_k+Phi(i-k)
are a-i+1 minus their respective bits. Its minimum is at k=2i.
The corresponding increments of s_k+Phi(i-k) are n-a-i minus their
bits, so its maximum is at k=2(n-i). Hence

    m_i=o_(2i)+Phi(-i), g_i=s_(2(n-i))+Phi(3i-2n).

Also sum_k w_k=2(n^3-n)/3. Substitution cancels the quadratic terms and gives

    sigma=sum_i(g_i-m_i)-sum_k w_k
         =sum_(i=1)^n(C_(6n+3i)-C_(8n-i)).

Reorder the lower indices increasingly as 7n+i-1. The difference of the
paired indices is 2i-n+1. Since C has increments in {0,1}, summing its
positive and negative parts yields the stated exact bounds for sigma.

Furthermore A diag(h^w_k)=diag(h^(g_i-m_i)) B. The coarea identity
therefore gives the asserted exact covolume formula. If d=k-2i,
subtracting the quadratic lower profiles and allowing at most |d| bit
increments gives

    o_k+Phi(i-k)-m_i>=floor((|d|-1)^2/4).

Consequently each row of B has squared norm at most

    1+2 sum_(r>=1) q^(2 floor((r-1)^2/4))
       <=3+2/(1-q^2)=C_q^2.

Here floor((r-1)^2/4)>=r-2 for r>=2. Hadamard proves the bound.
The exact evidence checks all extrema, the coarea identity with its full
index, and the rational row-norm inequalities. The complete order-four
binary census attains sigma=-1 and sigma=9. A small covolume is not
a bound on the last original-useful minimum.
