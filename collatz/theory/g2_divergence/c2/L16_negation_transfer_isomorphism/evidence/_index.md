---
name: theory/g2_divergence/c2/L16_negation_transfer_isomorphism/evidence
desc: |
  Machine evidence for L16: exhaustive negation-isomorphism checks
  (k <= 7, plus mixed moduli against integer children), entrywise
  word-count transport, certificate transport with bit-identical
  rate at k = 2 and 3, the three T_{-1} cycles and disjointness, and
  the basin census to 10^6. Exact arithmetic; ~0.3 s quick, ~1.2 s
  full.
tags: []
sources: []
created: 2026-07-23T20:17:21Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/c2/L16_negation_transfer_isomorphism/evidence

[[theory/g2_divergence/c2/L16_negation_transfer_isomorphism/_index|..]]

[[theory/g2_divergence/c2/L16_negation_transfer_isomorphism/evidence/main.py|main.py]]: ...

***

`main.py` (exact integer arithmetic, deterministic, exit 0 = green;
`--quick` ~0.3 s, full ~1.2 s) checks, in order: Theorem A
exhaustively for k <= 7; the mixed-moduli isomorphism at (j, k) in
{(1,1), (2,1), (3,2), (2,3), (4,2)} including agreement with actual
integer children and forced odd parity; the entrywise word-count
transport identity V_-[a][b] = V_+[-a][-b] over all compositions
e <= 6, o <= 4 at k <= 3; certificate transport at the witness
compositions (bit-identical certified r both signs, the -1 weights
exactly the N-relabeling of the +1 weights, and the full game-value
transport identity); the three T_{-1} cycles and their pairwise
disjointness; and the basin census (every n <= 10^6 resolves into
exactly one of the three basins, each carrying >= 25% of the range).
