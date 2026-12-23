---
name: theory/g1_tower/L14465_period_and_spread_of_unit_toll_cycles/evidence
desc: |
  Check five depth certificates with integer powers and
  rational arithmetic, including the bounds on logarithms
  and the sign of the period coefficient from depth 76.
tags: []
sources: []
created: 2026-12-23T04:42:44Z
updated: 2026-12-23T04:56:43Z
---

# theory/g1_tower/L14465_period_and_spread_of_unit_toll_cycles/evidence

[[theory/g1_tower/L14465_period_and_spread_of_unit_toll_cycles/_index|..]]

[[theory/g1_tower/L14465_period_and_spread_of_unit_toll_cycles/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g1_tower/L14465_period_and_spread_of_unit_toll_cycles/evidence/main.py
~~~

The optional `--quick` flag runs the same checks.
Both modes take about a second and use only the standard
library and the repository harness.

For each row in Section 3 of the [proof](../_proof.md),
the program computes the harmonic sum and period separator
and checks (6) using exact fractions and integer powers.
It also checks the bounds for $\ln2$ and $\log_2 3$ and
the power comparisons in Section 2 at depth 76. The proof
gives the extension to larger depths. The finite checks
do not establish the word count or the imported estimates.
