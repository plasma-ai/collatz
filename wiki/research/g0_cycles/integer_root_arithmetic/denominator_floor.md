---
name: research/g0_cycles/integer_root_arithmetic/denominator_floor
title: Denominator floors on window words with a block norm lemma and a seam exclusion
desc: |
  Reports and proved denominator floors for window words. DEN asks log2
  q(w) >= c n / gcd(n, K) - C log2(2n) for primitive narrow-window words
  (gives L526 if C/c <= 2500, least cycle ratio > 7445.36); gcd-free form
  is refuted by L13520. General DEN is open; L13575, L13576, L13577 prove
  g-free repeat-discrepancy, low-complexity and Hamming-2r floors,
  all-levels (j >= 3) letter-valid r = 1, 2, 3 closure, and signed
  dual-lattice/L_M kernel barriers.
tags: []
sources: []
created: 2026-12-04T02:05:47Z
updated: 2026-12-24T11:57:56Z
---

# Denominator floors on window words with a block norm lemma and a seam exclusion

[[research/g0_cycles/integer_root_arithmetic/_index|..]]

***

**This page records the denominator floor DEN on window words that would
give L526, the thresholds computed for it, Lemma B+, and the proved
repeat-discrepancy floors, letter-valid seam exclusions, and dual-lattice
barriers beside it. General DEN remains open.**

The target is
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526: every positive periodic point of the shortcut map is 1 or 2]].
A primitive word with `2^n > 3^K` is the word of a cycle in the
positive integers exactly when its rational cycle has denominator 1. A
denominator floor is a lower bound for the logarithm of that
denominator, on a class of words that holds the word of every cycle
other than `{1, 2}`. The page has five parts:

- the floor DEN, and why DEN with `C/c <= 2500` would give L526;
- the form without the greatest common divisor, which L13520 refutes;
- a quadratic form at `q = 1`;
- Lemma B+, a norm bound for words made of blocks of one cell;
- an exclusion of the balanced word of a coprime cell with few seams
  moved, compared with a door of L372 on the same words.

## Setting

The notation is that of
[[theory/g0_cycles/L13519_cycle_repeat_separation/_index|L13519, which separates two positions of a cycle that read the same letters]],
and of
[[theory/g0_cycles/L13520_saturated_words_below_linear_denominator_floor/_index|L13520, which builds saturated words with small denominators]].
`T(x) = x/2` at an even step and `T(x) = (3x + 1)/2` at an odd step. A
word `w` of n letters 0 and 1 has K ones, at the positions
`j_0 < ... < j_(K-1)`. Put `theta = log_2 3` and

    Delta = 2^n - 3^K,    rho(w) = sum_(r<K) 3^(K-1-r) 2^(j_r),
    x_s = rho(sigma^s w) / Delta,    q(w) = Delta / gcd(Delta, rho(w)),

with `sigma^s w` the word rotated to begin at its letter s. `Delta > 0`
except in the last part, which says so. The `x_s` are the states of the
rational cycle on which w says which branch is taken, and `q(w)` is
their common denominator. `x_max(w)` is the greatest state, and
`l_rep(w)` is the greatest l for which two different cyclic positions
of w begin with the same l letters. The word is **primitive** when no
rotation by `0 < s < n` fixes it, **in the window** when
`0 < n - K theta < 1/4`, and **saturated** when
`l_rep(w) <= log_2 x_max(w)`. Write `g = gcd(n, K)`.

A **nontrivial cycle** is a cycle of T in the positive integers other
than `{1, 2}`. The arguments below use four facts, each as its source
states it.

- **The word of a cycle.**
  [[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2 gives the cycle equation `x_0 Delta = rho(w)`, with `K >= 1` and `Delta > 0`]].
  Read once over its least period, a nontrivial cycle has a primitive
  word, since two equal rotations of the word would give two equal
  states. So its word is primitive with `q(w) = 1`.
- **The window.** Let (H68) be the hypothesis that the orbit of every
  positive integer below `2^68` contains 1.
  [[theory/g0_cycles/L13496_collective_cycle_margin/_index|L13496 (b) shows that under (H68) every nontrivial cycle has `n = ceil(K theta)` and `n - K theta < 1/4`]].
  So under (H68) its word is in the window, and its least element is at
  least `2^68`.
