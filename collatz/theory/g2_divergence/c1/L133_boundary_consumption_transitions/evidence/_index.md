---
name: theory/g2_divergence/c1/L133_boundary_consumption_transitions/evidence
desc: |
  Machine evidence for L133: exhaustive verification of the affine
  pullback identities; per-node reconstruction of the exact child
  multiset from sigma_1 alone plus zero cross-range sigma_1
  collisions (the determination theorem, exercised); and the full
  coarsening census -- 36/36 design-state failure, exactly 10
  straggler states of 1251, identical at lattice depths b <= 5 with
  the recorded signature nuance and witness pairs, zero
  class-coordinate diffs. Exact integers, exhaustive enumeration.
tags: []
sources: []
created: 2026-07-23T20:52:12Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/c1/L133_boundary_consumption_transitions/evidence

[[theory/g2_divergence/c1/L133_boundary_consumption_transitions/_index|..]]

[[theory/g2_divergence/c1/L133_boundary_consumption_transitions/evidence/main.py|main.py]]: ...

[[theory/g2_divergence/c1/L133_boundary_consumption_transitions/evidence/verify/_index|verify/]]: Second-route check for L133, preserved from the fresh-context
adversarial verification round: a forward-built census (odd v
mapped to its successor u = (3v+1)/2^m rather than enumerated
backward), the kappa identity on every node, T1/T5/T6 recounts
with independent key code including the old sterile convention,
and a joint sigma_1 collision check. Exit 0 = all checks green.

***

`main.py` re-verifies the pullback identities exhaustively, exercises
the determination theorem by reconstructing every node's exact child
multiset from sigma_1 alone (plus zero sigma_1 collisions keyed
jointly across ranges), and re-runs the coarsening census fresh:
21 checks, exit 0 = green. `--quick` runs two small ranges
(x = 10^4 + 1, 10^4 + 1235; ~5,800 nodes, structural checks) in
~0.1 s; the full run covers the census domain (x = 10^6,
10^6 + 1234, 2 10^6 + 1; 1,167,024 nodes) and reproduces the exact
recorded counts -- 36/36, 10 of 1251, depth persistence b <= 5 with
the (5, 7, 0) nuance, witness pairs, zero class diffs -- in ~10 s.
