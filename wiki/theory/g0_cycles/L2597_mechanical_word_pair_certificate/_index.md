---
name: theory/g0_cycles/L2597_mechanical_word_pair_certificate
desc: 'L2597: a primitive lower mechanical word of exponents one and two has an explicit pair difference with smooth numerator, excluding integer closure.'
tags: []
sources: []
id: L2597
statement: >-
  Let K>=2, 0<B<K, gcd(B,K)=1 and D=2^(K+B)-3^K>0.
  Set e_i=1+floor((i+1)*B/K)-floor(i*B/K) for 0<=i<K,
  and let n_i/D be the cyclic solution of the literal unit rows
  2^e_i*y_(i+1)=3*y_i+1. If 1<=s<K satisfies s*B=1 modulo K,
  t=K-s-1, and S_t=sum_(i<t)e_i, then
  n_s-n_0=3^(K-t-2)*2^(S_t+1). In particular the common reduced
  denominator is D>1 and this pair difference has core 1/D<1.
  No positive integer unit cycle has this exponent word or a rotation.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T17:30:00Z
updated: 2026-11-26T21:53:56Z
---

# theory/g0_cycles/L2597_mechanical_word_pair_certificate

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2597_mechanical_word_pair_certificate/_proof|_proof]]: An adjacent transposition between mechanical rotations changes one numerator monomial and gives a strict pair certificate.

***

The [proof](_proof.md) uses one adjacent transposition between two
rotations. It covers the stated mechanical family, without asserting
that all low-complexity exponent words have this form.

**Verification record.** Complete author-recorded proof, tier 0.
The [[research/g0_cycles/shared_integer_values/weighted_thresholds/balanced_cuts/evidence/_index|exact
checker]] verifies the formula in all 2846 eligible cells with K<=150.
The finite checks are not the proof of its unbounded statement.
No independent review or priority over cycle literature is claimed.

## Roadmap

The mechanical family is excluded. A general pair supplier is false
on the retained 3073 near-return word, as recorded in the
[[research/g0_cycles/shared_integer_values/weighted_thresholds/balanced_cuts/_index|weighted
cut comparison]]. Coverage of general words remains open.
