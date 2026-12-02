---
name: research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/barriers
desc: Exact checks for the page on three barriers for certificates, namely the valuations of its two theorems on grid determinants at small sizes, the runs of its proposition on the Thue–Morse bits, its family of words with a positive rational follower on six sets of parameters, and its word on which a guard against every integer root loses.
created: 2026-12-02T14:52:44Z
updated: 2026-12-02T14:54:42Z
---

# research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/barriers

[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/barriers/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/barriers/main.py

Exit status 0 means every check passed. The run takes about half a
minute. With `--quick` the largest grid and the three largest sets of
parameters of the family are left out. The program reads no input and
writes no file.

The [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/certificate_barriers|written argument]]
states the theorems. All arithmetic is exact, in integers and
fractions.

**What the run checks.**

1. **Theorem 1.** On the Thue–Morse bits and the grids
   `L (i + j + 1) - 1` with `L = 2` and `8`, at sizes 3, 5 and 9: the
   determinants `det[3 - tau(i + j)]` at sizes 2, 4, 8 are prime to 3;
   the valuation at 2 of the determinant of the tails is
   `4T + 10n`; the valuation at 3 of the determinant at `X = 0` is
   `4L (n - 1)^2 + n - 1`; and the valuation at 3 of the leading
   coefficient is `n p_(Ln-1)`.
2. **Theorem 2.** On the zero bits and on one tape of period 5, on the
   grids `n + i + 5j` at sizes 3 and 4: the two valuations equal the
   two sums of the page.
3. **Proposition 3.** For gaps `1 <= u, v <= 8` and `x < 5000`, the
   longest run of zeros of the mixed difference of the Thue–Morse bits
   is shorter than `3 lcm(u, v) - u - v`.
4. **Proposition 6.** On six sets of parameters, with exponents
   `K + beta^i` for `(beta, m) = (8, 2)` and `(11, 3)`: the
   coefficients are 0 or 1 through `m (1 + u) + 1`; the sum over the
   even letters of each cell; the reduced denominator of `zeta` is
   exactly `Delta`, above 1 and prime to 6; `z` is positive, its
   numerator is below `2 A^(u+1)`, and it follows the word and two
   cells more, letter by letter; the least positive integer that
   follows the word does follow it and `Delta n - nu` is a positive
   multiple of `2^N`; and for even d the number `2^(a+b) + 3^a`
   divides `Delta` and is prime to the numerator of `zeta`. The
   largest word has 173880 letters.
5. **Proposition 7.** On the six words with
   `(k, s) = (8, 2), (12, 3), (20, 4), (30, 5), (40, 6), (60, 7)`: the
   count of even letters; the followers are `-3 + 2^k t` with t odd;
   the form `n + 3` has fixed power exactly `2^k`; every affine form
   `a n + c` with `1 <= |a| <= 40` and `|c| <= 40` that is nonzero at
   `-3` has margin below `s + 3`; and every quadratic with
   coefficients of absolute value at most 5 that is nonzero at `-3`
   has margin below `2 (s + 3)`.

**What the run cannot show.** The theorems are statements for all
sizes; the run checks their exact formulas at the sizes named. The
forms of small height in item 5 are far from the bound, which is
approached only at heights near `2^k`. Propositions 4 and 5 and the
reports of the page are not checked.
