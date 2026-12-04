---
name: theory/models_computation/L9262_normal_index_source_certificate
title: "Canonical source certificates at normal Hankel indices"
desc: "A primitive digit-minor relation has nonzero source value at each normal index; quantitative supply along an unbounded subsequence excludes a fixed ordinary source."
tags: []
sources: []
id: L9262
statement: "Let p>q>=2 be coprime, A>=1 an integer, rho=p/q, and suppose one infinite sequence of positive ordinary integers satisfies q b_(i+1)=p b_i+(p-q)eps_i with eps_i in {0,...,A}. Put w_i=b_i+eps_i and D_r=det(w_(i+j))_(0<=i,j<r). Then D_r is nonzero at unbounded indices r. At each such r, the matrix M^-_r=(eps_(i+j)-eps_i)_(1<=j<r,0<=i<r) has rank r-1. Let c_i=(-1)^i det(M^-_r with column i deleted), g_r=gcd_i c_i>0, and f_r=sum_i (c_i/g_r)X^i. Then f_r spans its integer kernel, N_r=sum_i f_(r,i)w_i=D_r/g_r is nonzero and divisible by q^r. Writing H_r=||f_r||_1 and G_r=f_r(rho), one has q^r<=(b_0+A)|G_r|+A H_r rho^(-r). Hence no such source can satisfy |G_r|/q^r->0 and H_r/p^r->0 along an unbounded subsequence of its normal indices. In particular H_r<=C^r on such a subsequence, with 1<C<q^2/p, suffices for exclusion. Also no such source can have two independent degree-at-most-m polynomials with m zero source shifts for every sufficiently large m."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T22:15:00Z
updated: 2026-10-28T22:24:28Z
---

# Canonical source certificates at normal Hankel indices

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9262_normal_index_source_certificate/_proof|_proof]]: Eventual Hankel singularity forces periodic digits; primitive maximal minors then give a nonzero q-power-divisible certificate at every normal index.

***

## Statement

Let p>q>=2 be coprime, A>=1 an integer, rho=p/q, and suppose one infinite sequence of
positive ordinary integers satisfies q b_(i+1)=p b_i+(p-q)eps_i with eps_i in {0,...,A}.
Put w_i=b_i+eps_i and D_r=det(w_(i+j))_(0<=i,j<r). Then D_r is nonzero at unbounded
indices r. At each such r, the matrix M^-_r=(eps_(i+j)-eps_i)_(1<=j<r,0<=i<r) has rank
r-1. Let c_i=(-1)^i det(M^-_r with column i deleted), g_r=gcd_i c_i>0, and f_r=sum_i
(c_i/g_r)X^i. Then f_r spans its integer kernel, N_r=sum_i f_(r,i)w_i=D_r/g_r is nonzero
and divisible by q^r. Writing H_r=||f_r||_1 and G_r=f_r(rho), one has
q^r<=(b_0+A)|G_r|+A H_r rho^(-r). Hence no such source can satisfy |G_r|/q^r->0 and
H_r/p^r->0 along an unbounded subsequence of its normal indices. In particular H_r<=C^r
on such a subsequence, with 1<C<q^2/p, suffices for exclusion. Also no such source can
have two independent degree-at-most-m polynomials with m zero source shifts for every
sufficiently large m.

A normal index means D_r!=0. All windows begin at zero of the same source.
The empty determinant at r=1 is one. A polynomial has m zero source
shifts when sum_i f_i w_(i+j)=0 for every 0<=j<m.

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md) gives
the first-discrepancy determinant identity, unbounded normal indices,
the complete primitive-minor quotient and the conditional exclusions.
No independent examination or formal verification is asserted.

For the binary block problem take p=243, q=128, A=1,
b_j=115v_j-9 and w_j=128(v_(j+1)-v_j). The theorem requires a height or
evaluation estimate on an unbounded subsequence; it does not supply it.
The alternative using two relations at every large scale needs no
separate common-factor classification or freezing hypothesis. It still
needs uniform supply. These are conditional consumers for
[[theory/models_computation/L9252_binary_block_positive_exclusion/_index|the open positive binary-block exclusion]],
not a proof of it or of universal original-preserving capture.

The [[research/cofactor_approximation/kernel_selection/width_repair/normal_indices/_index|supplier analysis]]
records the available determinant bound, the failed generic content
inference, an exact counterexample to an unrestricted 4^r primitive-height
bound, and the remaining estimate. Its
[evidence entry point](../../../research/cofactor_approximation/kernel_selection/width_repair/normal_indices/evidence/main.py)
checks exact finite ordinary sources and infinite ordinary ternary controls.
Finite residue representatives are not substituted for an infinite source.

## Roadmap

The stated conditional theorem is proved at author scope. Its uniform
supplier remains an explicit open input in the linked research.
