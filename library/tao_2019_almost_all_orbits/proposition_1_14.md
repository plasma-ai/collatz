---
name: tao_2019_almost_all_orbits/proposition_1_14
desc: 'Tao Proposition 1.14: fine-scale oscillation of Syracuse offsets, with the source total-variation convention.

  '
tags: []
sources:
- https://arxiv.org/abs/1909.03562v7
created: 2026-09-11T00:00:00Z
updated: '2026-10-24T15:50:03Z'
---

# tao_2019_almost_all_orbits/proposition_1_14

***

Source: Terence Tao, *Almost all orbits of the Collatz map attain almost
bounded values*, arXiv:1909.03562v7, 16 July 2026. The
copy read is identified on the
[source card](_index.md). All page numbers below are both printed and
one-based file pages. The 2022 publisher edition has not been compared.


Use the finite random variable $\mathbf{Syrac}(\mathbb Z/3^n\mathbb Z)$
defined by (1.22) on page 9. Its full offset formula, geometric law and
modular-reduction convention are recorded in the
[source-object definitions](proposition_1_17.md#source-objects-and-conventions).
These definitions are part of the statement's input: the random variable
is the reduction of $F_n$ evaluated on $n$ iid $\mathbf{Geom}(2)$ entries.

## Statement and oscillation definition

For integers $1\leq m\leq n$ and real numbers
$(c_Y)_{Y\in\mathbb Z/3^n\mathbb Z}$, page 11 defines

$$
\operatorname{Osc}_{m,n}(c)
=\sum_{Y\in\mathbb Z/3^n\mathbb Z}
\left|c_Y-3^{m-n}
\sum_{\substack{Y'\in\mathbb Z/3^n\mathbb Z\\Y'\equiv Y\pmod{3^m}}}
c_{Y'}\right|.
\tag{1.27}
$$

**Proposition 1.14, page 11, display (1.26).** For every fixed $A>0$
there is a constant $C_A$ such that for all integers $1\leq m\leq n$,

$$
\operatorname{Osc}_{m,n}
\left(\bigl(\mathbb P(\mathbf{Syrac}(\mathbb Z/3^n\mathbb Z)=Y)\bigr)
_{Y\in\mathbb Z/3^n\mathbb Z}\right)
\leq C_A m^{-A}.
$$

The source writes $\ll_A m^{-A}$; by the convention on pages 13–14 the
constant depends on $A$, not on $m$ or $n$. No numerical constant is
specified. The scale parameter in the bound is $m$, not $n$; the range
includes $m=n$. No assertion for $m=0$ is part of this proposition.

## Fine-scale meaning and normalization

The continuation on page 12 identifies this oscillation with

$$
d_{\mathrm{TV}}\bigl(
\mathbf{Syrac}(\mathbb Z/3^n\mathbb Z),
\mathbf{Syrac}(\mathbb Z/3^n\mathbb Z)
+\mathbf{Unif}(3^m\mathbb Z/3^n\mathbb Z)\bigr),
$$

where the two random variables on the right are independent and the sum
is taken modulo $3^n$. Here $\mathbf{Unif}(R)$ is uniform on a finite,
nonempty set $R$. Tao's definition (1.9), page 6, is

$$
d_{\mathrm{TV}}(\mathbf X,\mathbf Y)
=\sum_{r\in R}
|\mathbb P(\mathbf X=r)-\mathbb P(\mathbf Y=r)|
$$

for variables in the same discrete space $R$. There is **no factor of
one-half** in this convention. The comparison smooths within residue
classes modulo $3^m$; it does not replace the source law by the uniform
law on the entire group. No global TV-to-uniform claim is extracted.

[Proposition 1.17](proposition_1_17.md) is the characteristic-function
bound from which the source derives this result in Section 6, as announced
on page 12. [Remark 1.18](remark_1_18.md) supplies the source-stated
converse relation. The
[[../wiki/research/g2_divergence/b2/tao_consumption_map_l434/leads/headline_decay_pin/_index|headline_decay_pin
lead]] invokes this equivalence; the
[[../wiki/theory/g2_divergence/b2/L434_tao_consumption_map/_index|L434 consumption map]]
must retain its own normalization and object-matching obligations when
using it.

## Reading coverage and proof pointer

**Read status: claims checked; proof not verified.** The statement and
oscillation formula on page 11, their interpretation on page 12, the
probability conventions on pages 5–6 and 9, and the asymptotic convention
on pages 13–14 were compared with the page images. The comparison covers
the absolute values, both sums, the factor $3^{m-n}$, congruence condition,
parameter ranges and constant dependence. Source-object definitions are
linked above. This is author statement checking, not independent acceptance.

The Section 6 proof was not read. Page 12 separately says that Section 5
uses this proposition with Proposition 1.9 to obtain Proposition 1.11 and
then the headline theorem. That is a proof pointer, not coverage of those
implications or a verification of the consumer's first-passage/restart gap.

The statement-grade conclusion is also consumed by
[[../wiki/theory/models_computation/tao_power_rate/L1159_stationary_collision_growth/_index|L1159's absolute-continuity argument]].
That consumer gives the L1 Cauchy deduction and derives collision growth
from branch overlap. This use does not extend the source's recorded
proof-reading coverage.
