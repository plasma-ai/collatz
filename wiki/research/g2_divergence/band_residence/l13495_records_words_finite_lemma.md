---
name: research/g2_divergence/band_residence/l13495_records_words_finite_lemma
title: Shallow records, formal words and the finite lemma of L13495
desc: |
  Three reports on L13495. A bound on the mean drop of weight 1 at depths
  below 4 would give the quadratic statement, and 0.03052... is
  necessary. The formal words of its proof page are not parity words of
  positive integers. An explicit family of passing integers bounds the
  eta of its finite lemma by 0.08974.... No second reader has read these
  arguments; two exponents rest on a computation that was not rerun.
tags: []
sources: []
created: 2026-12-04T02:40:55Z
updated: 2026-12-24T10:51:36Z
---

# Shallow records, formal words and the finite lemma of L13495

[[research/g2_divergence/band_residence/_index|..]]

***

**This page holds three reports on L13495: a sufficient condition
for the quadratic statement at four depths, the formal words of its
proof page, and its finite lemma. None of them proves the quadratic
statement.**
[[research/g2_divergence/band_residence/_index|The index of this folder has the notation, what the corpus proves, and what a report is here]].
The first two sections cite steps of
[[research/g2_divergence/band_residence/strict_saving_under_h1|the page on the strict saving, whose section is called the section on the strict saving here]].

## Quadratic residence from a bound on shallow weight-1 records

