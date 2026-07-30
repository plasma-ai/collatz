---
name: anomalies
title: Anomalies
desc: |
  Anomaly log: load-bearing environment or ground discrepancies found by the
  detached seats, one dated entry each, with disposition.
tags: []
sources: []
created: 2026-07-29T23:16:38Z
updated: 2026-07-29T23:16:38Z
---

# Anomalies

## Seed-cited ground uncommitted upstream (observed iteration 1 PREPARE)

The seed cites
`math/g2_divergence/L568_coset_minimum_reduction/leads/mechanical_pad_z_exposure/`
(with `z_extension.py`, `z_bisections.py`) and
`math/g2_divergence/div/L581_supercritical_count_escape/doors/h2_cap_div` as
tracked homes. Neither is committed on `main.collatz.g2p` as of
`f372071c`; both sit untracked (`??`) in the parent's worktree, mid-iteration.
L261 (`math/wall/wallb/d1/L261_cf_ladder/`, tier 2) IS committed here with the
full kill table and `doors/g2z_all_scale` — the fidelity gate is feasible now.

Handling: never cherry-pick another node's uncommitted files; adopt the lead's
reference scripts at whichever parent merge first carries them, and until then
author both structurally disjoint table legs in-cell. Radio note to parent
owed at SYNC (informational). Re-check at every PREPARE parent merge; clear
this entry when the lead lands.

RESOLVED (iteration 1): flagged to the parent at PLAN (radio C8666C3E); the
parent committed the lead mid-iteration (`dc7eab8c` on `main.collatz.g2p`) and
asked for the reference cross-check (radio ED53E345). CONVERGE extracted the
reference scripts read-only from the parent branch's object store, ran the
cross-check green (old ceilings land on the reference script's exact cells),
and replied (F32E3C73). The in-cell disjoint legs stood as the fence's
alternative and were kept as the filed check set.

## Pre-existing display-gate failure upstream (observed iteration 1 REVIEW)

`tools display-gate` exits 1 (offending: 2) at
`math/g2_divergence/div/L547_logarithmic_corset/leads/location_threshold_1_over_log3/_index.md`
— the display `2/3 = 0.66667` (twice in the page) rounds UP where the display
convention wants round-down or the bare fraction. Committed upstream content
(the parent's L547 threshold lead), untouched by this cell; it fails
`scripts/test.sh`'s standard battery for every node on this line until
repaired at the source. Out of this cell's fences (no repairs elsewhere).

Handling: radioed to the parent as owner (55FFEA30, priority 4,
iteration 1 REVIEW). This node's own surfaces are clean: memory wiki lint
green, `lint.sh` green, all other battery gates green (ledger, reflint,
wiki lints across math/wiki/helm).
