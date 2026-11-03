---
name: research/models_computation/ct_finite_orbits/evidence
title: Evidence for class-transposition finite-orbit arguments
desc: |
  Finite exact checks of the bounded-simulation wrapper, the class-transposition
  graph compiler, exceptional payloads, the 960-generator count, and the
  two-generator arithmetic criterion on small moduli. These checks supplement
  the proofs and make no universal termination assertion.
tags: []
sources: []
created: 2026-11-03T00:00:00Z
updated: 2026-11-03T22:01:37Z
---

# Evidence for class-transposition finite-orbit arguments

[[research/models_computation/ct_finite_orbits/_index|..]]

[[research/models_computation/ct_finite_orbits/evidence/fixed_generators.py|fixed_generators.py]]: ...

[[research/models_computation/ct_finite_orbits/evidence/main.py|main.py]]: ...

[[research/models_computation/ct_finite_orbits/evidence/two_generators.py|two_generators.py]]: ...

[[research/models_computation/ct_finite_orbits/evidence/verify/_index|verify/]]: Scoped independent mathematical examinations, with exact subjects, dates,
assumptions, attack accounts and reproducible checks. These reports do not
assert a claim tier or independently establish imported universality results.

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/ct_finite_orbits/evidence/main.py
```

Use the repository Python environment for the shared evidence harness. The
individual check modules also run standalone with Python 3.10+ and its standard
library. The run takes seconds and exits nonzero on failure. Running with
assertions disabled is rejected.

`fixed_generators.py` independently implements direct register steps and their
residue-class compilation. Its finite checks cover arbitrary initial control
phases and small register values for a halting toy program, a nonhalting toy
prefix, signed cofactor labels, positive and zero clock values, zero payloads,
unused state codes, and large loading parameters. An eight-register toy table
with 32 maximum-cost instructions attains the bound of 960 generators. This
table checks the counting formula; it is not a transcription of U32 and does
not establish universality.

`two_generators.py` implements the complete decision procedure with exact gcd
and Chinese remainder arithmetic. It checks all 2415 unordered pairs of class
transpositions whose moduli are at most six, including repeated generators:
2132 have only finite orbits and 283 have an infinite orbit. Both algorithmic
cases occur, including the fully crossing case. For pairs classified finite,
it checks return of the starts -30,...,30 with a cutoff of 20000 steps. Every
negative answer supplies an infinite-orbit witness certified by the theorem;
the script checks 100 distinct iterates of its word. The cutoffs are finite
consistency tests, not bounds asserted by the theorem. The examples include
unbounded finite orbits, a four-step infinite ray, and a product of order 840.

The universal conclusions rest on the mathematical arguments in
[[research/models_computation/ct_finite_orbits/fixed_generators|the fixed-generator
reduction]] and
[[research/models_computation/ct_finite_orbits/two_generators|the two-generator
criterion]], with the external source assumptions and limits recorded there.
