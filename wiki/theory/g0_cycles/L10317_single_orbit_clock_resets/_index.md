---
name: theory/g0_cycles/L10317_single_orbit_clock_resets
desc: Repetition of one expanding word consumes a valuation clock, but an explicit positive ordinary return resets that same clock arbitrarily high.
tags: []
sources: []
id: L10317
statement: |
  An ordinary exponent word with return (P*n+C)/Q, P=3^ell>Q=2^E,
  has Z(n)=(P-Q)*n+C and Z(next)=(P/Q)*Z(n). If one positive odd
  source follows k literal repetitions, then 2*Q^k divides Z(n) and
  (P/Q)^k<=(Z(n)/2)^eta, where eta=log(P/Q)/log(Q)<=log2(3/2).
  Nevertheless, for Z(y)=400369*y+607537 and every integer t>=18,
  there is a positive odd ordinary source y whose exact 22-step word
  (1,1,1,1,2,2,1,2,1,1,2,1,2,1,2,3,1,3,1,1,2,1)
  has v2(Z(y))=5 and v2(Z(end))=t-17. Its homogeneous gain is
  3^22/2^33>1. Hence expanding literal returns can increase this
  clock by an arbitrarily large amount on one ordinary trajectory.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T09:45:22Z
updated: 2026-10-28T09:45:22Z
---

# theory/g0_cycles/L10317_single_orbit_clock_resets

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10317_single_orbit_clock_resets/_proof|_proof]]: Affine conjugation proves the repetition budget, and compatible congruences produce arbitrary clock resets along an explicit ordinary word.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md)
reconstructs one-coordinate ordinary paths, not merely paired or rational
paths. It proves neither a periodic integer countercycle nor failure of
the global gain inequality.

The coefficients are motivated by
[[theory/g0_cycles/L2903_expanding_small_seed_returns/_index|L2903's two oriented block returns]].
They are recomputed here as explicit single-coordinate word compositions;
no assertion about unrestricted resets from that claim is a premise.

## How to verify

Read the symbolic proof. The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/evidence/_index|exact evidence]]
checks four reset paths, four repeated blocks, and every ordinary row:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/evidence/main.py
```

## Roadmap

The stated repetition budget and reset construction are proved. A bound
charging all resets against the original integer source remains open in
the [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/_index|gain-bound sketch]].
