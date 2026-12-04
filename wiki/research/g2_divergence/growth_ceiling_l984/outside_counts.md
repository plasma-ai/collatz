---
name: research/g2_divergence/growth_ceiling_l984/outside_counts
title: Two theorems from outside that count, and what each gives for a window
desc: |
  Two reports on theorems in print as tools for the linear floor of
  the even steps. The count of Evertse, Schlickewei and Schmidt
  bounds the words with a given number of gaps between two fixed
  ends; for one start that says nothing, and it bounds no length.
  An inverse theorem for the concentration of signed sums has a
  hypothesis that holds on a window only if about 1/85 of its terms
  are even. A second reader judged and repaired each. Neither gives
  a floor.
tags: []
sources: []
created: 2026-12-04T05:25:40Z
updated: 2026-12-04T05:25:40Z
---

# Two theorems from outside that count, and what each gives for a window

[[research/g2_divergence/growth_ceiling_l984/_index|..]]

***

**This page reports what two theorems in print give when they are
applied to a window of an orbit: a count of the solutions of an
equation in powers of 2 and 3, and an inverse theorem for the
concentration of signed sums. Neither gives the linear floor, and
the page proves nothing about an orbit.**

[[research/g2_divergence/growth_ceiling_l984/equivalent_forms|The page of equivalent forms has two more tools of this kind, the larger sieve and a rationality criterion, and the notation that is used here]].

**Standing of what is here.** Each section is a report: a statement
and its argument, taken from a working text and restated in the
notation of this folder. A second reader, who did not write the
text, judged each statement and repaired it, and each section says
what that reader changed and what it checked. The argument of each
section was derived again for this page, step by step, by the
page's author. That is one reading and not a review. Nothing on
this page has a tier, and no record is filed.

## Notation

`T` is the shortcut map: `T(x) = x/2` for even x and `(3x + 1)/2`
for odd x, on the positive integers and, with the parity of the
numerator, on the positive rationals with odd denominator. Put
`x_t = T^t(x_0)` and `y_t = x_t + 1`. `E_N(n)` is the number of even
terms among the first N terms of n, and `alpha = log2 3`. A word is
a sequence of letters O and E. A start `x_0`, and with it the value
`y_0`, follows a word of N letters when the terms
`x_0, ..., x_(N-1)` are odd at the letters O and even at the letters
E. A gap is a maximal block of letters E, a run is a maximal block
of letters O, and the head of a run is its first term. With `O_j`
the number of letters O before the position j,

    y_N = 3^(O_N) 2^(-N) (y_0 + sum of 2^j 3^(-O_j) over the positions j of the letters E),

because an odd step is `y -> 3y/2` and an even step is
`y -> (y + 1)/2`.

## The count of the solutions of an equation in powers of 2 and 3

**The tool.**
[[theory/g1_tower/L611_ess_uniform_count_import_row/_index|L611 (tier 1) imports the count of Evertse, Schlickewei and Schmidt]]:
for nonzero coefficients `a_1, ..., a_d` in an algebraically closed
field of characteristic zero, and a group `Gamma` of rank r of
d-tuples of nonzero elements, the equation
`a_1 X_1 + ... + a_d X_d = 1` has at most `exp((6d)^(3d) (r + 1))`
solutions in `Gamma` of which no nonempty subsum of the left side
is 0. The bound does not depend on the coefficients.
[[../library/evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/theorem_1_1|The library's page of the theorem says that it was read in the authors' preprint of the paper]].

**The equation of a window.** Let a rational `y_0 > 1` with odd
denominator follow a word of N letters with the gaps `[s_i, e_i)`,
`1 <= i <= rho`. Let A be the number of its letters O and `A_i` the
number of them before the gap i. By the formula for `y_N` of the
notation,

    3^A y_0 + sum over i of (2^(e_i) - 2^(s_i)) 3^(A - A_i) = 2^N y_N.

Divided by `2^N y_N`, this is an equation of the count with
`d = 2 rho + 1` terms. The coefficients are `y_0/y_N`, `-1/y_N` and
`1/y_N`. The unknowns are `3^A 2^(-N)`, and for each gap
`2^(s_i - N) 3^(A - A_i)` and `2^(e_i - N) 3^(A - A_i)`.

