---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/block_norms_and_family_census
title: Where the block norm lemma stops and a census of the cycles of 3x + q
desc: |
  Two reports, not derived here. A norm bound for the denominator of a
  word made of blocks of one cell is positive only when the numerators
  of the blocks lie in a narrow band, and a word of unequal blocks that
  is a cycle in the positive integers lies outside that band, by L7899
  and by a direct argument. A census of 7,894 cycles of the maps 3x + q
  with q <= 4999 separates the cycles with least element below q from
  those above. The census was not rerun.
tags: []
sources: []
created: 2026-12-04T02:09:41Z
updated: 2026-12-04T02:09:41Z
---

# Where the block norm lemma stops and a census of the cycles of 3x + q

[[research/g0_cycles/uniform_gcd_cycle_exclusion/_index|..]]

***

**This page reports where a norm certificate for words made of blocks
of one cell stops, and a census of the cycles of the maps `3x + q`. It
derives neither, and neither excludes a cycle of the shortcut map.**

Both bear on the aim of
[[research/g0_cycles/uniform_gcd_cycle_exclusion/_index|the uniform sketch of this folder, which asks for a nonzero divisibility certificate smaller than its divisor]].
The first report is a certificate of that kind on one class of words,
with the place where it ends. The second is data on the denominators
that occur.

## Notation

This page writes words in the letters 0 and 1 of the shortcut map, as
does
[[research/g0_cycles/integer_root_arithmetic/denominator_floor|the page on the denominator floor, which states the lemma treated here]].
The other pages of this folder write the same words by their
numbers of halvings `(e_0, ..., e_(K-1))`, with A for the number n of
letters. A word w of n letters with K ones, at the positions
`j_0 < ... < j_(K-1)`, has

    Delta = 2^n - 3^K,    rho(w) = sum_(r<K) 3^(K-1-r) 2^(j_r),
    q(w) = Delta / gcd(Delta, rho(w)),

and `Delta > 0` on this page. The word is primitive when no rotation by
`0 < s < n` fixes it. `theta = log_2 3`, and the window is
`0 < n - K theta < 1/4`.

For `q >= 1` prime to 6, `T_q(x) = x/2` for even x and
`T_q(x) = (3x + q)/2` for odd x, on the positive integers. `T_1` is the
shortcut map T. The states of the rational cycle of a primitive word w
have the one denominator `q(w)`, as
[[theory/g0_cycles/L13519_cycle_repeat_separation/_index|the proof of L13519 shows]].
Multiplied by `q(w)` they are a cycle of the map `T_q` with
`q = q(w)`, and its elements are prime to q. Conversely a cycle of
`T_q` whose elements are prime to q, divided by q, is the rational
cycle of a primitive word with `q(w) = q`.
[[research/g0_cycles/area1_shell_l372/doors/bcz_gcd_upper_bound/_index|The door on the gcd upper bound states this passage from words to cycles of `3x + d`]].
So a census of such cycles is a census of the primitive words with a
small denominator.

## Where the block norm lemma stops

**The lemma.**
[[research/g0_cycles/integer_root_arithmetic/denominator_floor|Lemma B+ is stated in full, with its proof, on the page on the denominator floor]].
In short: let `w = v_0 ... v_(g-1)` be a concatenation of g blocks,
each a word of `n_1` letters with `K_1` ones, with
`X = 2^(n_1) > Y = 3^(K_1)`, whose numerators are
`rho(v_t) = r + delta c_t` with integers `0 <= c_t <= D` and
`delta = 2^i 3^j`. For each divisor `e > 1` of g, put
`alpha_e = sum_t c_t zeta_e^t`. If `alpha_e` is not 0, then
`gcd(rho(w), Phi_e(X, Y))` divides the norm of `alpha_e`, which is at
most `(g D / 2)^phi(e)`. So each such e adds the term
`log_2 Phi_e(X, Y) - phi(e) log_2(g D / 2)` to a lower bound for
`log_2 q(w)`. Some `alpha_e` is not 0 unless all the blocks are equal.

**Where a term is positive.** The term of e is positive exactly when
`g D / 2 < Phi_e(X, Y)^(1/phi(e))`, and the right side is at most
`X + Y`. So the bound is empty once `g D >= 2 (X + Y)`. The write-up
that first stated the lemma put the cutoff at `g D >= 2 Y`. That is
false as written: the page on the denominator floor has the
counterexample, the word `10000001` made of the blocks `1000` and
`0001`, with `q(w) = 247`. For a word in the window, `X < 2^(1/4) Y`,
so the two cutoffs differ by a factor below 2.2.

