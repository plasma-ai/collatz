---
name: research/g0_cycles/binary_circuit_tower/valleys_and_cut_count
title: Valleys and the cut count of the binary circuit tower
desc: |
  For cycle words in the circuits 110 and 10: two valleys of a lap
  differ by a multiple of 24/q, so a primitive lap of two or more
  regular excursions is not an integer cycle; one word has few cuts
  near its least phase, and an integer cycle has margin below 2^(-38)
  given the verification below 2^68. A second reader judged the first
  to stand and the second to stand after a repair. At strict records
  the valley test has nothing to test.
tags: []
sources: []
created: 2026-12-04T03:11:29Z
updated: 2026-12-04T03:11:29Z
---

# Valleys and the cut count of the binary circuit tower

[[research/g0_cycles/binary_circuit_tower/_index|..]]

***

**This page reports two restrictions on an integer closure of a word
in the circuits `110` and `10`, each as a second reader wrote it out:
two valleys differ by a multiple of `24/q`, and one word has few cuts
near its least phase. The first stops at a lap that is one excursion
and at every strict record; the second stops at a steep single
excursion.**
[[research/g0_cycles/binary_circuit_tower/_index|The index page has the alphabet, the coordinates, the notation and displays (1) to (3)]].

## Valleys: two valleys differ by a multiple of 24/q

**Statement.** It is given in the form in which a second reader wrote
it out. Let a mixed word with `eta > 0` close on its lap, with reduced
denominator `q`.

- **(i)** For every two valleys `i` and `j`, the number
  `q (h_j - h_i)` is a multiple of 24. It is not zero when the word
  is primitive, and it can be zero when it is not. If the two cuts
  have the same string of letters after them, with `T_F` steps, and
  the same string before them, with `k_G` odd steps, then the product
  `2^(T_F) 3^(k_G)` divides `z_j - z_i`.
- **(ii)** Let `J` be an arc from a valley `i` to a valley `j` with
  `h_j > h_i` and `P_J < 1`. Then `q b_J > 24`. So a primitive lap
  that is cut at two or more valleys into contracting arcs `J` has
  `q max_J b_J > 24`, and it is not an integer cycle when every
  `b_J` is at most 24.
- **(iii)** Call an excursion **regular** when it is `s >= 1` climb
  blocks and then `t >= 1` descent pairs, in any orientations, with
  first letter A, last letter B and `u^s v^t < 1`. The counts `s` and
  `t` may change from one excursion to the next. Every primitive lap
  that is cut into two or more regular excursions has `q > 6`, so it
  is not an integer cycle. Neither the guard nor tallness is needed.
- **(iv)** There are guarded tall laps of this kind of every size. At
  the counts `(m, K, n) = (688, 1176, 1864)` the family described in
  the argument has `2^196` members, and none of them is an integer
  cycle.

**Argument.** (i) At a valley the letter after is A and the letter
before is B, so `z = -q mod 8` and `z = 0 mod 3`. So `z_j - z_i` is
divisible by 24. The phases of a primitive word are distinct, so the
difference is then not zero. For the general modulus, subtract the two
forward equations of the common string after the cuts, which puts
`2^(T_F)` into `z_j - z_i`, and the two backward equations of the
common string before them, which puts `3^(k_G)` into it.
[[theory/g0_cycles/L13519_cycle_repeat_separation/_index|L13519 (tier 0) has the same subtraction for the states of any word at two positions that share letters]].

(ii) For the arc `J`,

    24/q <= h_j - h_i = b_J - (1 - P_J) h_i < b_J.

The first inequality is (i) with `h_j > h_i`, and the last is strict
because `h_i > 0`. In a primitive lap the designated valleys have
distinct phases, and in a cyclic list of at least two distinct numbers
some step is an increase, whether or not the least cut is in the list.
That step is an arc to which the inequality applies.

(iii) A regular excursion is an arc between two valleys, and the
bounds of "The switched excursion" on the index page give

    b_J <= C_U v^t (u^s - 1) + (4/5)(1 - v^t) < C_U + 4/5 = 62496/16495 < 4.

So (ii) gives `24/q < 4`.

