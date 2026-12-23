---
name: theory/models_computation/tao_power_rate/L14307_survivor_frequencies_at_five/evidence
desc: |
  The forward grid, both reverse partitions and rational checks
  of the margins at multiplier five.
tags: []
sources: []
created: 2026-12-23T00:40:27Z
updated: 2026-12-23T00:40:27Z
---

# theory/models_computation/tao_power_rate/L14307_survivor_frequencies_at_five/evidence

[[theory/models_computation/tao_power_rate/L14307_survivor_frequencies_at_five/_index|..]]

[[theory/models_computation/tao_power_rate/L14307_survivor_frequencies_at_five/evidence/main.py|main.py]]: ...

***

Run from the repository root with a C++20 compiler called `c++`
supporting 128-bit integers. Allow a few seconds and 100 MB.

~~~sh
nice -n 19 uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14307_survivor_frequencies_at_five/evidence/main.py
~~~

The [entry point](main.py) runs `paper/checks/survivors.py` with
assertions enabled. It checks the minima for all $500$ forward
cells and $1026$ reverse intervals at each offset with
`paper/checks/survivors.cpp`. The rational calculations
bound the errors and the final products. The
[[theory/models_computation/tao_power_rate/L14307_survivor_frequencies_at_five/_proof|proof]]
justifies the continuation and interpolation estimates.
