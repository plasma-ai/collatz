---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/evidence/assets
title: Retained integral lifts
desc: |
  Four polynomial lifts and 53 return-minor combinations retain exact
  coefficients, complete content and certified precision for direct replay.
tags: []
sources: []
created: 2026-10-24T21:29:02Z
updated: 2026-10-24T21:29:02Z
---

# Retained integral lifts

***

[integral_lifts.json](integral_lifts.json) contains coefficients in
increasing degree order. `odd_content` is the power of three used to
clear a rational polynomial lift. In the two odd-saturation examples,
`total_evaluation_content` also includes the indicated lattice index
and power of two; `normalized_precision` pays for every factor of two.
The ordinary endpoint values and banks come from positive finite pd
completions, not from an assertion of infinite realization.

[return_minor_lifts.json](return_minor_lifts.json) contains literal
integer combinations of primitive generalized Hankel forms. Each term
specifies its row and column indices, primitive pair, certified input
precision, power-of-two multiplier and signed integer coefficient.
`common_precision` precedes the final complete content division;
`witness.precision` charges its full power of two. `max_lift_bits`
records the largest coefficient bit length, including negative
coefficients by absolute value. Sources and finite scope are defined
on [return_minors](../../return_minors.md), and all inputs are
recomputed by the entry point. These are successful witnesses chosen
from exact integer spans, not cached verdicts or claims of optimality.
