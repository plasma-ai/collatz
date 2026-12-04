---
name: theory/models_computation/pair_trace/L6063_inverse_mass_escape/evidence
desc: "Exact replay of the finite certificates for L6063."
tags: []
sources: []
created: 2026-10-28T03:50:00Z
updated: 2026-10-28T04:07:35Z
---

# theory/models_computation/pair_trace/L6063_inverse_mass_escape/evidence

[[theory/models_computation/pair_trace/L6063_inverse_mass_escape/_index|..]]

[[theory/models_computation/pair_trace/L6063_inverse_mass_escape/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6063_inverse_mass_escape/evidence/main.py`
from the repository root. Full and quick modes run the same checks, using
exact integer and rational arithmetic. Runtime is normally below one minute
and memory below 1 GiB. The repository Python environment is required.
No search result or cached success is accepted in place of the replay.

The input domain and checked clauses are the complete source pool through 10000 for the root-seven flux, its analytic tail, and 24 literal inverse layers.
The written proof, rather than the finite cases, supports the infinite
assertions. These checks supply no independent verification tier.
