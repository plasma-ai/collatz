---
name: research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/barriers
desc: Exact checks for the page on barriers for certificates, namely the valuations of its two theorems on grid determinants at small sizes, the runs of its proposition on the Thue–Morse bits, its family of words with a positive rational follower on six sets of parameters, its word on which a guard against every integer root loses, the ceiling for higher degrees on every class modulo 64, the word whose pairs of even letters give no useful prime, the identities behind its two statements on heights estimated block by block, and the changes of sign of the rows of a small staircase.
created: 2026-12-02T14:52:44Z
updated: 2026-12-02T21:51:29Z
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
parameters of the family are left out, and item 6 runs modulo `2^5`.
The program reads no input and writes no file.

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
6. **Proposition 8.** On each of the 64 classes modulo `2^6`: `C_*` by
   a run through the eligible affine forms `a + b X` with coprime
   coefficients and `|a| + b <= 64`, which contains an optimal one;
   and the margin per degree of every eligible quadratic with
   coefficients in `[-3, 3]` and cubic with coefficients in `[-2, 2]`,
   which is below `C_* + 2`.
7. **Proposition 9.** On the word with `L_0 = 4`, `p = 3` and four
   periods, of 64 letters: `D = 1528787` is positive and prime to 6,
   `H = 2473011` is prime to it and below `2 * 3^13`; the rational
   `-1 - H/D` follows the word and one period more; the least positive
   follower has 64 bits and `D n + D + H` has fixed power exactly
   `2^64`; and the affine forms `a n + c` with `|a|, |c| <= 30` that
   do not vanish at the rational have margin below `log2(D + H)`. For
   clause (d), with `L_0 = 4` and `h = 1, 2`: `M` and `p = (h + 1)
   phi(M)` are computed, and `D` is checked to be prime to `M` with
   `2 D = 2^b` modulo `M`, by modular powers.
8. **Proposition 10.** On five words of 40 letters with four even
   letters: the columns are integers and vanish at the follower modulo
   `2^40`; identity (4) and its congruences hold for three filters
   each; and `3^(U_l - U_j) theta_l = 2^(p_l - p_j) theta_j` modulo 1.
9. **Proposition 11.** With `R = 4` and 60 letters: each block sum has
   the valuation of its first term; the ratio of adjacent block sums
   is the stated `u/v` and is at least `lambda`; `v z - u z'` is an
   integer for four multipliers; the signed lifts telescope to `2^R`
   with `B = 3^R - 2^(R+1)`; and `B (n + 1) + 2^R` vanishes modulo
   `2^60` at the follower.
10. **Proposition 12.** On the staircase with `m = 7`, `R = 3` and
   `d = 300`, of 2100 letters with 21 even ones: the coefficients of
   `F`, computed from the positions of the even letters by the formula
   of L13540, are the moments `A sum 2^j v_j^i`; for every order
   `M <= 7` and degree `k < M`, a basis of the rows and sixty integer
   combinations of it have at least `min(R, M - k - 1)` changes of
   sign; the row built from the orthogonal polynomial has contact and
   exactly `M - k - 1` changes; `D` is odd and positive and
   `0 < J < 2^(R+1) D`; and the least positive start follows all 2100
   letters and has more bits than the bound of clause (b).

**What the run cannot show.** The theorems are statements for all
sizes; the run checks their exact formulas at the sizes named. The
forms of small height in items 5 and 7 are far from the bounds, which
are approached only at large heights. Items 8 and 9 check the
identities that the proofs of Propositions 10 and 11 use, on short
words; the two theorems need long words and are not reached.
Propositions 4 and 5 and the reports of the page are not checked.
