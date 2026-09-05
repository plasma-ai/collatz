---
name: research/spine_potential/g1_tower_kill_l527/routes/clearance_rate_path/evidence
desc: |
  The map's weakest-joint probe, exact integers: closed anchor form,
  canonical witness accounting, financing and L521(e) certificates,
  score-drop ledger, tail-floor certificate, and the composed
  bank/record ledger over multi-pd windows (exact increment ledger,
  strict clock bound, the positive-clearance substitution with its
  zero-clearance boundary counted, summation by parts), with mutation
  controls.
tags: []
sources: []
created: 2026-07-29T14:30:41Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g1_tower_kill_l527/routes/clearance_rate_path/evidence

[[research/spine_potential/g1_tower_kill_l527/routes/clearance_rate_path/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/clearance_rate_path/evidence/main.py|main.py]]: ...

***

***

`main.py` follows every seed in [1, 5000) plus 2^60 − 1 to its first 1,
computes D3, pd, anchors, and clearances straight from L527's definitions,
and checks the seam this map leans on: the closed anchor formula and an
actual attaining later anchor, the pd-anchor cap and block minimum, the
canonical-witness facts and the accounting identity Q = 3D − 2·tau, the
exact window product identity, the financing certificate, and the
tail-floor form — with mutation controls that must fail (sign-site factor
flipped, endpoint factor deleted, and kin). Standard library/_index.md only, exact
integers, deterministic, about a minute. Exit 0 = the seams compose; any
failure is a defect in this map, never in the cited rows.
