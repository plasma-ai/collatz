---
name: theory/models_computation/non_well_founded_loop_exclusion/L5373_contracting_inverse_periods
desc: "Mean-contracting binary matrices have contracting periods at large powers of three, giving small-state exact Collatz predecessors."
tags: []
sources: []
id: L5373
statement: |
  Let U0,U1 be finite nonnegative real matrices with positive row sums
  and rho(U0+U1)<2. For every sufficiently large m, the matrix product
  along the binary period of y/3^m has spectral radius less than one
  for every y coprime to 3. Define Z(1)=a>0 and
  Z(2n+b)=U_b Z(n). For each fixed positive integer y coprime to 3,
  there are positive odd integers n_t with exact shortcut Collatz
  paths to y such that both Z(n_t) and Z((n_t-1)/2) tend to zero.
  Both conclusions also hold under the more general assumption that,
  for some L>=1, the average of log(norm_infinity(U_w)) over all
  binary words w of length L is negative; no spectral bound on
  U0+U1 is then required.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5373_contracting_inverse_periods

[[theory/models_computation/non_well_founded_loop_exclusion/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5373_contracting_inverse_periods/_proof|_proof]]: Uniformly distributed periodic binary blocks yield a contracting product and an explicit family of integer predecessors.

***

The [proof](_proof.md) uses all unit residues modulo a power of three
to control long periodic matrix products. Some other periodic products
may expand. The resulting predecessors are ordinary positive integers
with explicitly specified finite trajectories.

The mean spectral hypothesis implies a negative logarithmic block
average. That weaker condition is sufficient for the entire argument,
including when the arithmetic mean of the clock states does not decay.

## Standing and scope

Author-recorded, tier 0. There is no computational premise, independent
review, or Lean proof. This is a theorem about small matrix states
along inverse integer trajectories, not a Collatz cycle exclusion.

It supplies an input to
[[theory/models_computation/non_well_founded_loop_exclusion/L5374_detector_vector_clock_obstruction/_index|the vector-clock detector obstruction]].

## Roadmap

The stated contracting-period inverse-predecessor theorem is closed at author standing (tier 0; no independent review or Lean formalization). Extending its downstream detector obstructions ([[theory/models_computation/non_well_founded_loop_exclusion/L5374_detector_vector_clock_obstruction/_index|L5374]]) to non-contracting or coupled critical matrix regimes remains open.
