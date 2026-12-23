---
name: theory/models_computation/L14460_power_thresholds_in_the_lowest_burst_layer/evidence
desc: |
  Verify two integer vectors at every lift modulo 177147
  and bracket the lower endpoint of the root interval.
tags: []
sources: []
created: 2026-12-23T04:43:04Z
updated: 2026-12-23T04:56:43Z
---

# theory/models_computation/L14460_power_thresholds_in_the_lowest_burst_layer/evidence

[[theory/models_computation/L14460_power_thresholds_in_the_lowest_burst_layer/_index|..]]

[[theory/models_computation/L14460_power_thresholds_in_the_lowest_burst_layer/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/models_computation/L14460_power_thresholds_in_the_lowest_burst_layer/evidence/main.py
~~~

Both modes, including `--quick`, check all $177147$ lifts of
each vector. Allow a few seconds of CPU time. The standard
library and the repository checker suffice.

The files `assets/lower.txt` and `assets/upper.txt` give one
positive integer per line in increasing residue order from zero.
For a weight $(u/v)^{a/b}$ the check finds the largest $j$
with $j^b v^a\le10^{12b}u^a$, by integer bisection.
Use $j$ below and $j+1$ above in units of $10^{-12}$.
The same calculation bounds $3^{-157/214}$ from below
to test $4^{57/214}<1+3^{-157/214}$.

The comparisons use the explicit predecessor formula and
the tail bound in the [proof](../_proof.md). They do not
determine the exact threshold.
