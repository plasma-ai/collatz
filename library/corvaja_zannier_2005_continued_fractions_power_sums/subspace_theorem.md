---
name: corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem
title: "Finite-place rational Subspace Theorem"
desc: "Rational independent linear forms at finitely many places confine sufficiently small integer products to finitely many proper rational subspaces."
tags: []
sources: []
created: 2026-10-24T10:51:30Z
updated: 2026-12-23T02:37:35Z
---

# Finite-place rational Subspace Theorem

***

## Statement and conventions

The source is [[corvaja_zannier_2005_continued_fractions_power_sums/_index|Corvaja–Zannier (2005)]], printed page 741,
the displayed theorem between the proof of Lemma 1 and Lemma 2. Let $S$ be a finite set
of places of $\mathbb Q$ containing infinity. Fix an integer $r\ge 2$.
For each $v\in S$ let
$L_{1,v},\ldots,L_{r,v}$ be linearly independent linear forms in $r$
variables with rational coefficients. Given $\delta>0$, the nonzero integer
vectors $x$ satisfying

$$\prod_{v\in S}\prod_{i=1}^r|L_{i,v}(x)|_v
 \leq\|x\|_\infty^{-\delta}$$

are contained in finitely many proper rational subspaces. Use the usual real
absolute value, $|p|_p=p^{-1}$, and the maximum of the real coordinate
absolute values for $\|x\|_\infty$. The formulation does not require $x$ to
be primitive. A strict inequality in place of the displayed weak inequality
has the same consequence after decreasing the exponent and handling bounded
height separately. Dimension one requires separate treatment. With
identity forms and $x=1$ the product equals one and no proper linear
subspace contains $x$.

**Scope:** the dimension, set of places, forms, and exponent are fixed. The
statement alone supplies no estimate uniform in a dimension growing with an
external parameter. No effectivity of the exceptional subspaces or thresholds
is asserted in the application here.

## Use and warrant

The page-image statement was checked; the classical theorem is imported.
[[../wiki/theory/models_computation/tao_power_rate/L1151_fixed_crossing_depth_budget/_proof|L1151]] gives the actual forms at infinity, two, and
three and excludes the relevant exceptional hyperplanes. This is distinct
from any uniform moving-dimension theorem.

It also supplies the fixed-dimensional input for
[[../wiki/theory/models_computation/sparse_transport/L5196_fixed_burst_arithmetic_budget/_index|L5196's actual-burst budgets]],
whose proof uses positive partial sums and groups bounded valuation gaps
to exclude exceptional hyperplanes, and
[[../wiki/theory/models_computation/sparse_transport/L5197_adjacent_return_count_budget/_index|L5197's adjacent D/P count bound]],
which uses two forms. Neither application asserts a growing-dimension
version or changes the source theorem's imported status.

It supplies the two-variable input for
[[../wiki/theory/g2_divergence/L13503_fourfold_band_endpoint_count/_index|L13503's endpoint count in fourfold bands]],
whose proof takes the forms `x` and `x - y` at infinity and `x` and `y`
at two and at three, applies them to integer vectors that need not be
primitive, and excludes each exceptional line by a bound on its slope.
That application treats its threshold as not effective and leaves the
source theorem's imported status unchanged.
[[../wiki/theory/g2_divergence/L13504_wide_band_endpoint_count/_index|L13504's count in bands of width five and eight]]
uses the theorem in the same way, with the same forms.

[[../wiki/theory/g2_divergence/div/L13872_threefold_residence/_index|L13872's upper bound for a closed threefold interval]]
uses the places infinity, two and three. One proof changes a single
form at two after ordering the starts. The other uses a bounded
number of monomials in the multipliers at the cuts of the word.
Both fix the forms on a subsequence and give ineffective thresholds.

[[../wiki/theory/g2_divergence/div/L13874_several_moving_intervals/_index|L13874's bound for several moving threefold intervals]]
uses the same places. The leading coordinate dominates all the
corrections together, so projection preserves the basis at two.
The number of marked intervals is fixed.

[[../wiki/research/spine_potential/g1_tower_kill_l527/log_depth_case/excluded_word_classes|Reports 1 and 2 of the page on word classes excluded in the logarithmic-depth family apply the theorem at the places infinity, two and three]],
to vectors with a bounded number of coordinates at a change of depth,
and remove the exceptional subspaces one coordinate at a time. They
are reports that the page does not derive, with no second reader's
judgment on file, and their thresholds are not effective.
