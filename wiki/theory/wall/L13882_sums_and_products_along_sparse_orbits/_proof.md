---
name: theory/wall/L13882_sums_and_products_along_sparse_orbits/_proof
desc: |
  Retain a list growing by at least three halves. Space
  the chosen ranks by three so that the largest unmatched
  summand dominates. Average over products of the runs.
tags: []
sources: []
created: 2026-12-15T06:10:48Z
updated: 2026-12-15T06:10:48Z
---

# theory/wall/L13882_sums_and_products_along_sparse_orbits/_proof

[[theory/wall/L13882_sums_and_products_along_sparse_orbits/_index|..]]

***

Use the shifted terms and counts in the [[theory/wall/L13882_sums_and_products_along_sparse_orbits/_index|statement]]. The argument needs only the two shortcut formulas.

An odd departure multiplies $y_i$ by $3/2$. An even departure gives $(y_i+1)/2$. Keep $y_0$, then repeatedly keep the first later term at least $3/2$ times the last kept one. Suppose $d>0$ terms are skipped consecutively after a kept term, including a possible final stretch. Let $a$ count even departures on the $d$ edges ending at these skipped terms. The last skipped term divided by the kept term lies in
$$
 [(3/2)^d3^{-a},3/2).
$$
Thus $a\ge1$ and $d<1+a\log_{3/2}3<1+3a$. The charged edges are disjoint, so the retained list $z_1,\ldots,z_R$ has $R\ge N-3e$.

Use $k$ ranks with consecutive gaps at least three. Cancel common ranks of two different choices and let $j$ be the largest remaining rank. The opposing sum is at most
$$
 z_j\sum_{a\ge0}(2/3)^{1+3a}=\frac{18}{19}z_j.
$$
Hence the sums differ. Subtracting $2(i-1)$ from the $i$th chosen rank counts $\binom{R-2(k-1)}k$ choices. Relative to $\binom Nk$ the loss is at most $k(3e+2(k-1))/(N-k+1)$ when the lower bound is positive, by multiplying the factor ratios. For unrestricted sums the upper bound $\binom{N+k-1}k$ is also asymptotic to $\binom Nk$ when $k^2=o(N)$.

Cut the list at its $e$ even departures before the final term. The resulting $r$ geometric pieces have ratio $3/2$ and lengths $l_i$ summing to $N$. They cover the values even if they overlap. Taking $a_i$ factors from piece $i$, with $\sum_i a_i=k$, gives at most $1+\sum_i a_i(l_i-1)$ products by adding progression exponents. Over all $\binom{r+k-1}k$ weak compositions each $a_i$ averages $k/r$ by symmetry. Summation gives the product bound.

For any prescribed total the number of unordered representations by $k$ values, with repetition allowed, is at most
$$
 r^{k-1}\prod_{j=2}^k(1+\lfloor\log_{3/2}j\rfloor).
$$
Indeed with $j$ terms left and remaining total $s$, the largest term belongs to $[s/j,s]$. Each piece contributes at most $1+\lfloor\log_{3/2}j\rfloor$ candidates. Remove the largest term and continue until the last value is determined. This counts multisets of values. Equal values at different dates do not give additional representations in this convention.

## Comparison at the stated threshold

For $k\ge2$, $m\ge0$ integral and any $c\ge(12k)^k$, the following implication holds without a sum-product hypothesis.
$$
 (E+1)^k k c<N^{k-1-1/(m+1)}
 \quad\Longrightarrow\quad
 |kA|\ge\frac{(N/2)^k}{k!}\ge\frac{N^k}{c}
 \ge\frac{N^{k-1/(m+1)}}{c}.
$$
Indeed the hypothesis gives $E+1<N/(12k)$, hence $N>12k$. Then $3e+3(k-1)<N/2$, so all $k$ numerator factors of the binomial bound exceed $N/2$.
