---
name: models_computation/L21_fixed_level_obstruction/evidence
desc: |
  Machine evidence for L21: the survivor DP recomputed from
  scratch with exact count anchors and truncated fractions,
  witness-first nonemptiness at every level, the dip law verified
  structurally (append-1 never dips; realized levels equal the
  Beatty set), an independent first-dip census, the threshold
  audit at straddling members, and mutation probes. Exact
  integers; quick ~0.07 s, full ~0.1 s.
tags: []
sources: []
created: 2026-07-23T16:49:26Z
updated: 2026-07-25T00:56:51Z
---

# models_computation/L21_fixed_level_obstruction/evidence

[[models_computation/L21_fixed_level_obstruction/_index|..]]

[[models_computation/L21_fixed_level_obstruction/evidence/main.py|main.py]]: Exact
integer verifier (deterministic, ~0.1 s): the survivor DP recomputed from
scratch with the N3(20) / N3(40) anchors, truncated fractions, witness-first
nonemptiness, and the multiplier-5 cousin counts; the dip law structurally
(append-1 never dips, realized first-dip levels exactly the Beatty set); an
independent DFS census reproducing the per-level first-dip counts; the
threshold audit at every straddling member with the n = 1 realization; and
two mutation probes that must desynchronize the anchors and the dip levels.

***

Run `python3 main.py` (full) or `python3 main.py --quick`;
exit 0 means every check passed.
