---
name: theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence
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
updated: 2026-10-31T21:28:12Z
---

# theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence

[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/_index|..]]

[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/main.py|main.py]]: ...

[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/verify/_index|verify/]]: Independent verification records for L55: refutation_review/
holds the fresh-context refutation-charge whole-claim review as of
2026-09-18 -- the reviewer's report (verdict refutation-failed)
with its attack leg and seven planted controls, and the grade (PASS; the
tier-1 acceptance) with the grader's spot-check -- the record the card's
tier 1 cites; beside it, the earlier second-route leg main.py, retained
without a report or grade and conferring no tier.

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

Item 5 of the `main.py` docstring names the unit-reduction check the
program runs; that item is where `main.py` differs from its text reviewed
on 2026-09-18, a docstring-only change with no mathematical check altered.
