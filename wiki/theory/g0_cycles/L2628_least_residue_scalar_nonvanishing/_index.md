---
name: theory/g0_cycles/L2628_least_residue_scalar_nonvanishing
desc: Simultaneous nonvanishing of the unweighted and actual-rank-weighted least-residue row sums is refuted by a flat thirteen-letter word.
tags: []
sources: []
id: L2628
statement: |
  For every primitive positive rational unit-cycle word in the L2623
  setting whose rows are all size-forced in L2626 and whose reduced
  denominator is greater than one, let r_i be the least nonnegative
  representative of its depth-(B-1,B-1) joint class, k_i the actual
  rank of y_i, and D_i=2^e_i*r_(i+1)-3*r_i-1. Then at least one of
  sum_i D_i and sum_i k_i*D_i is nonzero.
status: refuted
tier: 0
depends_on: [L2623, L2626]
created: 2026-10-28T06:45:00Z
updated: 2026-10-28T07:24:56Z
---

# theory/g0_cycles/L2628_least_residue_scalar_nonvanishing

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2628_least_residue_scalar_nonvanishing/_refutation|_refutation]]: A noninteger flat word has nonzero row defects whose ordinary and actual-rank-weighted sums both cancel.

***

**Standing.** Author-recorded refutation, tier 0. No independent review or
formal verification is claimed. The [refutation](_refutation.md) gives the
word, residues, defects and ranks explicitly.

**Dependency roles.** [[theory/g0_cycles/L2623_ordered_transport_capacity/_index|L2623 defines the joint residue classes]],
and [[theory/g0_cycles/L2626_exact_row_zones/_index|L2626 defines the flat domain used in this proposed supplier]].

The witnesses concern least residues, which need not be in their transported
intervals. They refute this scalar supplier, not L2625 and not the absence
of ordinary integer cycles. The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/record_zones/rank_cuts|global rank-cut calculation]]
records a different, valid positive identity and its exact limitation.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/record_zones/evidence/main.py
```

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/record_zones/evidence/_index|evidence]]
reconstructs the rational source and all displayed arrays with integer
arithmetic; the two scalar equalities can also be checked directly.

## Roadmap

The stated nonvanishing supplier is refuted. Requiring every selected least
residue to lie in its interval on a flat word returns the literal
integrality condition of L2626; it does not supply a new exclusion.
