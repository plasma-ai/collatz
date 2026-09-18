---
name: theory/g2_divergence/c1/L12_preimage_characterization/evidence
desc: |
  Machine evidence for L12: exhaustive preimage-set equality against
  the closed form, branching-at-4-mod-6 classification, the mod-18
  odd-preimage transition table, and the mirrored 3n-1 cousin blocks
  (m <= 10^4 quick, 10^6 full; exact integers).
tags: []
sources: []
created: 2026-07-23T20:06:40Z
updated: 2026-09-18T11:30:00Z
---

# theory/g2_divergence/c1/L12_preimage_characterization/evidence

[[theory/g2_divergence/c1/L12_preimage_characterization/_index|..]]

[[theory/g2_divergence/c1/L12_preimage_characterization/evidence/main.py|main.py]]: ...

[[theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/_index|verify/]]: Independent verification records for L12: refutation_review_01e88d5a0/
holds the fresh-context refutation-charge whole-claim review at subject
revision 01e88d5a0 -- the reviewer's report (verdict refutation-failed on
the whole statement) with its two runnable legs and six planted controls,
and the grade (PASS; the tier-1 acceptance in force from its filing) with
the grader's check -- the record the card's tier 1 cites.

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
