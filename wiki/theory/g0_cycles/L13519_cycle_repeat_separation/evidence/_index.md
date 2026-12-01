---
name: theory/g0_cycles/L13519_cycle_repeat_separation/evidence
desc: |
  Exact checks of the separation on every primitive word of 2 to 14
  letters with a positive cycle, on 94 cycles of the maps with an odd
  additive constant, and on a word of 73 letters, with the word 1010 as
  the control for the least period.
tags: []
sources: []
created: 2026-12-01T02:29:25Z
updated: 2026-12-01T02:29:25Z
---

# theory/g0_cycles/L13519_cycle_repeat_separation/evidence

[[theory/g0_cycles/L13519_cycle_repeat_separation/_index|..]]

[[theory/g0_cycles/L13519_cycle_repeat_separation/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13519_cycle_repeat_separation/evidence/main.py

Exit status 0 means every check passed. All arithmetic is exact, in
integers and rationals. With `--quick` the words stop at 11 letters and
the search for cycles is smaller.

**What the checks can and cannot show.** The claim is about every word
of least period n with a positive cycle, and the proof on the
[card](../_index.md) covers them all. The run checks the statement, and
the identity `2^l D_l = 3^a D_0` behind it, on finite sets: the 26,223
primitive words of 2 to 14 letters with `2^n > 3^K`; the 94 cycles that
the maps `x -> x/2`, `x -> (3x + q)/2` have through the odd starts
below 3000, for the odd q below 60 prime to 3, with the cycle `1, 2` of
T among them; and the word of 73 letters of the research page on roots
and repeats, whose first state and denominator it finds as printed
there. The control is the word `1010`, which is not of least period 4:
its positions 0 and 2 agree on every letter and have the same state.