- **The length of a cycle.**
  [[../library/hercher_2023_no_mcycles_91/_index|Hercher's Corollary 24, in the last row of its Table 1, gives every nontrivial cycle more than `7.20 * 10^10` odd elements]];
  the statement is published and rests on a reported computation.
  [[theory/g0_cycles/L46_records_are_rungs/_index|L46 (T7) has `K >= 72,057,431,991` and `n >= 114,208,327,604` under the hypothesis that every positive integer up to `2^68` reaches 1]],
  at tier 0. Either gives `n > K theta > 1.141 * 10^11`.
- **The measure.**
  [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 gives `|theta - p/k| > 1 / (360 k^14.3)` for all integers p and `k >= 1`]],
  where `k^14.3` means `k^(143/10)`.

## The floor DEN and the forms beside it

For real `c > 0` and `C >= 0`:

- **DEN(c, C).** Every primitive word in the window satisfies the bound
  `log_2 q(w) >= c n / g - C log_2(2n)` for its denominator.
- **INV(c, C).** Every primitive saturated word in the window satisfies
  the bound `log_2 q(w) >= c n - C log_2(2n)`, with no division by g.
- **The quadratic form with constant C.** Every primitive word in the
  window with `q(w) = 1` has `n / g <= C (log_2(2n))^2`.

The names DEN and INV are those that the earlier write-ups give to
these statements. Those write-ups aim at `c = 1/25` and `C = 4`. What
is reported:

| Statement | Would give L526 when | Reported state |
| --- | --- | --- |
| DEN(c, C) | `C/c <= 2500` | no proof for any `c > 0`, and no word on which it fails |
| INV(c, C) | `C/c <= 3 * 10^9` | false for every `c > 0` and every C, by L13520 |
| the quadratic form | `C <= 183.56` | no proof for any C |

Each of the three implications assumes (H68) and uses the length of a
cycle. The first and the third also use L328.

## Why DEN with `C/c <= 2500` would give L526

Assume (H68) and DEN(c, C), and suppose that a nontrivial cycle exists,
with word w.

**Step 1, the reduced cell.** `q(w) = 1`, so DEN gives
`c n / g <= C log_2(2n)`. Put `p = n/g` and `k = K/g`. They are
coprime, and

    p / log_2(2 g p) <= C/c.                                        (1)

**Step 2, what the window asks of the cell.** Put `eta' = p - k theta`.
Then `n - K theta = g eta'`, so `0 < g eta' < 1/4`. Hence
`0 < eta' < 1/4`, which gives `p = ceil(k theta)`, and
`g < 1/(4 eta')`. Put `G = floor(1/(4 eta'))`; it depends on the pair
`(p, k)` only, and `g <= G`. The length of the cycle gives
`g p = n >= N_0` with `N_0 = 114,000,000,000`, so `G p >= N_0`. Call a
coprime pair `(p, k)` with `p = ceil(k theta)` and `G p >= N_0` an
**eligible cell**.

**Step 3, the least ratio.** The left side of (1) decreases as g
grows, so it is at least `p / log_2(2 G p)`. Hence

    C/c >= min over eligible cells (p, k) of  p / log_2(2 G p).     (2)

**Step 4, the minimum.** The reported minimum of the right side of (2)
lies between `7445.363351163` and `7445.363351164`. It is taken at one
cell,

    (p, k) = (301994, 190537),    G = 2,686,304,    G p = 811,247,690,176,

where `eta'` lies between `9.3064654348 * 10^-8` and
`9.3064654349 * 10^-8`. The minimum is found in two parts.

*The cells with `k <= 3,000,000`.* There are 8 eligible cells. A second
reader enclosed `theta` between two consecutive multiples of `10^-32`
and with that enclosure decided each ceiling, each `G` and each
comparison of two ratios.

*The cells with `k > 3,000,000`.* By L328,
`eta' = k (p/k - theta) > 1 / (360 k^13.3)`, so `g < 90 k^13.3`. As
`k < p` and `log_2 180 < 8`,

    log_2(2 g p) < log_2 180 + 13.3 log_2 k + log_2 p < B(p),
    B(p) = 8 + 14.3 log_2 p.

The function `p / B(p)` increases for `p >= 2^22`. Here
`p > k theta > 2^22`, and `2^22 / B(2^22) > 7446`. So every such cell
has a ratio above 7446.

**Step 5.** If `C/c <= 2500`, then (2) is false. So there is no
nontrivial cycle.

The number 2500 was chosen well below the minimum. The argument gives
L526 for every `C/c` below `7445.363351163`.

## The form without the greatest common divisor

**INV with `C/c <= 3 * 10^9` would give L526.** Assume (H68). The word
of a nontrivial cycle is primitive, in the window, and has
`q(w) = 1`.
[[theory/g0_cycles/L13519_cycle_repeat_separation/_index|L13519 gives `2^(l_rep) < x_max` for the word of a cycle in the positive integers]],
so the word is saturated. INV then gives `c n <= C log_2(2n)`. But
`n >= 1.141 * 10^11`. At `n = 1.141 * 10^11`, `2n < 2^38` and
`n / 38 > 3 * 10^9`, so `n / log_2(2n) > 3 * 10^9`; and
`n / log_2(2n)` increases with n. So `C/c > 3 * 10^9`. The second
reader places the ratio at `n = 114,100,000,000` between
`3,023,997,887.8603` and `3,023,997,887.8604`.

**L13520 refutes INV.**
[[theory/g0_cycles/L13520_saturated_words_below_linear_denominator_floor/_index|L13520 shows that for every `c > 0` and every C some primitive saturated word in the window has `log_2 q(w) < c n - C log_2(2n)`]].
That is the negation of INV(c, C). Its clause (a) is one explicit word
with `log_2 q(w) < n/25 - 4 log_2(2n)`, which refutes INV(1/25, 4).

**L13520 does not refute DEN.** DEN divides n by `g = gcd(n, K)`, and
every word of L13520 has a large g.

- The word of clause (a) has `g = 420`, so `n / g = 16295`. Of this
  word DEN(1/25, 4) asks only that `log_2 q(w)` be at least
  `16295/25 - 4 log_2(2n)`, a number below 557. By the clause the word
  has `log_2 q(w) >= 260717`, far above that.
- The words of clause (b) have `g = G`, the product of the first j odd
  primes. The clause bounds `log_2 q(w) / n` from above, and it says
  that `q(w)` does not divide the least common multiple of the numbers
  `2^(bd) - 3^(kd)` over the proper divisors d of G. It names no word
  on which DEN fails, and it does not prove DEN on the family.

L13520's own page says that its constructions give nothing for coprime
n and K.

**The division by g is needed without saturation too.**
[[theory/g0_cycles/L1052_large_minimum_nearfull_conductor_gcd/_index|L1052 has primitive words with `gcd(n, K) > 1` and `n ln 2 - K ln 3` tending to 0 on which `log gcd(Delta, rho) / log Delta` tends to 1]].
From some point on these words are in the window, and
`log_2 q(w) = o(n)` on them. So no bound
`log_2 q(w) >= c n - C log_2(2n)` with `c > 0` holds on all primitive
words in the window.

**What is left.** The corpus has no proof of DEN for any `c > 0` on all
primitive window words and no word on which DEN fails. Its case `g = 1`,
for coprime n and K, is the case that the Roadmap of L13520 calls untouched.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/block_norms_and_family_census|A reported census of the cycles of the maps `3x + q` bounds the constant of DEN]]:
a cycle with `q = 343` in the coprime cell `(149, 94)` shows that
DEN(c, 0) needs `c <= log_2(343) / 149`, which is below 0.0566 (just above
the coprime window counting threshold `eta* = 1 - H(1/theta) > 0.05004`,
where `log_2(Delta / binom(n, K)) = eta* n - O(log n)`).

