---
name: g2_divergence/c2/L58_window_schedule_certificates/doors
desc: |
  Doors on L58: the sweep-completion program (odd-cap and grid
  edges bind the certified windowed ladder at k >= 6; missing
  baselines and independent eps = -1 searches), and the per-class
  partial-retirement policy family (the faithful Krasikov-Lagarias
  generality Definition G1 admits but no search yet exercises).
  Both open.
tags: []
sources: []
created: 2026-07-23T21:00:37Z
updated: 2026-07-24T11:52:03Z
---

# g2_divergence/c2/L58_window_schedule_certificates/doors

[[g2_divergence/c2/L58_window_schedule_certificates/_index|..]]

[[g2_divergence/c2/L58_window_schedule_certificates/doors/o_cap_sweep_completion/_index|o_cap_sweep_completion/]]:
Open door: complete and widen the windowed sweeps. The winning window top sits
AT the searched odd-cap at k = 6, 7, 8 and at BOTH grid edges at k = 9; the
k = 9 deeper-depth probe never ran; trivial baselines are missing at k = 8
(eps = -1) and k = 9; and k = 8, 9 have no independent eps = -1 search
(transport witnesses only). Every completed cell can only raise the certified
ladder. Status: open.

[[g2_divergence/c2/L58_window_schedule_certificates/doors/partial_retirement_policies/_index|partial_retirement_policies/]]:
Open door: the per-class partial-retirement policy family. Definition G1 allows
each window cell to retire any nonnegative integer amount per class; every
certificate in the recorded searches uses binary per-cell retirement (all or
nothing). The gap to the Krasikov-Lagarias 0.84 reference is plausibly policy
richness: a per-class or LP-style schedule search is the recorded extension if
the binary ladder stalls. Status: open.

***

Both doors are computational programs inside the certified class:
neither changes the claim's statement, and by the soundness theorem
anything they find can only raise the certified ladder.