(iv) Put `rho = ln u/ln w`. It is irrational, since `u^i = w^j` is
impossible by unique factorisation. For infinitely many `s` there is
`t = ceil(rho s)` with `0 < -log2(u^s v^t) < 1/8`, because the
fractional parts of `s rho` are dense. Two excursions with these
counts make a word with margin below `1/4`. In each climb let every
block be `AAABA` or `AABAA`, except that two consecutive blocks inside
the first climb are `BAAAA` and `AAAAB`. Let every descent pair be
free, except the last pair of each descent, which is `AB`. The two
special blocks give a run of eight letters A between two letters B.
The other joins of climb blocks give runs of at most five, the
descents give runs of at most two, and the ends of the flanks give no
second run of eight. So the word has exactly one run of eight letters
A. It is therefore primitive, and for a fixed position of the two
special blocks the `2^((2s - 2) + 2(t - 1))` choices give different
cyclic words. A climb multiplies the phase by at least `u^s`, so (1)
gives `H >= s log2 u - eta`, while `m = 2(5s + 2t)` is of the order
of `s`: the words are tall.

The counts `s = 48`, `t = 52` give `a = 488`, `b = 200` and
`(m, K, n) = (688, 1176, 1864)`, with 94 free climb blocks and 102
free descent pairs. The exact comparisons `3^K < 2^n`,
`2^(4n) < 2 * 3^(4K)`, `19683^48 > 2^10 * 16384^48` and `9^3 > 688`
give the guard and `H > m^(1/3)` for all `2^196` orders. Their
exclusion is (iii); no order is tested by itself. Each of them still
closes on a rational lap. For the member whose first climb is
`(AAABA)^24 BAAAA AAAAB (AAABA)^22`, whose second climb is
`(AAABA)^48` and whose descents are both `(AB)^52`, the second reader
reports the reduced denominator `(2^1864 - 3^1176)/5`.

**Where the hypotheses matter.** Two examples of the second reader.
The word `ABABB` has two valleys, with phases `531/1909` and
`627/1909`. Their difference times `q` is 96, and the difference
itself is below 1: the spacing is `24/q`, not 24. The word `ABAB` is
not primitive, its two valleys have the same phase, and the arc `AB`
between them has `q b_J = 15/32`: the strict bound of (ii) needs two
different phases.

**Standing.** *Report, not derived here.* A second reader judged that
this statement and its argument stand, and wrote the statement out in
the form given above. That reader reports exact checks by a program of
its own: on every primitive mixed word of at most 18 letters with
`Delta > 0`, which are 29671 laps with 500430 cuts, the divisor of (i)
for every pair of cuts and the bound of (ii) for every increasing
contracting arc between valleys; a lap of 15208 letters made of two
unequal regular excursions; and, by a count, the single run of eight
letters A in all `2^196` orders. The programs of the write-up and of
the second reader are not in the repository, and no rerun is on file.
That reading is not a filed review, so it gives no tier. The argument
uses no outside statement.

**What it does not give.** Nothing for a lap that is one excursion:
its one designated valley is compared with itself, and (i) allows the
difference 0. Nothing at the strict records either; see "Strict
records leave the valley test empty" below.

## Cut count: one word has few cuts near its minimum

**Statement.** It is given in the form in which a second reader wrote
it out, after a repair that the standing paragraph describes. Let
`delta` be the positive root of `2^(-2 delta) + 2^(-3 delta) = 1`,
which is `0.4056852...`, and put

    C_0 = 2^(3 delta),    C_1 = 2^(4 delta)/(9 (1 - 2^(delta - 1))).

Put also `theta = log_3 2`, which is `0.6309297...`, and

    p = (2 - alpha)/(alpha - 1),    d = H_2(p)/(2 + p),    c_p = (log2 p + 3d)/(2 alpha - 3),    C_eta = 16 * 2^theta/(9 ln 2),

with `H_2` the binary entropy. Here `d` is `0.3208518...`, and the
exponent `d/theta` is `0.5085381...`.

Let a primitive mixed word with `eta > 0` close on its lap, with
reduced denominator `q`. Root it at its least phase, and for a real
`D >= 0` let `N(D)` be the number of cuts `i` with `sigma_i <= D`.

- **(i)** For every real `X >= 1`, at most `C_0 X^delta` cuts of the
  word have `z_i <= X`.
- **(ii)** The margin has `Lambda <= C_1 q^delta h_0^(delta - 1)`, and
  the denominator satisfies inequality (4) below. Parts (i) and (ii)
  need only `eta > 0`.
- **(iii)** If the word is guarded, the count satisfies inequality
  (4a) below, whose exponent is `d/theta`.
- **(iv)** Fix an integer `q >= 1` and a real `X >= 1`. The margins
  of all the primitive mixed guarded laps with denominator `q` and
  `q h_0 >= X`, each lap counted once, sum to at most
  `C_eta q X^(-theta)`, a bound that holds for every such `X`.
