---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/contracting_substitution/evidence
title: Exact rational-substitution checks
desc: |
  Reconstructs ten fixed words, their signed states and cut polynomials,
  the full quotient-algebra norm, exact ordered cancellation and dyadic
  valuations. Repeated trivial, negative unit and positive rational
  controls retain their distinct domains.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T10:38:07Z
---

# Exact rational-substitution checks

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/contracting_substitution/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/contracting_substitution/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/contracting_substitution/evidence/main.py
```

The full deterministic run takes a few seconds and writes no files.
Its ten explicit words comprise six repeated trivial controls, two
actual negative unit cycles, and two positive rational cycles. Exact
integer and Fraction arithmetic reconstructs the original numerator,
all states, two consecutive cut polynomials, and the full multiplication
determinants. No field component or conductor factor is discarded.

The checker verifies the polynomial division before quotienting, the
rational quadratic substitution, its exact substitution error, ordered
error cancellation, both sides of the full norm identity, and the
unpaired valuation at every control. On coprime cells where the
unique minimum is negative it checks the paired valuation formula too.
Integral controls additionally check the powers-of-two denominator and
original-conductor numerator divisibility. Rational controls do not
receive that assertion. Fixed valuations distinguish the seven-letter
negative cycle from the positive rational three-letter word, and a
wrong sign in the paired expression fails the cancellation witness.

The [general proofs](../_index.md), including the qualified coprime-tail
denominator bound, are mathematical arguments, not finite extrapolations
from these controls. This author evidence by Plasma AI does not
reverify L328's source, establish a size saving, exclude integral
cycles, or confer an independent tier.