This section uses the shortcut map T, the remark on the weight of the
score on
[[theory/g1_tower/L13495_h1_residence_exponent/_index|L13495's card, which shows that the hypothesis H1 at a weight below 1.2141... would give the quadratic statement]],
and section 7 of that claim's proof page. It replaces that hypothesis,
at the weight 1, by a bound on a mean at four depths.

**Drops.** For a weight mu in the range of that section put

    D^mu_t = max_{h >= 0} (mu d_(t+h) - h),
    e^mu_t = D^mu_t + 1 - D^mu_(t+1).

`e^mu_t` is the **drop** at time t. Since
`D^mu_t = max(mu d_t, D^mu_(t+1) - 1)`, the drop is
`max(0, mu d_t + 1 - D^mu_(t+1))`. It is positive exactly when
`mu d_t > mu d_(t+h) - h` for every `h >= 1`; such a time is a
**strict record** of weight mu. The drop is at most `1 + mu` when
`x_t` is odd and at most 1 when `x_t` is even. For an interval I of N
times and an integer `r >= 1` put

    Z^mu_r(I) = (1/N) sum of e^mu_t over the t in I with d_t < r,

the mean drop at depths below r. The **upper Banach mean** of `Z^mu_r`
on an orbit is `limsup_{N -> infinity} sup_b Z^mu_r([b, b + N))`.

**Constants.** `lambda_4 = 1.2710539503...` is the root above 1 of

    1/lambda + 1/(4 lambda^2) + 1/(16 lambda^3) +
        1/(64 lambda^3 (lambda - 1)) = 1,

and `U_4 = p - 1/4 + (3/10) log2 lambda_4 = 0.4847373337...`.
`lambda_10 = 1.0046536051...` is the root above 1 of
`(lambda - 1)^2 = (2/3)^2 (1/(3 lambda))^9`, and
`U_10 = (alpha + p - 3/2 + (3/5) log2 lambda_10)/alpha = 0.4542133645...`.

**Statement.** Let the orbit be divergent with H1.

- (a) Suppose that intervals `I_i` of lengths `N_i -> infinity` have
  all their values at most `C N_i^2`, for a fixed C. Then
  `liminf_i Z^1_4(I_i) >= 1 - 2 U_4 = 0.03052533...`, and
  `liminf_i Z^(6/5)_10(I_i) >= 1 - (11/5) U_10 = 0.00073059...`.
- (b) If the upper Banach mean of `Z^1_4` is at most 0.030, then
  `R_n(X) <= X^(0.4994746675... + o(1))`, so the quadratic statement
  holds for the orbit. The exponent is
  `(3/5) log2 lambda_4 + 2 (p - 0.485)`. If the upper Banach mean of
  `Z^(6/5)_10` is at most 0.0006, the quadratic statement holds for
  the orbit as well.
- (c) For (b) it is enough that the strict records of weight 1 with
  `d_t <= 3` have upper Banach density at most 1.5 percent, because
  each drop is at most 2. In both hypotheses of (b) the supremum may
  be taken over the intervals whose largest value is at most `N^3`
  only, since every other interval below X has `N < X^(1/3)`.

The hypothesis of (b) at weight 1 is weaker than H1 at weight 1, which
is the hypothesis H1_mu of the card's remark at `mu = 1`: under it only
finitely many strict records of weight 1 have depth at most 3, so the
upper Banach mean of `Z^1_4` is 0.
[[theory/g1_tower/L15009_clearance_rate_quadratic_residence/_index|L15009 (b) (tier 0)]]
derives H1_mu from H1 and `limsup G_r/b_(r+1) < mu`, where `b_r` is the
depth at the r-th pd anchor (a pd time that starts a run of odd values)
and `G_r` is the number of steps from the even exit of its run to the
next pd anchor.

*Formalized and sharpened in `L13589 (a)`.*
[[theory/g1_tower/L13589_shallow_record_threshold_and_l13495_s8_bounds/_index|L13589 (a) (tier 0)]]
gives a self-contained proof of this shallow-record reduction for
general `(r, mu, b, v)`, certifies all constants above (`lambda_4`,
`U_4`, `lambda_10`, `U_10`, and the exact reduction of `(R)` at `r = 10`
to `(lambda - 1)^2 = (4/9)(3 lambda)^(-9)`), and sharpens the `r = 4`,
`mu = 1` threshold by `20.8%` using the rational witness
`(b, v) = (9055/10000, 2874/10000)`: `1 - 2 U_4` lies in
`(0.03687388, 0.03687389)`, so an upper Banach mean of `Z^1_4` at most
`368/10000` already forces quadratic residence under H1. Numerical
optimization of `(b, v)` in `(PR)` gives negative maxima for `r = 2`
and `r = 3`, confirming `r = 4` as the least depth cutoff yielding a
positive weight-1 threshold in this scheme.

### Shallow records: the argument

**The drops add up to the length.** For an interval `[b, b + N)` with
values at most X, the sum of the drops telescopes to
`N + D^mu_b - D^mu_(b+N)`. By section 7 of the proof page
`0 <= D^mu_t <= mu log2(x_t + 1)`. So the sum is `N + O(log X)`.

**The word law.** Take intervals with `N >= X^c` for a fixed
`c > 0`, and put `B = ceil(log2(X + 1))`. As in Step 2 of
[[research/g2_divergence/band_residence/strict_saving_under_h1|the section on the strict saving, which is a page of its own and gives the entropy bound for the law of the parity word]],
pass to a subsequence along which the law of the
parity word read from a uniform time of the interval converges on
every cylinder, to a shift-invariant law m, and along which
`log2(N)/B` converges. Then:

- the letter 1 has frequency p under m, by Lemma 1 (a) and (c) of the
  proof page;
- `m(1^l) >= 2/5` for every fixed l, by Lemma 3 (iii) and H1, so m
  gives mass at least `f = 2/5` to the constant word of ones;
- `h(m) >= lim log2(N)/B`, because the words of length B from the
  times of the interval are distinct.

On intervals with values at most `C N^2` this gives `h(m) >= 1/2`.

**Weights with free long runs.** Fix an integer `r >= 2` and reals
`b > 0` and `0 < v < 1`. Give each letter of a word a weight. A zero
has weight b. A one that is among the first `r - 1` ones of its run
has weight v. Every further one of the run has weight 1. The weight of
a word is the product. Let `lambda > 1` solve

    (R)   sum_{h=0}^{r-2} b v^h/lambda^(h+1) +
              b (v/lambda)^(r-1)/(lambda - 1) = 1.

The left side adds, over `h >= 0`, the weight of a run of h ones and
the zero that ends it, divided by `lambda^(h+1)`. The weights are the
path weights of a matrix on the states 0 to `r - 1`, the length of
the present run of ones capped at `r - 1`, and lambda is its largest
eigenvalue. So the total weight of the words of length l is
`O(lambda^l)`. Hence, by Gibbs' inequality for the normalized weights,
the entropy rate of a shift-invariant law is at most `log2 lambda`
minus the mean of `log2` of the weight of a letter. A run that is
already open at the first letter changes `log2` of the weight of a
word by at most `(r - 1) |log2 v|`.

Put `F_r = m(1^r)`. Under m a zero has frequency `1 - p`. A one has
weight 1 exactly when the r letters that end at it are ones, which has
frequency `F_r`. So the ones of weight v have frequency `p - F_r`.
Apply the bound to `m' = (m - f delta_1)/(1 - f)`, with `delta_1` the
point mass at the constant word of ones. It is a shift-invariant law,
also when the atom of m is larger than f, and
`h(m) = (1 - f) h(m')`. The letters of the constant word have weight
1. So

    (PR)   h(m) <= (1 - f) log2 lambda - (1 - p) log2 b -
                   (p - F_r) log2 v.

**Drops at depths below r.** A time with `d_t >= r` starts r ones, so
these times have frequency `F_r` in the limit, and each has a drop of
at most `1 + mu`. With the first paragraph, along the subsequence,

    (DR)   liminf Z^mu_r(I) >= 1 - (1 + mu) F_r.

**The numbers at r = 4.** Take `mu = 1`, `r = 4`, `b = 1` and
`v = 1/4`. Then (R) is the equation of `lambda_4`. With
`h(m) >= 1/2` and `f = 2/5`, (PR) reads
`1/2 <= (3/5) log2 lambda_4 + 2 (p - F_4)`, that is `F_4 <= U_4`. By
(DR) the lower limit of `Z^1_4` is at least `1 - 2 U_4`. Choosing a
subsequence that attains the lower limit before the law is taken
gives (a) at weight 1.

For (b), let sigma be the upper limit of `log2 R_n(X)/log2 X`, and
take intervals along which `log2(N)/B` tends to sigma. If
`sigma > 0`, the hypothesis and (DR) give
`F_4 >= (1 - 0.030)/2 = 0.485`. Then (PR) gives
`sigma <= h(m) <= (3/5) log2 lambda_4 + 2 (p - 0.485)`.

**The numbers at r = 10.** Take `mu = 6/5`, `r = 10`, `b = 2/3` and
`v = 1/3`. Then (R) becomes the equation of `lambda_10`, and (PR) with
`h(m) >= 1/2` reads
`1/2 <= (3/5) log2 lambda_10 + (1 - p)(alpha - 1) + (p - F_10) alpha`,
that is `F_10 <= U_10`. By (DR) the lower limit of `Z^(6/5)_10` is at
least `1 - (11/5) U_10`. The second half of (b) follows as at
`r = 4`.

### Shallow records: limits

**H1 for words does not give the hypothesis of (b).** Take the formal
word of section 9 of L13495's proof page at base depth 4000, with
cells that hold no four consecutive ones. It satisfies H1 as a word,
by Proposition 8 there. Its segment i is a run of `d_i` ones and a gap
of length `g_i`, with `g_i = gamma d_i + O(1)` and

    gamma = 100 (alpha - 1)/(100 - 37 alpha) = 1.4144429....

Let mu be 1 or `6/5`. Then `mu d_(i+1) - g_i < 0` from some segment
on. The first position of the next run is mu-dominated. In the gap
the depths are at most 3. So at the first position of the gap the
score `D^mu` lies between 0 and `3 mu`, and the drops on the gap add
up to `g_i - mu d_(i+1)` plus that score. All these drops are at
depths at most 3. The run adds `O(r)` to the sum of the drops at
depths below r. So, for both pairs `(mu, r)` of the statement, the
mean of `Z^mu_r` over long intervals of the word tends to

    (gamma - mu)/(1 + gamma),

which is `0.17165157...` at `mu = 1` and `0.08881673...` at
`mu = 6/5`. Both are above the thresholds of (b). The section on the
formal words of L13495 reports that no word of this family is the
parity word of a positive integer.

**The hypothesis of (b) does not need H1 at a smaller weight.** The
source builds formal words with H1, with the same number of ones in
each gap, on which the upper Banach mean of `Z^1_4` is at most
`7/257`, below 0.030, while runs of 128 ones in the gaps are
mu-dominated for every `1 <= mu < gamma`. So H1_mu fails on them at
every such weight, and (b) says that they are not parity words of
positive integers. The construction is not restated here.

**No rule that reads a finite window gives the hypothesis of (b).**
Every finite binary word w with at least one 1 is the parity word of a
positive integer whose orbit then reaches 1. Let w have length l and j
ones. By Lemma 1 (b), `2^l T^l(y) = 3^j y + C_w` on the integers y
with word w. `C_w` is prime to 3, because the term of its last 1 is a
power of 2 and its other terms are multiples of 3. The powers of 2
fill the units modulo `3^j`, so there are arbitrarily large h with
`2^(l+h) = C_w` modulo `3^j`. Put `y = (2^(l+h) - C_w)/3^j`. Then
`3^j y = -C_w` modulo `2^l`. By fact (i) of the section on the strict
saving, that is the class of the integers with word w. So the first l
parity letters of y are w, and `T^l(y) = 2^h`. From there the orbit
halves down to 1. For `h >= 2` the score `D^mu` at time l is 0 for
every `mu <= 3/2`.

Take for w a stretch of complete segments of the formal word above,
followed by the whole next run of ones. Up to the first position of
that last run, the scores compare as they do on the formal word, and
that position is dominated for all the weights, on both futures.
Prefixing even steps moves the window as late as wished. So there are
positive integers whose orbits reach 1 and hold windows, as long as
wished, with least pd depth as large as wished and with the shallow
drops computed above, up to the two ends. So no rule that reads a
finite window can derive the hypothesis of (b) from H1, even if it is
given the true pd times of the window. The source notes that this
gives no bound for the size of these integers and no divergent orbit.

**What is left.** The corpus has no proof that H1 implies either
hypothesis of (b), and the quadratic statement under H1 alone is not
reached.

## The formal words of L13495 have no integer realizer

Section 9 of
[[theory/g1_tower/L13495_h1_residence_exponent/_proof|L13495's proof page builds formal words that satisfy H1 as words, and does not consider whether they are parity words of integers]].
This section reports that they are not.

**The words.** Recall the construction. A **cell** is a 0, then 98
letters of which exactly 37 are ones, then a 0. Segment i of a word is
a run of `d_i` ones followed by `m_i` cells, with
`d_i = D0 + floor(sqrt(log2(i + 1)))` and a base depth `D0` of 4000 or
1000. The `m_i` are fixed by the rule that, after i segments, `log2`
of `3^(ones)/2^(letters)` lies within a bounded distance of
`(39/20) log2(i + 1)`. The cells may be chosen freely. Put

    gamma = 100 (alpha - 1)/(100 - 37 alpha) = 1.4144429...,
    xi = gamma/(1 + gamma) = 100 (alpha - 1)/(63 alpha) = 0.58582578....

The gap of segment i has length `gamma d_i + O(1)`, so `xi` is the
share of the letters that lie in cells, in the limit. Two sets of
cells are used: **all cells**, of which there are `binom(98, 37)`, and
the cells with **no four consecutive ones**, of which there are
`339221143784220094735174228`, the coefficient of `z^37` in
`(1 + z + z^2 + z^3)^62`.

**Layouts.** As in
[[research/g2_divergence/band_residence/strict_saving_under_h1|the section on the strict saving, which is a page of its own and whose Steps 6 and 7 this section follows]],
the numerator
`C_u` of a word u is the integer of Lemma 1 (b), and `J_i` is the
number of ones among the first i letters of a word. A **layout** for
words of length L fixes disjoint **free cells**, each an interval of
100 positions, and the letters outside them. Its words fill each free
cell with a cell of the chosen set. A family of `2^(o(B))` layouts is
**balanced** when, uniformly in its layouts and in the prefixes
`i <= L`, with `L = O(B)`,

    alpha J_i = i + o(B),
    #{complete free cells before i} = xi i/100 + o(B).

An **ordinary start** of a word of length L is a positive integer
whose first L parity letters under T form the word.

**Statement.**

- (a) Let A be a set of cells, and let `c_4` be a real such that two
  independent sums of two numerators of independent uniform cells of
  A agree modulo `2^100` with probability at most `2^(-c_4)`. Put
  `h_A = (xi/100) log2 |A|` and `L = floor(4B/3)`. Then the words of a
  balanced family that have an ordinary start in `[1, 2^(B + o(B))]`
  number at most `2^(e_A B + o(B))`, where `e_A` is the number
  `(4 h_A - xi c_4/100)/3`.
- (b) For all cells, `c_4 = 97.95` serves, and then `e_A` is
  `0.51268997...`. For the cells with no four consecutive ones,
  `c_4 = 97.25` serves, and then `e_A` is `0.49849757...`.
- (c) For every choice of the cells, at base depth 4000 and at base
  depth 1000, the formal word is not the parity word of the orbit of
  a positive integer under T. The growth of the word would need the
  exponent `20/39 = 0.51282051...` in (a).
- (d) For all cells, the count of (a) gives at best the exponent
  `(4 h_A - xi)/3 = 0.50868683...`, which is above `1/2`: no group of
  consecutive cells allows more than 100 bits for each cell in place
  of `c_4`.

*Report, not derived here.* No second reader has read this argument;
only its author's text stands behind it. Clause (a) uses
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|the finite-place rational Subspace theorem, as the library holds it from Corvaja and Zannier's paper of 2005]],
with two variables and the places infinity, 2 and 3, so its
thresholds are not effective. The values of `c_4` in (b) were
computed by a program of the source, in exact integers, with every
bound taken upward. The program is not in the repository, and the
figures were not rerun. The margin in (c) is small: `20/39` exceeds
`0.51268997...` by less than 0.00014. The decimals of this section
evaluate the displayed expressions from the reported values of `c_4`.

### Formal words: the count of (a)

The proof is that of Steps 6 and 7 of the section on the strict
saving, with cells in place of free intervals. Draw the free cells of
a layout independently and uniformly from A. Put `E = L - B`, fix a
small `eps > 0` and take `H_0 = floor(2^(E - 2 eps B))`. In each of
four consecutive slots of length `L/4 + O(1)` take a piece of length
`h = E - 4 eps B + O(100)` in the middle of the slot, with its ends at
ends of cells.

*Sizes and separation.* By the first balance condition, each term of
the numerator of a piece is at most `2^(h + o(B))`. As in Step 7, the
residue of the starts of a word, divided by `2^L`, is a constant minus
the sum over the pieces of `theta C`, with C the numerator of the
piece and `theta = Q'/Q`, `Q = 2^(L - c)`, `P3 = 3^(J_(c+h))` for a
piece that starts at c. Both Q and `P3` exceed `2^(h + eps B/2)` for
large B. Step 6, with `M_0` three times a bound for one numerator,
separates by more than `1/H_0` the points `theta z` for the distinct
integers z that are sums of two numerators of the piece.

*The collision probability of a piece.* Let `pr(z)` be the
probability that two independent numerators of a piece have sum z,
and let the piece hold `n_c` free cells. Then
`sum_z pr(z)^2 <= 2^(-c_4 n_c)`. To see this, reveal the four words
one cell at a time, from the left. A cell that starts at offset i of
the piece enters the numerator through its own numerator times `2^i`
times a known odd number, because the numbers of ones are fixed. The
later cells contribute multiples of `2^(i + 100)`. So equality of the
two sums either is already impossible or forces the signed sum of the
four numerators of this cell into one class modulo `2^100`. The
probability of any class is at most the probability of the class of
0, by the Cauchy-Schwarz inequality for the law of a sum of two
numerators and a translate of it. That probability is at most
`2^(-c_4)`. Multiply over the cells.

*The arc.* The starts in `[1, 2^(B + o(B))]` lie in an arc of length
`2^(-E + o(B))`, which is `o(1/H_0)`. The Fejér kernel of Step 7, put
on this arc, and Hölder's inequality with four exponents 4, bound the
probability of the arc by a constant times the product over the four
pieces of `(log(2 H_0) sum_z pr(z)^2)^(1/4)`. By the second balance
condition each piece holds `xi h/100 + o(B)` free cells. So the
probability is at most `2^(-(xi c_4/100)(E - 4 eps B) + o(B))`.

*The count.* A layout has `|A|^(xi L/100 + o(B))` words, which is
`2^(h_A L + o(B))`. For large B a word has at most one start in the
range. Multiply, sum over the `2^(o(B))` layouts, and let eps tend to
0. With `L = 4B/3` and `E = B/3`, up to `O(1)`, the exponent is
`B (4 h_A - xi c_4/100)/3`, which is `e_A B`.

### Formal words: the computed values of (b)

The source describes its computation as follows. For a cell, the
numerator modulo `2^100` is the residue modulo `2^100` of the integers
with that parity word, times the fixed odd number `-3^37`. So the
collision probabilities of the numerators are those of the residues.
For a set F of residues, let `Col_4(F)` be the number of quadruples
of members of F with `a_1 + a_2 = a_3 + a_4` modulo `2^100`, so that
the collision probability is `Col_4(F)/|F|^4`. Expose the low l binary
digits of the residues. For each value r of these digits, the
residues of F with these digits form a set `F_r`, which in the higher
digits is an odd affine image of a set of residues of shorter words.
If `f(r) >= Col_4(F_r)^(1/4)` for every r, then

    Col_4(F) <= sum over z modulo 2^l of ((f * f)(z))^2,

with `f * f` the cyclic convolution. The program applies this bound
along the 100 digits of a cell, in ten steps of 10 digits for the
cells with no four consecutive ones and in steps of 2, 14, 14, 14,
14, 14, 14 and 14 digits for all cells. Its states record the number
of ones still to be placed, the position and, for the first set, the
length of the present run of ones. It takes every bound upward. The
same method with sums of three gives, for the cells with no four
consecutive ones, a probability at most `2^(-98.2)` that two sums of
three numerators agree modulo `2^100`.

### Formal words: the exclusion of (c)

Suppose that the word, for some choice of the cells, is the parity
word of the orbit `x_t = T^t(n)` of a positive integer n. Put
`M_t = 3^(J_t)/2^t`. By the rule for the `m_i`, `log2 M_t` is
`(39/20) log2(i + 1) + O(1)` at the end of segment i. That end is at a
time `i^(1 + o(1))`, and inside a segment `log2 M_t` changes by
`O(d_i)`, which is `o(log i)`. So `M_t = t^(39/20 + o(1))`. Now

    x_t = M_t (n + sum over j < t of w_j/(2 M_(j+1))),

and the sum converges. So `x_t = t^(39/20 + o(1))`. The orbit tends to
infinity, and its values are distinct.

For a large N put `B = ceil(log2(1 + max_{N <= t <= 2N} x_t))`, so
that `B = (39/20 + o(1)) log2 N`, and `L = floor(4B/3)`. For
`N <= t < 2N` the word of length L from t has the ordinary start
`x_t`, which is at most `2^B`. These words belong to a balanced
family. Indeed, in a stretch of `O(B)` letters at times between N and
2N a segment has length `O(d_i)`, which is `o(B)`, and there are
`o(B)` segments, because `d_i` tends to infinity. Each complete
segment changes `alpha J_i - i` and the count of cells, against their
linear terms, by a bounded amount, and the two incomplete segments by
`o(B)`. The layouts number `2^(o(B))`: a layout is fixed by `o(B)`
ends of runs and gaps among `O(B)` positions, by the place of a cell
that is cut, and by at most two incomplete cells.

The N values `x_t` are distinct, so the N words are distinct. By (a)
and (b), for all cells,

    N <= 2^((0.51268997... + o(1)) B).

But `N = 2^((20/39 - o(1)) B)`, and `20/39 = 0.51282051...`. This is
impossible for large N. The cells with no four consecutive ones are
among all cells, so the same holds for them.

### Formal words: the limit of (d), and where the count stops

In a group of b consecutive free cells, the numerator is at most
`K 2^(100 b)` for an absolute K, because the terms of later cells are
smaller by powers of `3^37/2^100`, which is below 1. So the sums of
two such numerators take `O(2^(100 b))` values, and they collide with
probability at least a constant times `2^(-100 b)`. So the count of
(a) cannot use more than 100 bits for each cell, and with
`c_4 = 100` and all cells its exponent is
`(4 h_A - xi)/3 = 0.50868683...`. The source concludes that a better
computation for one cell cannot make this count prove the quadratic
statement for words built from all cells.

- **A window below the square root, for one set of cells.** By (b)
  the exponent is below `1/2` for the cells with no four consecutive
  ones. So an interval of about `2^(B/2)` distinct consecutive values
  below `2^B` cannot have a positive share of its times with a word
  of length `floor(4B/3)` that belongs to one balanced family built
  from such cells. H1 does not supply such words.
- **At the shorter clock the bound is above one half.** With five
  pieces, `L = 5B/4 + O(1)`, and the fifth moment bounded by the
  fourth and sixth, the same proof gives the exponent
  `(5 h_A - xi (97.25 + 98.2)/200)/4 = 0.50225302...` for the cells
  with no four consecutive ones. That is the clock `2k` of the finite
  lemma of L13495's proof page. The source notes that this bound
  would fall below `1/2` if groups of b cells had fourth and sixth
  collision exponents of mean above `99.26336...` for each cell. One
  cell cannot give that: its first letter is 0, so every numerator is
  even and each exponent is at most 99.
- **Integers are used.** The arc at 0 uses that the start is a
  positive integer below `2^B`. A positive rational with odd
  denominator need not have a small residue: `1/3` at an odd length L
  has the residue `(2^L + 1)/3`. Every formal word is the parity word
  of a 2-adic integer.

## The finite lemma of L13495: a family of passing integers

Section 8 of
[[theory/g1_tower/L13495_h1_residence_exponent/_proof|L13495's proof page states a finite lemma, not proved there, that would give the quadratic statement]].
This section reports three statements about it. The notation is that
of that section: for an integer `B >= 1`, `X = 2^B`, `r = 128` and
`k = r floor(5B/(8r))`; for a binary word z, `C_z` is the integer of
Lemma 1 (b); for words u and v of length k, `P(uv)` is the product law
with the parameter `3/8` on the blocks of length 128 of the word uv,
and `J(u, v) = log2(2^k 3^(|u|_1) P(uv))`. Call an integer x in
`[1, X]` **passing** when, for some pair (u, v) with
`J(u, v) >= (41/100) 2k`,

    2^k x ≡ C_u (mod 3^(|u|_1))   and   3^(|v|_1) x + C_v ≡ 0 (mod 2^k).

The finite lemma says that, for some `eta > 0` and all large B, at
most `2^((1/2 - eta) B)` integers are passing.

**Statement.**

- (a) Let k run through the multiples of `128 * 800`, and put
  `B = 8k/5`, so that `k = r floor(5B/(8r))`. Then at least
  `2^((0.41025618... - o(1)) B)` integers in `[1, X]` are passing. So
  the finite lemma can hold only with
  `eta <= 1/2 - 0.41025618... = 0.08974...`. The family does not
  refute the lemma.
- (b) For one divergent orbit with H1, the quadratic statement is
  equivalent to the following. In an interval of the orbit with values
  at most `2^B`, the number of times t at which `x_t` is passing with
  its own pair `(u_t, v_t)` is `o(2^(B/2))`, uniformly in the
  interval. Here `u_t` is the word of the k parity letters before t
  and `v_t` the word of the k letters from t on.
- (c) The passing integers whose pair has `alpha |u|_1 <= 0.61 k`, and
  those whose pair has `|u|_1 >= 7k/8`, are fewer than `2^(B/2)` by a
  power, without the lemma. So the finite lemma follows from its
  restriction to the pairs with `0.61 k < alpha |u|_1` and
  `|u|_1 < 7k/8`. The family of (a) lies in that range.

*Report, not derived here.* No second reader has read these arguments;
only their author's text stands behind them. They use no published
theorem beyond the one that L13495's proof page cites for attribution.
The decimals of this section evaluate the displayed expressions.

### The argument for (a)

Put

    d = 5k/16,    g = k - d,    o = 3g/10,    f = 31k/40,    e = k/20.

These are integers, and d, `f - e` and f are multiples of 128. A
**past** is a word `u = 1^d w`, with w any word of length g with o
ones; it has `j = d + o = 83k/160` ones. A **future prefix** is a word
`1^(f-e) z`, with z any word of length e with `3e/8` ones.

*The pasts give distinct classes modulo `3^j`.* By Lemma 1 (b) for
the two parts of u, `C_u = 3^o (3^d - 2^d) + 2^d C_w`. So the
congruence `2^k x ≡ C_u (mod 3^j)` is the congruence
`2^g x ≡ C_w - 3^o (mod 3^j)`. Moving the ones of w to its end shows
that `0 <= C_w <= 2^(g-o) (3^o - 2^o)`, and this is below `3^j`
because `g - o = 77k/160 < alpha d`. So the class of x gives the
integer `C_w`. And `C_w` gives w: the exact power of 2 that divides
`C_w` gives the position of the first 1 of w, and removing its term
gives the next one, and so on.

*The future prefixes give distinct classes modulo `2^f`.* The first f
parity letters of an integer and its residue modulo `2^f` determine
each other; this is Terras's Theorem 1.2, which section 11 of that
proof page states.

*Many integers in each class.* A past and a future prefix together fix
one class modulo `2^f 3^j`, and different choices give disjoint
classes. Here `(f + alpha j)/k = 1.59719929...`, below `8/5`. So each
class holds at least `floor(X/(2^f 3^j))` integers of `[1, X]`, and
this number tends to infinity.

*Each of them is passing.* Let x be in such a class, let u be its
past, and let v be the word of the k parity letters of
`x, T(x), ..., T^(k-1)(x)`. The congruence modulo `2^k` holds by Lemma
1 (b), and the congruence modulo `3^j` by the choice of the class. The
first f letters of v are the future prefix. The blocks of uv inside
`1^d` and inside `1^(f-e)` are blocks of ones, because d, `f - e` and
f are multiples of 128; each has a factor at least `1/2` in `P(uv)`.
Every other block a has a factor at least
`(1/2) (3/8)^(|a|_1) (5/8)^(r - |a|_1)`. Put
`c(y) = (1 - y) log2(8/5) + y log2(8/3)`, and count the unknown last
`k - f` letters of v as ones. Then `-log2 P(uv)` is at most
`2k/128 + g c(3/10) + e c(3/8) + (k - f) log2(8/3)`: one bit for each
block, and the letters of w, of z and of the end of v. Hence
`J(u, v) >= 0.8222955... k`, which is more than `(41/100) 2k`.

*The count.* There are `binom(g, o)` pasts and `binom(e, 3e/8)` future
prefixes, and `binom(n, yn) >= 2^(n H2(y))/(n + 1)`. So the passing
integers number at least `2^(c_F B - o(B))`, where `c_F` is `5/8`
times the number
`(g/k) H2(3/10) + (e/k) H2(3/8) + 8/5 - (f + alpha j)/k`, so that
`c_F = 0.41025618...`, and `B = 8k/5`.

### The arguments for (b) and (c)

**(b).** In one direction, the proof of Proposition 7 of that proof
page finds a fixed multiple of `2^(B/2)` such times in one interval
when the quadratic statement fails. In the other, these times number
at most `R_n(2^B)`.

**(c).** Write `j = |u|_1`. In the first range
`2^k 3^j <= X 2^(0.01 k)`, so a pair is passed by at most
`(X/(2^k 3^j)) (1 + 2^(0.01 k))` integers. A passing pair has
`1/(2^k 3^j) <= P(uv) 2^(-0.82 k)`, and the `P(uv)` of all pairs add
up to 1. This gives at most `2^((0.49375 + o(1)) B)` integers. In the
second range count the classes modulo `3^j` only. There are at most
`(k + 1) 2^(k H2(7/8))` words u, and each is passed by at most
`2X/3^(7k/8)` integers, because `3^k < X`. This gives the exponent
`1 + (5/8)(H2(7/8) - (7/8) alpha) = 0.4729514...`.

**What it does not give, and exact bounds in `L13589 (b)-(c)`.** The
family bounds eta from above; it does not decide the lemma. Two
complementary bounds are proved in
[[theory/g1_tower/L13589_shallow_record_threshold_and_l13495_s8_bounds/_index|L13589 (b)-(c) (tier 0)]]:

- **Finite threshold lower bound (`B_0 > 1433`).** At every worst-case
  block boundary `B in {409, 614, 819, 1023, 1228, 1433}` (`k/128` in
  `{1, ..., 6}`), exact integer disjoint-CRT families strictly exceed
  `2^(B/2)` passing integers, forcing any valid threshold `B_0` in
  `L13495` section 8 to satisfy `B_0 > 1433` unconditionally.
- **Universal asymptotic expectation bound.** Over all pairs `(u, v)`
  with `J(u, v) >= (41/50) k`, the sum of expected densities
  `X / (2^k 3^(|u|_1))` is at most `2^(B - (41/50) k)`, which equals
  `2^((39/80) B)` (`39/80` is `0.4875 < 1/2`) at `B = 8k/5` and stays
  strictly below `2^(B/2)` for every integer `B >= 8192`.

The corpus still has no proof of the finite lemma and none of its
failure.
