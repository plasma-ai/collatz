---
name: research/g2_divergence/growth_ceiling_l984/finite_game_and_transform
title: The finite game of L13506 and the transform of a self-similar measure
desc: |
  L13506 replaces the orbit by a game on the positive integers with
  free moves x -> 27x/8 and paid moves. A bound M_k <= A^(k+1) for the
  largest state after k paid moves gives the explicit form of L984,
  and it holds exactly when the Fourier transform of one self-similar
  measure decays like a power at the integers. The page has the forms
  of that estimate, what is proved toward it, and four limits of the
  route. The route replaces the hard link and does not shorten it.
tags: []
sources: []
created: 2026-12-04T00:05:43Z
updated: 2026-12-04T06:52:07Z
---

# The finite game of L13506 and the transform of a self-similar measure

[[research/g2_divergence/growth_ceiling_l984/_index|..]]

***

**A restatement of the target, with the orbit taken out; nothing here
proves it.**
[[research/g2_divergence/growth_ceiling_l984/_index|The research page of L984 has the target and its explicit form, which this route would give]].

## A finite game, and the Fourier transform of a self-similar measure

[[theory/g2_divergence/L13506_paid_move_game_even_step_floor/_index|L13506]]
(tier 0) takes the orbit out of the problem. Three odd steps multiply
`y` by `27/8` exactly, and three steps with an even one among them
multiply it by `9/8`, `3/8` or `1/8` and add at most `9/8`. Read as
moves on the positive integers, the first is a free move
`x -> 27x/8` and the others, after rescaling by a power of 3 and rounding,
are paid moves to a `y` with `|8y - 9x| <= 26`. L13506 allows more: a
paid move to any `y` with `|8y - 3^b x| <= 44`, `b` in `{2, 3, 4}`. With
`M_k` the largest state reachable from 1 with k paid moves, it proves
three things.

- Every shifted endpoint `x_T + 1`, `T = 3N`, is reachable with at most
  `E_T + ceil(log10(n + 1))` paid moves, so it is at most `M_k` for that
  k.
- A bound `M_k <= A^(k+1)` therefore gives
  `E_t >= c t - C (1 + ln n)` with `c = ln(3/2) / (ln 3 + ln A)`: the
  explicit form of L984.
- That bound holds exactly when `phi(m) <= C m^(-gamma)` at every
  positive integer m, where `phi` is the Fourier transform of the
  self-similar measure with the nine maps `x -> (8/3^b) x + d`,
  `d` in `{-1, 0, 1}`, and weights `1/4, 1/2, 1/4` on b and
  `1/8, 3/4, 1/8` on d.

In the game, the bound says one thing about walks. A paid move
multiplies the state by a factor between `9/52` and `125/8`, and a free
move by `27/8`, so `M_k <= A^(k+1)` for some A exactly when the number
of free moves on a walk is at most a constant times its number of paid
moves, plus a constant. A free move spends three units of the 2-adic
valuation, and only paid moves supply it. So the bound says: over k
paid moves the valuation gained is `O(k + 1)`. A paid landing is an
ordered sum of terms `2^a 3^b` with coefficients at most 44, one for
each paid move so far.
[[research/g2_divergence/growth_ceiling_l984/_index|This is the second item of "What would reopen the target" on the research page, with the orbit removed and the sum given an order and bounded coefficients]].

**Data.** `M_0, ..., M_7` are 1, 27, 1458, 531441, 18160335, 704848230,
80517031587 and 9286060974642, by exhaustive search, and walks give
lower bounds through `k = 14`, where `ln M_k / (k + 1)` is at least
4.22. Along those values the ratio rises from 1.65 to about 4.2 and is
not yet flat. At the values with `k >= 1`, `-ln phi(m) / ln m` is at
least 0.15.

*Reported, not rerun here.* The working text behind L13506 goes
further. By searches over congruence classes that it describes as
exhaustive, the lower bounds of clause (e) for `M_9, ..., M_13` are
the maxima themselves. L13506 states them as lower bounds, because
its evidence replays the walks and does not repeat those searches.
The programs of the searches are not in the repository.

**Forms of the estimate.**
[[theory/g2_divergence/L13515_game_bound_digit_forms/_index|L13515 (tier 0)]]
removes the choices from the game. The bound `M_k <= A^(k+1)` holds
exactly when one explicit integer recursion, which rounds `8n/3^b` to
the nearest integer, is at least `c ln n - C`; and exactly when sparse
sums of terms `a 3^h (8/27)^e` have 2-adic valuation linear in a cost.
The weaker bound `ln M_k <= C (k+1)^d` holds exactly when an integer
with D non-zero digits in the division by `27/8` has at most
`C' (1 + D)^s` bits; and exactly when a polynomial with k terms and
coefficients within 13 has valuation at most `C (1 + k)^s` at `8/27`,
with no bound on its degree. A bound for polynomials whose partial
sums have strictly increasing valuations would suffice for the weaker
one.

