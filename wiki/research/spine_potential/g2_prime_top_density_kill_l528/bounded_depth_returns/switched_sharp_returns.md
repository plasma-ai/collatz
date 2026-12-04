---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/switched_sharp_returns
title: Sharp returns between shallow pd times, with a switched block
desc: |
  Reports on parity words whose consecutive shallow pd times are as
  close as L1012 allows. Any finite list of such returns occurs on
  integers that reach 1. Words with regular peaks are excluded for
  every positive integer. With one free bit in each block the
  exclusion is reduced to one rational boundary value at each scale,
  and nothing shows that it is not a small integer. No orbit of
  unbounded depth is excluded in general.
tags: []
sources: []
created: 2026-12-04T02:11:21Z
updated: 2026-12-04T02:11:21Z
---

# Sharp returns between shallow pd times, with a switched block

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/_index|..]]

***

**This page reports on one family of parity words on the
unbounded-depth side of L528: words whose consecutive shallow pd times
are as close as the gap bound allows. The reports show that neither
the gap nor the growth between two returns can prove a return lemma,
and they follow one model, with one free bit in each block, to the
place where it stops. No orbit is excluded outside the named
families.**

**Standing of what is here.** The reports below come from four
working texts that are not in the repository. The corpus has not
derived them and none has a tier. The reports of the first two
sections, and the three bounds with every bit free, have had no
second reader. The statements on certificates and on templates were
repaired and judged by a second reader, and they are given here in
the repaired form. Each text checked its identities on exact
integers; those figures were not rerun. Each argument is given by the
steps that carry weight, and the steps left out are named.

## Setting

`T` is the shortcut map and `d_t = v_2(T^t(n) + 1)`, as on
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/_index|the parent page]].
A time t is pd when `3 d_(t+s) - 2s <= 3 d_t` for every `s >= 0`. A
parity word records the parity before each step, and `d_t` is the
length of the run of ones that starts at t. The parent page splits a
divergent H2 orbit into two shapes: depth bounded from some time on,
and unbounded excursions between pd times of bounded depth. This page
is about the second.
[[theory/g2_divergence/L1012_shallow_pd_gap_depth_equivalence/_index|L1012 proves that two successive pd times of depth at most V that enclose a position of depth `D > V` are at least `5 (D - V)/2` steps apart]].
Call a return **sharp** when it has exactly that length.

## Sharp returns occur on integers that reach 1

Fix `V >= 0`, put `c = V + 1`, and for `r >= 0` let

    W(r) = 1^V 0^(3c - V) (110)^r 1^(2 (c + r)).

It has `5 (c + r)` letters. In a concatenation of such words, each
followed by another one or by `1^V 0`, the last run of ones of `W(r)`
together with the first V ones of what follows is a run of length
`D = V + 2 (c + r)`. It starts `3 (c + r)` steps after the start of
the block, so its score from there is `3D - 6 (c + r) = 3V`.

*Report, not derived here.* Every block boundary of such a
concatenation is a pd time of depth V, the boundaries are consecutive
among the pd times of depth at most V, and each return is sharp. For
every finite list `r_0, ..., r_(h-1)` there are arbitrarily large
positive integers whose orbits reach 1 and whose parity words begin
with `W(r_0) ... W(r_(h-1)) 1^V`. The ratio of the values at the two
ends of a return can be made arbitrarily large. A variant has
arbitrarily many sharp returns, with increasing peaks, whose ratios
all lie in `(1, 1 + eps)`.

*Argument.* Before the peak the runs of ones have length at most 2
and start at least 3c steps after the boundary, and the first run
falls from depth V, so no score from the boundary exceeds 3V inside
the block; later blocks add their own delay. A time between the
boundary and the peak with depth at most V sees the peak with a score
above its own, so it is not pd, and from the peak to the next boundary
the depth exceeds V. For the integers: the word
`w = W(r_0) ... W(r_(h-1)) 1^V` ends in 1, and its map is
`x -> (3^k x + C_w)/2^l` with `C_w = 2^(l-1) mod 3`. Since 2
generates the units modulo `3^k`, there are arbitrarily large b with
`2^(l+b) = C_w` modulo `3^k`. Then `x = (2^(l+b) - C_w)/3^k` is a
positive integer whose word begins with w and which is `2^b` after l
steps, and `2^b` falls to 1.
[[theory/g2_divergence/L1013_finite_pd_positive_completion/_index|L1013 gives such completions for any finite word with prescribed pd times]].
For the ratios near 1, replace each of the r triples `110` by `000`,
`100` or `110`. The lengths and the pd argument do not change, and
the number of odd steps in the block can be any integer from
`V + 2 (c + r)` to `V + 2 (c + r) + 2r`. For large r this range holds
`K = ceil(5 (c + r) log_3 2)`, and since `5 log_3 2` is irrational
there are arbitrarily large r with
`1 < 3^K/2^(5 (c + r)) < 1 + eps`. As the start x of a completion
grows, the ratio at each return tends to this multiplier.