Two proved claim cards mark the exact reach of repeat-discrepancy and
lattice methods on DEN:

- [[theory/g0_cycles/L13575_repeat_discrepancy_denominator_floor/_index|L13575 (tier 0)]]
  proves the exact `g`-free height ceiling `H(w) <= 2^(D_+(w) - 1) t/|t - 1|`
  and master forward-backward floor `q(w) > 2^(l_sep(w)) / H(w)` for all
  `g = gcd(n, K)` and either sign of `Delta`, yielding a linear denominator
  floor for all low-complexity words (`p_w(l) <= C l + B`, `D_+(w) <= delta n`)
  and all arbitrary-magnitude Hamming-`2r` perturbations of balanced words
  (`D_+(w) < (r + 1) n / K`).
- [[theory/g0_cycles/L13577_signed_dual_lattice_l1_barrier/_index|L13577 (tier 0)]]
  shows that relaxing step B (`L13570`) to the signed cross-polytope
  `||lambda||_1 <= 1` fails at `K = 10` on `w = (1, 1, 2, 1, 2, 2, 1, 2, 2, 2)`
  (`Delta = q(w) = 6487`, `min_{t != 0} ||h_sig(t)||_1 = 6867/6487 > 1`),
  and proves exact covolume and `lambda_K(L_M)` bounds on the congruence
  lattice `L_M = {c in Z^K : 2^M | c . X}` showing that generic
  `lambda_K(L_M)` bounds collapse tautologically onto the cycle-relation
  hyperplane `H_X` without an external word-structure input.

## The quadratic form at `q = 1`

Assume (H68) and the quadratic form with constant C, and suppose that
a nontrivial cycle exists. Steps 1 to 3 above, with
`p <= C (log_2(2 g p))^2` in place of (1), give

    C >= min over eligible cells (p, k) of  p / (log_2(2 G p))^2.   (3)

The reported minimum of the right side of (3) lies between
`183.558068805` and `183.558068806`, at the same cell
`(301994, 190537)`. It is found as in step 4, with a later cut. The
second reader found 489 more eligible cells with
`3,000,000 < k <= 22,000,000`. For `k > 22,000,000`, `p > 2^25`, and
`p / B(p)^2` increases for `p >= 2^22`, so
`p / B(p)^2 >= 2^25 / B(2^25)^2 > 184`.

