---
name: theory/models_computation/tao_power_rate/L14399_shorter_depths_at_odd_peaks/evidence
desc: |
  Recompute the occupation grid, the integral tail comparisons
  and every placement of the minimum in a cycle block.
tags: []
sources: []
created: 2026-12-23T02:48:04Z
updated: 2026-12-23T03:18:23Z
---

# theory/models_computation/tao_power_rate/L14399_shorter_depths_at_odd_peaks/evidence

[[theory/models_computation/tao_power_rate/L14399_shorter_depths_at_odd_peaks/_index|..]]

[[theory/models_computation/tao_power_rate/L14399_shorter_depths_at_odd_peaks/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14399_shorter_depths_at_odd_peaks/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14399_shorter_depths_at_odd_peaks/evidence/main.py --quick
~~~

Full mode takes about ten seconds with Python and the repository
tools. All inputs are integers in the program. Integer and rational
arithmetic check 14,113 grid points from $2^{71}$ to $2^{512}$,
the rounded integral subtotal $622296008/10^{10}$, the tail
inequalities and the least rounded sum $440739522/10^6$ over
306 positions of a block minimum. Quick mode assumes the grid
subtotal and repeats the other comparisons.

The [[theory/models_computation/tao_power_rate/L14399_shorter_depths_at_odd_peaks/_proof|proof]] justifies the bounds on the
counts and their use in the cycle comparison. The program
does not test an extra cycle, an escape, the external coverage
below $2^{71}$ or the existence of a later loss.
