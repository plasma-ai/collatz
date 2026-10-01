---
name: library/tao_2019_almost_all_orbits/remark_1_18
desc: |
  Tao Remark 1.18: the stated relation between primitive character decay and fine-scale oscillation.
tags: []
sources:
  - https://arxiv.org/abs/1909.03562v7
created: 2026-09-11T00:00:00Z
updated: 2026-09-11T03:47:21Z
---

# library/tao_2019_almost_all_orbits/remark_1_18

***

Source: Terence Tao, *Almost all orbits of the Collatz map attain almost
bounded values*, arXiv:1909.03562v7, 16 July 2026. The
[held PDF](tao_2019_almost_all_orbits.pdf) is identified byte-for-byte on the
[source card](_index.md). All page numbers below are both printed and
one-based file pages. The 2022 publisher edition has not been compared.


Use $S_n=\mathbf{Syrac}(\mathbb Z/3^n\mathbb Z)$ and
$p_n(Y)=\mathbb P(S_n=Y)$, with the
[source-object definitions](proposition_1_17.md#source-objects-and-conventions)
and [oscillation convention](proposition_1_14.md#statement-and-oscillation-definition)
recorded on the linked canonical pages.

## Source statement and boundary

**Remark 1.18 (page 12)** states that, for a frequency
$\xi\in\mathbb Z/3^n\mathbb Z$ not divisible by $3$,

$$
\left|\mathbb E\exp\left(-\frac{2\pi i\xi S_n}{3^n}\right)\right|
\leq\operatorname{Osc}_{n-1,n}
\bigl((p_n(Y))_{Y\in\mathbb Z/3^n\mathbb Z}\bigr).
$$

Here $n\geq1$ is the depth from the preceding Proposition 1.17. The
remark says that the exponential has mean zero on cosets of
$3^{n-1}\mathbb Z/3^n\mathbb Z$, and attributes the displayed inequality
to the triangle inequality. It then states that
[Proposition 1.17](proposition_1_17.md) and
[Proposition 1.14](proposition_1_14.md) are equivalent. These are statements
of the source; their proofs are not reproduced or independently verified.

The boundary needs care when citing that relationship. At $n=1$ the
remark's expression is $\operatorname{Osc}_{0,1}$, understood by the same
formula (1.27) with scale $m=0$. Proposition 1.14 itself states its bound
only for $1\leq m\leq n$, so substitution $m=n-1$ into that proposition
is within its stated range only for $n\geq2$. This page does not silently
add an $m=0$ estimate to Proposition 1.14.

The remark also mentions an alternative formulation on the Pontryagin dual
of $\mathbb Z_3$; that formulation is not extracted here.

## Consumer scope and reading coverage

The [[research/g2_divergence/b2/tao_consumption_map_l434/leads/headline_decay_pin/_index|headline_decay_pin
lead]] invokes this equivalence to relate characteristic decay to the
mechanism's fine-scale form. The equivalence is between the stated source
results for its Syracuse random variables. It does not identify a corpus
class variable, discharge first-passage/restart, or provide an
inhomogeneous offset-word estimate.

**Read status: claims checked for the displayed inequality and the source's
equivalence assertion; proof not verified.** The image on page 12 and
formula (1.27) on page 11 were compared for the frequency condition,
absolute value, exponent sign, scale indices, cosets and domains. The
source-object definitions are linked above. The scale-zero observation
explicitly records the limits of the adjacent proposition's stated range;
it is not a new bound. This is an author statement comparison, not an
independent acceptance or an audit of either implication.
