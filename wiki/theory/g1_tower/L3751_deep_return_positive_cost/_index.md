---
name: theory/g1_tower/L3751_deep_return_positive_cost
desc: One positive integer has nine globally present-dominated deep anchors and a complete first return whose logarithmic mass exceeds log four.
tags: []
sources: []
id: L3751
statement: |
  For positive shortcut 3x+1, the integer
  n=33900343219744368874648456251823985774726782171489042407263334407935
  has globally present-dominated anchors at times
  0,9,22,39,60,85,114,147,184, with depths v2(x_t+1)=8,12,...,40.
  Present domination means 3d_t-2t>=3d_r-2r for every r>=t.
  The intervening parity blocks are 1^D 0, so the shallow gaps have
  length one. This one source has preperiod 1864 and period two.
  For F_N=sum_(t<N)s^t u^x_t, the complete cuts
  N=10,23,40,61,86,115,148,185 have fourth moment 2N^2-N.
  In particular M_10=integral log(1+|F_10|^2)>log 4, whereas M_1=log 2.
  Every time-Hardy correction h of F_10 with
  integral_u log|h(0,u)|>=0 and finite complete energy has energy
  ||h||_2^2+||hF_10||_2^2>4. The same holds with spatial variable u^2.
  Thus automatic non-increase of optimal normalized log energy, or an
  increment at most log 2, fails at the first complete deep return.
  This finite convergent source does not refute an eventual H1 estimate
  with a source-dependent initial allowance.
status: proved
tier: 0
depends_on: [L3715, L3747]
created: 2026-10-28T17:43:02Z
updated: 2026-10-28T17:43:02Z
---

# theory/g1_tower/L3751_deep_return_positive_cost

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3751_deep_return_positive_cost/_proof|_proof]]: Exact orbit and timed-pair enumeration give a moment lower bound that forces positive normalized cost across a globally deep return.

[[theory/g1_tower/L3751_deep_return_positive_cost/evidence/_index|evidence/]]: Exact replay of a single nine-anchor integer orbit, its global domination checks, and the timed-pair fourth moments.

***

**Standing.** Author-recorded, tier zero. The [proof](_proof.md) reduces
the analytic conclusion to exact integer checks in
[the executable evidence](evidence/_index.md). No independent tier is asserted.

**Dependency roles.** [[theory/g1_tower/L3715_lag_correlation_mass_bounds/_index|L3715 gives the fourth-moment logarithmic-mass lower bound]],
re-derived below. [[theory/g1_tower/L3747_normalized_outer_prices/_index|L3747 supplies the complete normalized-energy comparison]].

## Roadmap

This witness rejects a local payment rule used without an initial allowance.
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/harmonic_overlap/_index|The cumulative same-source H1 bound]]
can allow these finitely many positive increments and is still open.