**Statement.** Fix `rho >= 0` and rationals `u, v > 1` with odd
denominator. Over all the lengths `N >= 1`, at most

    exp((6d)^(3d) (d + 1)),        d = 2 rho + 1,

words of N letters with exactly `rho` gaps are followed by
`y_0 = u` with `y_N = v`.

**Argument.** The exponents of 2 and of 3 in the unknowns are
integer linear forms in the d numbers `N, s_1, e_1, ..., s_rho,
e_rho`, because A is N less the sum of the `e_i - s_i`, and `A_i` is
`s_i` less the sum of the `e_j - s_j` over `j < i`. So the tuples of
unknowns lie in one group of rank at most d, and their exponents of
2 give the word back. No subsum vanishes. In the equation before
the division the terms after the first have the 2-adic valuations
`s_1 < e_1 < ... < s_rho < e_rho`, so a subsum without the first
term has one term of least valuation and is not 0. If a subsum with
the first term were 0, the terms left out would add up to
`2^N y_N`, of valuation at least N. Their valuations are distinct
and at most N, so one term is left out, the last, with `e_rho = N`.
It is `2^N`, so `y_N = 1`, against `v > 1`. So the count applies
with `r <= d`.

**What it says.**

- **For one start the count is empty.** The words that `y_0 = u`
  follows are the prefixes of one sequence of letters. If `y_N = v`
  at two lengths, the orbit is periodic between them. A period
  holds a letter O and a letter E, because `v > 1`, and every
  period after the first adds a gap. So at most two lengths N have
  `y_N = v` and exactly `rho` gaps. The bound of the statement is
  true and far above 2: its logarithm is
  `4 * 18^9 = 793,437,161,472` at `rho = 1`, and `6 * 30^15`, above
  `8.6 * 10^22`, at `rho = 2`.
- **The count needs many starts with one pair of coefficients.**
  [[theory/g1_tower/L612_low_low_hop_census/_index|L612 (tier 0) applies the same count to the stretches of W gaps between two run heads of a divergent orbit, with the odd parts of y at the two heads fixed and the powers of 2 free: at most `exp((6 (2W + 1))^(3 (2W + 1)) (2W + 2))` stretches for each pair of odd parts]].
  That is the bound above at `rho = W`.
- **A count names no solution.** It bounds no length N and excludes
  no single window. The working text compared the bound, taken at
  the rank `2d`, with the number of the words of N letters with
  `rho` gaps, which is at most `N^(2 rho)` and is below the bound
  until `log2 N` is about `10^12`, at `rho = 1`. The two numbers
  count different sets, since those words have different ends, and
  no conclusion is drawn from the comparison.
- **For an integer start the length is bounded, by another
  theorem.**
  [[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index|Clause (i) of L13499 (tier 1) bounds the odd terms of the first r runs from an odd z by `l log2(z + 1) + C(r, l)`, for every `l > 1`, with a constant that is not computed]].
  A window of N terms of n with `rho` gaps has at most `rho + 1`
  runs, and an odd step at most doubles a term, so
  `N <= (2l + 1) log2(n + 1) + 2 C(rho + 1, l)`.

**Standing.** *Report.* From a working text, which had the equation,
the rank `2d`, the logarithms `7 * 18^9` and `11 * 30^15` at that
rank, and the conclusion that the count excludes no window. A
second reader judged the statement and repaired it. It fixed the
two ends, as the coefficients of the count require. It supplied two
steps that the text lacked: the group of rank d with the recovery
of the word, and the argument that no subsum vanishes. It found
that the comparison with the number of words gives no conclusion.
It checked the equation and every subsum on the words of at most 14
letters, and read the statement of the theorem in the paper. The
first two items under "What it says" are remarks of this
page and no part of that reader's report. The argument on this page
was derived for it.

## Inverse theorems for the concentration of signed sums