So a proof of the return lemma of L528 cannot use only the length of a
return, or only the ratio of its two ends.

## Words with peaks in arithmetic progression have no integer

*Report, not derived here.* Let a positive integer x have a parity
word that begins with `W(r_0) W(r_0 + s) ... W(r_0 + (9n - 1) s)`, for
integers `r_0 >= 0` and `s >= 1`, and let M be the number of steps of
these `9n` words. For every `n >= n_V`, with `n_V` independent of
`r_0` and s,

    log2(x + 1) >= M/150.

So no positive integer has an infinite word of this kind, although
the word has a pd time of depth V at every boundary and its real path
diverges. The 2-adic number with that word is irrational. For any
sequence `r_j` that tends to infinity, a positive integer with the
word `W(r_0) W(r_1) ...` has

    limsup of r_j / (r_0 + ... + r_(j-1))  <=  log2(81/32)/3.

*The boundary recurrence.* Let `x_j` be the value at the start of
block j. Put `q = 81/32`, `p = 9/4`, `a = 3^(V + 2c)/2^(5c)`,
`b = 4 * 3^V p^c`, `C = 5 * 2^(3c) - 2^V` and
`Y_j = 3^V (x_j + 1) + C`. Then

    Y_(j+1) = a q^(r_j) Y_j - b p^(r_j) + C.                               (1)

Indeed the first `3c` letters send x to
`(3^V (x + 1) - 2^V)/2^(3c)`, which is `Y_j/2^(3c) - 5`; each `110`
multiplies `x + 5` by `9/8`; and the last run multiplies `x + 1` by
`(3/2)^(2 (c + r_j))`. If the peak is `2^D m - 1` with m odd, then
`9^(r_j) Y_j = 2^(3 (c + r_j)) (4 + 2^D m)`, so
`v_2(Y_j) = 3 (c + r_j) + 2` when `D > 2`. With the bound
`Y_j <= Y_0 H^j q^(r_0 + ... + r_(j-1))` from (1),
`H = max(1, a + C)`, this gives the limsup.

*The cancellation.* Let `r_j = r_0 + s j`, and put `A = a q^(r_0)`,
`B = b p^(r_0)`, `Q = q^(-s)`, `P = p^s`. Iterating (1) backwards m
times,

    Y_j = A^(-m) Q^(m j + m(m-1)/2) Y_(j+m)
          plus the sum over 1 <= k <= m of A^(-k) Q^(k(k-1)/2) ( B P^(k-1) (P Q^k)^j - C (Q^k)^j ).     (2)

The sum has `2m` geometric sequences in j. Each is cancelled by a
factor of the integer polynomial

    F_m(Z) = product over 1 <= k <= m of (3^(4sk) Z - 2^(5sk)) (3^((4k-2)s) Z - 2^((5k-2)s)),

applied as a polynomial in the shift `Y_j -> Y_(j+1)`. Write
`F_m = sum f_i Z^i`, take `m = 2n` and `J = 3n`, and let N be the sum
of `f_i Y_(J+i)`. Only the first term of (2) survives in N. Its powers
of 2, and those of the `f_i`, give

    v_2(N) >= s (60 n^2 + n) + 10 (c + r_0) n.                             (3)

N is not 0 for large n: the roots of `F_m` are positive and below 1,
their sum is bounded uniformly in s, so the sum of the `|f_i|` is at
most a constant times the leading coefficient
`3^(s (4m^2 + 2m))`; and the `Y_j` grow fast enough for the leading
term to exceed the rest. With the upper bound for `Y_j` from (1), the
inequality `2^(v_2(N)) <= |N|` reads, for `alpha = log2(3)`,

    log2(x + 1) >= (365/2 - 114 alpha) s n^2 + (45 - 28 alpha) r_0 n - O_V(s n).

The two coefficients are `1.81...` and `0.62...`, above `49/34` and
`9/17` by `3^17 < 2^27`. The length is
`M = 45 (c + r_0) n + 5 s (9n)(9n - 1)/2`, and in `M/150` the two
coefficients are `27/20` and `3/10`. A rational start with odd
denominator e gives the same bound for `log2(e (x + 1))`, and the
text treats negative rationals by the growth of `Y_j`, so the 2-adic
number is irrational. The steps left out are the count behind (3) and
the bound on the sum of the roots.

