---
name: theory/g0_cycles/L13562_block_power_cycle_word_length/evidence
desc: |
  Exact checks of the steps of the proof of L13562: the formulas for
  words as affine maps; the lower bound for 2^n - 3^K for K up to
  2000; the identity for a repeated block at the rational fixed
  points of random words, and the size of its integer; the bounds on
  the heights for any number of blocks on the positive cycles of the maps
  x -> x/2, (3x + c)/2; the constants; and the trivial cycle as the
  example for the conditions.
tags: []
sources: []
created: 2026-12-03T10:17:45Z
updated: 2026-12-03T10:17:45Z
---

# theory/g0_cycles/L13562_block_power_cycle_word_length/evidence

[[theory/g0_cycles/L13562_block_power_cycle_word_length/_index|..]]

[[theory/g0_cycles/L13562_block_power_cycle_word_length/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13562_block_power_cycle_word_length/evidence/main.py

The run takes about two seconds, and under a second with `--quick`.
Exit status 0 means every check passed. The arithmetic is exact, in
integers and fractions, except the comparisons with `log2 3`, which
are made in floating point with a margin; the random samples use a
fixed seed.

No positive cycle of the shortcut map is known beside 1, 2, so the
two bounds of the claim cannot be met on a nontrivial cycle. The run
checks the steps of the proof where they can be met.

**What is checked.**

1. Section 1, on 3000 random words (500 with `--quick`): (1.1)
   against the steps of the letters, (1.2), (1.3), (1.4) at a random
   rational, and (1.5).
2. (2.1), exactly: for `1 <= K <= 2000` (400 with `--quick`) and the
   least n with `2^n > 3^K`,
   `(2^n - 3^K)^10 360^10 K^133 > 2^(10 (n - 1))`. For a larger n the
   inequality is immediate.
3. (2.4), on 3000 random words `W = A^p F` (500 with `--quick`), at
   the rational fixed point of `f_W`. The identity does not need an
   integer.
4. (3.1), on 3000 random words `A^p H_1 B^q H_2` (500 with
   `--quick`).
5. Section 4, on the positive cycles of `x -> x/2, (3x + c)/2` met
   from the starts up to 400, for the odd c prime to 3 below 200
   (below 60 with `--quick`). A cycle of that map through x is the
   cycle of the rational `x/c` under the shortcut map, and the
   argument of section 4 is the same with `h(x) = log2(x + c)` and
   `rho` multiplied by c. Each cycle is cut at random into at most 4
   segments `A^p H`; a cut at a fixed point of its block is set
   aside. Checked: (G1) at the start of each segment, (4.1), and the
   last inequality of (G4). The full run uses 313 cycles and 18155
   decompositions.
6. The constants of sections 2 to 4 and the function g of the
   corollary.
7. Clause (c): 1 has the cycle word `(10)^p (10)^q` for
   `1 <= p, q <= 20`, the fixed point of the block 10 is 1, and the
   integer M of (2.4) is 0 there.

**What is not checked.** The inequality of L328, which (2.1) and
(2.2) use beyond the range of check 2; the divisibility (2.5) and
the two bounds of the claim, which concern integer cycles of the
shortcut map; and the case analysis of section 3.
