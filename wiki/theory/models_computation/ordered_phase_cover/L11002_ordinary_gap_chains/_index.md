---
name: theory/models_computation/ordered_phase_cover/L11002_ordinary_gap_chains
desc: Original-rank translation pieces impose exact even-gap chains and a necessary height bound, without bounding the number of pieces.
tags: []
sources: []
id: L11002
statement: |
  For a primitive positive ordinary odd 3x+1 cycle of r>=2 phases,
  partition increasing original ranks into B maximal intervals on which
  the native exponent is constant and the successor permutation is a
  translation. Then 2<=B<=r. The r-1 adjacent gaps form exactly B-1
  chains under within-piece transport g_next=3g/2^a. If a chain has ell
  edges with prefix exponent sums S_i and total S, its gaps are
  2^{1+S-S_i}3^i u (0<=i<=ell) for one positive integer u.
  Writing W=M-h, one has
  r-1<=(B-1)(floor(log_3(W/2))+1) and
  W>=2(B-1)3^{(r-B)/(B-1)}.
  Also the number of distinct length-n cyclic exponent factors is at most
  1+n(B-1). These are necessary conditions, not cycle exclusions.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T23:00:00Z
updated: 2026-10-28T23:17:48Z
---

# theory/models_computation/ordered_phase_cover/L11002_ordinary_gap_chains

[[theory/models_computation/ordered_phase_cover/_index|..]]

[[theory/models_computation/ordered_phase_cover/L11002_ordinary_gap_chains/_proof|_proof]]: Proof with exact scope, original-unit arithmetic, and control checks.

***

For a primitive positive ordinary odd 3x+1 cycle of r>=2 phases,
partition increasing original ranks into B maximal intervals on which
the native exponent is constant and the successor permutation is a
translation. Then 2<=B<=r. The r-1 adjacent gaps form exactly B-1
chains under within-piece transport g_next=3g/2^a. If a chain has ell
edges with prefix exponent sums S_i and total S, its gaps are
2^{1+S-S_i}3^i u (0<=i<=ell) for one positive integer u.
Writing W=M-h, one has
r-1<=(B-1)(floor(log_3(W/2))+1) and
W>=2(B-1)3^{(r-B)/(B-1)}.
Also the number of distinct length-n cyclic exponent factors is at most
1+n(B-1). These are necessary conditions, not cycle exclusions.

**Standing:** proved, tier 0 (author-recorded). No independent examination
or kernel construction is claimed. Any published-source qualification in the
proof remains part of this warrant.

**Significance:** Original-rank translation pieces impose exact even-gap chains and a necessary height bound, without bounding the number of pieces.

The [proof](_proof.md) states the hypotheses and limitations. Reproduce the
finite checks from the repository root with
`uv run --no-sync python wiki/research/models_computation/ordered_phase_cover/evidence/main.py`.
The [[research/models_computation/ordered_phase_cover/evidence/_index|shared evidence]] specifies its full and quick scopes.

## Roadmap

The stated result is closed at author level. The
[[research/models_computation/ordered_phase_cover/sketch|complete cycle-exclusion sketch]] distinguishes this result from
its missing all-source arithmetic consumer.