*Where this stops.* The cancellation needs the same constants `b` and
`C` at every block. Replace the last `110110` before the peak by
`101110`: it has the same six steps, four odd steps and final even
step, and its additive constant is 103 in place of 85. A coefficient
of `P^j` that changes from block to block is not cancelled by `F_m`.
The text also names three controls. For `5x + 1` the first
coefficient becomes `365/2 - 114 log2(5)`, which is negative. For
`3x - 1` the reflection `x -> -x` carries the same irrationality to
these words. And for the map that sends an odd x to `x + 2` and an
even x to `x/2`, the orbit of 1 is `2t + 1`, with depth
`1 + v_2(t + 1)`: it has pd times of depth 2 beyond every time and
unbounded depth, so the return statement fails for that map.

## The model with one free bit in each block

For `j >= 0`, block j is

    000 (110)^(2j) B_j 1^(4j + 6),      B_j = 110110  or  101110.

Put `d_j = 128` for `110110` and `d_j = 119` for `101110`; the
sequence of these choices is the **mask**. With `110110` at every
block this is the word `W(2j + 2)` of the last section at `V = 0`.
Block j has `10j + 15` steps and `8j + 10` odd steps. Before block j
there are `S_j = 5j^2 + 10j` steps and `O_j = 4j^2 + 6j` odd steps;
put `G_j = 3^(O_j)/2^(S_j)`, `alpha = log2(3)` and
`gamma = 4 alpha - 5 = 1.339...`, so that
`log2(G_j) = gamma j^2 + (6 alpha - 10) j`.

In an infinite concatenation the block boundaries are the pd times of
depth 0, in order. This needs the whole future: 34776 follows all of
block 0 with `d_0 = 128`, but its last run of ones has length 7, so
its start is not a pd time. The peak of block j has depth `D = 4j + 6`, at `6j + 9`
steps from the boundary, and the return has `10j + 15 = 5D/2` steps:
it is sharp. The switched block has one run of three ones, which
starts at least 5 steps after the boundary and so has a score below
0. The two choices of `B_j` have the same length, peak and
multiplier. They differ only in an additive constant.

*The boundary identity.* Let `x_j` be the value at the start of block
j and `Y_j = x_j + 40`. Then

    3^(8j+10) Y_j - 2^(10j+15) Y_(j+1) = d_j 2^(6j+4) 3^(4j+6) - 39 * 2^(10j+15).     (4)

The three even steps give `x_j/8 + 5 = Y_j/8`; each `110` multiplies
`x + 5` by `9/8`; the two six-letter words send x to
`(81x + 85)/64` and `(81x + 103)/64`; and the last run multiplies
`x + 1` by `(3/2)^(4j + 6)`. Write `K_j` for the right side of (4);
it is positive. For a positive integer start,

    x_0 G_j <= x_j < Y_j <= Y_0 G_j      and      Y_j = 39 mod 3^(4j + 2)  for j >= 1,

the congruence because the block before ends with `4j + 2` odd steps.
Every value inside block j is at least `3 x_j/32`, so a positive
integer with such a word diverges. It would be a divergent orbit with
pd times of depth 0 beyond every time, which
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]]
excludes. Every mask has exactly one 2-adic number with its word. The
question of this model is whether that number can be a positive
integer. The corpus has no proof that it cannot, for a general mask.

### Three bounds with every bit free

*Report, not derived here.*

- (a) Put `m = floor(sqrt(J)/4)`. A positive integer that follows the
  blocks `J, ..., J + 4m - 1`, whatever their bits, has
  `log2(Y_J) >= ((10 - 6 gamma)/4) J^(3/2) - O(J)`. The coefficient
  is `0.4902...`.
- (b) A positive integer cannot have a constant bit on
  `[J, J + 3 ceil(2J/5))` for unbounded J.
- (c) If x and x' follow two strings of n blocks whose bits are
  complementary, then, with `M_n = 5n^2 + 10n` the number of steps,
  `log2(max(x, x') + 40) >= ((115 - 72 alpha)/125) M_n - O(n)`. The
  coefficient is `0.00706...`. The sum of the two 2-adic numbers of
  two complementary infinite masks is irrational.

*Argument for (a).* Put `A = 3^10/2^15`, `R = 3^8/2^10`, `Q = 1/R`,
`P = 81/16` and `b = 729/2048`. Then (4) is
`Y_(j+1) = A R^j Y_j - b d_j P^j + 39`, and m backward steps give

    Y_j = A^(-m) Q^(m j + m(m-1)/2) Y_(j+m)
          plus the sum over 1 <= k <= m of A^(-k) Q^(k j + k(k-1)/2) ( b d_(j+k-1) P^(j+k-1) - 39 ).

