---
name: research/g2_divergence/b1/power_law_size_floor_l81/doors/density_clash
desc: |
  Open door: push the uniform floor exponent theta to 1 (positive
  lower density somewhere) to clash with the zero-density inventory
  and conclude B is empty. Fenced twice: counting-grade inputs alone
  cannot force the complementary ceiling (relabeling covariance +
  two-track witness), and the missing invariant is +1-specific --
  the named candidate is excursion control.
tags: []
sources: []
status: open
created: 2026-07-23T20:55:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/b1/power_law_size_floor_l81/doors/density_clash

[[research/g2_divergence/b1/power_law_size_floor_l81/doors/_index|..]]

***

The terminal target this claim points at: the literature's
zero-density statements kill any positive-density bad set, so if the
floor exponent theta could be pushed to 1 -- positive lower density
of B somewhere -- nonemptiness of B would be outright contradictory
and B would be proved empty. L81's theta = 9/40 (and the sharpened
27/64 of
[[theory/g2_divergence/b1/L104_sharpened_power_floor/_index|L104]]) are far
from that; the exact residual gap to a contradiction is the exponent,
nothing else in the chain.

Two fences bound what can walk through this door:

- **Covariance fence
  ([[theory/g2_divergence/b1/L53_relabeling_covariance/_index|L53]], the
  relabeling lemma).** Uniform-theta counting floors transfer
  under order-isomorphic relabelings with the exponent preserved --
  so any argument reaching a density conclusion from floor-grade
  input alone would transfer to relabeled systems where the
  conclusion is false. An exponent-only route cannot close the gap.
- **Two-track fence
  ([[theory/g2_divergence/b2/L49_two_track_witness/_index|L49]], the
  witness construction).** A two-track witness system matches the
  counting-grade statistics while carrying a model-internal bad set
  of positive lower density -- so no argument consuming only
  counting-grade/statistics-grade inputs can force ANY nontrivial
  density ceiling on the bad set. The missing input is +1-specific.

The named candidate for that missing +1-specific invariant is
**excursion control**: an upper bound on
#{n <= x in Pred(m) : the odd chain from n to m exceeds x} -- a
within-window bound alone is known insufficient, and the drift
identity of
[[theory/g2_divergence/b1/L10_parity_words_above_floor/_index|L10]] (parity
words above the floor)
is the natural in-corpus language for pricing an excursion, which IS a
positive-drift segment above scale. Two other faces of plausibly the
same invariant are on record: relabeling-covariance-breaking and
+1-specificity of basin-density control; whether the three faces are
one invariant is open.

This door is the mission shape the size-floor family exists to
serve, with the fences telling any entrant exactly which input
grades are already known to be insufficient.
