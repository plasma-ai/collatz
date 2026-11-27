---
name: theory/g1_tower/pointwise_slack/L8837_subexponential_path_clocks/_proof
desc: |
  Complete author-recorded argument for L8837.
tags: []
sources: []
created: 2026-10-28T02:39:59Z
updated: 2026-10-28T02:39:59Z
---

# theory/g1_tower/pointwise_slack/L8837_subexponential_path_clocks/_proof

***

Write a=log2(3), theta=a-1 and rho=49/1000. The external premise is
[[../library/evertse_1984_sums_of_s_units/_index|Evertse's Theorem 2,
display (14), page 228]], over Q, S={infinity,2,3}, T={2}. For a
fixed number of positive integral coordinates y_l with gcd one and
at least one odd coordinate it implies, for every delta>0,

```text
v2(sum y_l) <= sum_l log2 out(y_l)
               +delta log2(max y_l)+c(number of coordinates,delta).
```

Indeed the product of a coordinate's absolute values over S is its
outside part, the largest dyadic norm is one, and all nonempty subsums
are positive. Taking logarithms of (14) gives the inequality. The
constant is finite at each fixed dimension, not uniformly controlled.

Apply this to a window [j,j+r), with its source term and r toll terms,
after division by their common gcd g. The first term is odd, the
last is prime to three, so g is prime to six. The outside product is
m_j times the r tolls divided by g^(r+1). The sum is
2^(B_(j+r)-B_j) m_(j+r)/g. Positivity bounds the largest coordinate
by the sum. Retaining g and then dropping its nonpositive contribution
gives

```text
log m_j+delta log m_(j+r)
 >=(rho-delta)(B_(j+r)-B_j)-c(r,delta).             (1)
```

Here the omitted gcd term would strengthen the lower bound; no bank
or positive cost was silently dropped. Put b=log M+c and use the
real envelope at both endpoints. For 0<delta<rho/a, (1) yields

```text
(rho-a*delta)(B_(j+r)-B_j)
 <=(1+delta)theta B_j+(1+delta)b+c(r,delta),
B_(j+r) <= Q_delta B_j+A_r,
Q_delta=1+(1+delta)theta/(rho-a*delta).
```

Q_delta is independent of r; A_r is finite separately for each fixed r.
Since B_j>=2j, eventually B_(j+r)<=(Q_delta+1)B_j. Iterate along each
of the r residue classes of j to obtain

```text
limsup_(j->infinity) log B_j/j <= log(Q_delta+1)/r.
```

This holds for every fixed positive integer r. Let r be arbitrarily
large after taking the limit. The limsup is zero; the liminf is
nonnegative. This proves the claim, with no effective onset asserted.

**Verification record.** Author deduction from the stated published
premise. Theorem 2's transcription and its induction are source
context, not a new independent source-proof verification. The statement
and display (14) were also checked against the printed page 228 of
the Numdam copy identified by the library card. No claim to have
verified the underlying Subspace Theorem is made.
