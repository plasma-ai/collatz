---
name: theory/g0_cycles/L2125_proper_sign_twin_minimum_descent
desc: "An ordinary proper sign twin need not decrease the orbit minimum; a forcing-59 source has only larger proper twins."
tags: []
sources: []
id: L2125
statement: |
  For every positive odd forcing d and primitive positive ordinary
  forcing-d cycle of length 2t and total 2a, with 3^t<2^a<4^t and
  nonconstant absolute half-height, suppose some proper nonempty
  subset of its freely flippable sign components gives another
  ordinary legal word. Then some such proper ordinary sign twin
  has strictly smaller global orbit minimum than the source.
status: refuted
tier: 0
depends_on: []
created: 2026-10-26T22:36:06Z
updated: 2026-10-26T22:36:06Z
---

# theory/g0_cycles/L2125_proper_sign_twin_minimum_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2125_proper_sign_twin_minimum_descent/_refutation|_refutation]]: Exhaustive proper-flip checks for a forcing-59 minimum and an ordinary proper-flip rotation control.

***

Sign components and the exact ordinary-twin congruence are defined in
the [sign reconstruction](../../../research/g0_cycles/coupled_height_excursions/height_strip/sign_twins.md).
The [refutation](_refutation.md) checks all proper flips of an explicit
forcing-59 source. A separate example shows that even a proper flip
can reproduce a rotation of the source.

**Standing.** Author-recorded refutation, tier 0. This refutes the
forcing-covariant assertion, not its unit-forcing specialization and
not the original half-period selector. Changing signs preserves
length and total, so even a successful minimum move needs a separate
argument connecting it to the target.

## Roadmap

A unit-forcing minimum move would need a new source-dependent
selection theorem. Alternatively use the full height strip to change
the target length directly. The
[retained evidence](../../../research/g0_cycles/coupled_height_excursions/height_strip/evidence/_index.md)
distinguishes those operations.
