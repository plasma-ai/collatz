---
name: theory/g1_tower/L602_quasi_affine_reach_package/evidence
desc: |
  Four derivation-package drivers run from their single home: 407 schedules
  checking Lemma A at every anchor and Lemmas B-C / Theorem R at late anchors
  of long-enough windows (short windows skipped), plus R.2 against raw H1;
  exact VW threshold chart with integer certificates; independent census
  giving (3246, 219, 3027, 1464) with lex-tie closure and doubling probe; and
  K=4 brute-force audit. main.py runs all four and asserts each passing
  closing line.
tags: []
sources: []
created: 2026-07-31T15:10:00Z
updated: 2026-12-09T05:59:14Z
---

# theory/g1_tower/L602_quasi_affine_reach_package/evidence

[[theory/g1_tower/L602_quasi_affine_reach_package/_index|..]]

[[theory/g1_tower/L602_quasi_affine_reach_package/evidence/main.py|main.py]]: ...

***

The four drivers live in the derivation package's evidence
(`wiki/theory/g1_tower/L602_quasi_affine_reach_package/derivation/evidence/`),
which also carries the collapse/family battery and the R.1
negative-direction driver that stay with the lead's VW-conditional
material; `main.py` runs them there by relative path, so each program has
one home. `main.py` runs all four with each one's standard arguments
(`reach_cell.py --trials 400 --blocks 400`; the others at their
defaults), writes each full text output under `output/`, and asserts
both the exit code and the driver's own all-green closing line — each
driver computes that line from its own checks and prints its failure
form otherwise. Every sweep is finite evidence for the card's
candidate proofs, never a proof of the eventual statements.
