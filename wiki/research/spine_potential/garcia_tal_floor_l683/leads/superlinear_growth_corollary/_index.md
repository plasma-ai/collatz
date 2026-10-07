---
name: research/spine_potential/garcia_tal_floor_l683/leads/superlinear_growth_corollary
desc: |
  Lead: the super-linear growth corollary of the
  landed L683 kernel terms -- full-orbit reciprocal summability plus
  orbit injectivity come for free from the compiled terms, and
  together they force the divergent orbit's sorted values to grow
  super-linearly in counting order. The corollary is genuinely a
  counting-function statement, not pointwise growth: a plan assuming
  the pointwise form will misprice. Tier 0.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-08-05T00:00:00Z
updated: 2026-10-07T21:15:54Z
---

# research/spine_potential/garcia_tal_floor_l683/leads/superlinear_growth_corollary

[[research/spine_potential/garcia_tal_floor_l683/leads/_index|..]]

***

**Status: open.** Tier-0 lead: a corollary of the landed L683 kernel
terms, with the distinction between counting growth and pointwise
growth stated explicitly.

## Where it points

On a divergent positive T-orbit, the orbit values grow super-linearly
**in the counting sense**: sort the orbit's values increasingly as
`y_1 < y_2 < …`; then `y_n / n -> infinity` — equivalently, the orbit's
counting function `N(X) = #{k : x_k <= X}` satisfies `N(X) = o(X)`
with the ratio going to zero at every linear profile.

## What it rests on

Both inputs come for free from the compiled L683 terms — no new
mathematics, only assembly:

- **full-orbit reciprocal summability** — the "in fact the full
  actual-orbit reciprocal sum converges" clause of the L683 row (tier
  0, read live), compiled in
  `lean/Collatz/SpinePotential/L683_GarciaTalFloor/QualitativeTarget.lean`;
- **orbit injectivity on divergent orbits** — the compiled
  `orbit_injective_of_tendsto_atTop_plain` (defined in
  `lean/Collatz/G2Divergence/OddPointExtraction.lean` and applied in
  the same module), which makes
  the sorted-value sequence well-defined with `n` distinct positive
  integers at most `y_n`.

From convergent `sum_n 1/y_n` over increasing positive integers, any
linear recurrence `y_n <= C n` at infinitely many `n` puts a block of
at least `n/2` terms each of size at least `1/(C n)` cofinally into the
tail — a non-vanishing tail mass contradicting convergence. That is
the whole proof shape; the mint is one page over the two compiled
terms.

## The mispricing warning (the lead's sharpest content)

The corollary is genuinely a **counting-function** statement, not
pointwise growth. Nothing here gives `x_k >= f(k)` along the orbit
clock for any super-linear `f`: a divergent orbit dips below its
earlier values along the clock, and the pointwise form is not a consequence of
summability plus injectivity. **A plan assuming the pointwise form
will misprice** — any consumer must spend the corollary through the
sorted-value/counting coordinate, never the orbit clock.

## What would upgrade it

Minting the corollary as its own claim row with the one-page proof
from the two compiled terms, evidence exercising the sorted-value
coordinate on reference orbits. Distinct from — and far below — the
open occupancy-ceiling target
[[research/spine_potential/no_divergent_orbit_l529/leads/strengthened_gt_ceiling/_index|strengthened_gt_ceiling]]
(`O(log X)` odd points below `X`), which that lead records as untouched
ground: this corollary is the cheap free tier of the same
summability-to-counting direction, not a step toward the logarithmic
ceiling's strength.
