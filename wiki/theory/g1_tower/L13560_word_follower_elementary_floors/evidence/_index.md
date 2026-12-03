---
name: theory/g1_tower/L13560_word_follower_elementary_floors/evidence
desc: |
  Exact checks of the floors on the followers of a word: the class of
  every short word from its sum over the letters 0; the least positive
  and least negative heights found by trying every denominator, held
  against clauses (a), (b), (d) and the three inequalities of (e); the
  common letters of random rationals against clause (c); and the words
  with one letter 0.
tags: []
sources: []
created: 2026-12-03T09:43:54Z
updated: 2026-12-03T09:43:54Z
---

# theory/g1_tower/L13560_word_follower_elementary_floors/evidence

[[theory/g1_tower/L13560_word_follower_elementary_floors/_index|..]]

[[theory/g1_tower/L13560_word_follower_elementary_floors/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13560_word_follower_elementary_floors/evidence/main.py

The run takes about a second. Exit status 0 means every check
passed. The arithmetic is exact, in integers and fractions, except
the comparison with the real number `delta_N` in check 3 and the
example of the card, which are made in floating point with a margin;
the random sample uses a fixed seed.

**What is checked.**

1. The class. For every word of length at most 11 (9 with `--quick`),
   the integer `-1 - S_w` modulo `2^L` follows the word, the same plus
   `2^L` follows it, and the same plus `2^(L-1)` does not.
2. Clause (a), on each of these words, with `h_+` found by trying
   every s: `h_+ 3^(o_j) (2^j + 1) >= 2^(z_(j+1))` for every j, and the
   negative rational `-1 - S^(z_(j+1))` follows the first `z_(j+1)`
   letters.
3. Clause (b), on each of these words:
   `log2 h_+ > delta_N L - N - 1` when `N >= 1`, and `h_+ = 2^(L-1)`
   when `N = 0`, which is the case of equality.
4. Clause (d), on each of these words: the pairs `p = n_w s + k 2^L`
   with `1 <= |s| <= 8` and `k = -2, -1, 1, 2` have
   `(n_w + 1) max(|p|, |s|) >= 2^L`; and `n_w h_+ > 2^L` whenever
   `h_+ < n_w`.
5. Clause (c), on 4000 pairs of distinct random rationals with odd
   denominators, of both signs (1000 with `--quick`): the number of
   common first letters, counted along the two orbits, is
   `v_2(P S' - P' S)`; it is at most `log2(2 H H')`, and less than
   `log2(H H')` when both are positive.
6. Clause (e), the three inequalities, on every word of length at
   most 9 (7 with `--quick`), with `h_-` found by trying every a.
7. Clause (e), one letter 0: `2^(m-1) <= h_+(1^m 0 1^q) < 2^m` and
   `h_-(1^m 0 1^q) > 2^(q+1)` for `1 <= m <= 12` and `0 <= q < m`;
   `h_+(1^L) = 2^(L-1)` and `h_-(1^L) = 2` for `L <= 14`. Without
   `--quick` the run also finds `h_-(1^20 0 1^19)` and prints it.

The run begins with the example of the card: the bound of the second
statement of (b), at height `2^100` and `N = 47`, is below `2^40`,
and at `N = 48` it is above.

**What is not checked.** The second statement of (b), which is the
first applied to the word of a rational; and the words longer than
those named.
