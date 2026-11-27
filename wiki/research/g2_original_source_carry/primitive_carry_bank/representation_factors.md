---
name: research/g2_original_source_carry/primitive_carry_bank/representation_factors
title: "Exact state transport and accumulated re-anchoring factors"
desc: "An infinite-state parity rule is already exact; changing its reference evades a finite prime obstruction only by retaining every factor in the original completion."
tags: []
sources: []
created: 2026-10-28T20:54:00Z
updated: 2026-10-28T20:54:00Z
---

# Exact state transport and accumulated re-anchoring factors

***

## Exact transport is available; a bound is missing

For an actual pair $Y=aX+b$ with $a,b$ of odd denominator, let $i$
be the input bit and put $q_i=1-i$. The actual source bit is
$o=1$ precisely when the numerator of $a q_i+b$ is even.
Then

$$
a'=a3^{o-i},\qquad
b'=\frac{3^o b+1-o-a'(1-i)}2.
$$

The numerator in the latter expression is even in the odd-denominator
ring, so the new pair still has odd denominators. This determines an
exact infinite-state transducer from the input bits and retained state.
The original positive source supplies the ordinary integrality and
positivity. The recurrence does not select a new source.

The four retained histories include a constant depth-three run, mixed
depths two through five, increasing depths seven through 47, and the
finite pattern $\prod_{e=7}^{29} I^{2e}R_e$. They check every actual
source bit, both affine coordinates, the changing odd-count defect and
primitive cancellation. No finite history realizes the analogous
infinite word on one positive integer.

For example the 73/81 graph's depth-three pole maps to $-104/99$.
Its rational comparison has prefix $11101000001$ followed by period
$001100$, with $z$ cycle
$15/11,13/11,12/11,18/11,27/11,19/11$.
This is a finite-shadow prediction mechanism, not a paid ordinary cycle.

## Fixed representations cannot all clear to integer anchors

[[theory/g2_divergence/L4928_finite_representation_prime_anchor_obstruction/_index|L4928]]
proves a barrier for finitely many nonzero initial affine representations
transported by this recurrence. Choose $r$ divisible by $p-1$ for every
prime $p\ne2,3$ in the initial slope numerators or denominators of the
slopes and intercepts. The unit-gap pole

$$
q_r=-\frac{2^r}{3^r-2^{r+1}}
$$

introduces a denominator factor $Q_r=3^r-2^{r+1}$ that every represented
source image and subsequent native source iterate retains.
No ordinary integer anchor occurs in that reference orbit.
The exact $r=1008$ example is accompanied by an originally paid positive
pd lift that follows all 1009 source letters; its full original D is six.

This result does not exclude later departure from the shadow, a true
common future, or a different affine representation of the same actual
integers. It also does not say a positive integer can follow a periodic
shadow forever.

A different finite-atlas statement,
[[theory/g2_divergence/L4930_finite_total_contracting_atlas_obstruction/_index|L4930]],
rules out a finite exact transducer total on both individual input bits
from every state when all slopes lie strictly between zero and one.
Its zero-tail and one-tail proof does not apply to an H2-conditioned
language. The guarded inverse-I map $(8z-4)/9$ works on every unit-gap
return and illustrates the distinction.

## A tested same-original repair

At actual $X\ge2$, $Y\ge3$, and $-4\le q<0$, put

$$
a_{\rm new}=\frac{Y-2}{X-q},\qquad
b_{\rm new}=2-a_{\rm new}q.
$$

This preserves both actual coordinates and makes the reference 2, the
$z$ coordinate of the already paid anchor 1 in the guarded application.
Its new slope numerator can absorb $Q_r$, so the fixed-representation
barrier does not apply. New binary denominators require new guards;
actual source parities remain mandatory.

By
[[theory/g2_divergence/L4929_same_original_reanchoring_factor/_index|L4929]],
if $R$ is the product of every slope-reset ratio and $P,Q$ are the
unchanged original gains, then

$$
a=a_0(Q/P)R,\qquad
\frac YQ=a_0\frac XP R(1+\rho),\qquad
1\le1+\rho\le9
$$

at reset cuts. Four resets on one positive pair and 120 subsequent
paired steps verify the full product identity. The product is not one.
Resetting a reference without retaining $R$ would discard the quantity
the envelope needs to bound.

When $Y=2$ the reset is singular. Retain the old representation and wait
for a source value at least two; such source cuts are cofinal since
$1\mapsto2$. This does not itself supply suitable coupled input cuts.

## The exact hardest quantitative input

[[theory/g2_divergence/L4931_original_completion_divergence_equivalence/_index|L4931]]
uses the finite ordinary nonrepeating reciprocal estimate
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000]]
at its recorded author standing. For a positive ternary source,
bounded original completion is equivalent to divergence.
Under divergent input, $X/P$ is bounded above and away from zero.
Thus at cofinal valid reset cuts a bound on $R$ is exactly the original
source-divergence estimate in these coordinates.

This is an equivalent instrument, not a prohibition on attempting the
estimate. The next proof test is an original-conditioned inequality
for accumulated $R$, including every later parity mismatch and slope
increase, under the complete J9 minimum. A useful candidate must handle
the fixed-anchor depth-spike family and ordinary source cycles without
silently discarding either. Local clearing-mass savings may help pay
some factors, but no renewal theorem is available.

Neither this equivalence nor the minimum premise makes a cheaper common
future impossible as a proof method: constructing one would contradict
the hypothetical minimum. A cheaper divergent H1 source remains possible
under that premise, so complete future D remains an independent link.
