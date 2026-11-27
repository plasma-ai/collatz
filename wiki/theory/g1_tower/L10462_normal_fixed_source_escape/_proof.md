---
name: theory/g1_tower/L10462_normal_fixed_source_escape/_proof
title: An adjacent determinant forces cofinal escape
desc: The cross product is a monomial; a common nonzero evaluation root forces equality, and consecutive equality would make the series rational.
created: 2026-10-29T03:15:00Z
updated: 2026-10-29T03:15:00Z
---

# An adjacent determinant forces cofinal escape

This proves [[theory/g1_tower/L10462_normal_fixed_source_escape/_index|L10462]]
at author standing.

There are $n-1$ unknown coefficients and $n-2$ homogeneous equations, so
a nonzero $Q_n$ exists. Put $P_n=[Q_nF]_{<n}$. The contact identities are

$$
 Q_nF-P_n=O(z^{2n-2}),\qquad
 Q_{n+1}F-P_{n+1}=O(z^{2n}).
$$

The cross product $D_n=P_nQ_{n+1}-P_{n+1}Q_n$ therefore has order at
least $2n-2$. Its degree is at most

$$
 \max((n-1)+(n-1),\ n+(n-2))=2n-2.
$$

Thus $D_n=a_nz^{2n-2}$ for some rational $a_n$. If both pairs satisfy
$P(q)+CQ(q)=0$, evaluating this cross product at $q$ gives zero.
Since $q\ne0$, $a_n=0$ and the rational functions $P_n/Q_n$ and
$P_{n+1}/Q_{n+1}$ coincide. This argument includes common polynomial
factors vanishing at $q$: it does not divide by an evaluated denominator.

Suppose every sufficiently late selected pair were captured. Consecutive
equality would give one rational function $R=P_n/Q_n$ for all large $n$.
Let $e_n=\operatorname{ord}_0Q_n\leq n-2$. The contact identity forces
$z^{e_n}$ to divide $P_n$, and cancellation at the origin gives

$$
 F-R=O(z^{2n-2-e_n})=O(z^n).
$$

The same rational function matches $F$ to unbounded order, so $F=R$,
a contradiction. Hence infinitely many selected pairs escape. Multiplying
each pair by a common coefficient denominator preserves contact and
escape and makes it integral. No bound for that denominator, any other
removed factor, or the resulting height follows.