At `j = J + i` the terms of the sum are, for each k, multiples of the
two rows `Q^(k i)` and `d_(J+i+k-1) (P Q^k)^i` in i. Take
`n = 3m + 1` columns and clear the powers of 3: the rows become
integer rows with entries between 0 and `128 * 3^(8k(n-1))`. By the
pigeonhole principle on the vectors with entries in `0, ..., W`, with
W a power of 2 and `log2(W) <= 24 alpha m^2 + O(log(m + 1))`, there
is a non-zero integer vector w with `|w_i| <= W` that every row
cancels. For `m = floor(sqrt(J)/4)` this is
`log2(W) <= (3 alpha/2) J + O(log J)`, below the growth
`log2(R) J = 2 gamma J` of the `Y_(J+i)` from one index to the next,
by `3^13 > 2^20`. So the last non-zero term of `sum w_i Y_(J+i)`
exceeds the others and the sum is not 0. It is an integer, and by the
first term of the backward formula it is divisible by
`2^(15m + 10mJ + 5m(m-1))`. Comparing with its size,

    15m + 10mJ + 5m(m-1) <= log2(n W) + log2(Y_J) + 3m log2(A) + 2 gamma (3mJ + 3m(3m-1)/2),

which is (a).

*Argument for (b) and (c).* When the bit is constant on
`[J, J + 3m)` the two rows are geometric, and the coefficients of

    F_m(Z) = product over 1 <= k <= m of (3^(8k) Z - 2^(10k)) (3^(8k-4) Z - 2^(10k-4))

cancel them. Its leading coefficient is `3^(8m^2 + 4m)`, the sum of
the absolute values of its coefficients `f_i` is at most a constant
times that, `v_2(f_i) + 10 m i >= 10m^2 + 6m`, and `f_0` is prime to
3 while the other `f_i` are divisible by `3^4`. So
`sum f_i Y_(J+i)` is `39 f_0` modulo 9: it is not 0. Its 2-adic
valuation is at least `10mJ + 15m^2 + 16m` and its size is at most a
constant times `3^(8m^2 + 4m) G_(J+2m) Y_0`. With `m = ceil(2J/5)`,

    log2(Y_0) >= (565/4 - 89 alpha) m^2 - O(m),

and `565/4 - 89 alpha = 0.188... > 0` by `3^29 < 2^46`. This bounds
the first integer `Y_0`, whatever the bits before the window, which
gives (b). For (c) add the two paths: `U_j = Y_j + Y'_j` obeys (4)
with `d_j = 247` at every block and 78 in place of 39. The same
`F_m` with `m = floor(n/5)` and `J = 2m` gives a multiple of
`2^(35m^2 + 16m)` that is `78 f_0` modulo 9 and of size at most
`U_0` times `2^((8 alpha + 16 gamma) m^2 + O(m))`; and
`M_n = 125 m^2 + O(m)`.

*What is missing for one integer and every mask.* The text gives a
test that does not vanish for any mask. With `2m + 1` columns the
signed maximal minors `f_i` of the cleared rows, divided by their
common factor, have `v_3(f_i) = 2i(i + 1)`, so
`sum f_i Y_(J+i)` has 3-adic valuation 1. At `J = 2m`,

    log2(Y_0) >= (25 - 16 gamma) m^2 - ( log2 ||f||_1 - min over i of (v_2(f_i) + 10 m i) ) - O(m).

The term in brackets is the cost of the mask. It is not bounded by
the text. *Computed there; not rerun:* at `m = 2, 4, 6, 8` it is
13, 46, 100, 176 bits for the constant mask, 61, 358, 1159, 2699 for
the alternating mask and 73, 462, 1476, 3429 for the Thue–Morse mask.
The least positive integer that follows 1, 2 and 3 blocks is 2008,
111822112728 and 4786789065099751793736, with bits `0`, `00` and
`101`; for 6, 8 and 12 blocks it has 236, 393 and 829 bits.

### Certificates at one scale

Fix a scale `m >= 1` and put `N = 2^(35 m^2)`. Set `z_(5m) = 0` and
compute backwards, modulo N,

    z_j = 2^(10j+15) 3^(-(8j+10)) (z_(j+1) - 39) + d_j 2^(6j+4) 3^(-(4j+4)),      2m <= j < 5m.

For `2m <= j <= 4m` these are the boundary values `Y_j` of the 2-adic
number of the mask, modulo N: the wrong value at `5m` is multiplied
by a power of 2 of exponent at least `S_(5m) - S_(4m) = 45m^2 + 10m`.
A **certificate** at scale m is a vector of integers
`c_0, ..., c_(2m)` with

    sum |c_i| <= 2^(13 m^2),      sum c_i z_(2m+i) = 0 mod N,      3 does not divide sum c_i.

