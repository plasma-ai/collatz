---
name: theory/g2_divergence/L4922_positive_centre_original_run_budget
title: "A paid positive-centre run and its exact relative-cost bound"
desc: "A binary original acquisition and a guarded positive-centre transport give a negative-power relative-deposit estimate through an arbitrary finite run of 110 blocks."
tags: []
sources: []
id: L4922
statement: |
  Use z=x+1 for the positive shortcut map and I=110. If a positive original
  n begins I^3 1^d with d>=6, put X=F_(I^3)(n+1) and
  m+1=(73/81)(X+4)-4=(657/512)(n+5)-4.
  Then m is a positive integer, d(n)=2, d(m)=5, and
  J9(m)<J9(n)/2^15. Separately, follow this 73/81 state, or any actually
  reached integral state A(z)=-4+(73/81)(z+4) of an unchanged positive
  source, through input 1^d 0 I^(R+3), d>=7, R>=0. Its source word is
  1111100 1^(d-7) 01100011 (10)^R through the first R background returns.
  If X_r,Y_r are the actual input and source z-coordinates after the zero
  and r returns, then for 0<=r<=R,
  v3(X_r+4)=2r+2, H_r=(X_r+4)/9^(r+1) is a positive integer not divisible
  by three, Y_r=2+(73/128)6^r H_r, and
  Y_r-2>=(X_r+4)^(3/4)/10. For each r<R, the relative deposit of the
  next source block 10 is at most (20/3)(X_r+4)^(-3/4).
  This bound sums geometrically along that run. No bound after an arbitrary
  following non-I return or full-future output H2 is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T18:20:16Z
updated: 2026-10-28T18:30:36Z
---

# A paid positive-centre run and its exact relative-cost bound

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4922_positive_centre_original_run_budget/_proof|_proof]]: A binary original acquisition and a guarded positive-centre transport give a negative-power relative-deposit estimate through an arbitrary finite run of 110 blocks.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent review or
formal verification is asserted. The estimate is uniform on the stated reached run; its extension through arbitrary excursions is open.

## How to verify

Read the proof and run, from the repository root:

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/primitive_carry_bank/evidence/main.py
```

The [[research/g2_original_source_carry/primitive_carry_bank/evidence/_index|exact evidence]] checks the displayed identities,
original guards and finite witnesses with optimization-immune obligations.
Its finite replays do not prove an infinite supplier.

## Roadmap

The stated proposition is complete at author standing.
[[research/g2_original_source_carry/primitive_carry_bank/_index|The whole descent sketch]] keeps arbitrary-H2 acquisition,
a same-original carry bound and cofinal full-depth coverage open.
