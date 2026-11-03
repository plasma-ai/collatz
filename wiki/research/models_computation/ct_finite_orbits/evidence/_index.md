---
name: research/models_computation/ct_finite_orbits/evidence
title: Evidence for class-transposition finite-orbit arguments
desc: |
  Exact arithmetic checks of the complete two-generator finite-orbit decision
  procedure, with a small-modulus census, explicit infinite-orbit witnesses
  and independent reconstruction of the routing and four-step maps.
tags: []
sources: []
created: 2026-11-03T00:00:00Z
updated: 2026-11-03T22:20:22Z
---

# Evidence for class-transposition finite-orbit arguments

[[research/models_computation/ct_finite_orbits/_index|..]]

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

The universal conclusion rests on
[[research/models_computation/ct_finite_orbits/two_generators|the two-generator
argument]]. The bounded trajectory checks supplement that proof.
