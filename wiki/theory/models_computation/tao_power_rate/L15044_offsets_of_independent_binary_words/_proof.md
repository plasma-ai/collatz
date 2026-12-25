---
name: theory/models_computation/tao_power_rate/L15044_offsets_of_independent_binary_words/_proof
desc: |
  Condition on the multiplicities in a long block. At
  equality rescale covers at a density point.
tags: []
sources: []
created: 2026-12-24T21:17:15Z
updated: 2026-12-24T21:17:15Z
---

# theory/models_computation/tao_power_rate/L15044_offsets_of_independent_binary_words/_proof

***

For [[theory/models_computation/tao_power_rate/L15044_offsets_of_independent_binary_words/_index|L15044]]
## Grouping words

Put $P=2^t$. A word with ones at local positions $u_j$ has
cleared numerator $C(w)=\sum_j3^{j-1}2^{t-u_j}$. The law
$\mu$ is invariant for the random maps
$F_w(x)=(C(w)+Q_w x)/P$. Since some word contains a one,
the number of ones tends to infinity almost surely, giving
uniqueness by reduction on every finite quotient.

Group $k$ words and reveal their multiplicities $D=(m_w)$.
Given this label the order is uniform on
$N_D=k!/\prod m_w!$ distinct strings of the same count $r_D$.
For $\alpha=1-1/q$, Hölder gives

$$
 \mathbb E(3^{r_D}/N_D)^\alpha
 =\sum_D\left(N_D\prod_w (p_w^qQ_w^{q-1})^{m_w}\right)^{1/q}
 \le(k+1)^{\alpha\#\mathcal A} B(q)^{k/q},
$$

where $\mathcal A$ is the alphabet. For $B(q)<1$ take $k$
large and apply L15043. The norm of the mean density in
$L^q$ is at most the expectation of the conditional norms,
each at most $\|f_D\|_2^{2\alpha}$ by interpolation with
mass one. The expectation is finite. This applies for some
$q>1$ whenever $B'(1)<0$.

## Necessity and support

Retaining just the separate terms in the power of the sum
of the image densities gives $\|f\|_q^q\ge B(q)\|f\|_q^q$.
Equality forces the images of $\{f>0\}$ to be disjoint up
to null sets and to have this set as union up to null sets.
Thus $\sum Q_w^{-1}=1$ and strict convexity with weights
$Q_w^{-1}$ forces $p_wQ_w=1$ throughout.

At a sampled point the ratio of the mass of its ball of
depth $\sum_{i\le n} b_{w_i}$ to Haar volume is at least
$\prod_{i\le n} p_{w_i}Q_{w_i}$. A positive derivative or a
zero derivative with nonconstant factors makes this product
unbounded almost surely by the strong law or oscillation of
the centered log walk. The differentiation theorem gives
singularity in either case.

When all $p_wQ_w=1$, each count is positive. If the compact
support $K$ has positive measure, its first images are
disjoint up to null sets by equality of the sum of measures
to that of $K$. Thus the normalized restriction to $K$ is
invariant and equals the given law.

At a density point zoom in on a ball of depth $m$. Stop
prefixes when their cumulative count first reaches $m$ or
more. Their images of $K$ are disjoint up to null sets.
Each intersecting this ball lies inside it, with relative
volume at least $3^{1-t}\lambda(K)$ for Haar probability
$\lambda$. Thus a bounded number of translates of $3^r uK$,
$0\le r<t$ and $u$ a unit, cover a fraction tending to one
of the rescaled ball. Pass to a convergent subsequence of
parameters at a fixed number of pieces. The limiting closed
sets cover all ternary integers since an omitted ball would
be missed eventually on its finite quotient. Some member has
interior and so does $K$.

## Two gap alphabets

For compositions of $t$ into $b$ gaps one has
$N=\binom{t-1}{b-1}$. For first gaps $(1,2)$ or $(2,1)$
the count for $b\ge3$, $t\ge b+1$ is $2\binom{t-4}{b-3}$.
With $t=\lfloor ab\rfloor$ and fixed $a>1$, both have
logarithm $b(a\ln a-(a-1)\ln(a-1))-\tfrac12\ln b+O_a(1)$.
Thus for large $b$ they give square integrable densities
when $a>1/p_*$ and singularity otherwise, where
$H_2(p_*)=p_*\log_2 3$ with $p_*>0$.

For $a=2$ the successive ratios are $4-2/(b+1)$ and
$(2b-2)(2b-3)/(b(b-2))$ respectively, exceeding three
for $b\ge2$ and $b\ge3$ respectively. Compare
$\binom{15}{7}=6435<6561$ and $\binom{17}{8}=24310>19683$.
For the second family $2\binom{22}{10}=1293292<1594323$
and $2\binom{24}{11}=4992288>4782969$. The cutoffs are
nine and fourteen gaps.
