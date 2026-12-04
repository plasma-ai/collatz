---
name: research/g0_cycles/binary_circuit_tower
title: The binary circuit tower
desc: |
  Cycle words made of the two circuits 110 and 10. Reports, with their
  arguments, of what restricts an integer closure for every order of
  the letters (valley spacing, low cuts, column sums, phase
  predictions, sparse odd-step counts, exact checks), of where each
  method stops, and of the case they all leave, one irregular
  excursion. A second reader judged the first two to stand, one after
  a repair; no second reader has read the others.
tags: []
sources: []
created: 2026-12-04T02:00:48Z
updated: 2026-12-04T03:14:11Z
---

# The binary circuit tower

[[research/g0_cycles/_index|..]]

[[research/g0_cycles/binary_circuit_tower/columns_and_descent|columns_and_descent]]: For the single switched excursion of the circuits 110 and 10:
constant column sums on a flank force a large denominator, also with
one defective column or a fixed number of intervals of change, by
Rhin's inequality and the Subspace theorem, with thresholds that are
not effective; the descent lemma is equivalent to the exclusion; a
conjecture on two paths from one integer would suffice. No second
reader has read these arguments.

[[research/g0_cycles/binary_circuit_tower/exact_checks_and_further_statements|exact_checks_and_further_statements]]: Computed exact checks for cycle words in the circuits 110 and 10 (no
order closes at (K, n) = (306, 485); no single switched excursion at
two strict records), given as reported with no rerun on file, and
further statements that the other pages use: the unit flip, the
divisor identity at coprime counts, masks on one flank, the grouped
word, and the second cycle of L2926.

[[research/g0_cycles/binary_circuit_tower/filters_and_counts|filters_and_counts]]: For primitive guarded words in the circuits 110 and 10: the letters
near a cut give a rational prediction of the phase, and either it is
the phase or the denominator is exponentially large; an interval of
odd-step counts holds few counts of guarded integer cycles. No
disagreement of a prediction is shown and no count is excluded. No
second reader has judged these arguments.

[[research/g0_cycles/binary_circuit_tower/limits_of_later_methods|limits_of_later_methods]]: Four limits of the later methods for cycle words in the circuits 110
and 10: words that are not integral pass the size test on every pair
of cuts; signed certificates need many shifts; one integer candidate
is bracketed by closed rational words; digit streams of full rank
defeat the test by further digits. No second reader has read them,
and they exclude nothing.

[[research/g0_cycles/binary_circuit_tower/valleys_and_cut_count|valleys_and_cut_count]]: For cycle words in the circuits 110 and 10: two valleys of a lap
differ by a multiple of 24/q, so a primitive lap of two or more
regular excursions is not an integer cycle; one word has few cuts
near its least phase, and an integer cycle has margin below 2^(-38)
given the verification below 2^68. A second reader judged the first
to stand and the second to stand after a repair. At strict records
the valley test has nothing to test.

***

**For the cycle words made of the two circuits `110` and `10`, this
page reports what restricts an integer closure for every order of the
letters, where each method stops, and the one case that all of them
leave. Every statement is a report. A second reader judged that the
first two, on the valleys and on the count of low cuts, stand, the
second after a repair; no second reader has read the other arguments.
No cycle is excluded outside the families named.**

The target is
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526, that the shortcut map has no nontrivial positive cycle]],
which is open. A cycle whose circuits are all `110` or `10` is a cycle
whose exponent word has the letters 1 and 2 and no two consecutive
ones.
[[theory/g0_cycles/L2926_isolated_one_block_descent/_index|L2926 (tier 0) turns such a cycle into a second cycle with a smaller least element]],
and says that this does not exclude the first one.
[[research/g0_cycles/dyadic_hole_lifting/reset_height/bounded_runs/_index|The page on bounded runs treats the same alphabet with the blocks `AAAB` and `AAB`, in the coordinate `(x + 5)/6`, and records the direct exclusion for the whole alphabet as a gap]]:
[[theory/g0_cycles/L2925_grouped_block_cycle_exclusion/_index|L2925 (tier 0) excludes the grouped words of those two blocks]],
and a switched rational word there shows that the grouped argument
does not extend. The corpus has no proof that no positive cycle is
made of these two circuits. The statements below are restricted cases
of L526 for this alphabet, each by a different mechanism, with a
statement of what each mechanism cannot reach.

