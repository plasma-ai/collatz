---
name: theory/g2_divergence/L4863_paid_triad_projective_carry_obstruction/evidence
title: An originally paid triad has unbounded projective carry — evidence
desc: Exact arithmetic checks and their finite mathematical scope.
tags: []
sources: []
created: 2026-10-27T14:20:00Z
updated: 2026-10-27T14:42:01Z
---

# An originally paid triad has unbounded projective carry — evidence

[[theory/g2_divergence/L4863_paid_triad_projective_carry_obstruction/_index|..]]

[[theory/g2_divergence/L4863_paid_triad_projective_carry_obstruction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L4863_paid_triad_projective_carry_obstruction/evidence/main.py
```

The entry point checks the exact cocycle and third-track elimination,
both sign witnesses, and six complete original instances with odd
k=3,5,7,9,11,21. It checks literal source prefixes, paid originals,
the endpoint formulas, normalized lower bound and whole displayed
forward floor. The unbounded family is established by the symbolic
proof, not extrapolated from the six instances. The run normally
takes a few seconds.

Full and quick modes perform the same checks. Python integers and Fraction
are exact; the repository Checker records explicit failures, including under
optimization. All required words and inputs are encoded in the program.
It reads no private paths, external assets, cached results or discovery logs,
and writes no output file. This is author evidence, not independent review.
