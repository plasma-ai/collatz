---
name: theory/g2_divergence/z/L441_cf_lock_partial_closing_theorem/evidence
desc: |
  Machine evidence for L441: from-scratch ladder derivation with the
  Diophantine spine, both zero windows exhaustively, the quadratic
  bound on a grid with its realized tightness pin, alignment and
  constant controls, the 12-cell intercept battery, the demand at
  all nine pairs, kill-rung rotation-constant data via an
  incremental recurrence, and Theorem L's 14 kill rows, exact
  boundary, and full 23683-scale sweep under both the recorded and
  repaired constants. Exact integers; no floats.
tags: []
sources: []
created: 2026-07-24T01:08:20Z
updated: 2026-12-09T05:59:14Z
---

# theory/g2_divergence/z/L441_cf_lock_partial_closing_theorem/evidence

[[theory/g2_divergence/z/L441_cf_lock_partial_closing_theorem/_index|..]]

[[theory/g2_divergence/z/L441_cf_lock_partial_closing_theorem/evidence/main.py|main.py]]: ...

[[theory/g2_divergence/z/L441_cf_lock_partial_closing_theorem/evidence/verify/_index|verify/]]: Second-route adversarial check for L441: independent word-engine
verification of both zero windows to (1054,665); c_max at both kill rungs
via affine composition (bits 90/1063), demand at all 9 pairs, and
L(23683)/L(23684) boundary; quadratic-bound grid with d(26000) = 12983 and
anti-aligned control; and orbit hunt over all 8192 odd starts < 2^14
confirming the kill window starts at none of the first 200 positions. Exit 0
= all survived.

***

One driver, `main.py`: 19 checks, exact integer and rational
arithmetic only, deterministic, exit 0 iff green; `--quick` strides
the per-scale sweep and caps the (1054,665) window, full mode runs
the complete window and all 23683 scales (both sub-second).
