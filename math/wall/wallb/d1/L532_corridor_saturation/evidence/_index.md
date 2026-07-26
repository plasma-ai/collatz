---
name: wall/wallb/d1/L532_corridor_saturation/evidence
desc: |
  Machine evidence for L532: the ramp DP validated against L299's
  proved closed form, the cone-equality and monotonicity sweeps
  with the m = 16 falsifier boundary, the kill table up to the
  cone caps, the twice-tight floor with exact margin, the ladder
  with both dead margins, the open-above witness table with the
  constructive family at every truncation, the O-floor, the FR3
  face compares, the M = 3 falsifier, and falsifier controls.
  Exact integers in every verdict path. Exit 0 = green.
tags: []
sources: []
created: 2026-07-24T17:21:22Z
updated: 2026-07-24T17:21:22Z
---

# wall/wallb/d1/L532_corridor_saturation/evidence

[[wall/wallb/d1/L532_corridor_saturation/_index|..]]

[[wall/wallb/d1/L532_corridor_saturation/evidence/main.py|main.py]]: Exact
integer verification via a ramp DP validated against L299's closed
form before use: the SAT-a cone-equality and monotonicity sweeps
with the N = 17 falsifier boundary, the RC45 kill table up to the
cone caps, the twice-tight floor (7, 11) with exact margin
51909916686336, the N = 11..17 ladder with both dead margins,
openness above the floor with the constructive family, the O-floor,
the FR3 face compares, the M = 3 falsifier, and named falsifier
controls. Both modes ~0.1 s.

***

Run `python3 main.py --quick` or `python3 main.py` (both ~0.1 s;
full extends the witness table from N <= 40 to N <= 60) from this
folder.
