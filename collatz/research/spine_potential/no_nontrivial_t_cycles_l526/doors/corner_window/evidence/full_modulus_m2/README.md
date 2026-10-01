---
name: research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/full_modulus_m2/README
title: full_modulus_m2 — the two-block (m = 2) kill engine
desc: |
  Run instructions for the m = 2 kill engine of the
  full_modulus_exponential_congruence lead: the run_all.py command
  with its scratch output-directory argument, and the expected
  AGGREGATE RESULT PASS terminal line with its row counts, planted
  controls, compile leg, and deterministic-rerun check.
tags: []
sources: []
created: 2026-07-31T03:39:09Z
updated: 2026-07-31T03:39:09Z
---

# full_modulus_m2 — the two-block (m = 2) kill engine

***

Runnable check for the m = 2 section of the
`full_modulus_exponential_congruence` lead. Run with the output
directory as YOUR OWN scratch (the driver takes it as its sole
positional argument and writes nothing else):

```sh
python3 run_all.py /tmp/full_modulus_m2_check
```

Expected terminal line: `AGGREGATE RESULT PASS` (3,025 identity rows,
8,281 independent rows, 2,701 corner pairs, 46,539 schema words, 7
twin rotations, 4 planted controls rejected with nonzero exit, a
compile leg, and a byte-identical deterministic rerun).
