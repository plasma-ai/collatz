---
name: theory/models_computation/L9546_injective_signed_gap_spectrum
desc: "Signed ternary gap coordinates are injective, yielding an exact Fourier product whose magnitudes alone cannot certify a source-specific empty intersection."
tags: []
sources: []
id: L9546
statement: |
  For a length-k guarded gap word, let Q=3^k, s_i=i plus the number of B
  letters in the first i positions, and a_i=3^(i-1)*2^(-s_i) modulo Q at each B
  position i. The map (delta_i) -> -sum a_i*delta_i modulo Q is injective
  on delta_i in {-1,0,1}; its image is the survivor residue set S_w.
  Thus |S_w|=3^(number of B), and the unnormalized Fourier transform
  of its indicator at every integer frequency t is
  product_i (1+2*cos(2*pi*t*a_i/Q)).
  For any two nonempty subsets A,S of a finite cyclic group, some
  translate S+c intersects A although translation preserves all Fourier
  magnitudes and cyclic spacing of S. Those translation-invariant data
  alone cannot certify emptiness uniformly over translates.
status: proved
tier: 0
depends_on:
  - L9541
created: 2026-10-28T05:32:03Z
updated: 2026-10-28T05:32:03Z
---

# theory/models_computation/L9546_injective_signed_gap_spectrum

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9546_injective_signed_gap_spectrum/_proof|_proof]]: First differing ternary valuation proves uniqueness of signed digits; translation shows why a Fourier magnitude estimate loses the original endpoint phase.

[[theory/models_computation/L9546_injective_signed_gap_spectrum/evidence/_index|evidence/]]: Exact signed-coordinate injectivity checks and a translated suffix control with the original source budget retained.

***

Author-recorded theorem, tier 0. The [proof](_proof.md) isolates the exact
phase information that an origin-sensitive argument must retain. It uses
the signed congruence characterization below.
Its [evidence](evidence/_index.md) checks injectivity and native guards
for all words through length six and replays an exact split-set example.

**Dependency roles.** The residue-support characterization is supplied by
[[theory/models_computation/L9541_exact_guarded_composition_certificates/_index|L9541]].

## Roadmap

The finite-group identities and information obstruction are complete at
author standing. The phase-sensitive floor problem remains in the
[[research/record_depth_duality/characteristic_hard_factors/arithmetic|arithmetic sketch]].

This obstruction concerns information retained by a proposed estimate.
An arbitrary translate is not claimed to be another admissible factor at
the prescribed endpoint. Phase-sensitive Fourier estimates remain open.
