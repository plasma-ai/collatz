---
name: research/g2_divergence/growth_ceiling_l984/floor_by_constant
title: What the linear floor gives at a named constant
desc: |
  Four reports on the linear floor of the even steps at named
  constants. With the constant 2/5 it gives the whole conjecture.
  With a constant above 1/3 it excludes the two classes of words
  made of blocks, of L9960 and L9400. With a constant above
  1 - log_3 2 it gives a linear number of gaps from C_1 (1 + b(n))
  terms on. A gap floor at some entrance is a bound
  N <= A (1 + b(n)) + C K^rho. A second reader judged each. None
  proves a floor.
tags: []
sources: []
created: 2026-12-04T05:25:40Z
updated: 2026-12-24T11:12:54Z
---

# What the linear floor gives at a named constant

[[research/g2_divergence/growth_ceiling_l984/_index|..]]

***

**This page reports what the linear floor for the even steps would
give if it held with a named constant: the whole conjecture at
`2/5`, two classes of words above `1/3`, and a linear number of gaps
above `1 - log_3 2`. Each is an implication from an open hypothesis.
The page proves nothing about an orbit.**

[[theory/g2_divergence/L13553_linear_floor_above_critical_density/_index|L13553 (tier 0) is the claim of this kind on file: the floor with a constant above `c_0 = 1 - log_3 2` leaves no divergent orbit and finitely many cycles, and at the constant `1/2` it leaves the cycle `{1, 2}` alone]].
[[research/g2_divergence/growth_ceiling_l984/equivalent_forms|The page of equivalent forms has the constant `c_0` itself, where the floor is a polynomial bound for every orbit]].
The reports here are at other constants, and the last one is about
the floor for the number of gaps that the third report reaches.

**Standing of what is here.** Every section is a report: a statement
and its argument, taken from working texts and restated in the
notation of this folder. A second reader, who did not write the
texts, judged each statement, and each section says what that reader
found, what it checked and what it repaired. The argument of each
section was derived again for this page, step by step, by the page's
author. That is one reading and not a review. Nothing on this page
has a tier, and no record is filed. The programs that the sections
name are not in the repository.

## Notation

`T` is the shortcut map on the positive integers: `T(x) = x/2` for
even x and `(3x + 1)/2` for odd x. For a start `n >= 1` put
`x_t = T^t(n)`. `E_t(n)` is the number of even terms among
`x_0, ..., x_(t-1)`, `O_t = t - E_t(n)` the number of odd ones, and
`b(n)` the bit length of n. Put `alpha = log2 3` and
`c_0 = 1 - 1/alpha = 0.36907...`

**(LF_c)**, for a real `c > 0`: there is `B >= 0` with
`E_t(n) >= c t - B (1 + b(n))` for every `n >= 1` and `t >= 0`. The
number B is called the constant of the floor.

A **gap** is a maximal block of even terms among the first N terms
of n, and `rho_N(n)` is the number of gaps. A block that the window
cuts at either end counts.

## At 2/5 the floor is the conjecture

**Statement.** Let `B >= 0`, and suppose that
`E_t(n) >= (2/5) t - B (1 + b(n))` for every `n >= 1` and `t >= 0`.
Then every positive orbit of T reaches 1, and `{1, 2}` is the only
cycle of T on the positive integers. With `B = 1` the hypothesis is

    2 t <= 5 (1 + b(n) + E_t(n))        for every n >= 1 and t >= 0.

**Argument.** Suppose that the terms `x_0, ..., x_(t-1)` are all at
least 6. An even step halves x, and an odd step multiplies it by
`(3 + 1/x)/2`, which is at most `(19/6)/2`. So
`x_t <= n (19/6)^(O_t) 2^(-t)`. The hypothesis gives
`O_t <= 3t/5 + B (1 + b(n))`, so

    1 <= x_t <= n (19/6)^(B (1 + b(n))) ((19/6)^(3/5) / 2)^t.

Since `(19/6)^3 = 6859/216 < 32`, the base `(19/6)^(3/5)/2` is below
1, and the right side is below 1 for large t. So some term is at
most 5. With `l = log2(19/6)`, the first such term comes at a time
`t <= (1 + B l)(1 + b(n))/(1 - 3l/5)`, by the logarithm of the same
inequality. The orbits of the integers up to 5 are `2, 1`, then
`3, 5, 8, 4, 2, 1`, then `4, 2, 1`, and `5, 8, 4, 2, 1`. So every
orbit reaches 1, at most five steps later. A cycle is the orbit of
each of its elements, so it holds 1, and it is `{1, 2}`.

