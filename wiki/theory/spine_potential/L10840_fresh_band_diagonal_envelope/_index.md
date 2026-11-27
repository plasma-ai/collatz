---
name: theory/spine_potential/L10840_fresh_band_diagonal_envelope
desc: "A nonexpanding fresh-band envelope fails because one transported source forces a large full-band charge."
tags: []
sources: []
id: L10840
statement: |
  With w, H_sigma and B_K as in L10836, for every K>=0 there exist
  nonnegative coefficients q_H such that
  H_sigma^2(w 1_BK)(y)<=q_H w(y) for every y in B_H and every H>=0,
  while sum_H q_H V_H<=V_K, where V_H=sum_(y in B_H)w(y).
status: refuted
tier: 0
depends_on: [L10836]
created: 2026-10-28T21:08:54Z
updated: 2026-10-28T21:08:54Z
---

# theory/spine_potential/L10840_fresh_band_diagonal_envelope

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10840_fresh_band_diagonal_envelope/_refutation|_refutation]]: The source 2047 forces one destination-band envelope to cost more than 100 times its entire original band.

***

**Standing.** Author-recorded, tier 0. No independent examination or formal verification is asserted.

**Dependency roles.** [[theory/spine_potential/L10836_diagonal_source_charge_identities/_index|L10836 defines the transported original law that this proposed envelope would dominate]].

The [complete refutation](_refutation.md) records the exact scope.

**Significance.** The [[research/spine_potential/late_source_green/diagonal_charge/_index|diagonal source-charge sketch]] states the conditional route to L529 and its remaining arithmetic gap.

**How to verify.** Read the argument and the [[research/spine_potential/late_source_green/diagonal_charge/evidence/_index|retained evidence scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/diagonal_charge/evidence/main.py
```

Finite checks prove no uniform estimate and confer no independent tier.

## Roadmap

The stated result is closed at author scope. The linked research sketch keeps the full-source uniform charge open.
