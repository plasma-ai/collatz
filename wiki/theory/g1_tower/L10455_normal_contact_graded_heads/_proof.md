---
name: theory/g1_tower/L10455_normal_contact_graded_heads/_proof
title: Proof of cofinal integral heads at the normal contact
desc: A full square normal matrix supplies scalar and polynomial-cofactor heads at contact twice the degree minus two; their price remains open.
created: 2026-10-29T01:55:00Z
updated: 2026-10-29T02:05:24Z
---

# Proof of cofinal integral heads at the normal contact

This proves [[theory/g1_tower/L10455_normal_contact_graded_heads/_index|L10455]] at author standing.
Use the cofinal nonsingular Hankel lemma proved in
[[theory/g1_tower/L10451_cofinal_integral_ternary_head/_index|L10451]].
Apply it over $\mathbb F_3$ to $c_{1+j}$; deleting finitely many
coefficients preserves nonrationality. At each supplied order $M$,
put $n=M+1$. On reversing columns, the nonsingular matrix
$(c_{1+r+t})_{0\leq r,t<M}$ is
$$
 (c_{l-a})_{n-1\leq l\leq2n-3,\ 0\leq a\leq n-2}.
$$
Its first row is the head. The remaining $M-1=n-2$ rows form the
cancellation matrix $D$. For
$q_a=(-1)^a\det D_{\widehat a}$, the vector $q$ is an exact
integer kernel vector and its head is the determinant of this full
square matrix, a ternary unit. This uses the full normal matrix,
not a fixed-ratio theorem at a varying endpoint.

Replace each $c_l$ by $c_l(u)$ in this construction. Laplace expansion
over $\mathbb Z[u]$ proves all cancellation equations identically.
The head specializes to the same unit determinant at $u=2$.
This establishes an exact formal lift at some finite cap.

For $P=[QF]_{<n}$, all terms of
$3^{n-1}P(2/3)$ except its top term are divisible by three, while
$3^{n-1}Q(2/3)$ is divisible by three because $\deg Q\leq n-2$.
Consequently the displayed value is congruent to
$-2^{n-1}[QF]_{n-1}$ modulo three, independently of $C$.

For the content extension, apply the same field lemma to $f_{h+j}$.
Put $M=n-h$, use columns $0\leq a<M$, and use rows
$n-1\leq l\leq2n-h-2$. The head for $F$ has valuation $\sigma$.
Every other contribution to $3^{n-1}P(2/3)$ has valuation at least
$\sigma+1$, whereas $3^{n-1}Q(2/3)$ is divisible by $3^h$.
The original integer value is therefore nonzero. This is a scalar
division by the entire fixed content; it grants no free division in
the formal variable $u$.

For literal coefficients whose largest even exponent used is $H$,
the polynomial cofactor cap is at most $(M-1)H$. For unit words its
fully paid norm is bounded by $M(M-1)!2^{(M-1)H}$, by determinant
expansion and the triangle inequality. For complete nonunit blocks,
multiply this upper bound by $(H+1)^{M-1}$. These bounds retain every
monomial and are generally too large for the source application.
They are not lower bounds on the best lift.

For tending-gap unit words, reduction modulo three has infinitely many
nonzero terms and unbounded zero gaps, hence is not eventually periodic.
A rational series over a finite field is eventually periodic by its
finite-state coefficient recurrence. Thus the hypothesis holds on
that class. It need not hold on all formal H1 words, as
[[theory/g1_tower/L10453_polynomial_primitive_h1_reduction/_index|the polynomial primitive-reduction example]]
demonstrates.
