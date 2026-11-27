---
name: theory/g0_cycles/L10319_spacing_record_surrogate
desc: Refuted surrogate replacing integer occupancy by rank minorants, odd-gap lower bounds and the literal-unit product estimate before optimizing the record.
tags: []
sources: []
id: L10319
statement: |
  Every primitive positive exponent word with K>=2, rho=3^K/2^E<1,
  and distinct positive rational literal unit-cycle values y_i>1 has
  a flat homogeneous record in the sense of L2626 whenever its sorted
  values satisfy y_(j)>=2j+5 for 0<=j<K, every sorted adjacent gap
  is at least two, and rho^6>3/(2K+3).
status: refuted
tier: 0
depends_on: [L2626]
created: 2026-10-28T09:45:22Z
updated: 2026-10-28T09:45:22Z
---

# theory/g0_cycles/L10319_spacing_record_surrogate

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10319_spacing_record_surrogate/_refutation|_refutation]]: The exact word with 127 ascents followed by 179 exponent-two steps passes every stated relaxation but has a single steep record.

***

**Standing.** Author-recorded refutation, tier 0. The
[refutation](_refutation.md) retains a rational cycle with only one record
and a large unforced-row exposure. It is not an integer cycle.

**Dependency role.** [[theory/g0_cycles/L2626_exact_row_zones/_index|L2626 defines the height, joint depth and flat-row criterion used in the statement]].

## How to verify

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/evidence/_index|exact evidence]]
reconstructs all 306 rational vertices, their order and the record exposure:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/evidence/main.py
```

## Roadmap

The stated surrogate is refuted. The actual integer-cycle supplier remains
open; the repair must retain anchored integer occupancy or another literal
unit-source restriction beyond these inequalities.
