---
name: research/g0_cycles/cycle_margin_block_balances
desc: |
  The margins of all nontrivial cycles of the shortcut map sum to less
  than 0.085 once no cycle point lies at or below a floor under 2^65, by
  the block-balance counting of a 2026 preprint, which treats one path,
  carried to the union of all cycles by two short steps. A complete
  argument with its finite count, not reviewed.
tags: []
sources: []
created: 2026-11-29T22:45:00Z
updated: 2026-11-29T22:49:48Z
---

# research/g0_cycles/cycle_margin_block_balances

[[research/g0_cycles/_index|..]]

[[research/g0_cycles/cycle_margin_block_balances/evidence/_index|evidence/]]: Exact checks for the collective cycle margin by block balances: the
finite count of surviving parity words and its sum below 3/32, the
rounded test against the exact one, the parity lemma, the negative
test on samples, the shells above 2^1001, the final comparisons, the
tail exponent, and two controls.

***

This page records a second route to the collective bound of
[[theory/g0_cycles/L13496_collective_cycle_margin/_index|L13496, claim (b): the margins of all nontrivial cycles sum to less than 1/4]].
The route gives a smaller constant from a lower floor. Its counting is
not new: it is that of Appendix 1 of a preprint of Nikzad, Frinkle and
Bagherzadeh, which bounds the reciprocals of the odd inputs of one path.
Two short steps carry that counting from one path to the union of all
cycles. Section 9 says which parts are the preprint's and which are
added here.

**Standing.** The argument below is complete as written, and its finite
checks are in the
[[research/g0_cycles/cycle_margin_block_balances/evidence/_index|evidence]].
It is recorded by its author and has had no independent review of the
kind `docs/verification.md` defines. No claim's standing rests on it,
and it is not a claim of the corpus.

## 1. Setting and statement

Use the shortcut map `T(x) = x/2` for even x and `T(x) = (3x+1)/2` for
odd x, on the positive integers. A cycle is the set of points of one
periodic orbit, and `{1, 2}` is the trivial cycle. For a nontrivial
cycle C with n points, K of them odd, put

    eta_C = n - K theta,    theta = log2 3,
    R_C = sum of 1/x over the odd points x of C.

Put `D = 28019077177231758495`, which lies between `2^64` and `2^65`.

**Hypothesis (HD).** No point of a nontrivial cycle is at most D.

