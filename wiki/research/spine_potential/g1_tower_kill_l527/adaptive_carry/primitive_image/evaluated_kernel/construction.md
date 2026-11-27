---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/construction
desc: "Exact complete signed cancellation and original-source identity for the fixed-word tests."
tags: []
sources: []
created: 2026-10-27T21:00:00Z
updated: 2026-10-27T21:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/construction

***

For the shortcut map $T(x)=(3x+1)/2$ on odd integers and
$T(x)=x/2$ on even integers, consider a formal word with
$d_i\ge1$ consecutive odd steps followed by one even step.
At the start of its $i$-th block write $x_i=2^{d_i}m_i-1$.
The complete block identity is

$$
2^{d_{i+1}+1}m_{i+1}=3^{d_i}m_i+1.
$$

With $\alpha_i=-3^{d_i}m_i$ and $q=2/3$, it becomes

$$
\alpha_i=1+2q^{d_{i+1}}\alpha_{i+1}.
$$

Every tail source is a two-adic integer. The product multiplying
the $k$-th tail has valuation $k+\sum_{j=1}^kd_{i+j}$,
which tends to infinity. Iteration therefore gives the exact
two-adic identity

$$
\alpha_i=\sum_{k\ge0}2^kq^{\sum_{j=1}^kd_{i+j}}.
$$

At an anchor $i=a$ of depth $D=d_a$, put

$$
z=2q^D,\qquad e_k=\sum_{j=1}^kd_{a+j}-kD,\qquad
f_k=q^{e_k},\qquad F(X)=\sum_{k\ge0}f_kX^k.
$$

Then $F(z)=\alpha_a$. Even when the burst exponents $e_k$
are not increasing, the evaluated original series still converges
two-adically by the preceding product formula. No term is discarded
and no later integer is substituted for the original source.

Let $B(X)=\sum_{i=0}^Nb_iX^i$ have integer coefficients and
impose all contacts

$$
\sum_{i=0}^Nb_i f_{k-i}=0,\qquad N+1\le k\le N+c.
$$

Write $A_B=[BF]_{\le N}$. The complete signed cancellation is

$$
B(z)F(z)-A_B(z)
 =\sum_{k\ge N+c+1}[BF]_k z^k.
$$

Each coefficient and every contact is retained. The integer kernel
is saturated because it is the kernel of rational linear equations
on $\mathbb Z^{N+1}$. Its evaluated image is the object in
[[theory/g1_tower/L3221_evaluated_contact_image_ideal/_index|L3221's ideal identity]].
The dimension left after the contacts, not a single normalized
diagonal polynomial, determines the available directions.

For the entire original prefix $x_a=(a_0M+b_0)/2^t$,
$a_0=3^O$, the same source is
$\alpha_a=-3^D(x_a+1)/2^D$.
[[theory/g1_tower/L3224_odd_saturated_primitive_images/_index|L3224 pulls every evaluated direction to that original $M$ and accounts for its full gcd]].
The finite verifier independently reconstructs the affine shortcut
numerator from the original word to check the resulting valuation.

This one-even-step grammar is the domain of the fixed-word tests.
It is not arbitrary H1. For that extension every intervening even
and odd step and the full positive toll must enter the complete
grouped source identity; the occurrence and primitive-height
estimates must then hold on those same groups.