**The same through L13553.** Since `2/5 > c_0`, clause (a1) of L13553
gives that every orbit enters a cycle. At `c = 2/5` the number of
its clause (a2) is `gamma = 5/3 - alpha`, and the bound for the
least odd element of a cycle is

    1/(3 (2^gamma - 1)) = 1/(32^(1/3) - 3) = 5.7207...,

between 5 and 6 because `(19/6)^3 < 32 < (16/5)^3`. So the least odd
element is 1, 3 or 5, and the orbits of 3 and 5 reach 1. The working
text argued in this way. The card of L13553 has the case `c = 1/2`,
where the bound is 1.
[[research/consequences_of_joined_claims|The joint deduction gives the same conclusion for `c_0 + 2^(-42) <= c <= 1/2`]]. It uses the computation below `2^40` and establishes the equivalence of the floors in that range.

**What it says.**

- **This floor is not a step toward the conjecture.** It contains
  it:
  [[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315 (tier 2) states the conjecture as the three kills L526, L527 and L528]],
  and the hypothesis gives all three, with a number of steps to
  reach 1 that is linear in the bit length. The converse is not
  claimed: nothing here derives a floor from the conjecture.
- **With `B = 1` the constant `2/5` cannot be raised.** At
  `(n, t) = (27, 45)` the orbit has `E_45(27) = 12` even terms, and
  `b(27) = 5`, so `2 * 45 = 5 (1 + 5 + 12)`: equality. So
  `E_t(n) >= c t - (1 + b(n))` fails at this pair for every
  `c > 2/5`.
- **Refuted: that floor for every `c < 2 - alpha`.** A working text
  deduced, from a count of the words with few even letters, the
  floor `E_t(n) >= c t - (1 + b(n))` for every `c` below
  `2 - alpha = 0.41503...` and every t. It is false for every
  `c > 2/5`, by the pair `(27, 45)`. A second reader found that the
  count, if it held, would give such a floor for large t only, and
  that the count itself is a guess: the number of the words with at
  most s even letters among t does not bound the size of their
  least positive follower.
- **No violation of the floor with `c = 2/5` and `B = 1` is on
  file.** The second reader searched every start below `2^31` at
  every time: the largest value of `t/(1 + b(n) + E_t(n))` is `5/2`,
  and it is taken at `(27, 45)` only. This is a computation, and it
  was repeated for this page for the starts below `2^15` only.
- [[research/g2_divergence/growth_ceiling_l984/gap_counts|The page on the number of gaps reports a statement on blocks of `5 (1 + b(n))` steps that this floor with `B = 1` gives]].

**Standing.** *Report.* From a working text, which argued through
the least odd element of a cycle. A second reader judged that the
statement stands, for every `B >= 0`. It added the descent below 6
that is used above, and checked the equality at `(27, 45)` and the
orbits of 1 to 5. It read clause (a1) of L13553 on its card and did
not review that claim. The argument on this page was derived for it.
The first argument uses no claim; the second uses clauses (a1) and
(a2) of L13553, at tier 0.

## Above 1/3 the floor excludes two classes of words

Write 1 for an odd term and 0 for an even one.
[[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|L9960 (open) says that no positive integer has a parity word that is an infinite concatenation of the blocks 110 and 101]],
and
[[theory/g2_divergence/L9400_binary_macro_ordinary_exclusion/_index|L9400 (open) says the same for the blocks 1101110 and 1110110]].

**Statement.** If (LF_c) holds for some `c > 1/3`, then L9960 and
L9400 hold. For L9400 a constant `c > 2/7` is enough.

**Argument.** Let a positive integer n have a parity word made of
blocks of d letters, each with e even letters. Then
`E_(d m)(n) = e m` for every `m >= 0`, and (LF_c) with the constant
B gives `(d c - e) m <= B (1 + b(n))` for every m. If `c > e/d` this
fails for large m. For the first class `(d, e) = (3, 1)`, and for
the second `(d, e) = (7, 2)`.

**What it says.**

- **Two cases of L528 from a floor below `c_0`.**
  [[theory/g2_divergence/L10297_bounded_run_block_z_reductions/_index|L10297 (tier 0) shows that an orbit with such a word tends to infinity and is one that L528 would exclude]].
  Both densities `1/3` and `2/7` are below `c_0`. For a constant
  below `c_0` the floor is not known to give L527 or L528; it would
  give these two cases of L528 as soon as its constant is above
  `1/3`.
  [[research/g2_divergence/growth_ceiling_l984/finite_game_and_transform|The page on the finite game notes that the floor which that game could give has a constant below 0.076, and so says nothing of these classes]].
