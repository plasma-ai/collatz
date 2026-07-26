---
name: g2_divergence/z/L313_critical_line_residue_routing/evidence/verify
desc: |
  Second-route check for L313 from the fresh-context adversarial
  round: an independent e-oracle recomputes e(m*) for all five
  N-rows; all 27 rotation constants of the (17,27) floor word
  recomputed by affine-map composition -- no residue 0 mod 5077565,
  minimum distance 121789 re-derived; the rung profile rebuilt as a
  Christoffel word reproducing the min-phase defect pin = 3; and the
  firing-phase analysis (the b0 = 60 kill fires exactly at the
  min-defect phase 0). Exit 0 = all attacks survived.
tags: []
sources: []
created: 2026-07-24T05:20:00Z
updated: 2026-07-24T05:20:00Z
---

# g2_divergence/z/L313_critical_line_residue_routing/evidence/verify

[[g2_divergence/z/L313_critical_line_residue_routing/evidence/_index|..]]

[[g2_divergence/z/L313_critical_line_residue_routing/evidence/verify/main.py|main.py]]:
all-exact-integer legs on disjoint routes: e(m*) recomputed for the
five N-rows by an independent oracle (bit-length seed plus exact
bracket confirm), the 27 rotation constants of the (17, 27) floor
word recomputed by affine map composition rather than the
closed-form sum (no residue 0 mod 5077565, min distance re-derived),
and the rung profile rebuilt as the Christoffel word of slope 53/84
with the defect-3 min-phase pin re-derived. A firing-phase analysis
confirms the b0 = 60 kill fires exactly at the min-defect phase, and
the straddle certificates are re-derived from scratch inequalities.

***

**Provenance.** `main.py` was written by the fresh-context verifier of
the z/c2 stragglers band during L313's adversarial verification round
and committed here verbatim from its staged copy (no edits; no flags
parsed -- `--quick` is accepted and ignored).

**What it adds.** Different-method redundancy on the exact pins the
claim rides: the rotation constants come from affine-map COMPOSITION
rather than the closed-form sum, the rung profile from an independent
Christoffel word engine, and e(m*) from a fresh e-oracle. The
firing-phase analysis closes the strictest per-alignment reading of
the chained defect floor: the b0 = 60 kill fires at exactly the
min-defect phase, so the replay argument is sound even under that
reading.

**Runtime.** ~0.5 s; no quick/full split.
