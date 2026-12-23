---
name: theory/spine_potential/L14473_linear_horizon_for_band_future_comparison/evidence
desc: |
  Verify eight entropy tangents, the tilted binomial cost
  and the common onset by rational inequalities.
tags: []
sources: []
created: 2026-12-23T04:44:33Z
updated: 2026-12-23T04:56:43Z
---

# theory/spine_potential/L14473_linear_horizon_for_band_future_comparison/evidence

[[theory/spine_potential/L14473_linear_horizon_for_band_future_comparison/_index|..]]

[[theory/spine_potential/L14473_linear_horizon_for_band_future_comparison/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/spine_potential/L14473_linear_horizon_for_band_future_comparison/evidence/main.py
~~~

Both modes take about a second. The optional `--quick` flag
runs the same checks. The program uses the standard library
and repository checker. It bounds logarithms by rational
partial sums and geometric tails as in the [proof](../_proof.md),
tests the binomial exponent and derivative, evaluates the
eight tangents and checks that the margin absorbs the
polynomial at the common onset. The classification by cut
dates and the counting argument are proved on paper.
