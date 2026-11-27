---
name: research/models_computation/odd_cycle_interpolation/evidence
title: "Exact odd-cycle interpolation checks"
desc: "Deterministic rational checks of the controls, higher Newton obstructions, delay constructions, modular trajectory lifts, and cyclic algebras."
tags: []
sources: []
created: 2026-10-27T08:36:32Z
updated: 2026-10-27T08:36:32Z
---

# Exact odd-cycle interpolation checks

[[research/models_computation/odd_cycle_interpolation/_index|..]]

[[research/models_computation/odd_cycle_interpolation/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/research/models_computation/odd_cycle_interpolation/evidence/main.py
```

The full check takes seconds to tens of seconds and uses exact integers
and fractions. It has no external inputs, network access, saved success
dependencies, or output files. All witnesses are embedded as exponent
words or initial labels, and every claimed cycle is reconstructed with
its actual 2-adic valuations. Failures give a nonzero exit, including
under Python optimization.

Coverage includes all seven controls, their complete Newton coefficients
and signed shift identities, the 31/121 trajectory pair, two cancellation
witnesses, isometric rational words at lengths 3,9,27, least delays and
cardinal interpolation on controls, the one-marker family at lengths
3 through 12, integer-valued polynomials at periods 5,7,10,27, integer
trajectory lifts at precisions 3 through 8, denominator variation at
precisions 1 through 4, pair spacing on the multiplier-3 controls,
the exact 19/5 algebra, residue generators of split algebras at ranks
1,2,3,4,5,7, the period-four relabeling, and the stated p=5,7 examples.

These are finite author checks of the examples in the
[[research/models_computation/odd_cycle_interpolation/_index|interpolation analysis]]
and [[research/models_computation/odd_cycle_interpolation/repairs|repair analysis]].
The universal implications in L5920 and L5921 and the general families
are proved in prose. This program neither establishes integer-cycle
exclusion nor audits Pezda's theorem or the other analysis's finite
period consumer. Discovery censuses are not used as premises.
