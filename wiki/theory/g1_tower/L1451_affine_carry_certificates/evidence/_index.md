---
name: theory/g1_tower/L1451_affine_carry_certificates/evidence
desc: |
  Exact affine-carry certificate checks, three retained finite-word witnesses,
  endpoint identities and positive cyclic controls. No lattice search is trusted.
tags: []
sources: []
created: 2026-10-24T17:50:42Z
updated: 2026-10-24T17:58:34Z
---

# theory/g1_tower/L1451_affine_carry_certificates/evidence

[[theory/g1_tower/L1451_affine_carry_certificates/_index|..]]

[[theory/g1_tower/L1451_affine_carry_certificates/evidence/main.py|main.py]]: ...

[[theory/g1_tower/L1451_affine_carry_certificates/evidence/witnesses.json|witnesses.json]]: ...

***

Run `main.py` from the repository root through `uv run --no-sync python`.
It uses exact integers and fractions and reads only `witnesses.json`
beside it. The witnesses specify the parity words, reset windows and
integer vectors; hexadecimal strings encode mathematical coefficients.
They are inputs, not cached success output.

For each word the checker reconstructs every composed carry and affine
bank, verifies both integer carry annihilators, checks a nonzero affine
determinant, and proves the advertised bound by cross multiplication.
It independently constructs the least prefix realizer and runs its
actual orbit through every supplied letter. The universal bound rests
on the written proof, not on checking this one realizer.

The other checks cover 2187 common-endpoint rows with exponents 1 through
3 and all three control maps, the explicit full-rank seed-7 zero exception,
three cyclic period maps and the separate 3x-1 fixed point.

The witnesses were found by integer kernel reduction followed by reduction
of the two-dimensional affine image. The research page gives that algorithm.
The checker needs no reduction library and makes no assertion about an
unbounded sequence of such certificates.
