---
name: theory/models_computation/ordered_phase_cover/L11008_linear_norm_filter_consumer
desc: "A linear-norm Green filter cancelling a logarithmic time window would exclude every ordinary band source above the explicit period threshold."
tags: []
sources: []
id: L11008
statement: |
  Suppose a primitive nonterminal positive ordinary 3x+1 source has
  M<=3h+1 and r>=2^25. In its exact band coordinates let P be its
  transformed original unit input and T the full Green numerator of L11007.
  Put L=10*(floor(log_2 r)+1). If there is an integer Q with
  0<l1(Q)<=r, PQ zero at the first L temporal coordinates, and TQ
  coefficientwise nonnegative and nonzero, then a contradiction follows.
  The implication consumes the qualified published measure L328; existence
  of such a Q for every hypothetical source is not asserted.
status: proved
tier: 0
depends_on: ["L10996", "L11007", "L328"]
created: 2026-10-29T01:37:55Z
updated: 2026-10-29T04:30:37Z
---

# theory/models_computation/ordered_phase_cover/L11008_linear_norm_filter_consumer

[[theory/models_computation/ordered_phase_cover/_index|..]]

[[theory/models_computation/ordered_phase_cover/L11008_linear_norm_filter_consumer/_proof|_proof]]: Proof with full original conductor, exact hypotheses and control scope.

***

Suppose a primitive nonterminal positive ordinary 3x+1 source has
M<=3h+1 and r>=2^25. In its exact band coordinates let P be its
transformed original unit input and T the full Green numerator of L11007.
Put L=10*(floor(log_2 r)+1). If there is an integer Q with
0<l1(Q)<=r, PQ zero at the first L temporal coordinates, and TQ
coefficientwise nonnegative and nonzero, then a contradiction follows.
The implication consumes the qualified published measure L328; existence
of such a Q for every hypothetical source is not asserted.

**Standing:** proved, tier 0 (author-recorded). No independent examination
or kernel construction is claimed. Published-source qualifications in the
proof remain part of this warrant.

**Significance:** A linear-norm Green filter cancelling a logarithmic time window would exclude every ordinary band source above the explicit period threshold.

**Dependency roles.** [[theory/models_computation/ordered_phase_cover/L10996_band_three_lift_sets/_index|L10996]] supplies the single band polynomial and coprime exact coordinates; [[theory/models_computation/ordered_phase_cover/L11007_green_numerator_nonvanishing/_index|L11007]] proves nonvanishing while retaining the original input; [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] supplies the qualified full-conductor size estimate.

The [proof](_proof.md) gives the argument and its exact limits. The
[[research/models_computation/ordered_phase_cover/evidence/_index|shared exact replay]] retains the complete words,
all required integer vectors, the finite reductions and native controls.
Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/ordered_phase_cover/evidence/main.py
```

## Roadmap

The stated result is closed at author level. The
[[research/models_computation/ordered_phase_cover/sketch|complete cycle-exclusion sketch]] keeps the uniform
filter-existence, all-height and ordinary-unit descent obligations open.

The [[theory/models_computation/ordered_phase_cover/L11009_nonzero_filter_consumers/_index|nonzero compression consumer]]
needs no Green sign; [[theory/models_computation/ordered_phase_cover/L11013_short_collision_fibers/_index|the
fixed-cardinality fiber theorem]] applies its norm-512 conclusion at
r>=2^15. These stronger sufficient results still leave uniform
nonzero-filter existence and cost open.
