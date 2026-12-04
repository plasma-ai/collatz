---
name: theory/spine_potential/L10506_ge_source_pencil/_proof
title: "The finite source pencil and its base locus \u2014 proof"
desc: "Exact source evaluation, residual-kernel quotient and Wronskian identities, with a qualitative two-scalar sign certificate."
tags: []
sources: []
created: 2026-10-28T22:50:00Z
updated: 2026-10-28T22:50:00Z
---

# The finite source pencil and its base locus — proof

***

Write $\rho=p/q$, $\sigma=q/p$, and declare the same degree $d$ for
every compared form, including trailing zero coefficients.
Iteration of the affine recurrence gives

$$
q^i y_i=p^i y_0+R\sum_{k<i}p^{i-1-k}q^k e_k.
$$

Multiply by $c_iq^{d-i}$ and sum to obtain the stated pencil identity.
For $F(z)=\sum e_jz^j$, direct coefficient comparison gives

$$
B F-A=z^d\sum_{j\ge0}r_j(P)z^j,
\qquad N=p^dB(\sigma),\quad S=p^{d-1}A(\sigma).
$$

Only the stated prefix is needed for the vanishing coefficients.
An arbitrary continuation can be used for this formal identity.

If $N=0$, the primitive linear factor $qX-p$ divides $P$ in
$\mathbb Z[X]$: division over $\mathbb Q$ followed by Gauss's lemma
gives an integral quotient $Q$. The recurrence now gives
$Y_0(P)=Rr_0(Q)$, hence $S=q^d r_0(Q)$. Also

$$
r_j(P)=q r_{j+1}(Q)-p r_j(Q).
$$

Thus $N=S=0$ and $P\in K_{d,s}$ are equivalent to
$Q\in K_{d-1,s+1}$. Conversely every such quotient gives a base form.
Under the stated two full-row-rank hypotheses, the respective kernel
dimensions are $d+1-s$ and $d-s-1$. The image therefore has dimension two.

For two fitted forms, subtract the two products involving $F$.
This makes $B_1A_2-B_2A_1$ divisible by $z^{d+s}$. Its degree is
at most $2d-1$, so the quotient has degree at most $d-s-1$.
Evaluation at $\sigma$ proves the Wronskian identity. For $d>s$,
$p^{d-s-1}W(q/p)$ is an integer, so

$$
q^{d+s}\mid N_1S_2-N_2S_1.
$$

When $d\le s$, the polynomial numerator itself is zero; no negative
degree denominator estimate is intended.

Choose two integral kernel points with determinant $\Delta\ne0$.
The integral form $S_2P_1-S_1P_2$ has image $(\Delta,0)$.
Orient it to make its first coordinate positive; dividing its actual
coefficient content is optional and preserves the signs. The pencil
then shows $Y_0>0$ for a positive ordinary source. More generally,
$N>0,S\ge0$ suffices. The construction gives no coefficient bound.

At a leading normal Hankel index $r\ge2$, the choice $s=r-1,d=2s$
satisfies the two rank hypotheses: each required matrix contains
the relevant independent rows of the leading $r$-square block.
[[theory/spine_potential/L10501_binary_normal_hankel_indices/_index|The normal-index theorem]]
therefore supplies unbounded qualitative sign-cone windows on an
aperiodic binary word. It does not bound a primitive lift in the cone.
