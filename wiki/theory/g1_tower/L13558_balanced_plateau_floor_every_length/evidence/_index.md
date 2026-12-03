---
name: theory/g1_tower/L13558_balanced_plateau_floor_every_length/evidence
desc: |
  Exact checks of the steps in the proof of the floor for balanced
  plateaus: the affine form of a word, the negative rational that
  follows an eventually periodic word, clause (a) by trying every
  small denominator, the count of factors of balanced words and their
  early repetition on every word of length at most 14, and clause (c)
  through its proof on plateaus of up to 200 blocks.
tags: []
sources: []
created: 2026-12-03T09:10:55Z
updated: 2026-12-03T09:10:55Z
---

# theory/g1_tower/L13558_balanced_plateau_floor_every_length/evidence

[[theory/g1_tower/L13558_balanced_plateau_floor_every_length/_index|..]]

[[theory/g1_tower/L13558_balanced_plateau_floor_every_length/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13558_balanced_plateau_floor_every_length/evidence/main.py

The run takes a few seconds; `--quick` uses smaller samples. Exit
status 0 means every check passed. All arithmetic is exact, in
integers and fractions, and the random samples use a fixed seed.

**What is checked.**

1. Identity (1.1) and inequality (1.2) of the proof page, on 400
   random words (100 with `--quick`), each with the integer that
   follows it.
2. Lemma 2.1, on 200 random pairs X, Y with `3^K > 2^|Y|` (60 with
   `--quick`): the rational `-b/a` is negative with odd denominator,
   follows `X Y^6`, and `a + b <= 3^(k_X + K) (2^(N_X + N_Y) + 1)`.
3. Clause (a), exhaustively, for 40 pairs X, Y (12 with `--quick`)
   and a prefix of length L from 18 to 26: with r the class of the
   followers modulo `2^L`, no integers `p, s >= 1` with
   `p = r s mod 2^L` have `max(p, s) < 2^L / (a + b)`. Every s below
   the bound is tried, odd or even.
4. Lemma 3.1 and clause (b), on every binary word of length at most
   14 (12 with `--quick`), of which 1488 are balanced: at most
   `n + 1` factors of each length n, and two equal factors of length
   `floor((M - 1)/2)` that start at `i < j <= floor((M - 1)/2) + 1`.
5. Clause (c) through its proof, on 168 plateaus: d = 4, 5, 7 and
   12, M = 1, 2, 3, 10, 57 and 200 (up to 57 with `--quick`), and the
   mechanical words of seven slopes. The word is balanced, clause (b)
   gives the two factors, the rational `-b/a` of the blocks follows
   the first `j + n` blocks, and `2^L / (a + b)` is at least
   `2^((1 - alpha/2) d M - d - 2)`, compared as integers after
   squaring. Also `3^d > 2^(d + 2)` for `4 <= d <= 40`, and not at
   `d = 3`.
6. For d = 4 and the 88 balanced words of length at most 6 (5 with
   `--quick`): the conclusion of clause (a) for the prefix of the
   proof, by trying every s below the bound.

**What is not checked.** The bound of clause (c) is not positive for
plateaus short enough to search every follower, so no check tries
every follower of a plateau against it; checks 5 and 6 cover the two
steps from which it follows. The statements that the card reports on
rotations by four arcs are not checked here.