So the quadratic form would give L526 for every C below
`183.558068805`. The earlier write-ups state the threshold as
`C < 183.56`. That is not what (3) gives: a constant between the
minimum and 183.56 admits the cell `(301994, 190537)`. The second
reader's repair is one more step. By the scan this is the only
eligible cell with a ratio of at most 183.56, and it cannot hold a
cycle.
[[theory/g0_cycles/L3_cycle_product_identity/_index|L3 (ii) gives `0 < n ln 2 - K ln 3 < K / (3 x_min)` for a cycle with least element `x_min`]],
and `x_min >= 2^68` under (H68). Dividing by `g ln 2`,

    eta' < k / (3 ln 2 * 2^68) < k / 2^69 = 190537 / 2^69,

which is below `10^-15`, while `eta' > 9.3 * 10^-8` at this cell. With
this step the quadratic form would give L526 for every
`C <= 183.56`.

The earlier write-ups reach the quadratic form from two statements,
one on the spread of a cycle and one on its number of circuits, which
together give this form and not DEN. Those two statements are not
reported here.

**Standing of these three parts.** *Report, not derived here.* The
statement DEN and its reduction are from earlier write-ups, which say
that the least ratio was recomputed twice and that no one had read
the derivation line by line. Their program used floating point, with
a decimal recomputation of the small margins, and stopped at
`k = 3,000,000`. A second reader then rebuilt the three implications
with a program of its own, in rational arithmetic, and reported the
intervals given above. It marked the implications as true after one
repair, which is the further step for the quadratic form. That reader
was given five items of one write-up and marked each of them as true
after a repair that it states; three of the five are on this page.
No one has read the second reader's reconstruction. The steps above
were followed as they are written here. The figures of the cell
`(301994, 190537)` and the counts of 8 and 489 eligible cells were
recomputed for this page in decimal arithmetic of 80 digits, without
certified error bounds, and agree; that recomputation is not retained
and is not a review. Nothing here has a tier.

## Lemma B+, a norm bound for words made of blocks of one cell

In this part g is the number of blocks, as in the sources. It divides
`gcd(n, K)`, and it equals `gcd(n, K)` when `n_1` and `K_1` are
coprime.

Fix a cell `(n_1, K_1)` with `K_1 >= 1` and
`X = 2^(n_1) > Y = 3^(K_1)`. A **block** is a word of `n_1` letters
with `K_1` ones. Let `w = v_0 v_1 ... v_(g-1)` be a concatenation of
`g >= 2` blocks, so that `n = g n_1`, `K = g K_1` and
`Delta = X^g - Y^g`. Suppose that the numerators of the blocks lie in
a band:

    rho(v_t) = r + delta c_t,    0 <= c_t <= D,    delta = 2^i 3^j,

with integers r, `c_t`, D and `i, j >= 0`. For a divisor `e > 1` of g
let `zeta_e` be a primitive e-th root of unity, and put

    alpha_e = sum_(t<g) c_t zeta_e^t,
    Phi_e(X, Y) = product of (X - zeta Y) over the primitive e-th roots zeta.

`Phi_e(X, Y)` is a positive integer, with `Phi_1(X, Y) = X - Y`, and
[[theory/g0_cycles/L80_primitive_part_effectivity/_index|L80 (i) has the factorisation of `X^g - Y^g` into the numbers `Phi_e(X, Y)` over the divisors e of g]].
`N` is the norm from the field of `zeta_e` to the rationals, and `phi`
is Euler's function.

**Lemma B+.**

- (i) If `alpha_e` is not 0, then `gcd(rho(w), Phi_e(X, Y))` divides
  `N(alpha_e)`, and `|N(alpha_e)| <= (g D / 2)^phi(e)`.
- (ii) For every set S of divisors `e > 1` of g with `alpha_e` not 0,
  the bound (4) holds.
- (iii) If the blocks are not all equal, then `alpha_e` is not 0 for
  some divisor `e > 1` of g.

The bound is

    log_2 q(w) >= sum_(e in S) ( log_2 Phi_e(X, Y) - phi(e) log_2(g D / 2) ).   (4)

**Proof.**

*The numerator of a concatenation.* Let u be a word of a letters and
v a word with k ones. In `rho(u v)` each one of u is followed by k
more ones than in `rho(u)`, and each one of v stands a places later
than in `rho(v)`. So `rho(u v) = 3^k rho(u) + 2^a rho(v)`, and by
induction

    rho(w) = sum_(t<g) rho(v_t) X^t Y^(g-1-t).                      (5)

