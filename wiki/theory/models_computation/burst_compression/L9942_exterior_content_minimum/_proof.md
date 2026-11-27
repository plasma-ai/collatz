---
name: theory/models_computation/burst_compression/L9942_exterior_content_minimum/_proof
title: "Integral exterior coordinates bound the product of smaller minima"
desc: "Cauchy--Binet detects a nonzero coordinate divisible by a large cofactor content, and Minkowski's second theorem bounds the last minimum."
tags: []
sources: []
created: 2026-10-28T09:00:00Z
updated: 2026-10-28T09:00:00Z
---

# Integral exterior coordinates bound the product of smaller minima

***

Use the [statement's notation](_index.md). Choose $r-1$ independent vectors
in $\Lambda$ and write them as the rows of $UB$, with $U$ integral of
rank $r-1$. The signed maximal minors of $U$ form a nonzero integer vector
$\xi\in\mathbb Z^r$. Cauchy--Binet expresses the coordinate of their
exterior product on columns $I$ as $\xi\cdot c_I$.

Since the selected $c_I$ span, at least one such coordinate is nonzero.
It is divisible by $g_I$, so its absolute value is at least $G$.
The Euclidean exterior norm is at least that absolute value and at most
the product of the vector norms. Independent vectors can be chosen to
attain the successive minima, since a lattice is discrete. Applying the
inequality to the first $r-1$ of them proves
$\prod_{i<r}\lambda_i\ge G$.

Minkowski's second theorem for the Euclidean unit ball gives

$$\prod_{i=1}^r\lambda_i\le
\frac{2^r}{\operatorname{vol}(\mathrm{Ball}_r)}
\operatorname{covol}(\Lambda).$$

Divide by the product lower bound and use
$\operatorname{covol}(\Lambda)=\sqrt{\det(BB^t)}$. The cube of side
$2/\sqrt r$ lies in the unit ball, so
$2^r/\operatorname{vol}(\mathrm{Ball}_r)\le r^{r/2}$.
This proves the last-minimum bounds with no discarded index.
