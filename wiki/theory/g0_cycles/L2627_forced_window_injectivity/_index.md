---
name: theory/g0_cycles/L2627_forced_window_injectivity
desc: Size-forced phases of an integer unit cycle have distinct two-sided windows under an explicit height condition, excluding sufficiently long mechanical words.
tags: []
sources: []
id: L2627
statement: |
  For an integer cycle in the setting of L2626, suppose rho>1/3 and
  H>3*rho/(3*rho-1). At every size-forced phase i, including the
  closing phase, 0<y_i<M_i, so y_i is its least positive joint-window
  residue. Distinct size-forced phases have distinct cyclic exponent
  windows of length 2B-2 centered with B-1 incoming and B-1 outgoing
  rows. If all rows are size-forced and fewer than K such windows
  occur, the cycle is impossible. In particular, a mechanical word
  e_i=floor((i+1)E/K+theta)-floor(iE/K+theta) satisfying these
  hypotheses and K>=2B cannot be an integer cycle.
status: proved
tier: 0
depends_on: [L2623, L2626]
created: 2026-10-28T06:45:00Z
updated: 2026-10-28T07:24:56Z
---

# theory/g0_cycles/L2627_forced_window_injectivity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2627_forced_window_injectivity/_proof|_proof]]: Values at forced phases lie below their moduli; equal contexts would identify distinct integer vertices.

***

**Standing.** Author-recorded proof, tier 0. No independent review or formal
verification is claimed. The [proof](_proof.md) includes the closing phase
and the qualified mechanical-word corollary.

**Dependency roles.** [[theory/g0_cycles/L2623_ordered_transport_capacity/_index|L2623 supplies the record height and residue classes]],
and [[theory/g0_cycles/L2626_exact_row_zones/_index|L2626 supplies the size-forced classification]].

## How to verify

Read the proof; its universal statements are not inferred from finite tests.
The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/record_zones/evidence/_index|record-zone evidence]]
checks the least-residue arithmetic on the positive integer controls. From
the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/record_zones/evidence/main.py
```

## Roadmap

The statement is proved. It supplies no context repetition theorem for
arbitrary high-complexity flat words; that gap is retained in the
[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/record_zones/_index|whole-cycle sketch]].
