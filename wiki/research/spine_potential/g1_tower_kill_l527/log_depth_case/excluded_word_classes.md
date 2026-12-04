---
name: research/spine_potential/g1_tower_kill_l527/log_depth_case/excluded_word_classes
title: Word classes excluded in the log-depth family
desc: |
  Reports that exclude classes of words of the log-depth family of
  L527: few periodic pieces at a change of depth, few changes or few
  minority letters on a plateau, few periodic factors at one depth, and
  balanced plateaus. Each is set beside L13502 or L13513 (c), with what
  is effective and what rests on Evertse's theorem or on the Subspace
  theorem. None is derived here, and none reaches a word that is
  irregular at every scale.
tags: []
sources: []
created: 2026-12-04T02:08:23Z
updated: 2026-12-04T02:08:23Z
---

# Word classes excluded in the log-depth family

[[research/spine_potential/g1_tower_kill_l527/log_depth_case/_index|..]]

***

**This page reports classes of words of the log-depth family that have
no realizer: words made of few periodic pieces near a change of depth,
words with few changes or few minority letters on a plateau, and words
whose plateaus are balanced. None of the statements is derived here.
They stop at the words whose plateaus are irregular at every scale.**
[[research/spine_potential/g1_tower_kill_l527/log_depth_case/_index|The page of the log-depth family has the target, the hop bound, the notation, and what "proved obstruction" and "report" mean here]].

Two claims of the corpus are the points of comparison.
[[theory/g1_tower/L13502_depth_change_deviation_count/_index|L13502 (tier 0) bounds the number of late depths at which the two windows at a change of depth are within k deviations of constant words]].
It excludes in frequency only, its templates are constant, and it
allows a number of deviations of the order of `log2 d`.
[[theory/g1_tower/L13513_fixed_depth_hop_bounds/_index|Clause (c) of L13513 (tier 0) bounds the followers of a plateau word whose ones are evenly spread on every short window]],
from depth `10^6` and with the threshold `d/100`. The reports below
exclude single words, allow periodic templates, reach minority letters
that are concentrated, and move the threshold of clause (c) to
`(alpha - 1)/2` times d.

## Notation

Blocks are numbered as on the page of the family: block j is
`1^(d_j) 0^(g_j)`, and a **realizer** of w is a positive integer n
whose parity word is w. Fix a depth d and put `M = 2^(d-6)`. The
blocks of depth d are those with `M - 1 <= j <= 2M - 2`; the block
`2M - 1` is the first of depth `d + 1`. The **change of depth** is the
head at block `2M - 1`, written Z. As in L13502, put
`L = ceil(2M/d)`, let `u_d` be the last L letters of the plateau of
depth d and `v_d` the first L letters of the plateau of depth `d + 1`,
and for a depth f put

    D_f = 3^f,    C_f = 3^f - 2^f,    a_f = floor(alpha f) - 2.

At the depth d itself these are D, C and a, with `A = 2^a` and
`h = alpha d`. A head y of depth f and the next head `y'` obey the
**block law** `2^(a_f + b) y' = D_f y + C_f`, with b the letter of the
block. A block multiplies `y + 2` by less than 8, and more than
doubles y. So on a realizer n every head up to the end of the plateau
of depth d is below `2^(6M) (n + 2)`, and
`2^(2M-1) <= Z <= M 2^(6M)` once `M >= n + 2`.

For `j >= 0` let `r_j` be the least positive integer whose parity
word begins with the first j blocks of w and continues with a head of
depth `d_j`. These integers do not decrease with j, and a realizer n
has `r_j <= n` for every j. So w has no realizer exactly when `r_j`
tends to infinity.

On one plateau, with its letters renumbered `b_0 ... b_(M-1)`, write
`B(t, j)` for the number of ones among the j letters from `b_t` on,
and `Lambda = (h - a) M - B(0, M)`, the binary logarithm of the product
of the M multipliers, as in L13513.

## What each report uses

| Report | Class of words | Deep input | Threshold |
| --- | --- | --- | --- |
| 1 | periodic templates on both windows at a change, outside a bounded number of intervals | Subspace theorem | not effective |
| 2 | both windows cut into a bounded number of powers and short free pieces | Subspace theorem | not effective |
| 3 | both windows a product of at most k powers | Evertse's theorem | not effective |
| 4 | the count of L13502 with switches in place of deviations | Evertse and Ferretti's Theorem 3.1 | a count of depths |
| 5 | a plateau that nearly repeats under a short shift, or changes `O(d)` times | Evertse's theorem | not effective |
| 6 | few periodic factors of period at most three, at one depth and every length | none | effective, every `d >= 7` |
| 7 | at most `floor(d/4)` deviations from a constant on a whole plateau | none | effective: `d >= 128`, `M >= n + 2` |
| 8 | few minority letters on a plateau | none | elementary; stated as a limit |
| 9 | balanced plateaus | none | elementary; stated as a limit |

In reports 1, 2, 3 and 5 a theorem on sums with a fixed number of
terms is applied along a sequence of depths. It gives no bound for the
depth from which the conclusion holds. Reports 6 to 9 use only
divisibility and size. Second readers have judged three of the nine:
reports 5 and 6 stand, and the two main results of report 9 are
correct as written. Each report says what stands behind it.

## Report 1: periodic templates at a change of depth

*Report, not derived here.* No second reader's judgment of this
argument is on file.

**Statement.** Fix an integer `m >= 0`. On each of the windows `u_d`
and `v_d` choose a periodic word, of periods `p_-` and `p_+`, that
starts at the first letter of the window. Suppose the windows agree
with these words outside at most m disjoint intervals, each inside one
window, of total length t, and that

    (m + 2)(p_- + p_+) + t <= 2M/(5d).

