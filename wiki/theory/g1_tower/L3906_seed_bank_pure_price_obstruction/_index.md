---
name: theory/g1_tower/L3906_seed_bank_pure_price_obstruction
desc: Every positive convergent-seed bank with pure odd excess fails to contract literal sources with odd core seven.
tags: []
sources: []
id: L3906
statement: |
  For every bank of L3905, strict original descent after k pure
  inverse odd steps requires k>=d+3. A positive integral resulting
  shifted source U is at least 2^k. Consequently none of these banks,
  with any verified positive odd seed c or any pure excess k, gives
  U<Y at Y=7*2^d. There are literal ordinary sources n=7*2^d-1
  with initial word 1^d 0 1^e 0 1 and both d,e arbitrarily large.
  This is an obstruction to that entire pure-excess specialization;
  it makes no assertion about arbitrary mixed excess words or H1.
status: proved
tier: 0
depends_on: [L3905]
created: 2026-10-27T20:16:18Z
updated: 2026-10-27T20:22:25Z
---

# theory/g1_tower/L3906_seed_bank_pure_price_obstruction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3906_seed_bank_pure_price_obstruction/_proof|_proof]]: Proof of the exact statement and its scope for ordinary positive sources.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
is not independently reviewed or formally verified.

The pure continuation fails even when all seed trajectories are
allowed. A repair must change the excess word, the bank construction,
or the original-source consumer. A mixed excess word contains its
own affine carry and is outside this obstruction.

The [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/_index|growing-bank construction]] explains how this
statement enters the whole-source descent sketch. Its
[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/evidence/_index|finite evidence]] checks the displayed
identities and controls; the proof supplies the quantified statement.

## Roadmap

The stated result is closed at author standing. The construction still
needs a fully integral, paid head on the same hypothetical H1 source.
No occurrence theorem or solution of L527 is claimed.
