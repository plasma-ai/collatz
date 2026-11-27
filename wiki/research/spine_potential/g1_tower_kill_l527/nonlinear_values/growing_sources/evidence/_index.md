---
name: research/spine_potential/g1_tower_kill_l527/nonlinear_values/growing_sources/evidence
title: Exact growing-source evidence
desc: Portable full-source witnesses, prescribed sign guards, content and cost checks, specialization deflation, structural controls and two regenerated finite failures.
tags: []
sources: []
created: 2026-10-27T12:00:00Z
updated: 2026-10-27T12:18:31Z
---

# Exact growing-source evidence

[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/growing_sources/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/growing_sources/evidence/main.py|main.py]]: ...

***

Run the complete check from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/nonlinear_values/growing_sources/evidence/main.py
```

It normally takes a few minutes and uses one computational thread.
Exact Python integers and fractions and the repository's FLINT dependency
carry the checks. The existing compressed-source support also imports
mpmath for display. The same command with `python -O` must still reject
failed obligations. No network, private paths, cached success output or
installed optimizer is needed. Products are written only to ignored
`output/`.

The required inputs are:

- `assets/full_source_witnesses.json`: seven complete literal sources
  selected by integer contact-kernel reduction, including strict
  Thue-Morse, the complete filler, all three cyclic controls, and both
  a root-preserving and a nonzero digit-bank control.
- `assets/prescribed_witnesses.json`: twelve complete sources selected
  by graded contact kernels or by a real candidate direction followed
  by exact integer rounding. Five contain the prescribed low-degree
  coefficient, three are cyclic controls, and the remaining four
  check the graded or critical-height construction. Case identifiers
  describe the discovery parameters; they are not external input files.
- The defining equations and fixed parameter sets in `util/`, together
  with the retained helper modules under the sibling
  `compressed_sources/evidence/util/`, regenerate the two larger finite
  failures. No large discovery log is an evidence input.

The checker rebuilds the defining series from the words, verifies each
literal source and its cleared original-bank image, takes the gcd of all
image coefficients, and recomputes the entire source norm. Direct rational
evaluation determines every claimed exact dyadic residual order; its
omitted integer-coefficient tail starts beyond that order. Zero residuals
carry only certified lower bounds. The prescribed witnesses additionally
check every formal contact equation and each finite sign bound. Bounded
root lists are recomputed by direct evaluation, and the very large strict
bound is covered by a coefficient sign guard. An incremented claimed
valuation is deliberately rejected.

Further exact checks cover $240$ deflation cases and three inflations
of an actual strict witness; the five formal relation boxes; the complete
filler identity; the formal H1 tail counterexample; Thue-Morse periodicity
controls; and the entropy inequality used in L3509. The relation modulus
is verified prime. Full rank modulo that prime excludes a rational kernel
only in the specified finite box. The known periodic and artificial
nonlinear controls are retained. The two wider-source tests reconstruct
$240$ circuit/reduction rows and $180$ shifted/deflated rows, checking
the exact transformations and original-source costs.

The evidence supports the finite statements in
[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/growing_sources/prescribed_directions|the direction tests]]
and [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/growing_sources/scope_and_failures|the failed repairs]].
It does not establish an optimum, an infinite root-separation theorem,
a specialized theta value theorem, or L527. The infinite statements of
L3507--L3512 rest on their separate author-recorded proofs. This package
is author evidence and carries no independent verification tier.
