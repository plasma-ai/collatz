---
name: endrullis_grabmayer_hendriks_2009_fractran_productivity
title: "Endrullis--Grabmayer--Hendriks (2009): uniform FRACTRAN halting"
desc: |
  Theorem 2.2 proves Pi^0_2-completeness of FRACTRAN halting on every
  positive integer. This supplies the uniform source for the eight-generator
  class-transposition orbit reduction.
tags:
- collatz_computation
sources: []
license: reserved
created: 2026-11-04T00:00:00Z
updated: 2026-12-16T17:05:30Z
---

# Endrullis--Grabmayer--Hendriks (2009): uniform FRACTRAN halting

[[_index|..]]

***

Jörg Endrullis, Clemens Grabmayer and Dimitri Hendriks, *Complexity of
Fractran and Productivity*, CADE 2009, LNCS 5663, 371--387.
[DOI](https://doi.org/10.1007/978-3-642-02959-2_28);
[extended version arXiv:0903.4366v3](https://arxiv.org/pdf/0903.4366v3),
31 July 2009. The arXiv record, read on 2026-11-10, assigns the
[non-exclusive distribution license](https://arxiv.org/licenses/nonexclusive-distrib/1.0/),
recorded here as `reserved`; no repository redistribution permission is
established and no PDF is retained.

Theorem 2.2, page 5, states that uniform FRACTRAN halting is Pi^0_2-complete.
The quantifier ranges over every positive integer, including inputs outside
the intended simulation encodings. Definition 2.1 uses the first fraction
whose product is integral and halts when none applies. The hard instances
use strictly positive fractions; their list length is unrestricted.

The [[../wiki/research/models_computation/ct_finite_orbits/five_generators/_index|five-generator proof]]
uses the same uniform halting theorem, including in the
[[../wiki/research/models_computation/ct_finite_orbits/five_generators/coefficient|single-coefficient program]].
The [[../wiki/research/models_computation/ct_finite_orbits/six_generators|six-generator reduction]]
uses Theorem 2.2 to obtain uniform halting for unit counter changes,
then implements these changes through a geometric sum.
The [[../wiki/research/models_computation/ct_finite_orbits/eight_generators|eight-generator
reduction]] imports this theorem and proves its two-phase preprocessing,
suffix-mask synchronization and seven-row counter interpreter.
The [[../wiki/research/models_computation/ct_finite_orbits/nine_generators|nine-generator
reduction]] proves a separate increasing-program
preprocessing, ceiling-mask interpreter and finite-component construction.
The [[../wiki/research/models_computation/ct_finite_orbits/uniform_generators|ten-generator
reduction]] supplies a separate clock-only construction with globally
disjoint guards.

**Read status: claims checked; proof read, not independently verified.**
Section 2 of v3, pages 5--10, was read as text, including Definition 2.5,
Lemma 2.8 and the proof of Theorem 2.2. Page 5 was also inspected visually. The
theorem remains an external premise; its complete computability-theoretic
dependency chain is not independently reconstructed.
