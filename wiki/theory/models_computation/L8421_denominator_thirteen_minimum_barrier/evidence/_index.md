---
name: theory/models_computation/L8421_denominator_thirteen_minimum_barrier/evidence
desc: "Exact native-offset enumeration of all possible smaller denominator-thirteen minima."
tags: []
sources: []
created: 2026-10-27T23:00:00Z
updated: 2026-10-27T23:01:52Z
---

# theory/models_computation/L8421_denominator_thirteen_minimum_barrier/evidence

[[theory/models_computation/L8421_denominator_thirteen_minimum_barrier/_index|..]]

[[theory/models_computation/L8421_denominator_thirteen_minimum_barrier/evidence/main.py|main.py]]: ...

***

`main.py` checks the complete 120-element range, repetition within 42
transitions, the reached cycle types, and the 24 distinct rows of the
obstruction. All inputs are the explicit finite range and cycle printed
in the proof; no search output or cached success is consumed. The proof
supplies the implication from this finite check to every possible smaller
minimum, without a period bound. Arithmetic is exact Python integer
arithmetic with the repository's `tools.Checker`; there are no external
dependencies beyond the prepared repository environment.