*The quotient ring.* Let `I` be the ideal of the ring `Z[zeta_e]`
generated by `X - zeta_e Y`. Its index is the norm of its generator,
which is `Phi_e(X, Y)`. This number divides `Delta`, which is prime to
6, so it is prime to X, to Y and to `delta`. In the quotient ring
`Z[zeta_e] / I` the integer `Phi_e(X, Y)` is 0, because the ring has
that many elements. So Y is invertible there, and
`zeta_e = X Y^(-1)`. Hence every class holds an integer. The map from
the integers modulo `Phi_e(X, Y)` to `Z[zeta_e] / I` is onto, between
two rings with the same number of elements, so it is an isomorphism.

*The image of the numerator.* Modulo `I`, `X^t = zeta_e^t Y^t`. So (5)
gives, modulo `I`,

    rho(w) = Y^(g-1) sum_(t<g) (r + delta c_t) zeta_e^t = Y^(g-1) delta alpha_e,

because `sum_(t<g) zeta_e^t = 0`: e divides g and `zeta_e` is not 1.
The factor `Y^(g-1) delta` is a unit modulo `I`.

*The greatest common divisor.* `gcd(rho(w), Phi_e(X, Y))` is the
number of elements of the ring of integers taken modulo
`Phi_e(X, Y)` and modulo `rho(w)` at once. By the isomorphism and the
last display, it is the index in
`Z[zeta_e]` of the ideal generated by `alpha_e` and `I`. If `alpha_e`
is not 0, that ideal contains the ideal generated by `alpha_e` alone,
whose index is `|N(alpha_e)|`. So the gcd divides `N(alpha_e)`.

*The size of the norm.* For a primitive e-th root `zeta`, the
conjugate of `alpha_e` is
`sum_(t<g) c_t zeta^t = sum_(t<g) (c_t - D/2) zeta^t`, again because
the powers of `zeta` sum to 0. Each `|c_t - D/2|` is at most `D/2`,
so each conjugate has modulus at most `g D / 2`. The norm is a
product of `phi(e)` conjugates. This is (i).

*From the factors to `q(w)`.* Fix a prime number `ell`. Let `a_e` be
the exponent of `ell` in `Phi_e(X, Y)` and b its exponent in
`rho(w)`. The exponent of `ell` in `q(w)` is the larger of 0 and
`sum_(e | g) a_e - b`. The product over `e in S` of the numbers
`Phi_e(X, Y) / gcd(rho(w), Phi_e(X, Y))` has the exponent
`sum_(e in S) max(a_e - b, 0)`. If no `a_e` with `e in S` exceeds b,
this is 0. If some do, it is at most the sum of those `a_e` minus b
once, hence at most `sum_(e | g) a_e - b`. So that product divides
`q(w)`, even when two of the numbers `Phi_e(X, Y)` share a prime.
With (i),

    q(w) >= product over e in S of  Phi_e(X, Y) / |N(alpha_e)|
         >= product over e in S of  Phi_e(X, Y) / (g D / 2)^phi(e),

which is (4).

*Unequal blocks.* Suppose that `alpha_e = 0` for every divisor
`e > 1` of g. Then the polynomial `sum_(t<g) c_t T^t` vanishes at
every g-th root of unity other than 1, so `1 + T + ... + T^(g-1)`
divides it. Its degree is at most `g - 1`, so it is a constant
multiple of that polynomial, and all the `c_t` are equal. Then all
the `rho(v_t)` are equal. A block is determined by its numerator: the
exponent of 2 in `rho(v)` is the position `j_0` of the first one,
and after `3^(K_1 - 1) 2^(j_0)` is subtracted the exponent of 2 in
what is left is `j_1`, and so on. So all the blocks are equal. This
is (iii). ∎

**When a term of (4) is positive.** The term of e is positive exactly
when

    g D / 2 < Phi_e(X, Y)^(1/phi(e)).                               (6)

Each factor `X - zeta Y` of `Phi_e(X, Y)` has a modulus above `X - Y`
and at most `X + Y`. So the right side of (6) is at most `X + Y`, and
no term is positive once `g D >= 2 (X + Y)`. The write-up that first
stated the lemma says that the bound is empty once `g D >= 2 Y`. It
reaches that by taking `Phi_e(X, Y)` to be `Y^phi(e)`, a step it
marks as not written out. As written, that cutoff is false; (6) is
the second reader's correction.

**The counterexample to the cutoff `g D >= 2 Y`.** Take the cell
`(4, 1)`, so `X = 16` and `Y = 3`, and the two blocks `1000` and
`0001`. Their numerators are 1 and 8, so `g = 2`, `r = 1`,
`delta = 1`, `(c_0, c_1) = (0, 7)` and `D = 7`. Here
`g D = 14 > 2 Y = 6`. But `alpha_2 = c_0 - c_1 = -7`, and
`Phi_2(X, Y) = X + Y = 19 > 7`. So the term of `e = 2` is positive,
and the lemma gives `q(w) > 1`. In fact the word `10000001` has
`Delta = 247`, `rho(w) = 131` and `q(w) = 247`. A larger `delta`
cannot make the band narrower, since 7 has no factor 2 or 3.

