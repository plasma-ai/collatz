---
name: theory/g2_divergence/L4958_p5_matching_path_consumer/_proof
title: "Proof: the matching-path consumer"
desc: |
  L4958: Complete cylinder word bounds and exact weighted iteration yield
  the conditional sublinear selected count with an explicit entropy margin.
tags: []
sources: []
created: 2026-10-27T12:10:00Z
updated: 2026-10-27T12:10:00Z
---

# Proof: the matching-path consumer

***

Use the conventions of [[theory/g2_divergence/L4958_p5_matching_path_consumer/_index|the statement]].
All complete affine cylinders and real band guards remain in the sets.

## Elementary word bounds

Let theta>1 solve theta^4=theta+1 and phi>1 solve phi^3=phi+1.
Future words have shortcut costs 3,4 and stop at their first total
J>=b+1. Assign a branch of cost d+1 weight theta^(-(d+1)).
Since theta^(-3)+theta^(-4)=1, the sum of weights of these stopping
words is one. Each has J<=b+4, so there are at most theta^(b+4)
words. Each has two possible terminal depths, and its binary cylinder
modulus 2^(J+d_terminal+1) exceeds the real band width. Thus

```text
|F_b| <= 2 theta^(b+4).
```

Past words have odd costs 2,3 and stop at their first K>=K_b. Their
weights phi^(-K) again sum to one. The overshoot is at most two,
and 3^K>2^(b+1), so each ternary cylinder contains at most one band
integer. Positive-endpoint and current-depth filters, and deduplication,
can only decrease the count. Therefore

```text
|P_b| <= phi^(K_b+2),
M_B=sum_(b=3)^B |F_b||P_b|=O(2^(alpha B)),
alpha=log_2(theta)+log_3(phi).
```

For example, the following exact rational comparisons give the needed
margin:

```text
theta<11/9,   11^10<8*9^10,
phi<4/3,      4^15<3^19,
alpha<3/10+4/15=17/30.
```

The root comparisons follow by substituting 11/9 into x^4-x-1 and
4/3 into x^3-x-1, both strictly increasing for x>=1. This is an
upper bound only; no exponential lower bound or residue independence is
used.

## Weighted refinement

By definition of e_j,

```text
mu_B(m_(j+1)) <= rho_(p_j) mu_B(m_j)+e_j.
```

Iteration gives the product of the rho factors times mu_B(4), plus
E_B. There are at most M_B^3 ordered triples initially, and L4957
identifies the terminal matching count with C3_B. The exact comparisons

```text
19^4=130321<2^17=131072,
7^4=2401>3^7=2187
```

show rho_p<=p^(-7/4). Hence

```text
(product_j rho_(p_j)) mu_B(4)
 <= (m_T/4)^(-7/4) M_B^3
 <= C_0 2^(-B/20).
```

The constant absorbs the starting factor 4 and the endpoint factor
2^(B-1), and is independent of B, the path and its toll. This proves
the weighted inequality. If e_j<=A B^2, then rho_p<=19/64 gives

```text
E_B <= A B^2 sum_(h>=0)(19/64)^h=(64/45)A B^2.
```

For S_B>=3, (S_B-2)^3<=(S_B)_3<=C3_B by L4957; for smaller
S_B the bound S_B<=2+C3_B^(1/3) is immediate. The claimed sublinear
counts follow. L1016 says that an infinite positive P5 orbit from one
fixed source gives S_B>=B-O(1), which contradicts either sublinear
bound. The same argument works if the hypotheses hold only for all
sufficiently large B.

## Binary sufficient condition and optional starting cut

At m=2^k, the bound W2<=mu_B(m)/16+A_binary B^2 implies

```text
mu_B(2m)<=(19/64)mu_B(m)+(3/4)A_binary B^2.
```

Thus the all-binary path suffices, with A=3A_binary/4. Direct iteration
also gives C3_B<=(19/64)^(B-3)M_B^3+(16/15)A_binary B^2.
The binary estimate is an open supplier, not a conclusion of this proof.

One may instead start at m_0=2^max(2,floor(B/40)). The trivial
initial bound M_B^3 and the same product estimate give a damped term
O(2^(-B/160)) for large B, since 17/10-(7/4)(39/40)=-1/160.
Consequently a proof using that start need not control the first B/40
normalized binary digits. It still needs the later weighted estimate.

## Why the arithmetic hypothesis cannot be removed

For N distinct selected zero edges, all modular matching counts equal
(N)_3. Their positive-defect budget is exactly
(1-product rho_(p_j))(N)_3, so adaptive refinement does not erase
their cubic contribution. Signed cycles also survive the combinatorial
identities. A single repeated cycle value is one ordinary vertex and
does not furnish the growing-band occupancy premise.

The quinary controls do not inherit either the proposed ternary carry
bound or L1016's dyadic occupancy argument: their block multipliers
25/8 and 125/16 allow band skipping. The argument uses actual integer
histories through the complete sets, real translation range and one fixed
positive source. Neither a family of words nor a density supplies these
obligations. Unrestricted H2 has a separate uniform-in-time rooted
supplier; the P5 word bound above does not establish it. ∎
