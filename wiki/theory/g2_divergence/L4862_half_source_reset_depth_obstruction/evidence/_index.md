---
name: theory/g2_divergence/L4862_half_source_reset_depth_obstruction/evidence
title: Unbounded output depth after an originally paid unit reset — evidence
desc: Exact arithmetic checks and their finite mathematical scope.
tags: []
sources: []
created: 2026-10-27T14:20:00Z
updated: 2026-10-27T14:42:01Z
---

# Unbounded output depth after an originally paid unit reset — evidence

[[theory/g2_divergence/L4862_half_source_reset_depth_obstruction/_index|..]]

[[theory/g2_divergence/L4862_half_source_reset_depth_obstruction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L4862_half_source_reset_depth_obstruction/evidence/main.py
```

The entry point checks six exact symbolic convergent completions,
q=2,3,4,6,10,50. It verifies the ternary integrality congruence,
positive size, full original input and half-source output cylinders,
full depth fifteen, output lower bounds and all original prefix
multipliers. Very large powers of two are kept as integer exponent
expressions, with exact modular arithmetic; they are never allocated.
The all-q statement follows from the powers-of-two unit argument in
the proof. The run normally takes a few seconds.

Full and quick modes perform the same checks. Python integers and Fraction
are exact; the repository Checker records explicit failures, including under
optimization. All required words and inputs are encoded in the program.
It reads no private paths, external assets, cached results or discovery logs,
and writes no output file. This is author evidence, not independent review.