Then, for every d beyond a bound that depends only on m,

    r_(2M-1+L) > M 2^(S + M/16) - 2,

where S is the number of letters 1 among `b_0, ..., b_(2M-2)`. So a
word that meets the hypothesis at infinitely many depths, for one m,
has no realizer. The letters outside the two windows are free, and the
periods need not divide L.

**How it stands to L13502.** For constant words and a fixed number k
of deviations, L13502 (ii) already gives that a word with at most k
deviations at infinitely many depths has no realizer. Here the
templates are periodic, the periods may be as large as `M/(5d)` in
sum, and the letters that deviate are unbounded in number as long as
they lie in boundedly many intervals. Two windows `(01)^(L/2)` are an
example: each is at distance about `L/2` from both constant words.

*Argument.* It has four steps.

1. *A consequence of the Subspace theorem.* For a non-zero integer z
   write `[z]` for `|z|` with its powers of 2 and 3 removed, and
   `|z|_3` for 3 to the power minus the exponent of 3 in z. Suppose
   that along infinitely many values of M there are integers
   `U > 0` and `T_1, ..., T_k`, with k bounded, such that `2^s`
   divides `U + T_1 + ... + T_k`, `max |T_i|/U` tends to 0, and
   `1 < U <= 2^(cM)` for a fixed c. Then for each fixed `eps > 0` the
   inequality `(U |U|_3) 2^(-s) [T_1] ... [T_k] <= 2^(-eps M)`, with
   the terms `T_i = 0` left out, holds only finitely often. To see
   it, pass to a subsequence with a fixed k. Take the vector
   `(U, T_1, ..., T_k)`, the coordinate forms at infinity and at 3,
   and at 2 the same forms with the first replaced by the sum of the
   coordinates. The product of the forms over the three places is at
   most the left side, hence at most `U^(-eps/c)`, and the largest
   coordinate is U.
   [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|The Subspace theorem for the places infinity, 2 and 3, as the library states it]],
   puts the vectors in finitely many proper rational subspaces. One
   subspace holds infinitely many, and a relation on it has
   coefficient 0 on U, because `T_i/U` tends to 0. Use the relation
   to remove one `T_i`: the form at 2 keeps its value, and the factor
   `[T_i] >= 1` that leaves the product only lowers it. Repeat. When
   only U is left, `2^s` divides U and the product is
   `(U |U|_3) 2^(-s) >= 1`, a contradiction.
2. *The cycles of the templates.* At a depth f, a period word w of p
   letters has the rational fixed point
   `rho = -A_f(w)/(D_f^p - 2^(s_p))`, where `s_p = p a_f` plus the
   number of ones of w and `A_f(w)` is the integer of L13502. Every
   phase of the periodic word has such a value. The values lie in
   `(-2, 0)`, they obey the block law, their denominators divide
   `D_f^p - 2^(s_p)` and are prime to 6, and `rho + 1` has 2-adic
   valuation exactly f. Let B be the product of the two integers
   `D_f^p - 2^(s_p)` of the two templates, so that
   `log2 B <= alpha (d + 1)(p_- + p_+)`.
3. *One identity for the integer at the change.* Let Y be the head L
   blocks before Z and W the head L blocks after it; both are
   integers. Follow the integer `B (y - rho)` along the path, with
   `rho` the value of the template at the same phase. Where the word
   agrees with the template, the block law gives
   `2^(a_f + b) B (y' - rho') = D_f B (y - rho)`. Across an interval
   of l letters where it does not, the same holds with an added
   integer `E`, and `|E| < 6 B D_f^l`. At the change itself the
   template changes, which adds `B (rho_- - rho_+)`, below `2B` in
   absolute value and not 0 by the valuations of step 2. Put
   `G = D_d^L D_(d+1)^L` and let s be the number of steps of the 2L
   blocks. Composing gives
   `2^s B (W - rho_end) = U + sum_i T_i` with
   `U = G B (Y - rho_start)` and at most `m + 1` terms `T_i`, each a
   power of 2 times a power of 3 times one of the added integers. So
   `2^s` divides the right side, `|T_i|/U < 6/Y` tends to 0,
   `U |U|_3 <= B (Y + 2)`, and the product of step 1 is at most
   `6^(m+1) (Z + 2) B^(m+2) 3^((d+1) t) 2^(-s)`.
4. *The sizes.* `s >= 4 alpha M - O(M/d)`. By the hypothesis,
   `B^(m+2) 3^((d+1) t)` has at most `(2 alpha/5 + o(1)) M` bits. Let
   F be the product of the multipliers of the first `2M - 1` blocks
   when every letter is 0. Then `log2 F < lambda_0 M` with
   `lambda_0 = 6 - 2 (alpha - 1)/3`, because of two consecutive
   depths one has a multiplier well below 8. For
   `Z <= M 2^(M/16) F` the product of step 3 has binary logarithm at
   most `-(4 alpha - lambda_0 - 2 alpha/5 - 1/16) M + o(M)`, and the
   number in brackets is positive: it exceeds 19/720. Also
   `U <= 2^(20M)`. By step 1, for
   large d no integer Z with `2^(2M-1) <= Z <= M 2^(M/16) F` is the
   change of depth of a path with these two windows. The path of
   `r_(2M-1+L)` has `Z >= 2^(2M-1)`, so its Z exceeds
   `M 2^(M/16) F`, while `Z < (r + 2) F 2^(-S)`. This is the
   statement.