**Where the lemma stops.**
[[research/g0_cycles/uniform_gcd_cycle_exclusion/block_norms_and_family_census|The page on the block norm lemma and the census of `3x + q` reports where the lemma stops]].
A word made of blocks that are not all equal, if it is the word of a
cycle in the positive integers, has `D >= X`. So it lies outside the
range `g D < 2 Y`, and for `g >= 4` outside every range in which a
term of (4) is positive.

**Standing of Lemma B+.** *Report, not derived here.* The lemma and
its proof are from an earlier write-up. Its author tested (i) by
program with `delta = 1` only, and stated the false cutoff. A second
reader rebuilt the proof, kept (i), (ii) and (iii), replaced the
cutoff by (6) and gave the counterexample. No one has read that
reconstruction. The proof above is the reconstruction with its steps
written out; each step was followed as written here, and the
counterexample was recomputed. That is not a review. Nothing here
has a tier.

## Balanced words with few seams moved

In this part `Delta` may have either sign, and r is the number of
seams moved; the sources write D for it.

Let `n > K >= 1` be coprime. The **balanced word** of the cell
`(n, K)` has its ones at the positions `P_i = floor(i n / K)` for
`0 <= i < K`. Extend the positions to every integer i by
`P_(i+K) = P_i + n`. A **signed unit seam move** at i puts `P_i + 1`
or `P_i - 1` in the place of `P_i`. Let

    P'_i = P_i + d_i,    d_i in {-1, 0, 1},    d_(i+K) = d_i,

with at most r of the numbers `d_0, ..., d_(K-1)` different from 0,
and suppose that `P'_i < P'_(i+1)` for every i. Then
`P'_0, ..., P'_(K-1)` are K different positions modulo n, and they
are the ones of a word `w'` of n letters. The condition
`P'_i < P'_(i+1)` says that every gap between two successive ones
stays positive. The sources call such a word letter-valid.

**Statement.** If `r + 1 <= n / (14.3 log_2 n + 16)`, then `Delta`
does not divide `rho(w')`. So no rotation of `w'` is the word of a
cycle of T in the integers, positive or negative.

For `r = 1, 2, 3` the condition first holds at `n = 262, 423, 591`.
The sources call the statement C3.

**Proof.** Three steps.

*Step 1, a repeat: `l_rep(w') >= ceil(n / (r + 1)) - 2`.* The letter
of the balanced word at the site s is 1 exactly when
`s = floor(i n / K)` for some i. That holds when some multiple of n
lies in the interval from `s K` to `s K + K - 1`, which holds when
`y_s = -s K mod n` is less than K. The letter at the site `s + t` is
then 1 exactly when `y_s - t K mod n` is less than K. So the l
letters from the site s on are a function of `y_s`, and as `y_s` goes
through the integers modulo n in order this function changes only
when `y_s` passes one of the `l + 1` values
`0, K, 2K, ..., l K mod n`. Hence the balanced word has at most
`l + 1` different cyclic factors of length l, for every `l < n`.

A seam move changes the letters at two adjacent sites only. The l
letters from a start s on include one of two given adjacent sites for
at most `l + 1` starts s. The sites where `w'` and the balanced word
differ lie among the 2r sites of the r moves, whether or not two
moved seams are adjacent. So for all but at most `r (l + 1)` starts
s, the two words have the same l letters from s on. If
`n > (r + 1)(l + 1)`, more than `l + 1` starts are left, and two of
them begin with the same l letters of `w'`. The largest such l is
`ceil(n / (r + 1)) - 2`.

*Step 2, the height: `H < 2^12 n^14.3`, where `H` is the greatest
`|x_s|` and `x_s = rho(sigma^s w') / Delta`.* The states satisfy
`x_(s+1) = x_s / 2` at a letter 0 and `x_(s+1) = (3 x_s + 1)/2` at a
letter 1, as in L13519's proof. After a letter 0 the absolute value
is halved. So `H` is taken at a state that follows a letter 1, that
is at the rotation that begins just after the one at some `P'_i`.
The ones of that rotation are at the positions
`P'_(i+j) - P'_i - 1` for `1 <= j <= K`, so its numerator is

    sum_(j=1..K) 3^(K-j) 2^(P'_(i+j) - P'_i - 1).

Now `P_(i+j) - P_i < j n / K + 1`, and the two moves add at most 2.
So `P'_(i+j) - P'_i - 1 < j n / K + 2`. Put `t = 2^(n/K) / 3`, so
that `|Delta| = 3^K |t^K - 1|`. Then

    H < 4 (sum_(j=1..K) t^j) / |t^K - 1| = 4 t / |t - 1|.