- **The start has to be one integer for every block.** The credit
  `B (1 + b(n))` pays for any finite number of blocks:
  [[theory/spine_potential/L1563_negative_five_join_clock/_index|L1563 (tier 0) has the starts `8^r s - 5`, which follow `(110)^r`]],
  and `8^m - 5` has `3m` bits. The contradiction needs one start
  and unboundedly many blocks.
- **Positivity is used.** The negative integer `-5` follows `110`
  for ever, on the cycle `-5, -7, -10`. (LF_c) is a statement on the
  positive integers.
- **Nothing at the constant `e/d` itself.** At `c = 1/3` the
  argument gives no contradiction for the first class.

**Standing.** *Report.* The statement is one sentence of a working
text, with no argument. A second reader judged that it stands and
gave the argument above, with the remark on `2/7`. It replayed both
classes of words on every choice of up to ten blocks and read the
statement of L10297; it did not review L10297. The argument on this
page was derived for it.

## Above c_0 the floor gives a linear number of gaps

**Statement.** Let `c > c_0` and `B >= 0`, and suppose that
`E_t(n) >= c t - B (1 + b(n))` for every `n >= 1` and `t >= 0`. Put

    eps = (alpha c - alpha + 1)/2,        V = max(2, ceil(1/(3 eps ln 2))),
    t_0(u) = (b(u) + alpha B (1 + b(u)))/eps,        H(u) = floor(t_0(u)) + 1,

let R be 1 plus the largest `H(T(u))` over `1 <= u < V`, let W be
the largest `T^j(u)` over `1 <= u < V` and `0 <= j <= R`, and put

    lam = log2(W + 1),        C_1 = max(11, 2 (1 + (1 + alpha B)/eps)).

Then every `n >= 1` and every integer `N >= C_1 (1 + b(n))` have

    rho_N(n) >= N/(4 lam) - 1/2.

**Argument.** *The drift.* Here `eps > 0`, because `alpha c_0 =
alpha - 1`. An even step multiplies x by `1/2` and an odd step by
`(3/2)(1 + 1/(3x))`, so

    log2 x_t = log2 n + (alpha - 1) t - alpha E_t(n) + sum over the odd x_i, i < t, of log2(1 + 1/(3 x_i)).

If `x_0, ..., x_(t-1)` are all at least V, each term of the sum is
at most `1/(3 V ln 2) <= eps`. With the hypothesis and
`log2 n <= b(n)` this gives

    0 <= log2 x_t <= b(n) + alpha B (1 + b(n)) - eps t,

because `alpha - 1 - alpha c + eps = -eps`. So `t <= t_0(n)`. Hence
the orbit of n has a term below V at some time before `H(n)`.

*The return.* Let u be a term below V. Its next term is `T(u)`, and
the orbit of `T(u)` has a term below V before the time `H(T(u))`.
So the orbit of u returns below V within R steps, and every term on
the way is one of the `T^j(u)` with `j <= R`, at most W. Repeating
this at each visit, every term of the orbit of n from its first
term below V on is at most W.

*The count.* A block of g even terms that starts at a term y has
`2^g` dividing y, and a block of a odd terms that starts at y has
`2^a` dividing `y + 1`. So among the terms at the times from `H(n)`
on, every block of even terms and every block of odd terms has at
most `lam` terms. If those terms, up to the time N, hold r blocks
of even terms, they hold at most `r + 1` blocks of odd terms, so
`N - H(n) <= (2r + 1) lam`. Two of those blocks of even terms lie in
two different gaps of the first N terms, since an odd term separates
them. So `rho_N(n) >= (N - H(n))/(2 lam) - 1/2`. Finally
`H(n) <= t_0(n) + 1 <= (1 + (1 + alpha B)/eps)(1 + b(n)) <= N/2`.

**What it says.**

- **A gap floor at the entrance `C_1`.** The gap floor (GF) of the
  page of equivalent forms asks for more than `c' log2 N` gaps when
  `N >= 10 (1 + b(n))`. Under the hypothesis, for every `g > 0` and
  every `N >= C_1 (1 + b(n))` beyond a bound that depends on g and
  `lam`, `rho_N(n) >= N/(8 lam) > g log2 N`. So the hypothesis gives
  a gap floor, and more, with `C_1 (1 + b(n))` in the place of
  `10 (1 + b(n))`. It does not give (GF): `C_1` is above 20 for
  every admissible c, because `eps < 0.104` when `c <= 1/2`, and
  for `c > 1/2` the hypothesis fails at the start 1.
