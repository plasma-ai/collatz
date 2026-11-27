---
name: theory/g1_tower/L8892_paid_polynomial_contact_box/_proof
title: "Proof: A paid integer box for polynomial contact"
desc: "A collision constructs one complete polynomial contact and bounds its full weighted norm, without a specialization nonvanishing claim."
tags: []
sources: []
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:20:00Z
---

# Proof: A paid integer box for polynomial contact

***

Choose the $n=D(L+1)$ coefficients of $A_1,\ldots,A_D$ from
$\{0,\ldots,2^h-1\}$, and map them to the $m$ coefficients
of $\sum_{j=1}^D A_j f^j$ at degrees $L+1,\ldots,N$.
Each output is a nonnegative integer at most $nK(2^h-1)$,
so has at most $(nK+1)2^h$ possible values. The hypothesis gives

$$
 2^{hn}>((nK+1)2^h)^m.
$$

Two inputs collide. Their difference is a nonzero tuple whose
coefficients have absolute value less than $2^h$ and whose high
contact equations vanish. Set

$$
 A_0=-\left[\sum_{j=1}^D A_j f^j\right]_{\le L}.
$$

This gives every contact equation through degree $N$. The tuple
of coefficients at positive $Z$-degree is nonzero, so $P$ is
nonzero as a polynomial, whether or not $P(X,f)$ is identically zero.

For each $j\ge1$,
$\sum_{i=0}^L |A_{j,i}|q^i\le3\,2^h$.
Nonnegativity and truncated convolution give

$$
 \sum_{i=0}^L |A_{0,i}|q^i
 \le 3\,2^h\sum_{j=1}^D F_L^j.
$$

Multiplication by $3^L$ proves the full norm bound, including
every coefficient of $A_0$. The ordinary coefficient bounds follow
by counting $L+1$ coefficients of each $A_j$ and, for $A_0$,
at most $D(L+1)$ summands of size $2^hK$ per coefficient.

The bound on $K$ is through **all** degrees $0,\ldots,N$,
not just the high contact rows; this also pays the eliminated $A_0$.
The construction finds one nonzero formal relation. It gives no
bound on a prescribed image class or several independent images.

## Verification record

Author-recorded proof. Finite arithmetic checks supplement the stated
derivation; no independent verification or external value theorem is
asserted.
