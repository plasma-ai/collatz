---
name: theory/models_computation/weak_proper_interpretations/L8297_periodic_transport_and_phases
desc: "Actual periodic numerals transport by multiplication three; invertible finite-dimensional digit representations have finitely stabilized 3-adic residue spans."
tags: []
sources: []
id: L8297
statement: |
  For a t-bit word of value a, D=2^t-1, 0<a<D and 3a not
  divisible by D, multiplication 3m+2 transports a repeated
  block to the block of value 3a mod D after at most two
  transient bottom blocks, with top prefix 3p+floor(3a/D).
  For a finite-dimensional digit representation invertible on
  its reached span, the eventual residue spans modulo 3^j
  stabilize at some finite level. In an affine representation
  with a weak value L+Q(z), positive definite Q, periodic
  spectral rates can only decrease under the resulting
  combined block-and-prefix-phase transport; they are equal
  on cycles of that combined map. If each digit matrix is a
  polynomial in each of its positive powers, every odd-modulus
  residue span equals the whole reached span.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T22:41:00Z
updated: 2026-10-27T23:04:38Z
---

# theory/models_computation/weak_proper_interpretations/L8297_periodic_transport_and_phases

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8297_periodic_transport_and_phases/_proof|_proof]]: Carry initialization, finite residue-span stabilization, and spectral transfer with its actual visibility condition.

[[theory/models_computation/weak_proper_interpretations/L8297_periodic_transport_and_phases/evidence/_index|evidence/]]: Exact integer carries, residue phases, and exhaustive rational cycle means in a specified 729-pair box.

***

The [proof](_proof.md) gives the carry identity and the precise
visibility hypotheses for spectral transfer. Stabilization is
existential: no effective bound or plateau stopping criterion is
asserted. In a nontrivial phase system, a cycle of block values
alone need not be a cycle of the combined transport.

The [evidence](evidence/_index.md) replays literal integer transport,
its boundary case, the modulo-nine phase counterexample, and an exact
729-case weighted-permutation test. That finite test uses unclipped
linear radii; a common expanding rescaling places it in the clipped
expanding regime. It is not a classification of all real matrices.
Whole-space cycle equalities also require the stated visibility
hypotheses; the rescaling does not establish residue blindness.

All conclusions are author-recorded, tier 0. For a unipotent odd
map, the stronger
[[theory/models_computation/weak_proper_interpretations/L8291_unipotent_mod_three_visibility/_index|reached-space visibility theorem]]
also handles singular zero maps without these invertibility assumptions.

## Roadmap

The stated result has no remaining mathematical gap; its stabilization is existential, as stated above.