*Reported,* from the working text behind L13515 and from a second
reader of it. Nothing was rerun, and no program for these figures is
in the repository.

- The largest valuations of clause (d) of L13515, over polynomials
  with at most k non-zero coefficients, are `V(9) = 47` and
  `V(10) = 53`, from the second reader's list of every integer with
  at most ten non-zero digits. The claim's evidence has `V(1)` to
  `V(8)`.
- Let `D(m)` be the number of non-zero digits of clause (c) of
  L13515 and `Q_k` the largest m with `D(m) <= k`. Then
  `Q_8, ..., Q_12` are 3188646, 36320670, 454519836, 11322626067 and
  435282596901, and `Q_16 = 9917115800137074`. The bound
  `Q_k <= 10^k` holds through `k = 16` and fails at 17, where
  `Q_17 = 112962147160936356`.
- D can fall when a factor is added: `D(6^14) = 18` and
  `D(2 * 6^14) = 17`, and `D(8192) = 9` and `D(3 * 8192) = 8`.
- Two statements of the text that the second reader says it did not
  read. With `g(z) = (3 + cos(2 pi z))/4` and
  `P(m) = prod over j >= 0 of g((8/27)^j m)`, there are absolute
  `c, C > 0` with `c D(m) - C <= -ln P(m) <= C D(m)`; and
  `D(m + n) <= D(m) + D(n)`, with D extended to all integers by the
  same division. And the exponential bound holds exactly when
  `sum over n >= 1 of n F(n)^p` converges for some integer p, where
  F is a positive function given by one recursion over the three
  divisions of clause (a) of L13515, with fixed weights and no
  minimum. Its definition is not restated here.

**One ratio.**
[[theory/g2_divergence/L13516_one_ratio_digit_hypothesis/_index|L13516 (tier 0)]]
isolates the hypothesis (T): for every integer m, the phases
`m (2/3)^j` are at distance at least `eps` from the integers for at
least `c ln m` indices j. It is equivalent to a bound on the length of
a sequence `x -> (3x + a)/2` from 1 with few non-zero a, and to power
Fourier decay of the Bernoulli convolution of ratio `2/3` with a
biased coin. It follows from the bound `M_k <= A^(k+1)`, and it gives
`E_t >= c' sqrt(t) - C' sqrt(1 + ln(n + 2))`: a floor below the linear
one of L984 and far above the proved one. The same claim bounds `phi`
at the shifted endpoint of an orbit directly, so that decay
`exp(-a (ln m)^beta)` of `phi` at the integers gives a floor
`t^beta / ln t`. What is proved towards (T) is
[[theory/models_computation/tao_power_rate/L13511_rational_ratio_every_log_power/_index|L13511 (c)]]:
`A ln ln m` far phases, for every A. (T) is not known to give the bound
for the game.
[[research/g2_divergence/growth_ceiling_l984/one_ratio_numerals|A page has three reports on the numerals in base `-3/2` that carry (T): the least multiple of `6^R` whose numeral cuts into two integers has a cofactor of about `2^(2.7095... R)`; a residue of a root has at most one lift whose consecutive squares share an empty interval; and two such intervals can follow each other across `O(log b)` occupied columns]].

**Data on the paths of the one ratio (reports).** None of this was
rerun, and no program for it is in the repository. A path is a
sequence of positive integers from 1 with `2 x' = 3 x + a` and
`|a| <= 2`, as in clause (c) of L13516. An edge with a not 0 is
paid, and the cost of a path is its number of paid edges. In that
form (T) says that a path of cost k has at most `H (k + 1)` edges.

- *Longest paths.* The longest path of cost k has 13, 31 and 41
  edges at `k = 4, 8, 10`, by one exhaustive search, and 41, 51, 54
  and 60 edges at `k = 10, ..., 13` by a second reader of the
  source of L13516. When the digits are -1, 0, 1 and each state is
  the nearest integer to two thirds of the next one, the division of
  Remark 4.2 on the proof page of L13516, the longest path has 13,
  27, 33 and 68 edges at `k = 4, 8, 10, 18`.
