---
name: theory/g1_tower/L217_ostrowski_battery_negative/evidence
desc: |
  Machine evidence for L217: the frozen battery re-executed from
  first principles -- certified CF of alpha, certified greedy digit
  engine with an exact on-lattice path, first-entrance record walk,
  exact-rational criterion evaluators (C1-C6), twin table, control
  manifest from the frozen rule, and the geography headline facts
  (sign covariance, anchor-shadow depths).
tags: []
sources: []
created: 2026-07-23T20:28:19Z
updated: 2026-10-07T22:39:00Z
---

# theory/g1_tower/L217_ostrowski_battery_negative/evidence

[[theory/g1_tower/L217_ostrowski_battery_negative/_index|..]]

[[theory/g1_tower/L217_ostrowski_battery_negative/evidence/main.py|main.py]]: ...

***

Nothing is read from committed output: the CF of alpha, every
offset, every Ostrowski digit (certified adaptive-precision sign
decisions with an exact on-lattice path), the first-entrance record
walk, the control manifest, and every criterion evaluator are
recomputed from scratch; only the pre-registered target-extraction
lists are hand-placed inputs under assets/: `sa_targets.csv`,
`sb_targets.csv`, and `sc_targets.csv` -- the target extraction
lists (base tuples per family), the pre-registered output of the
upstream straggler census, provenance the upstream census sweep's
extraction output. `main.py` recomputes every offset from
(u, m, m', eps) from scratch, and nothing else is read from disk.
