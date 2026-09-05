---
name: theory/g2_divergence/zeta/L270_ef_reduction_window_landing/evidence/verify
desc: |
  Second-route check for L270 from the fresh-context adversarial
  round: a deep-corner sweep in the A > L regime with ACTIVATED
  near-critical cells -- 14 (d, L, A) triples with genuine far
  words, 13 slots with real far landings -- on which the full
  statement (reduction, trichotomy, far-cell confinement,
  atom-equals-cycle-element identity, near cutoff, partition with
  F > 0, set-level disjointness) holds non-vacuously.
  Exit 0 = all attacks survived.
tags: []
sources: []
created: 2026-07-24T04:50:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/zeta/L270_ef_reduction_window_landing/evidence/verify

[[theory/g2_divergence/zeta/L270_ef_reduction_window_landing/evidence/_index|..]]

[[theory/g2_divergence/zeta/L270_ef_reduction_window_landing/evidence/verify/main.py|main.py]]: ...

***

**Provenance.** `main.py` was written by the fresh-context verifier of the
zeta/gf tail band during this claim's adversarial verification
round, delivered as a complete self-contained script and committed
here verbatim (the verifier-worktree path shim dropped where
present, the only edit; no flags parsed -- `--quick` is accepted
and ignored).

**What it adds.** at every (A, L) the primary sweeps reach, the
far-classification branch is dead code (a near/far boundary mutant
stays green); this
leg activates that branch -- the only in-tree exercise of the far
regime -- and checks the F > 0 partition against an independent
orbit-closure search.

**Runtime.** ~1 s.
