---
name: research/models_computation/ct_finite_orbits/five_generators/evidence
title: A round trip through five canonical swaps
desc: |
  Construct the five pairs for a small example and follow 664
  exchanges from the encoding of 12 to that of 204 and back.
tags: []
sources: []
created: 2026-12-16T17:05:37Z
updated: 2026-12-16T17:05:37Z
---

# A round trip through five canonical swaps

[[research/models_computation/ct_finite_orbits/five_generators/_index|..]]

[[research/models_computation/ct_finite_orbits/five_generators/evidence/main.py|main.py]]: ...

***

Run from the repository root with the repository Python environment.

```sh
uv run --no-sync python wiki/research/models_computation/ct_finite_orbits/five_generators/evidence/main.py
```

The [construction and walk](util/round_trip.py) use Python integers and
exact fractions. Allow a few minutes. With `--quick` the same construction
checks only the initial transfer of twelve units of Z into 24 units of X
and its inverse, 28 exchanges each way.

The example uses $T=4,d=5,J=2$ with coefficient one and the cut at $h$
from the [[research/models_computation/ct_finite_orbits/five_generators/fixed_target_family|fixed family]].
The checker verifies the slopes, disjoint canonical progressions and
nesting congruence, then divides by the exact source step at each
exchange. It checks the final valuations and reverses the word.
The code adapts the draft's numerical check. Both versions were run.
This example tests one finite trajectory. The proof of
[[research/models_computation/ct_finite_orbits/five_generators/_index|completeness for five swaps]]
handles arbitrary inputs, unbounded trajectories and the choice of
parameters for the reduction.
