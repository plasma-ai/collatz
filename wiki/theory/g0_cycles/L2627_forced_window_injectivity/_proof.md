---
name: theory/g0_cycles/L2627_forced_window_injectivity/_proof
desc: Values at forced phases lie below their moduli; equal contexts would identify distinct integer vertices.
tags: []
sources: []
created: 2026-10-28T06:45:00Z
updated: 2026-10-28T06:45:00Z
---

# theory/g0_cycles/L2627_forced_window_injectivity/_proof

***

Use the notation of [[theory/g0_cycles/L2626_exact_row_zones/_index|the exact-row classification]].
The record property gives $u_j>\rho$ for all proper prefix gains, including
$u_0=1$. Therefore

$$
\beta_i=u_i\sum_{j<i}{1\over3u_j}<{u_iK\over3\rho},\qquad
y_i<u_i\left(H+{K\over3\rho}\right)={u_iH\over\rho}.
$$

At a size-forced nonclosing row,

$$
y_i<M_i{H\over3\rho(H-1)}<M_i,
$$

where the last inequality is precisely
$\rho>1/3$ and $H>3\rho/(3\rho-1)$. At the closing row use its literal
equation instead:

$$
y_{K-1}<{2^{e_{K-1}}H\over3},\qquad
M_{K-1}\ge2^{e_{K-1}}2^{B-1}3^{B-1}
 >{2^{e_{K-1}}H\over3}.
$$

Thus each selected phase value is the least positive integer in its joint
class. Equal incoming/outgoing exponent windows give equal residue classes
and equal moduli. Two positive integers below that modulus in one class are
equal, contradicting simplicity of the cycle. This proves window injectivity.

For the stated mechanical word, any cyclic prefix of length $j$ has sum
$S_j>jE/K-1$. Hence, at any rotation,

$$
u_j<2\rho^{j/K}\le2\quad(j\ge1),\qquad u_0=1.
$$

Since $H>1$, [[theory/g0_cycles/L2626_exact_row_zones/_index|L2626's gain criterion]]
makes every row size-forced. A mechanical word has at most $\ell+1$ cyclic
factors of length $\ell<K$: as the intercept varies in $[0,1)$, the length
$\ell$ block changes only at the at most $\ell$ interior discontinuities
of its successive floors. For $\ell=2B-2$ and $K\ge2B$, this is at most
$2B-1<K$. Injectivity is impossible.

No claim of exactly $\ell+1$ factors is needed. No lower bound on
$1-\rho$, or guarantee that $K\ge2B$ eventually holds, is imported.
The argument uses integrality when reducing a positive value below its
modulus to a unique residue. Rational values, and arbitrary high-complexity
words without repeated contexts, do not meet that inference.

The multiplier-five version replaces 3 by 5 in the size comparison and
requires $\rho>1/5$ and $H>5\rho/(5\rho-1)$. Its literal three-letter
cycles have too few phases for the mechanical exclusion's $K\ge2B$
condition. Positive-offset controls change the literal residue equations
and height; negative forcing violates contraction. None is excluded.
