---
name: spine_potential/L527_g1_tower_kill/routes/cyclotomic_hankel_2adic_window/evidence
desc: |
  Three drivers: the exact-rational window enclosure with mutation
  controls (window_constant), the day-one (30,1) sign certificate
  (window_falsifier), and the independent primary-source audit that
  reproduces Rochev's own printed specializations
  (independent_rochev_audit). main.py aggregates with content-sense
  gates (exit 0 = green).
tags: []
sources: []
created: 2026-07-31T15:10:00Z
updated: 2026-07-31T15:10:00Z
---

# spine_potential/L527_g1_tower_kill/routes/cyclotomic_hankel_2adic_window/evidence

[[spine_potential/L527_g1_tower_kill/routes/cyclotomic_hankel_2adic_window/_index|..]]

[[spine_potential/L527_g1_tower_kill/routes/cyclotomic_hankel_2adic_window/evidence/independent_rochev_audit.py|independent_rochev_audit.py]]: The independent audit written from the primary page images (no
shared code with the other drivers): reproduces Rochev's own printed
Corollary 1.1 (lambda < 12/5) and Remark 1.2 (lambda < 45/28) from
the same (1.8)-(1.13) machinery, derives Gamma from definition (1.7)
by rational interval arithmetic, checks the 3.16 branch selections,
runs the all-integer corridor sweep 3^(116c) < 2^(189(c+h)) for
c <= 120 plus the off-corridor lambda = 1 leg, verifies hypotheses
(i)/(ii) for all positive parameters, and re-runs the dividend-drop
control. Closing line `RESULT: 28/28 checks passed`.

[[spine_potential/L527_g1_tower_kill/routes/cyclotomic_hankel_2adic_window/evidence/main.py|main.py]]: The aggregating entry point: runs the three drivers, writes each
run's stdout (and the drivers' JSON results) under output/, and gates
on the printed content — computed verdicts, mutation controls,
certificates, check counts; booleans computed, never hardcoded. Exit
0 = green.

[[spine_potential/L527_g1_tower_kill/routes/cyclotomic_hankel_2adic_window/evidence/window_constant.py|window_constant.py]]: Rigorous rational enclosures for the m = 2 window: gamma, the lower
threshold tau_0, the corridor edge, the KRVZ printed Archimedean
control, the naive single-value role-swap control (which lands
outside the corridor), the dividend-drop control tau_0 = 16/21, and
two mutation controls (wrong orientation; dividend drop). Fractions
only; decimal strings outward-rounded for presentation.

[[spine_potential/L527_g1_tower_kill/routes/cyclotomic_hankel_2adic_window/evidence/window_falsifier.py|window_falsifier.py]]: The exact day-one sign certificate at (c,h) = (30,1): alpha = 5/24,
beta = 7/54, the all-integer chain lambda < 8/5 < 189/116 <
threshold, the decisive exponent bounded below by 17/1080 > 0, the
tau-coordinate chain tau_0 < 116/189 < 5/8, the dividend-drop
certificates, and two content-coupled mutation controls. No
floating-point operation participates in a decision.

***

The three drivers are decision-exact — every verdict is reached by
rational cross-multiplication or all-integer chains, with decimals for
presentation only — and main.py gates on their printed computed
content, never a hardcoded boolean. The independent audit shares no
code with the other drivers and validates the Rochev import against
the primary source's own printed specializations.
