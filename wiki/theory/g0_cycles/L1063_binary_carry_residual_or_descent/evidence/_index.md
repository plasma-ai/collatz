---
name: theory/g0_cycles/L1063_binary_carry_residual_or_descent/evidence
desc: "Exact binary-decoration, local-residual, mechanical-unit and admissible-descent checks, including perturbation and map controls."
tags: []
sources: []
created: 2026-10-24T18:00:00Z
updated: 2026-10-24T18:01:37Z
---

# theory/g0_cycles/L1063_binary_carry_residual_or_descent/evidence

[[theory/g0_cycles/L1063_binary_carry_residual_or_descent/_index|..]]

[[theory/g0_cycles/L1063_binary_carry_residual_or_descent/evidence/main.py|main.py]]: ...

***

Run `main.py` from the repository root with `uv run --no-sync python`.
All inputs are generated from the explicit parameters in that file.
The arithmetic uses integers and exact fractions. Expected runtime is
a few seconds; no external data or optional dependency is required.

The checks reconstruct every binary decoration of lengths 1 through 10
on bases $(t,a)=(5,8),(41,65)$, verify every available local residual,
and classify the constant and alternating exceptions. Direct whole-word
reconstruction checks the copy-boundary implementation. A one-bit defect
of the two-period grid verifies both the failed fixed five indices and
the adaptive three-coordinate repair. Mechanical rotation differences
are checked against their exact single-unit formula, including large and
noncoprime parameters. A base outside the size hypothesis retains an
exact residual larger than one. Integer control cycles are reconstructed
for both signs and both multipliers.

The symbolic proof establishes the infinite statement. These are author
checks, not an independent verification record or a finite substitute for
the proof.
