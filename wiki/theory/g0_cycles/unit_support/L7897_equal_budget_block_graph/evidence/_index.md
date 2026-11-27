---
name: theory/g0_cycles/unit_support/L7897_equal_budget_block_graph/evidence
desc: |
  Exact ordinary equations, complete finite block graphs, modular controls and bounded counterexample tests for the block-rigidity arguments.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T03:34:50Z
---

# theory/g0_cycles/unit_support/L7897_equal_budget_block_graph/evidence

[[theory/g0_cycles/unit_support/L7897_equal_budget_block_graph/_index|..]]

[[theory/g0_cycles/unit_support/L7897_equal_budget_block_graph/evidence/main.py|main.py]]: ...

***

Run `main.py` from the repository root through `uv run --no-sync python`.
It uses the shared `Checker` and exact Python integers and fractions.
The explicit guards also run under `python -O`. The full run is normally
under one minute. No quick mode omits required cases.

Inputs are explicit words, offsets and finite domains in `util/`. The
entry point reconstructs them on every run and writes disposable detailed
results only to ignored `output/exact.json`. No scratch path, cached
success, external theorem or independently reviewed premise is used.

Coverage includes ten complete block graphs; all fixed-anchor seed cuts
on the required controls; half-budget windows; the same-multiset ternary
cycle and its ordinary source at offset 34021; exact prime leakage;
the complete odd-start domains through 129 at offset 47 and through 23
at offset 115; 2600 distributed order-padding patterns; 2769 numerator
bounds; and 10240 exact manufactured ordinary block cycles of both signs.
The exchange test checks all 840 nontrivial exchanges among the six
length-three words of exponent sum five. Counterexample inputs remain
literal even where the finite search has no universal implication.

The all-length conclusions come from the accompanying proofs and the
finite graph reduction, not extrapolation from these test counts.
