---
name: g2_divergence/z/L441_cf_lock_partial_closing_theorem/evidence/verify
desc: |
  Second-route check for L441 from the fresh-context adversarial
  round: both zero windows re-verified by an independent word engine
  to the full (1054,665) window; c_max at both kill rungs by affine
  composition (bits 90/1063), the demand at all 9 pairs, the
  L(23683)/L(23684) boundary re-derived; the quadratic-bound grid
  with the d(26000) = 12983 pin and the anti-aligned control; and a
  direct orbit hunt: all 8192 odd starts below 2^14, the kill window
  appears nowhere. Exit 0 = all attacks survived.
tags: []
sources: []
created: 2026-07-24T05:35:00Z
updated: 2026-07-24T05:35:00Z
---

# g2_divergence/z/L441_cf_lock_partial_closing_theorem/evidence/verify

[[g2_divergence/z/L441_cf_lock_partial_closing_theorem/evidence/_index|..]]

[[g2_divergence/z/L441_cf_lock_partial_closing_theorem/evidence/verify/main.py|main.py]]:
exact-integer legs on independent machinery: both zero windows
re-verified with an own word engine and aligned comparator to the
full (1054, 665) window, c_max at both kill rungs recomputed by
affine composition over all rotations (bits 90/1063) with the demand
D q' < 2^h at all 9 pairs and the L(23683)/L(23684) boundary
re-derived, and the quadratic bound checked in integer form on an
L-grid with the d(26000) = 12983 tightness pin plus an anti-aligned
control. A direct orbit hunt then tests the theorem on real orbits
rather than via its proof: for every odd start below 2^14, the
shifted kill window matches no parity word from any of the first
200 positions.

***

**Provenance.** `main.py` was written by the fresh-context verifier of
the z/c2 stragglers band during L441's adversarial verification round
and committed here verbatim from its inline radio delivery (no edits;
no flags parsed -- `--quick` is accepted and ignored).

**What it adds.** The theorem is tested on real orbits, not only via
its proof: the direct hunt walks every odd start below 2^14 and shows
the 92-letter shifted kill window appears nowhere in any parity word
-- a leg no filed evidence runs. The zero windows ride an independent
word engine and comparator, the constants come from affine
composition rather than the closed-form route, and the anti-aligned
control (357 defects against the aligned 1) demonstrates that the
alignment hypothesis is decisively load-bearing rather than
decorative.

**Runtime.** ~0.5 s; no quick/full split.
