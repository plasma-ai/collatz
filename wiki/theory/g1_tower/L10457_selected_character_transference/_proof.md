---
name: theory/g1_tower/L10457_selected_character_transference/_proof
title: Proof of transference for a specified nonzero ternary character
desc: The distance of the selected dual coset controls one head vector; the shortest vector of the whole dual can be unrelated.
created: 2026-10-29T01:55:00Z
updated: 2026-10-29T02:05:24Z
---

# Proof of transference for a specified nonzero ternary character

This proves [[theory/g1_tower/L10457_selected_character_transference/_index|L10457]] at author standing.
The set $D_h$ is a nontrivial coset of $\Lambda^*$, so it is discrete
and has a least norm. Pairing a vector of nonzero head with a vector
of $D_h$ gives an element of $\mathbb Z+1/3$ or $\mathbb Z+2/3$.
Its absolute value is at least $1/3$. Cauchy--Schwarz proves the
lower bound.

Take a size-reduced $3/4$-LLL basis $b_1,\ldots,b_r$, with
Gram--Schmidt lengths $\ell_i$. Such a basis exists by the usual
integer-potential termination argument: swaps decrease a positive
integer Gram-determinant potential by a factor at most $3/4$;
size reduction does not change that potential. Let $t$ be the first
index with $h(b_t)\ne0$.

Set the first $t-1$ coordinates of $w$ in the orthonormal
Gram--Schmidt directions to zero. Successively choose each later
coordinate by rounding to the nearest allowed integer pairing, so
$\langle w,b_i\rangle\equiv h(b_i)/3\pmod{\mathbb Z}$.
Its absolute value is at most $1/(2\ell_i)$. Therefore
$$
 \|w\|^2\leq\frac14\sum_{i=t}^r\ell_i^{-2}.
$$
Size reduction and the Lovasz inequalities give
$$
 \|b_t\|^2\leq\ell_t^2+\tfrac14\sum_{j<t}\ell_j^2,\qquad
 \ell_{i+1}^2\geq\ell_i^2/2.
$$
The two geometric sums bound $\|b_t\|^2\|w\|^2$ by $2^r$.
Since $b_t$ is a head vector and $w\in D_h$, the upper bound follows.
For ambient $\ell^1$ head norms there is the additional factor
$\sqrt U$, where $U$ is the number of coordinates. The exponential
rank factor is subexponential in an order $n$ only when $r=o(n)$.

In the displayed counterexample the orthogonal basis is
$(1,0,0),(0,1,L)$. A head of norm one is present, and the selected
coset has first coordinate congruent to $1/3$, with all other
coordinates minimized at zero. Its distance is $1/3$. The unselected
dual direction $(0,1,L)/(1+L^2)$ has norm $1/\sqrt{1+L^2}$.
This proves the separation even for a saturated integer kernel.

A literal finite version has
$F=1+2z^2+4z^{50}+8z^{52}+\text{terms above degree }90$.
For $\deg Q\leq48$ and $[QF]_l=0$ at $50\leq l<90$, its complete
integer kernel is given by
$q_{48}=-2q_0$, $q_1=0$, and $q_a=-2q_{a-2}$ for $2\leq a<40$,
with $q_{40},\ldots,q_{47}$ free. The head $[QF]_{49}=2q_{47}$
has norm one; it is perpendicular to the long recurrence direction.
Its selected distance is $1/3$, while the full dual has a vector
of norm less than $2^{-19}$. This is a finite distinction, not an
eventual no-go theorem on one infinite ordinary source.