**Why "tower".** Root a word at its least state. Its homogeneous
height `H`, defined below, is the largest logarithm of a product of the
multipliers `9/8` and `3/4` along a prefix, and the largest run start
of the cycle is at least `2^H` times the least. So a word with large
`H` is a tower in the sense of
[[research/g0_cycles/sdw_ceiling_anatomy_l116/doors/tower_kill/_index|the door that asks whether an integer cycle can have a large spread of minima]].
That door records that a bound must use the closure divisibility.
Every argument on these pages uses it, in the form `Delta | S` of the
notation below.
[[research/g0_cycles/sdw_ceiling_anatomy_l116/doors/tower_kill/rational_towers_and_integer_join/_index|A page beside that door reports rational towers for general circuits, a reduction of the kill to one candidate integer, and for words in these two circuits with height at least `m^(1/3)` the proposal that `Delta` does not divide the least `S`]].

**Where it comes from.** Everything here comes from four working
write-ups that are not in the repository. The pages below restate each
argument so that its steps can be followed there, and say where they
compress a routine step. Where two write-ups state one result with
different constants, the pages give both and say which is the later.
The exact computations are given as reported: their programs are not
in the repository, and no rerun is on file. A second reader went
through the first two mechanisms and wrote their statements out. The
first page gives those two in that reader's form, and its report is not in
the repository either.

## The alphabet and the coordinates

### Circuits, words and counts

`T` is the shortcut map on the positive integers: `T(x) = x/2` for
even x and `T(x) = (3x + 1)/2` for odd x. As on
[[theory/g0_cycles/L13510_no_cycle_with_at_most_98_circuits/_index|L13510 (tier 0), which states the definitions]],
a circuit is a maximal run of odd terms with the even terms after it.
Write the parity of a term as a letter, 1 for odd. The two circuits of
these pages are

    A = 110,    B = 10.

A **word** is a cyclic sequence of `m` letters A and B, with `a`
letters A and `b` letters B. It has

    m = a + b,    K = 2a + b,    n = 3a + 2b,

where `K` is its number of odd steps and `n` its number of steps. Put
`alpha = log2 3`. The **margin** of the word is `eta = n - alpha K`,
and

    Delta = 2^n - 3^K,    lambda = 3^K/2^n = 2^(-eta),    Lambda = eta ln 2.

A word is **mixed** when both letters occur, and **primitive** when
no rotation by fewer than `m` letters fixes it. A word of letters B
alone is the trivial cycle, and a word of letters A alone closes on
the negative state `-5`. A mixed integer cycle has `eta > 0`, because
`2^n/3^K` is the product of the factors `1 + 1/(3x)` over its odd
terms. Every word on these pages is mixed and has `eta > 0`; such a
word closes on exactly one positive rational cycle, described below.
A **cut** is the boundary between two consecutive
letters; cut `i` stands before letter `i`, and the indices are cyclic.
An **order of the letters** is a word with given `a` and `b`.

A word is **guarded** when `0 < eta < 1/4`. This is the window of
[[theory/g0_cycles/L13520_saturated_words_below_linear_denominator_floor/_index|L13520 (tier 0), which builds rational cycles in that window with small denominators]].
[[theory/g0_cycles/L13496_collective_cycle_margin/_index|L13496 (tier 1) shows that every nontrivial cycle has margin below 1/4, given the published verification below `2^68`]].
So, on that hypothesis, the word of every nontrivial cycle in this
alphabet is guarded, and `n = ceil(alpha K)`.

### The coordinate h and the closure

At a cut the state `x` of a cycle is odd, and it is `(3y + 1)/4` for
the odd state `y` two steps earlier, so `x = 1 mod 6`. The coordinate
of these pages is

    h = (x - 1)/6.

