---
name: theory/models_computation/L11181_constant_quadratic_calibrations
title: "Two nonresonant constant-tape quadratic calibrations"
desc: "Explicit tail annihilators prove 2-adic irrationality for the constant and eventually constant reset and two-exponential sources."
tags: []
sources: []
id: L11181
statement: |
  Let epsilon_k in {0,1} be eventually constant, E_k=sum_(i=0..k)
  epsilon_i and r=2/3. The Q_2 values of both series
  sum_(k>=0)r^E_k*r^binom(k,2)*(2*r^7)^k and
  sum_(k>=0)r^E_k*(2^10/3^8)^binom(k,2)
  *[-(51/5)*(2^38/3^27)^k
  +(56/5)*(32/27)^5*((32/27)*(2^38/3^27))^k]
  are irrational. This asserts neither irrationality for arbitrary
  binary tapes nor a theorem based only on the number of exponential
  components.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T02:37:54Z
---

# Two nonresonant constant-tape quadratic calibrations

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11181_constant_quadratic_calibrations/_proof|_proof]]: A polynomial of q-shift roots cancels initial tails, while a unique valuation minimum and a positive fully paid margin exclude rational values.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) includes
the noncancellation and full denominator costs. Its constants may
depend on the fixed exceptional prefix. It gives no uniform bound
as that prefix grows.

**Originals.** The reset original is -2^(-6)r^6 times the first
series. The tail original is -(35+(2^11/3^7)S)/27 for the second.
Both affine conversions preserve irrationality; their signs and
constant factors are retained in any integer-form consumer.

**How to verify.** Read the proof; the
[[research/models_computation/source_arithmetic_tools/mahler/evidence/_index|shared exact evidence]]
checks the finite telescoping counterexample to the unrestricted
component-count assertion and the integer inequalities used here.

## Roadmap

The two eventually constant calibrations are closed at author standing.
The [[research/models_computation/source_arithmetic_tools/mahler/construction|uniform binary-tape construction]]
and [[research/models_computation/source_arithmetic_tools/mahler/functional_system|branching Thue specialization]] remain distinct open work.
