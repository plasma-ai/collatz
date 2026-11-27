---
name: theory/g2_divergence/L4795_degree_filtered_linear_banks/_proof
desc: "Complete author proof of L4795, with its exact scope and integrality requirements."
tags: []
sources: []
created: 2026-10-28T20:30:00Z
updated: 2026-10-28T20:37:26Z
---

# theory/g2_divergence/L4795_degree_filtered_linear_banks/_proof

[[theory/g2_divergence/L4795_degree_filtered_linear_banks/_index|L4795]]

***

Put R_i=P_0+P_1F_i. Since m_h>=m_i, the condition on R_h and R_i gives

$$
\operatorname{ord}_X(P_1(F_i-F_h))\ge m_i.
$$

For integer formal power series, orders of nonzero factors add. Hence
$X^s\mid P_1$. Also $s\le m_h$, so $R_h$ and $P_1F_h$ are divisible by
$X^s$, and therefore $X^s\mid P_0$. This proves $P=X^sQ$ with integer
coefficients and the stated one-tail order and degree.

Conversely, for such a $Q$, $P(X,F_h)$ has order at least $m_h$, and
$P_1(F_i-F_h)$ has order at least $s+\ell_i\ge m_i$. Their sum is
$P(X,F_i)$, establishing every bank condition. Zero coordinates and
identical tails cause no exception. The shift and its inverse introduce
no denominator or lattice index. Shifting coefficient positions preserves
all coordinate l1 norms. Finally,

$$
a^dP_j(b/a)=a^d(b/a)^sQ_j(b/a)
=b^s a^{d-s}Q_j(b/a).
$$

Thus a common factor obtained in this way retains exactly its forced
$b^s$ evaluation factor. This identity does not bound the height of a
nonzero original-source evaluation. The calculation also applies to
complete-digit controls; it is not an exclusion theorem.
