---
name: theory/models_computation/source_elimination/L12434_positive_affine_power_obstruction/evidence
title: "Evidence for the positive affine-power obstruction"
desc: "Exact literal replay of the source and the complete 26-exponent charge table, the nonzero ordinary merger, and the four control cycles."
tags: []
sources: []
created: 2026-10-29T13:30:00Z
updated: 2026-10-29T13:44:27Z
---

# Evidence for the positive affine-power obstruction

[[theory/models_computation/source_elimination/L12434_positive_affine_power_obstruction/_index|..]]

[[theory/models_computation/source_elimination/L12434_positive_affine_power_obstruction/evidence/main.py|main.py]]: ...

***

Run `main.py` by the command on the claim card, from the repository root.
It uses the shared Checker, Python integers and fractions, and the full
literal words in `assets/trajectories.json`. Expected runtime is below one
second. The finite bound F<27 is proved on the proof page; the execution
checks every remaining exponent, rather than extrapolating a search.

The asset's words were obtained by direct iteration from the stated
integers. They are witnesses to replay, not cached success. Failed parity,
early termination, wrong counts, missing exponents or an incorrect charge
table cause failure under ordinary Python and under `python -O`.
The independent-clock merger and all four control cycles are also replayed.
No independent verification or claim about the special packet progression
is supplied by this evidence.
