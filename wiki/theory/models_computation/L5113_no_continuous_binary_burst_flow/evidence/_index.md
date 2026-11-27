---
name: theory/models_computation/L5113_no_continuous_binary_burst_flow/evidence
desc: "Exact rational expanding centers, positive integer quotient paths, arithmetic correction failures, and the four control cycles."
tags: []
sources: []
created: 2026-10-26T08:45:00Z
updated: 2026-10-26T08:53:13Z
---

# theory/models_computation/L5113_no_continuous_binary_burst_flow/evidence

[[theory/models_computation/L5113_no_continuous_binary_burst_flow/_index|..]]

[[theory/models_computation/L5113_no_continuous_binary_burst_flow/evidence/main.py|main.py]]: ...

***

From the repository root:

    uv run --no-sync python wiki/theory/models_computation/L5113_no_continuous_binary_burst_flow/evidence/main.py

The checker constructs all 64 centers for j=1,...,4 and odd residues
modulo 32, and checks their rational sign, congruences and literal
positive integer paths. It checks the three correction families on
their declared finite grids, the first two bursts of the sparse family
for odd r=3,...,51, and the four positive control cycles. Inputs are
embedded, arithmetic is integral or rational, and runtime is a few
seconds or less. No saved output is required. The infinite statement
is the prose proof, not an extrapolation of the finite grid.
