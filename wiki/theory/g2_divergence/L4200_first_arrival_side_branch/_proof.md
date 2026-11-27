---
name: theory/g2_divergence/L4200_first_arrival_side_branch/_proof
desc: Proof by the unique first intersection of a positive orbit with an injective ray.
tags: []
sources: []
created: 2026-10-26T05:40:00Z
updated: 2026-10-26T05:40:20Z
---

# theory/g2_divergence/L4200_first_arrival_side_branch/_proof

***

The notation and quantifiers are those of
[[theory/g2_divergence/L4200_first_arrival_side_branch/_index|L4200]].
Every positive y has the even predecessor 2y. It has an odd predecessor
exactly when y is 2 modulo 3, in which case that predecessor is
`(2y-1)/3`, a positive odd integer. These are all predecessors.

Let R be the injective ray `{y_k:k>=0}`. A defined r_k is not in R:
if r_k=y_i, applying T gives y_k=y_(i+1), so injectivity implies
i=k-1; that contradicts r_k being the other predecessor.

For any m in the coalescence class, choose its earliest forward time a
at which T^a(m) lies in R, and write that point uniquely as y_k.
If k=0, then m is in B(n). If k>0 and a=0, m is a strict forward
ray point. If k>0 and a>0, its preceding value w=T^(a-1)(m) is not
in R. In particular w differs from y_(k-1), so w is precisely r_k
and m is in B(r_k). Conversely, every listed set coalesces with n.

For disjointness, a strict forward ray point cannot reach n again or
leave R to reach any r_k. An element of B(n) cannot first meet R at
y_j with j>0, because y_j never reaches n. An element of B(r_k)
first meets R at y_k: an earlier intersection would keep its entire
later orbit in R, whereas r_k is outside R. Thus elements of different
side basins have different first intersections. All listed sets are
pairwise disjoint. The strict forward ray is essential to the identity;
its points are not ancestors of n or of any side root.

For the final assertion injectivity is unnecessary. If m<n and
T^a(m)=y_K>=n, then a>0. Its predecessor w lies in U_n. By the
minimality of K, y_(K-1) does not lie in U_n, so w differs from
y_(K-1). The complete predecessor list therefore makes w=r_K.
This proves both existence of r_K and its membership in U_n for every
smaller-start path. It proves no existence of K itself.

Only positive ordinary integers, their exact parity guards, and
deterministic forward iteration are used. The result does not apply an
ordering to two-adic seeds or infer membership from residue information.