In it the two letters act by

    A(h) = (9h + 1)/8,    B(h) = 3h/4.

Root the word at a cut. For letter `i` let `T_i` and `k_i` be the
numbers of steps and of odd steps in the letters before it. Composing
the letters gives

    2^n h_end = 3^K h_start + S,    S = sum over the letters i equal to A of 2^(T_i) 3^(K - k_i - 2).

The word closes at `h = S/Delta`, which is positive. Doing this at
every cut gives the **phases** `h_0, ..., h_(m-1)`, with
`h_i = S_i/Delta`. Across a letter with `(p, r, c) = (9, 8, 1)` for A
and `(3, 4, 0)` for B,

    r S_(i+1) = p S_i + c Delta.

As 2 and 3 are units modulo `Delta`, the number `gcd(Delta, S_i)` is
the same at every cut. The **reduced denominator** is

    q = Delta / gcd(Delta, S),

and the numbers `z_i = q h_i` are positive integers. In the notation
of
[[theory/g0_cycles/L13519_cycle_repeat_separation/_index|L13519 (tier 0), which treats the rational cycle of any word]],
the states at the cuts are `x_i = 1 + 6 h_i`, with `rho = Delta + 6 S`
and the same `q`, since `Delta` is prime to 6.

A **lap** is one period of a closed word with its phases. It is the
positive rational cycle on which the word says which branch is taken.
The lap is **integral** when `q = 1`.

**An integral lap is an integer cycle, and conversely.** In the 2-adic
integers, go back from the odd state `1 + 6 h_(i+1)` by `y -> 2y` at a
letter 0 and `y -> (2y - 1)/3` at a letter 1. Each step back has the
parity that the word names, and the composition is the affine map of
the letter, so it arrives at `1 + 6 h_i`. So the rational phases have
the parities of the word, and when `q = 1` the orbit runs on positive
integers and closes. Conversely an integer cycle with this word has
`Delta (x - 1) = 6 S` at each cut, and `gcd(Delta, 6) = 1` gives
`q = 1`. Two cuts with equal phases have the same future, so the
phases of a primitive word are distinct. A mixed integral lap is a
nontrivial cycle.

**The residues at a cut.** A letter A after the cut needs
`z = -q mod 8`, and a letter B after it needs `z = 0 mod 4`. A letter
A before the cut needs `z = -q mod 9`, and a letter B before it needs
`z = 0 mod 3`. On an integral lap these read `h = -1 mod 8`,
`h = 0 mod 4`, `h = -1 mod 9` and `h = 0 mod 3`. The two forward tests
exclude each other, and so do the two backward tests. So a positive
integer `h` has at most one next letter and at most one previous
letter: forward it goes to `(9h + 1)/8` or `3h/4`, backward to
`(8h - 1)/9` or `4h/3`. The write-ups call this **decoding** `h`
forward and backward.

More generally, for a fixed `q`, a forward string of letters with `T`
steps and `k` odd steps satisfies `2^T z_end = 3^k z + q S_string`, so
it fixes `z` modulo `2^T`. A backward string with `k` odd steps fixes
`z` modulo `3^k`.

### Heights and the correction product

Root the word at the cut of least phase `h_0`, the **minimising cut**.
The **homogeneous height** of cut `i` is

    sigma_i = alpha k_i - T_i,

the binary logarithm of the product of the multipliers `9/8` and `3/4`
of the letters before it. Put `H = max_i sigma_i`. The word is **tall**
when `H >= m^(1/3)`.

Across a letter A at phase `h` the true multiplier is
`(9/8)(1 + 1/(9h))`, and across a letter B it is `3/4`. Around the lap
the corrections `1 + 1/(9h)` multiply to `2^eta`. Hence

    Lambda = sum over the letters i equal to A of ln(1 + 1/(9 h_i)),    2^(sigma_i) <= h_i/h_0 <= 2^(sigma_i + eta).    (1)

Three consequences are used throughout.

