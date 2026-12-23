---
name: theory/models_computation/tao_power_rate/L14305_the_first_multiplier/evidence
desc: |
  The integer calculation of the central sum, the finite middle
  band and three averages, with rational checks on the margins.
tags: []
sources: []
created: 2026-12-23T00:07:32Z
updated: 2026-12-23T00:07:32Z
---

# theory/models_computation/tao_power_rate/L14305_the_first_multiplier/evidence

[[theory/models_computation/tao_power_rate/L14305_the_first_multiplier/_index|..]]

[[theory/models_computation/tao_power_rate/L14305_the_first_multiplier/evidence/main.py|main.py]]: ...

***

Run from the repository root with a C++17 compiler called `c++`
supporting 128-bit integers. Allow a few seconds and 100 MB.

~~~sh
nice -n 19 uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14305_the_first_multiplier/evidence/main.py
~~~

The [entry point](main.py) runs `paper/checks/parity.py` with
assertions enabled. The check uses all five outputs of
`paper/checks/parity.cpp` and the rational margins for the
phase error, central truncation and two infinite tails. The
[[theory/models_computation/tao_power_rate/L14305_the_first_multiplier/_proof|proof]]
justifies each truncation and the interpretation of the outputs.
