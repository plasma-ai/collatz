---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/evidence
title: "Exact signed selection evidence"
desc: "Reconstruct full native words and divisors, complete finite families, all 1533 offset-149 cuts and symbolic canonical seed costs without private inputs."
tags: []
sources: []
created: 2026-10-29T02:15:00Z
updated: 2026-10-29T02:34:52Z
---

# Exact signed selection evidence

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/_index|..]]

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/evidence/main.py|main.py]]: ...

***

From the repository root run:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/evidence/main.py

The default runs every check; there is no reduced quick mode. Runtime is
under 30 seconds. Dependencies are Python's standard library, SymPy and
the repository's evidence helpers in `tools`. Arithmetic uses integers, exact fractions
and modular powers. Required inputs are the literal words, starting labels
and finite domains in util/. They are author-constructed mathematical
witnesses, reconstructed by native edges and full affine data on every run.
No prior output, private path, large expanded seed or external service is
required. Every obligation raises on failure even under Python -O.

## Checked scope

- L9606's whole target numerator identity, both signs, exact native phases
  and height interval; offset-5 and offset-13 calibrations, plus the new
  factor-7 descent at offset 25.
- Complete same-signature controls, including all 330 length-11 weight-7
  words for 3x-1; all 150 pairs and triples of offset-5 rotations for
  L9608; the exact composite-order and window-entropy counterexamples.
- The original offset-235 complete admissible-r range and the six first
  divisor inequalities. The prose recurrence, not finite testing, proves
  their all-r scope. Terminal unit insertion is checked separately.
- The literal seed-123 unit trace, offset-13 and offset-233 arbitrary
  endpoint certificates, and every domain/count in the finite source-only
  join table. The join is complete only for the declared capped family.
- The entire graph below 496 at offset 71, every possible positive-t
  terminating-seed candidate, their exact nonterminating fates and the
  signed repair. Exhausted orbit limits fail; they are never exclusions.
- L9607's exact integer tail bases and the maximum-cut native replays.
  Its analytic tail proof is in the claim; L9583's imported measure is
  explicitly outside the computation's warrant.
- L9609's complete graph on 1<=x<2^21, both full native word equations,
  conductors and every one of the 1533 primitive cuts. Each canonical seed
  is built by prime-adic lifting and compared as an exact symbolic integer.
  The least actual seed and least positive-h seed are checked separately.
  Two- and three-period repeats supply first tests; the proof treats all
  repeats. Small explicit completions independently check the symbolic
  routine, including the 151-bit unit seed.

These are author checks, not independent verification or a universal unit
selection theorem. Native offsets are never divided away to assert ordinary
unit integrality. The seed-only costs and map-general failures retain their
stated domains.
