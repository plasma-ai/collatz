---
name: theory/g0_cycles/L2133_normalized_source_flow_obstruction
desc: "A source two-cycle gives a half-integral extreme normalized flow and cannot be rounded within its own return-graph component."
tags: []
sources: []
id: L2133
statement: |
  Let G be the finite graph of a partial function, with directed
  incidence matrix B_G. Suppose G contains distinct vertices p,q
  with edges p->q and q->p. In the polytope f>=0, B_G*f=0,
  sum_e f_e=1, weight one half on these two edges and zero elsewhere
  is an extreme point. The augmented incidence/normalization matrix
  has a minor of determinant -2. Every integral feasible point is
  the unit flow on a loop; every such loop lies in a different weak
  component from the source two-cycle. On the source component the
  displayed half-flow is the only normalized nonnegative circulation.
  Consequently these facts apply to the full integer strip return
  supplied by a primitive ordinary even-even 3x+d source, including
  conditionally d=1; they assert no existence of a target loop.
status: proved
tier: 0
depends_on: [L2123]
created: 2026-10-27T03:11:31Z
updated: 2026-10-27T03:11:31Z
---

# theory/g0_cycles/L2133_normalized_source_flow_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2133_normalized_source_flow_obstruction/_proof|_proof]]: Flow conservation on a deterministic return graph isolates its cycles; normalization exposes the denominator two of a source two-cycle.

***

The [proof](_proof.md) keeps the closing and unit-return constraints
in the same system. Averaging the two source half paths gives
fractional feasibility, not the missing literal half cycle.

**Dependency role.** [[theory/g0_cycles/L2123_dyadic_strip_target_consumer/_index|L2123]]
supplies the finite partial return, its source two-cycle, and the
correspondence between loops and ordinary targets. The graph
argument itself is elementary and independent of the forcing.

**Standing.** Author-recorded proof, tier 0. The result obstructs
automatic flow rounding, not the unit-source selector. A target
could still be constructed in another component using arithmetic
not present in the flow relaxation.

From the repository root, the exact finite illustrations run with

```sh
uv run --no-sync python wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/evidence/main.py
```

## Roadmap

The structural statement is complete. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/flow_rounding|flow-rounding analysis]]
records why signed flows and positive linear value minimization
do not give automatic repairs. A unit-specific arithmetic supplier
of a different, fixed-point component remains open.
