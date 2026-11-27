---
name: theory/g0_cycles/unit_support/L7891_maximal_mean_seed
desc: |
  A nontrivial positive unit cycle of maximal mean exists if any exists, and the fixed row supplies a higher-mean balanced family at one rank charge.
tags: []
sources: []
id: L7891
statement: |
  For the positive ordinary odd 3x+1 map, if any nontrivial cycle exists,
  there is a nontrivial cycle whose mean exponent alpha=A/k is maximal among
  all nontrivial cycles. For any such source, adjoining the literal row
  3*1+1=4*1 uses no new prime and adds at most one rational scalar-ratio rank
  and at most one pair-group rank. The scalar rank increase is exactly one
  when the away-prime incidence kernel of the source rows is Q times the
  all-ones vector, in particular for pairwise-coprime source states.
  Taking every source row once and B>=1 copies of the fixed row gives an
  actual nonnegative prime-balanced family of mean beta=(A+2B)/(k+B), with
  alpha<beta<2. Every cyclic exponent ordering of this family, or of a
  positive integer multiple of it, has a positive rational unit normalization.
  If that normalization is integral, it is a nontrivial ordinary cycle and
  contradicts maximality of alpha. Only k+1 distinct rows are supplied;
  integrality, a counting excess and a prime budget for descendants are not
  conclusions.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T01:27:45Z
---

# theory/g0_cycles/unit_support/L7891_maximal_mean_seed

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7891_maximal_mean_seed/_proof|_proof]]: A nontrivial positive unit cycle of maximal mean exists if any exists, and the fixed row supplies a higher-mean balanced family at one rank charge.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is retained
in full. No independent verification or whole-cycle exclusion is claimed.

**Coordinate comparison.** [[theory/g0_cycles/unit_support/L7889_deflation_charge_characters/_index|L7889 defines the two whole-state characters used to interpret the seed charge]]; the rank argument is derived directly in the proof.

**How to verify.** Read the proof and run the shared exact evidence from the
repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7892_fixed_seed_padding/evidence/main.py

The entry point rebuilds its inputs and checks its declared finite domains;
finite searches do not prove a universal supplier.

## Roadmap

The proposition is complete at author standing. Its scope and the remaining source-conditioned integrality problem are developed in [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/fixed_seed_integrality|the fixed-seed analysis]].
