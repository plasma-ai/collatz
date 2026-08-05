---
name: spine_potential/L527_g1_tower_kill/leads/flat_face_bank_price/evidence
desc: |
  Machine evidence for the flat-face bank price: the score/bank
  identity, the per-hop 15th-power price, the Mersenne flat-hop
  exclusion corollary, and the per-run telescope bound — 347,947
  anchor hops over 20,000 odd seeds plus eight fixed extras, exact
  integers, four mutation controls.
tags: []
sources: []
created: 2026-07-29T20:45:00Z
updated: 2026-07-29T20:51:48Z
---

# spine_potential/L527_g1_tower_kill/leads/flat_face_bank_price/evidence

[[spine_potential/L527_g1_tower_kill/leads/flat_face_bank_price/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/flat_face_bank_price/evidence/main.py|main.py]]:
all seven identity/price checks on every hop (the (★) identity both
forms, the flat-hop 15th-power price, the bank-1 exclusion, the per-run
telescope, the drain law), with mutation controls M1–M4. Run:
`python3 main.py 40000`; expect `RESULT GREEN` with
`COUNTS {'hops': 347947, 'flat_hops': 18868, …}` and
`FLAT_RUN_LENGTHS {1: 18861, 3: 1, 4: 1}`.

***

One exact-integer driver, its definitions re-implemented from the live
ledger rows rather than imported. `main.py` replays every anchor hop of
every sampled odd orbit and holds the seven identity/price checks on
each hop, then measures the per-run telescoped price on every maximal
flat run. The mutation controls M1–M4 count how often each mutated
claim fails, so a zero count would expose a vacuous check.
