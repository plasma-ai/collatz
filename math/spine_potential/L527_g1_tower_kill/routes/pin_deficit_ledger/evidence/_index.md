---
name: spine_potential/L527_g1_tower_kill/routes/pin_deficit_ledger/evidence
desc: |
  The exact-arithmetic pack behind the route: the independent
  cone-certificate dynamic program (52,407 transitions, uniform floors
  14 to 300 bits, 30 par-deflation checks in [-8,0], both mutations
  firing), the two bounded adaptive deficit hunts (901,632 transitions,
  max deficit 19 bits, no 32-bit event) with their JSON records, and
  the exact cocycle form of the open obstruction.
tags: []
sources: []
created: 2026-07-30T15:35:00Z
updated: 2026-07-30T15:35:00Z
---

# spine_potential/L527_g1_tower_kill/routes/pin_deficit_ledger/evidence

[[spine_potential/L527_g1_tower_kill/routes/pin_deficit_ledger/_index|..]]

***

All scripts are standard-library python3 with exact integer/`Fraction`
arithmetic and explicit command-line bounds; runs are deterministic.

- `util/probe_cone.py` — the independent (from-scratch) dynamic program
  behind link 6: exhausts the near-critical cone, retains per depth the
  exact largest rational multiplier `Π(3^{d_i}+1)/2^{d_{i+1}+1}`, and
  emits uniform per-level seed floors plus bottom/mid/top-path
  par-deflation checks with the carry-sign and dropped-2^N pin
  mutations. Run of record: `python3 util/probe_cone.py` from d0 = 10,
  ten levels, width denominator 6, 120-second self-bound, JSON to
  `output/cone_breadth.json` — floors 14, 20, 30, 43, 60, 79, 112,
  155, 216, 300 bits; all 30 par differences in [−8, 0]; both
  mutations fire on all 30.
- `util/search_deficit_words.py`, `util/deep_search.py` — the two
  bounded adaptive beam hunts for a designed-word deficit enemy
  (pre-registered threshold: deficit ≥ 32 bits at 8 consecutive anchors,
  odd-mass ≥ 500). Runs of record (bounds on the command lines inside
  `output/deficit_breadth.json` and `output/deficit_deep.json`):
  901,632 exact transitions total, maximum observed deficit 19 bits, no
  threshold event. Beam searches, not range theorems: survival is
  computational evidence only.
- `output/obstruction_form.md` — the exact shrinking-target/cocycle form
  of the open sub-problem (route link 5): the pin walk as a
  `×2^{−1}`-orbit segment mod `3^O` under the lift recurrence
  `O⁺ = O + d`, `C⁺ = 3^d C + 2^N(3^d − 2^d)`.
