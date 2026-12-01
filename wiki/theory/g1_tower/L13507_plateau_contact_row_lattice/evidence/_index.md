---
name: theory/g1_tower/L13507_plateau_contact_row_lattice/evidence
desc: |
  Exact checks for the contact rows of a plateau window: followers and
  the block law, forcing and non-vanishing on a computed basis of the
  rows, the bound from a rational series on eventually periodic words,
  the divisor on every row for three periodic words with coprime runs,
  the two-stream word at depths 17, 18 and 20, a rational control, and
  a survey of the size of a reduced basis on four kinds of words.
tags: []
sources: []
created: 2026-11-30T17:19:08Z
updated: 2026-12-01T02:19:48Z
---

# theory/g1_tower/L13507_plateau_contact_row_lattice/evidence

[[theory/g1_tower/L13507_plateau_contact_row_lattice/_index|..]]

[[theory/g1_tower/L13507_plateau_contact_row_lattice/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13507_plateau_contact_row_lattice/evidence/main.py

The full run takes under a minute. `--quick` uses fewer words, stops
the periodic family one pair earlier and runs the two-stream word at
depth 17 only. Exit status 0 means every check passed.

All arithmetic is exact: integers, fractions, and integer lattices
computed by a Hermite form and reduced.

**What the checks can and cannot show.** The proof has no step that
rests on a computation. The checks run each clause on exact data, so a
wrong statement of a clause would fail here. They cannot show a bound
on the last minimum for words not computed: the program reports an
upper bound for it, the largest sup norm of a reduced basis, and for
clause (e) a row that the proof says must be large. Nor can they show
that a general word has a short row that passes the test of clause
(c): the rows tested are those of the computed bases.

**What is checked.** Section numbers are those of the
[proof page](../_proof.md).

1. **Section 2.** For words of four lengths at depths 7 and 8, the
   residue given by the series follows the word under T, for four
   integers of the class of both signs; an integer half a modulus away
   does not; the heads are integers, obey the block law and, for
   positive followers, grow by at most `D/A` a block.
2. **Section 3.** For forty words at depths 7 and 8 and five shapes
   `(N, m)`, a basis of the rows is computed exactly and every basis
   vector satisfies the conditions. For two positive and two negative
   integer followers, `A^(N-m-1)` divides the forced value on every
   basis row; the size bound holds for the positive ones; and the
   identity (3.1) holds as an equality of rationals.
3. **Section 4.** On the words of full column rank among those, the
   rows have rank `2m + 2 - N`, the forced value is non-zero on some
   basis row for three followers, and the inequality of Corollary 4.2
   holds with the largest sup norm of the reduced basis in place of the
   last minimum. For the constant word at depth 7 the rank is 1 and the
   forced value vanishes on every row at the fixed point
   `-C/(D - A)`. For one row: the identity (4.2) holds as an equality of
   rationals on every basis row, with `|E(q)| < 2 ||Q|| (2q)^N`; on each
   basis row that passes the test (4.1) the forced value is non-zero at
   the non-negative followers tried and the bound of Proposition 4.4
   holds for the least positive follower. The two examples of Remark
   4.5 are run at depth 7: on `0^8` the row `z^5 (1 - z)` fails the test
   and is forced only at the fixed point, while `1 - z` passes; on
   `0^7 1` the row `1 - z` passes and its zero follows `0^7` but not the
   word.
4. **Section 5.** For five shapes of preperiod and period at depths 7
   and 8: the rational of Proposition 5.1 lies in `(-2, 0)`, its
   denominator divides `D^j (D^p - 2^beta A^p)`, it follows the window
   under T and is congruent to the least positive follower, and that
   follower obeys the bound of Corollary 5.2. For the sixteen words
   `v 0^4` at depth 7, with v of four letters, the least follower times
   `-D^4 (D - A)` is below `2 D^4 (D - A)` modulo `2^S`, as Remark 5.3
   says, and the sixteen followers are different.
5. **Section 6.** For `(u, v) = (3, 5), (7, 9), (11, 13)`: the Hankel
   matrix has rank p, the rows have rank `m - p + 2`, the identity of
   Lemma 6.2 holds on every basis row as an equality of polynomials,
   the divisor L divides `[z^m]P_Q` on every basis row, some basis row
   has it non-zero, each such row has sup norm at least the floor of
   Proposition 6.3 and the sharper floor of Remark 6.4, whose six
   weights have the stated total, and the largest sup norm of the
   reduced basis lies
   in `[2^3, 2^4)`, `[2^33, 2^34)` and `[2^97, 2^98)`. For equal runs of
   length 4, 8 and 12 the largest sup norm is exactly `2^u`.
6. **Section 7.** At depths 17, 18 and 20: the numbers P, Q, R; the
   recurrence on every coefficient of W; the longest repeated factor,
   which has 172, 248 and 504 letters, below R; and `D^R < 2^(3N)`. At
   depth 17 the rational of Proposition 5.1 is computed, its denominator
   divides the stated product, it is congruent to the least positive
   follower of W, and that follower z has `(z + 2) D^R > 2^(aN)`. The
   denominator of the series is a row at `m = R` that passes the test
   (4.1), and the bound of Proposition 4.4 holds for z.
7. **A control.** At depth 12 the word `0101` has full rank at `m = 2`
   with rows of sup norm at most 2, and its least positive integer
   follower is `559825880819512053759`. The positive rational
   `1740417501536923357183 / 1180591620717411303425`, which is below 2,
   follows the same word, and the inequality of Corollary 4.2 fails
   for it.
8. **A survey.** At `m = 3N/4` and `N = 64` and 96, the largest sup
   norm of a reduced basis is computed for four kinds of words. For four
   random words it has between `N/20` and `N/4` bits. For the word
   `0^2 1^(m-1) 0^(N-m-1)` it is exactly `2^(m-1)`. For the periodic
   word of section 6 with runs `N/8 - 1` and `N/8 + 1` it has more than
   `N/2 - 1` bits, and after one changed letter at `N/2` at most `N/4`.
   These are upper bounds for the last minimum, not values of it.
