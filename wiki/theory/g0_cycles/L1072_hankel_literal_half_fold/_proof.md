---
name: theory/g0_cycles/L1072_hankel_literal_half_fold/_proof
desc: "A constant-forcing Hankel system constructs literal half words; its determinant is a cycle-polynomial resultant, with an explicit conditional integrality test. Argument and scope."
tags: []
sources: []
created: 2026-10-25T01:09:27Z
updated: 2026-10-25T01:09:27Z
---

# theory/g0_cycles/L1072_hankel_literal_half_fold/_proof

***

Write $s=2^a$ and extend all source indices periodically. Then
$G_{j+t}=sG_j$. The transported row weights are
$\beta_{k,q}=\pi_q2^{E_{q+k}-E_q-V_k}$. Pairing $q$ and $q+t$
shows that their row sum is $2^{-V_k}(Hu)_k=1$ for $k<t$.
Consequently the source equations give

$$
2^{v_k}z_{k+1}=3z_k+1.
$$

At $k=t$, the weight of $x_{q+t}$ becomes $\pi_q2^{h_q}=\pi_{q+t}$,
and the weight of $x_q$ becomes $\pi_{q+t}2^{-h_q}=\pi_q$.
Thus the row closes, $z_t=z_0$, and the literal target equation gives
$z_0=\rho(v)/D$. Every rotation is positive because its numerator and
$D$ are positive. No positivity hypothesis on the weights is needed.

Let $J$ reverse the $t$ columns. The transpose of $HJ$ is the multiplication
matrix in the basis $1,X,\ldots,X^{t-1}$ of
$F(X)=\sum_{i<t}G_iX^{t-1-i}$ in $\mathbb Q[X]/(X^t-s)$.
Equivalently its eigenvalues are $F(\zeta)$ for $\zeta^t=s$.
At each such root, pairing the terms of $R_w$ gives

$$
R_w(\zeta)=\zeta^{2t-1}\sum_{j<2t}2^{E_j}\zeta^{-j}
=\zeta^{2t-1}\sum_{j<t}G_j\zeta^{-j}=sF(\zeta).
$$

Taking products and using $|\det J|=1$ proves the stated equality
of absolute values. This formula does not assert nonsingularity.
A repeated word may make the determinant zero; rational solvability
then remains a linear-system question.

Now use integrality of the same original orbit. The denominator of
$z_0=\sum\pi_qx_q$ divides the common weight denominator, while
$z_0=\rho(v)/D$ has denominator dividing the odd number $D$.
The stated coprimality makes $z_0$ integral. Since $D$ and $\rho(v)$
are odd, $z_0$ is odd. The rotation equation and invertibility of 2
modulo $D$ make every target rotation an odd integer, so every
displayed exponent is its exact valuation.

For a nontrivial positive integer source, every $x_q>1$ and
$2^{2a}=\prod_q(3+1/x_q)<4^{2t}$; hence $a<2t$.
A target passing through 1 would be the fixed odd cycle, with all
exponents 2 and total $2t$, a contradiction. The target has primitive
odd period at most $t$; the strict comparison with the source requires
a primitive source presentation. No claim of strict decrease from
displayed lengths of an arbitrary repeated word is made.

When $|h_j|$ is constant, the two weights at phases 0 and $t$ recover
[[theory/g0_cycles/L1071_constant_magnitude_half_sum_fold/_index|L1071's
constant-magnitude fold]]. For changing heights the missing input is
a solution with the required denominator structure, not rational
solvability alone. The positive integer and $+1$ assumptions enter
the denominator and nontriviality arguments; they are not substituted
by rational or sign-control orbits.