- *Against a count of words.* Suppose that each of the
  `C(J, k) 4^k` choices of k paid places and their digits among J
  edges had a path with the probability `2^(-J)`. Then the longest J
  would be near `5.863... k`. For the division by nearest integers,
  with `C(J, k) 2^k` choices, it would be near `4.403... k`. The
  exact maxima above are below both. Searches that keep the best
  5,000 states at each cost give paths of at least 528 edges at
  `k = 100` and 797 at `k = 150`, and for the division by nearest
  integers at least 422 and 633. These are lower bounds, and they
  decide nothing about (T).
- *A longest path is a minimal zero sum.* Let a path of cost k have
  the largest number J of edges among the paths of cost k, and write
  `2^J x_J = 3^J + sum of a_i 2^(i-1) 3^(J-i)` over its paid edges
  i. No non-empty proper subfamily of the terms on the right has a
  sum divisible by `2^J`. If one had, it or its complement would
  hold `3^J` and leave out a paid term. That subfamily is a path of
  J edges and smaller cost. Paid loops from 1 to 1, which have
  `a = -1`, placed before it would give a path of cost k with more
  than J edges. The argument is from working notes with no second
  reader, and it was followed for this page. It bounds nothing by
  itself: the two residues 1 and -1 are a minimal zero sum at every
  modulus. It does not use that the odd parts of the terms are
  powers of 3 along one path.
- *Scores that vanish at integers of large cost.* For a prime l put
  `C_l(m) = sum over 0 <= j < l of ||m 2^j 3^(l-j) / (3^l - 2^l)||`.
  The same notes state that the end x of a path of cost k has
  `C_l(2x) <= 6 (k + 1)` for every l. So a lower bound for one of
  these scores at an integer would bound its cost from below. Let
  `P_h` be the product of `3^l - 2^l` over the primes l with
  `h <= l <= 2h`. At `m = 2^h P_h` every one of those scores is 0.
  The least cost of a path that ends at m is reported as 41, 165,
  310, 1604 and 5613 at `h = 8, 16, 26, 64, 128`, against 7, 15, 20,
  52 and 101 for `2^h`. So these scores have no lower bound in terms
  of the power of 2 that divides the integer, and the integers that
  show it are not cheap.

**Post-mortem.** The route replaces the link and does not shorten it.
The estimate is at least as strong as the explicit form of L984: it
bounds every walk of the game, and orbits give only a thin set of
walks; no converse is known. It carries the same arithmetic as the
staircase inequality. The elementary bound for `M_k` is doubly
exponential (a free run after a landing y has at most `log_8 y` moves)
and returns the logarithmic floor of the run bound. The Subspace
theorem at a fixed number of terms does better:
[[theory/g2_divergence/L13512_uniform_seed_even_step_floor/_index|L13512 proves ln ln M_k = o(k), and from it E_t >= A ln t - C_A (1 + ln(n + 2)) for every A]],
the floor of L983 with a constant that is uniform in the seed. Its
constants are not effective, and it stops at every multiple of `ln t`:
the argument takes R paid moves at a time, for any fixed R, and has no
control of its constant as R grows. For orbits, though not for the
game,
[[theory/g0_cycles/L13501_subexponential_odd_step_ceiling/_index|L13501 (i) passes every multiple of `ln t` and reaches `ln t ln ln t`]]:
it counts the fast crossings of the bit height over any number of
runs, with a quantitative Subspace theorem; and
[[research/g2_divergence/growth_ceiling_l984/counting_methods|L13534 reaches the squared logarithm, by the argument described under "Two-base digit methods" on the page on counting and digit methods]].
For general sums of terms
`2^a 3^b`,
[[theory/g1_tower/L1457_positive_sunit_uniformity_obstruction/_index|L1457 shows that no constant linear in the number of terms can hold]],
so a proof must use the order of the terms and the bound on the
coefficients. The same kind of estimate, exponential decay of a mean of
positive products over a random sequence of powers of 2 and 3, is the
open step of
[[research/models_computation/tao_power_rate/_index|the line on a power rate for the Syracuse offsets]],
where a model obeying that line's recursion decays faster than every
power of the depth but not exponentially
([[theory/models_computation/tao_power_rate/L1164_height_transfer_countermodel/_index|L1164]]).
Retrying this angle needs a bound for ordered sums with bounded
coefficients whose constant is linear in the number of terms, and by
L1457 its proof must fail for general sums. For a fixed number of terms
[[theory/models_computation/tao_power_rate/L13511_rational_ratio_every_log_power/_index|the chain lemma of L13511]]
gives the bound. With a linear constant, none is known.

**Four limits of the route, each with the object that shows it.**

