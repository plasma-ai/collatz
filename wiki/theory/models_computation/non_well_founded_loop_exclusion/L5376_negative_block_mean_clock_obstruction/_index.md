---
name: theory/models_computation/non_well_founded_loop_exclusion/L5376_negative_block_mean_clock_obstruction
desc: "A negative logarithmic clock drift cannot repair an accumulator or detector at a critical or larger mean rate."
tags: []
sources: []
id: L5376
statement: |
  Assume the nonnegative comparison system of L5368. Let U0,U1
  have positive row sums, let U0+U1 be irreducible with spectral
  radius at least two, and suppose some binary block length has
  negative average log infinity norm. For an accumulator
  F=((1,p0),(0,U0)), T=((1,p1),(0,U1)), every weak certificate
  has p0=p1=0, r_O=0, and both dynamic rows zero. For a detector
  F=((1,0,b),(0,1,c),(0,0,U0)),
  T=((0,d,e),(0,1,h),(0,0,U1)), r=(1,u,v), d>0,
  every weak certificate has b=c=e=h=v=0 and both dynamic rows
  zero. No assumption rho(U0)<1 is needed in either case.
status: proved
tier: 0
depends_on:
  - L5368
  - L5373
created: 2026-10-27T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5376_negative_block_mean_clock_obstruction

[[theory/models_computation/non_well_founded_loop_exclusion/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5376_negative_block_mean_clock_obstruction/_proof|_proof]]: A finite boundary limit becomes constant in probability, contradicting critical mean accumulation, and exact inverse orbits remove the remaining clock.

***

The [proof](_proof.md) treats a clock that decays almost surely but
whose mean is critical or expanding. Convergence in probability
suffices to identify a constant mantissa boundary. Positivity then
contradicts the divergent expected accumulation.

## Standing and scope

Author-recorded, tier 0, with no computational premise, independent
review, or Lean proof. The proof uses elementary finite-block
probability, the irrational mantissa rotation, and the exact inverse
integer trajectories of
[[theory/models_computation/non_well_founded_loop_exclusion/L5373_contracting_inverse_periods/_index|L5373]].
It does not invoke a Mahler-function or measure-rigidity theorem.

The remaining clock regimes include those with no negative logarithmic
block average and reducible critical aggregates with other couplings.
This result excludes two suppliers of a strict certificate and proves
no Collatz cycle theorem.

## Roadmap

The stated negative logarithmic clock-drift obstruction is closed at author standing (tier 0; no independent review or Lean formalization). Resolving clock regimes without negative logarithmic block average and reducible critical aggregates with other couplings remains open.
