---
name: g2_divergence/z/L441_cf_lock_partial_closing_theorem/evidence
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
updated: 2026-07-24T05:27:36Z
---

# g2_divergence/z/L441_cf_lock_partial_closing_theorem/evidence

[[g2_divergence/z/L441_cf_lock_partial_closing_theorem/_index|..]]

[[g2_divergence/z/L441_cf_lock_partial_closing_theorem/evidence/main.py|main.py]]: Exact
integer/rational verifier (19 checks, ~0.2 s): the convergent ladder of
log2 3 re-derived from scratch against the integer oracle sign(3^q - 2^h)
with the Diophantine spine (C1-C3), Lemma S's zero windows at the
supercritical and subcritical rungs with the quadratic bound on an L grid to
26000 and its d(26000) = 12983 tightness pin, the alignment and constant
controls, the twelve-cell S6 intercept battery, Lemma D's demand and
rotation-constant data at the kill rungs, and Theorem L's 14 kill rows, the
exact L(23683)/L(23684) boundary, and the full 23683-scale sweep under both
the recorded c_mid and the repaired c_max.

[[g2_divergence/z/L441_cf_lock_partial_closing_theorem/evidence/verify/_index|verify/]]:
Second-route check for L441 from the fresh-context adversarial round: both zero
windows re-verified by an independent word engine to the full (1054,665) window;
c_max at both kill rungs by affine composition (bits 90/1063), the demand at all
9 pairs, the L(23683)/L(23684) boundary re-derived; the quadratic-bound grid
with the d(26000) = 12983 pin and the anti-aligned control; and a direct orbit
hunt: all 8192 odd starts below 2^14, the kill window appears nowhere. Exit
0 = all attacks survived.

***

One driver, `main.py`: 19 checks, exact integer and rational
arithmetic only, deterministic, exit 0 iff green; `--quick` strides
the per-scale sweep and caps the (1054,665) window, full mode runs
the complete window and all 23683 scales (both sub-second).
