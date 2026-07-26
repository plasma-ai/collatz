---
name: g2_divergence/kl/L99_sw_full_package/evidence/verify
desc: |
  Second-route check for L99, preserved from the fresh-context
  adversarial verification round: a full-floor sweep of statement
  (ii) at EVERY integer x in [s~, 10^6] for both roots (the primary
  evidence checks one endpoint per root), a fresh implementation of
  the untested S_W(5)/S_W(7) variants of statement (iii) (partition,
  parity, order iso, BX1/BX3 forward-scan iffs, BX2 transport
  k <= 4), deep-level BX2 at k = 9, and a gauge probe at eps = 5.
  Exit 0 = all attacks survived.
tags: []
sources: []
created: 2026-07-24T02:05:00Z
updated: 2026-07-24T02:05:00Z
---

# g2_divergence/kl/L99_sw_full_package/evidence/verify

[[g2_divergence/kl/L99_sw_full_package/evidence/_index|..]]

[[g2_divergence/kl/L99_sw_full_package/evidence/verify/main.py|main.py]]:
Attack A sweeps the statement-(ii) floor at every integer
x in [s~, 10^6] for both roots — the primary checks one endpoint
per root. Attack B implements the untested S_W(5)/S_W(7) variants
fresh (partition, parity, order iso, conjugacy, BX1/BX3 by forward
scan, BX2 transport k <= 4) and pushes BX2 to k = 9 on S_W itself;
attack C is the gauge probe — canonical labels 5*lambda pass
BX(5, 3) while the proof's literal 2*lambda labels must fail BX2 at
k = 2.

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the KL-interlock band during L99's adversarial verification round,
delivered as a complete self-contained script and committed here
verbatim. It is fully independent of the primary
[[g2_divergence/kl/L99_sw_full_package/evidence/_index|evidence]]
harness: the S_W index calculus (F/G tracks, E/O formulas) is
re-implemented from the claim statement alone, and preimage structure
is checked by forward scan rather than by the closed-form formulas
the primary harness certifies.

**What it closes.** The primary harness's floor checks are
endpoint-only (one x per root) and very slack, and statement (iii)'s
for-all-m quantifier is exercised only at m = 3. This route closes
both: attack A sweeps the statement-(ii) floor at every integer
x in [s~, 10^6] for both roots 20 and 4; attack B verifies the
untested variants S_W(5) and S_W(7) end to end and pushes BX2
transport to k = 9 on 30k points (the primary stops at k = 5);
attack C confirms the gauge congruence must hold mod 3^K, not merely
mod 3 (labels 2*lambda with 2 = 5 mod 3 fail BX2's odd leg at k = 2
while the canonical labels 5*lambda pass) — the congruence-precision
finding folded into _proof.md's Lemma-G paragraph during the round.

**Running it.** `python3 main.py` (~2.5 s; `--quick` is accepted and
identical — the full run is already quick-gate fast; exit 0 = green).
