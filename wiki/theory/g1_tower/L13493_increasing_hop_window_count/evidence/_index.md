---
name: theory/g1_tower/L13493_increasing_hop_window_count/evidence
desc: |
  Exact and certified checks of the steps in the proof of the window
  count: the numeric inequalities of the count, the identities and
  bounds on windows built from parity words, the determinant of chains
  of windows whose hops increase, and the bounds on windows of the
  trivial cycle, with two controls.
tags: []
sources: []
created: 2026-11-29T09:50:00Z
updated: 2026-11-29T11:46:12Z
---

# theory/g1_tower/L13493_increasing_hop_window_count/evidence

[[theory/g1_tower/L13493_increasing_hop_window_count/_index|..]]

[[theory/g1_tower/L13493_increasing_hop_window_count/evidence/main.py|main.py]]: ...

[[theory/g1_tower/L13493_increasing_hop_window_count/evidence/verify/_index|verify/]]: Independent verification records for L13493: refutation_review/ holds
the fresh-context refutation-charge whole-claim review of the claim as
frozen on 2026-11-29 (verdict refutation-failed; grade pass, tier 1
asserted as a theorem conditional on a published theorem), the record
L13493's tier 1 cites.

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13493_increasing_hop_window_count/evidence/main.py

The full run takes about ten seconds; `--quick` shortens its ranges.
Exit status 0 means every check passed.

Integer and rational arithmetic is exact. Real comparisons use ball
arithmetic and count only when they are certain for every real number in
the balls.

**What is checked.**

1. The numeric inequalities of [the proof](../_proof.md) for dimensions
   2 to 4000: the count of exponent profiles at one place below
   `e^(16 n)`; the count of the published theorem at the parameters used
   below `e^(50 n)`, with the steps of the induction; the final bound;
   and the height cutoff.
2. On 400 windows built from prescribed parity words, with 1 to 7 hops:
   the hop identity with its positive odd toll, the toll bound, the
   letter count, the prefix sums and their 2-adic valuations, both
   height bounds, the exact three-place product with its bound, and the
   three variation bounds.
3. On 300 chains of windows whose hops increase strictly, in dimensions
   2 to 7: the determinant is not zero and its 2-adic valuation is the
   sum along the reverse diagonal. Up to dimension 6 every permutation
   is enumerated, and the reverse one is the unique minimum.
4. On long windows of the cycle through 1 and 2, which obey the gap
   rule and the second condition: the height bounds, the product, the
   range and the variation of the local exponents, and the grid sum.
5. Two controls: windows that break the gap rule break the toll budget,
   and two windows with equal hops have the same vector.

**What is not checked.** The published theorem is not rerun; the run
compares one displayed inequality of its source at these parameters,
which is not a check of the source's proof. No window with two or more
hops that satisfies all three conditions of
[the claim](../_index.md) is produced: the least start of a prescribed
parity word has a height about the length of the word, far above
`N/100`. The claim is an upper bound and its proof needs no example;
the checks test the proof's steps on windows that satisfy some of the
conditions, and they do not replace the proof.
