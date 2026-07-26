---
name: g2_divergence/c2/L164_level4_barrier_bracket/evidence/verify
desc: |
  Second-route check for L164 from the fresh-context adversarial
  round: a full independent re-implementation from the _proof.md's
  semantics (not the evidence code) -- own flow DP, Perron/
  acyclicity/cap checks, mirror and exact-bigint one-shots -- plus
  three tightness pins the primary never checks: the floor r exactly
  min T_a/c_a (zero slack), the raw Perron ratio exactly the pinned
  lam_raw, and the cap root_size the smallest passing integer.
  26 checks, exit 0 = all attacks survived.
tags: []
sources: []
created: 2026-07-24T05:20:00Z
updated: 2026-07-24T05:20:00Z
---

# g2_divergence/c2/L164_level4_barrier_bracket/evidence/verify

[[g2_divergence/c2/L164_level4_barrier_bracket/evidence/_index|..]]

[[g2_divergence/c2/L164_level4_barrier_bracket/evidence/verify/main.py|main.py]]:
re-verifies all four pinned certificates fresh from the _proof.md's
stated semantics (not the evidence code): its own window-flow DP for
the floor certificates both signs, its own entrywise Perron check
with sigma well-formedness and DFS acyclicity for the ceilings, the
mirror relation, and the two bracket one-shots as raw bigint
comparisons. Adds three tightness pins the primary skips: the floor r
exactly min T_a/c_a, the raw Perron ratio exactly the pinned lam_raw,
and the cap root_size the smallest passing integer. Exit 0 iff no
attack lands.

***

**Provenance.** `main.py` was written by the fresh-context verifier of
the z/c2 stragglers band during L164's adversarial verification round
and committed here from its staged copy with one committer edit,
declared: the pinned-asset directory path is re-anchored to the
script's own location (`parents[1]/assets`) in place of the
verifier-worktree absolute path. No other edits; no flags parsed --
`--quick` is accepted and ignored.

**What it adds.** The primary evidence recomputes everything from the
four pinned assets; this route re-implements the same certificates
from the _proof.md's stated semantics instead of the evidence code, and
adds three tightness pins the primary never checks: the floor r
carries zero slack (exactly min T_a/c_a, an honest pin), the
recomputed raw Perron ratio equals the pinned lam_raw exactly, and
the ceiling cap's root_size is the smallest passing integer
(sub-integer margin -- drift convicts, as the asset-mutation probes
of the verification round confirmed).

**Runtime.** ~0.2 s on the filed assets; no quick/full split.
