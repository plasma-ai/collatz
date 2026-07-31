---
name: spine_potential/L527_g1_tower_kill/routes/pin_deficit_ledger/evidence
desc: |
  The exact-arithmetic pack behind the route: the independent
  cone-certificate dynamic program (52,407 transitions, uniform floors
  14 to 300 bits, 30 par-deflation checks in [-8,0], both mutations
  firing), the two bounded adaptive deficit hunts (901,632 transitions,
  max deficit 19 bits, no 32-bit event) with their JSON records, the
  exact cocycle form of the open obstruction, the increment-law and
  chain-lift probes with their records, the exact borrowing witness,
  and the 31.4M-state window-tree starvation exhaust.
tags: []
sources: []
created: 2026-07-30T15:35:00Z
updated: 2026-07-30T17:56:36Z
---

# spine_potential/L527_g1_tower_kill/routes/pin_deficit_ledger/evidence

[[spine_potential/L527_g1_tower_kill/routes/pin_deficit_ledger/_index|..]]

[[spine_potential/L527_g1_tower_kill/routes/pin_deficit_ledger/evidence/common.py|common.py]]: Shared cylinder/window machinery (the H1 window, the carry
recurrence, canonical addresses and pins) imported by the util probes.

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
  of the open sub-problem (route link 5's setting): the pin walk as a
  `×2^{−1}`-orbit segment mod `3^O` under the lift recurrence
  `O⁺ = O + d`, `C⁺ = 3^d C + 2^N(3^d − 2^d)`.
- `common.py` — shared cylinder/window machinery (H1 window, carry
  recurrence, canonical addresses and pins) imported by the two probes
  below.
- `util/probe_increment_law.py` — the link-5 increment-law checker:
  both coordinate forms of the affine law verified against the cylinder
  formula on random general-gap schedules, the realized orbits
  27/703/26623, and a ramp to a 2,012-bit modulus, with carry-sign and
  dropped-`2^N` mutations; the bounded-tree dichotomy checks (D1–D4)
  ride the same run. Run of record: JSON to
  `output/increment_law.json` — 389 + 83 + 46 transitions green, 363
  dichotomy transitions, zero violations, both mutations fire
  everywhere.
- `util/probe_chain_lift.py` — the link-5 chain-lift pruning checker:
  exhausts every unit address for `O ≤ 8` and every H1 window with
  `d_prev ≤ 10`; verifies exact integer doubling on all eligible chain
  pairs, top-half landing (deficit ≤ 1) of every shallow chain member
  under the gap-1 lift, desuspension recovery, and both mutations. Run
  of record: JSON to `output/chain_lift.json` — 41,309 chain pairs,
  287,634 window pins, 82,618 desuspensions, zero violations.
- `output/borrowing_witness.json` — the enemy-side exact exhibit
  (route link 5): prefix depths `(1, 4, 6, 3, 5)`, pin
  `424630669 ≡ 2445 (mod 2^{12})`, run `(3, 4, 5)` with deficits
  `2 → 6 → 13`, borrowed integer `3397045351`, forced crash — every
  identity of the dichotomy firing on it.
- `output/starvation_level12.json` — the window-tree starvation
  exhaust extended to 31,394,102 states (12 blocks, depth cap 30):
  exactly one inheritance entry, schedule `(2, 3)`, at-ceiling, dying
  immediately; the strict-growth mutation produces 41 hits by level 8,
  so the H1 window is load-bearing.
