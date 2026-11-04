---
name: research/models_computation/ct_finite_orbits/evidence
title: Evidence for class-transposition finite-orbit arguments
desc: |
  Finite exact checks of finite computation components, the class-transposition
  graph compiler, exceptional payloads, the 15-generator count, and the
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

`fixed_generators.py` contains the thirteen modified interpreter branches,
one budget connector, the arithmetic program encoder and the sparse
residue-class compiler. It compares the branch table with separately written
sequential semantics on 98,304 configurations, checks 654 literal reader
starts and 1,296 decoder cases, and exercises 605 source-program gadget cases.

Two complete CRT program codes have 272 and 270 decimal digits. The checks
verify 1,238 nondivisor identities, 708 reader starts and 92 decoder boundary
cases, including cleanup and marker entry. These checks use exact divisibility
and accelerated arithmetic; they do not expand the enormous compiled integer
powers for those program codes. Literal transposition tests use small parameter
tuples. This distinction is necessary for interpreting the computational scope.

The graph checks explore 128 complete small-budget predecessor components,
with 912 vertices and 144 endpoint tests. They include source trajectories
that reach the marker cycle, a periodic trajectory avoiding it, and a trajectory
that halts without reaching it. These examples test the terminal and connector
arguments; they do not prove them for every component.

The compiler checks the arithmetic bases, all 105 pairwise multiplier
distinctions and exactly fifteen distinct canonical transpositions. Five
parameter tuples each exercise 70 signed progression families, 484 semantic
source configurations and 6,776 sparse-guard checks. The cases include invalid
control pairs, partial composite base factors, negative residuals and the
zero-payload pair. The finite checks do not establish two-counter universality
or Korec's prime-existence lemma and do not replace the proof for all integers.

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
