---
name: theory/models_computation/source_elimination/L10035_first_digit_unbounded_early_peak
desc: "A first ternary departure does not bound an early inverse excursion."
tags: []
sources: []
id: "L10035"
statement: "For every integer P>=7 and each eta in {1,2}, infinitely many ordinary L5511 parameters j>=0 satisfy j=326211293769454532 mod2^117, v3(R_j-28)=1 and (R_j-28)/3=eta mod3, but no positive canonical head of price Q<R_j reaches T^4(n_j) along a native path whose shifted values x+1 are all at most P*R_j. Each such original nevertheless has the actual later power-head meeting at source clock N+157 and head clock A+134, with price 2^(A+13)<R_j."
status: "proved"
tier: 0
depends_on: ["L5511", "L10032"]
created: "2026-10-29T15:30:00Z"
updated: 2026-10-29T15:49:27Z
---

# theory/models_computation/source_elimination/L10035_first_digit_unbounded_early_peak

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10035_first_digit_unbounded_early_peak/_proof|_proof]]: A first ternary departure does not bound an early inverse excursion.

***

For every integer P>=7 and each eta in {1,2}, infinitely many ordinary L5511 parameters j>=0 satisfy j=326211293769454532 mod2^117, v3(R_j-28)=1 and (R_j-28)/3=eta mod3, but no positive canonical head of price Q<R_j reaches T^4(n_j) along a native path whose shifted values x+1 are all at most P*R_j. Each such original nevertheless has the actual later power-head meeting at source clock N+157 and head clock A+134, with price 2^(A+13)<R_j.

The [_proof](_proof.md) gives the argument. Standing is author-recorded, tier 0; no independent verification or kernel construction is claimed.

**Dependency roles.** [[theory/models_computation/source_elimination/L5511_terminal_companion_switch/_index|L5511 supplies the positive original family and its native terminal entrance]]; [[theory/models_computation/source_elimination/L10032_unbounded_early_inverse_peak/_index|L10032 supplies the ternary price isometry and the actual binary re-entry guard]].

**Research use.** [[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/original_price_selection/native_transfer/_index|Native transfer and selection]] explains how this result changes the local selector and what remains open.

## How to verify

Read the proof and run the shared exact checks from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/original_price_selection/native_transfer/evidence/main.py
```

[[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/original_price_selection/native_transfer/evidence/_index|The evidence contract]] distinguishes complete finite reductions and retained witness checks from the universal prose arguments.

## Roadmap

The stated local result is closed at author scope. Universal original-price payment remains open in the linked research sketch.
