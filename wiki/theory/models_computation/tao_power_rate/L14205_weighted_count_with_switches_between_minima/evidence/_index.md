---
name: theory/models_computation/tao_power_rate/L14205_weighted_count_with_switches_between_minima/evidence
desc: |
  Check the inverse comparisons through length eleven and the
  weights of all direct edges and switches. The direct automaton
  has 1,030 states and 2,422 edges.
tags: []
sources: []
created: 2026-12-22T23:04:56Z
updated: 2026-12-22T23:09:24Z
---

# theory/models_computation/tao_power_rate/L14205_weighted_count_with_switches_between_minima/evidence

[[theory/models_computation/tao_power_rate/L14205_weighted_count_with_switches_between_minima/_index|..]]

[[theory/models_computation/tao_power_rate/L14205_weighted_count_with_switches_between_minima/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14205_weighted_count_with_switches_between_minima/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14205_weighted_count_with_switches_between_minima/evidence/main.py --quick
~~~

Allow a few seconds. The program uses integers and fractions in
the repository environment. No input files are required.

The full check implements the
[[theory/models_computation/tao_power_rate/L14205_weighted_count_with_switches_between_minima/_proof|offset comparison and the weight calculation]].
At each length $1\le k\le11$ it computes the maximum scaled offset
for each terminal residue modulo $3^k$ using costs one through six.
It composes all $3^k$ words on $1,2,4$ in forward order and checks
their offsets against these maxima. A losing word is a minimal
exclusion exactly when both its prefix and suffix of length $k-1$
pass all their tests. At length three the check also identifies
both exclusions and compares the paths to $53$.

The program builds the states from the resulting 573 minimal
exclusions and recomputes every allowed labeled edge. It checks
the extrema of the weights at iteration 19 and the least decrease
from there to iteration 20. The scalar tests compare the exponent
with $4/5$ and the geometric sum for all switches with the slack
on the direct edges.

Quick mode stops at length six. It retains the exponent and switch
sum tests but skips the automaton and weight iteration.
Neither mode tests any hypothetical component missing one. The
transfer to projected minima, the bound for arbitrary finite lists
and the limit on growing intervals use the proof.
