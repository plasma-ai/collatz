---
name: theory/g2_divergence/L11552_binary_language_tail_separation/_proof
title: Literal tail separation for the 2187 input and paid output languages — proof
desc: Complete author argument, with its ordinary-integer scope and remaining limitations.
tags: []
sources: []
created: '2026-10-29T00:00:00Z'
updated: '2026-10-29T00:00:00Z'
---

# Literal tail separation for the 2187 input and paid output languages — proof

***

Write the words as $U_0,U_1,V_0,V_1$ in the displayed order.
If two native orbits meet, their future parity sequences agree by
determinism. Discard finite prefixes until both block schedules can be
compared at a fixed offset $r\in\{0,\ldots,10\}$. A $V$ block must be
the length-eleven segment starting at $r$ in $U_iU_j$.

The complete finite comparison is:

| Offset | Allowed triples $(i,j,\text{V label})$ |
| --- | --- |
| 0,2,3,4,5,6,7,8,9,10 | none |
| 1 | $(0,0,0),(0,1,0)$ |

These identities can be checked directly from the four printed words;
the evidence enumerates all $11\cdot4$ segments. In the directed graph
on the two $U$ labels, the only infinite path is the zero self-loop:
an edge to vertex one cannot be followed. Therefore a common whole
tail would be eventually constant $U_0$ and $V_0$.

But a positive shifted ordinary $z$ cannot follow $U_0$ forever. The
block identity

$$
F_{U_0}^n(z)+16=(2187/2048)^n(z+16)
$$

and endpoint integrality require $2048^n$ to divide the fixed positive
integer $z+16$ for every $n$. This is impossible.

In particular, the paid graph $H(z)=(z-752)/32$, which outputs
$V$ on a whole $U$ input, cannot be returned to the $U$ alphabet by
a finite prefix or an unequal-clock literal join. The result does not
exclude joins of other originally paid sources, or an individual
integer join based on an atlas outside these two whole languages.

The positive-integer step is essential. The constant $U_0$ word has
negative rational shifted fixed point $-16$, which maps under $H$ to
$-24$, the $V_0$ fixed point. Their native phases align at the
allowed offset. Thus the purely symbolic overlap graph has not
excluded this rational shadow; positivity and the fixed ordinary
integer supply the contradiction. No assertion about signed or
quinary control languages is made.
