---
name: g2_divergence/div/L271_taut_crash_absorption/evidence/verify
desc: |
  Second-route check for L271 from the fresh-context adversarial
  round, five legs: crash tables by brute enumeration (no inversion
  formula) to 2^22 both signs; a c = -1 descent census to 2^20 with
  failures exactly {5, 17}; both sweep-peak fingerprints recomputed
  independently; a fresh V = 2^20 descent certificate, absorption
  on 178 constructed large-n cases, and the never-tested prime
  V = 977; and the Corollary B cycle identity cross-checked against
  L172. Exit 0 = all attacks survived.
tags: []
sources: []
created: 2026-07-24T04:50:00Z
updated: 2026-07-24T04:40:22Z
---

# g2_divergence/div/L271_taut_crash_absorption/evidence/verify

[[g2_divergence/div/L271_taut_crash_absorption/evidence/_index|..]]

[[g2_divergence/div/L271_taut_crash_absorption/evidence/verify/main.py|main.py]]: Five
legs on routes disjoint from the primary: crash tables rebuilt by
brute enumeration of every odd n <= 2^22 with no inversion formula
(one congruence class per (c, D) bin, crash images exactly the
kappa + 6m ladder); a c = -1 descent census to 2^20 whose only
failures must be the cycle minima {5, 17}; both sweep-peak
fingerprints recomputed with its own orbit code; a fresh V = 2^20
descent certificate with absorption on large constructed n and the
never-tested prime V = 977; and the Corollary B cycle identity on
the 17-cycle in exact Fractions.

***

**Provenance.** `main.py` was written by the fresh-context verifier of the
zeta/gf tail band during this claim's adversarial verification
round, delivered as a complete self-contained script and committed
here verbatim (the verifier-worktree path shim dropped where
present, the only edit; no flags parsed -- `--quick` is accepted
and ignored).

**What it adds.** an enumeration route fully independent of the 2-adic inversion
formula, independent recomputation of both certified sweep
fingerprints, and probes (large constructed n, the prime V = 977)
in regions no filed leg tests.

**Runtime.** ~2 s.