**What L7899 says.**
[[theory/g0_cycles/unit_support/L7899_smooth_spread_rigidity/_index|L7899 treats a cycle in the integers whose word is a concatenation of blocks of one length and one sum, and gives a spread of the block numerators below which the cycle repeats one block]].
Its blocks are lists of positive numbers of halvings. In the letters 0
and 1 they are the blocks of one cell that begin with the letter 1,
and its X and Y are the X and Y above. Let R be the greatest numerator
of the blocks minus the least, and let `g_s` be the largest divisor of
the gcd of the differences of the numerators that is a product of
powers of 2 and 3. For the map `T_q` with q prime to 6, L7899 states:
if `q R / g_s < max(X, Y)`, every such cycle repeats one block
throughout.

**What the first write-up takes from L7899.** It takes two sentences,
from the statement of L7899 alone; it says that it did not open the
proof.

- *A floor.* A word made of blocks that are not all equal has
  `q(w) >= max(X, Y) g_s / R`. This is L7899 for the cycle of `T_q`,
  `q = q(w)`, that the word gives. The write-up calls it the same
  floor as Lemma B+ in another form; what Lemma B+ adds is one term
  for each divisor e.
- *A place where both stop.* The write-up says that a cycle in the
  positive integers made of blocks of one cell has spread at least X,
  and concludes that no such cycle lies in the range of either
  statement.

**Two corrections to that reading.** A later note, whose author read
the proof of L7899 whole, confirms the reading with two corrections.

- *A factor is dropped.* At `q = 1` L7899 gives `R >= g_s X` for
  blocks that are not all equal, not `R >= X`. The weaker sentence
  gives only `D >= X / delta` in the letters of the lemma, which need
  not reach `2 Y / g`. With the factor it does. The spread R is
  `delta` times the difference between the greatest and the least
  `c_t`, and `delta` divides `g_s`. So `D >= R / delta >= R / g_s`,
  which is at least X.
- *The setting is narrower.* L7899 is stated for blocks that begin
  with the letter 1. Lemma B+ takes any blocks of one cell. The two
  agree when every block begins with 1.

**From blocks that begin with 1 to any blocks.** Two write-ups bear on
this step.

The author of the later note read the proof of L7899 and found that
its steps do not use that the blocks begin with 1, so that the same
proof should give the statement for any blocks. That extension was
read, not written: the note says so, and asks that the sentence on
cycles either be kept to blocks that begin with 1 or be checked.

The second reader of Lemma B+ gives a direct argument for any blocks.
It is this. Let w be as in the lemma, with `K_1 >= 1` and blocks not
all equal, and suppose that `Delta` divides `rho(w)`. Let `u_t` be the
state at the start of the block `v_t`. It is a positive integer, and
the indices t are read modulo g. The block `v_t` acts by
`u_(t+1) = (Y u_t + rho(v_t)) / X`. Put

    b_t = ((X - Y) u_t - r) / delta.

Substituting `rho(v_t) = r + delta c_t` gives

    X b_(t+1) = Y b_t + (X - Y) c_t.                                (1)

*Size.* By (1), `b_(t+1)` is a mean of `b_t` and `c_t` with the
positive weights `Y/X` and `1 - Y/X`. At an index where `b_(t+1)` is
the greatest of the `b`, this gives `b_(t+1) <= D`; at an index where
it is the least, `b_(t+1) >= 0`. So `0 <= b_t <= D` for every t.

*Integrality.* `delta b_t` is an integer, so only 2 and 3 can divide
the denominator of `b_t`. Suppose 2 does, at some t. In (1) the term
`Y b_t` then has the same negative exponent of 2 as `b_t`, and
`(X - Y) c_t` is an integer, so the exponent of 2 in `b_(t+1)` is
that of `b_t` minus `n_1`. It then falls at every later step, which a
periodic sequence cannot do. Suppose 3 divides the denominator of
`b_(t+1)`. Reading (1) as `Y b_t = X b_(t+1) - (X - Y) c_t`, the
exponent of 3 in `b_t` is that of `b_(t+1)` minus `K_1`, and it falls
at every earlier step. So every `b_t` is an integer.

