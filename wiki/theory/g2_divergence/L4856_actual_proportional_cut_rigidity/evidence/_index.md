---
name: theory/g2_divergence/L4856_actual_proportional_cut_rigidity/evidence
title: Actual cut and omitted-hypothesis controls
desc: Exact ordinary-pair enumeration under three maps and explicit unit, offset and pole-side counterexamples.
tags: []
sources: []
created: 2026-10-27T11:20:00Z
updated: 2026-10-27T11:29:12Z
---

# Actual cut and omitted-hypothesis controls

[[theory/g2_divergence/L4856_actual_proportional_cut_rigidity/_index|..]]

[[theory/g2_divergence/L4856_actual_proportional_cut_rigidity/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L4856_actual_proportional_cut_rigidity/evidence/main.py
```

Full and quick modes run the same finite checks, normally within a minute.
The inputs are all pairs with both originals in 1..80, restricted to
ternary-unit or quinary-unit inputs as appropriate, for at most 50 actual
steps. The maps are 3x+1, 3x-1 and 5x+1, with only positive states retained.
The checker recomputes unit-cut weight conservation, single-one slopes and
the absence of two different gaps at a nondyadic slope in that finite set.

Separate exact witnesses verify the positive pair (535,321), five varying
long-window offset examples and three pole-side slope-changing examples.
The signed positive inverse chain is also checked. These examples test
omitted hypotheses; they are not noncoalescing positive Collatz orbits.
The universal cut and finite-mantissa assertions are the written algebraic
proof, not inferred from enumeration.

All inputs are in `main.py`. The entry point uses Python integers,
Fraction and the repository Checker with explicit failures active under
optimization. It reads no external assets, private artifacts, caches or
previous success logs and writes no result file. This is author evidence,
not independent verification.
