---
name: theory/g2_divergence/div/L14350_short_rises_and_falls_at_polynomial_heights/evidence
desc: |
  Check the two rotation return words at spread eight, the cubic
  counts of offset differences for both spreads and the strict
  inequalities for the two exponents.
tags: []
sources: []
created: 2026-12-23T00:41:46Z
updated: 2026-12-23T01:03:31Z
---

# theory/g2_divergence/div/L14350_short_rises_and_falls_at_polynomial_heights/evidence

[[theory/g2_divergence/div/L14350_short_rises_and_falls_at_polynomial_heights/_index|..]]

[[theory/g2_divergence/div/L14350_short_rises_and_falls_at_polynomial_heights/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/div/L14350_short_rises_and_falls_at_polynomial_heights/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/div/L14350_short_rises_and_falls_at_polynomial_heights/evidence/main.py --quick
~~~

Allow a few seconds. Both modes use the repository harness, integers
and exact fractions. The full run tests all binary masks against the
four baseline words in
[[theory/g2_divergence/div/L14350_short_rises_and_falls_at_polynomial_heights/_proof|Sections 2 and 5 of the proof]].
It computes offsets by summing the contributions of the ones, then
counts ordered pairs by their difference. It checks the two phase
cells at $7/19$, the binary sums at spread eight, the ternary
decoding at spread $24/5$, the collision cost modulo eight and the
two exponent bounds. Quick mode omits the spread-eight blocks.

The reduction to those cells, the product bounds, the arithmetic
separation and the passage to long segments are proved on paper.
