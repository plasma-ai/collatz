# Lot 3 disjoint verifier

Exact stdlib-only rebuild of LEMMA A's control family, THEOREM B's free-bit
arithmetic, and COROLLARY C's residue isometry; it imports no pinned evidence
code.  The greedy cell count comes from monotone binary search (not
increment-until-failure), the pd decision is a full suffix scan that inspects
every future position (no early break at any block boundary), the prefix-count
claim is checked by exhaustive single-slot flips, and the isometry by exact
first-difference valuations and levelwise round trips on own-seed words.

Baseline rerun from the repository root:

```sh
python3 .fractal/main.collatz.verify_corridor_packages/harness/lot3/verify_lot3.py
```

Would-fail input (a non-isolated-ones cell, breaking LEMMA A's hypothesis):

```sh
python3 .fractal/main.collatz.verify_corridor_packages/harness/lot3/verify_lot3.py --phi1=110
```

The second command must exit nonzero at `cell-zone-run`; if it exits zero,
this leg is decorative and cannot carry a verdict.  Own control streams use
seed `33527106`; all structural verdicts use exact integers or
`fractions.Fraction` (the THEOREM B target is 60-digit `Decimal`).