- **(v)** Given the verification below `2^68`, every nontrivial
  integer cycle whose word over its least period is in this alphabet
  has `0 < eta < 2^(-38)`.

The two inequalities are

    q >= (Lambda/C_1) (N(D)/C_0)^((1 - delta)/delta) 2^(-(1 - delta)(D + eta)),    (4)

    N(D) <= 2^(3d + (d + c_p)(D + 1/4) + c_p) (C_eta q/eta)^(d/theta).    (4a)

For a guarded word, (4) solved for the count reads
`N(D) <= B_1 (q/eta)^(delta/(1 - delta))`, with
`B_1 = C_0 2^(delta (D + 1/4)) (C_1/ln 2)^(delta/(1 - delta))`. Its
exponent `delta/(1 - delta)` is `0.6826100...`, so (4a) has the
smaller exponent. Write (4a) as `N(D) <= B_2 (q/eta)^(d/theta)`. Both
`B_1` and `B_2` depend on `D`.

**Argument for (i).** The `z_i` are distinct positive integers. Put
`k_0 = ceil(log2 X)`. Stop every possible forward string of letters at
its first cut with at least `k_0` steps, the empty string when
`k_0 = 0`; a stopped string has at most `k_0 + 2` steps. Give a letter
A the weight `2^(-3 delta)` and a letter B the weight
`2^(-2 delta)`. By the choice of `delta` the weights of the stopped
strings sum to 1, and each is at least `2^(-delta (k_0 + 2))`, so
there are at most `2^(delta (k_0 + 2))` stopped strings, which is at
most `C_0 X^delta`. A stopped string with `T` steps fixes `z` modulo
`2^T`, and `2^T >= X`, so it holds at most one integer of `[1, X]`.
Each cut with `z_i <= X` lies in the stopped string that begins its
own future, and no two cuts have the same `z_i`.

**Argument for (ii).** By (i), at most `C_0 (2^(j+1) q h_0)^delta`
cuts have `2^j h_0 <= h_i < 2^(j+1) h_0`. A letter A at such a cut adds
less than `1/(9 * 2^j h_0)` to the sum (1) for `Lambda`. Summing the
geometric series over `j >= 0`, whose ratio is `2^(delta - 1)`,

    Lambda <= C_1 q^delta h_0^(delta - 1),    so    q h_0 <= (C_1 q/Lambda)^(1/(1 - delta)).

By (1) every cut counted by `N(D)` has `z_i <= q h_0 2^(D + eta)`, so
(i) gives `N(D) <= C_0 (q h_0 2^(D + eta))^delta`. Putting in the
bound for `q h_0` gives (4).

**Argument for (iv).** Take every phase `z` of every lap of the
statement. Two different laps with one `q` have no `z` in common: the
two forward tests exclude each other, so a `z` has one successor.
From `z` read the letters forward, and stop at the first cut where the
number `T` of steps read is at least `ceil(log2 z)`. Let `k` be the
number of odd steps read. Then

    2^(T - 3) < z <= 2^T,    X <= z_end <= 2 * 3^k.

The string read is shorter than four laps, because the formula for
`S` gives `z <= m 2^(2n)`. So, by the guard, the upper bound for
`z_end` is the correction bound below 2, with `z <= 2^T`. The lower
bound is where the lap enters: `z_end` is a phase of the same closed
lap, so it is at least `z_min`, which is at least `X`. A stopped
string holds at most one phase, since it fixes `z` modulo `2^T` and
`0 < z <= 2^T`. Let `r_k` be the sum of `2^(-j)` over the strings of
`j` letters with `k` odd steps. Then `r_0 = 1` and
`r_k = (r_(k-1) + r_(k-2))/2`, so `r_k <= 1`; and a string of `j`
letters with `k` odd steps has `T = k + j` steps. Put
`k_1 = max(0, ceil(log_3(X/2)))`. Summing `1/z < 8 * 2^(-T)` over the
stopped strings, which all have `2 * 3^k >= X`, gives

    sum of 1/z <= 8 sum over k >= k_1 of 2^(-k) r_k <= 16 * 2^(-k_1) <= 16 (2/X)^theta.

By (1), `eta ln 2 <= (q/9) sum of 1/z` over the phases of one lap.
Summing over the laps gives (iv). The bound holds for every finite
set of laps, so it holds for all of them. For one lap, with
`X = z_min`, it gives `eta <= C_eta q z_min^(-theta)`.

