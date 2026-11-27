---
name: theory/g2_divergence/L10276_pair_content_transport/_proof
title: Proof of transport and reset of original pair content
desc: Complete author argument with original-height costs and the precise scope of the obstruction.
tags: []
sources: []
created: 2026-10-28T04:45:00Z
updated: 2026-10-28T04:45:00Z
---

# Proof of transport and reset of original pair content

This is the complete author-recorded argument for [[theory/g2_divergence/L10276_pair_content_transport/_index|L10276]].

We use [[theory/g2_divergence/L4913_original_pair_content/_index|L4913's exact original content formula]].

## One fixed left endpoint

Any common divisor of $\gamma_{ij}(d)$ and $\gamma_{ik}(e)$
is prime to six and divides both $C_{ij}$ and $C_{ik}$.
The actual deposit composition is
$$
C_{ik}=3^{s_k-s_j}C_{ij}+2^{N_j-N_i}C_{jk}.
$$
Its dyadic coefficient is invertible modulo that common divisor, so the divisor divides $C_{jk}$. This argument includes each prime-power valuation. If $s_k-s_j=1$, the intervening deposit is a power of two, proving coprimality. A factor may return after several odd steps; permanent nonreturn is not asserted.

## Simultaneous odd advancement

The new original rows are
$$
F_i'=3F_i+2^{N_i},\qquad F_j'=3F_j+2^{N_j}.
$$
Taking the same weighted difference proves
$$
A'=3A,\qquad B'=3B+H_d,\qquad
H_d=2^{N_i+d_+}-2^{N_j+d_-}.                 \tag{1}
$$
The prime-to-six part of $\gcd(A,B)$ is exactly $\gamma$, and similarly for the new row. At every prime dividing $\gamma$, the factor three in $A'=3A$ is a unit. Thus (1) gives
$$
\gcd(\gamma,\gamma')=\gcd(\gamma,H_d)
 =\gcd(\gamma,2^{|k|}-1),\quad
k=d-(N_j-N_i).
$$
This includes $k=0$ by interpreting $\gcd(\gamma,0)=\gamma$.

To allow a different new weight $e$, let $g$ divide the old $\gamma(d)$ and the new $\gamma'(e)$. The two leading-coefficient congruences give
$2^d\equiv3^O\equiv2^e\pmod g$.
The old constant congruence is
$2^dC_i\equiv C_j\pmod g$.
Substituting these into the new constant congruence
$$
2^e(3C_i+2^{N_i})\equiv3C_j+2^{N_j}\pmod g
$$
yields $2^d\equiv2^{N_j-N_i}\pmod g$.
Therefore $g\mid2^{|k|}-1$, including the $k=0$ convention. This proves the retuning bound without assuming the old and new weights agree.

For $k\ne0$, $v_3(H_d)=\epsilon=v_3(2^{|k|}-1)$.
As $v_3(3B)\ge\rho+1>\epsilon$, (1) gives
$v_3(B')=\epsilon$. The new leading coefficient has valuation $s_i+1$, and $\epsilon<\rho+1\le s_i+1$, so $\rho'=\epsilon$.
For odd $k$, $\epsilon=0$. For even $k$,
$\epsilon=1+v_3(k)$, from $v_3(4^a-1)=1+v_3(a)$.

At $k=0$, $H_d=0$; both coefficients and the evaluation are multiplied by three. Dividing by their full gcd gives exactly the old primitive row, and hence the old quality whenever defined.

This proof permits subsequent halvings only insofar as they leave the displayed affine rows unchanged; the stated one-step version needs no such extension. These algebraic restrictions hold in corresponding forms for the native control maps. They do not imply that new content or a new useful distant pair cannot occur.
