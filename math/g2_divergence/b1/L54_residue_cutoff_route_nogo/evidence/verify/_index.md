---
name: g2_divergence/b1/L54_residue_cutoff_route_nogo/evidence/verify
desc: |
  Second-route check for L54, preserved from the fresh-context
  adversarial verification round: every exact anchor recomputed by
  fresh code — the 27-witness, the Memb/Within anchors at (5, 3000)
  by independent sweeps, the 3n-1 calibration counts at 10^6
  reproduced exactly by an independent 500k-orbit classification,
  and the S1 degeneracy channel reimplemented from _proof.md's prose
  alone (the fatal channel reproduces from the text). Exit 0 = all
  attacks survived.
tags: []
sources: []
created: 2026-07-24T02:19:14Z
updated: 2026-07-24T02:19:14Z
---

# g2_divergence/b1/L54_residue_cutoff_route_nogo/evidence/verify

[[g2_divergence/b1/L54_residue_cutoff_route_nogo/evidence/_index|..]]

[[g2_divergence/b1/L54_residue_cutoff_route_nogo/evidence/verify/main.py|main.py]]:
Recomputes every exact anchor of the statement by fresh code
sharing nothing with the primary: the 27-witness (max odd value
exactly 3077), the Memb = 1411 / Within = 515 anchors at (5, 3000)
by independent forward-orbit and backward-BFS sweeps, and the 3n-1
calibration counts at 10^6 re-earned exactly by its own
500000-odd-orbit classification. The S1 degeneracy channel is
reimplemented from _proof.md's prose alone, and the fatal
trivial-bound channel reproduces from the text at h in {1, 2, 3},
roots 5 and 7.

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the b1 ladder-tail band during L54's adversarial verification
round, delivered as a complete self-contained script and committed
here verbatim. Every anchor is recomputed by code written fresh from
the claim text — in particular the S1 degeneracy leg is a
reimplementation from _proof.md's prose, not a port of the primary
harness's model.

**What it closes.** The primary evidence validates its own model of
the S1 channel; this route demonstrates the model is forced by the
prose itself (a prose-only reimplementation degenerates identically,
N_up/x up to ~1.6e11 across h in {1,2,3}, both signs), and re-earns
the exact calibration counts by a structurally different
classification pass.

**Runtime.** ~1 s; no quick/full split (the `--quick` flag is
accepted and ignored).
