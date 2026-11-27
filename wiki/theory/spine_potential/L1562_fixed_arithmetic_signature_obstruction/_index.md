---
name: theory/spine_potential/L1562_fixed_arithmetic_signature_obstruction
desc: "Arbitrarily long positive record shadows exclude every scalar potential consisting of increasing height plus a fixed finite arithmetic signature."
tags: []
sources: []
id: L1562
statement: |
  Let T be shortcut Collatz and S its first-record successor, with S(n)=0
  when the orbit repeats before exceeding n. Fix finite lists of nonzero
  integer polynomials, primes and positive residue moduli. On positive
  integers where the polynomials are nonzero, let Phi list their valuations
  at those primes and their residues, and optionally the integer's own
  residues, at those moduli. For every strictly increasing real-valued H
  and every real-valued function F of Phi, W(n)=H(n)+F(Phi(n)) fails to be
  nonincreasing on all positive first-record edges whose endpoints lie in
  its domain. More precisely, for any finite requested repetition count
  there is a positive integer path made of native first-record blocks
  A=1 and B=011, with nonzero selected polynomials at every record vertex, identical
  Phi at each full A^d B word boundary, and strictly increasing boundaries.
  The original integer may depend on the requested count; no infinite
  positive orbit is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T15:48:00Z
updated: 2026-10-27T17:07:11Z
---

# theory/spine_potential/L1562_fixed_arithmetic_signature_obstruction

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L1562_fixed_arithmetic_signature_obstruction/_proof|_proof]]: Finite CRT neighborhoods of distinct negative rational centers preserve fixed arithmetic features along expanding literal record words.

***

The [proof](_proof.md) constructs finite ordinary integer record paths
using the native blocks $A=1$ and $B=011$. Their endpoints have identical
fixed arithmetic signatures and strictly increasing real values.

The function of the signature is arbitrary and need not be linear,
continuous, bounded or computable. The signature itself is fixed and finite,
and the monotonicity requirement is global. This excludes one proposed
closure of the record-cut route; it does not supply or refute no divergence.

[[theory/models_computation/L7705_finite_colour_core_obstruction/_index|L7705 already supplies the finite-chain negative-center mechanism]]
for fixed affine ternary valuations and arbitrary finite colours, with eventual
cell monotonicity and strict Q decrease. The present variant retains the same
mechanism, allows polynomial valuations at any fixed finite set of primes,
and excludes weak monotonicity on record edges for the narrower additive
form H+F(Phi). It is not a new stopping construction. The proof below is
self-contained; this comparison adds no dependency or verification tier.

[[theory/models_computation/pair_trace/L7759_linear_valuation_corrector_obstruction/_index|L7759 excludes a different corrector class]]:
it treats linear time-dependent future valuations with a sublinear window
and a particular drift inequality. The present theorem allows arbitrary
signature functions but only a fixed signature and global first-record
monotonicity. Neither result is used as a premise for the other.

## Verification

Author-recorded, tier 0. The
[[research/spine_potential/source_record_rank/evidence/_index|exact finite shadows]]
replay all parities, first-record guards, valuations and residues for four
positive sources. The proof supplies the arbitrary finite signature and
horizon quantifiers. No infinite positive shadow or independent tier is claimed.

## Roadmap

The declared scalar class is excluded.
[[research/spine_potential/source_record_rank/_index|Source-cohort certificates]]
remain outside the global monotonicity requirement. Their universal
construction, and ranks using the whole word or a changing source label,
remain open.
