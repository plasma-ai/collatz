---
name: theory/g0_cycles/L7936_finite_ordinary_difference_return
desc: "Arbitrarily long ordinary unit paths can retain the complete difference return without the sum return."
tags: []
sources: []
id: L7936
statement: |
  For every K>=1 there are two positive odd integer 3x+1 paths of length
  18K, with prescribed exponent words w and its nine-place rotation
  repeated K times, where w=(2,3,1,3,1,1,1,1,2,1,3,1,1,2,1,2,1,3).
  Their normalized difference U is integer and nine-step antiperiodic,
  and their schedule half-height is nonconstant. Their sum does not
  return after nine steps. No positive ordinary unit nine-word of
  exponent total 15 exists. Thus arbitrarily long ordinary realizations
  of this returning difference do not imply a unit half target.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T16:58:29Z
updated: 2026-10-28T16:59:30Z
---

# theory/g0_cycles/L7936_finite_ordinary_difference_return

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L7936_finite_ordinary_difference_return/_proof|_proof]]: Arbitrarily long ordinary unit paths can retain the complete difference return without the sum return.

***

The missing premise is exact sum return and the identification of both
paths with one closed source. This result does not refute the actual
joint ordinary unit implication. The formula proves every finite horizon;
the evidence checks K=1,2,3,8 and the complete empty half cell.

**How to verify.** Read the [proof](_proof.md) and run the [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/joint_returns/evidence/_index|exact executable evidence]].

**Standing.** Complete author-recorded argument and exact finite checks, tier 0; no independent review. The scoped ordinary unit supplier remains open.

## Roadmap

The stated result has no remaining proof obligation. The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/joint_returns/_index|joint-return construction]] still needs a source-conditioned ordinary unit target; this result settles only the displayed repair or relaxation.
