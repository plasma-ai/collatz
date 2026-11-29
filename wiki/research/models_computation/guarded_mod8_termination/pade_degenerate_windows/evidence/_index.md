---
name: research/models_computation/guarded_mod8_termination/pade_degenerate_windows/evidence
desc: "Exact checks of the level-21 degenerate window and its controls, the balanced-code family, the census of degenerate windows, the transfer identity, periodic words, the recurrences that leave the model, and the data for the conditional exclusion."
tags: []
sources: []
created: 2026-11-29T08:26:14Z
updated: 2026-11-29T08:26:14Z
---

# research/models_computation/guarded_mod8_termination/pade_degenerate_windows/evidence

[[research/models_computation/guarded_mod8_termination/pade_degenerate_windows/_index|..]]

[[research/models_computation/guarded_mod8_termination/pade_degenerate_windows/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/research/models_computation/guarded_mod8_termination/pade_degenerate_windows/evidence/main.py

The full run takes about three and a half minutes, almost all of it in
the census; `--quick` takes about ten seconds. Exit status 0 means every
check passed.

All arithmetic is exact: integers, fractions and exact `flint` ranks. The
terms of a window are scaled to integers, so every equation, rank and
comparison is decided exactly, and each decimal figure on
[the page](../_index.md) is checked as an exact enclosure.

**What is checked.**

1. The 62-letter window at level 21: the closed-form polynomial equals, up
   to sign, the primitive kernel vector found by exact elimination and
   solves all 43 equations; the least pair degree is 20 with a
   one-dimensional kernel; the level-21 matrix has rank 20 of 22; the
   longest repeated factor has length 10. Controls: a seeded random window
   has rank 22, and the polynomial fails when any one of letters 4 to 62 is
   changed.
2. Balanced codes: the two formulas of the Morse coding, the affine
   dependence on the coded word for two balanced codes, and an unbalanced
   code that is not affine as a control. The family windows at levels 29,
   44 and 508, with their least pair degrees and longest repeats. Control:
   the same patterns interleaved without the code give a window of full
   rank.
3. The census. Brute force with exact ranks at levels 3, 4 and 5
   calibrates a depth-first walk modulo a prime. The full walk covers every
   level up to 12, the repeat-free walk level 13, and the Morse-coded
   repeat-free walks levels 14 to 21, where the level-21 window is
   recovered.
4. The transfer identity on four periodic words and on the level-21
   window, and the bounds for periodic words on every primitive period
   word of length at most 12.
5. The two windows whose unique recurrence predicts a ratio outside the
   model.
6. The data for the conditional exclusion: the constant of hypothesis (a),
   and for the windows at levels 21 and 29 the height, the budget, the
   ratio and the sign of the shadow.

**What is not checked.** The run proves none of the page's general
statements; their proofs are on the page. The quick run leaves out the
census at levels 11 to 13, the Morse-coded levels 17 to 21 and periodic
words of lengths 10 to 12. The general search at levels 14 to 20 has not
been done.
