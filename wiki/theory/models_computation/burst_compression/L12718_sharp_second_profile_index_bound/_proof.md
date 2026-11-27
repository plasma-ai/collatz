---
name: theory/models_computation/burst_compression/L12718_sharp_second_profile_index_bound/_proof
title: "A sharp balance bound for the second profile index \u2014 argument"
desc: "The exact binary endpoint weights bound the second shifted index without pricing an original image."
tags: []
sources: []
created: 2026-10-29T19:15:00Z
updated: 2026-10-29T19:15:00Z
---

# A sharp balance bound for the second profile index — argument

***

Use the [statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/conventions|the literal fixed-word profile conventions]].

For large integer t the coefficient system has

    N=sum_k(s_k+t-o_k+1)

variables. Equation family i occupies at most

    max_k(s_k+Phi(i-k))+t-min_k(o_k+Phi(i-k))+1

rows. There are at least n-1 independent dependencies among these rows:
the sum of every family's coefficient equations is the same functional
sum_k R_k(1). Subtract the first family sum from each other family sum.
The equation families are disjoint nonempty sets of labels, so these
n-1 relations on the row labels are independent. Thus

    dim B_t >= (n+1)(t+1)-S_0,
    S_0=sum_i(max_k(s_k+Phi(i-k))-min_k(o_k+Phi(i-k)))
        -sum_k(s_k-o_k)-(n-1).

Comparing with dim B_t=sum_i max(0,t-mu_i+1) gives sum mu_i<=S_0.

[[theory/models_computation/burst_compression/L12107_unimodular_profile_boundary_charts/_index|L12107]] gives the exact extrema: k=2i at the lower boundary
and k=2(n-i) at the upper boundary. For the zero word the two span
sums cancel and S_0=1-n. The word-dependent difference is therefore

    S_0=1-n+sum_(i=1)^n(C_(6n+3i)-C_(8n-i)).

Sort the second endpoints as q_i=7n+i-1, and put p_i=6n+3i.
Then p_i-q_i=2i-n+1. The intervals with p_i<q_i lie to the left of
those with p_i>q_i. Hence the positive coefficient weight of the binary
bits is sum_i max(2i-n+1,0)=floor((n+2)^2/4), and the negative weight
is -floor((n-2)^2/4). Choosing exactly the positive or negative weight
bits proves both bounds and their sharpness.

A nonzero kernel row has at least two nonzero coordinates: one monomial
column alone cannot cancel. The second largest value of s_k-o_k is
floor((n^2-1)/2), so mu_1>=-floor((n^2-1)/2). Since the remaining n
indices are at least mu_2,

    n mu_2 <= sum_i mu_i-mu_1
            <= floor(n^2/4)+2+floor((n^2-1)/2).

Taking the integer part proves the claim. The point-evaluation increment
can detect this index, but neither it nor the sum bound controls which
original image is useful or how large its integral preimage is.
