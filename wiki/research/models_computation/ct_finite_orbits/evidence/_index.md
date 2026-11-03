---
name: research/models_computation/ct_finite_orbits/evidence
title: Evidence for class-transposition finite-orbit arguments
desc: |
  Finite exact checks of the bounded-simulation wrapper, the class-transposition
  graph compiler, exceptional payloads, the 26-generator count, and the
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
individual check modules also run standalone with Python 3.11+ and its standard
library. The run takes seconds and exits nonzero on failure. Running with
assertions disabled is rejected.

`fixed_generators.py` implements direct U19 instructions, their seventeen
compressed branches, the restart wrapper and the sparse residue-class compiler.
It checks the compressed branches on all 65,536 combinations of four control
states and seven register values in {0,1,2,3}, together with the register
invariant and the strict rank between monitored transitions. The raw
instruction graph outside those four states is also checked to be acyclic.

The wrapper check covers 98,415 arbitrary initial configurations for the
halting input (0,1), with all nine register values in {0,1,2} and each of the
five nonterminal states. A 10,000-step run for input (0,0) checks successive
restart budgets. The compiler checks the arithmetic bases, exactly 26 distinct
letters, canonical class pairs, parameter-dependent guards, signed residual
integers, omitted guard cases, zero payloads and unused state codes for four
parameter pairs. These finite checks do not establish the imported
universality theorem or replace the argument for arbitrary configurations.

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