*Rigidity.* (1) is `X (b_(t+1) - c_t) = Y (b_t - c_t)`. As X is prime
to Y, X divides `b_t - c_t`, and `|b_t - c_t| <= D`. If `D < X`, then
`b_t = c_t` for every t. Then `b_(t+1) = c_t` as well, so
`c_(t+1) = c_t`: all the `c_t` are equal, all the numerators are
equal, and all the blocks are equal. So `D >= X`.

The argument follows the proof of L7899, with `b_t` in the part of
the normalized boundary of L7899. Because `delta` has no prime factor
other than 2 and 3, `b_t` is an integer here.

**The conclusion.**

- A word made of blocks of one cell that are not all equal, if it is
  the word of a cycle of T in the positive integers, has `D >= X`.
  Then `g D >= 2 X > 2 Y`. So no such cycle lies in the range
  `g D < 2 Y`, which is the sentence of the first write-up.
- With the cutoff as corrected: a positive term needs
  `g D / 2 < X + Y < 2 X`, so `D < 4 X / g`. For `g >= 4` that
  contradicts `D >= X`. So for `g >= 4` every word on which Lemma B+
  gives a positive bound has `D < X`, where the direct argument
  already shows that it is not a cycle of T. For `g = 2` and `g = 3`
  a term can be positive with `D >= X`. This remark follows from the
  two bounds; it is in neither write-up.
- Equal blocks are not excluded. The word `1010` is the cycle
  `{1, 2}` read twice.
- For `q > 1` cycles of `T_q` do lie in the narrow range. The word
  `1001`, made of the blocks `10` and `01` with numerators 1 and 2,
  is the cycle of `T_7` through 11. Here `g D = 2` and `2 Y = 6`, and
  the lemma gives `q(w) >= 7`, which is the value.

**What the lemma leaves.** It says nothing of block words with
`D >= X` beyond the cases `g = 2` and `g = 3` above. It says nothing
of words of a cell with `gcd(n, K) > 1` that are not concatenations
of blocks of one cell. It says nothing of words of a coprime cell,
where no divisor `e > 1` exists. The first write-up lists the classes
beyond the lemma in much the same way, as those for which it has no
bound whose constants are free of the number of blocks, and
[[research/g0_cycles/uniform_gcd_cycle_exclusion/_index|the sketch of this folder says of its own results that they do not bound the number of blocks]].

**Reported tests.** The first write-up tested the divisibility and
the bound for the norm on 112,221 pairs of a word and a divisor e,
over the cells `(8, 5)`, `(13, 8)` and `(16, 10)` with g up to 12,
with `delta = 1` only. The second reader reports exact tests on 281
decompositions of census cycles into unequal blocks of one cell, and
8,790 tests of a divisor e with `alpha_e` not 0 on lists of blocks,
some for maps with `Delta < 0` and some for the multiplier 5. None
was rerun.

**Standing.** *Report, not derived here.* The lemma, the false
cutoff and the reading of L7899 are from one earlier write-up, which
no second reader had read and which read the statement of L7899 only.
The two corrections are from a later note; its extension of L7899 to
any blocks was read, not written. The cutoff as corrected and the
direct argument are from a second reader's reconstruction of the
lemma, which no one has read. The direct argument is given above in
full, and each step was followed as written here. That is not a
review. L7899 itself is at tier 0. Nothing here has a tier.

## A census of the cycles of `3x + q`

**What was computed.** For each of the 1,667 values `q <= 4999` prime
to 6, and each odd start up to `50000 q`, the orbit under `T_q` was
followed until it fell below its start, returned to it, or closed on
another cycle. The census lists the cycles found whose elements are
prime to q. For a cycle, K is the number of its odd elements, n the
number of its elements, s its least element, and `g = gcd(n, K)`. A
**circuit** is a maximal run of odd elements with the even elements
that follow it; m is the number of circuits, and R is the ratio of
the greatest to the least first element of a circuit. A cycle is
**above the scale** when `s >= q` and **below the scale** when
`s < q`. At `q = 1` every cycle is above the scale.

