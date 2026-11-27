---
name: theory/g0_cycles/L2582_coprime_mass_transport
desc: >-
  L2582: weighted cyclic transport with coprime total exponent and
  length has no nonzero rational vector balanced at every phase.
tags: []
sources: []
id: L2582
statement: >-
  Let K>=1, e_i>=1 be integers, E=sum e_i, gcd(E,K)=1, and let
  R on Q^K be defined by (Ra)_(i+1 mod K)=2^e_i*a_i. If
  sum_i(R^j a)_i=0 for every 0<=j<K, then a=0.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:07:01Z
updated: 2026-10-27T09:07:01Z
---

# theory/g0_cycles/L2582_coprime_mass_transport

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2582_coprime_mass_transport/_proof|_proof]]: A rational invariant subspace argument using the irreducibility of X^K-2.

***

The [proof](_proof.md) uses the irreducible polynomial X^K-2 after
rescaling a power of the transport operator.

**Verification record.** Complete author-recorded proof, tier 0, with
no independent review or formalization. It is noncomputational.

**Use in the construction.** For actual rows 2^e_i n_(i+1)=3n_i+q,
define F(a,k)=a.n+kq. Then

    3F(a,k)=F(Ra,3k-sum_i a_i).

Thus a nonzero tuple cannot keep zero mass for an entire coprime
period. The constant coordinate cannot be dropped. The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/_index|weighted
threshold argument]] records the specific failures and the open
nonlinear reselection. This proposition does not cover changing a
by additional operations and does not assert a result for gcd(E,K)>1.

## Roadmap

The fixed-transport statement is proved. A value-changing reselection
needs a new bound on its residue and real-size errors.
