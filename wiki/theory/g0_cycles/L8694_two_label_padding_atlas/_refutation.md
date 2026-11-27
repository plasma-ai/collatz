---
name: theory/g0_cycles/L8694_two_label_padding_atlas/_refutation
desc: "The proposed complete localized atlas with two previous padding labels and telescoping clocks is refuted by eight necessary loops."
created: 2026-10-28T19:04:57Z
updated: 2026-10-28T19:04:57Z
---

# theory/g0_cycles/L8694_two_label_padding_atlas/_refutation

Put $P_a(X)=[3^{a+4}(X+1)+2^{a+1}]/2^{a+8}$ and
$T_e(x)=(3x+1)/2^e$, reading words in temporal order.
The assertion is false. Every closed path telescopes both clocks and
therefore has exactly its source length and exponent sum. At state
$(0,0)$, eight necessary closed words are

$$0,\quad100,\quad200,\quad500,\quad1100,\quad1200,\quad2100,\quad1500.$$

For a source word $(3^lX+C)/2^B$, a self-chart $h=\lambda X+\mu$ has
target numerator $N=\lambda C+\mu D$, where $D=2^B-3^l$.
The first two words have 35 and 2704156 possible literal target words,
respectively: choose the $l-1$ increasing partial sums from $1,\ldots,B-1$.
Their determinant $\Delta=C_2D_1-C_1D_2$ is nonzero. Thus every candidate
hub chart is among

$$\lambda=\frac{N_2D_1-N_1D_2}{\Delta},\qquad
\mu=\frac{N_1C_2-N_2C_1}{\Delta}.$$

The exact enumeration retains increasing localized charts with $h(5)>1$,
then demands a literal numerator for each subsequent closed word.

| Conditions imposed through | Surviving candidate pairs |
|---|---|
| 0 and 100, with localization and positivity | 1477720 |
| 200 | 51081 |
| 500 | 1666 |
| 1100 | 366 |
| 1200 | 98 |
| 2100 | 13 |
| 1500 | 0 |

The evidence's default run performs this entire enumeration. A necessary
congruence modulo the part of $\Delta$ prime to six filters pairs before
reconstructing their rational coefficients; the coefficients are still
checked explicitly, so the filter cannot create a false survivor.
For each forced numerator, subtract $3^{l-1}$; its dyadic valuation
uniquely determines the first exponent. Divide and iterate. A nonpositive
residual, zero exponent, exhausted exponent budget or nonunit final
numerator proves there is no literal word. The algorithm is complete
because all later terms after the first division have even contribution
except their leading odd power of three.

The empty final set excludes the asserted atlas without bounding either
clock or requiring nonempty output on each individual transition. It
does not exclude longer memory, grouped states that do not cover every
syntactic word, charts failing the imposed positivity-at-five condition,
or an atlas selected for an actual source. The successful
[[theory/g0_cycles/L8690_two_chart_grouped_fold/_index|grouped common-chart supplier]]
uses a different domain. This structural-class obstruction supplies no
universal finite-state impossibility premise.
