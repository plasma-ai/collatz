---
name: theory/g1_tower/L13494_pd_depth_lnln_rate/evidence
desc: |
  Exact and certified checks for the proof of the rate: the exit
  structure of present-dominated anchors on actual orbits, the
  inequalities of the selection of scales, those of the fallback with
  the 2002 count, and three controls.
tags: []
sources: []
created: 2026-11-29T09:50:00Z
updated: 2026-11-29T13:20:03Z
---

# theory/g1_tower/L13494_pd_depth_lnln_rate/evidence

[[theory/g1_tower/L13494_pd_depth_lnln_rate/_index|..]]

[[theory/g1_tower/L13494_pd_depth_lnln_rate/evidence/main.py|main.py]]: ...

[[theory/g1_tower/L13494_pd_depth_lnln_rate/evidence/verify/_index|verify/]]: Independent verification records for L13494: refutation_review/ holds
the fresh-context refutation-charge whole-claim review of the claim as
frozen on 2026-11-29 (verdict refutation-failed; grade pass, tier 1
asserted as a theorem conditional on L13493 and through it on a
published theorem), the record L13494's tier 1 cites.

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13494_pd_depth_lnln_rate/evidence/main.py

The full run takes a few seconds; `--quick` shortens its ranges. Exit
status 0 means every check passed.

Integer arithmetic is exact. Real comparisons use ball arithmetic and
count only when they are certain for every real number in the balls.

**What is checked.**

1. On actual orbits, each followed to 1: a present-dominated time inside
   a run makes its anchor present-dominated; and at every
   present-dominated anchor before the first 1 whose exit is not
   present-dominated, the first time the score reaches its future
   maximum is the next present-dominated anchor, the exit rule
   `2G < 3d` holds there, the height step holds exactly, and the height
   ratio is below 16.
2. The inequalities of the selection of scales in
   [the proof](../_proof.md), for 1 to 2000 hops: the two bounds on a
   hop, the scale ratio, the third window condition, and the count of
   scales against `e^(1000 k)`; and those of the remark on the constant.
3. The inequalities of the fallback: the count of the 2002 theorem at
   the parameters used, the bound `exp(4 (k + 30)^2)`, and the count of
   scales against it.
4. Three controls: the affine map by residues modulo 9 whose divergent
   orbit violates the bound, and the two coordinate changes for the
   `5x+1` and `3x-1` maps with the inequalities that fail for them.

**What is not checked.** The orbits read reach 1 and do not satisfy H1,
so the first group tests the mechanism of the exit rule, not H1 and not
[the claim](../_index.md). The selection of scales is an argument about
all large numbers of hops on one hypothetical divergent orbit, which no
computation can exhibit. Under either hypothesis to be refuted, every
number of hops the argument uses exceeds `e^(10^7)`, so the second and
third groups check the algebra of the inequalities at small numbers of
hops, not at the numbers the argument uses. The run does not rerun the
evidence of L13493 or any published theorem, and it does not replace
the proof.