- The least phase is small when the margin is not: `Lambda < a/(9 h_0)`
  and `a <= K/2`, so `h_0 < K/(18 Lambda)`.
- A letter A raises a positive phase and a letter B lowers it, so the
  minimising cut has B before it and A after it. It also carries the
  least state of the whole cycle, since the states rise along an odd
  run and the even step after it comes down to the next cut.
- From any cut, a prefix of at most four laps has total correction at
  most `2^(4 eta)`, which is below 2 for a guarded word.

### Valleys, arcs and excursions

A **valley** is a cut with B before it and A after it, written `B|A`.
An **arc** `J` is a stretch of consecutive letters between two cuts.
With `k_J` odd steps and `T_J` steps it acts by

    h' = P_J h + b_J,    P_J = 3^(k_J)/2^(T_J),    b_J >= 0.

The arc is **contracting** when `P_J < 1`; a nonempty arc never has
`P_J = 1`. Carrying the constant of each letter A to the end of the
arc gives

    b_J = (P_J/9) sum over the letters A of J of 2^(-sigma),    (2)

with `sigma` the homogeneous height of the cut before that letter,
counted from the entrance of the arc. An **excursion** is an arc from a
valley to a valley: the phase climbs and comes back down.

### The switched excursion

Two kinds of block are used.

- A **climb block** is one of the five arrangements of the letters
  `AAAAB`. It acts by `h -> (19683 h + c)/16384`, with `c` equal to
  9860, 9131, 8483, 7907 or 7395 when zero, one, two, three or four
  letters A stand before the B.
- A **descent pair** is `AB` or `BA`, read in time order. It acts by
  `h -> (27 h + d)/32`, with `d = 3` for `AB` and `d = 4` for `BA`.
  Read backward it is `y -> (32 y - d)/27`.

Put

    u = 19683/16384,    v = 27/32,    w = 32/27,    C_U = 9860/3299,

so that `u > 1 > v`. The choice of arrangement inside a block is its
**orientation**, and a word is **switched** when the orientations are
free. A climb block sends `h` to at most `u (h + C_U) - C_U`. A descent
pair sends `h` to `v h + d/32`, and `d/32` lies between `(3/5)(1 - v)`
and `(4/5)(1 - v)`.

The **single switched excursion** with counts `(s, t)` is the word
that, from a **designated cut**, has `s >= 1` climb blocks and then
`t >= 1` descent pairs. It has

    m = 5s + 2t,    K = 9s + 3t,    n = 14s + 5t,    lambda = u^s v^t.

The cut between the climb and the descent is the **crest**. The phase
`h_*` at the designated cut satisfies `(1 - lambda) h_* = b` with `b`
the constant of the whole lap, and summing two geometric series gives

    (3/5)(1 - v^t) <= b <= C_U v^t (u^s - 1) + (4/5)(1 - v^t) < C_U lambda + 4/5 < 4.

So

    h_* < 4/(1 - lambda),    (3)

whichever cut minimises. If the word is guarded and `t >= 3`, then
`lambda > 4/5` and `v^3 < 2/3` give `h_* > 1`. From an integer at the
designated cut, each climb block has at most one integral orientation,
because the five values of `c` differ modulo 16384, and each backward
pair has at most one, because 3 and 4 differ modulo 27.

A **padded** excursion has `e` further letters A at the crest, with
`e` equal to 0, 1 or 2. Then `lambda = u^s (9/8)^e v^t`, and (3) holds
as before, because `A(h) = (9/8)(h + 1) - 1` is at most
`(9/8)(h + C_U) - C_U`.

### Strict records

Put `eta_K = ceil(alpha K) - alpha K`. The count `K` is a **strict
record** when `eta_K < eta_k` for every `1 <= k < K`. There are
infinitely many, and `eta_K` tends to 0 along them, since `alpha` is
irrational. At a record the counts are

    n = ceil(alpha K),    a = 2K - n,    b = 2n - 3K,

and both `a` and `b` grow linearly with `K`. At a record
`gcd(K, n) = 1`, since a common divisor `g > 1` would give the margin
`eta_K/g` at the count `K/g`. So every order of the letters at a
record is primitive.

