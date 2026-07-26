---
name: g2_divergence/realization/L87_full_window_subtree/evidence/verify
desc: |
  Second-route check for L87 from the fresh-context adversarial
  round: an independent bottom-up membership predicate agreeing
  with the primary's top-down BFS, the final bracket inequality
  checked in pure integers at every count-jump point to 2e6 (the
  primary never empirically tests it), and quantifier-closure legs
  (h = 3 full window mod 27, 3x marginal closure, level-2 pairing
  distinctness). Exit 0 = all attacks survived.
tags: []
sources: []
created: 2026-07-24T02:19:14Z
updated: 2026-07-24T02:19:14Z
---

# g2_divergence/realization/L87_full_window_subtree/evidence/verify

[[g2_divergence/realization/L87_full_window_subtree/evidence/_index|..]]

[[g2_divergence/realization/L87_full_window_subtree/evidence/verify/main.py|main.py]]:
Three legs independent of the filed methods: membership decided
bottom-up by the odd-parent-chain walk and compared exactly against
the filed top-down BFS (h = 1 to 2e6, h = 2 to 1e5); the final
two-sided count bracket — never empirically exercised by the
primary — checked in pure integers at every count-jump and pre-jump
point to 2e6; and the untested quantifiers (h = 3 stationary
structure mod 27 to 1e5, group marginal closure, level-2 pairing
distinctness for all odd units u <= 1000).

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the realization band during L87's adversarial verification round,
delivered as a complete self-contained script and committed here
verbatim. Membership is decided bottom-up (odd-parent-chain walk,
memoized) where the primary harness builds top-down.

**What it closes.** The claim's headline bracket — the two-sided
count inequality — was never empirically exercised by the primary
evidence (which certifies its ingredients separately); this route
checks it in pure integers at every count-jump and pre-jump point to
2e6, and closes the untested quantifiers (h = 3 windows, type
counts, marginal closure, recursion-equals-enumeration, level-2
pairing distinctness).

**Runtime.** ~1 s; no quick/full split (the `--quick` flag is
accepted and ignored).
