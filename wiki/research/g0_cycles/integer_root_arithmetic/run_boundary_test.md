---
name: research/g0_cycles/integer_root_arithmetic/run_boundary_test
title: A test at the two ends of a run of ones, and saturated words that pass it
desc: |
  On a cycle of integers the states at the two ends of a run of a
  ones are 2^a u - 1 and 3^a u - 1 with u odd. Switching adjacent
  unequal letters elsewhere moves the first state through an
  interval, and an interval with no such u excludes every word of
  the box. Arbitrarily long saturated primitive window words with
  coprime counts and q > 1 have exactly one box short at both ends,
  and it holds such a u. A second reader judged that it stands. No
  cycle is excluded.
tags: []
sources: []
created: 2026-12-04T06:10:12Z
updated: 2026-12-04T06:10:12Z
---

# A test at the two ends of a run of ones, and saturated words that pass it

[[research/g0_cycles/integer_root_arithmetic/_index|..]]

***

**This page reports a fifth test for a cycle word, on the two states
at the ends of a run of ones, and a family of saturated words with
denominator above 1 that pass it. It excludes no cycle.**

[[research/g0_cycles/integer_root_arithmetic/roots_and_repeats|The page on roots and repeats has four tests of this kind, on two phases, four phases, one place and small prime powers, each with words that pass it]].
This is the fifth. A word passes a test when the test does not show
that its denominator is above 1; a cycle word passes every test.

**Standing of what is here.** The statement and its argument are from
a working text. A second reader, who did not write it, judged that
the statement stands, and gave the constants below. The author of
this page derived the test and the arithmetic of the cells, which are
the first two sections, checked a finite word that the second reader
built, and followed the construction of the family in outline only.
The section on the construction says so again. Nothing here has a
tier, and no record is filed.

## Setting

The notation is that of
[[research/g0_cycles/integer_root_arithmetic/denominator_floor|the page on the denominator floor]].
`T(x) = x/2` at an even step and `(3x + 1)/2` at an odd one. A word w
of n letters 0 and 1 has K ones, `theta = log_2 3`,
`Delta = 2^n - 3^K > 0`, `rho(w)` is the sum of `3^(K-1-r) 2^(j_r)`
over the positions `j_r` of its ones, `x_s = rho(sigma^s w)/Delta` are
the states of its rational cycle, with `sigma^s w` the word rotated to
begin at its letter s, and `q = Delta/gcd(Delta, rho(w))` is their
common denominator. The word is primitive when no rotation fixes it,
in the window when `0 < n - K theta < 1/4`, and saturated when
`l_rep <= log_2 x_max`, with `l_rep` the greatest length of a factor
that begins at two different cyclic positions.
[[theory/g0_cycles/L13519_cycle_repeat_separation/_index|L13519 (tier 0) shows that the word of a cycle of positive integers is saturated]],
and
[[theory/g0_cycles/L13520_saturated_words_below_linear_denominator_floor/_index|L13520 (tier 0) builds saturated words in the window with `q > 1`, with counts that are not coprime]].

## The test

**The two ends of a run.** At an odd x, `T(x) + 1 = (3/2)(x + 1)`. So
if a positive integer x begins a run of exactly a odd steps, then
`x = 2^a u - 1` with u odd and positive, and the even state after the
run is `3^a u - 1`. Call u the **quotient** of the run.

**Switches.** Let a maximal run of ones of w begin at the letter s
and have a letters. Count positions from s. A **site** is a position
`a <= j <= n - 2` at which the letters j and `j + 1` differ. Let
`b_j` be the number of ones before j, and `d_j = 2^j 3^(K-1-b_j)`.
Moving the one of the pair from j to `j + 1` adds `d_j` to
`rho(sigma^s w)`, and moving it back subtracts `d_j`. A **box** is
the cut s with a nonempty set J of pairwise disjoint sites. Its words
are w and the words got by switching any of the pairs of J. Switching
one pair does not change `b_j` at another.

**The interval.** Put `B = rho(sigma^s w) + Delta` and
`T_s = 2^a Delta`. On a word of the box the number `(x_s + 1)/2^a` is
`B/T_s` plus or minus some of the `d_j/T_s`. So it lies in

    [L/T_s, H/T_s],        L = B - sum of d_j over the sites of J that read 01,        H = B + sum of d_j over those that read 10,

and both ends are taken. The state at s moves through an interval of
width `W = (sum of d_j over J)/Delta`, and the state after the run
through one of width `(3/2)^a W`. The box is **short at the valley**
when `W < 1`, and **short at both ends** when `(3/2)^a W < 1`.

**What the test shows.** If a word of the box is the word of a cycle
of positive integers on which the run at s has exactly a ones, its
quotient is an odd positive integer in `[L/T_s, H/T_s]`. So if that
interval holds no odd positive integer, no word of the box is such a
cycle word, and in particular `q > 1` for w. The test **succeeds** on
a box then. With `u_*` the least odd integer that is at least
`L/T_s`, it succeeds exactly when `T_s u_* > H`. It reads the ends of
an interval. It does not ask whether an odd integer inside is the
quotient of a word of the box.

## The statement

**The cells.** Let `p/b` be a convergent of the continued fraction of
theta that is above theta, and `p'/b'` the next convergent, which is
below. Put `n = 2p + p'`, `K = 2b + b'` and `gamma = n - K theta`.
With `E = p - theta b` and `E' = theta b' - p'`, both positive,
`b' E + b E' = p b' - p' b = 1` and `E' < E`. So `gamma = 2E - E'`
lies between E and `2E`, and `1/(b + b') < E < 1/b'` gives
`1 < K gamma < 6`. Also `n b - K p = -1`, so n and K are coprime.