### The outside statements used

- **Rhin's inequality.**
  [[../library/rhin_1987_pade_effective_measures/proposition|Rhin's Proposition gives an explicit lower bound for a linear form in 1, ln 2 and ln 3]]:
  the form is at least `H^(-13.3)` in absolute value when the larger
  of the two coefficients of the logarithms is `H >= 2`. Here it gives
  `Lambda >= n^(-13.3)`, hence `1 - lambda >= n^(-13.3)/2` for a
  guarded word, and `h_0 < K n^(13.3)/18`. The bound is explicit and
  has no threshold. The library records that the statement was checked
  and that its proof was not verified.
  [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1) derives the corpus's irrationality measure from the same Proposition]];
  the write-ups use the Proposition itself.
- **The Subspace theorem.**
  [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|The finite-place rational Subspace theorem confines the integer points with a small product of linear forms to finitely many proper subspaces]].
  It gives no bound for those subspaces, so every threshold that
  comes from it is not effective.
- **The verification below `2^68`.**
  [[../library/barina_2020_convergence_verification/historical_verification_scope|A published computation reports that every positive integer below `2^68` reaches 1]].
  It is the hypothesis of L13496 for the guard.
- **A sharper two-logarithm bound.**
  [[../library/wu_wang_2014_irrationality_measure_log3/_index|Theorem 1 of Wu and Wang bounds the same linear form below by `H^(-4.1163051 - eps)` for `H` above a threshold]].
  The threshold is effectively computable and is not stated. This
  page writes `kappa = 4.1163051` for the exponent.

## What is reported, and where each method stops

There are six mechanisms. Each section of the pages gives the statement, the
argument, what stands behind it, and what it does not give.

### Valleys, the cut count and the strict records

[[research/g0_cycles/binary_circuit_tower/valleys_and_cut_count|A page has the valley statement, the cut count and the obstruction at strict records]].
Two valleys of a lap differ by a multiple of `24/q`, so a primitive
lap that is cut into two or more contracting excursions of climb
blocks and descent pairs has `q > 6`. One word has few cuts near its
least phase, and given the verification below `2^68` an integer cycle
in this alphabet has `eta < 2^(-38)`. **Standing:** a second reader
judged that the valley statement stands and that the cut count stands
after one repair; that reading is not a filed review and gives no
tier. **Why it stops:** at a strict record no arc between two valleys
is both contracting and increasing, so the valley test has no arc to
test, and a steep single excursion has a bounded number of low cuts.

### Columns, the descent lemma and a sufficient lemma

[[research/g0_cycles/binary_circuit_tower/columns_and_descent|A page has the column statement, the descent lemma and a sufficient next lemma]].
For a guarded single switched excursion, if the first `20 L` backward
descent digits have constant column sums in 20 rows, then
`q > ((1 - lambda)/400) (3^60/2^95)^L`; one defective column, or
changes in a fixed number of short intervals, still give `q > 1` at
large guarded counts, with thresholds that are not effective. The
descent lemma proposed for this excursion is equivalent to the
exclusion, and a conjecture on two paths from one integer would give
the exclusion. **Standing:** no second reader has read these
arguments. **Why it stops:** nothing is obtained for a word whose
column sums change throughout both flanks.

### Filters and counts

[[research/g0_cycles/binary_circuit_tower/filters_and_counts|A page has the filters and the counts]].
For every primitive guarded word, the letters near a cut give a
rational prediction of the phase there, and either the prediction is
the phase or `q` is exponentially large in the length of the window;
with a window of at most `9m/10` letters, either `q > 2^(m/10000)` or
every prediction at every cut equals the phase. In an interval of
length `R`, the odd-step counts of guarded integer cycles in this
alphabet number at most a constant times a power of `R` with an
exponent below 1.
**Standing:** no second reader has judged these arguments. **Why it
stops:** no disagreement between a prediction and the phase is shown
for any word, and no count is excluded.

### Exact checks and further statements

[[research/g0_cycles/binary_circuit_tower/exact_checks_and_further_statements|A page has the exact checks at fixed counts and the further statements of the write-ups]].
The checks are computed figures: no order of the letters closes
integrally at `(K, n) = (306, 485)`, and no single switched excursion
does at two strict records. The further statements are used on the
other pages: a flip of one pair changes `S` by a unit, the whole
divisor at coprime counts, the masks on one flank, the grouped word,
and the spread of the second cycle that L2926 builds. **Standing:**
computed, with no rerun on file; the second reader of the valleys
recomputed one check and restated the bound for the grouped word, and
no second reader has read the rest. **Why it stops:** the exclusions
are finite statements at the counts named and give no threshold as the
margin tends to 0.

### Four limits of the later methods

[[research/g0_cycles/binary_circuit_tower/limits_of_later_methods|A page has four limits of the later methods]].
Each says that a test which an integer cycle must pass is also passed
by words that are not integral, or cannot decide one integer: the size
test on every pair of cuts, signed certificates with few shifts, one
integer candidate bracketed by closed rational words, and digit
streams of full rank with a predictable modular future. **Standing:**
no second reader has read any of the four limits. **Why it stops:**
they are limits of the methods and exclude nothing.

## The case that remains

The write-ups describe the case they leave in nearly the same terms.
What follows keeps close to their wording, with the names of this
page put in.

- The first: the valley test has nothing to compare when the lap is
  one excursion, and the one-excursion case, with the strict record
  counts, is the case that its statements do not reach.
- The second: the strongest objection is an irregular single
  excursion with one visit to its least scale on each flank. It can
  have too few low cuts for the cut count. Its descent choices can
  have changing column sums, which leaves a variable forcing in the
  recurrence for `V_i` and removes the divisibility by `27^L`. And the
  interval (13) of the counts, however short, can isolate the correct value of
  `lambda`; the write-up has no argument that moves that value
  outside the interval of its own integer.
- The third: the strongest objection is an integral word whose column
  sums on both flanks change throughout their lengths.
- The fourth: at arbitrarily large isolated guarded counts there
  could be one positive integer in the interval that the two heads
  allow, with integral continuations at every block and the same end
  at the crest. Every prediction of the filters could be that same
  integer, and every state sum within the size bound could vanish
  there. The rational examples approach one candidate from both
  sides. Integrality is known there on the prescribed heads only.

So the case that remains is one irregular excursion: one climb and
one descent at a guarded count, in particular at a strict record,
with column sums that change along both flanks and a bounded number
of low cuts. By the four limits, the closeness of the two ends, the
test on pairs of cuts, the certificates with few terms, and the ranks
with the test by further digits do not separate such a word from the
rational laps near it. So none of them can exclude one integer
candidate.
The corpus has no proof that this case does not occur; it is a case
of
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526, which is open]].

