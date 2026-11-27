---
name: theory/g1_tower/L3786_paid_h_separated_normal_form/_proof
desc: Paid separation of both phase meshes with a bounded original-source prefix and vanishing proportional cost on deep tails.
tags: []
sources: []
created: 2026-10-27T17:48:59Z
updated: 2026-10-27T17:48:59Z
---

# theory/g1_tower/L3786_paid_h_separated_normal_form/_proof

***

All logarithms are base two. Use the complete reset identity and toll bounds
from [[theory/g1_tower/L3780_original_source_normal_form/_index|L3780's positive integer construction]]:

```text
X_raw=2^K m_k=3^D M+sum_(i=0..k-1)t_i,
t_i=2^beta_i 3^alpha_i A_i,
A_i>=3^o_i,  A_i>=2^(G_i-1).
```

The stretches start and end with an even letter and include every shallow run.
Their positive odd tolls and strictly increasing beta_i imply that any
consecutive block [l,r] has binary valuation exactly beta_l.

## Toll merging

Start with singleton blocks and repeatedly merge adjacent blocks when
q_left-q_right<h. There are at most k-1 merges. Every created block has
q_[l,r]>=alpha_l-z(r-l). For a singleton this follows from A_l being an
integer. At a merge ending the left block at j, q_right>=q_left-z, so the
new valuation is at least alpha_l-z(j-l+1)>=alpha_l-z(r-l).
This includes ties and extra ternary cancellation.

For its primitive coefficient C_[l,r], replace q by the above lower bound.
After division by 2^beta_l 3^alpha_l and the complete toll product, the
i-th summand is bounded by

```text
product_(j=l..i-1) 2^(G_j+d_(j+1)) /
                       (3^(d_(j+1)+o_(j+1)) A_j)
 <= [2(2/3)^s]^(i-l).
```

Here A_j>=2^(G_j-1), o_(j+1)>=0, and the omitted toll factors are at
least one. Summation of the geometric series proves

```text
C_[l,r] <= 3^(z(r-l)) B_s product_(i=l..r) A_i.       (1)
```

If t_all blocks remain, multiply (1) over their disjoint ancestries to
obtain B_s^t_all 3^(z(k-t_all)) product A_i. The final phases decrease
by at least h. This is a coefficient normalization, not a loss theorem.

## Source absorption

Put w=v3(M), c=M/3^w and P=D+w. Absorb the first whole block whenever
the current source phase minus that block's phase is less than h. If j
blocks covering J raw resets are absorbed, their source phase is at least
P-zj, by the same valuation argument. The actual prefix remains

```text
2^q m_J=3^D_J M+E_J,   q=sum_(i<J)K_i,
v3(m_J)>=D_J+w-zj.
```

Ordinary positive integrality gives m_J>=3^(D_J+w-zj), also when the
exponent is negative. Let lambda_J=log(1+E_J/(3^D_J M)). In the
y=x+1 coordinate an even step contributes log(1+1/y), with y>=3.
There are at most q such steps. Consequently lambda_J<=(2-a)q and

```text
q <= log c+lambda_J+a z j,
(a-1)q <= log c+a z J,
out(m_J)<=c 2^(-(a-1)q) 3^(zJ).                     (2)
```

Since j<=J<=q/s, (2) proves gamma q<=log c and C_0=out(m_J)<=c.
Division of the whole row by 2^q retains every remaining complete block.
The first remaining binary phase is zero, all binary gaps are sums of
original K_i and hence at least s, and the source gap is at least h by
the stopping rule. If all blocks are absorbed, J=k and K=q. The unique
least binary valuation in any remaining tail gives the asserted valuations
of complete prefixes. Combining (1) with C_0<=c proves the product bound.

For R=K-log M-sum log A_i-epsilon log X_raw and
R'=N-sum log C_j-epsilon log(X_raw/2^q), this also gives

```text
R' >= R-(1-epsilon)q-(a z+log B_s)k.                (3)
```

The omitted log M-log c is nonnegative.

## A finite initial exception on a deep tail

Fix the original anchor once all subsequent depths are at least
s_*=max(2,h). If those depths tend to infinity, k=o(K). Choose S with
gamma_S=a-1-a z/S>0 and a finite L after which every d_(i+1)>=S.
For any absorbed prefix, J<=L+q/S. Equation (2) gives

```text
gamma_S q<=log c+a z L,
C_0<=c 3^(zL) 2^(-gamma_S q)<=c 3^(zL).             (4)
```

Thus both q and C_0 are bounded independently of the endpoint. Use (1)
with s_* to bound the remaining coefficient overhead by
(a z+log B_(s_*))k+O(1)=o(K). Equation (3), with the bounded change in
the source estimate, proves R'>=R-o(K). No source is replaced and no
new bank-dependent constant is introduced at each endpoint.

## Scope and controls

This is an author-recorded proof. The linked evidence checks forced merges,
source absorption and accumulated phase deficits, including the failure of
using the uncharged B_s bound at h>1. The finite-exception tests retain one
source across several prefixes. None constructs an infinite H1 integer.
The positive toll and positive integer bank arguments do not transfer to
negative tolls. Seed seven's source M=1 remains admissible; the theorem is
not applied past its next depth one when s>=2 is required.
