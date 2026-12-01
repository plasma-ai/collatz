---
name: theory/g0_cycles/L13520_saturated_words_below_linear_denominator_floor/evidence
desc: |
  Exact checks of the two words: the word of 6,843,900 letters of clause
  (a), with its window, repeats, denominator and whole cycle, and the
  member of 604,275 letters of the family of clause (b), with its
  cyclotomic factor of full order and a control with one pair of letters
  exchanged.
tags: []
sources: []
created: 2026-12-01T02:32:31Z
updated: 2026-12-01T02:32:31Z
---

# theory/g0_cycles/L13520_saturated_words_below_linear_denominator_floor/evidence

[[theory/g0_cycles/L13520_saturated_words_below_linear_denominator_floor/_index|..]]

[[theory/g0_cycles/L13520_saturated_words_below_linear_denominator_floor/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13520_saturated_words_below_linear_denominator_floor/evidence/main.py

Exit status 0 means every check passed. All arithmetic is exact, in
integers. The full run takes about two and a half minutes, nearly all of
it in following the cycle of clause (a) through its 6,843,900 letters.
With `--quick` the two whole cycles are left out; saturation is then
shown by the state after the first three packets alone.

**What the checks can and cannot show.** Both words are built from the
text of sections 1 and 5 of the [proof page](../_proof.md), and nothing
else is read.

- **Clause (a) is checked completely.** The run finds the length, the
  number of ones, the window, primitivity, `l_rep = 3275` by ranking
  every cyclic factor of each length, `q` by a greatest common divisor
  with the full numerator, the equality `q = lcm(F_3, F_4, F_5, F_7)`,
  the inequality `q^25 (2n)^100 < 2^n`, and the whole integer cycle with
  its greatest and least states and their positions.
- **Clause (b) is checked on one member**, `G = 105` with
  `(b, k) = (5755, 3631)`: condition (1), the window, primitivity,
  `l_rep = S + 2m - 4`, the size of q, that q divides
  `lcm(H, F_3, F_5, F_7)` and does not divide L, the three greatest
  common divisors, `q / gcd(q, L) = H`, the bound (2) and the cycle. The
  other members of the family, and the limit of `log_2 q / n`, rest on
  the proof.
- **The control** exchanges the letters at positions 528,342 and
  528,343 of that member. The greatest common divisor of `Delta` and the
  numerator becomes 1051, a prime factor of H. So identity (3) of the
  proof page depends on the letters of the construction.