The hypothesis (H68) of L13496, that the orbit of every positive integer
below `2^68` contains 1, implies (HD): a periodic point whose orbit
contains 1 lies in the trivial cycle.
[[../library/barina_2020_convergence_verification/_index|Barina's report of convergence below 2^68]]
is the published computation that supplies (H68), on the terms L13496's
card states.

**Proposition.** Assume (HD). For every finite set U of nontrivial
cycles,

    sum of R_C over C in U  <  45/256 + 10^-6.

Hence the sum of `eta_C` over all nontrivial cycles, each cycle once, is
at most `(45/256 + 10^-6) / (3 ln 2)`, which is about 0.0845 and less
than 0.085. In particular every nontrivial cycle has
`n = ceil(K theta)`.

Nothing here asserts that a nontrivial cycle exists.

## 2. Three facts about cycles

**(F1)** T maps each cycle onto itself. So on the union of any set of
cycles T is a permutation, and each point has one predecessor in the
union.

**(F2)** No point of a cycle is divisible by 3. A cycle has an odd point
x, since halving alone never returns. `2 T(x) = 3x + 1` is not divisible
by 3, so neither is `T(x)`. If y is not divisible by 3, neither is
`y/2`, and `(3y+1)/2` never is. Going once around from `T(x)` reaches
every point.

**(F3)** `0 < eta_C < R_C / (3 ln 2)`. The product of `T(x)/x` over the
points of C is 1. An even point gives the factor `1/2` and an odd point
gives `(3/2)(1 + 1/(3x))`, so

    2^n = 3^K * product over the odd points x of C of (1 + 1/(3x)),

and `eta_C` is the sum of `log2(1 + 1/(3x))` over the odd points. Each
term lies strictly between 0 and `1 / (3 x ln 2)`. This is the product
identity of
[[theory/g0_cycles/L3_cycle_product_identity/_index|L3, clause (i)]].

## 3. Parity words

The **word** of length d of a positive integer x is the sequence of the
parities of `x, T(x), ..., T^(d-1)(x)`; its letters are odd or even.

**Lemma 1.** Let x have a word of length d with k odd letters.

- (i) `2^d T^d(x) = 3^k x + c`, where `c >= 0` is an integer that
  depends only on the word. So two integers with the same word of
  length d are congruent modulo `2^d`.
- (ii) `x / T^d(x) <= 2^d / 3^k`.
- (iii) If `x = b 2^d + u` with integers `b >= 0` and `0 < u < 2^d`,
  then `b 3^k < T^d(x) < (b + 1) 3^k`.

*Proof.* (i) By induction on d. If `T^d(x)` is even,
`2^(d+1) T^(d+1)(x) = 2^d T^d(x)`. If it is odd,
`2^(d+1) T^(d+1)(x) = 3 * 2^d T^d(x) + 2^d`. In both cases the new
constant is fixed by the old one and the letter. For x and x' with the
same word, subtracting gives `2^d (T^d(x) - T^d(x')) = 3^k (x - x')`,
and `2^d` is prime to `3^k`. (ii) follows from (i) since `c >= 0`.

(iii) Let `k_t` be the number of odd letters among the first t. For
`0 <= t <= d` we show

    T^t(x) = b 2^(d-t) 3^(k_t) + w_t,    0 < w_t < 2^(d-t) 3^(k_t),

with `w_t` an integer. At `t = 0` this is the hypothesis, with
`w_0 = u`. Let `t < d`. The first term is even, so `T^t(x)` and `w_t`
have the same parity. If they are even, `w_(t+1) = w_t / 2` and the
bounds halve. If they are odd, `w_(t+1) = (3 w_t + 1)/2` is a positive
integer, and `w_t <= 2^(d-t) 3^(k_t) - 1` gives

    w_(t+1) <= (3 * 2^(d-t) 3^(k_t) - 2) / 2 < 2^(d-t-1) 3^(k_t + 1).

At `t = d` this is the claim. ∎

## 4. Two counts of the odd points

Let U be the union of a finite set of nontrivial cycles. For an odd
point x of U put `j(x) = floor(log2 x)`, so `2^j < x < 2^(j+1)` and
`j >= 1`, and let `s(x)` be the number of odd letters in the word of x
of length `j(x)`; then `1 <= s <= j`. Let `N(j, s)` be the number of
odd points of U with `j(x) = j` and `s(x) = s`.

**Lemma 2.** (i) `N(j, s) <= binom(j-1, s-1)`. (ii) For each s, the sum
of `N(j, s)` over j is at most `2 * 3^(s-1)`.

*Proof.* (i) There are `binom(j-1, s-1)` words of length j with s odd
letters whose first letter is odd. By Lemma 1 (i), two points with the
same such word are congruent modulo `2^j`; both lie strictly between
`2^j` and `2^(j+1)`, so they are equal.

(ii) Let x be counted, with `j = j(x)`, and put `y = T^j(x)`. Since
`x = 2^j + u` with `0 < u < 2^j`, Lemma 1 (iii) with `b = 1` gives
`3^s < y < 2 * 3^s`. By (F2), y is not divisible by 3. Of the `3^s - 1`
integers strictly between `3^s` and `2 * 3^s`, exactly `3^(s-1) - 1` are
divisible by 3, so y is one of `2 * 3^(s-1)` integers.

The pair `(y, s)` determines x. By (F1), y has a well-defined sequence of
predecessors in U: `y_1` with `T(y_1) = y`, then `y_2` with
`T(y_2) = y_1`, and so on. The points `x = y_j, ..., y_1` are the inputs
of the j steps from x to y. Exactly s of them are odd, and x is odd and
is the last of them in this sequence. So x is the s-th odd term of the
sequence `y_1, y_2, ...`. The sequence may go around its cycle more than
once; the statement is about the sequence as written. Hence at most one
x is counted for each y. ∎

## 5. The odd points above 2^1001

**Lemma 3.** The sum of `1/x` over the odd points x of U with
`x > 2^1001` is less than `(4/15) * 10^-6`.

*Proof.* Each such x has `j(x) >= 1001` and `1/x < 2^(-j)`. Split the
cells `(j, s)` with `j >= 1001` into three sets.

- `s <= 600`. By Lemma 2 (ii) these cells hold at most
  `sum_{s <= 600} 2 * 3^(s-1) = 3^600 - 1` points, each with
  `1/x < 2^(-1001)`.
- `s >= 601` and `s <= 3j/5`. Then `j >= 5s/3`, so `1/x < 2^(-5s/3)`.
  By Lemma 2 (ii), row s gives at most `(2/3) r_1^s` with
  `r_1 = 3 / 2^(5/3)`, and the rows give at most
  `(2/3) r_1^601 / (1 - r_1)`.
- `s > 3j/5`. Since `(3/2)^(s - 3j/5) >= 1`, Lemma 2 (i) gives for
  column j

      2^(-j) sum_s binom(j-1, s-1) (3/2)^(s - 3j/5)
          = 2^(-j) (3/2)^(1 - 3j/5) (5/2)^(j-1)
          = (3/5) r_2^j,    r_2 = (5/4) (2/3)^(3/5),

  and the columns give at most `(3/5) r_2^1001 / (1 - r_2)`.

`r_1 < 19/20` because `27 * 20^3 < 19^3 * 32`, and `r_2 < 981/1000`
because `(5/4)^5 (2/3)^3 < (981/1000)^5`. With these two bounds in place
of `r_1` and `r_2`, the three terms sum to less than `(4/15) * 10^-6`;
the evidence checks the comparison in exact fractions. ∎

## 6. Balances and the negative test

For a positive integer x write `x_i = T^i(x)`. The **balance** of the
block of `r >= 1` steps from x is

    B(x, r) = (sum of 1/x_i over the odd x_i with 0 <= i < r) +
              8/x - 8/x_r.

Balances add along consecutive blocks:
`B(x, r + r') = B(x, r) + B(x_r, r')`. For even x, `B(x, 1) = -8/x < 0`.
For odd x,

    B(x, 1) = 9/x - 16/(3x + 1) = (11x + 9) / (x (3x + 1)),

which is at most `15 / (4x)` when `x >= 21`, since
`15 (3x + 1) - 4 (11x + 9) = x - 21`.

Along the word of x define, with `k_t` the number of odd letters among
the first t,

    alpha_t = 2^t / 3^(k_t),
    beta_t = sum of alpha_i over the odd letters at positions i < t,
    V_t = (8 + beta_t) / alpha_t.

So `V_0 = 8`, an even letter halves V, and an odd letter maps V to
`3 (V + 1) / 2`. `V_t` depends only on the first t letters.

**Lemma 4.** Let x be odd and `1 <= r <= 1000`, with `x_i > D` for
`0 <= i < r`. If `V_r <= 127/16`, then `B(x, r) < 0`.

*Proof.* `x B(x, r)` is the sum of `x / x_i` over the odd `x_i` with
`i < r`, plus `8 - 8 x / x_r`. By Lemma 1 (ii), `x / x_i <= alpha_i`, so
the sum is at most `beta_r`. The step ratios give

    x_r / x = (1 / alpha_r) *
              product over the odd x_i with i < r of (1 + 1/(3 x_i)).

For numbers `a_i` in `[0, 1]`, `1/(1 + a_i) >= 1 - a_i` and the product
of the `1 - a_i` is at least 1 minus their sum. There are at most 1000
factors, each with `a_i < 1/(3D)`, so `x / x_r >= alpha_r (1 - 1000/(3D))`
and

    x B(x, r) <= beta_r + 8 - 8 alpha_r (1 - 1000/(3D))
               = alpha_r (V_r - 8 + 8000/(3D)).

`V_r - 8 <= -1/16` and `8000/(3D) < 1/16`. ∎

## 7. The block rule, closed on a cycle

Assume (HD). For a point x of a nontrivial cycle define the length
`b(x)` of its block.

- If x is even, or x is odd and `x > 2^1001`, then `b(x) = 1`.
- If x is odd and `x < 2^1001`, put `m(x) = floor(log2(x/12))`, so that
  `12 * 2^m < x < 24 * 2^m`. Since `12 * 2^61 < D < x < 2^1001`,
  `61 <= m <= 997`.
  If `V_t <= 127/16` for some `1 <= t <= m(x)`, along the word of x,
  then `b(x)` is the least such t. Otherwise `b(x) = 1`.

By (HD) every iterate of x exceeds D, so Lemma 4 applies: a block with
`b(x) > 1` has negative balance. So does the block of an even point. The
block of an odd point with `b(x) = 1` has balance at most `15 / (4x)`.

**Lemma 5.** Assume (HD), and let C be a nontrivial cycle. There is a
set `S_C` of points of C such that

    R_C <= sum of B(u, b(u)) over u in S_C
        <= (15/4) * sum of 1/u over the odd u in S_C with b(u) = 1.

*Proof.* The map `f(x) = T^(b(x))(x)` sends C into itself. C is finite,
so the iterates of f from any point of C are eventually periodic. Let
`u_0, ..., u_(q-1)` be the distinct points of one periodic orbit of f,
with `f(u_i) = u_(i+1)` and `u_q = u_0`, and let `S_C` be this set. The
blocks from `u_0, ..., u_(q-1)` are consecutive. Together they make
`L = b(u_0) + ... + b(u_(q-1)) >= 1` steps of T from `u_0` back to
`u_0`, so `L = w n` for an integer `w >= 1`, where n is the number of
points of C, and each point of C is an input of exactly w of these L
steps. Adding the balances, the terms `8/u_i` cancel in pairs and

    sum of B(u_i, b(u_i)) over 0 <= i < q  =  w R_C  >=  R_C.

Dropping the negative balances and bounding each of the others by
`15 / (4u)` gives the second inequality. ∎

On a path the same rule leaves terms at the two ends. On a cycle there
are no ends, and that is the point of the lemma.

## 8. The one-step starts below 2^1001

Call a word of length m **surviving** when its first letter is odd and
`V_t > 127/16` for every `1 <= t <= m`. Let `C_m` be the number of
surviving words of length m with at least 38 odd letters.

**Lemma 6.** Let A be a set of odd integers x with `D < x < 2^1001`,
x not divisible by 3, `T^(m(x))(x) > D`, and the word of x of length
`m(x)` surviving. Then

    sum of 1/x over x in A  <  (1/2) * sum_{m = 61}^{997} C_m / 2^m.

*Proof.* Let x be in A and `m = m(x)`. Write `x = b 2^m + u` with
`12 <= b <= 23` and `0 < u < 2^m`; u is not 0 because x is odd. By
Lemma 1 (iii), `T^m(x) < 24 * 3^k`, where k is the number of odd letters
of the word. Since `T^m(x) > D > 24 * 3^37`, `k >= 38`, so the word is
counted by `C_m`.

By Lemma 1 (i), the points of A with a given m and a given word have the
same u, so they differ in b. `2^m` is prime to 3, so of three
consecutive values of b one gives a multiple of 3. In each of the
triples `{12, 13, 14}`, `{15, 16, 17}`, `{18, 19, 20}`, `{21, 22, 23}`,
at most two values of b occur, and `1/x < 2^(-m) / b`. So the points
with that word contribute less than

    2^(-m) (1/12 + 1/13 + 1/15 + 1/16 + 1/18 + 1/19 + 1/21 + 1/22)
        = 2^(-m) * 6719267/13693680  <  2^(-m) / 2. ∎

**The finite count.**

    sum_{m = 61}^{1000} C_m / 2^m  <  3/32.

The evidence proves this by an exact computation. It follows V along a
word with its value rounded up, after each odd letter, to the grid of
the numbers `(h/64) 2^e` with integers `64 <= h <= 127` and
`3 <= e <= 23`. A halving of a grid value that is at least 16 lands on
the grid. A halving of a grid value below 16 lands at or below `127/16`,
and the word is discarded there. A value above the grid is never
discarded. The rounded value is never below V, so a discarded word is
not surviving, and every surviving word is kept. The kept words of
length m with at least 38 odd letters, at least `C_m` in number, are
counted by a transfer over the pairs of a grid state and a count of odd
letters. The sum over `m = 61..1000` of that number over `2^m` is
0.0936572912..., below `3/32 = 0.09375`.

## 9. Proof of the proposition, and whose the steps are

*Proof of the proposition.* Let U be a finite set of nontrivial cycles,
and take a set `S_C` as in Lemma 5 for each. The sets are disjoint. Let
A be the set of the odd u in these sets with `u < 2^1001` and
`b(u) = 1`. By (HD), (F2) and the block rule, A meets the hypotheses of
Lemma 6. The odd u with `u > 2^1001` are among the points of Lemma 3. So

    sum of R_C over C in U
        <= (15/4) (sum of 1/x over A + sum of 1/x over the odd points
                   above 2^1001)
        <  (15/8) (3/32) + 10^-6
        =  45/256 + 10^-6.

By (F3) the margins of the cycles in U sum to less than
`(45/256 + 10^-6) / (3 ln 2)`. Every margin is positive, so the sum over
all nontrivial cycles is at most that number. It is below 0.085 because
`ln 2 > 56/81`, the sum of the first two terms of the series
`ln 2 = 2 (1/3 + 1/(3 * 3^3) + 1/(5 * 3^5) + ...)`. A cycle with margin
below 1 has `n = ceil(K theta)`. ∎

**What is the preprint's.** Nikzad, Frinkle and Bagherzadeh, *On Bounds
for Reciprocal Sums and Residues in Collatz Orbits, and Their
Consequences* (hexagon:2611.00033v1, dated 26 October 2026, unrefereed;
read at its address on 2026-11-29). For one finite path whose inputs are
distinct, it has the two counts (its Lemma 2.14), the bound for the
inputs above `2^1001` (its display (139)), the balance with its
one-step bound and the negative test (its displays (140) to (142) and
Lemma 1D.1), and the count of the possible one-step starts by their
words, with the grid, the finite computation and its value (its displays
(146) to (164) and Listing 1). Its Theorem 1A.1 concludes that the sum
of `1/x` over the odd inputs of such a path, all inputs above D, is
below `45/256 + 10^-6 + 10^-15`. Sections 3 to 6 and 8 above follow it.
Their proofs are written out here, so this page uses no statement of the
preprint as a premise; the constants D, 8, `127/16`, `15/4`, 600, `3/5`,
1000 and 38 and the grid are its choices. One difference of form: the
preprint tests V only at the end of each odd letter's following even
letters, and the rule of section 7 takes the first time of any kind.
Both keep the same words, because V falls along the even letters.

**What is added here.** The preprint states its bounds for one path, or
for one orbit with a cycle counted once. It states no bound for several
cycles together. Applying its theorem to each cycle gives each `R_C`
the same bound and says nothing about their sum. Two steps carry the
counting to a set of cycles.

- The endpoint count, Lemma 2 (ii). The preprint proves it from the
  distinctness of the inputs of one path. Here the endpoint and s
  determine the start because T permutes the union of the cycles, and
  the count then holds for all the cycles at once.
- The closing of the block rule, Lemma 5. On a path the blocks partition
  the path and leave an allowance for its ends; on a cycle a periodic
  orbit of the block map closes after a whole number of laps, with no
  end terms.

The preprint's boundary allowance `10^-15` covers the end of a path, an
input divisible by 3 and inputs too near the end for the counts. None of
these occurs on a cycle.

## 10. Comparison with L13496

- **The sum of the margins.** L13496 proves less than `1/4` under (H68),
  and its certificate fails at a floor of `2^67`. This route gives less
  than 0.085 under (HD), a floor below `2^65`. For one cycle both give
  `n = ceil(K theta)`.
- **The proofs.** L13496 counts all periodic points, the even ones
  included, through the injectivity of one iterate of T on the periodic
  points and a recursion in the height. This route counts odd points
  only, through block balances. Neither proof uses the other.
- **The count of periodic points.** Claim (a) of L13496,
  `F(V) <= 10 V^(19/20)`, is not derived here.
- **Flat cycles.** Claim (c) of L13496 is not touched.
- **Use of the constant.**
  [[theory/g0_cycles/L13497_odd_step_count_sparsity/_index|L13497, which bounds the number of odd-step counts in an interval]],
  is the one claim that takes the `1/4` as an input. With 0.085 in its
  place its proof would give a smaller leading constant and the same
  exponent. That is not carried out here.

**The tail.** The counts of section 4 need no hypothesis, and they give
a tail of their own, with a smaller exponent than that of L13496. For
`J >= 1` and `S = floor(3J/5)`, the split of section 5 at J in place of
1001 bounds the sum of `1/x` over the odd points with `j(x) >= J` by

    (3^S - 1) / 2^J + (2/3) r_1^(S+1) / (1 - r_1) +
    (3/5) r_2^J / (1 - r_2).

The first two terms are at most a constant times `(3^(3/5) / 2)^J`,
because `r_1^(3/5) = 3^(3/5) / 2`, and `3^(3/5) / 2 < r_2`. A cycle with
least point at least Z has all its points in the shells with
`j >= floor(log2 Z)`. So by (F3) the margins of the nontrivial cycles
with least point at least Z sum to at most a constant times
`Z^(-delta)`, where `delta = (1/5) log2(3456/3125)` is minus the
logarithm of `r_2` to base 2 and lies between 0.029 and 0.0291. Claim
(b) of L13496 has the larger exponent `1/20`, with an explicit constant.
Whether another split of the cells gives more than 0.029 by this route
is not examined here.

## 11. How to verify

Read sections 2 to 9. Then run the evidence from the repository root:

    uv run --no-sync python \
        wiki/research/g0_cycles/cycle_margin_block_balances/evidence/main.py

It checks, in exact integers and fractions: the constants of the
argument; Lemma 1 on every start with `d <= 10`; the inequality of
Lemma 4 and its conclusion on sample starts above D; the rounded test
against the exact one on every word of length at most 14; the finite
count, with five of its values and the first 29 decimals of its sum
compared with those the preprint prints; the comparison of Lemma 3; the
last comparisons of section 9; and the bracket for `delta`. No cycle is
examined, since none is known, and the checks accompany the argument;
they do not replace it.