**Where it stops.** The number of terms must be bounded before M
grows. Deviations that are spread out need a number of terms that
grows, and gathering them into a few longer intervals costs
`3^((d+1) t)`, which uses up the margin.

## Report 2: few powers and short free pieces at a change of depth

*Report, not derived here.* No second reader's judgment of this
argument is on file. It is a second write-up of the method of
report 1, with other bookkeeping.

**Statement.** Suppose that at infinitely many depths the windows
`u_d` and `v_d` can be cut into a bounded total number of pieces,
each either an arbitrary word or a power `P^e`, `e >= 1`, of a
non-empty word P, in such a way that the arbitrary pieces have total
length at most `M/(5d)` and the lengths of the words P have a sum
that is `o(M/d)`. Then w has no realizer. At the late depths of the
sequence no integer Z with `2^(2M-1) <= Z <= M F` is the change of
depth of a path with these two windows, F being the product of
report 1. In particular, on a realizer the number of runs of equal
letters in `u_d` and `v_d` together tends to infinity.

**The inequality behind it.** Fix K and `eps > 0`. Let the two
windows be cut into at most K pieces. Give an arbitrary piece of l
letters at depth f the cost `alpha f l`, and let R be the sum of these
costs. Give a power of P at depth f the cost `alpha f |P|`, and let
`P_0` be the sum of these. For large d, uniformly in the cut, if

    alpha d L + s(v_d) - log2(M F) - R - (2K + 1) P_0 >= eps M,

with `s(v_d)` the number of steps of the window `v_d`, then no integer
Z in the interval fits both windows.

*Argument, in brief.* The window `u_d` fixes Z modulo `3^(dL)`: it is
congruent to `A_d(u_d)/2^(s(u_d))`. The window `v_d` fixes Z modulo
`2^(s(v_d))`: it is congruent to `-A_(d+1)(v_d)/3^((d+1)L)`. Expand
each of these two rationals at the ends of the pieces only. A power
of P gives two terms, each the fixed point of P times a power of 2
times a power of 3; an arbitrary piece gives one term. There are at
most 2K terms `t_i`. With B the product of the denominators
`D_f^|P| - 2^(s(P))` of the fixed points, the vector is
`(B Z, B t_1, ...)`. The forms are the coordinate forms at infinity;
at 3 the first is replaced by the first coordinate minus the terms of
`u_d`; at 2 by the first minus the terms of `v_d`. The product of the
forms is at most `2^(2K) B^(2K+1) Z 2^R / (3^(dL) 2^(s(v_d)))`. The
exceptional subspaces are removed as in step 1 of report 1. For the
class of the statement, `P_0 = o(M)`, `R <= (alpha/5 + o(1)) M` and
`alpha d L + s(v_d) = (4 alpha + o(1)) M`, so the left side of the
inequality is at least `(19 alpha/5 - 6 - o(1)) M`, and
`19 alpha/5 > 6` because `3^19 > 2^30`.