A scale with a certificate is **good**, and one without is **bad**.
If a positive integer follows the blocks `0, ..., 5m - 1` and c is a
certificate, then `sum c_i Y_(2m+i)` is a multiple of N, it is
`39 sum c_i` modulo 9 and so not 0, and its size is at most
`2^(13 m^2) G_(4m) Y_0`. So

    log2(Y_0) >= (22 - 16 gamma) m^2 - 4 (6 alpha - 10) m,      22 - 16 gamma = 0.562... > 0.

Good scales beyond every bound therefore exclude every positive
integer for that mask. For a rational with odd denominator v the same
argument bounds `v Y_0`: the denominator has to be paid, and the
bound is false without it.

*Report, not derived here. A second reader repaired the three
statements below and judged the repaired forms correct. The repairs
make the range of m explicit in (a) and add the second sentences of
(a) and (b).*

- (a) For every `m >= 256`, at most `2^(2m - floor(3m/10))` of the
  `2^(3m)` masks on `[2m, 5m)` are bad. With the bits on `[3m, 4m)`
  fixed, any two bad masks agree on `[2m, 3m)` and on
  `[4m, 4m + floor(3m/10))`. Both statements hold also with "a
  reduced basis of the lattice below holds no certificate" in place
  of "bad".
- (b) An infinite mask has good scales beyond every bound if and only
  if its 2-adic number is irrational. A rational number, of either
  sign, makes every large scale bad. For an irrational number there
  are arbitrarily large m with every scale in
  `[m + 1, floor(3m/2)]` good. For independent fair bits, almost
  surely only finitely many scales are bad. And for every choice of
  the bits outside the sites `2 * 3^k` there is a choice at those
  sites for which every large scale `3^k` is good.
- (c) For `p = 2` or 3, a mask that has period p from some site on
  has an irrational number. The same holds for period 4 when the
  period `t_0, t_1, t_2, t_3` has `t_0 + t_2 = t_1 + t_3`. If a
  rational is the number of a mask that differs from such a periodic
  mask at the sites `n_1 < n_2 < ...`, infinitely many, then
  `n_(k+1) = O((1 + n_k)^(3/2))`, with a constant that depends on
  the rational and on the periodic mask. The periods are those of
  the mask; the parity word itself has growing runs.

*From a bad scale to a rational boundary value.* Let L be the lattice
of the integer vectors c with `c . z = 0` modulo N, in dimension
`n = 2m + 1`, and `w = (1/3, ..., 1/3)`. At a bad scale every vector
of L with `sum |c_i| <= 2^(13 m^2)` has an integer product with w. A
reduced basis of L then gives a vector u of the dual lattice with
`|u_i - 1/3| <= n 2^n/2^(13 m^2)` for every i: the basis vectors
before the first long one pair integrally with w, and the later ones
have long orthogonal parts, so w can be moved to the dual lattice by
small steps. The same holds when a reduced basis merely holds no
certificate, which is why (a) covers that case; a failed search does
not show that a scale is bad. The dual lattice is `Z^n + Z z/N`.
Write `u = e + h z/N` and `r = 3N (u - w)`. The `r_j` are integers of
size at most `3n 2^n 2^(22 m^2)` with `r_j = 3 h z_j` modulo N and
`r_j = -N` modulo 3. Put
`l_j = 3^(8j+10) r_j - 2^(10j+15) r_(j+1)` for `2m <= j < 4m`. By
(4), `l_j = 3 h K_j` modulo N, so each `K_i l_j - K_j l_i` is a
multiple of N; its logarithm is at most `22 m^2 + 108 m + 84`, below
`35 m^2` for `m >= 16`, so it is 0. Hence `l_j/K_j` is one fraction
`a/b` for all j, with a not 0 and prime to 3, and `y_j = b r_j`
satisfies

    3^(8j+10) y_j - 2^(10j+15) y_(j+1) = a K_j,      y_j = a z_j mod N,      0 < |a|, |y_j| <= T_m = 2^(22 m^2 + 32m + 65).

So `X_j = y_j/a` is a rational path that obeys (4) on the window, is
a 2-adic and a 3-adic integer there, and agrees with the mask's own
values to at least `13 m^2 - 32m - 65` binary digits. A bad scale
gives a rational boundary value of bounded height.

