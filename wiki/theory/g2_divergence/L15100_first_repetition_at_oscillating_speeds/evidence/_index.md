---
name: theory/g2_divergence/L15100_first_repetition_at_oscillating_speeds/evidence
desc: |
  Check all eleven polynomial inequalities and the endpoint
  estimates for the first repetition bound.
tags: []
sources: []
created: 2026-12-25T02:32:09Z
updated: 2026-12-25T02:32:09Z
---

# theory/g2_divergence/L15100_first_repetition_at_oscillating_speeds/evidence

[[theory/g2_divergence/L15100_first_repetition_at_oscillating_speeds/_index|..]]

[[theory/g2_divergence/L15100_first_repetition_at_oscillating_speeds/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L15100_first_repetition_at_oscillating_speeds/evidence/main.py
~~~

Both the default and `--quick` check the same comparisons in a
few seconds. The [program](main.py) uses the repository checker,
SymPy over the rationals, Python integers and exact fractions.

The inputs come from Sections 3 to 8 of the
[[theory/g2_divergence/L15100_first_repetition_at_oscillating_speeds/_proof|proof of L15100]].
For each of the eleven rows in Section 8 the program clears the
denominators, checks the degree and expands the transformed
polynomial on each specified interval. It tests all coefficients,
including the two endpoint values, on all eighteen intervals.
The program also checks the bounds on the constants and the
linear endpoint test. The reduction to these comparisons and the
argument for varying starts remain mathematical steps in the proof.
