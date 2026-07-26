---
name: g2_divergence/b1/L54_residue_cutoff_route_nogo/evidence
desc: |
  Machine evidence for L54: child-count primitives vs brute force
  (both signs), the exact 27-witness and 515/1411 anchors at
  (5, 3000), escape-fraction brackets at 10^4 and 10^6, the S1
  floor-system degeneracy run (N_up > x, depth 12, h <= 3, both
  signs), S2 steelman inflation brackets, and the exact sign-blind
  calibration counts 162122/174392 at 10^6. Exact integers only.
tags: []
sources: []
created: 2026-07-23T21:51:19Z
updated: 2026-07-25T00:56:51Z
---

# g2_divergence/b1/L54_residue_cutoff_route_nogo/evidence

[[g2_divergence/b1/L54_residue_cutoff_route_nogo/_index|..]]

[[g2_divergence/b1/L54_residue_cutoff_route_nogo/evidence/main.py|main.py]]: Exact
integer re-derivation of the four channels: child-count primitives
against brute force in both signs, the 27-witness with the exact
Within/Memb anchors 515/1411 at (5, 3000), S3 escape-fraction
brackets at x = 10^4 (quick) and 10^6 (full), the S1
floor-T/blind-B system run to depth 12 (h <= 3, both signs) showing
every certified bound trivial (N_up > x), S2 steelman inflation
within (1, 3^h] and the stated full-mode brackets, and the
sign-blind calibration counts 162122/174392 at 10^6.

[[g2_divergence/b1/L54_residue_cutoff_route_nogo/evidence/verify/_index|verify/]]:
Second-route check for L54, preserved from the fresh-context adversarial
verification round: every exact anchor recomputed by fresh code — the
27-witness, the Memb/Within anchors at (5, 3000) by independent sweeps, the 3n-1
calibration counts at 10^6 reproduced exactly by an independent 500k-orbit
classification, and the S1 degeneracy channel reimplemented from _proof.md's
prose alone (the fatal channel reproduces from the text). Exit 0 = all attacks
survived.

***

main.py: 47 checks quick (~2 s), 49 full (~2-4 min; the x = 10^6
membership and BFS sweeps dominate). Exit 0 = green. The
not-machine-checkable pieces (asymptotic S3 claims, model
fidelity) are documented in the module docstring and _proof.md.