**The tool.** For integers `v_1, ..., v_N` let P be the largest
probability of one value of the sum of the `+-v_i` with independent
fair signs. An inverse theorem of the kind of Littlewood and Offord
says: if `P >= N^(-C)`, all but a few of the `v_i` lie in a
generalized arithmetic progression of bounded rank and of volume at
most a power of N.
[[../library/nguyen_vu_2011_optimal_inverse_littlewood_offord/_index|The library's card for the paper of Nguyen and Vu says that the statement of its discrete theorem was inspected, that its proof was not checked, and that no result is imported]].
The paper states one such theorem, of Tao and Vu, as its Theorem
1.8, with at most `N^(1 - eps)` exceptions, and another as its
Theorem 2.5. They were read for this page in the library's
transcription and not in print.

**Statement.** Take the values `y_i = T^i(n) + 1`, `i < N`, of a
start `n >= 1`, and put `E = E_N(n)` and
`m = max(0, min(N, floor(log2(n + 1) - alpha E)))`. Then
`P = M_N(n)/2^N`, where `M_N(n)` is the largest number of subsets of
the `y_i` with one sum, as on the card of L13565. For every real
`C > 0`, if `P >= N^(-C)`, then

    E >= (N + m log(3/2)/log(4/3) - C log N/log(4/3) - 17)/85.

So on windows with `P >= N^(-C)`, for one C, `E_N(n)` is at least
`N/85 - O(log N)`.

**Argument.** The signs `2 a_i - 1`, with `a_i` in `{0, 1}`, give
the sum `2s - (y_0 + ... + y_(N-1))`, where s is the sum of the
subset a. So the signed sums and the subset sums have the same
largest multiplicity, and `P = M_N(n)/2^N`. Clause (b) of L13565 at
`q = 3/2` gives `M_N(n) <= (4/3)^(h (5E + 1)) (3/2)^(N - m)` for an
integer h, so

    P <= (4/3)^(h (5E + 1) - N) (2/3)^m,

and the logarithm to the base `4/3` gives the statement with h in
the place of 17. The proof of clause (b) uses h through one
property only: at most `(3/2)^h` of the `2^h` sums of distinct
numbers among `1, 3/2, ..., (3/2)^(h-1)` lie in one closed interval
of length 8. At `h = 17` the largest such number is 885, and
`885 * 2^17 < 3^17`. At `h = 16` it is 661, which is too many.

**What it says.**

- **The hypothesis holds only where the floor holds.** A window
  with `P >= N^(-C)` has a share of even terms of about `1/85` or
  more. So a theorem with that hypothesis cannot be the step that
  gives the floor: it applies to no window with few even terms.
- **On the windows that matter P is exponentially small.** By clause
  (a) of L13565, `P >= (2/3)^N/(3 (n + 1))`. By the bound above,
  `P <= (3/4)^N K^E` with `K = (4/3)^102`: for `E >= 1` because
  `5E + 1 <= 6E`, and for `E = 0` because the `y_i` then have
  distinct 2-adic valuations and `P = 2^(-N)`.
- **Not `E >= N/85` at every length, and not a converse.** The
  start `n = 2^16 - 1` has `E = 0` among its first 16 terms and
  `P = 2^(-16) = 16^(-4)`. The start `n = 2^(2N)` has N even terms
  among its first N and `P = 2^(-N)`: its values are the
  `2^(2N - i) + 1`, and two subsets of them have different sums.
- **Only theorems with this hypothesis.** Nothing is said of an
  inverse theorem that starts from a weaker concentration.

**Standing.** *Report.* From a working text, which quoted the
theorem from memory and had the bound `E >= N/(5h)` with an
unnamed h. A second reader judged the statement and repaired it:
the terms in `log N` and in h are needed, C has to be fixed, the
bound `(3/4)^N K^E` needs the case `E = 0`, and the conclusion is
for theorems with the hypothesis `P >= N^(-C)` only. The reader
compared the quotation with the paper, and notes that Theorem 1.8
is stated there for every `eps > 0` and can hold only
for `eps < 1`, as in Theorem 2.5: for `N = 2^k`, the multiset of
`N - k` ones and the powers `N, N^2, ..., N^k` has `P >= N^(-2)`,
and no progression of bounded rank and volume `N^(C')` holds all
but one of its members. The statement here does not use the
theorem. The reader found `h = 17` by a count of its own and built
the multiplicities of 390 windows. The argument on this page was
derived for it, and the counts 885 and 661 were computed again, by
a program that is not in the repository.

## What this page does not give

- **No floor and no bound on an orbit.** The first theorem counts
  words and bounds no length. The second applies only where a
  window already has a fixed share of even terms.
- **Nothing on other theorems of these two kinds.** A count with
  other coefficients, or an inverse theorem with a weaker
  hypothesis, is not treated.
- **No review.** The arguments were judged by a second reader and
  derived again by the author of this page. No record of a review
  is filed.
