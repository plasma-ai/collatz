---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/additive_rotation_support/evidence
title: Exact evidence for additive rotation support
desc: |
  Reconstructs the retained rational cycles and original gcds, computes
  the small marked supports, checks the failed collision transport and
  strict mass descent, and certifies the large support capacity and
  the explicit conditional-consumer thresholds. Exact dual quotients
  and rounded carry controls test the denominator-one extraction.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T01:11:23Z
---

# Exact evidence for additive rotation support

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/additive_rotation_support/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/additive_rotation_support/evidence/main.py|main.py]]: ...

***

Run from the repository root in its prepared environment:

```sh
uv run --no-sync python -O wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/additive_rotation_support/evidence/main.py
```

The default is the full deterministic check, using Python integers,
fractions, bitsets and the shared `tools.Checker`. Allow a few seconds.
No output file is written, and optimization does not disable checks.

`assets/transport_controls.json` holds the complete exponent words for
the two positive rational controls, their least numerators and forcing
denominators. They were obtained by exact iteration of the integer map
\(a\mapsto(3a+q)/2^{v_2(3a+q)}\), then rotated to their minima.
The checker reconstructs their states independently from those retained
words and initial values, verifies all divisions, distinctness, exact
valuations, closure, primitivity, and the stated extrema and sums.
It recomputes the original cycle numerator and conductor, so the
assertion \(g=\Delta/q\) does not rely on calling an arbitrary
modulus the original gcd. Coprime cells certify full marker rank
through the proof on the owning transport page.

For the 26-letter control it computes the complete marked support by
cardinality-indexed integer bitsets, and its projection by their union.
For the 6687-letter control it proves only the stated upper capacity,
which already refutes the trial growth bound; it does not enumerate
\(2^{6687}\) subsets. The short six-letter collision, its marker
drift and the failed normalized coefficient-mass decrease are checked
directly. A small exact polynomial-support check uses the actual
incoming-edge targets; an intentionally shifted target assignment
must fail the identity. The trivial and attained negative controls
test the domain restrictions.

The two-period family at parameters \((8,9)\) is reconstructed from
its defining decoration to check the support-capacity consequence of
the already retained family. This does not reverify its all-parameter
proof. Endpoint and decreasing-ratio comparisons check the numerical
inputs for the unmarked \(K\ge2048\) and marked \(K\ge4096\)
conditional consumers; the owning page supplies the infinite-tail
argument. No external source proof, uniform inverse theorem, or
integral-cycle exclusion is certified by these finite checks.

The dual-height helper independently recomputes all positional numerators
of three short words. It enumerates all 1120 nonzero dual classes at
conductors 295, 47 and 781, testing the cyclic equations, unit coordinates,
exact image/kernel sizes and integer-height condition for reduced
denominators 59, 47 and 1. The displayed six-letter collision is solved
by exact cyclic recurrence, rounded, and paired with its original
numerators; arbitrary signed roundings test the retained conductor factor.
The complete 295-class quotient also verifies that its least nonzero
fractional height is 66/59 at class 27, so the positive simplex is empty
despite nonintegrality and distinct rational states above one.
The repeated trivial word supplies the positive height-one control.
The factorial comparison checks the endpoint of the elementary
large-dimension volume obstruction, whose continuation is proved in prose.
