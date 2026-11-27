---
name: theory/g0_cycles/L2975_two_ended_real_charge_cover
desc: "Minimum and maximum real charge inequalities do not uniformly exclude positive rational unit cycles with an interior record."
tags: []
sources: []
id: L2975
statement: >-
  Every primitive positive rational unit 3x+1 odd cycle rooted at its minimum m>33 and having a proper interior record at 1<=t<K with P(t)>max_(0<=u<t)P(u), P(t)=B_t log 2-t log 3, violates at least one of these necessary ordinary real tests: at a minimum record, 3(x_t-m exp(-P(t)))>6 and x_t-m>=2; at a proper maximum-rooted phase -t, 1<=t<K, with P(-t)<0, N_t>6 exp(P(-t)) and M_o-x_(-t)>=2, where N_t=sum_(-t<=u<0)exp(P(u)).
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T04:00:00Z
updated: 2026-11-26T21:53:56Z
---

# theory/g0_cycles/L2975_two_ended_real_charge_cover

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2975_two_ended_real_charge_cover/_refutation|_refutation]]: Minimum and maximum real charge inequalities do not uniformly exclude positive rational unit cycles with an interior record.

***

**Standing.** Author-recorded, tier 0. No independent review, formal verification, claim of priority or resolution of L526 is asserted. The [refutation](_refutation.md) states the exact scope.

## How to verify

Read the mathematical argument and run:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/selected_contexts/evidence/main.py
```

The [[research/g0_cycles/cyclic_lag_minors/selected_contexts/evidence/_index|evidence owner]] states all finite domains and retains every input. Universal implications use the written argument.

## Roadmap

The stated claim disposition is complete at author standing. The [[research/g0_cycles/cyclic_lag_minors/selected_contexts/_index|uniform ordinary-source selection problem]] remains open.