**What the source shows cannot be dropped.** Each of the `4L` single
tolls can be written as two terms that are a power of 2 times a power
of 3. For every word this gives a vector whose product is
`Z/(3^(dL) 2^(s(v_d)))`, but it has `4L + 1` coordinates, and the
Subspace theorem has no force in a dimension that grows. The source
also builds, at every large depth, an integer Z in the interval that
fits all of `v_d`, the last `floor(M/(2d))` letters of `u_d`, and a
sum with the same number of terms for the rest of `u_d` in which the
exponents of 2 are chosen freely. So the small product and the sizes
alone do not exclude Z. A proof for every word must use that along a
window the exponent of 2 grows by `a_d` or `a_d + 1` at each letter.
[[theory/g1_tower/L13502_depth_change_deviation_count/_index|L13502's card records, for the same vector with 4L + 1 coordinates, that its dimension changes with the depth and that the height cutoff of the quantitative theorem fails]].

## Report 3: both windows a product of few powers

*Report, not derived here.* No second reader's judgment of this
argument is on file.

**Statement.** Let Z be an integer with `2^(2M-1) <= Z <= M F` that is
the change of depth of a path with L blocks of depth d before it and
L blocks of depth `d + 1` after it. Write the two windows as a product
of at most k powers of non-empty words, cut at the change, and let
`B_k` be the least possible sum of the lengths of the words. Along
any sequence of such Z with d tending to infinity, for each fixed
`k >= 2`, the lower limit of `k B_k / (2L)` is at least
`1 - 6/(4 alpha) = 0.0536...`. So windows that are a bounded number
of powers of words of total length `o(L)` occur at finitely many
depths on a realizer.

A second statement is for the letters after the window. On a
realizer, write the `ceil(10M/d)` letters that follow `v_d` as a
product of at most k powers, with `B_k` as before. Then the lower
limit of `k B_k / ceil(10M/d)` is at least
`1 - 6/(10 alpha) = 0.6214...`. Along the depths d that are
denominators of convergents to alpha from below, 6 can be replaced in
both bounds by `4 + sum_(i>=1) 2^(-i) (1 - {i alpha})`, which is
below 5.

*Argument.* Take a path of t blocks from a head x, whose word is a
product of at most k powers `v_i^(e_i)`, each inside one depth. For a
word `v_i` at depth f with `s(v_i)` steps put
`Q_i = D_f^|v_i| - 2^(s(v_i))`, and let `-gamma_i` be its fixed
point, so `0 < gamma_i < 2` and `Q_i gamma_i` is an integer. Adding
`gamma_i` to the heads turns the passage through a copy of `v_i`
into a multiplication by `D_f^|v_i| / 2^(s(v_i))`. Let Q be the
product of the `Q_i`. Telescoping gives, with `s_t` the number of
steps and N the number of odd steps of the t blocks,

    2^(s_t) Q (x_t + gamma_last) = 3^N Q (x + gamma_1) + sum_i U_i Q (gamma_(i+1) - gamma_i),

each `U_i` a power of 2 times a power of 3. The left side is
divisible by `2^(s_t)`. For `x > 2` the first term on the right
exceeds the sum of the others in absolute value. Remove the terms
that are 0 and the subsums that vanish; the first term stays.
[[../library/evertse_1984_sums_of_s_units/theorem_2|Evertse's Theorem 2 (1984), for integers with no vanishing subsum and the places infinity, 2 and 3]],
then gives, for each `eps > 0`,

    s_t <= log2(x + 2) + k log2 Q + eps (alpha N + log2 Q + log2(x + 2)) + O(1),

with a constant that depends on k and `eps` and has no known value.
For the two windows, `x < Z`, so `log2(x + 2) <= 6M + o(M)`; also
`t = 2L`, `N = (2d + 1) L` and `s_t >= alpha N - 3t`, while
`log2 Q <= alpha (d + 1) B_k`. Dividing by `alpha N` gives the first
bound. For the second, x is the head after `v_d`,
`t = ceil(10M/d)` and `N = (d + 1) t`.

**How it stands to L13502 and to report 2.** The class is that of
report 2 without free pieces, and the words may have total length up
to a fixed fraction of L, where report 2 asks for `o(M/d)`. The
second statement is about letters inside the plateau, which L13502
does not see.

## Report 4: the count of L13502 with switches

*Report, not derived here.* No second reader's judgment of this
argument is on file.

For a window w let `delta(w)` be its distance to the nearer constant
word and `sigma(w)` the number of places where two consecutive
letters differ. The source argues its form of the count with

    kappa(u, v) = min(delta(u), sigma(u)) + min(delta(v), sigma(v))

in place of the number of deviations. Its form of the count is the
one that L13502's card names and does not prove: at most
`2^(256(k+2))` depths `d >= max(64, k)` are bad for k. A window with
few runs of equal letters then counts as close, however far it is
from a constant word: `0^(L/2) 1^(L/2)` has `sigma = 1`.

*Argument, in brief.* On a window read by its switches, follow the
fixed point of the current letter in place of the fixed point of one
constant. At a switch the reference changes by the difference of the
two fixed points of depth f, which is
`2^(a_f) C_f / ((D_f - 2^(a_f))(D_f - 2^(a_f + 1)))` up to sign, of
2-adic valuation `a_f`. A switch at a position therefore gives a term
with the same power of 2 as a deviation there. The denominator to
clear is the product of the four numbers `D_f - 2^(a_f + c)`, with
fewer than `10 d` bits. The grouping of the terms, the bounds and the
determinant of the source's proof of its count, which has the design
of L13502's proof, then go through with other constants.
Whether L13502's own constants, `2^(160(k+2))` and `d >= 1024`, hold
with `kappa` was not checked in the source.

## Report 5: a plateau that nearly repeats under a short shift

*Report, not derived here.* A second reader checked this argument
step by step, with a program of that reader's own, and judged that it
stands. The program is not in the repository.

**Statement.** Let n be a realizer, and let `b_0 ... b_(M-1)` be the
letters of the plateau of depth d. For every sequence of integer
shifts `p_d >= 1` with `d p_d/M` tending to 0, and every real
`c >= 0`, every large d has more than `c d` indices j with
`0 <= j < M - p_d` and `b_(j + p_d)` different from `b_j`. So a word
whose plateau changes letter at most `c d` times at infinitely many
depths, for one number c, has no realizer. The shift may depend on the
word and on the depth. The depth from which the statement holds is
not effective.

*Argument.*

1. *A bound for few periodic pieces.* Take r consecutive blocks of
   depth d on a path of positive integers, with first head X. Suppose
   their word is cut into at most s pieces, each a prefix of a
   periodic word, with periods of sum P, and let `N_r` be the number
   of steps of the r blocks. For fixed s and `eta > 0`, `N_r` is at
   most `(1 + eta) log2(X + 2) + eta h r + (s + eta) h P + O(1)`.
   On the periodic continuation of a piece put, at the phase i,
   `t_i = (C/D)(1 + sum_(j>=1) prod_(e<j) A 2^(b_(i+e))/D)`. Then
   `0 < t_i < 2`, the block law reads
   `A 2^(b_i) (X' + t_(i+1)) = D (X + t_i)`, and for a period of l
   letters the `t_i` have a denominator that divides
   `D^l - prod_(e<l) A 2^(b_e)`. Let `Q` be the product of these
   denominators over the pieces; `log2 Q <= h P`. Where the piece
   changes, `t` changes by less than 1 in absolute value. Telescoping
   gives an identity of integers whose left side is divisible by
   `2^(N_r)` and whose right side is `Q D^r (X + t_start)` plus at
   most `s - 1` terms, each a power of 2 times a power of 3 times an
   integer below Q in absolute value. The first term exceeds the sum
   of the others. Evertse's theorem, as in report 3, gives the bound.
2. *On a realizer.* A head on the plateau of depth d has
   `log2(X + 2) <= 6M + O(1)`, and `N_r >= (h - 3) r`. Fix
   `kappa > 6/alpha` and s. For any `r = ceil(kappa M/d)` consecutive
   letters of the plateau and any cover of them by at most s pieces,
   step 1 gives that the lower limit of `P/r` is at least
   `(1 - 6/(alpha kappa))/s`.
3. *The shift.* Suppose a shift p has at most `c d` such j at
   infinitely many depths. Cut the plateau into disjoint intervals of
   `ceil(6M/d)` letters; there are at least `d/12` of them for large
   d, so one holds at most `12 c` of the pairs `(j, j + p)` that
   disagree. Cut that interval before the second position of each
   such pair. Each piece has period at most p, and a piece shorter
   than p has its own length as a period. There are at most
   `1 + 12 c` pieces, and their periods sum to `o(M/d)`. This
   contradicts step 2 with `kappa = 6`, since `1 - 1/alpha > 0`.

**How it stands to L13502.** L13502 reads the `2L` letters at a
change of depth and counts depths. This reads any window of
`ceil(6M/d)` letters inside a plateau and excludes each word that
meets its hypothesis infinitely often. A plateau whose letters change
`c d` times can have windows `u_d` and `v_d` that are far from
constant words, and then L13502 says nothing about it.

## Report 6: few periodic factors at one depth, at every length

*Report, not derived here.* A second reader checked this argument
step by step, with a program of that reader's own, and judged that it
stands, in the form below, where the last head too has depth exactly
d. The program is not in the repository. The statement is at one
depth, with no change of depth, and its constants are explicit.

**Statement.** Fix `d >= 7`. Let a positive integer X follow k
letters at depth d, with all `k + 1` heads of depth exactly d. Cut
the word into m non-empty factors of lengths `l_1, ..., l_m`, each a
prefix of a periodic word of period at most P. Let `w_j` be a plus
the share of ones of the factor j, and put

    Phi = sum_(j=1..m) h^(j-1) / (w_1 ... w_j).

Then `log2 X > k/Phi - P h + d`. In particular, if the word is a
product of at most `floor(a/6)` factors that are periodic of period
at most three, for instance at most `floor(a/6)` runs of equal
letters, then `log2 X > 4 (k - d)`, at every length k.

*Argument.* A factor that agrees for l letters with a periodic word
of period p has, at its first head, a negative rational `-c/E` in
lowest terms that follows the periodic word; E is odd and divides
`D^p` minus a power of 2, so `E < D^p`. Let `N` be the number of
steps of the factor and `X_i` the head of X at its start. The two
paths differ by a factor `D^l/2^N` over the factor, and both end at a
head of depth exactly d, so `2^(d+1+N)` divides `E X_i + c`, a
positive integer below `E (X_i + 2)`. With
`U = log2(X_i + 2) + P h - d - 1` this reads `w_j l_j < U`. Over the
factor, `log2(X_i + 2)` grows by at most `(h - w_j) l_j`, so the next
U is below `(h/w_j) U`. Summing the bounds `l_j < U_j/w_j` gives
`k < Phi U_0`, and `log2(X + 2) - log2 X < 1`. For the second
statement, `w_j >= a` gives
`Phi <= ((h/a)^m - 1)/(h - a) < 1/4` when `m <= a/6`, because
`h - a < 3` and `(exp(1/2) - 1)/3 < 1/4`; and `3h < 5d`.

**The last head matters.** The second reader gives an example. At
`d = 7` the integer `X = (18 * 512^11 - 2059)/1675` follows the word
`0^11`, and its eleven heads before the last have depth 7, but the
value after the last block has depth 1. For one factor of period 1
the statement would need `2187 X > 2^7 512^11`, and the reverse
holds. So the statement is false for a follower in the sense of
L13513, of which nothing is asked after the last block. With a last
head of depth `d + 1`, as at the end of a plateau of the family, the
divisibility used in the argument can lose one bit.

**How it stands to the claims.** It is a bound of the kind of
L13513, for a class of words and with no limit on the length. A
plateau of the family ends with a head of depth `d + 1`, so the
statement applies to its first `M - 1` letters, whose M heads have
depth d; the source does not draw that consequence. L13502 is about
the windows at a change of depth and has no statement at one depth.
[[theory/g1_tower/L763_single_defect_window_exit/_index|L763]],
[[theory/g1_tower/L941_proper_binary_contact_spans/_index|L941]] and
[[theory/g1_tower/L752_three_run_relative_rows/_index|L752]], which
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/literal_exclusion_interfaces|the earlier page on literal exclusion]]
uses, are about windows inside one plateau whose letters are periodic
with at most one defect, or repeat `1^t 0^(t+1)`, or are `0^t 1^t`
followed by zeros. Those are other classes, in the notation of that
page; the statement above is not there.

## Report 7: few deviations on a whole plateau

*Report, not derived here.* No second reader's judgment of this
argument is on file. The argument is elementary and its thresholds
are explicit.

**Statement.** Let `d >= 64`. On a path of positive integers, a run
of at least `19M/(5d)` equal letters at depth d cannot end at a head
`Y <= M 2^(6M)`. Hence, for `d >= 128`, a plateau of depth d that
differs from a constant word in at most `floor(d/4)` letters is not
followed by a path whose heads are at most `M 2^(6M)`. On a realizer
n this holds for every `d >= 128` with `M >= n + 2`. So a word whose
plateau has at most `floor(d/4)` deviations from a constant at
infinitely many depths has no realizer.

*Argument.* A constant letter c at depth d has the fixed point
`-C/F` with `F = D - 2^(a + c)`, and the block law reads
`2^(a + c) (y' + C/F) = D (y + C/F)`. After l such blocks
`D^l` divides `F Y + C`, a positive integer below `2 D M 2^(6M)`.
For `l >= 19M/(5d)` one has `h l > (361/60) M`, which is more than
the number of bits of `2 D M 2^(6M)` when `d >= 64`. With at most
`floor(d/4)` deviations among M letters there is a run of equal
letters of length at least `(M - k)/(k + 1)` with `k = floor(d/4)`,
which exceeds `19M/(5d)` for `d >= 128`.

**How it stands to L13502.** It allows `d/4` deviations where L13502
allows about `log2 d`, the exclusion is at each depth where the
hypothesis holds, and nothing is used but one divisibility. In return
its window is longer: it reads the whole plateau, where the windows
of L13502 hold about a share `3/d` of it, as its card says. The
source gives formal words on which one of the two applies and the
other does not, in both directions.

## Report 8: few minority letters on a plateau

*Report, not derived here.* No second reader's judgment of this
argument is on file. The argument is elementary.

**A finite inequality.** Let `X_0 < X_1 < ... < X_m` be the heads of
m consecutive blocks of one depth e on a path of positive integers,
and put `a_e = floor(alpha e) - 2`. Fix a letter `beta`, let w be the
number of blocks whose letter is not `beta`, and let `g >= 2` be an
integer with `X_(i+1) >= g X_i` at every block with letter `beta`.
Put `lam = log2 g`. Choose `2 <= k <= m` with
`2^(a_e k) >= X_(m-k+1)`, let `nu` be the number of blocks
`i <= m - k` with letter `beta`, and

    c_0 = log2(1 + (g - 1) nu) + (k - 1) log2(1 + (g - 1) w).

Then `k w >= (max(lam nu - c_0, 0))^2 / (2 lam (k - 1))`.

*Argument.* Let `c(i, j)` be the number of letters other than `beta`
among the j letters from i on. For an integer `q >= 0` keep the
blocks counted by `nu` that have `c(i, k) <= q`; let `nu(q)` be their
number. Give each a digit `0 <= x_i < g`. The sums `sum_i x_i X_i`
are different and lie in `[0, X_(m-k+1))`, because the heads grow by
the factor g at the kept blocks; so they are different modulo
`2^(a_e k)`. For `0 <= j < k` put `R(j, i) = 2^(c(i,j))` when
`beta = 0` and `2^(q - c(i,j))` when `beta = 1`; each is a fixed
multiple of 2 to the number of ones among the j letters from i on.
Record `sum_i x_i` and the sums
`sum_i x_i (R(j+1, i) - R(j, i))` for `0 <= j < k - 1`. Two digit
vectors with the same record have sums of heads that agree modulo
`2^(a_e k)`: subtract the block law composed over k blocks,
`D_e^k X_i = 2^(a_e k + B(i, k)) X_(i+k)` minus terms that the record
fixes. So the records are all different. A difference
`R(j+1, i) - R(j, i)` is 0 unless the letter at `i + j` is not
`beta`, has one sign, and is at most `2^q`. Counting records gives
`lam nu(q) <= c_0 + (k - 1) q`. Each letter other than `beta` lies in
at most k of the windows, so
`k w >= sum_(q>=0) (nu - nu(q))`, and the sum is at least the
integral of `max(nu - c_0/lam - (k - 1) x/lam, 0)` over `x >= 0`.

**Consequences.** On a realizer, take the plateau of depth d, either
letter as `beta`, `g = 2` and k about `6M/(alpha d)`, which is allowed
because the heads have at most `6M + O(1)` bits. The inequality gives
that the number of letters other than `beta`, divided by `d^2`, has
lower limit at least `alpha^2/72 = 0.0348...`. So the minority letter
of a plateau of a realizer occurs at least `(alpha^2/72 - o(1)) d^2`
times. A sharper form holds at the depths `e = d + 1` with d the
denominator of a convergent to alpha from below. There the
multipliers are close to 6 and 3, so `g = 6` or 3, and on the part of
the plateau of depth e that leaves out its first
`ceil(2M/d) + ceil(10M/d)` letters and its last `ceil(4M/e)`, each of
the two letters occurs more than `e^2/8` times.

**How it stands to the claims.** L13502's card says that it does not
touch words whose windows have more than `(log2 d)/160` deviations.
These are lower bounds of order `d^2` for the minority letters of a
whole plateau, at every late depth. Report 7 follows from them for
large d and keeps its explicit thresholds. The inequality allows
`k w` of order `m^2/e` against a right side of order at most `m e`
when w is a fixed share of m, so it says nothing about a plateau with
a fixed share of each letter.

## Report 9: a realizer's plateaus are unbalanced

*Report, not derived here.* A second reader judged two results of the
first source correct as written: the bound (B) below with the
statement (A) and the statement on single plateaus, and the lower
bound for the loss with the sufficient inequality for L527 at the end
of this section. The same reader checked the bound for other gaps
below as a supporting result. The forms of the two other sources,
marked below, were not read by a second reader.

For the plateau of depth d let `Delta_d` be the largest difference
`B(t, j) - B(t', j)` over the lengths
`1 <= j <= min(M, ceil(6M/d))` and the positions t and `t'`: the
largest difference in the number of ones between two factors of the
same length, for lengths up to `ceil(6M/d)`.

**Statement (A).** Every realizer has
`limsup Delta_d / d >= (alpha - 1)/2 = 0.2924...`.

**Statement (B).** Fix `rho >= 0` and `0 < gam < 1/(1/2 + rho)`.
Every positive integer `X_0` that follows a plateau word of depth d
with `Delta_d <= rho d` has

    log2 X_0 >= (alpha gam - 1 - o(1)) Lambda    (d -> infinity),

uniformly in the word and the integer. The second reader records that
the depth from which this holds can be computed for given `rho` and
`gam`, and that the error is at most `h + ceil(sqrt(d)) + log2 6`
bits beyond it.

**Single plateaus.** With `rho = 1/100` and `gam = 39/20`: on a
realizer only finitely many plateaus have both `Delta_d <= d/100` and
`Lambda >= 3M/2`. This excludes the words with infinitely many
plateaus made of the pairs 01 and 10, and the words with infinitely
many plateaus in which each aligned segment of
`2^(floor(log2(d)/2))` letters has as many ones as zeros; the second
class has
`2^((1 - o(1)) M)` words on each plateau. The other plateaus are
free.

*Argument for (B).*

1. *A short relation.* An integer matrix with r rows and `nu > r`
   columns and entries at most J in absolute value, `J >= 1`, has a
   non-zero integer vector in its kernel with entries at most `2^c`,
   where `c = ceil((1 + r (6 + log2 J + (1/2) log2 nu))/(nu - r)) + 1`.
   Choose a vector uniformly with entries in `{0, ..., 2^c}`. Each
   coordinate of its image has variance at most `nu J^2 4^c`. So for
   at least half the vectors the image lies in a ball, for the sum of
   absolute values, of radius `2 r J 2^c sqrt(nu)` about the mean,
   which holds at most `(64 J 2^c sqrt(nu))^r` integer points. Two
   vectors have one image. The gain over a plain count is the factor
   1/2 on `log2 nu`.
2. *Sampling the heads.* Put `s = ceil(sqrt(d))` and
   `r = floor(gam Lambda / d)`, which is at most `ceil(6M/d)`. Let
   `X_0, ..., X_M` be the heads. From the head r on, select a head
   each time the sum of the numbers `h - a - b_i` since the last
   selected head first reaches s. If `nu` heads are selected, then
   `nu = (1 + o(1)) Lambda / s`, `r/(nu - r) = (gam + o(1)) s/d`,
   `log2 nu = d + o(d)`, and consecutive selected heads grow by at
   least `2^s`.
3. *The rows.* Iterating the block law r times backwards from a
   selected head `X_t` gives `X_t` as the sum of
   `D^r X_(t-r) / (A^r 2^(B(t-r, r)))` and of the r terms
   `C D^(j-1) / (A^j 2^(B(t-j, j)))`, `1 <= j <= r`. For each j the
   numbers `2^(-B(t-j, j))`, times 2 to the largest `B(t-j, j)` over
   the selected t, are integers at most `2^(Delta_d)`. Step 1 with
   `J = 2^(Delta_d)` gives weights `w_t` with
   `c <= (gam (1/2 + rho) + o(1)) s < s - 1` that cancel all r terms
   in `V = sum_t w_t X_t`. So `D^r` divides V. V is not 0, because
   its last non-zero term exceeds the sum of the earlier ones, and
   `|V| <= 2^(c+1) X_M <= 6 * 2^(c + Lambda) X_0`. Hence
   `log2 X_0 >= h r - Lambda - c - log2 6`.

*Argument for (A).* Let `X^(d)` be the head of a realizer that enters
the plateau of depth d, `Lambda_f` the value of `Lambda` on the
plateau of depth f, and `P_d = (1/M) sum_(f=6..d-1) Lambda_f`. Then
`log2 X^(d) <= M P_d + O(1)`, `0 <= P_d < 3`, and
`P_(d+1) = (P_d + Lambda_d/M)/2`. If `Lambda_d/M <= P_d - c` held at
every late depth for a fixed `c > 0`, `P_d` would fall by `c/2` at
each step, which `P_d >= 0` forbids. So on a subsequence
`Lambda_d/M >= P_d - o(1)`. If the upper limit of `Delta_d/d` were
below `(alpha - 1)/2`, take `rho` between the two and
`2/alpha < gam < 1/(1/2 + rho)`. Then (B) holds at every late depth,
and on the subsequence it gives `log2 X^(d)` at least
`(alpha gam - 1 - o(1)) Lambda_d`, which exceeds `M P_d` by at least
`(alpha gam - 2 - o(1)) M`. This contradicts the bound for
`log2 X^(d)`. The argument gives no lower bound for `Delta_d/d` at
any one depth.

**How it stands to L13513 (c).** Clause (c) asks, on every window of
about `30 M/d` letters, for a slope that the prefix counts follow
within `d/100`, from depth `10^6`, and gives
`log2(X + 2) > (101/100) Lambda`. Statement (B) asks that the counts
of two factors of the same length differ by at most `rho d`, for
lengths up to
`ceil(6M/d)`, and gives a factor `alpha gam - 1` that tends to
`alpha/(1/2 + rho) - 1`; this exceeds 1 exactly when
`rho < (alpha - 1)/2`. So (A) has the asymptotic threshold
`0.2924... d`, the value at which this count stops, where (c) has
`d/100`. Neither contains the other: (c) has explicit depths and lets
the slope change from window to window, while `Delta_d` compares
factors anywhere on the plateau.
[[theory/g1_tower/L13487_bounded_spread_plateau_exclusion/_index|L13487 (tier 1) excludes plateau words of bounded spread at entering heights up to a computed bound]],
and
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/run_prefix_normalization/odd_step_refinement|an earlier page derives a conditional margin in height, with no exclusion, for windows that it calls balanced]].
Statement (A) is on neither.

