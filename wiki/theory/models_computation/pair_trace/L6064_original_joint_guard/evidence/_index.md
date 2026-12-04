---
name: theory/models_computation/pair_trace/L6064_original_joint_guard/evidence
desc: "Exact replay of the finite certificates for L6064."
tags: []
sources: []
created: 2026-10-28T03:50:00Z
updated: 2026-10-28T04:07:35Z
---

# theory/models_computation/pair_trace/L6064_original_joint_guard/evidence

[[theory/models_computation/pair_trace/L6064_original_joint_guard/_index|..]]

[[theory/models_computation/pair_trace/L6064_original_joint_guard/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6064_original_joint_guard/evidence/main.py`
from the repository root. Full and quick modes run the same checks, using
exact integer and rational arithmetic. Runtime is normally below one minute
and memory below 1 GiB. The repository Python environment is required.
No search result or cached success is accepted in place of the replay.

The input domain and checked clauses are 1911 complete ternary pullback comparisons, the two complete positive-source pools, full guards, auxiliary windows and both cycle controls.
The written proof, rather than the finite cases, supports the infinite
assertions. These checks supply no independent verification tier.
