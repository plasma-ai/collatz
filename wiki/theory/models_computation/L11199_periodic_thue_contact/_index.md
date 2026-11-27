---
name: theory/models_computation/L11199_periodic_thue_contact
title: "Exact full-source contact of periodic Thue prefixes"
desc: "The first mismatch of a periodically repeated Thue prefix determines the exact binary contact of the complete source."
tags: []
sources: []
id: L11199
statement: |
  Let b^(p) repeat the first p Thue bits and let k(p) be its first
  mismatch with the infinite Thue tape. Then k(1)=1, k(2p)=2k(p),
  and p<=k(p)<=p+2 for odd p>=3. Consequently k(p)=p for powers
  of two and k(p)<=5p/3 otherwise, with equality for p=3*2^v.
  Let xi and xi_p be the complete sources of L11178 for the actual
  and periodically repeated tapes, with both original exponential
  components and the original affine coefficients. Then
  v2(xi-xi_p)=11+10binom(k(p),2)+38k(p)+E_(k(p)-1).
status: proved
tier: 0
depends_on: [L11178]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T17:23:08Z
---

# Exact full-source contact of periodic Thue prefixes

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11199_periodic_thue_contact/_proof|_proof]]: Paired Thue bits locate the first mismatch, whose deposit difference dominates the whole binary tail.

***

**Standing.** Author-recorded, tier 0. The source conventions and
individual term valuations are from
[[theory/models_computation/L11178_quadratic_source_odd_conductor/_index|L11178, the complete-source input]].
The [[theory/models_computation/L11199_periodic_thue_contact/_proof|proof]]
is uniform in the period. This is a contact formula, not a universal
lower bound for the primitive price of periodic approximants.

**Integrality and controls.** This comparison is between two specified
dyadic series. It supplies no ordinary original and no native orbit.
Using either series in an integer contradiction requires a fully priced
nonzero form at the same fixed positive integer. Periodic native cycle
clocks are not excluded by this approximation statement.

**How to verify.** Read the proof. The shared `--part structural`
evidence recomputes the complete original contact for periods 1 through 16.

## Roadmap

The first-mismatch and contact formulas are proved. Joint optimization
of period, order, shift, denominator and primitive content remains open.
