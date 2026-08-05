---
name: spine_potential/L527_g1_tower_kill/routes/backward_toll_window/evidence
desc: |
  Exact-integer leg for the backward-toll lead: the seed-free backward
  congruence verified on 58,008 raw-orbit windows (zero failures,
  56,523 exact-face hits), pinch-margin tables on the rebuilt tower
  prefix gated against the published anchor deficits, coverage scans
  on the rent schedule and the (9/8, 1/10) frontier, and per-block
  kill-condition measurements; stdlib only, exit 0 = green.
tags: []
sources: []
created: 2026-08-01T02:05:00Z
updated: 2026-08-01T07:23:26Z
---

# spine_potential/L527_g1_tower_kill/routes/backward_toll_window/evidence

[[spine_potential/L527_g1_tower_kill/routes/backward_toll_window/_index|..]]

[[spine_potential/L527_g1_tower_kill/routes/backward_toll_window/evidence/backward_toll_probe.py|backward_toll_probe.py]]: The four legs (raw-orbit identity, tower-prefix pinch margins with
gated deficit series, schedule coverage scans, per-block (KC)
checks). Run: `python3 backward_toll_probe.py`; expect
`checks=58008 congruence failures=0` and exit 0.

[[spine_potential/L527_g1_tower_kill/routes/backward_toll_window/evidence/keying_witness_probe.py|keying_witness_probe.py]]: The keying-witness legs: real-orbit margin calculus (11,945 checks),
the plateau family (depth-keyed windows fail at every c down to
bank 1; adaptive window fires), the drained spike family (elementary
bank-floor kill), and demand micro-facts. Run:
`python3 keying_witness_probe.py`; expect `CHECKS=11945 FAILURES=0`.

[[spine_potential/L527_g1_tower_kill/routes/backward_toll_window/evidence/mass_window_check.py|mass_window_check.py]]: The depth-mass keying law on real orbits: exact face from a
seed-tracking onset onward, seed-free residue equal to the mantissa
on every exact-face window, carry positivity, both kappa-threshold
certificates. Run: `python3 mass_window_check.py`; expect ALL PASS.

[[spine_potential/L527_g1_tower_kill/routes/backward_toll_window/evidence/padding_word_check.py|padding_word_check.py]]: The clock-dilution witness: pd anchors = spikes exactly, H1-tending
and DIV* legs, window depth-sums linear with pinch margins falling at
every tested fraction, realized 451-bit-seed prefix leg. Run:
`python3 padding_word_check.py`; expect `0 checks failed` and exit 0.

***

Four self-contained exact-integer probes carry the route's computational
leg: the backward-toll congruence and pinch-margin battery, the
keying-witness margin calculus with its plateau and drained-spike
families, the depth-mass keying law on real orbits, and the
clock-dilution padding word. Each runs stdlib-only and prints its own
check counts; exit 0 is the only evidentiary state.