**Argument for (iii).** A letter A has height `2 alpha - 3 > 0` and a
letter B has height `alpha - 2 < 0`. With the `p` of the statement the
height has mean zero when A has probability `p` and B has probability
`1 - p`, and `1/2 < p < 1`. A string with `T` steps and height `sigma`
then has probability `2^(-d T + c_p sigma)`: check it on the two
letters. The number `c_p` is positive, because `log2 p + 3d` equals
`(1 - p) log2(p^2/(1 - p)^3)/(2 + p)`. The strings stopped at their
first cut with at least `T_0` steps have between `T_0` and `T_0 + 2`
steps, and their probabilities sum to at most 1. So at most
`2^(d (T_0 + 2) + c_p D')` of them have height at least `-D'`. By (1)
the cuts of one lap with `sigma_i <= D` have
`z_i <= 2^(D + eta) z_min`. Stop the futures of all of them at one
common `T_0`, the least integer that is at least the logarithm of the
largest of these `z_i`; this is also shorter than four laps. Each
stopped string ends at a phase of the lap, which is at least `z_min`,
so its height is at least `-D - eta - 1`; and it holds at most one of
the cuts. Hence

    N(D) <= 2^(3d + (d + c_p)(D + eta) + c_p) z_min^d.

With `z_min <= (C_eta q/eta)^(1/theta)` from (iv), and `eta < 1/4`,
this is (4a).

**Argument for (v).** For an integer cycle `q = 1`, and the
verification gives a least state of at least `2^68`, so
`h_0 >= (2^68 - 1)/6 > 2^65`. The bound for `Lambda` in (ii) gives
`eta <= (C_1/ln 2) h_0^(delta - 1)`. The constants are bounded by
exact comparisons: `2^delta` is the root of `y^3 = y + 1` and is below
`53/40`, which is below `2^(13/32)`; hence `2^(4 delta) < 4929/1600`
and `9 (1 - 2^(delta - 1)) > 243/80`; with `ln 2 > 56/81` this gives
`C_1/ln 2 < 3/2`; and `3^32 < 2^51` gives
`(3/2) 2^(-65 * 19/32) < 2^(-38)`.

**A sharper margin, added by the second reader.** On the same
hypothesis L13496 gives the guard, so (iv) applies to an integer cycle
with `q = 1` and `X = h_0`. There `h_0/2 > 2^64 > 3^40`, so
`k_1 >= 41`, and the argument for (iv) gives
`eta <= 16 * 2^(-41)/(9 ln 2)`, which is below `2^(-39)`.

**What follows for an integer cycle.** Take `q = 1`, and fix `c > 0`
and `D >= 0`. A guarded integral lap with `eta >= c/m` has
`N(D) < m^(3/4)` once `m` is large, by (4), and `N(D) < m^0.51` once
`m` is large, by (4a). The second reader gives the size: each holds
for `m > (B c^(-E))^(1/(y - E))`, with `(y, E, B)` equal to
`(3/4, delta/(1 - delta), B_1)` for the first and to
`(0.51, d/theta, B_2)` for the second.

**Where the hypotheses matter.** Examples of the second reader.

- The factor `q`. The word `A B^3` has four cuts with `h < 1`, with
  numerators 27, 64, 48 and 36 over 269. Counting `h` in the place of
  `z = q h` would break the step "one integer for each residue".
- Primitivity. The word `(AB)^8` has sixteen cuts with `z <= 4`.
- Integrality in (v). The primitive word `AB` has `q = 5` and
  `eta = log2(32/27)`, which is above `1/8`. Nothing is claimed for
  the margin of a rational lap.
- The guard in (iii) and (iv). On the word `A B^4`, with `q = 1319`,
  the string stopped from `z = 108` has `T = 7`, `k = 4` and ends at
  192, which is above `2 * 3^4`.
- `N(D)` counts cuts of negative height too. On the guarded word
  `AABAAAABB` the prefix `AAB` has multiplier `3^5/2^8`, below 1,
  while `z` rises from 8690859 to 8733291. The count `N(0)`
  includes that cut.

**Standing.** *Report, not derived here.* A second reader judged that
the arguments are correct and that the statement stands as given
above, which is that reader's wording after one repair. The repair is
to part (iii). A summary of it had the exponent cut down to four
decimals. The argument gives the exponent `d/theta`, which is
`0.5085381...`, and nothing below it; as `q/eta` is above 1 and
unbounded, no change of the constant makes up for a smaller exponent.
So the exponent is stated exactly, and a decimal put in its place
must not be below it. That reader also wrote
out the constants of (4a) and of (iv), which the write-up had left
implicit, noted that the constant of (4a) depends on `D`, and noted
that parts (i) and (ii) need only `eta > 0` while (iii) and (iv) need
the guard. Part (v) stands as the write-up has it. Parts (i), (ii)
and (v) are from one write-up and parts (iii) and (iv) from a later
one. The second reader reports exact checks by a program of its own:
the bound (i) at every integer `X`, on the 29671 laps named under the
valleys; and on the 717 guarded ones, 11489 stopped strings over 15
denominators, and the sums of (iv). Neither program is in the
repository, and no rerun is on file. That reading is not a filed
review, so it gives no tier. Parts (i) to (iv) use no outside
statement. Part (v) uses the verification below `2^68`, and the
sharper margin also uses the guard of L13496 on the same hypothesis.

