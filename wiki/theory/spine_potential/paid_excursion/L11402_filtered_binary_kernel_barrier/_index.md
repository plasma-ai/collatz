---
name: theory/spine_potential/paid_excursion/L11402_filtered_binary_kernel_barrier
title: "L11402: Binary Hankel heights beyond every fixed exponential"
desc: "Explicit normal binary Hankel windows exclude every prescribed short integer relation while forcing superexponential spanning height."
tags: []
sources: []
id: L11402
statement: |
  For every integer Q>=2 there is a sequence M_k tending to infinity
   and binary words e^(k) of length 3M_k-1 such that, for
   A_k=(e^(k)_(i+j))_(i<M_k,j<2M_k), the matrix
   H_(M_k+1)=(e^(k)_(i+j))_(i,j<=M_k) is nonsingular and every
   nonzero c in ker_Z A_k satisfies sum_j|c_j|>=2Q-1.
   If h_k is the infimum, over all finite integer rational-spanning
   sets B of ker_Q A_k, of max_(c in B)||c||_infinity,
   then log(h_k)/M_k tends to positive infinity.
status: proved
tier: 0
lean: Collatz.L11402.claim
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-11-06T20:43:05Z
---

# L11402: Binary Hankel heights beyond every fixed exponential

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L11402_filtered_binary_kernel_barrier/_proof|_proof]]: Explicit normal binary Hankel windows exclude every prescribed short integer relation while forcing superexponential spanning height.

***

This is an author-recorded construction, tier 0. The [proof](_proof.md)
 gives the words and a lower bound on every spanning set. Its finite
 positive native realizers change with the horizon and have an explicit
 source lower price. No infinite positive native source is constructed.
 The declaration named in the `lean:` field, `Collatz.L11402.claim`,
 exists in the Lean corpus and passes the axiom audit (propext,
 Classical.choice, Quot.sound; no sorry, no native_decide). It keeps the
 binary circulant of the proof and the same word shape, and replaces the
 mod-2 Fourier and generating-function steps by integer arguments: a
 separation by the invertible circulant, a descent for the phase folds,
 and a root-of-unity count for the Hankel determinant. No `Fidelity.lean`
 pins and no independent whole-statement fidelity audit of that
 declaration are retained (no report, grade or decision record naming its
 subject date, paths, scope and verdict), so the card stays
 author-recorded (tier 0).

## Verification

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/evidence/_index|local evidence entry point]] recomputes the exact finite checks and controls. Its finite coverage does not replace the proof or confer independent standing.

## Roadmap

The statement is settled at author scope; the source-dependent upper price remains open.
The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/kernel_prices|kernel-price argument]] states the remaining implications and failed suppliers.