*Argument for (a).* Two such paths with one mask on `[3m, 4m)` have a
cross difference at `4m` that is divisible by
`3^(O_(4m) - O_(3m)) = 3^(28 m^2 + 6m)` and at most `2 T_m^2` in
size. Since `3^12 > 2^19`, the divisor is larger for `m >= 256`, so
the difference is 0: the two paths have the same value at `4m` and
then at `3m`. Going back from `3m`, the two choices of a bit give
values of `X_j` that differ by `9 * 2^(6j+4)/3^(4j+4)`, so at most
one is a 3-adic integer: the bits back to `2m` are determined. Going
forward, two masks that first differ at a site h with
`4m <= h < 5m` have values at `4m` that differ by exactly
`S_h - S_(4m) + 6h + 4` powers of 2, and both agree with the same
`X_(4m)` to `13 m^2 - 32m - 65` digits. For
`h < 4m + floor(3m/10)` the first number is at most
`249 m^2/20 + 144 m/5 + 4`, which is smaller for `m >= 256`. So the
bits on `[4m, 4m + floor(3m/10))` are determined too, and the count
follows.

*Argument for (b).* If the number of the mask is rational with odd
denominator v, then `|v Y_j| <= C G_j` with C depending on the
number. A certificate would make `sum c_i v Y_(2m+i)` a multiple of N
that is not 0, since its 3-adic valuation is that of `39 v`, and of
size at most `C 2^(13 m^2) G_(4m)`, which is below N for large m. So
every large scale is bad. Conversely take one mask and two bad scales
`m < m' <= 3m/2`. The cross difference of their two rational paths
at `4m` is divisible by `3^(O_(4m) - O_(2m'))` and, before any
division by a or a', by `2^(35 m^2)`. The logarithm of the product
is at least `(35 + 28 alpha) m^2`, against at most
`(143/2) m^2 + 80m + 131` for the size, so for `m >= 256` the
difference is 0: the paths agree where both are defined. If the bad
scales have ratios at most `3/2` from some point on, the paths glue
to one rational path on a tail, and (4) carries it back to a rational
at block 0 with the word of the mask. So an irrational number has
either finitely many bad scales or, for arbitrarily large m, no bad
scale in `[m + 1, floor(3m/2)]`. The proportion of bad masks at
scale m is at most `2^(-m - floor(3m/10))`, which is summable; that
gives the statement on fair bits. The windows of the scales `3^k`
are disjoint, and with the other bits of a window fixed at most one
value of its first bit can be bad; that gives the last statement.

*Argument for (c).* Put `q = 3^8/2^10`, `u = 32/9`, `v = 2048/729`
and `T_q(z) = sum over j >= 0 of z^j q^(-j(j+1)/2)`. Summing (4)
gives, in the 2-adic numbers,

    Y_0 = 39 - 39 T_q(u) + (16/81) sum over j >= 0 of d_j v^j q^(-j(j+1)/2).

For a mask of period p the last sum is a combination of the values
`T_q(v zeta^k)` with zeta a root of unity of order p. With u there
are at most four points for `p <= 3`, and for `p = 4` under the
stated condition, which removes one of them. The quotients of two of
these points are roots of unity other than 1, or have 2-adic
valuation 6 while `v_2(q) = -10`, so no quotient is a power of q.
[[../library/rochev_2011_q_series_linear_independence/theorem_1_1|Theorem 1.1 of Rochev (2011), as the library transcribes it]],
is applied with `P(y) = y`, at the place over 2, with one point for
each value and no derivative. Its condition is
`lambda < (2/3 + alpha_R)/(2/3 - gamma_R)` with
`lambda = 8 alpha/10` here; the right side is at least
`1825/1424 > 108/85 > lambda`, the last step by `3^17 < 2^27`. The
theorem then says that 1 and these values are linearly independent
over the field of zeta. The coefficient of `T_q(u)` is -39, so `Y_0`
is not in that field, and a change of finitely many bits adds a
rational. For infinitely many changes, subtract the changes up to
`n_k`: the next term has 2-adic valuation
`5 n_(k+1)^2 + 16 n_(k+1) + 4`, the linear form has height with
logarithm `O((1 + n_k)^2)`, and the theorem's measure of
independence, of the form `exp(-C (log H)^(3/2))`, gives the bound.
The second reader checked the statement of the theorem and this use
of it against the transcription, and did not prove the theorem again.

*A test that covers every continuation of a past.* Given the bits on
`[2m, 4m)`, put `M' = 3^(48 m^2 + 12 m)`, `t_(2m) = 0` and
`t_(j+1) = (3^(8j+10) t_j - K_j)/2^(10j+15)` modulo `M'`. A rational
path of a bad scale has `y_(4m) = a t_(4m)` modulo `M'`. The
Euclidean algorithm on `M'` and `t_(4m)` gives a lower bound for the
least absolute residue of `a t_(4m)` over `1 <= a <= T_m`. If that
bound exceeds `T_m`, no mask with that past is bad at scale m. The
test is sufficient only; nothing shows that it succeeds for every
past.

