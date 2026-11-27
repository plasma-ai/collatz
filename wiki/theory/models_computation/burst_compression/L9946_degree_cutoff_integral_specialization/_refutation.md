---
name: theory/models_computation/burst_compression/L9946_degree_cutoff_integral_specialization/_refutation
title: "Nonunit specialization images and exact last minima"
desc: "Complete integral kernels at order four retain factors 19, 17, 40 and 3; surjectivity and height remain distinct questions."
tags: []
sources: []
created: 2026-10-28T13:00:00Z
updated: 2026-10-28T13:00:00Z
---

# Nonunit specialization images and exact last minima

***

All words below give the bits at the original indices $6n+1,\ldots,9n-1$,
with $n=4$. Define $S_D$ for other cutoffs by the same homogeneous
evaluation as in the [statement](_index.md).

| Word | Characteristic-zero minimal degrees | $[\Lambda:S_d]$ | $\lambda_5^\infty(S_d)$ | $[\Lambda:S_{d+1}]$ | $\lambda_5^\infty(\Lambda)$ when $S_{d+1}=\Lambda$ |
| --- | --- | ---: | --- | ---: | --- |
| $00000011111$ | $(9,10,10,10,14)$ | $19$ | $19\cdot9^{14}$ | $1$ | $9^{14}$ |
| $00001000100$ | $(8,8,9,11,14)$ | $17$ | $17\cdot9^{14}$ | $1$ | $9^{14}$ |
| $00011001100$ | $(8,9,9,9,14)$ | $40$ | $40\cdot9^{14}$ | $1$ | $5\cdot9^{14}$ |

Thus the first word refutes $S_d=\Lambda$. The third also refutes
$\lambda_5^\infty(\Lambda)\le9^d$, even after the complete specialization
image has become surjective.

Adding one degree is not a uniform repair. The word $00010010010$ has
degrees $(5,5,10,10,18)$, and indices $3$ at cutoffs $18,19,20$ and $1$
at cutoff $21$. The word $00001110100$ has degrees $(7,7,7,10,13)$,
index $3$ at cutoffs $13,14$, and index $1$ at cutoff $15$.

## Exact certificates

The coefficient equations $T_w(Y)R(Y)=0$ are expanded over the integers.
If $HC_D^{\mathsf T}$ is a row Hermite form with unimodular transformation
$H$, its zero rows give the **saturated** integer kernel $M_D$.
Homogeneous evaluation of those rows at $(8,9)$ followed by integer row
Hermite reduction gives exactly $S_D$.

The original integer lattice is computed separately from the rational
matrix $T_w(8/9)$ by clearing each whole row denominator and taking its
saturated integer kernel. Exact Gram determinant ratios give

$$[\Lambda:S_D]^2=\frac{\det(S_DS_D^{\mathsf T})}
{\det(B_\Lambda B_\Lambda^{\mathsf T})}.$$

Here a matrix notation for a lattice means any integral row basis of it.
The checker verifies that the ratio is the square of the stated integer.

For a coordinate $j$, compute the positive generator $g_j$ of its image
from a complete basis. A full independent family must contain a vector
with that coordinate nonzero whenever $g_j>0$. Consequently
$\lambda_5^\infty(S_D)\ge\max_j g_j$. Each stored integral basis spans
exactly $S_D$ and has largest coordinate equal to this lower bound.
This certifies the exact last minima in the table. When the index is one,
the same certificates concern $\Lambda$.

The rational degree profiles are reconstructed independently from
$\dim K_D=(2n+1)(D+1)-\operatorname{rank}_{\mathbb Q}C_D$ at every cutoff
through the largest displayed degree. Their successive differences count
the minimal degrees at most that cutoff.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/polynomial_saturation/evidence/_index|retained inputs and basis certificates]]
are small finite objects. No census or approximate reduction quality is
a premise of the refutation.

These examples do not refute a factor $2^{o(n^2)}$, nor do they exceed the
actual paid ternary ceiling. Equality of two lattices identifies their
minima; it does not by itself bound those minima.
