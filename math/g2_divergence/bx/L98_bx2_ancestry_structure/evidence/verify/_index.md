---
name: g2_divergence/bx/L98_bx2_ancestry_structure/evidence/verify
desc: |
  Second-route check for L98, preserved from the fresh-context
  adversarial verification round: the zero-branch count bound on a
  perturbed size gauge (s(n) = n + (n mod 7), C1 = 16) exercised
  near tightness, T_minus ray exactness recomputed by forward
  classification against the three attractor cycles, and a reality
  probe of the unit-label periodic fence at u = 1 in T_minus.
  Exit 0 = all checks green.
tags: []
sources: []
created: 2026-07-24T01:45:00Z
updated: 2026-07-24T01:45:00Z
---

# g2_divergence/bx/L98_bx2_ancestry_structure/evidence/verify

[[g2_divergence/bx/L98_bx2_ancestry_structure/evidence/_index|..]]

[[g2_divergence/bx/L98_bx2_ancestry_structure/evidence/verify/main.py|main.py]]:
three original attacks rather than a re-run: the zero-branch count
bound exercised near its tight end on a perturbed size gauge
(genuine T with s(n) = n + (n mod 7), C1 = 16, Ax2 re-verified
first) where the filed evidence only tests s = id, C1 = 1; T_minus
ray exactness recomputed by forward classification against the three
attractor cycles, a route the filed evidence never takes; and a
reality probe confirming the zero-branch equality is false at the
unit-label periodic point u = 1.

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the BX band during L98's adversarial verification round and is
committed verbatim (the script accepts and ignores `--quick`; the
run is identical). It is fully independent of the primary
[[g2_divergence/bx/L98_bx2_ancestry_structure/evidence/_index|evidence]]
harness.

**What it closes.** A1 tests the zero-branch count bound on a
perturbed size gauge -- genuine T with s(n) = n + (n mod 7),
C1 = 16, Ax2 re-verified honestly first -- where the filed evidence
only tests s = id, C1 = 1: the exact ray count must obey
2^(c-1) (s(u) - 2 C1) <= x at every sampled x, so a denominator
transcription error (s~ = s + 2C1 vs s^ = s - 2C1) or a mishandled
Lemma-S chain dies near the tight end x = s(u) (the bound is
exercised at over a thousand tight cells). A2 recomputes T_minus
ancestor sets of zero-label roots by forward classification against
the three attractor cycles -- the filed evidence proves eps = -1
ray exactness only via the preimage laws, never by the independent
forward method. A3 probes the unit-label periodic fence at the live
example u = 1 in T_minus: the zero-branch ray equality is confirmed
FALSE there (so the label hypothesis is load-bearing) and the
thickness of Anc(1) is reported.

**Running it.** `python3 main.py` (~0.5 s; `--quick` is identical;
exit 0 = green).
