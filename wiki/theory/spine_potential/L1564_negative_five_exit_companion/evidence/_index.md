---
name: theory/spine_potential/L1564_negative_five_exit_companion/evidence
desc: Exact positive words and original-height comparisons for the exit companion, with exponent lifts and finite negative-shadow separation.
tags: []
sources: []
created: 2026-10-28T03:25:00Z
updated: 2026-10-28T03:25:00Z
---

# theory/spine_potential/L1564_negative_five_exit_companion/evidence

[[theory/spine_potential/L1564_negative_five_exit_companion/_index|..]]

[[theory/spine_potential/L1564_negative_five_exit_companion/evidence/main.py|main.py]]: ...

***

Run the main.py entry point with the repository Python environment.
The default and --quick modes run the same small exact checks.
They replay original and donor words, compare every original prefix
height on selected members of the proved family, and construct the
exponent congruences for the finite-clock obstruction. Modular shadow
checks avoid constructing integers with exponentially many digits.

All witnesses are generated from the displayed formulas. No cached
orbit completion, machine-local input or numerical logarithm is used.
Explicit checks also run under Python optimization. The analytic
proof, not the finite sample, supplies the universal quantifiers.
