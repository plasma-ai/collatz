---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/reciprocal_products
desc: Alternating reciprocal products cancel all joining banks, while their residual and relative scalar retain the full toll price.
tags: []
sources: []
created: 2026-10-28T08:12:46Z
updated: 2026-10-28T08:12:46Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/reciprocal_products

These are author-recorded arguments and finite controls, with no independent
review or tier promotion. The [entry point](evidence/_index.md) recomputes every
stated finite domain using exact integer and rational arithmetic. It does not
prove an infinite path exclusion or an unspecified theorem constant.

Use U_i,t_i,N_i,S_i from [the complete drift identity](drift.md).
For each prefix define B_k=3^S_k(U_k-M), a positive integer prime to six.

## Exact products and their full primitive prices

Keep the entire original source in R_i=1/U_i. Define

```text
Delta_i=R_i-R_(i+1)
       =3^{S_i} C_i/(2^{N_(i+1)}m_i m_(i+1))>0.
```

The ordinary product has exact outside denominator

```text
D_out = B_banks/gcd(B_banks,product C_i),
B_banks=M*m_k*product_(0<i<k) m_i^2.            (P3)
```

No independent-prime assumption or product-of-denominators surrogate
is used in (P3). On the retained source-one 256-edge control its
outside denominator has log height approximately 1,470,985, while N=10,769.
Collapsing this product to one coordinate does not erase that price.

Repair the repeated-bank price by an alternating product. For even k put

```text
A_k=product_(i<k) t_i^{(-1)^i},
F_k=product_(i<k) Delta_i^{(-1)^i}.
```

All internal banks cancel, giving exactly

```text
F_k=A_k U_k/M,
A_k=3^{sum_odd D_i} C_even /
                    (2^{sum_even K_i} C_odd),
F_k=2^{sum_odd K_i} C_even*m_k /
                    (3^{sum_even D_i} C_odd*M). (P4)
```

Here C_even and C_odd are the products of their stated original tolls.
Their common outside content is removed before a height is reported.
This repair works: it reduces the scalar height to O(N) on the tested
floor path and removes EVERY joining bank. At the 256-edge endpoint
h(F_k)=approximately 15,102 and h(A_k)=approximately 12,194. It is not a zero-image syzygy.

The source-sensitive comparison nevertheless restores the full toll:

```text
F_k/A_k-1=(U_k-M)/M=B_k/(3^{S_k}M).
```

Write C_even=g_c E, C_odd=g_c O with gcd(E,O)=1. The rational
residual F_k-A_k is

```text
E B_k/(2^{sum_even K_i}3^{sum_even D_i}O M).
```

Let b_out be the outside part of its reduced numerator. Since B_k is
prime to six, exact cancellation can remove at most the factor O M:

```text
b_out * O * M >= B_k,   H(A_k)>=O.
```

For the fixed source let theta=(U_1-M)/U_1>0. Positivity yields
B_k>=(theta)2^{N_k}m_k. Consequently

```text
h(A_k)+log b_out
   >=N_k+log m_k-log M+log theta.               (P5)
```

This prices the fully reduced residual together with its relative
scalar; dropping either price is invalid. It does not bound every
possible signed aggregate. For the exact product construction, even
the coefficient one in L3784 has no uncharged linear saving.

There is also an exact scope statement. Treat the original source as
a variable z and the word shadows Q_i=U_i-M as fixed distinct rationals.
In product Delta_i(z)^{w_i}, the pole exponent at an internal -Q_i is
-(w_(i-1)+w_i). Cancelling all internal poles as rational FUNCTIONS
therefore forces w_i=(-1)^i w_0. Thus these complete-cancellation
monomials are powers of the alternating construction. Cancellation
of numerical prime factors at a particular M is not covered by this
rational-function classification; (P5) already pays that cancellation
for the displayed residual. More general sums remain outside it.

A second repair uses cross-ratios of four distinct R values. It removes
all banks, but also removes the original source:

```text
((R_a-R_b)(R_c-R_d))/((R_a-R_c)(R_b-R_d))
  =((Q_b-Q_a)(Q_d-Q_c))/((Q_c-Q_a)(Q_d-Q_b)).    (P6)
```

The associated positive three-term identity is just the identity for
four ordered Q values. Exact full-prefix source lifts preserve (P6).
This identity alone supplies no fixed-integer condition. It is not a
claim that every use of cross-ratios must fail.
