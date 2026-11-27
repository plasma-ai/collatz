---
name: theory/g1_tower/L3787_separated_loss_cycle_equivalence/_proof
desc: The separated loss bound is equivalent to a source-one bound, a bounded mean over positive generalized cycles, and a finite arithmetic potential.
tags: []
sources: []
created: 2026-10-27T17:48:59Z
updated: 2026-10-27T17:48:59Z
---

# theory/g1_tower/L3787_separated_loss_cycle_equivalence/_proof

***

All logarithms are base two. A separated row is

```text
X=2^N m=3^p_0 C_0+sum_(i=1..t)2^b_i 3^p_i C_i,
p_(i-1)-p_i>=h, b_1=0, b_(i+1)-b_i>=h,
b_(t+1)=N, C_i>0, gcd(C_i,6)=1,
v2(sum_(j=0..i)tau_j)=b_(i+1).
```

First remove the common final ternary phase p_t. This increases the
loss N-sum log C_i-epsilon log X and therefore suffices for an upper bound.
The prefix through toll i has ternary valuation exactly p_i, since its
last term uniquely has the least phase. Divide it by the coprime powers
2^b_(i+1)3^p_i to obtain an integer m_i prime to 6. With m_0=C_0,
D_i=p_(i-1)-p_i and K_i=b_(i+1)-b_i, successive prefixes give the edge
identity. Conversely composition of the edge identities gives that row
and all of its exact valuations. A zero-edge path may be included harmlessly.

## One paid entry reaches every source

Let k_h be least with 2^k_h>3^h. For every M prime to 6, prepend

```text
2^k_h M=3^h*1+C_*,   C_*=2^k_h M-3^h.
```

This is a legal positive edge, k_h>=h and C_* prime to 6. Since
C_*<2^k_h M, the extended loss satisfies

```text
R_ext-R=(1-epsilon)k_h+log M-log C_*>-epsilon k_h.
```

A source-one bound R_ext<=A(t+1)+B_1 therefore gives
R<=At+B_1+A+epsilon k_h, uniformly in M. This proves (ii)=>(i);
the reverse implication is immediate. Even a formulation with arbitrary
source-dependent slopes reduces to the same source-one case.

## One paid edge closes every path

Given endpoint m, let k be least with 2^k>3^h m and put
C=2^k-3^h m. This is a legal edge from m to one and
k<log m+h log 3+1. Its weight obeys

```text
e_close=(1-epsilon)k-log C+epsilon log m
 >epsilon(log m-k)>-epsilon(h log 3+1).             (1)
```

Along a path sum e=R+(1+epsilon)log M; on a cycle the bank logarithms
telescope. In particular a source-one path closes to a source-one cycle
with only one additional edge and at most the constant loss in (1).
A uniform cycle-mean upper bound A implies
R<=At+A+epsilon(h log 3+1) for every source-one path.

Conversely prepend the entry edge to any cycle based at M and repeat the
cycle r times. A source-one path bound, divided by r and followed by
r tending to infinity, bounds that cycle's mean by A. This proves the
equivalence of (i)-(iv). It also proves that a separate bound on losses
along paths before they close is unnecessary.

## Arithmetic potentials

If (v) holds, telescoping gives R<=At+Phi(M)-(1+epsilon)log M.
For the converse assume a source-one bound with slope A. Define Phi(m)
as the supremum of sum(e-A) over all finite paths starting at m, including
the empty path. It is nonnegative. Prepending the fixed entry edge bounds
this supremum by B_1-e_entry+A, so it is finite at every ordinary integer
m. Concatenation gives Phi(m)>=e-A+Phi(n), as required.

No formula or numerical bound for this supremum is supplied. In particular,
the potential equivalence does not prove it finite without the loss premise.
The entry and closing edges belong to the generalized class. They are not
operations on an actual Collatz orbit and never replace its original source.
The argument uses only elementary identities; its standing is author-recorded.
