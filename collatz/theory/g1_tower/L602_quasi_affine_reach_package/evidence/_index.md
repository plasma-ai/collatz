---
name: theory/g1_tower/L602_quasi_affine_reach_package/evidence
desc: |
  Four drivers copied runnable from the derivation package's evidence:
  Lemmas A-C and Theorem R checked exactly at every anchor of 407
  schedules with R.2 against the raw H1 definition; the exact VW
  threshold chart with integer certificates; the independent census
  implementation producing (3246, 219, 3027, 1464) with the lex-tie
  closure and the doubling probe; and the K=4 brute-force audit.
  main.py runs all four and asserts each all-green closing line.
tags: []
sources: []
created: 2026-07-31T15:10:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g1_tower/L602_quasi_affine_reach_package/evidence

[[theory/g1_tower/L602_quasi_affine_reach_package/_index|..]]

[[theory/g1_tower/L602_quasi_affine_reach_package/evidence/audit_k4_reach.py|audit_k4_reach.py]]: ...

[[theory/g1_tower/L602_quasi_affine_reach_package/evidence/main.py|main.py]]: ...

[[theory/g1_tower/L602_quasi_affine_reach_package/evidence/reach_cell.py|reach_cell.py]]: ...

[[theory/g1_tower/L602_quasi_affine_reach_package/evidence/resolve_reach_verify.py|resolve_reach_verify.py]]: ...

[[theory/g1_tower/L602_quasi_affine_reach_package/evidence/threshold_chart.py|threshold_chart.py]]: ...

***

The four drivers are copied runnable, byte-identical, from the derivation
package's evidence
(`collatz/theory/g1_tower/L602_quasi_affine_reach_package/derivation/evidence/`),
which also carries the collapse/family battery and the R.1
negative-direction driver that stay with the lead's VW-conditional
material. `main.py` runs all four with each one's standard arguments
(`reach_cell.py --trials 400 --blocks 400`; the others at their
defaults), writes each full text output under `output/`, and asserts
both the exit code and the driver's own all-green closing line — each
driver computes that line from its own checks and prints its failure
form otherwise. Every sweep is finite evidence for the card's
candidate proofs, never a proof of the eventual statements.
