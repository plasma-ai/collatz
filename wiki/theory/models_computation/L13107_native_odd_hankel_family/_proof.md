---
name: theory/models_computation/L13107_native_odd_hankel_family/_proof
desc: "A native cylinder for 0^n1^n makes the increment Hankel matrix antidiagonal modulo two."
tags: []
sources: []
created: 2026-10-30T08:05:35Z
updated: 2026-10-30T08:05:35Z
---

# theory/models_computation/L13107_native_odd_hankel_family/_proof

***

Composing the recurrence for a word of length N gives

$$
8^N g_N=9^N g_0+\sum_{j=0}^{N-1}e_j9^{N-1-j}8^j.
$$

Since 9 is invertible modulo $8^N$, there is a unique source class.
Reduction modulo 8 and division by 8, successively, recover every individual
integrality guard. Taking the least positive representative, including
$8^N$ for the zero class, gives positive integer states throughout:
$(9g+e)/8>0$ for $g>0$ and $e\in\{0,1\}$.

The increments satisfy

$$
f_j=\frac{g_j+e_j}{8},\qquad
8f_{j+1}=9f_j+e_{j+1}-e_j.
$$

Hence $f_j\equiv e_{j+1}-e_j\pmod2$ wherever both adjacent increments
exist. For $e=0^n1^n$ and $0\le j\le2n-2$, this residue is 1 precisely
when $j=n-1$. The matrix $(f_{i+j})_{0\le i,j<n}$ modulo two is the
antidiagonal permutation matrix. Its determinant is 1 modulo two.

The construction is finite for each n and changes its source with n.
It establishes no infinite positive source and no failure of a bound
whose quantifiers are restricted to selected orders of one such source.
No assertion about a control map's cycles follows from this determinant.
