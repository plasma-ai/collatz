---
name: theory/g0_cycles/L10334_formal_height_gain_equivalence
desc: "Quantifying a gain bound over every formal period height is equivalent to the uniform ordinary-source gain bound."
tags: []
sources: []
id: L10334
statement: |
  Let p=2 log_2(3)-1 and let u_j(n) be the homogeneous gain of the
  first j odd-only steps of the ordinary positive integer Collatz orbit of n.
  The assertion u_j(n)<=6*n^p for all positive odd n and j>=0 is equivalent to:
  for all integers K>=1,E>=K with 2^E>3^K, put H=K/[3(1-3^K/2^E)];
  then u_j(n)<=6*H^p for all positive odd n<H and all j>=0.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T18:27:36Z
updated: 2026-10-29T18:27:36Z
---

# theory/g0_cycles/L10334_formal_height_gain_equivalence

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10334_formal_height_gain_equivalence/_proof|_proof]]: Quantifying a gain bound over every formal period height is equivalent to the uniform ordinary-source gain bound.

***

**Standing.** Author-recorded proof, tier 0. No independent verification is claimed.

[[theory/g0_cycles/L10334_formal_height_gain_equivalence/_proof|The argument]] gives the full scope and proof.

The formal cells need not arise from an integer cycle. A bound
restricted to sources and prefixes of actual cycles has different
quantifiers and is not covered by this equivalence.

## Roadmap

Any proposed weaker height supplier must retain its actual cycle
conditions. No implication from a homogeneous gain bound to bounded
physical excursions is established here.

## How to verify

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/residue_energy/evidence/_index|shared exact evidence]] states the command, full finite domains and limitations. It recomputes the retained witnesses without reading cached results.
