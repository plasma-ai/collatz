---
name: theory/models_computation/source_elimination/L10033_shallow_meeting_delayed_descent
desc: "Shallow cheaper meetings with unbounded own-descent delay."
tags: []
sources: []
id: "L10033"
statement: "For the native shortcut map T, for every integer q>=1 there are positive canonical heads m<n such that v2(n+1)=5, T^9(n)=T(m), and T^t(n)>n for every 1<=t<=9+q. In particular the time to a cheaper literal meeting does not bound the time to own descent, even on this fixed-first-run family."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-29T15:30:00Z"
updated: 2026-10-29T15:49:27Z
---

# theory/models_computation/source_elimination/L10033_shallow_meeting_delayed_descent

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10033_shallow_meeting_delayed_descent/_proof|_proof]]: Shallow cheaper meetings with unbounded own-descent delay.

***

For the native shortcut map T, for every integer q>=1 there are positive canonical heads m<n such that v2(n+1)=5, T^9(n)=T(m), and T^t(n)>n for every 1<=t<=9+q. In particular the time to a cheaper literal meeting does not bound the time to own descent, even on this fixed-first-run family.

The [_proof](_proof.md) gives the argument. Standing is author-recorded, tier 0; no independent verification or kernel construction is claimed.

**Research use.** [[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/original_price_selection/native_transfer/_index|Native transfer and selection]] explains how this result changes the local selector and what remains open.

## How to verify

Read the proof and run the shared exact checks from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/original_price_selection/native_transfer/evidence/main.py
```

[[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/original_price_selection/native_transfer/evidence/_index|The evidence contract]] distinguishes complete finite reductions and retained witness checks from the universal prose arguments.

## Roadmap

The stated local result is closed at author scope. Universal original-price payment remains open in the linked research sketch.
