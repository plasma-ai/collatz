---
name: theory/models_computation/pair_trace/L6040_dense_boundary_joins/evidence
desc: "Actual parity replay and full conductors check the two joining families, while complete small-source trajectories decide all doubled boundaries for the retained counterexample."
tags: []
sources: []
created: 2026-10-27T17:50:00Z
updated: 2026-10-27T17:59:44Z
---

# theory/models_computation/pair_trace/L6040_dense_boundary_joins/evidence

[[theory/models_computation/pair_trace/L6040_dense_boundary_joins/_index|..]]

[[theory/models_computation/pair_trace/L6040_dense_boundary_joins/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6040_dense_boundary_joins/evidence/main.py
```

Default and `--quick` run the same full finite checks, normally under
ten seconds and below 1 GiB. Dependencies are Python and the repository
`tools` package. Arithmetic is exact; every check remains active under
`-O`. No disposable output or private path is an input.

`main.py` constructs sixteen CRT-compatible actual sources, eight
in each family, at $d=2,3,4,5,8,12,24,48$. It replays every
intermediate parity, the doubled tail, the complete incoming head and
the full endpoint equation. It checks the relative gains exactly,
the fixed witnesses $(303,239)$ and $(159,111)$, and the failure of
the same doubled tail for multiplier five.

For the all-$j$ doubled-boundary counterexample at 27 it completes
every possible source $1,\ldots,27$ to its first repeated state.
Every visited endpoint of the form $2^j(28)-1$ is checked, along with
the cycle clock that bounds all later repeats. Source positivity and
the written carry bound justify that this covers every candidate head,
including lengths beyond the finite enumeration. A nonclosed path
exceeding the safety brake fails. Auxiliary pools at seven, 31 and
159 calibrate the negative and positive cases.

These finite family tests support the general displayed formulas,
not a claim of all-start coverage. They are author checks, not an
independent verification.