- *One paid move at a time is exhausted.* Remark 4.3 of L13506's proof
  gives `ln M_(k+1) <= log2(3) ln((81 M_k + 44)/8)`: after a landing y,
  at most `log_8 y` free moves follow. That exponent is attained. For
  `L >= 1` let d be the residue of `8^(L+1)` modulo 27 of least
  absolute value, so `|d| <= 13`, and put `x = (8^(L+1) - d)/27`. The
  paid move with `b = 3` takes x to `8^L`, because
  `8 * 8^L - 27 x = d`, and L free moves then reach `27^L`, which is
  about `(27x/8)^(log2 3)`. So no inequality on one paid move and the
  free run after it improves the recursion. A better bound must act on
  two consecutive paid moves, or use how x was reached. L13512 acts on
  any fixed number of them and reaches `ln ln M_k = o(k)`.
- *abc lowers the base of the double exponential and no more.* Assume
  the abc conjecture, and put `alpha = log2 3`. Write a state after its
  free moves as `2^e 3^beta u`, with u prime to 6 and `e <= 2`, and the
  next paid landing as `8y = 3^b x + d = 2^N 3^gamma u'`. Here d is not
  0, and `gamma <= 3` once `beta >= 2`. The conjecture, applied after
  the common factor
  is removed, gives
  `N <= (1 + 2 eps) log2 u + eps alpha beta + C_eps`: the valuation
  gained is at most about the bits of the cofactor u. After the free
  run, `beta' = N + O(1)` and
  `log2 u' = alpha beta + log2 u - N + O(1)`. For
  `Psi = sqrt(alpha) beta + log2 u` this gives
  `Psi' <= sqrt(alpha) Psi + O(1)` when `N <= log2 u`, with equality at
  `N = log2 u`. So abc gives `ln M_k <= C (sqrt(alpha) + eps)^k`: the
  base drops from 1.585 to 1.259. The inequality at each paid move
  allows no more, because the choice `N = log2 u` at every move is
  consistent with it and multiplies both `beta` and `log2 u` by `alpha`
  every two moves.
- *The floor reaches only words with few even steps.* The floor that
  the game would give has slope `c = ln(3/2)/(ln 3 + ln A)`, and clause
  (e) of L13506 shows `A > 70`. So `c < 0.076`, whatever is proved
  later about `M_k`. A word whose even steps have density above 0.076
  satisfies the floor trivially. The blocks of
  [[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|L9960]]
  have even density `1/3`, those of
  [[theory/g2_divergence/L9400_binary_macro_ordinary_exclusion/_index|L9400]]
  have `2/7`, and the plateau blocks of
  [[research/spine_potential/g1_tower_kill_l527/log_depth_case/_index|the log-depth family]]
  have between `1/5` and 0.37. The game says nothing about those
  classes.
  [[research/g2_divergence/growth_ceiling_l984/floor_by_constant|A page on the floor at named constants reports that a linear floor with a constant above `1/3` would exclude the words of L9960 and of L9400, and one above `2/7` those of L9400]].
- *The game does not see the sign.* The blocks of L9960 in the native
  coordinate, `x -> (9x + 5)/8` and `x -> (9x + 7)/8`, are paid moves
  with `b = 2`. So are `x -> (9x - 15)/8` and `x -> (9x - 21)/8`, which
  fix 15 and 21. A run of either pair is a walk with no free move, and
  the bound on `M_k` constrains only free moves. So no statement about
  `M_k` separates the blocks of L9960 from a pair of maps with positive
  integer fixed points.

*Report,* not checked here: the reduction of a statement on orbits to
the decay of a transform does not extend to a class of words of
positive entropy. For entropy h and growth `lam` a step, the reduction
needs a decay exponent `gamma` with `gamma lam > h`, while the
dimension of the matching measure is at most `h/lam` and a decay
exponent is at most half the dimension. It works for L984 because the
words near `1^t` have entropy 0.

*Report,* with proofs that have had no independent reading: the
polynomial form of the bound has a statement with no choices in it. Put
`S(n) = floor((8n + 13)/27)`, the nearest integer to `8n/27`. For
`m >= 1` divide repeatedly, `q_0 = m` and `q_(j+1) = S(q_j)`, until 0,
and let `D(m)` be the number of non-zero digits `8 q_j - 27 q_(j+1)`,
which lie between -13 and 13. Then `ln M_k <= C (k + 1)^d` for some C
and d exactly when `ln(1 + m) <= C' (1 + D(m))^s` for some `C'` and s.
Equivalently, the 2-adic valuation of `P(8/27)` is bounded by a
polynomial in the number of non-zero coefficients of P, for every
integer polynomial P with non-zero constant term and coefficients at
most 13 in absolute value, whatever its exponents. This is a statement
about every positive integer and one division. It is open, and it is a
restatement of the polynomial bound, not a step toward it.
