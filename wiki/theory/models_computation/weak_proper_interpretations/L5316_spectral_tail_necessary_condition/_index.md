---
name: theory/models_computation/weak_proper_interpretations/L5316_spectral_tail_necessary_condition
desc: "A real simple dominant odd eigenvalue imposes a readout-independent inequality on every binary prefix."
tags: []
sources: []
id: L5316
statement: |
  Let F,T be real d-by-d matrices, s a real initial vector, and z(n)=A_b(n)s where b(n) is the binary word below the leading 1, A_f=F, A_t=T, and A_w=A_last...A_first. Suppose T has a nonzero simple real eigenvalue mu whose modulus strictly exceeds all other eigenvalue moduli, with nonzero left eigenvector ell. Let R be continuous, positive away from zero, even, and positively homogeneous of degree q>0. If V(n)=R(z(n)) satisfies V(n)>=V(C(n)) for every n>=2, where C is shortcut Collatz, then |ell z(3m+2)|<=|mu| |ell z(m)| for every m>=1.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T19:20:00Z
updated: 2026-10-26T19:30:38Z
---

# theory/models_computation/weak_proper_interpretations/L5316_spectral_tail_necessary_condition

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5316_spectral_tail_necessary_condition/_proof|_proof]]: An actual all-ones suffix family converges to the dominant odd spectral projector.

***

## Statement and role

This is a necessary condition, denoted ST. It does not assert properness,
sufficiency of the inequalities, or existence of any matrix pair passing
them. Positive definite quadratic forms and positive homogeneous polynomial
forms are eligible readouts. Nonzero mu is an explicit hypothesis.

The [proof](_proof.md) derives ST from the actual positive integer family
(m+1)2^k-1. It uses no conjecture about those orbits and no matrix
classification beyond the elementary dominant spectral projector.

The condition removes the readout from a decisive first test. In
[[theory/models_computation/weak_proper_interpretations/L5317_proper_rational_norm_counterexample/_index|the exact rational example]], it excludes every such readout
on the displayed pair, although one quadratic readout passes sources
2 through 18. A zero source projection with nonzero target projection
violates ST. Two zero projections make this test silent. Complex dominant
pairs, tied moduli and a nonsimple dominant eigenvalue need separate
arguments; this theorem draws no conclusion in those cases.


## Standing and verification

Author-recorded proof, tier 0. No independent whole-statement verification is claimed.

Check the [spectral-limit proof](_proof.md), including negative mu, zero projections, and the actual leading-digit identities.

## Roadmap

The stated result has no remaining mathematical gap. The construction of a
finite weak proper value remains open in the
[[research/models_computation/weak_proper_interpretations/_index|whole-target sketch]].