**Statement.** For every such pair of convergents that is late
enough there is a word w of n letters with K ones such that:

1. w is primitive and in the window, with `1 < K gamma < 6`; every
   state of its rational cycle is positive; `q > 1`; and w is
   saturated.
2. `c n^3 < x_max < C n^3`, with absolute constants c and C, and
   the number of the runs of ones of w tends to infinity with n.
3. Exactly one box is short at both ends. Its cut is `s = 0`, its
   run has two ones, and J is one site `j_*`, a pair 10. Exactly
   three boxes are short at the valley, at the cuts 0, 3 and 7,
   each with that one site.
4. There is a positive integer S, with `S = 29787` modulo 32768,
   whose orbit under T has, at each of those three cuts, a state
   `2^a u - 1` strictly inside the interval of the state at the
   cut, followed by a odd steps to the even state `3^a u - 1`,
   with u odd. So the test succeeds on none of the three boxes.

The second reader gives one choice of the constants:
`log_2 K >= 10^22`, `c = 2^(-3212)` and `C = 4`.

**What it says.** Passing this test is not a sufficient condition
for a cycle word, even among the saturated primitive words of the
window with coprime counts. On w the only box that is short at both
ends holds an odd quotient that the local conditions allow, so the
ends of the intervals decide nothing. The cells have
`gcd(n, K) = 1`, which the words of L13520 do not have.

## The construction, as reported

This section follows the working text and the second reader's report
in outline. Its estimates were not derived for this page.

- **A prefix.** The word begins with `110` and then a number of
  copies of `1110`. The first 15 letters, `110 1110 1110 1110`, are
  followed by one class of integers modulo `2^15`, which is that of
  29787. Its first runs have 2, 3 and 3 ones, at the cuts 0, 3
  and 7.
- **A bank.** Most of the word is a long stretch of bounded height,
  made of packets that each begin with the marker `1 0^260 1` and
  carry a different payload of about `(9/8) log_2 n` letters. Two
  separators, `1 0^261 1` and `1 0^262 1`, occur once each. The
  markers bound the length of a repeated factor by a constant times
  `log_2 K`, below `log_2 x_max`, which gives saturation. The bank
  gives `x_0` the order `K^2`, and the many runs of ones.
- **A climb.** After the bank the word climbs to a height near
  `log_2 K` by a run of ones, then has 500000 tuning blocks, each of
  83130157078217 letters with 52449289519716 ones, a nearly flat
  word whose first pair of letters can be switched. Then come
  `1^29`, a long descent, a last run of ones and a last descent.
  The greatest state is at the end of `1^29`, of the order `K^3`.
- **The site.** `j_*` is the last letter of `1^29` with the zero
  after it. The lengths are tuned so that the width of its box at
  the cut 0 lies between 0.38 and 0.39. The run at 0 multiplies the
  width by `9/4`, which keeps it below 1; the runs at the cuts 3
  and 7 give widths above 1 at their far ends; and at every other
  cut, and for every other site, the width at the valley is above
  1. Widths add over the sites of J, so no box with a second site
  is short.
- **The choice of the word.** Each switch of a tuning block moves
  `x_0` up by an amount between `32768.09` and `32768.11`. The open
  intervals `(S - 1/4, S - 1/10)` over the S of the class of 29787
  recur at the distance 32768 and have the length `0.15`. So some
  setting of the switches puts `x_0` in one of them. Then `x_0` is
  no integer, so `q > 1`, and S lies inside the interval of the box
  at the cut 0, which the switch at `j_*` carries past S. The
  integer S and the word share their first 15 letters, and this
  carries S inside the intervals at the cuts 3 and 7.

**A finite word, recomputed.** The second reader built a word of
this kind at a small size: `(n, K) = (5755, 3631)`, which is not in
a cell late enough for the statement. For this page its properties
were computed again from the word, with exact integers.
`K gamma = 4.21...`; `q = Delta`; the longest repeated factor has 26
letters and `log_2 x_max = 27.6...`, with `x_max` between 207273103
and 207273104; it has 1572 runs of ones and 4939224 pairs of a run
and one site. Of these, three are short at the valley, all at the
site 5737: at the cuts 0, 3 and 7, with the widths `0.3844...`,
`0.4325...` and `0.7299...` Only the first is short at both ends.
The integer `S = 128091` has `S - x_0 = 0.1374...`, and its orbit
gives the quotients 32023, 18013 and 30397 at the three cuts, with
the states 128091 and 288206, then 144103 and 486350, then 243175
and 820718.

## What this does not give

- **No cycle is excluded, and none is found.** The odd quotient
  inside the box is not shown to be the quotient of a word of the
  box. The second reader withholds any statement that it is.
- **Only switches chosen one by one.** The boxes switch each pair
  independently. Alternatives that switch several pairs together
  are another test, and nothing is said of it here.
- **One test at a time.** Nothing is said of whether these words
  pass the tests on four phases or on small prime powers, or the
  combined pair test.
- **No bound.** The statement holds from some cell on. The constants
  above are sufficient ones, and no smaller threshold is computed.

**What the second reader checked.** It followed the working text
step by step: the run coordinates and the widths, the cells, the
tuning, the filling of the bank, the widths at every site, the
choice of the word, and the bounds for the repeats and the height.
It did not write out a word of the family, whose tuning blocks alone
have more than `4 * 10^19` letters; the statement for the family
rests on the argument. It built the finite word above by a program
of its own and compared the two widths at all its 4939224 choices.
On other finite words it found that the test can also fail to help
for the opposite reason, with every interval wide.
