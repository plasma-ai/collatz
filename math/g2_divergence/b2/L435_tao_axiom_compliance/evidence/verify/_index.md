---
name: g2_divergence/b2/L435_tao_axiom_compliance/evidence/verify
desc: |
  Second-route check for L435, preserved from the fresh-context
  adversarial verification round: an all-N joint-box extremal sweep
  (exact deviation extremes over every N <= 20000 at three (k, m)
  pairs for genuine T, T_minus, and S_W), ghost certificates
  recomputed via exact rationals, and the Ax4^M algebra probed
  directly on the mixed (1, 7) menu. Exit 0 = attack fails to
  kill.
tags: []
sources: []
created: 2026-07-24T01:05:00Z
updated: 2026-07-24T01:05:00Z
---

# g2_divergence/b2/L435_tao_axiom_compliance/evidence/verify

[[g2_divergence/b2/L435_tao_axiom_compliance/evidence/_index|..]]

[[g2_divergence/b2/L435_tao_axiom_compliance/evidence/verify/main.py|main.py]]:
Three independent legs: an all-N extremal sweep computing the exact
deviation extremes over every N <= 20000 at (k, m) in {(4, 1),
(6, 2), (8, 3)} for genuine T, T_minus, and S_W by the
occurrence-walk method (the primary samples fixed N); the ghost
certificates recomputed with the exact ceil recursion,
integer-certified log brackets to N = 10^6, and the v3 identity;
and an own inhomogeneous fold confirming Ax4^M stabilization stays
theta_0-free and last-m-blocks-determined on the mixed j = 2 menu
(1, 7).

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the b2/tao band during L435's adversarial verification round and
is committed here verbatim. It is fully independent of the primary
[[g2_divergence/b2/L435_tao_axiom_compliance/evidence/_index|evidence]]
harness, and generalizes the pool's all-N sweep machinery to
Tao-grade joint boxes.

**What it closes.** The primary evidence samples (k, m) at fixed N;
this leg computes the EXACT deviation extremes over every
N <= 20000 at (k, m) in {(4, 1), (6, 2), (8, 3)} by the
occurrence-walk method, including pre-first-occurrence and
empty-box candidates: worst deviations 0.9999 for T / T_minus and
1.9993 for S_W -- just under the sharp one-class and two-population
ceilings, so the stated constants 3 and 7 hold at every single N
with the declared headroom. The ghost leg recomputes the v3
identity through i = 59 and count floors/ceilings to 10^6 with
certified log brackets; the Ax4^M leg confirms stabilization stays
theta_0-free and suffix-determined on the mixed (1, 7) menu over
400 orbits.

**Running it.** `python3 main.py` (~0.5 s; the `--quick` flag is
accepted and ignored; exit 0 = green).
