---
name: wall/wallb/d2_d3/L643_margin_gate_theorem/evidence
desc: |
  Machine evidence for L643: at every first mismatch over unit
  heads < 2^14 (both bump levels) the z-orbit retrace, G1 at every
  k <= j, G2's governance to the gate with the mod-9 steering law,
  G3's signs with k* < j, and G4's boundary layer are asserted;
  plus the pure-orbit box (identity + sign, every odd unit
  |m| <= 5001, depth 300). Standard library only; exit 0 = green.
tags: []
sources: []
created: 2026-07-30T11:30:29Z
updated: 2026-07-30T11:48:33Z
---

# wall/wallb/d2_d3/L643_margin_gate_theorem/evidence

[[wall/wallb/d2_d3/L643_margin_gate_theorem/_index|..]]

[[wall/wallb/d2_d3/L643_margin_gate_theorem/evidence/governance_check.py|governance_check.py]]:
Self-contained all-assert leg for G1-G4 (events + pure-orbit box);
scale flags --bits / --m-max / --k-steps.

[[wall/wallb/d2_d3/L643_margin_gate_theorem/evidence/main.py|main.py]]:
Aggregating entry point: runs the governance leg at audit scale;
~30 s.

[[wall/wallb/d2_d3/L643_margin_gate_theorem/evidence/out/_index|out/]]: Machine-written run output (governance.json), regenerated on
every run of evidence/main.py. Committed for inspection only;
carries zero evidentiary weight -- verify by re-running.

***

Run from the repo root:

```sh
python3 math/wall/wallb/d2_d3/L643_margin_gate_theorem/evidence/main.py
```

The statement's larger machine cap reproduces with
`python3 governance_check.py --bits 16 --m-max 20001 --k-steps 400`
(run from this directory; ~4 min).