By L328, `|n/K - theta| > 1 / (360 K^14.3)`, so the absolute value of
`ln t = ln 2 (n/K - theta)` is more than `ln 2 / (360 K^14.3)`. If
`t > 1`, then `t / (t - 1) = 1 + 1/(t - 1)`, which is at most
`1 + 1/ln t`. If `t < 1`, then `t / (1 - t) = 1 / (1/t - 1)`, which
is at most `1 / ln(1/t)`. Both use `e^u - 1 >= u`. In both cases

    H < 4 (1 + 360 K^14.3 / ln 2) < 2^12 n^14.3,

the last step because `360 / ln 2 < 520` and `1 <= K < n`.

*Step 3, the separation: if `Delta` divides `rho(w')`, then
`H > 2^(l_rep(w'))`.* The identity
`2 rho(sigma w) = 3^(w_0) rho(w) + w_0 Delta`, in which `w_0` is the
first letter of w, shows that `gcd(Delta, rho)` is the same for every
rotation, because `Delta` is prime to 6. So every `x_s` is an
integer. None is 0, all have the sign of `Delta`, and the letter at s
is the parity of `x_s`. The word `w'` is primitive: a word that a
rotation fixes is a power `u^e` with `e > 1`, and e would divide both
n and K. Take two different positions s and s' that begin with the
same `l = l_rep(w')` letters, a of them equal to 1. If `x_s = x_s'`,
the two orbits agree from there on, so the two rotations of `w'` are
equal, which primitivity forbids. Subtracting the two orbits step by
step, as in L13519,
`2^l (x_(s+l) - x_(s'+l)) = 3^a (x_s - x_s')`. So `2^l` divides
`x_s - x_s'`, which is not 0, and `|x_s - x_s'| >= 2^l`. The two
states have the same sign, so `H > |x_s - x_s'|`.

*The end.* Under the condition of the statement,
`l_rep(w') >= n / (r + 1) - 2 >= 14.3 log_2 n + 14`. So
`2^(l_rep(w')) >= 2^14 n^14.3 > H` by step 2. By step 3, `Delta`
does not divide `rho(w')`. ∎

**What the second reader changed.** The earlier write-up has the
repeat bound `(n - 4r)/(r + 1) - 2`, and for the height it says that
the greatest state of `w'` is at most twice that of the balanced
word. The second claim is false. At the cell `(8, 5)` the ones of the
balanced word are at `0, 1, 3, 4, 6`. Moving them by
`-1, -1, 1, 1, 0` puts them at `7, 0, 4, 5, 6` modulo 8 and raises
the greatest state from `842/13` to `1688/13`, which is more than
twice `842/13`. The second reader has
another example inside the condition of the statement, at the cell
`(1539, 971)`: the ones `i = 1, 3, 5` moved up and `i = 305, 306`
moved down. Step 2 replaces the false claim, and step 1 is the
reader's own count. The condition and the conclusion are as in the
earlier write-up.

**What the statement does not cover.**

- Words with a gap that is not positive after the moves. They are
  not words of letters 0 and 1, and steps 1 and 3 say nothing of them.
- Two or more unit moves at one seam. Step 2 uses `|d_i| <= 1`.
- Cells with `gcd(n, K) > 1`.
- Any r above `n / (14.3 log_2 n + 16) - 1`. With `r >= 1` that
  leaves out every cell with `n < 262`.

**Reported data below the condition.** The second reader listed every
choice of two signed unit moves at two different seams with positive
gaps, at the cells `(8, 5)`, `(19, 12)`, `(65, 41)` and `(84, 53)`.
It reports 15, 92, 1,131 and 1,895 such choices, and that `Delta`
divides `rho(w')` for none of them. These counts were not rerun.

### Comparison with the door on r distinct signed unit seams

[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/_index|The door of L372 on r distinct signed unit seams]]
asks for a usable depth for three distinct signed unit moves
and records the formal exceptions at level three.
[[theory/g0_cycles/L576_uniform_area2_exclusion/_index|L576]] proves nondivisibility for two distinct moves
from level four on, and for positive gaps at level three.
[[theory/g0_cycles/L372_area1_shell/_index|L372]] treats one unit change from level three on.

**The objects, as far as they were compared.** The statement of L576
and the first section of its proof define the words, and the door
takes its definitions from L576. They were compared with the
definitions above on four points.

1. *The letters.* There a word is a list `(e_0, ..., e_(q-1))` of
   positive integers, the numbers of halvings after each odd step,
   with the heights `E_m = e_0 + ... + e_(m-1)` and the numerator
   `sum_(m<q) 3^(q-1-m) 2^(E_m)`. It is the word of letters 0 and 1
   with its ones at `E_0, ..., E_(q-1)`. That word has `n = E_q`
   letters and `K = q` ones, and the two numerators are the same sum.
   The level j is the cell `(n, K) = (p_j, q_j)`, and the number
   `D_j` of the door is `Delta`.
