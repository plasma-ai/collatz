---
name: research/spine_potential/g1_tower_kill_l527/leads/anchor_chain_drop_forcing/evidence
desc: |
  Three exact-arithmetic checks: anchor_chain_drop.py verifies §1's
  per-step laws (DL-1, DL-4, the FLOOR bridge, the non-dropping step
  law) and the telescoped geometric display on every maximal
  non-dropping run, with honest control accounting;
  n5_drop_demand.py verifies §2b's per-step law on 8,759 steps and its
  telescoped display on 4,908 windows; n2_refuted_verify.py re-hunts
  and fully audits §2's non-dropping non-cascade witnesses. main.py
  runs all three and exits 0 iff every PASS line prints.
tags: []
sources: []
created: 2026-07-30T12:56:59Z
updated: 2026-12-09T06:13:26Z
---

# research/spine_potential/g1_tower_kill_l527/leads/anchor_chain_drop_forcing/evidence

[[research/spine_potential/g1_tower_kill_l527/leads/anchor_chain_drop_forcing/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/anchor_chain_drop_forcing/evidence/anchor_chain_drop.py|anchor_chain_drop.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/anchor_chain_drop_forcing/evidence/independent_converge_check.py|independent_converge_check.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/anchor_chain_drop_forcing/evidence/main.py|main.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/anchor_chain_drop_forcing/evidence/n2_hunt.py|n2_hunt.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/anchor_chain_drop_forcing/evidence/n2_refuted_verify.py|n2_refuted_verify.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/anchor_chain_drop_forcing/evidence/n5_drop_demand.py|n5_drop_demand.py]]: ...

***

Run `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/leads/anchor_chain_drop_forcing/evidence/main.py` (no arguments; several minutes — the witness
re-hunt scans every odd seed below 400,000 twice). It launches
`anchor_chain_drop.py`, `n5_drop_demand.py`, and
`n2_refuted_verify.py` with the running interpreter and exits 0 only
if they print `ANCHOR-CHAIN DROP CHECK PASS`,
`N5 DROP-DEMAND CHECK PASS`, and
`N1 step law holds on every strictly-deeper witness.` respectively.
`independent_converge_check.py` supplies the shared orbit/anchor
definitions; `n2_hunt.py` supplies the shared witness generator (and
re-runs its hunt on import).