**Two other forms, not read by a second reader.**

- *The same bound by the other prime.* A second source cancels r
  blocks after each selected head, with random weights below `2^s`,
  and divides by `2^(a r)` in place of `D^r`. It states: along depths
  with `Delta_d <= (kap + o(1)) d`, every positive integer that
  follows the plateau has
  `log2(X_0 + 1) >= (alpha/(1/2 + kap) - 1 - o(1)) Lambda`. This is
  (B) with `gam` at its limit.
- *An average over lengths.* A third source counts with the spread
  `Delta(j)` of each length j by itself. Put
  `r_d = ceil((2 Lambda + M/d + 1)/a)`. A plateau word that fails
  `H_* >= Lambda + M/d` has an average `(1/r_d) sum_(j<r_d) Delta(j)`
  of at least `((alpha - 1)/2 - o(1)) d`, and at least a third of the
  lengths `j < r_d` have `Delta(j) >= ((alpha - 1)/4 - o(1)) d`. Here
  `H_*` is the entry height of
  [[research/spine_potential/g1_tower_kill_l527/log_depth_case/amplification_and_count|the page on amplification and a count]].
  Conversely, if the averages `(1/s) sum_(j<s) Delta(j)` are at most
  `(kap + o(1)) d` for every `s <= ceil(6M/d)`, then `H_*/Lambda` has
  lower limit at least `alpha/(1/2 + kap) - 1`. For plateaus made of
  the pairs 01 and 10 the same count gives the lower limit
  `4 alpha - 1`. The source adds that on a realizer every interval of
  depths from l to `c l`, with `c > 1` fixed and l large, holds a
  depth at which the entering head is below `Lambda + M/d` bits and
  the average above is large.

