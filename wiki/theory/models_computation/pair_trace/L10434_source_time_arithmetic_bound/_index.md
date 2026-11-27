---
name: theory/models_computation/pair_trace/L10434_source_time_arithmetic_bound
desc: "The signed triangular time debt is conjectured to have a subcritical lower limit for each fixed original-source cut."
tags: []
sources: []
id: L10434
statement: |
  For the actual positive shortcut source laws and rows of L10432,
  define W_K(M)=sum_{r=0}^1 sum_{j=0}^{K-1}(K-j)R_{r+2j}^[M].
  For every fixed ordinary integer M>=2,
  liminf_{K->infinity}(W_K(M))_+/K^{11/9}=0.
  The first-copy source cut is fixed at every horizon; the second-copy
  law contains every actual canonical source and every suffix multiplicity.
status: open
depends_on: [L10432]
created: 2026-10-28T15:30:00Z
updated: 2026-10-28T15:43:20Z
---

# theory/models_computation/pair_trace/L10434_source_time_arithmetic_bound

[[theory/models_computation/pair_trace/_index|..]]

***

L10433 proves that this STA estimate would exclude divergence without
L6000. A sufficient stronger form STP is an M-dependent upper bound on
each parity-subsequence partial sum B_{r,K}(M). L10435 proves STP for
M=47 at all horizons using a certified finite set of convergent first-copy
orbits and an analytic bound on every companion. Neither that result nor
finite negativity through input depth 14 proves the displayed quantifier
over arbitrary fixed M. The relation of this sufficient estimate to L529
is not known to be strict, and no keystone classification is asserted.

**Dependency roles.** [[theory/models_computation/pair_trace/L10432_source_cut_energy_identity/_index|L10432 supplies the literal fixed-cut recurrence and diagonal]].

## Standing and verification

Open, without a verification tier. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/evidence/_index|The executable evidence]] distinguishes finite certificates from analytic deductions.

## Roadmap

Bound the signed time sum for an arbitrary fixed original cut, or refute that estimate on the actual source laws. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/_index|The consuming argument]] identifies the remaining arithmetic estimate and its tested repair.
