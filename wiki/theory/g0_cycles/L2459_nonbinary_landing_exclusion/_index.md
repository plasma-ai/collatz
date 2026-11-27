---
name: theory/g0_cycles/L2459_nonbinary_landing_exclusion
desc: "Closed ordinary landing equations exclude two complete nonbinary cyclic languages, including an unbounded repeated interior."
tags: []
sources: []
id: L2459
statement: |
  Put A=110 and B=11100 in shortcut bits. No positive ordinary
  3x+1 cycle has a complete cyclic parsing of either form
  A^r B^s A^t B^u, with r,s,t,u positive, or (A^p B^q)^j B^s,
  with p,q,j,s positive. The single-pair form A^r B^s is excluded
  as well. All parameters are unbounded. The statement assumes the
  entire cyclic parsing; arbitrary varying interiors, several exceptional
  closing runs, and other nonbinary sources are not covered.
status: proved
tier: 0
depends_on: ["L2921"]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T01:24:51Z
---

# theory/g0_cycles/L2459_nonbinary_landing_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2459_nonbinary_landing_exclusion/_proof|_proof]]: The complete author argument, precise coverage and controls.

[[theory/g0_cycles/L2459_nonbinary_landing_exclusion/evidence/_index|evidence/]]: Exact count separation and complete finite remainders after the ordinary landing reductions.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives
the complete argument with its exact scope. The [evidence](evidence/_index.md)
recomputes the finite obligations and controls; no independent verification
or Lean warrant is claimed.

**Dependency roles.**
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921]]
supplies the all-cycle upper bound on the actual minimum and its finite
ordinary minimum restriction. The literal landing and finite remainders
are proved here.

The [[research/g0_cycles/integral_return_folding/_index|whole-source
sketch]] uses this result only at its stated language or construction
class. It supplies no complete coverage of L526.

## Roadmap

The stated result has no remaining obligation at author standing.
The [[research/g0_cycles/integral_return_folding/source_conditioned_targets|source-conditioned
supplier]] retains the missing ordinary cyclic coverage and the tested repairs.