| Quantity | Reported value |
| --- | --- |
| Cycles with elements prime to q | 7,894 |
| Below the scale | 7,013 |
| Below the scale, the longest | `K = 1000`, `n = 1922`, 493 circuits, at `q = 3299` |
| Below the scale, greatest `K / log_2 q` | above 85.5 |
| Above the scale | 881, of which 880 have `q > 1` |
| Above the scale, greatest `K / log_2 q` | 14.35..., at `q = 439` with `K = 126` |
| Above the scale, greatest `K / sqrt(q)` | 7.61..., at `q = 29` with `K = 41` |
| Above the scale, greatest `K / q` | 3.4, at `q = 5` with `K = 17` |
| Above the scale, most circuits | 48 |
| Above the scale, greatest `log R / log(q m)` | 0.932, at `q = 439` with 48 circuits |
| All cycles, greatest `log R / log(q m)` | 1.329 |
| Greatest `s / q` | 517.0, at `q = 343` with `K = 94` and `n = 149` |
| Cycles with at least 92 circuits | 302, each with `s / q <= 0.22` |
| Above the scale and in the window | 119, in 14 cells |
| Of these 119, in coprime cells | 51 |
| Of these 119, with `R <= m^2` | 114 |
| Of these 119, saturated | 94 |
| Of these 119, greatest `n / (g log_2 q)` in coprime cells | 17.69..., at `q = 343` in the cell `(149, 94)` |
| Of these 119, greatest `n / (g log_2 q)` in the other cells | 6.44 |

A cycle is saturated when its word is, in the sense of the page on
the denominator floor. The figures 0.932, 1.329, 517.0 and 6.44, and
the bound 0.22, are as the write-ups print them. They could not be
recomputed for this page, so the direction of their rounding is not
checked.

**What the write-ups read in the table.**

- *The split at `s = q`.* Below the scale long cycles are common.
  Above it the cycles are few and short. At `q = 1` the condition
  `s >= q` is empty. So a proof of L526 by a method that treats every
  q alike has to fail on the 7,013 cycles below the scale: it must
  use `s >= q`.
- *The statement that the census tests.* (DF): there are explicit
  `a < 7.2 * 10^10` and C such that, for every `q >= 1` prime to 6,
  every cycle of `T_q` with elements prime to q and `s >= q` has at
  most `a q^C` odd elements. At `q = 1` it gives every cycle at most
  a odd elements, fewer than a nontrivial cycle has by the published
  floor. So (DF) would give L526. The census is consistent with
  `a = 8` and `C = 1/2`. The census write-up first proposed
  `K <= a (1 + log_2 q)^2`, which the census satisfies with
  `a = 1.55`; later write-ups report that form false on words built
  from several periods, and those reports are not filed here.
- *The constant of a floor in the window.* The cycle with `q = 343` in
  the cell `(149, 94)` has `g = 1`. So a floor
  `log_2 q(w) >= c n / g` on every primitive word in the window, with
  no logarithmic term, needs `c <= log_2(343) / 149`, and that number
  is below 0.0566.
  [[research/g0_cycles/integer_root_arithmetic/denominator_floor|The page on the denominator floor states that floor, DEN, with its logarithmic term]].
  The 119 cycles satisfy DEN with `c = 1/25` and no logarithmic term,
  and the second reader reports that they pass every test of DEN and
  of the form without the gcd at `c = 1/25` and `C = 4`, by
  comparisons of integer powers.
- *Flat cycles.* Of the 119 cycles above the scale in the window, 114
  have `R <= m^2`.

**Limits.** The census is complete only for least elements up to
`50000 q`: a cycle with `q <= 4999` and a larger least element is
missed. It finds the known cycles of `3x + 5`, with least elements
1, 19, 23, 187 and 347, and nine cycles of `3x + 13`. Above the scale
it holds no cycle with more than 48 circuits.

**In print.** A census of the primitive cycles of the maps `3x + d`
is in print. By an earlier write-up, which read search snippets only
and opened neither paper, Belaga and Mignotte (2006) list the
primitive cycles for `1 <= d <= 19999` and conjecture the lists
complete, and a later recomputation by Cox up to `d = 10000` found
cycles missing from their table. The library holds no page for the
2006 paper.
[[../library/belaga_mignotte_1998_embedding_3x1_in_3xd/_index|Its page for Belaga and Mignotte (1998), on the embedding of the `3x + 1` conjecture in the maps `3x + d`,]]
is for another paper. The census above was not compared with those
tables.

**Standing.** *Report, not derived here.* The census is data. It was
computed by a program that is not in the repository, and the figures
were not rerun. They are from two earlier write-ups; the count of 94
saturated cycles and the bound for c are from a second reader, who
rebuilt the 7,894 cycles from the list given to it. The three
quotients marked with `...` and the bound 85.5 were recomputed for
this page from the values of K, n and q in the table. Nothing here
has a tier.
