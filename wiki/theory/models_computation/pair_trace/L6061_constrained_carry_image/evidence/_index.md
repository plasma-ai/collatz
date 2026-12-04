---
name: theory/models_computation/pair_trace/L6061_constrained_carry_image/evidence
desc: "Exact replay of the finite certificates for L6061."
tags: []
sources: []
created: 2026-10-28T03:50:00Z
updated: 2026-10-28T04:07:35Z
---

# theory/models_computation/pair_trace/L6061_constrained_carry_image/evidence

[[theory/models_computation/pair_trace/L6061_constrained_carry_image/_index|..]]

[[theory/models_computation/pair_trace/L6061_constrained_carry_image/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6061_constrained_carry_image/evidence/main.py`
from the repository root. Full and quick modes run the same checks, using
exact integer and rational arithmetic. Runtime is normally below one minute
and memory below 1 GiB. The repository Python environment is required.
No search result or cached success is accepted in place of the replay.

The input domain and checked clauses are the constrained quotient images, actual narrow-support family, fixed-width projective pairs and signed controls.
The written proof, rather than the finite cases, supports the infinite
assertions. These checks supply no independent verification tier.