**What the second reader did not certify.** That the exponent
`d/theta` is the best possible; a constant in (4a) that does not
depend on `D`; any bound on the margin of a rational lap.

**What it does not give.** Tallness gives no lower bound for `N(D)`. A
steep single excursion has a bounded `N(D)` at each fixed `D`, and
then (4) and (4a) say nothing. The later write-up also gives two
constructions of ordinary integers on open paths that pass the tests
of the stopping argument; they show what the argument cannot see
without the closure of the lap. The second reader replayed instances
of them. They are not restated here.

## Strict records leave the valley test empty

**Statement.** Let `K` be a strict record and `n = ceil(alpha K)`.

- **(i)** No order of the letters can be cut into two or more
  contracting arcs, and from the minimising cut no proper nonempty
  prefix is contracting. More generally, no proper arc between two
  valleys is both contracting and increasing. So part (ii) of the
  valley statement has no arc to test. A contracting arc between two
  valleys can be decreasing, and then (ii) says nothing.
- **(ii)** The minimising cut is the only cut from which every proper
  nonempty prefix has `P_J > 1`.
- **(iii)** Every order of the letters is primitive and closes on a
  positive rational lap. An order that contains `floor(sqrt(K))`
  consecutive climb blocks, with its other letters in any order, has
  `H >= floor(sqrt(K)) log2 u - eta_K`. So tall primitive rational
  laps exist at these counts with most of the word arbitrary.

**Argument.** (i) A contracting arc `J` has `T_J - alpha k_J > 0`.
As `T_J` is an integer, this margin is at least `eta_(k_J)`. If the
lap is cut into two or more contracting arcs, their margins add up to
`eta_K`, so one arc has a margin below `eta_K` with `0 < k_J < K`,
against the record. For a prefix from the minimising cut to a cut `i`,
(1) gives `sigma_i >= -eta_K`, that is `T_i - alpha k_i <= eta_K`. If
the prefix were contracting, its margin would be positive and at most
`eta_K` with `0 < k_i < K`; equality is impossible because `alpha` is
irrational; so the record is contradicted again. The same holds for
any proper arc `J` from a valley `i` to a valley `j` with
`h_j > h_i`: the corrections on it multiply to at most `2^(eta_K)`,
so `P_J >= 2^(-eta_K)`, and a contracting `J` would have a positive
margin at most `eta_K`. A decreasing example of the second reader: at
the record `(K, n) = (17, 27)`, in the word `A^5 B A B A B`, one arc
`AB` takes `z = 112090251` down to `95052171`, with `q = 5077565`.

(ii) If two cuts had the property, the two arcs between them would
both have `P_J > 1`, and their product is `lambda < 1`.

(iii) Primitivity is `gcd(K, n) = 1`. The climb blocks multiply the
phase by at least `u` each, and (1) turns this into the height.

One write-up adds that the difficulty is in the method and not in one
word: with everything fixed except one exchange of two adjacent
letters inside a climb block, both orders are tall, and by the unit
flip of [[research/g0_cycles/binary_circuit_tower/exact_checks_and_further_statements|the page of exact checks and further statements, where a flip of one pair changes `S` by a unit]], at least one of them has `q > 1` when `Delta > 1`.

**Standing.** *Report, not derived here.* Two of the write-ups give
this argument; the second repeats the first with the same steps. The
second reader of the valley statement restated parts (i) and (ii)
with their arguments, as the place where that statement stops, and
added the remark on increasing arcs and the example. Its verdict was
on the valley statement and the cut count; it gave none on this
section. No second reader has read part (iii). The argument uses
no outside statement.

**What it leaves.** At the strict records the valley test is silent
for every order. The column statement, on [[research/g0_cycles/binary_circuit_tower/columns_and_descent|the page that has the columns and the descent lemma]], still applies there, to the
padded excursions with constant column sums. The cut count says
nothing for the single excursions there, which have a bounded `N(D)`.
