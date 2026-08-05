---
name: spine_potential/L527_g1_tower_kill/leads/hankel_window_period_perimeter/evidence
desc: |
  Seven drivers: the exact (m,s) perimeter with rational certificates;
  the period-p bridge verified against the L601 carry recursion at
  p = 1..6 with mutation controls; the period-graded reach law; the
  two-encoding robustness check; the DIV*-free widening; the H1
  boundary against the kernel definitions (20418 checks); and a third
  independent implementation of R1(a). main.py aggregates with
  content-sense gates on each driver's printed verdict (exit 0 =
  green).
tags: []
sources: []
created: 2026-07-31T15:10:00Z
updated: 2026-07-31T15:10:00Z
---

# spine_potential/L527_g1_tower_kill/leads/hankel_window_period_perimeter/evidence

[[spine_potential/L527_g1_tower_kill/leads/hankel_window_period_perimeter/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/hankel_window_period_perimeter/evidence/encoding_robustness.py|encoding_robustness.py]]: P4: the two encodings of the 2p values (E1 naive `d=1, m=2p`; E2
degree `d=p, m=2` via Rochev's Remark 1.1), E2 strictly better yet
still failing at every `p >= 2`, with the exact `p = 2` certificate
`T_E2 < 49275/37298 < 3/2` and the `T_E2 -> 1` limit. Closing line
`RESULT: 5/5 checks passed`.

[[spine_potential/L527_g1_tower_kill/leads/hankel_window_period_perimeter/evidence/general_period_bridge.py|general_period_bridge.py]]: P2: the period-p bridge (2p Tschakaloff points at one modulus
q' = Q^p) verified against an independent implementation of the L601
carry recursion at p = 1..6 mod 2^512, five content-coupled mutation
controls, and hypothesis (i) for the 2p points. Closing line
`RESULT: 11/11 checks passed`.

[[spine_potential/L527_g1_tower_kill/leads/hankel_window_period_perimeter/evidence/main.py|main.py]]: The aggregating entry point: runs the seven drivers, writes each
run's stdout (and the drivers' JSON results) under output/, and gates
on the printed content — closing lines, check counts, no FAIL lines,
all mutations fired; booleans computed, never hardcoded. Exit 0 =
green.

[[spine_potential/L527_g1_tower_kill/leads/hankel_window_period_perimeter/evidence/period_graded_reach.py|period_graded_reach.py]]: P3: the bridge re-verified by a second summation route at p = 1
(reproducing R1(a)) and p = 2 (the four-point decomposition) with six
mutation controls, then the period-graded reach law B1-B4: the lower
edge rises strictly, p = 1 alone covers the whole corridor, every
band nonempty, T(2p) -> 1. Closing line `RESULT: 12/12 checks
passed`.

[[spine_potential/L527_g1_tower_kill/leads/hankel_window_period_perimeter/evidence/r1_word_h1_boundary.py|r1_word_h1_boundary.py]]: P6: the H1 boundary WordH1(v) iff 3c > 2h against the kernel
definitions — the definitional pd check versus the Lemma-1+2 closed
reduction at every position of sampled blocks over a 16-point grid
spanning all three regimes, Proposition 3's interval laws, the
growing/bounded witness legs, the divScale bit-drift probe, four
mutation controls. Closing line `RESULT: PASS (20418 checks, 0
failures, mutations all fired)`.

[[spine_potential/L527_g1_tower_kill/leads/hankel_window_period_perimeter/evidence/r1a_third_check.py|r1a_third_check.py]]: P7's carrier re-checked: a third independent implementation of both
sides of R1(a) (kernel carry recursion vs the closed 2-adic form) at
fresh points — on-corridor, off-corridor, and the 3c = 2h boundary —
mod 2^300, three mutation controls. Closing line `RESULT: PASS (4
identity checks, 0 failures, mutations all fired)`.

[[spine_potential/L527_g1_tower_kill/leads/hankel_window_period_perimeter/evidence/rochev_perimeter.py|rochev_perimeter.py]]: P1 and the successor demand: rigorous rational enclosures for
T(m,s) against log_2(3) across every tabulated configuration
(including (1.11)'s first leg), the two exact rational certificates
(m = 2 covers via 189/116 > 8/5; m = 3 fails via 17200/11913 < 3/2),
the coverage-iff-s<=2 statement, and gamma_need(m). Closing line
`PASS rochev_perimeter`.

[[spine_potential/L527_g1_tower_kill/leads/hankel_window_period_perimeter/evidence/tape_form_widening.py|tape_form_widening.py]]: P5: the corridor/DIV* identity, (1.13) on the whole positive
quadrant (off-corridor lambda = 1), and the uncovered low band that
grows with p and fills the corridor — the DIV*-free re-framing
against L687's tape form. Closing line `RESULT: 7/7 checks passed`.

***

One driver per perimeter claim, each closing with a printed verdict
line; `main.py` runs all seven and gates on the printed content —
closing lines, check counts, absence of FAIL lines, every armed
mutation fired — with the booleans computed, never hardcoded. Every
verdict-determining comparison is exact rational or integer
arithmetic.
