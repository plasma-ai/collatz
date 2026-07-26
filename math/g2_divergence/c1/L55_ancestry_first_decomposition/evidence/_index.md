---
name: g2_divergence/c1/L55_ancestry_first_decomposition/evidence
desc: |
  Machine evidence for L55: the branching criterion, odd-part
  determination, the exact ray-sum identity at multiple x, the exit
  lemma with unit closure, and the unit reduction -- each run on
  BOTH the charter map and the 3n-1 cousin, where membership is
  genuinely mixed (the 5- and 17-cycle basins are exhibited). Exact
  integer arithmetic; membership by orbit iteration with cycle
  detection, never silent classification.
tags: []
sources: []
created: 2026-07-23T20:13:00Z
updated: 2026-07-24T01:27:34Z
---

# g2_divergence/c1/L55_ancestry_first_decomposition/evidence

[[g2_divergence/c1/L55_ancestry_first_decomposition/_index|..]]

[[g2_divergence/c1/L55_ancestry_first_decomposition/evidence/main.py|main.py]]:
Exact-integer verification, on both maps, of the odd-preimage criterion,
odd-part determination of membership, the ray-sum counting identity, the exit
lemma, and unit reduction, with the cousin legs on genuinely mixed membership.

[[g2_divergence/c1/L55_ancestry_first_decomposition/evidence/verify/_index|verify/]]:
Second-route check for L55, preserved from the fresh-context adversarial
verification round: clause (c) verified at every x in [1, 5000] and at the ray
boundaries x = 2^k m -+ 1, never-returns checked via cycle scans and unit
closure to 10^6, (a)+(e) pushed to 500000 on the cousin, and criterion (b)
rebuilt by forward inversion. Exit 0 = all checks green.

***

`main.py` (exact integer arithmetic, deterministic, exit 0 = green;
`--quick` ~0.15 s at range 4000, full ~3.5 s at range 200000) checks, in
order and on both maps: the odd-preimage criterion (== 4 mod 6 on the
charter map, == 2 mod 6 on the 3n-1 cousin) by construction and
exclusion; odd-part determination of membership over the whole range;
the exact ray-sum identity at five values of x, floor-logs computed via
bit lengths; the exit lemma (down the 2-power in class 0 mod 3, landing
in the unit class, units to orbit end) plus pointwise unit closure; and
the unit reduction. The cousin legs run on genuinely mixed membership:
the 5- and 17-cycles are verified as cycles avoiding 1 and the
non-member count in range is checked positive.