*Computed in the text and by the second reader; not rerun.* Every
mask has a certificate at `m = 1, 2, 3, 4` (8, 64, 512 and 4096
masks), with `sum |c_i|` of at most 8, 24, 41 and 59 bits. For the
two constant masks, the alternating mask and the Thue–Morse mask, a
reduced basis holds a certificate of 57 or 58 bits at `m = 4`, 93 at
`m = 6`, 128 at `m = 8` and 145 or 146 at `m = 9`, where `13 m^2` is
208, 468, 832 and 1053. The test on pasts succeeded for those four
masks at `m = 16, 24` and 40. The
second reader found no bad scale at any m, so the passage from a bad
scale to a rational path was run only on windows cut down to three
samples.

*Where this stops.* The rational `X_(4m)` of a bad scale may be an
integer. No bound shows that it is not a small positive integer: its
past in powers of 3 selects it, and its future in powers of 2 agrees
with it. The reports have neither a mask with bad scales beyond every
bound nor a positive integer that follows arbitrarily long prefixes.
The second reader's report says what must not be claimed from this:
a certificate at every large scale, the exclusion of every rational
or of every positive integer for a general mask, or anything on L528
beyond the named masks.

### Agreement with a periodic mask

A **template** t is a mask of period 2 or 3, in any phase, and
`eta_t` is the value of `Y_0 = x_0 + 40` for it, a 2-adic number. For
a rational `r = a/b` in lowest terms with `b > 0`,
`H(r) = max(|a|, b)`.

*Report, not derived here. A second reader repaired the four
statements below and judged the repaired forms correct. The repairs
are the explicit constant in (a), the first sentence of (b), the
words "for all large k" in (b), and the ranges of M, m and u in
(c).*

- (a) For every template and every rational r,
  `v_2(eta_t - r) <= 3000 log2(2 H(r)) + C` with
  `C = 1502400960`. In particular `eta_t` is irrational.
- (b) If a rational `r = Y_0` follows the blocks `0, ..., e - 1` and
  its bits agree with t on `[i, e)`, with `1 <= i < e`, then
  `log2(2 H(r)) >= (5e^2 + 10e)/3000 - (4i^2 + 2i - 2) alpha - log2(5) - C/3000`.
  So if a rational is the number of an infinite mask, the sites
  `n_1 < n_2 < ...` where the mask differs from a template are
  infinitely many, and `n_(k+1) < 62 (n_k + 1)` for all large k,
  where "large" depends on the rational and the template. This
  improves (c) of the last subsection for periods 2 and 3. It is not
  a statement on finite prefixes: an integer of 52,015 bits follows
  101 blocks whose mask alternates except at the sites 0 and 100.
- (c) For every template and every `m >= 256`, the periodic mask has
  a good scale in `[m, 50m]`. Let `M >= 256` and let a mask on
  `[2M, 20 M^2)` be bad at every scale m with `M <= m <= 4 M^2`.
  Then for each period `p = 2, 3` and each `u >= 2M` with
  `128u < 20 M^2` there is a j in `[u, 128u - p]` with
  `d_(j+p) != d_j`. So for each `2M <= i <= 4M` the number of j in
  `[i, i^2 - p]` with `d_(j+p) != d_j` is at least
  `floor(log_128(i))`.
- (d) No infinite mask has a rational number if and only if for
  every `M >= 1` there is a finite `F(M) >= M` such that every
  infinite mask has a good scale in `[M, F(M)]`. The cutoff `F(M)`
  is chosen before the mask.

*Argument for (a).* Write `Q = 2^10` and `C_k = k(k+1)/2`. The
series for a template is
`eta_t = 39 + sum f_k q^(-C_k)` with
`f_k = -39 (32/9)^k + (16/81) t_k (2048/729)^k`, a sum of at most
`s <= 4` exponentials in k. For `r = a/b` put

    w_k = q^(C_k) ( 39 b - a + b sum over h <= k of f_h q^(-C_h) ),      D_n = det( w_(i+j) ) for 0 <= i, j < n.

The `w_k` have only 2 and 3 in their denominators. Three steps.
First, for every `n_0 >= 1` some n in `[n_0, n_0 + s]` has `D_n` not
0; this uses that the series of the `w_k` satisfies a functional
equation under `X -> qX` whose right side has one pole on each orbit,
so it is not a rational function. Second, suppose
`v_2(eta_t - r) >= 60 n^2`. Then `|w_k|_2 <= 1` for `k <= 3n`, and
row operations that kill the exponential sequences give
`|D_n|_2 <= Q^(-(alpha_s n^3 - 2 n^2))` with
`alpha_s = (2s + 1)/(6 s^2)`; the same at 3 gives
`v_3(D_n) >= 8 (beta_s n^3 - 6 n^2)` with
`beta_s = (2s + 3)/(6 (s + 1)^2)`; and in the usual absolute value
`|w_k| <= 256 H(r) q^(C_k)`. Third, the product of the three absolute
values of a non-zero `D_n` is at least 1, which reads

    0 <= n log_Q(H(r)) - E_s n^3 + 11 n^2,      E_s = 2/3 + alpha_s - lambda (2/3 - beta_s),

