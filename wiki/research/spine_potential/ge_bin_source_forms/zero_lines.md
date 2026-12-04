---
name: research/spine_potential/ge_bin_source_forms/zero_lines
title: "Positive-tail tests at vanishing-form fixtures"
desc: "Literal rejection of root and nonroot zero forms, admitted positive replacements, and complete unchanged source prices."
tags: []
sources: []
created: 2026-10-28T20:00:00Z
updated: 2026-10-28T20:26:43Z
---

# Positive-tail tests at vanishing-form fixtures

***

The [[theory/spine_potential/L10503_ge_positive_tail_forms/_index|positive-tail identity]]
acts directly on nonvanishing. These exact finite tests distinguish
that result from the open price supplier. They are author checks,
not independent verification. Write $\rho=243/128$ and
$T_j(\beta)=\sum_{i\ge j}c_i\beta^{i-j}$.

## The root zero form

The positive ordinary source $y_0=173654016$ realizes digits $001$
with states

$$(173654016,329671296,625860351,1188156761).$$

The form $P=128X-243$ fits one residual and has $Y_0=0$; the next
residual is 128. This is the false nonzero-residual variant already
excluded by
[[theory/spine_potential/L10493_ge_finite_nonvanishing/_index|L10493's exact valuation condition]].
At slope $\rho$, its tails are nonnegative but $P(\rho)=0$, so the
strict consumer rejects it. At slope $3/2$, its constant tail is
$-51$, so the lower-slope condition rejects it too.

The admitted alternatives $P=1$ and $P=X-1$ fit respectively two
and one residuals, with values $173654016$ and $156017280$.
They are positive multiples of $128^2$ and $128$, respectively.
Their source thresholds

$$G(P,s)=\frac{128^s-\rho^{-s}E(P)}{P(\rho)}$$

are both smaller than $y_0+1$. No contradictory source-height claim
is made.

## The nonroot affine zero form

The literal witness associated with
[[theory/g2_divergence/L4292_short_relation_nonzero_evaluation/_index|L4292's nonzero-evaluation statement]]
is retained in the
[paired-carry fixture](../g2_prime_top_density_kill_l528/bounded_depth_returns/paired_carry_relations/evidence/assets/zero_line.json).
Only this statement and its mathematical fixture are used here.
Its data are

$$v_0=389961010600340513669297705657816,\qquad
128v_{j+1}=243v_j-9+\epsilon_j,$$

with digits $111100000010110001$. The parameter
$\zeta=14038596381612258492094717403681372$ is exactly $x_0+1$
in that fixture, and $\zeta=36v_0-4$. The unchanged normalization
$y_j=115v_j-9$ gives

$$y_0=44845516219039159071969236150648831,\qquad
36y_0=115\zeta+136.$$

Thus these two descriptions refer to the same positive source.
For the integer polynomial $\gamma$ and integer $t$ in the fixture,
$\gamma(S)y+t=0$ at the initial source and six consecutive digit
residuals equal $t$. Consequently $P=(X-1)\gamma$ fits five
residuals and has $Y_0(P)=0$, despite $P(\rho)\ne0$.
Merely removing the rational root is not a nonvanishing argument.

In the orientation $P(\rho)>0$, the negative $\rho$-tail indices
are $1,2,6,8,9,10,13$; the negative $3/2$-tail indices are
$8,9,10,13$. Both tail tests reject the form. The opposite orientation
also fails their strict requirements.

A simple admitted replacement is $P=X^4$. The six digits in
positions 4 through 9 are zero, so it fits six residuals and gives

$$Y_0=y_4=582511150864281650857254747159658496>0,$$

divisible by $128^6$. Again $G(P,6)<y_0+1$ with the complete
18-digit source unchanged. The nonvanishing repair survives the
fixture; the price problem remains.

## Controls and exact replay

Both zero forms, their positive replacements and every literal
transition are replayed by the
[[research/spine_potential/ge_bin_source_forms/evidence/_index|shared exact evidence]].
The affine coefficients and source are retained as mathematical
inputs with their source path; no discovery search is needed for replay.

The rational period-13 control with digits $1000001000000$ has source

$$-\frac{43296677050392327348251915697}
{89552831137382319073249991473}\in(-1,0),$$

whose denominator is a unit modulo 115 and whose residue is 106.
Here $X^{13}-1$ has positive $3/2$-tails, fits a full period and has
zero state value. The positive-source hypothesis fails, so the
consumer preserves it. The constant controls $0$ and $-1$ likewise
remain outside that hypothesis.

For the sign-reversed restricted map, the exact $\rho$-tail forcing
has the opposite sign. The $3/2$-tail proof still applies on positive
coset-9 states, since
$(2\rho-3)y-2(115/128)>0$ for $y\ge9$. This says nothing about the
other schedules containing the known $3x-1$ cycles.
For multiplier 3125 the sign identity persists but the degree price
fails, as explained in the positive-tail claim. These controls retain
ordinary states and the full finite source in every comparison.

## Limits of other proposed arithmetic inputs

The comparison with other auxiliary-form approaches has four recorded
limits. They are obstacles to proposed imports, not premises of the
tail identity:

- Fixed-term S-unit rewriting can leave an endpoint's factor coprime
  to 6 with quadratic logarithmic height. Moving that factor into a
  coefficient does not make its price disappear.
- The S-unit constant used in L9906 is ineffective and not uniform in
  the inverse-history switch count. A growing-term application needs
  a bound with that additional uniformity.
- Two-place repetition needs a bound on the word's complexity, or
  an argument using the complete power identity. No such general
  bound is supplied here.
- A subspace argument would likewise need the missing complexity
  input. Eventual-periodicity exclusion alone does not supply it.

The positive-tail construction supplies a direct sign test on its
own selected forms. It does not resolve any of these uniform height
or complexity requirements, and the zero-line replacements above do
not have a sufficiently small complete price.
