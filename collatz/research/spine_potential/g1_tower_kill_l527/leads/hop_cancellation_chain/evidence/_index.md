---
name: research/spine_potential/g1_tower_kill_l527/leads/hop_cancellation_chain/evidence
desc: |
  Exit-determining leg for the hop chain: ramp truncations against
  the F4 block match -- truncation residues reproduce parity
  letters, contained F4 checks pass, zero complete post-bitlength
  hops sustained (censoring stated), seed-27 baseline nonvacuous,
  two mutation controls fire; main.py propagates (exit 0 = green).
tags: []
sources: []
created: 2026-07-30T10:37:49Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g1_tower_kill_l527/leads/hop_cancellation_chain/evidence

[[research/spine_potential/g1_tower_kill_l527/leads/hop_cancellation_chain/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/hop_cancellation_chain/evidence/main.py|main.py]]: ...

***

A single exit-determining leg: `main.py` runs `util/probe.py` — the
exact bounded probe of ramp truncations against the F4 block match —
and propagates its exit status. The probe checks that truncation
residues reproduce parity letters, that contained F4 congruences pass
on every guaranteed-complete hop, and that ramp truncations sustain
zero complete post-bitlength hops (censoring stated honestly), with a
seed-27 baseline calibrating the harness as nonvacuous and two
mutation controls that must fire. Exact integer arithmetic
throughout.
