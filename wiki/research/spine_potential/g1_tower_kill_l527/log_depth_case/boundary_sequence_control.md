---
name: research/spine_potential/g1_tower_kill_l527/log_depth_case/boundary_sequence_control
title: A sequence of boundary integers that misses every plateau and stays below the entry bound
desc: |
  A control for the entry inequality of the log-depth family of L527.
  For any plateau words, one sequence of positive integers starts on
  a true orbit, has true blocks on about M/d letters on both sides
  of every later change of depth, and grows as the plateaus ask; yet
  no plateau takes one integer to the next, and with the weights of
  the entry inequality its entry height is below
  Lambda + 32 M/(d (d + 1)) at every large depth. A second reader
  judged that it stands.
tags: []
sources: []
created: 2026-12-04T06:47:15Z
updated: 2026-12-04T06:47:15Z
---

# A sequence of boundary integers that misses every plateau and stays below the entry bound

[[research/spine_potential/g1_tower_kill_l527/log_depth_case/_index|..]]

***

**This page reports one control for the entry inequality of a plateau:
a sequence of positive integers, one at each change of depth, that
has everything a true orbit has near the changes and nothing in
between. It is not an orbit, and it refutes no statement about
orbits.**

[[research/spine_potential/g1_tower_kill_l527/log_depth_case/entry_price|The page on the entry inequality has the inequality, the entry height, the plateau's own multiplier `2^Lambda`, and the reduction of Theorem A to a surplus of `32 M/(d (d + 1))` at every large depth]].
[[research/spine_potential/g1_tower_kill_l527/log_depth_case/change_of_depth|The page on the change of depth has three other controls that pass local tests, among them boundary integers with true blocks on about `M/d^3` letters at each end of a plateau whose sum of tolls no word gives]].
The control here is for arbitrary words, its true blocks cover about
`M/(4 alpha d)` letters on each side of a change, and it starts from
one fixed positive integer.

**Standing of what is here.** *Report.* The statement and its
argument come from a working text and are restated in the notation of
the page on the entry inequality. A second reader, who did not write
the text, judged that the statement stands, as a result of its own
and not a remark, and the last section says what that reader checked.
The argument was derived again for this page and one sequence was
built to the depth 21. That is one reading and not a review. Nothing
here has a tier, and the programs named are not in the repository.

## Notation

T is the shortcut map, `alpha = log2 3`, and the depth of x is the
2-adic valuation of `x + 1`. For a depth `f >= 6` put `D_f = 3^f`,
`C_f = 3^f - 2^f`, `a_f = floor(alpha f) - 2` and `M_f = 2^(f-6)`. A
**block** of depth f with the letter b, 0 or 1, is f odd steps and
then `a_f - f + b` even steps. It takes an integer y of depth exactly
f to the integer z with

    2^(a_f + b) z = D_f y + C_f,        D_f (y + 1) = 2^f (1 + 2^(a_f - f + b) z).        (1)

In `Y = y + 1` the block is `Z = gamma Y + tau`, with
`gamma = D_f/2^(a_f + b)` in `(2, 8)` and
`tau = 1 - 2^(-(a_f - f + b))` in `[1/2, 1)`. For a run u of n blocks
of depth f, with `S_j` the number of even and odd steps of its first
j blocks and `S(u) = S_n`,

    F(u) = C_f sum_(j<n) D_f^(n-1-j) 2^(S_j),        2^(S(u)) y_n = D_f^n y_0 + F(u).

For each `f >= 6` fix a **plateau word** `W_f` of `M_f` letters. Any
words will do. Put

    P_f = D_f^(M_f),    Q_f = 2^(S(W_f)),    F_f = F(W_f),    Lambda_f = log2(P_f/Q_f),

so that the plateau would take an integer x to `(P_f x + F_f)/Q_f`.
`Lambda_f` is between `M_f` and `3 M_f`.

**Flanks.** Fix `F_0 >= 7`, and for each `f >= F_0` integers
`1 <= u_f <= M_(f-1)` and `1 <= v_f < M_f`. The **old flank** at f is
the run of the last `u_f` letters of `W_(f-1)`, at the depth
`f - 1`, and the **new flank** is the run of the first `v_f` letters
of `W_f`, at the depth f. A positive integer x **has the flanks** at
f when a positive integer goes through the blocks of the old flank,
with their depths and their numbers of steps, and arrives at x, and
x goes through the blocks of the new flank and arrives at an integer
of depth exactly f. With `P^-`, `S^-`, `F^-` for the old flank and
`P^+`, `S^+`, `F^+` for the new one, let `K_f` be the class of the
integers x with

    2^(S^-) x = F^-  modulo  P^-,        P^+ x + F^+ = 2^(S^+) (2^f - 1)  modulo  2^(S^+ + f + 1).        (2)

It is one class modulo `Pi_f = P^- 2^(S^+ + f + 1)`, a power of 3
times a power of 2.

## The statement

**Lemma.** A positive integer has the flanks at f exactly when it
lies in `K_f`.

**Statement.** Let `eps > 0` and suppose that

    log2 Pi_(f+1) <= Lambda_f - eps M_f        for every f >= F_0.        (3)

Let `F >= F_0` with `eps M_F >= 4`.

1. There is a positive integer N whose orbit goes through the
   plateaus `W_6, ..., W_(F-1)` and then the new flank at F, and
   arrives there at an integer of depth exactly F.
2. For every such N, let `x_F` be the integer of its orbit that
   begins the plateau of depth F. There are positive integers
   `x_F < x_(F+1) < ...` such that, for every `f >= F`, `x_f` has
   the flanks at f, and with
   `E_f = P_f x_f + F_f - Q_f x_(f+1)` and `Y_f = x_f + 1`:
   `0 < E_f <= Q_f Pi_(f+1) <= P_f 2^(-eps M_f)`;
   `0 < Q_f Y_(f+1) - P_f Y_f < P_f - Q_f`; and
   `F_f - Q_f (x_(f+1) - x_f)` is `E_f` modulo `P_f - Q_f`, with
   `0 < E_f < P_f - Q_f`.

So the plateau `W_f` never takes `x_f` to `x_(f+1)`, which would be
`E_f = 0`. The second line is the growth that a true plateau has, by
the bound (2) of the page on the entry inequality. The third is the
congruence of a circular word, missed by a relative amount of at
most `2^(1 - eps M_f)`.

**With the weights of the entry inequality.** Let `W_f` have
`floor(M_f {f alpha})` letters 1, in any order, where `{t}` is the
fractional part, and take `u_f = v_f = floor(M_(f-1)/(2 a_f))` for
`f >= 13`. Then (3) holds with `eps = 1/2` and `F_0 = 13`, so every
`F >= 13` serves. The flanks have `(1 + o(1)) M_f/(4 alpha f)`
letters, `Lambda_f` is in `[2 M_f, 2 M_f + 1)`, and the entry height
`H_f = log2 Y_f` has

    2 (M_f - M_F) + log2 Y_F < H_f < 2 (M_f - M_F) + (f - F) + log2(Y_F + 1).

Hence `H_f < Lambda_f + 32 M_f/(f (f + 1))` for every large f, from
a point that depends on F and `Y_F`; and the same with any positive
constant in the place of 32. From `f = 14` on, the pair
`x_f, x_(f+1)` also passes the two tests of valuations at the ends
of a plateau that the last step of the argument states.

## Argument

*The lemma.* Let x be a positive integer of `K_f`. By the second
congruence the new flank takes x to an integer z that is
`2^f - 1` modulo `2^(f+1)`, of depth exactly f. The integers between
are rational. Computed forward from x by (1) their denominators are
powers of 2, and computed backward from z they are powers of 3, so
they are integers; and they are positive, because Y grows. Now read
(1) backward: if z is a positive odd integer, then
`1 + 2^(a_f - f + b) z` is odd, so y has depth exactly f, its f odd
steps and `a_f - f + b` even steps are those of the block, and they
end at z. So every block of the new flank is a true block, from the
last to the first, and x has depth exactly f. By the first
congruence `x' = (2^(S^-) x - F^-)/P^-` is an integer, and the same
reading backward from x, which is positive and odd, makes every
block of the old flank a true block and `x'` positive. Conversely an
integer with the flanks satisfies both congruences, by the
composition law. The two moduli are coprime, and the coefficients of
x are units.

*The start.* The parity word of the plateaus `W_6, ..., W_(F-1)`,
of the new flank at F and of `1^F 0` is finite, so the positive
integers with that word are a class modulo a power of 2. Such an N
runs through true blocks, since each block begins with its f odd
steps after an even step. Its integer `x_F` has the flanks at F: the
old flank is part of `W_(F-1)`, and the new one ends at depth
exactly F.

*The choice.* Given a positive `x_f` in `K_f`, put
`h = (P_f x_f + F_f)/Q_f`, and let `x_(f+1)` be the largest element
of `K_(f+1)` below h, so that `0 < h - x_(f+1) <= Pi_(f+1)`. Then
`E_f = Q_f (h - x_(f+1))` is a positive integer, at most
`Q_f Pi_(f+1)`, which is at most `P_f 2^(-eps M_f)` by (3). When h
itself lies in `K_(f+1)` the choice is `h - Pi_(f+1)`.

*The growth.* By the composition law
`Q_f Y_(f+1) - P_f Y_f = (F_f - P_f + Q_f) - E_f`. On the plateau,
`(F_f - P_f + Q_f)/P_f` is the sum over its blocks of `tau` divided
by the product of the `gamma` up to and including that block. The
first term is above `(1/2)/8`. And `tau < gamma - 1`, so the term of
a block is below the difference of the reciprocals of the products
before and after it, and the sum is below `1 - Q_f/P_f`. Since
`E_f/P_f <= 2^(-eps M_F) <= 1/16`, the second line of the statement
follows. It gives `Y_(f+1) > (P_f/Q_f) Y_f > Y_f`, so `x_(f+1)` is
positive, and by the lemma it has the flanks at `f + 1`. Last,
`F_f - Q_f (x_(f+1) - x_f) = E_f - (P_f - Q_f) x_f`, and
`E_f <= P_f/16 < P_f - Q_f`, because `P_f/Q_f > 2`.

*The weights.* `Lambda_f = alpha f M_f - a_f M_f - floor(M_f {f alpha})`,
which is `2 M_f` plus the fractional part of `M_f {f alpha}`. With
`r = floor(M_(f-1)/(2 a_f))` and B the number of letters 1 in the
new flank,

    log2 Pi_f = (f - 1) alpha r + a_f r + B + f + 1 = 2 a_f r + (2 + {f alpha} - alpha) r + B + f + 1,

which lies between `M_(f-1) - 2 a_f + f + 1` and
`M_(f-1) + 3 r + f + 1`. For `f >= 13`, `a_(f+1) >= 20` and
`(f + 2)/M_f <= 15/128`, so
`log2 Pi_(f+1) < (1 + 3/40 + 15/128) M_f < 3 M_f/2`, which is (3)
with `eps = 1/2`; and `M_F/2 >= 4`. For the height, divide the
second line of the statement by `Q_f` and by the product of the
`P_l/Q_l` for `F <= l <= f`. The terms added are below the
differences of the reciprocals of these products, so `Y_f` divided
by the product for `l < f` lies between `Y_F` and `Y_F + 1`. The
logarithm of that product is the sum of the `Lambda_l`, which is
between `2 (M_f - M_F)` and `2 (M_f - M_F) + f - F`. The bound for
`H_f` holds as soon as
`(f - F) + log2(Y_F + 1) - 2 M_F <= 32 M_f/(f (f + 1))`.

*Two tests at the ends.* Let `J = x_(f+1) - x_f`. The depths give
`v_2(J) = f`. Let g and g' be the numbers of even steps of the first
blocks after `x_f` and after `x_(f+1)`, and y, y' the integers after
those blocks. By (1) at both,

    3^(f+1) J/2^f + 1 = 2^(g'+1) y' - 3 * 2^g y,

and y and y' are -1 modulo `2^f`, so the left side has the 2-adic
valuation `min(g, g' + 1)`, plus 1 when `g = g' + 1`. For the powers
of 3, let k and k' be the numbers of even steps of the last blocks
before `x_f` and `x_(f+1)`. By (1), `3^(f-1)` divides `2^k x_f + 1`
and `3^f` divides `2^(k') x_(f+1) + 1`. If `k != k'`, then
`|k - k'|` is 1 or 2 and `v_3(J)` is 0 or 1. If `k = k'`, let l and
l' be the numbers of even steps of the blocks before those, and
`t = max(l, l')`. The same divisibility one block earlier gives

    v_3(J) = f - 1 + v_3(2^t - 3 * 2^(t-l') + 2 * 2^(t-l)) < 2 (f - 1)        for f >= 8,

because the number in the bracket is positive and below `3^(f-1)`.
These two values are what a pair of consecutive boundary integers of
an orbit must have. They use one block after each integer and two
before, which the flanks hold once `floor(M_(f-1)/(2 a_f)) >= 2`,
that is from `f = 14`.

## Computed

For this page the sequence was built with the weights of the entry
inequality, the letters 1 spread evenly, `F = 13`, and N the least
positive integer of its class. N has 2000 bits and `x_13` has 2257.
The flanks have 1, 3, 6, 11, 21, 39, 73, 141 and 264 letters at the
depths 13 to 21. On each of the eight steps from 13 to 20 the
program checked (3), the three lines of the statement, that true
orbits go through both flanks, and that `v_2(J) = f`. The orbit of
`x_f` leaves the word `W_f` before the end of the plateau each time.
`E_f/P_f` is about `2^(-123)` at `f = 13` and `2^(-16119)` at
`f = 20`.

| depth f | bits of `Y_f` | `2 M_f + 32 M_f/(f (f + 1))` |
| ---: | ---: | ---: |
| 13 | 2257 | 278.5... |
| 17 | 6099 | 4310.1... |
| 20 | 34771 | 34016.3... |
| 21 | 67540 | 67805.6... |

So with this N the entry height is below the bound from the depth
21 on in the range computed. The 2000 bits of N are the constant
`log2(Y_F + 1) - 2 M_F` of the statement. The second reader's first
sequence is this one: it has the same 264 letters, a period of
16650 bits and the same 67540 bits at the depth 21, and it goes on
to the depth 24, with the height below the bound at 21, 22, 23
and 24.

## What it says and what it does not give

- **What an argument for the entry inequality must use.** The
  sequence starts on a true orbit of one positive integer, consists
  of positive integers of the right depths, has true blocks on both
  sides of every change of depth, passes the two tests at the ends,
  grows by the plateau's multiplier, and misses the circular
  congruence by a relative amount that is exponentially small. Its
  entry height is below `Lambda + 32 M/(d (d + 1))` at every large
  depth. So no argument from these facts gives the entry inequality
  with that surplus. A proof has to connect the two ends of a
  plateau through the letters between the flanks, or use something
  that the sequence lacks.
- **Where the period enters.** (3) is used once, to make `E_f` small
  against `P_f`. The second reader prescribed the whole old plateau
  at one depth, where `Pi` exceeds `P_f`: the choice still gave a
  positive integer with true flanks, but
  `Q_f Y_(f+1) - P_f Y_f < 0`.
- **Not an orbit.** The orbit of N goes through the first chosen
  integer only. Nothing says that it has the words `W_f` beyond the
  flank at F.
- **Not a counterexample to the entry inequality.** No `x_f` enters
  its plateau word in the sense of the page on that inequality, and
  the inequality is about integers that do.
- **Another word may join two chosen integers.** The statement is
  about the prescribed `W_f`. The second reader gives a case at
  `F = 13` where a word that differs from `W_13` by one exchange of
  two adjacent letters takes `x_13` to `x_14`.
- **Not the log-depth family.** Its target and the open test at the
  one cheap cut stand as the other pages state them.

## What the second reader checked

A second reader judged that the statement stands and that it is a
result of its own, beside the control with flanks of order `M/d^3`.
It made the statement exact: the new flank ends at depth exactly f,
the choice is the largest element strictly below, so that the upper
bound for `E_f` is attained when the plateau hits the class, and N
is fixed once from the finite start. It wrote a program of its own,
with exact integers. On 4,428 pairs of flanks at seven depths the
class (2) agreed with the parity word of the joined flanks. Two
sequences with the weights above, one with the letters 1 spread
evenly and one with them in clusters, passed every line through the
depths 24 and 22. Seven more steps had the weights 0 and `M_f` in turn. On
true orbits through a whole plateau, at the depths 20 and 23, the
program found `E = 0`. It also ran the construction on positive
rationals, on 2-adic integers and on the maps `5x + 1` and
`3x - 1`, to find the step at which each differs. The working text
does not give the words of its own figures, so those figures were
not checked.
