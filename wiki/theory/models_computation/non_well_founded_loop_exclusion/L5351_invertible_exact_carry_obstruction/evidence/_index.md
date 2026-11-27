---
name: theory/models_computation/non_well_founded_loop_exclusion/L5351_invertible_exact_carry_obstruction/evidence
desc: "Exact arithmetic tests of the carry reduction, canonical formula, finite residue phases and singular boundary examples."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T17:58:03Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5351_invertible_exact_carry_obstruction/evidence

[[theory/models_computation/non_well_founded_loop_exclusion/L5351_invertible_exact_carry_obstruction/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5351_invertible_exact_carry_obstruction/evidence/main.py|main.py]]: ...

***

The entry point is [main.py](main.py). It uses rational matrix arithmetic
to test the exact reductions on arithmetic polynomial, finite residue,
rotating and Jordan-block examples. A residue-modulo-3 example has singular
ternary maps and a nonconstant weak Collatz potential. The check of that
potential exhausts the six residue/parity classes; it is not a sample-based
universal assertion. A singular projection example also tests why a
finite exception cannot simply be discarded without invertibility.

The general obstruction is the written proof on the owning claim. These
finite examples are calibration and counterexample tests of its scope.
