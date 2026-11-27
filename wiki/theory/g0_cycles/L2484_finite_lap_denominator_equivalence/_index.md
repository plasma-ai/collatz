---
name: theory/g0_cycles/L2484_finite_lap_denominator_equivalence
desc: >-
  L2484: finite-lap strict cone certificates exist exactly for a nonintegral positive rational unit source.
tags: []
sources: []
id: L2484
statement: >-
  Let positive rational values y_i satisfy 3y_i+1=2^e_i y_(i+1)
  on one closed word with all e_i>=1. Let q be their common reduced
  denominator. There exists a finite signed set of distinct occurrences
  on actual laps, with value 0<x<1 and affine representation x=A*y_0+B
  having A>0 and B>0 at some actual anchor, if and only if q>1.
  The number of laps is unrestricted; the statement supplies no two-lap bound.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T12:01:00Z
updated: 2026-10-27T12:12:53Z
---

# theory/g0_cycles/L2484_finite_lap_denominator_equivalence

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2484_finite_lap_denominator_equivalence/_proof|_proof]]: Argument for L2484, with its hypotheses and limitations explicit.

***

The [proof](_proof.md) separates eventual placement from arithmetic
existence. **Standing:** author-recorded, tier 0.

**Context.** [[theory/g0_cycles/L2481_cyclic_cone_completion/_index|L2481]]
provides another finite-lap placement argument. The proof here derives
its placement directly and does not consume that theorem.

The conclusion does not identify the two-lap supplier L2483 with q>1.
That supplier includes a quantitative support restriction. Clearing the
source by q preserves zero relations and affine slopes but scales every
forcing coordinate and numerical gap. This covariance does not prohibit
a unit-specific arithmetic argument.

## Roadmap

The unrestricted equivalence is proved. The
[[research/g0_cycles/shared_integer_values/cyclic_norms/_index|cyclic norm sketch]] seeks an arithmetic supplier;
Bezout representation alone assumes the needed q>1.

**Evidence.** Exact witnesses and finite countertests are checked by
`uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/cyclic_norms/evidence/main.py`
from the repository root. The [[research/g0_cycles/shared_integer_values/cyclic_norms/evidence/_index|evidence contract]]
states the finite scope; the computation does not prove a uniform exclusion.
