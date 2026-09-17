# L560 verification harness

Independent attack and verification harness for the whole-row verification
of L560 (`math/wall/wallb/d4_d5/L560_affine_collapse_repair/` at pinned
commit `1daf126307b33f8a11b2d1582d6b5690043c82c0`, branch
`presail.collatz.wallb`).

## Rerun

```sh
bash run_all.sh   # exit 0 iff every leg passes
```

Legs 1-4 are pure-stdlib Python (integer + fractions.Fraction arithmetic
only; no floats, no sampling). Leg 5 extracts the frozen author program and the shared `tools` import
closure from `../assets/frozen_author_rerun/` into a throwaway directory
and reruns the author's evidence verbatim in both modes. The snapshot
manifest identifies every original path and Git blob at the pinned commit;
the old Git object is not needed.

## Legs

- `leg1_affine_stepwise.py` — clause (i): reconstructs label sequences by
  the one-step transport recurrence from (label, word, c) — never forming
  q^i or C_i — against true orbits; both signs, all six (q, c), M in
  {3, 5, 7, 9, 15}, depth 12. Structurally disjoint from the author's
  closed-form evaluation.
- `leg2_ledger_unaligned.py` — clause (ii): derives every layer class by
  its own modular solving and counts members on UNALIGNED windows by both
  definition-scan and closed-form floor arithmetic; refuses the L204
  parameter figures by count; five unions pairwise disjoint; 13/512 at
  K = 1, T = 7.
- `leg3_sign_family.py` — clause (iv): twin transport pointwise on
  symmetric integer windows including negatives; per-(q, c) bijectivity
  and anchors exact through s = 10; **carries the refutation**: all 15
  pairs of distinct (q, c) exhibit differing word maps at s <= 4, and the
  anchors differ already mod 4, so "the word<->class bijection is
  identical" is false as displayed.
- `leg4_noneating_aptail.py` — clause (iii): exact 1/M shares on unaligned
  parameter windows for all five layer types; AP-tail counts positive;
  layers keep members above every tested threshold.
- `leg5` (inline in `run_all.sh`) — author-route reproducibility: the
  frozen evidence reruns green in both modes from pinned bytes. NOT the
  structurally disjoint leg; reproduction only.

The graded report is `report.txt` beside the legs (verdict:
refuted-as-stated, confined to statement (iv)'s bijection-identity
sub-clause; clauses (i), (ii), (iii), (v) and the remainder of (iv)
survived attack).