**A bound for other gaps.** The first source has a bound of the
same kind for blocks that are not those of the family. Take
`k >= 100` consecutive blocks with heads of one depth `d >= 16 k` and
gaps of `G + b_i` zeros, where `5d/4 <= G` and `G + b_i < 3d/2`. In
the notation of
[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452]],
with `m_0` the first bank, `A_i = 2^(G + b_i) - 1` the tolls and N
the total length of the hops, `m_0 A_0 ... A_(k-1) >= 2^N` for every
order of the letters. The argument is of the same kind, with
`r = floor(7k/15)` blocks cancelled: the heads fall by a large factor
at each block, so the first non-zero term of a short relation among
them exceeds the rest.

**A sufficient inequality for L527.** This part is not about the
family. Use the notation of L1452 for a sequence of `k + 1` anchors
`c_0 < ... < c_k` of one orbit: depths `d_i`, banks `m_i`, gaps
`G_i` between the end of the run at `c_i` and `c_(i+1)`, hop lengths
`K_i = G_i + d_(i+1)` with sum N, and tolls `A_i`. Let z be the
number of even steps from `c_0` to `c_k`, `Q_i = 3 d_(i+1) - 2 G_i`
with sum S, `eta = 1/100`, and

    R = N - log2 m_0 - sum_i log2 A_i - eta log2(2^N m_k),    delta = 1 - (3/5 + eta) alpha.