2. *The move.* There a seam move `(s, d)`, with `d = 1` or `d = -1`,
   sends the pair `(e_(s-1), e_s)` to `(e_(s-1) + d, e_s - d)`.
   In periodic coordinates this moves the selected position
   $P_s$ to $P_s+d$. At a fixed cut the prefix heights become
   $E_i+d_i-d_0$, where $d_i$ is the signed change at $i$.
   A change at the cut subtracts $d_0$ from every interior
   prefix in addition to any change there.
3. *The base word.* There it is a rotation of `s_j`, where
   `s_0 = (1)`, `s_1 = (2)` and `s_j = s_(j-1)^(a_j) s_(j-2)`. The
   statement of L372 calls its necklace the balanced necklace at
   `(q_j, p_j)`. Here it is the word with its ones at
   `floor(i n / K)`. The rotation for all convergents follows
   from [[theory/g0_cycles/L13576_christoffel_letter_valid_unit_seam_closure/_index|L13576 (1)]] for $j\ge2$ and directly
   from the one-letter words at the first two levels.
4. *Valid letters.* There a word is letter-valid when every letter is
   positive after the moves. Above, that is the condition that
   `P'_i < P'_(i+1)` for every i.

On these four points, a letter-valid word with r distinct signed unit
seams at the level j is a word `w'` as above, at the cell
`(p_j, q_j)`.

**What each covers.**

- The door treats convergent cells. The statement above treats every
  coprime cell and both signs of `Delta`.
- L372 includes formal words from level three on, and L576
  from level four on. At level three the four exceptions in
  L576 each have a zero gap. The statement above requires
  every gap between successive ones to stay positive.
- The statement above needs `r + 1 <= n / (14.3 log_2 n + 16)`. Among
  the convergent cells it holds from `(485, 306)` on for `r = 1` and
  `r = 2`, and from `(1054, 665)` on for `r = 3`. These are the
  levels 7 and 8 of the door. An earlier write-up says that the
  statement covers the letter-valid words of L576 from `(65, 41)` on.
  That is wrong: at `n = 65` and `r = 2` the condition asks that
  `3 (14.3 log_2 65 + 16)` be at most 65, and that number is more
  than 306.
- The door works with size and valuation certificates on a collapsed
  integer. What it leaves open is the existence of a usable depth at
  the levels where its condition `Cond_3` fails. The statement above
  uses none of this. Its inputs are the repeat, the height and L328.

**Proved strengthening and all-levels letter-valid closure.**
[[theory/g0_cycles/L13575_repeat_discrepancy_denominator_floor/_index|L13575 (3b) (tier 0)]]
sharpens the unit-seam threshold from `14.3 log_2 n + 16` to
`r + 1 <= n / (14.3 log_2 K + 13.028)` and upgrades `q(w') > 1` to the
linear denominator floor
`log_2 q(w') > ceil(n / (r + 1)) - 2 - log_2(4 t / |t - 1|)`.
[[theory/g0_cycles/L13576_christoffel_letter_valid_unit_seam_closure/_index|L13576 (tier 0)]]
proves the exact 1-step Christoffel rotation identity `R(s_j) = c_lo(p_j, q_j)`
(even `j >= 2`) and `R(s_j) = c_hi(p_j, q_j)` (odd `j >= 3`) for every
convergent level, and combines `L13575 (3b)` with exact `t/|t - 1|`
evaluation at `j = 5, 6, 7`, monotone `L328` closure for all `j >= 8`,
and exact integer verification of all 515 letter-valid configurations at
`j = 3` (`6, 15, 18`) and `j = 4` (`14, 92, 370`) to exclude every
letter-valid word with `r in {1, 2, 3}` distinct signed unit seam moves
at every convergent level `j >= 3` using `L328` alone. Formal
non-letter-valid words (having a nonpositive letter) remain outside
`L13576`, so the formal results of L372 and L576, the door's own
collapse depth, and
[[theory/g0_cycles/L587_single_seam_shell_all_magnitudes/_index|L587, on a single change up to an explicit magnitude]],
remain separate (though `L13575 (3a)` covers arbitrary-magnitude
Hamming-`2r` moves for sufficiently large `n`).

**Standing.** The earlier reconstruction above is an unreviewed report;
the sharpened unit-seam floor, the Christoffel dictionary, and the
all-levels `j >= 3` letter-valid closure for `r in {1, 2, 3}` stand as
proved tier-0 claims on
[[theory/g0_cycles/L13575_repeat_discrepancy_denominator_floor/_index|L13575]]
and
[[theory/g0_cycles/L13576_christoffel_letter_valid_unit_seam_closure/_index|L13576]]
(both independently audited on 2026-12-07).
