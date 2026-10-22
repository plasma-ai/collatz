---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/reciprocal_correction/evidence
title: Exact numerator-correction controls
desc: |
  Complete words and rows for a fixed-jet comparison and a free
  short-span certificate, with the formula-defined actual-scale
  repair and the checker runtime closure.
tags: []
sources: []
created: 2026-10-21T10:19:15Z
updated: 2026-10-21T10:19:15Z
---

# Exact numerator-correction controls

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/reciprocal_correction/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/reciprocal_correction/evidence/main.py|main.py]]: ...

***

[main.py](main.py) checks the finite controls for the
[numerator-correction argument](../_index.md). The default and
`--quick` have identical coverage. From the repository root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/reciprocal_correction/evidence/main.py
```

The arithmetic is integer or rational, with one python-flint thread.
The expected runtime is a few seconds. The checker writes nothing
and needs no optimizer, discovery search, private path or cached
output. Failed obligations exit nonzero, including under Python -O.

- `assets/jet_rows.json` retains the complete M=128 period word,
  both polynomials of its 49-bit repair, and both polynomials of
  its coprime 388-bit fixed-jet row. The checker reconstructs the
  repair, verifies full contact and both different jet lengths,
  and checks prefix positivity and the conductor functional.
  A separate formula reconstructs the sparse repair with multiplier
  (1-z)(1-2z), verifying that exactly two positions of the
  original low jet change. The same check runs at the actual scale.
- `assets/short_span_row.json` retains the complete M=64 word,
  every coefficient of 18 short contact rows, the rational
  numerator-cone weights, the rounding scale and integer weights,
  and both resulting integer polynomials. All these equations,
  prices and relative inequalities are checked directly. The
  successful direction uses one of the retained generators.
- The n=13 case is specified by formulas in `main.py`: d=19,
  M=6899, L=4311, h=1293, t=4, p=2590 and m=1721.
  Every binary transition and every contact coefficient is checked.
  The conductor comparison against D^(M/4)2^(5M) is exact,
  using integer powers rather than floating-point logarithms.
- `assets/runtime_closure.json` names the checker, its input files,
  loaded repository modules, external and standard-library modules,
  and the environment files. It is an input inventory, not evidence
  of successful execution.

These are author checks. The unbounded exclusion and its sharp
repair rest on the written proof and the stated tier-0 L756
conductor premise. The finite short-span example gives no
arbitrary-word selection theorem and no independent tier.