A time t is **present-dominated** when `3 v2(x_t + 1) - 2t` is at
least its value at every later time.
[[theory/spine_potential/L527_g1_tower_kill/_index|L527, which is open, says that no orbit has depths tending to infinity along its present-dominated times]].
The report: every such sequence has

    R >= delta N + (alpha/5) S + (1 + 2 eta)(alpha - 1) z +
         eta alpha d_k - (1 + eta) log2 m_0 - eta alpha d_0,

and L527 follows if, for one number c and one `beta < alpha/5`, every
sequence of successive present-dominated anchors with all `Q_i > 0`
has

    R <= delta N + (1 + 2 eta)(alpha - 1) z + beta S + c (k + 1).

*Argument.* For the lower bound: running a gap from 0 gives
`sum_i log2 A_i <= alpha sum_i G_i - (alpha - 1) z`; the height is
`log2(2^N m_k) = log2 m_0 + alpha (N + d_0 - d_k - z)` plus at most
`2 - alpha` for each even step; and `S = 3N - 5 sum_i G_i`. For the
implication: on an orbit with depths tending to infinity along its
present-dominated times, the anchor after a late present-dominated
anchor is the first time that maximizes the score after its exit, the
`Q_i` are positive and tend to infinity, and so `S/k` tends to
infinity along the sequences that start at one fixed anchor.
Subtracting the two displays gives
`(alpha/5 - beta) S <= c (k + 1) + (1 + eta) log2 m_0 + eta alpha d_0`,
which fails for large k. The upper bound is not proved; for a fixed k
it follows, with a constant that depends on k, from Evertse's
theorem. `delta = 0.0331...` is positive.

## Where the reports stop

Each report needs either a bounded number of terms or a spread of the
counts of order d. The sources give words of the family on which all
of them say nothing, at every large depth. On each plateau take a
word in which all factors of `ceil(8 log2 M)` letters are different.
Then a periodic piece of period p has fewer than `p + 8 log2 M + 1`
letters, so reports 1 to 3 and 5 need a number of pieces that grows,
and reports 6 and 7 do not apply. If moreover the first half of the
plateau has about a quarter of ones and the second half about three
quarters, the counts of report 9 vary by an order of `M/d`, far above
d, and the word has more minority letters than report 8 excludes.
Letters chosen independently, a one with probability 1/4 in the first
half and 3/4 in the second, give such a word with probability tending
to 1. Whether a positive integer follows such a word is not decided
by anything on this page. The corpus has no proof of Theorem A; the
nearest claims are L13502 and L13513.
