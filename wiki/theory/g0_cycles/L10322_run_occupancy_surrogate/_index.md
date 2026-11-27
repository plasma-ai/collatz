---
name: theory/g0_cycles/L10322_run_occupancy_surrogate
desc: Refuted claim that ascent-run source-size bounds, rank, gaps and the unit product estimate force a flat record.
tags: []
sources: []
id: L10322
statement: |
  Every primitive positive exponent word W with K>=2, E=sum W,
  rho=3^K/2^E<1 and distinct rational unit-cycle values y_i>1 has
  a flat homogeneous record in the sense of L2626 if its sorted values
  satisfy y_(j)>=2*j+5, its sorted adjacent gaps are at least two,
  rho^6>3/(2*K+3), and y_i>=2^(a+1)-1 at every start i of a maximal
  cyclic run of a>=1 consecutive exponent-one steps.
status: refuted
tier: 0
depends_on: [L2626]
created: 2026-10-28T11:45:01Z
updated: 2026-10-28T11:50:52Z
---

# theory/g0_cycles/L10322_run_occupancy_surrogate

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10322_run_occupancy_surrogate/_refutation|_refutation]]: A 94-letter rational cycle passes every run-start and spacing minorant but is steep at its only record.

***

**Standing.** Author-recorded refutation, tier 0. The
[refutation](_refutation.md) gives an exact 94-letter rational word.
It strengthens the counterexample to
[[theory/g0_cycles/L10319_spacing_record_surrogate/_index|L10319 by retaining ascent-run source occupancy]].

**Dependency role.** [[theory/g0_cycles/L2626_exact_row_zones/_index|L2626 defines the flat record criterion used here]].

## How to verify

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/evidence/_index|the exact retained evidence]] reconstructs the displayed word and 82 further witnesses,
checking every record and every stated inequality. From the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/evidence/main.py
```

## Roadmap

The size surrogate is false. The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/_index|literal-window repair retains the actual source class of each complete outgoing word]]
and remains open.
