---
name: theory/models_computation/L11905_periodic_modular_source_price/_proof
desc: "Exact periodic affine transport and the near-period modulus-mass price, with its norm model preserved."
tags: []
sources: []
created: 2026-10-30T05:31:31Z
updated: 2026-10-30T05:31:31Z
---

# theory/models_computation/L11905_periodic_modular_source_price/_proof

This proves [[theory/models_computation/L11905_periodic_modular_source_price/_index|L11905]].
Put r=9/8, q=9^p-8^p and

$$
K_t=\sum_{j=0}^{p-1}e_{t+j}9^{p-1-j}8^j.
$$

Periodicity gives9K_t-8K_(t+1)=q e_t, and binarity gives0<=K_t<=q.
For one positive ordinary native source following N digits,

$$
8^N(qg_N+K_N)=9^N(qg_0+K_0).
$$

All terms are integers and9 is coprime to8. Thus8^N divides the
positive integer qg_0+K_0, whence

$$
g_0\ge\frac{8^N-K_0}{q}\ge\frac{8^N}{q}-1.
$$

This is a lower bound on every ordinary follower of the fixed word;
it makes no new CRT choice. At a later starting time it is a bound on
that later source, and any pullback must retain the original affine
correction.

For N=m+n, positivity gives F>=r^(n-1)g_0/8. From
[[theory/models_computation/L11901_binary_modular_kernel_obstructions/_index|L11901's boundary-mass bound]],
||c||_1>=||(x-1)c||_1/2>=8^h for every nonzero kernel vector.
Combining these inequalities, first using F>0, yields

$$
\frac{\|c\|_1F}{8^m}\ge
8^h\left[\frac{9^{n-1}}{9^p-8^p}
-\frac{r^{n-1}}{8^{m+1}}\right].
$$

For d=6h+1, pairing the binomial coefficients of this odd integer
gives D_h=2^(6h)-1=m. Then p=2m+1 and n=p-1. The first bracketed
term is greater than1/81. At odd p=5 the second term is
729/262144<1/162; increasing p by two multiplies it by81/512<1.
It remains below1/162 for all odd p>=5. The bracket is therefore
strictly greater than1/162. For h>=3, 8^h/162>1, proving the
failure of every strict l1-times-maximum affordability bill in the
stated family.

The conclusion is specific to that norm envelope. A boundary-mass
bound does not supply an equal sup-norm bound, and an exact weighted
sum can be smaller than l1(c)F. Those other bills are not excluded by
this argument. The positive autocorrelation filter of L11902 provides
a separate, differently scoped charge.

The proof is author-recorded. The exact evidence checks every phase
of the period identity at d7,h1; d8,h1; d9,h2, preserves one native
original in each transport comparison, and checks the rational p=5
base inequality and81/512 induction factor. The infinite h>=3
conclusion follows from the displayed argument, not enumeration of
its exponentially long periods. No all-word or all-original coverage
theorem is supplied.
