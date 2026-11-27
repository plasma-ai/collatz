---
name: theory/g0_cycles/L2580_separated_core_minima
desc: >-
  L2580: unbounded separated positive combinations have minimum two-prime
  core given by the value gcd, or by the difference gcd when balanced.
tags: []
sources: []
id: L2580
statement: >-
  Let z_1<...<z_K be distinct positive integers, K>=2, and fix any
  nonempty proper rank cut. A separated combination has nonnegative
  integer coefficients on each side, positive terms above the cut,
  negative terms below, and positive mass at least negative mass.
  Among its nonzero values, allowing unbounded multiplicities, the
  minimum of core(s)=abs(s)/(2^v_2(s)*3^v_3(s)) is core(gcd_i z_i).
  If the two masses must be equal, the minimum is
  core(gcd_(i<j)(z_j-z_i)). The minima are independent of the cut
  and are attained even when each side must have nonzero mass.
  Consequently, on a positive literal-unit rational Collatz cycle
  with K>=2 distinct states and common reduced denominator q, the
  unbalanced separated minimum in unit normalization is exactly 1/q.
status: proved
tier: 0
depends_on: [L2186]
created: 2026-10-27T09:07:01Z
updated: 2026-10-27T09:07:01Z
---

# theory/g0_cycles/L2580_separated_core_minima

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2580_separated_core_minima/_proof|_proof]]: Positive semigroups, an explicit conductor, and the literal-unit corollary.

***

The [proof](_proof.md) identifies the two positive semigroups and gives
an explicit conductor bound. Distinct tuples and bounded coefficients
are outside the conclusion.

**Dependency role.**
[[theory/g0_cycles/L2186_unit_denominator_certificates/_index|L2186]]
supplies the primitive numerator gcd and common denominator for the
literal-unit corollary; the finite-set semigroup theorem is independent
of Collatz dynamics.

**Verification record.** Complete author-recorded proof, tier 0, with no
independent review or formalization. The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/evidence/_index|shared
exact checker]] verifies constructive examples and the literal controls.
Those examples do not prove the uniform semigroup statement.

**Consequence.** A subunit separated core with arbitrary multiplicities
exists exactly when q>1. Thus this certificate form alone does not settle
whether q=1 can occur on a nontrivial cycle. The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/_index|weighted
threshold argument]] keeps the bounded, value-selecting supplier open.

## Roadmap

The stated minimum is proved. The unresolved task is a strict supplier
using actual cycle closure, without assuming nonintegrality.
