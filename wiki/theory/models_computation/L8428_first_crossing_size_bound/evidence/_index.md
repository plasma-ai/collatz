---
name: theory/models_computation/L8428_first_crossing_size_bound/evidence
desc: "Exact input bounds through 970 odd steps and every odd ordinary first crossing through input 100,000, with native controls."
tags: []
sources: []
created: 2026-10-28T04:10:00Z
updated: 2026-10-28T04:12:46Z
---

# theory/models_computation/L8428_first_crossing_size_bound/evidence

[[theory/models_computation/L8428_first_crossing_size_bound/_index|..]]

[[theory/models_computation/L8428_first_crossing_size_bound/evidence/main.py|main.py]]: ...

***

[main.py](main.py) recomputes the entire finite remainder. It
uses exact integers and fractions, the standard library and the
repository's shared Checker interface. There are no external data
files, cached outputs, imported theorem checks or private inputs.

The full domain is K=1,...,970 and the 49,999 odd inputs from
three through 100,000. K=971 is checked to delimit the range.
Every source is followed to its first coefficient crossing with a
hard 2,000-step failure cap. The observed maximum is 135 steps.
The program checks the final affine identity, carry bound and
strict endpoint descent, and preserves the native control cycles.

Expected runtime is a few seconds. No quick mode is provided.
All failed mathematical obligations exit nonzero under ordinary
and optimized Python. This is author evidence, not independent
verification or an unbounded orbit calculation.
