---
name: theory/g1_tower/L3532_envelope_signed_packets
desc: "Fixed-width finiteness of strong signed packets when the charged ternary envelope may exceed the marked bank exponent."
tags: []
sources:
  - library/evertse_1984_sums_of_s_units
id: L3532
statement: |
  Fix a positive odd integer M, an integer r>=1, lambda>1 and kappa>0.
  There are finitely many tuples (E,V,x_0,...,x_(n-1)) with 1<=n<=r,
  x_0=b*M*2^u_0*3^e, x_i=c_i*2^u_i*3^v_i, all coefficients nonzero
  and prime to 6, all exponents nonnegative integers, e,v_i<=E,
  u_i<=V, min_i u_i=0, v2(sum_i x_i)=V>=1, and every nonempty
  subsum nonzero, for which V-lambda*log2(P)-kappa*E>1,
  where P=|b| product_i |c_i|.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T20:40:00Z
updated: 2026-10-26T20:44:35Z
---

# theory/g1_tower/L3532_envelope_signed_packets

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3532_envelope_signed_packets/_proof|_proof]]: Evertse's fixed-dimensional inequality bounds the charged envelope, coefficient product, and dyadic valuation.

***

The statement allows correction exponents larger than the marked bank
exponent e, provided the full envelope E is priced. It extends the
setting of [[theory/g1_tower/L3531_clock_bounded_signed_packets/_index|L3531]];
that claim is context, not an additional premise. The proof below applies
the published source inequality directly.

The width r, parameters lambda and kappa, and original positive integer
M are fixed. There is no effective cutoff, uniformity in r, or assertion
that an actual orbit supplies these packets. The marked bank cannot be
removed by deleting a zero subsum containing it.

## Standing and verification

Author-recorded proof, tier 0. No independent verification or Lean warrant
is claimed. Check the argument in [_proof.md](_proof.md) against
[[../library/evertse_1984_sums_of_s_units/_index|Evertse's published
Theorem 2]], retaining its height and outside-prime factors. The finite
normalization examples in the
[[research/spine_potential/g1_tower_kill_l527/resonance_transport/adaptive_packets/_index|adaptive-packet research]]
illustrate why a separate envelope is useful; they do not prove finiteness.

## Roadmap

The stated finiteness deduction is complete. The
[[research/spine_potential/g1_tower_kill_l527/resonance_transport/_index|whole-target sketch]]
still needs cofinal strong packets with controlled width at one original
integer. This claim supplies no such normalization estimate.
