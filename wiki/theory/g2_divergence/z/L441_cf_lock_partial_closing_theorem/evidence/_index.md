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
updated: 2026-10-07T22:47:23Z
---

# theory/g2_divergence/z/L441_cf_lock_partial_closing_theorem/evidence

[[theory/g2_divergence/z/L441_cf_lock_partial_closing_theorem/_index|..]]

[[theory/g2_divergence/z/L441_cf_lock_partial_closing_theorem/evidence/main.py|main.py]]: ...

[[theory/g2_divergence/z/L441_cf_lock_partial_closing_theorem/evidence/verify/_index|verify/]]: Second-route check for L441 from the fresh-context adversarial
round: both zero windows re-verified by an independent word engine
to the full (1054,665) window; c_max at both kill rungs by affine
composition (bits 90/1063), the demand at all 9 pairs, the
L(23683)/L(23684) boundary re-derived; the quadratic-bound grid
with the d(26000) = 12983 pin and the anti-aligned control; and a
direct orbit hunt: all 8192 odd starts below 2^14, the kill window
starting at none of the first 200 positions of any parity word.
Exit 0 = all attacks survived.

***

One driver, `main.py`: 19 checks, exact integer and rational
arithmetic only, deterministic, exit 0 iff green; `--quick` strides
the per-scale sweep and caps the (1054,665) window, full mode runs
the complete window and all 23683 scales (both sub-second).