with `lambda = 8 alpha/10` and
`E_s > 73/96 - (108/85)(89/150) = 1333/204000 > 1/200`. Take
`n_0` the larger of 5000 and `ceil(20 sqrt(log_Q(2 H(r))))`, and n
in `[n_0, n_0 + s]` with `D_n` not 0. Then `n log_Q(H(r))` and
`11 n^2` are each at most `n^3/400`, a contradiction. So
`v_2(eta_t - r) < 60 n^2 <= 60 (n_0 + 4)^2`, which is at most
`3000 log2(2 H(r)) + 60 * 5004^2`. The determinants and the two
exponents are those of Rochev's construction; the gain over (c) of
the last subsection comes from bounding the rows one by one at
finite precision. The steps left out are the proof that some `D_n`
does not vanish and the two row estimates, which the second reader
checked line by line.

*Argument for (b).* Let a rational r be the value `Y_0` of a path
whose bits agree with t on `[i, e)`. Change its first i bits to
those of t and keep the value at block e. By (4) the new start r' is
r minus a sum of size below 4 whose denominator divides
`3^(4 i^2 + 2i - 2)`, so `H(r') <= 5 H(r) 3^(4 i^2 + 2i - 2)`, and
`v_2(r' - eta_t) >= S_e = 5e^2 + 10e`. With (a) this is the
inequality of (b). For a fixed r it bounds e in terms of i, so no
tail of the mask is periodic; and with `i = n_k + 1`,
`e = n_(k+1)` the quotient `n_(k+1)/(n_k + 1)` is at most
`sqrt(2400 alpha) = 61.6...` in the limit.

*Argument for (c) and (d).* Take the periodic mask and `m >= 256`,
and suppose every scale in `[m, 50m]` is bad. The rational paths of
these scales glue from `2m` to `200m`, and (4) carries the path to a
rational r at block 0 with
`log2(H(r)) <= 22 m^2 + 32m + 71 + (16 m^2 + 12m) alpha < 48 m^2`,
while `v_2(r - eta_t) >= S_(200m) = 200000 m^2 + 2000m`. This is
more than (a) allows. Now let a mask on a strip be bad at every scale
of `[M, 4 M^2]`, and suppose it agreed with a template on
`[u, 128u]`. For `m = ceil(u/2)` the scales in `[m, 50m]` read only
bits of that interval, since `2m >= u` and `250m - 1 <= 128u`, and
they lie in `[M, 4 M^2]`; one of them would be good. A mask with no j
in `[u, 128u - p]` with `d_(j+p) != d_j` has period p on
`[u, 128u]`, so it agrees with a template there. The count follows
by taking `u = 128^h i` for `0 <= h < floor(log_128(i))`. For (d): a
rational number makes every large scale bad. If for some M there is
no `F(M)`, the sets of masks that are bad at every scale in
`[M, F]` are closed, not empty and decreasing in F, so one mask is
bad at every scale from M on, and its paths glue to a rational
number. Nothing shows that the cutoffs exist.

## What the reports give, and what they leave

- Sharp returns occur on integers that reach 1, with ratios between
  the ends as large or as close to 1 as wanted. So the return lemma
  of L528 cannot come from the gap or from the ratio of the ends.
- Switching one block keeps the peak, the gap and the multiplier, and
  changes one additive constant. With that freedom the regular
  cancellation is lost. What the reports reach is one rational
  boundary value at each bad scale; nothing shows that it is not a
  small positive integer.
- The corpus has no proof that no positive integer follows a mask,
  and no proof of the cutoffs `F(M)` of (d). The reports name them as
  the open statements of this model. Nothing here shows that every
  large scale is good, or that no mask is bad at every scale of a
  strip.
- Even the whole model is one family. A return between shallow pd
  times can have any interior, and the eventually bounded branch of
  L528 is a separate case.
- The nearest filed claims are on ramps with single even steps:
  [[theory/g1_tower/L13539_alternating_ramp_exclusion/_index|L13539 proves that the 2-adic number of one alternating ramp is irrational, with a bound of order `k^2` bits for a start that follows k runs]],
  and
  [[theory/g1_tower/L13541_periodic_phase_ramp_exclusion/_index|L13541 does the same for ramps whose bits have period one, two or three]].
  The statements on certificates and on templates have no claim.
