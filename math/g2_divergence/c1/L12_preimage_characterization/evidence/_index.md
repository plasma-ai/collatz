---
name: g2_divergence/c1/L12_preimage_characterization/evidence
desc: |
  Machine evidence for L12: exhaustive preimage-set equality against
  the closed form, branching-at-4-mod-6 classification, the mod-18
  odd-preimage transition table, and the mirrored 3n-1 cousin blocks
  (m <= 10^4 quick, 10^6 full; exact integers).
tags: []
sources: []
created: 2026-07-23T20:06:40Z
updated: 2026-07-23T20:37:26Z
---

# g2_divergence/c1/L12_preimage_characterization/evidence

[[g2_divergence/c1/L12_preimage_characterization/_index|..]]

[[g2_divergence/c1/L12_preimage_characterization/evidence/main.py|main.py]]:
Exhaustive exact-integer preimage-set, branching, and mod-18 transition
checks for the charter map and its 3n-1 cousin, to m <= 10^6.

***

`main.py` (exact integer arithmetic, deterministic, exit 0 = green;
`--quick` ~0.1 s at m <= 10^4, full ~2 s at m <= 10^6) rebuilds the
preimage relation of the charter map C by forward scan and checks, for
every m up to the bound: preimage-set equality with the closed form
{2m} + (m-1)/3 iff m == 4 (mod 6); the odd preimage's oddness,
positivity, and distinctness from 2m; the branching classification
(exactly two preimages iff m == 4 (mod 6); odd nodes and 3-multiples
never branch); and the mod-18 residue transition table 4 -> 1, 10 -> 3,
16 -> 5. The same four checks run as cousin blocks for the 3n-1 map
with the mirrored closed form ((m+1)/3 iff m == 2 (mod 6), branching at
2 mod 6, table 2 -> 1, 8 -> 3, 14 -> 5) -- the sign-blindness the claim
records.
