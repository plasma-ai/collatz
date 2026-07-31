# Lot 5 disjoint verifier

Exact stdlib-only rebuild of the desert word `w_D` from the pinned prose rule
alone; it imports no pinned evidence code.  The word is runs-encoded through
block 12 with exact big-integer/`Fraction` arithmetic (own parity resolution
of `delta_i`), and corroborated by a literal 64,570,081-letter prefix through
the block-5 anchor whose pd scan is a streaming reverse pass over every
position with the tail supremum over all later anchors carried exactly — the
scan never breaks early at a block boundary.  Peaks, troughs, re-anchor
ratios, THEOREM E witnesses for all 9,747 desert zeros of blocks 1–3, and the
3/2-tightening exhibit (`c = 149/100` breached at desert 4) are all exact.

Baseline rerun from the repository root:

```sh
python3 .fractal/main.collatz.verify_corridor_packages/harness/lot5/verify_lot5.py
```

Would-fail input (deserts lengthened past the gap-domination margin):

```sh
python3 .fractal/main.collatz.verify_corridor_packages/harness/lot5/verify_lot5.py --gap-plus=7
```

The second command must exit nonzero at `('pd-set', [0, 1, 2, 3, ...], ...)`
— depth-0 pd times appear exactly as the margin identity predicts; if it
exits zero, this leg is decorative and cannot carry a verdict.  All verdicts
use exact integers or `fractions.Fraction`.