The fourth write-up lists six obstacles. Four are the limits above.
The other two are these.

- **Dense certificates.** For the single switched excursion, a count
  of unknowns against equations gives a nonzero formal lift that
  costs less than `Delta`, for every large word. Its value as an
  integer can be exactly 0: the write-up reports one with 11869 terms
  at `(s, t) = (514, 555)` whose value is 0. The pages do not restate
  this argument.
- **Short masks on one flank.** The necessary rank of "Filters on one
  flank", among the further statements, is met by random orientations with probability tending to 1,
  and a mask on a wide window may reconstruct the root itself. The
  write-up gives four backward descent states, 1896, 2247, 2663 and
  3156, with digits 3, 3 and 4, on which the mask `(-37, -15, 39)`
  annihilates the digit row and has state sum 0 on the first three
  states, although its polynomial does not vanish at `32/27`.

**What would close it, as the write-ups propose.** None of these is
established.

- The lemma of "A sufficient next lemma", on the page of the columns and the descent.
- For every order: take several masks at the least cut, as in part
  (ii) of the filters. Two masks with different predictions give (11) there
  for one of them. If all the predictions agree, test the predicted
  value: it must be a positive integer that is `15 mod 24` and decodes
  along the longer strings in both directions.
- For the single switched excursion: a mask at the designated cut on
  one flank, with entries at most `2^(L/2)`, that passes the test by
  further digits, among the further statements, for some `k`. With `L >= C log(2n)` and a window of
  `2L` blocks it would give
  `q >= c ((1 - lambda)/L) (Q_F/(sqrt(2) g_F^2))^L` in the notation of the columns, whose base is
  above 1 on both flanks, and so `q > 1`.

