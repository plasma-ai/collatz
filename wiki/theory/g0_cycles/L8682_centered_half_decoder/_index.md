---
name: theory/g0_cycles/L8682_centered_half_decoder
desc: "L8682: Complete centered affine half-period coverage fails at every actual phase of a primitive gcd-two rational unit cycle."
id: L8682
statement: >-
  Every primitive positive rational unit cycle of odd-row length
  K=2k and exponent sum E=2B, with gcd(K,E)=2 and minimum at least
  five, whose actual half traversal is an odd cyclic list of padded
  R_B returns as defined in L8681, has an actual phase value x_i
  and a positive alpha in Z[1/6] such that alpha(x_i+1)-1 is the
  initial value of a literal positive-exponent unit word of length
  k, sum B, and exact closure.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T11:35:00Z
updated: 2026-10-28T11:49:59Z
---

# theory/g0_cycles/L8682_centered_half_decoder

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8682_centered_half_decoder/_refutation|_refutation]]: Complete centered affine half-period coverage fails at every actual phase of a primitive gcd-two rational unit cycle.

***

The [refutation](_refutation.md) gives the exact scope.
The [[research/g0_cycles/shared_integer_values/cyclic_return_decoders/_index|return-decoder sketch]] explains its role in literal period descent.

**Standing.** Author-recorded, tier 0. No independent review or proof of L526
is asserted. The uniform source and decoder suppliers remain open.

## How to verify

Read the argument and run the [[research/g0_cycles/shared_integer_values/cyclic_return_decoders/evidence/_index|exact return, word and
control evidence]] from the repository root. The default command includes the
complete finite obstructions; the reduced mode does not check L8682.

## Roadmap

The stated counterexample is complete at author standing.
The [[research/g0_cycles/shared_integer_values/cyclic_return_decoders/_index|whole-target coverage and compatibility gaps]] are separate
obligations, not consequences of this result.
