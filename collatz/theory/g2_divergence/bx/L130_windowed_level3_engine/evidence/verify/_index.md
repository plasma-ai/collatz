---
name: theory/g2_divergence/bx/L130_windowed_level3_engine/evidence/verify
desc: |
  Second-route check for L130 from the fresh-context adversarial
  round: an own-code value-iteration/bisection bracket on the
  min-lift transfer operator implemented from the _proof.md text
  (threshold and gamma* inside the claimed bracket, both gauges),
  an exact adversarial DP computing the minimum frontier count over
  ALL per-node lift policies (meets the theorem's demand at all 18
  root classes, both gauges), and boundary probes. Exit 0 = all
  attacks survived.
tags: []
sources: []
created: 2026-07-24T02:19:14Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/bx/L130_windowed_level3_engine/evidence/verify

[[theory/g2_divergence/bx/L130_windowed_level3_engine/evidence/_index|..]]

[[theory/g2_divergence/bx/L130_windowed_level3_engine/evidence/verify/main.py|main.py]]: ...

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the bx-engines band during L130's adversarial verification round,
delivered as a complete self-contained script and committed here
verbatim; it imports nothing from the primary evidence and
implements the transfer operator from _proof.md's prose.

**What it closes.** The prior record certified the frontier demand
against four fixed lift policies; the adversarial DP here minimizes
over ALL per-node lift policies, so the demand (u_min/u_max) q^h_x
is met by the true minimum, not a policy sample — including a deep
probe at h_x = 20000 (a 43-digit count). The independent
value-iteration bracket localizes the format threshold by a
different algorithm than the primary's certificates, and the
boundary probes reproduce the detached-audit correction of record
(U_INT feasible at 100478/10^5, first infeasible at 100479/10^5;
3^64 < 2^102 makes grid constant 26 unsound).

**Runtime.** ~22 s (the adversarial DP dominates); no quick/full
split (the `--quick` flag is accepted and ignored).