## What the arguments use

Each write-up tests its arguments on objects where no exclusion can
hold. The answers are the same in all four. The second reader
repeated these tests for the valley statement and the cut count, with
the same answers.

- **Rational laps.** Every mixed word with `eta > 0` closes on a
  positive rational lap, and that lap has the parities of the word in
  the 2-adic integers. Every bound on these pages carries the factor `q`: the
  spacing `24/q` of the valleys, the integers `q h_i` of the cut
  count, the integer `q (5 Z_0 - D_*)` of the columns, the integer
  `q V` of the filters. Without that factor the arguments fail, and
  with it their conclusions hold for rational laps too.
- **The 2-adic integers.** The inequalities compare sizes of positive
  integers. A 2-adic starting value has no size, so none of them
  applies.
- **The map with `3x - 1`.** On a positive cycle the corrections are
  `1 - 1/(3x)`, so `2^n < 3^K`: the margin is negative, outside the
  guard. The cycle `5 -> 7 -> 10 -> 5` is an example.
- **The map with `5x + 1`.** The two circuits have the multipliers
  `25/8` and `5/4`, both above 1. There is no contracting descent and
  no divisor 27.
- **A map of Conway's kind.** For `x -> x + 2` on odd numbers and
  `x -> x/2` on even ones, the odd step has a slope that is not
  invertible modulo 2, and the backward blocks carry no congruence
  modulo a power of 3.

So the arguments use the positivity of the cycle, its integrality and
the two multipliers of this alphabet, and they give nothing for those
maps.

## Standing of the page

*Report, not derived here.* This holds for every statement of these
pages. In detail:

- **Reports only.** Nothing on these pages is derived here, and none of
  their statements is a claim of the corpus.
- **Read by a second reader.** The valley statement and the cut count
  only. A second reader judged that the first stands, and that the
  second stands after one repair, to the exponent of its part (iii).
  That reader wrote both statements out, and their page gives them in
  that form. The same reader restated, without a verdict, the
  obstruction at strict records and the bound for the grouped word,
  and recomputed one of the exact checks. It read the statements of
  the columns, the filters, the counts and the exact checks, and says
  that it did not examine their arguments. That reading is not a
  filed review and gives no tier.
- **Read by no second reader.** Every other argument: the columns,
  the filters, the counts, the other exact checks, the further
  statements, the descent lemma, the sufficient lemma and the four
  limits. The later write-ups rederive some steps of the earlier
  ones: the cap (3), inequality (6) of the columns and the statement on strict
  records. That is one line of work reading itself, not a second
  reader.
- **Outside statements.** Rhin's inequality is used in the columns,
  the filters, the counts and the limits; it is explicit, and the
  library records its proof as not verified. The Subspace theorem is
  used in parts (iii) to (vi) of the columns, whose thresholds are
  therefore not effective. The verification below `2^68` is used in
  part (v) of the cut count. The theorem of Wu and Wang is used in
  the counts, in the sufficient lemma and in part (iii) of the
  bracketing; its threshold is not stated.
- **Computed figures.** Every figure called reported, and the tables
  of the exact checks and of the certificates, come from programs
  that are not in the repository. No rerun is on file.
- **Compressed steps.** The pages state without their computations:
  the two constructions on open paths beside the cut count, the Gram
  matrices, the Newton series and the repeat bound of the last limit,
  the continued fraction step of part (iii) of the bracketing, the
  argument for dense certificates, and the two statements under
  "Stated with it" in the last limit. The arguments for random orientations and for the
  necessary rank are given in outline.