- **On file in another form.** Clauses (a2) and (a3) of L13553 give
  the same conclusion without constants: under the hypothesis every
  orbit is in one of finitely many cycles after `C (1 + b(n))`
  steps, and a cycle has a gap in each period. What this section
  adds is a direct argument with the constants `lam` and `C_1`.
- **Nothing at `c_0` or below.** At `c = c_0` the number `eps` is 0
  and the drift is lost. No converse is claimed: a floor for the
  number of gaps gives only a logarithmic number of even terms.

**Standing.** *Report.* From a working text, which had the bound
`N/(4 lam) - 2`. A second reader judged the statement and repaired
one step. The text applied the bound for the first term below V to
a start u that is itself below V, where it says nothing; the repair
takes one step first, as above, and that is why R and W are defined
through `T(u)`. With the repair the reader found the constant of
the text correct, and the sharper `1/2`. It checked the drift on
every start up to 16384 for 192 steps at `c = 2/5`, `B = 1` and
`V = 32`, where the longest return of a start below 32 takes 56
steps and reaches 4616.
The hypothesis is open, so no instance of the conclusion was
tested. The argument on this page was derived for it.

## The gap floor at some entrance is an additive bound

**Statement.** These two are equivalent.

1. There are `c > 0`, `A > 0` and an integer `N_0 >= 1` with
   `rho_N(n) > c log2 N` for all integers `n >= 1` and
   `N >= max(N_0, A (1 + b(n)))`.
2. There are `A' > 0`, `C > 0` and `K > 1` with
   `N <= A' (1 + b(n)) + C K^(rho_N(n))` for all integers `n >= 1`
   and `N >= 1`.

From 1 one may take `A' = A`, `C = max(1, N_0)` and `K = 2^(1/c)`.
From 2 one may take `A = 2A'`, `c = 1/(2 log2 K)` and
`N_0 = 1 + floor(max(1, 4 C^2))`.

**Argument.** *From 1.* If `N >= max(N_0, A (1 + b(n)))`, then
`N < 2^(rho_N(n)/c) = K^(rho_N(n))`. Otherwise `N < N_0` or
`N < A (1 + b(n))`. In each case
`N <= A (1 + b(n)) + max(1, N_0) K^(rho_N(n))`, since
`K^(rho_N(n)) >= 1`.

*From 2.* If `N >= 2A' (1 + b(n))`, then `N/2 <= C K^(rho_N(n))`,
so `rho_N(n) >= log_K(N/(2C))`. For `N >= N_0` moreover
`N > 4 C^2`, so `N/(2C) > sqrt(N)` and
`rho_N(n) > (log2 N)/(2 log2 K)`.

**What it says.**

- **A floor for the gaps is a ceiling for the length.** Statement 1
  is the gap floor at the entrance A, and statement 2 bounds the
  length of a window by the bit length of its start plus an
  exponential in its number of gaps.
- **The coefficient decides the entrance.** (GF), at the entrance
  10, gives statement 2 with `A' = 10`. Statement 2 with some
  `A' < 10` gives (GF): if `N >= 10 (1 + b(n))`, then
  `(1 - A'/10) N <= C K^(rho_N(n))`. Statement 2 with a larger `A'`
  gives a gap floor at the entrance `2A'`, and this argument gives
  no more from it.
- **What is on file has a coefficient that grows.**
  [[research/g2_divergence/growth_ceiling_l984/rational_twins_and_controls|The page of rational controls derives `N <= log2(n + 1) (1 + alpha + ... + alpha^s) + s` for a window with s gaps]].
  There the bit length is multiplied by a number that grows with
  the number of gaps. Statement 2 asks for a fixed coefficient and
  an additive term.

**Standing.** *Report.* From a working text. A second reader judged
that the equivalence stands, with the constants above, and tested
the boundary of the algebra on the window `n = 1`, `N = 16`. The
working text ends with a remark that reads the gap floor as a rate
of growth for the constant of a bound in print; the reader found
that remark too strong for an arbitrary entrance, and it is not
restated here. The argument on this page was derived for it. The
corpus has no proof of either statement.

## What this page does not give

- **No floor.** (LF_c) is not proved for any `c > 0`, and the gap
  floor is not proved at any entrance.
  [[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|The floor on file is the squared logarithm of L13534 (tier 0)]].
- **No converse.** The conjecture is not shown to give the floor
  with the constant `2/5`, L9960 and L9400 are not shown to give a
  floor, and a gap floor is not shown to give a linear floor.
- **Nothing between `1/3` and `c_0` beyond the two classes.** For a
  constant in that range the floor is not known to give L527 or
  L528.
- **No review.** The arguments were judged by a second reader and
  derived again by the author of this page. No record of a review
  is filed.
