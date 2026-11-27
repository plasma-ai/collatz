---
name: theory/g0_cycles/L2932_grouped_paired_zero_exclusion
desc: "Ordinary exclusion for one grouped run of each paired source label, using an explicit minimum bound and complete finite remainder."
tags: []
sources: []
id: L2932
statement: |
  For every pair of positive integers M,L, no positive ordinary cycle
  of the accelerated odd 3x+1 map has a cyclic exponent presentation
  (1,1,2,2)^M (2,2)^L. Rotations and repeated presentations are included.
  No assertion about arbitrary interleavings or the additional macro
  (1,2,2) is made.
status: proved
tier: 0
depends_on: [L2921]
created: 2026-10-27T15:31:01Z
updated: 2026-10-27T15:51:47Z
---

# theory/g0_cycles/L2932_grouped_paired_zero_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2932_grouped_paired_zero_exclusion/_proof|_proof]]: Ordinary exclusion for one grouped run of each paired source label, using an explicit minimum bound and complete finite remainder.

[[theory/g0_cycles/L2932_grouped_paired_zero_exclusion/evidence/_index|evidence/]]: Exact cap comparisons and the complete one-candidate-per-length remainder for grouped paired words.

***

**Standing.** Complete author argument using L2921 and a complete exact finite
remainder; tier 0. The infinite input retains its author standing.
No independent whole-statement verification is claimed.

**Dependency roles.**
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921]]
supplies the bound m<(2^18433/3)K^(17/3) for an ordinary cycle minimum,
without a primitive-period or coprimality condition. Together with the
actual zero-run divisibility m>=18*9^L+1, it excludes every L>=8192.
The [proof](_proof.md) reduces the remainder to exactly one possible M
for each of 8191 lengths. Exact arithmetic rejects every candidate.

The rational family has unbounded minimum and arbitrarily long zero runs,
so it obstructs a height-only coverage assertion for the fixed phase graph.
Ordinary integrality excludes the whole grouped family. Arbitrary
interleavings remain outside this result and still need a source-conditioned
selector; the [phase construction](../../../research/g0_cycles/dyadic_hole_lifting/reset_height/paired_phase_states.md)
states that separate obligation.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L2932_grouped_paired_zero_exclusion/evidence/main.py
```

## Roadmap

The stated restricted result is complete at author standing. L526 remains open;
unrestricted ordinary-source selection and arbitrary-source coverage are not
consequences of this claim.
