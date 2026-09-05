---
name: theory/g2_divergence/c2/L164_level4_barrier_bracket/evidence
desc: |
  Machine evidence for L164: fresh re-verification of the four
  pinned bracket certificates (window floors and steered ceilings,
  both signs) -- availability scans, exact big-integer window-flow
  recomputation, left Perron and cap checks, decimal bounds with
  grid tightness, mirror relation -- plus the exact strict-rise and
  bracket-order comparisons. ~0.15 s quick, ~0.2 s full.
tags: []
sources: []
created: 2026-07-23T22:05:04Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/c2/L164_level4_barrier_bracket/evidence

[[theory/g2_divergence/c2/L164_level4_barrier_bracket/_index|..]]

[[theory/g2_divergence/c2/L164_level4_barrier_bracket/evidence/main.py|main.py]]: ...

[[theory/g2_divergence/c2/L164_level4_barrier_bracket/evidence/verify/_index|verify/]]: Second-route check for L164 from the fresh-context adversarial
round: a full independent re-implementation from the _proof.md's
semantics (not the evidence code) -- own flow DP, Perron/
acyclicity/cap checks, mirror and exact-bigint one-shots -- plus
three tightness pins the primary never checks: the floor r exactly
min T_a/c_a (zero slack), the raw Perron ratio exactly the pinned
lam_raw, and the cap root_size the smallest passing integer.
26 checks, exit 0 = all attacks survived.

***

`main.py` re-verifies the four pinned certificates in `assets/`
from scratch; `--quick` covers the eps = -1 pair plus the one-shot
comparisons, the full run adds eps = +1 and the mirror relation.
Exit 0 = green.
