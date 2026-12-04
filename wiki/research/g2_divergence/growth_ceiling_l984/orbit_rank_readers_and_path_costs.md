---
name: research/g2_divergence/growth_ceiling_l984/orbit_rank_readers_and_path_costs
title: Matrix readers and ranks, and the cost of a multiple of 6^r
desc: |
  Three reports on ways to the linear floor. The score Q(n), the
  largest t - 49 E_t(n) within 32 b(n) steps, is read from the
  orbit; a matrix reader of the binary digits that fits it within
  b(n)/61440 needs a dimension above b(n)/2520. No rank is a real
  matrix reader of the digits of n + 1 of dimension at most four.
  The least cost of a path to a multiple of 6^r is not
  superadditive: p(10) = 14 < 2 p(5). A second reader judged that
  each stands. None gives a floor.
tags: []
sources: []
created: 2026-12-04T05:25:40Z
updated: 2026-12-04T06:52:07Z
---

# Matrix readers and ranks, and the cost of a multiple of 6^r

[[research/g2_divergence/growth_ceiling_l984/_index|..]]

***

**This page has three reports on objects that were tried as ways to
the linear floor: a rank that is read from the orbit itself, which
no small matrix reader of the binary digits can fit; the real
matrix readers of dimension at most four, none of which is a rank;
and the least cost of a path to a multiple of `6^r`, which is not
superadditive. The page proves nothing about an orbit.**

[[research/g2_divergence/growth_ceiling_l984/reported_obstructions|The page of reported obstructions has the ranks that are read from the binary digits of `n + 1`, and the phase scores for the one-ratio hypothesis]].
The three reports here stand beside those.

**Standing of what is here.** Each section is a report: a statement
and its argument, taken from working texts and restated in the
notation of this folder. A second reader, who did not write the
texts, judged that each statement stands, and each section says what
that reader checked and what it did not. The argument of the first
section was derived again for this page, step by step. The argument
of the second was derived in part, and that section says which
parts were not. The finite facts of the third were computed again,
by a program that is not in the repository. That is one reading and
not a review. Nothing on this page has a tier, and no record is
filed.

## Notation

`T` is the shortcut map on the positive integers: `T(x) = x/2` for
even x and `(3x + 1)/2` for odd x. `E_t(n)` is the number of even
terms among `n, T(n), ..., T^(t-1)(n)`, and `b(n)` is the bit length
of n. A word is a sequence of letters O and E, and n follows a word
of N letters when its first N terms are odd at the letters O and
even at the letters E.
[[theory/g0_cycles/L118_joint_local_blindness/_index|By L118 (A) (tier 0) each word of N letters is followed by exactly one class of integers modulo `2^N`]].
If n and `n'` follow one word of i letters, with a letters O, then

    T^i(n') - T^i(n) = 3^a (n' - n)/2^i.

## A matrix reader of the rank of the orbit

**The rank.** For `n >= 1` put

    Q(n) = the largest t - 49 E_t(n) over the integers 0 <= t <= 32 b(n).

Call `t - 49 E_t(n)` the score of n at the time t: an odd step adds
1 to it and an even step takes 48 from it. So `0 <= Q(n) <= 32 b(n)`.
At an even n, `Q(T(n)) <= Q(n) + 48`, because the scores of `T(n)`
up to the time `32 b(n) - 1` are those of n one step later, plus 48,
and `b(T(n)) < b(n)`. So as a function of `y = n + 1` the number Q
has the bounds (i) and (iii) of a rank, in the sense of the page of
reported obstructions. It has (ii), and then it is a rank and gives
(LF), exactly when the largest score of `T(n)` is taken before the
time `32 b(n)` at every odd n. The corpus has no proof of that.
This report does not bear on it. It is about computing Q from the
digits of n.

**Two kinds of reader.** A reader gets the binary digits
`w_1, ..., w_B` of an integer of B bits, in one fixed order, from
the lowest or from the highest.

- A **matrix reader of dimension d** has two square matrices `M_0`
  and `M_1` of size d, a row `l` and a column `g`, and returns
  `l M_(w_1) ... M_(w_B) g`. The sums and products are those of the
  real numbers; or the sum is the maximum and the product is the
  sum, with entries that are real or minus infinity; or the same
  with the minimum. The entries may depend on B.
- A **scalar reader with S states** reads from the lowest digit. It
  holds one of S states and one real number. The first state and
  number are fixed. The next state depends on the state and the
  digit. For each state and digit the next number is a nondecreasing
  function of the number, and for each last state the value returned
  is a nondecreasing function of the last number.

**Statement.** Let `h >= 1` be an integer, `m = 1024 h` and
`B = 15 m + 3`. There is a finite set X of positive integers n with
`b(n) = b(n + 1) = B`, defined without any reader, such that for a
reader R of the digits of n, and equally for a reader of the digits
of `n + 1`:

1. if R is a matrix reader of dimension d with
   `|R - Q(n)| <= h/4` for every n in X, then
   `d >= m/(8 log2(2 + 128 B/h)) > (B - 3)/2520`;
2. if R is a scalar reader with S states, and `|R - Q(n)| < h/2` for
   every n in X, or `Q(n) <= R < Q(n) + h` for every n in X, then
   `S >= 2^(m/8) = 2^((B - 3)/120)`.

Here `h/4 = (B - 3)/61440`. So a reader that fits Q with an error
`o(B)` on all integers of B bits, at these lengths, has a dimension
of the order of B at least, or exponentially many states.

**Argument.** Put `e = m/16`, `a = m - e`, `L = 4m` and
`J = 10 m + 2`, so that `B = m + L + J + 1`.

*Step 1: the low blocks.* Take the words of m letters with exactly e
letters E, all in the second half. There are `C(m/2, e) >= 8^e` of
them, because each factor `(8e - k)/(e - k)` is at least 8. Let r be
the integer of `[0, 2^m)` that follows such a word; it is odd and
not `2^m - 1`. For every integer `t >= 0` the integer `2^m t + r`
follows the same word, and

    T^m(2^m t + r) = 3^a t + c_r,        c_r = T^m(r),

by the formula of the notation. Moreover `0 < c_r < 3^a < 2^L`: if
the term `x_i` of r, after `a_i` odd steps, is below the even number
`3^(a_i) 2^(m-i)`, then the next term is below
`3^(a_(i+1)) 2^(m-i-1)`, at an odd step because `x_i` is at most
that number less 1. The `c_r` are distinct. Indeed `2^i (x_i + 1)/3^(a_i)`
does not change at an odd step and grows by `2^i/3^(a_i)` at an even
one, so `2^m (c_r + 1) = 3^a (r + 1 + S_r)`, with `S_r` the sum of
the `2^i/3^(a_i)` over the even steps. The even step with k even
steps before it is at a place `i >= m/2` with `a_i = i - k`, so
`0 < S_r < (2/3)^(m/2) 3^e/2 = (256/2187)^e/2 < 1`, and `c_r` gives
r back.

*Step 2: a set of blocks that separate.* Call an ordered pair
`(r, r')` of these blocks good when the integers of the class of
`c_(r') - c_r - 1` modulo `2^L` have at least h even terms among
their first L. By L118 (A) the classes modulo `2^L` with fewer than
h even terms among the first L number at most the sum of the
`C(L, k)` over `k <= h`, which is at most
`(L/h)^h (1 + h/L)^L < (3L/h)^h = 12288^h < 2^(14 h)`. For a fixed
r the classes of `c_(r') - c_r - 1` are distinct, and so are those
of `c_r - c_(r') - 1`. So r has fewer than `2^(1 + 14 h)` partners
`r'` for which `(r, r')` or `(r', r)` is not good. Choosing blocks
one by one, and discarding the partners of each, leaves a set of at
least `2^(3m/16 - 1 - 14 h) >= 2^(m/8)` blocks in which every
ordered pair is good. Call them the kept blocks.

*Step 3: the high words.* Let `(r_i, r_j)` be an ordered pair of
distinct kept blocks, with `c_i` and `c_j` for their `c_r`. Let
`t_0` be the integer of `[0, 2^L)` with
`3^a t_0 = -(c_i + 1)` modulo `2^L`. Let `d_0` be the term of
`3^a t_0 + c_j` after L steps, p the number of odd steps among
them, v the integer of `[2^J, 2^(J+1))` with
`3^(a+p) v = -d_0` modulo `2^J`, and

    t_ij = t_0 + 2^L v,

an integer of exactly `L + J + 1` bits. After its first m steps the
start `2^m t_ij + r` is at `3^a t_ij + c_r`. For `r = r_i` this is
`-1` modulo `2^L`, so the next L terms are odd. For `r = r_j` it is
in the class of `c_j - c_i - 1` modulo `2^L`: its next L terms have
the parities of those of `3^a t_0 + c_j`, at least h of them even,
and after them the term is `d_0 + 3^(a+p) v`, a positive multiple
of `2^J`, so the next J terms are even. Let X be the set of the
integers `2^m t_ij + r_k`, over the ordered pairs of distinct kept
blocks and all the kept blocks `r_k`. Each has B bits. So has each
`n + 1`, with the same high word, because `r_k + 1 < 2^m`.

*Step 4: the ranks in the column of `t_ij`.* The start
`2^m t_ij + r_i` has the score `H = m + L - 49 e = 31 m/16` at the
time `m + L`, so its Q is at least H. For the start
`2^m t_ij + r_j`: up to the time m the score is at most m, which is
at most `H - h`. At the time `m + s`, with `0 <= s <= L` and `F_s`
even terms among those s, the score is `m - 49 e + s - 49 F_s`; the
odd terms among the s are at most those among the L, so
`s - F_s <= L - h`, and the score is at most `H - h`. The next J
even terms lower it. From the time `m + L + J = B - 1` to the time
`32 B` it is at most `32 B - 49 J = -10 m - 2`. So this Q is at most
`H - h`. In the column of `t_ij` the block `r_i` is above the block
`r_j` by at least h, and in the column of `t_ji` it is the reverse.

*Step 5: a scalar reader.* Suppose two kept blocks leave the reader
in the same state after the m low digits. Their numbers are in one
order, say that of `r_i` is at most that of `r_j`. On the same high
word the states stay equal and the order is kept, to the value
returned. So R is at most as large at `2^m t_ij + r_i` as at
`2^m t_ij + r_j`. But there Q is larger by h at the first, which an
error below `h/2` on each side keeps strict, and so does an error
in `[0, h)`. So the kept blocks leave distinct states, and
`S >= 2^(m/8)`.

*Step 6: a matrix reader.* Form the array of the values of Q with a
row for each kept block and a column for each high word `t_ij`. Its
entries are in `[0, 32 B]`, and two rows differ by at least h at
some column. A matrix reader, cut between the low block and the
high word, returns a sum over `k <= d` of a number that depends on
the row and k times a number that depends on the column and k; this
holds for either order of reading. With real sums and products the
rows of the reader's array therefore lie in a real space of
dimension at most d. If the error is at most `h/4`, they are at
least `h/2` apart in the largest coordinate and within
`32 B + h/4` of 0. Cubes of side `h/2` about them, inside that
space, do not overlap and lie in a cube of side `64 B + h`, so the
rows number at most `(2 + 128 B/h)^d`. With the maximum for the sum,
the entry is the largest `A_k + D_k` over k, with `A_k` from the row
and `D_k` from the column. Drop each k whose `D_k` is minus infinity
at every column, and move a constant from `D_k` to `A_k` so that the
largest `D_k` over the columns is 0. Then `A_k <= 32 B + h/4`, by
the column where `D_k = 0`. Raise each `A_k` below `-h/4` to
`-h/4`: no entry changes, because every entry is at least `-h/4`
and a raised term is at most `-h/4`. Two rows now differ by at most
the largest difference of their `A_k`, so the vectors
`(A_k)` are at least `h/2` apart, in a cube of side `32 B + h/2`,
and the same count holds. With the minimum, apply this to
`32 B - Q`. The rows are at least `2^(m/8)`, and
`128 B/h + 2 < 2^21` because `B/h <= 15363`. So `d > m/168`.

**What it says.**

- **The rank of the orbit is not a small reader of the digits.** A
  matrix reader that fits Q on all integers of B bits within
  `B/61440` has a dimension above `(B - 3)/2520`, whatever its
  entries, and they may change with B.
  [[theory/g2_divergence/L13542_discrete_digit_rank_obstruction/_index|L13542 (tier 0) excludes the readers of one fixed size whose values lie in a lattice from being a rank]];
  this is about one function and about readers that grow.
- **Small sizes mislead.** `Q(n) = v_2(n + 1)` for every
  `n < 2^25`, as the second reader computed, so up to that size one
  counter reads Q. At `n = 2 (2^49 - 1)` an even step is followed by
  49 odd ones: `Q(n) = 1` and `v_2(n + 1) = 0`.
- **For fits up to a length.** A reader that fits Q on every
  integer of at most N bits fits it at the largest length
  `B = 15360 h + 3` that is at most N, which is within 15360 of N.

**What it does not give.**

- **Nothing on whether Q is a rank.** The inequality
  `Q(n) >= 1 + Q(T(n))` at the odd n is not touched.
- **No upper bound for the dimension**, no bound at every length,
  none for an error on average, and none for a rank with another
  horizon than `32 b(n)`.
- **Nothing for a reader that only bounds Q from above.** The
  reader with one state that returns 32 for each digit returns
  `32 B >= Q(n)`. The argument needs an error below `h/4` on both
  sides.

**Standing.** *Report.* From working notes, in six steps, with the
dimension given as of the order of B for large m. A second reader
judged that the statement stands, and gave it the constants above
and the form for every `h >= 1`. It followed the six steps, and
with a program of its own it built low blocks and high words at
`m = 1024` to `8192` and computed Q on them through the whole
horizon: the least difference found in the required direction is
1469 at `m = 1024` and 8192 at `m = 8192`. It did not list the whole
set of kept blocks at such a size; their number, and the bound for
arbitrary real entries, rest on the argument. The argument on this
page was derived for it. The identities of step 1 were recomputed
at `m = 12`, and `Q(n) = v_2(n + 1)` for `n < 2^12`.

## No rank is a real matrix reader of dimension at most four

Write `y = n + 1`. As on the page of reported obstructions, a
**rank** is a function G on the integers `y >= 1` with, for some
real A and K,

    (i)    0 <= G(y) <= A log2 y,
    (ii)   G(2u) >= 1 + G(3u)        for every integer u >= 1,
    (iii)  G(u) <= G(2u - 1) + K     for every integer u >= 1.

A rank gives (LF). The section before this one is about readers
that fit one function at one length, with entries that may change
with the length. This section is about one fixed reader that would
be a rank at every length. Its letters are its own.

**The reader.** Write the binary digits of `y >= 1` from the lowest
as `w_0, ..., w_(k-1), 1`. The word `w = w_0 ... w_(k-1)` of the
digits below the top one runs over all finite binary words, and it
is empty for `y = 1`. A **real reader of dimension d** has two real
square matrices `M_0, M_1` of size d, a real row `l` and a real
column `g`, all fixed, and returns

    G(y) = l M(w) g,        M(w) = M_(w_0) M_(w_1) ... M_(w_(k-1)),

with `M(w)` the identity for the empty word. A reader that takes
the digits from the highest is of this kind, with the transposed
matrices, and so is one that has a matrix for the top digit as
well, with another column. The **least dimension** of a function G
is the least d for which a real reader of dimension d returns G.

**Statement.** No function on the integers `y >= 1` whose least
dimension is at most four is a rank. The same holds when (i) is
replaced by `b <= G(y) <= b_0 + b_1 log2 y`, for fixed real `b`,
`b_0` and `b_1`.

The matrices may be singular and need not commute, and the values
need not lie in a lattice.
[[theory/g2_divergence/L13542_discrete_digit_rank_obstruction/_index|L13542 (tier 0) excludes the readers of every dimension whose values lie in a lattice]].
The bound (iii) is needed: `v_2(y)` is returned by a reader of
dimension two, with `l = (1, 0)`, `g = (0, 1)`, the matrix with the
rows `(1, 1)` and `(0, 1)` for the digit 0 and the matrix with the
rows `(0, 0)` and `(0, 1)` for the digit 1. It has (i) and (ii), and
it fails (iii) at `u = 2^j` for every `j > K`.

**The argument** has five parts. Parts 1, 3 and 4 and the first
half of part 5 were derived for this page. Part 2 is a statement
that is reported on another page, and the second half of part 5
goes into the proof of that statement; these two are given as the
report has them and were not derived here.

Write `|w|` for the length of a word and `||X||` for a norm of a
matrix. A matrix that depends on a word is **bounded** when its
norms are, and it **grows linearly** when there are `c > 0` and
words v of unbounded length with `||X(v)|| >= c |v|`.

*Part 1: coordinates.* Let a reader of the least dimension
`d <= 4` return G. The rows `l M(u)`, over the words u, span the
rows of length d: otherwise their span, which the `M_b` keep, gives
a reader of a smaller dimension. So do the columns `M(z) g`. Take
words `u_1, ..., u_d` and `z_1, ..., z_d` with the rows `l M(u_i)`
independent and the columns `M(z_j) g` independent. For a word w,
the values of G at the integers with the words `u_i w z_j` are the
entries of `R M(w) S`, with fixed invertible matrices R and S, and
by (i) they lie between 0 and `A (|w| + c_0)`. So

    ||M(w)|| <= L (1 + |w|)        for every word w.        (G)

Choose coordinates in which `M_0` and `M_1` are upper triangular in
blocks, and the diagonal blocks at each place have no common
invariant subspace besides 0 and the whole. Call the diagonal
blocks of `M(w)` its **factors**. A factor of a product is the
product of the factors, and by (G) each factor is `O(1 + |w|)`.

Each factor is bounded. Let `P(w)` be a factor, of size t. For a
unit column x, the spans of the `P(u) x` over `|u| <= i` grow with i
until they stop; where they stop the span is invariant, so it is
the whole. Hence the `P(u) x` with `|u| <= t - 1` span, and by
compactness there is `c > 0` such that every unit row `xi` and
every unit column x have a word u with `|u| <= t - 1` and
`|xi P(u) x| >= c`. Taking the row and the column at which two
products have their norms gives a u with
`||P(v) P(u) P(w)|| >= c ||P(v)|| ||P(w)||`. If `||P(w)|| > 1/c`
for some w, copies of w with such words between them have products
that grow exponentially in the number of copies, on words whose
length grows linearly, against (G). So `||P(w)|| <= 1/c`.

G is not bounded: by (ii) and (i), `G(2^j) >= j + G(3^j) >= j`. So
there are at least two factors.

*Part 2: two bounded blocks.* Suppose that in some coordinates

    M(w) = [ U(w)  X(w) ]
           [  0    V(w) ]

with `U(w)` and `V(w)` bounded. Then `X(w)` is the sum over the
places i of `U(w_(<i)) X_(w_i) V(w_(>i))`, with `w_(<i)` and
`w_(>i)` the digits before and after the place i, and `G(y)` is a
bounded function plus a fixed linear function of `X(w)`.
[[research/g2_divergence/growth_ceiling_l984/reported_obstructions|This is the reader of the report "matrix products bounded on both sides of a window" on the page of reported obstructions, with a window of one digit, and the statement there is that such a G, if it is bounded below, fails (ii) or (iii) for every K]].
There the products run over all the digits of y, and here they stop
below the top one. The second reader of the present statement
followed the proof of that one, found it correct, and found that it
gives both forms. So a reader with two bounded blocks is no rank.
With part 1 this settles the readers with two factors.

*Part 3: three factors.* Now

    M(v) = [ A(v)  H(v)  F(v) ]
           [  0    B(v)  J(v) ]
           [  0     0    C(v) ]

with bounded factors A, B and C. For words v, u and w the corner
of `M(v) M(u) M(w)` is

    F(vuw) = A(vu) F(w) + A(v) H(u) J(w) + A(v) F(u) C(w) +
             H(v) B(u) J(w) + H(v) J(u) C(w) + F(v) C(uw).

For `|u|` below the size of B, (G) bounds the left side and five
of the six terms by a multiple of `1 + |v| + |w|`, so it bounds
`H(v) B(u) J(w)` as well. Take u as in part 1, for the row at which
`H(v)` has its norm and the column at which `J(w)` has its norm:

    ||H(v)|| ||J(w)|| <= C_0 (1 + |v| + |w|)        for all words v and w.        (P)

If H is bounded, the first two factors make one bounded block, and
part 2 applies; likewise for J and the last two. If H grows
linearly, (P) at the words of its growth bounds J; likewise with H
and J exchanged. So it is enough that H or J is bounded or grows
linearly.

Let A and B be numbers. Then `A(w)` and `B(w)` are products of
numbers `a_b` and `b_b` of modulus at most 1, `H(w)` is the sum
over the places i of `a(w_(<i)) h_(w_i) b(w_(>i))`, and H is
bounded or grows linearly, as follows. Call a digit neutral when
`|a_b| = |b_b| = 1`, and let `rho < 1` bound the other moduli. On a
word of neutral digits, `H(w)/b(w)` is a sum whose term at the
place i is `h_(w_i)/b_(w_i)` times the sign `a(w_(<i))/b(w_(<i))`:
a walk on a graph with two states. If a closed walk that can be
reached has a nonzero sum, repeating it makes H grow linearly.
Otherwise every sum is that of a walk without a closed part, and H
is bounded on the words of neutral digits, by `h_*` say. On any
word, H is the sum over the maximal stretches of neutral digits and
over the other digits, each taken with the product of the `a_b`
before it and of the `b_b` after it. For a digit at the place p
that is not neutral this product is at most `rho^(i + j)`, with i
the number of digits before p that lower `|a|` and j the number of
digits after p that lower `|b|`. At most `2 (k + 1)` such digits
have `i + j <= k`: one that lowers `|a|` is among the first `k + 1`
of those, and one that lowers `|b|` is among the last `k + 1` of
those. A stretch of neutral digits has at least the exponent of the
digit after it. So `|H(w)|` is at most
`(h_* + max |h_b|) (1 + 2/(1 - rho)^2)`.

This settles three factors of the sizes (1, 1, 1), (2, 1, 1) and
(1, 1, 2): in the first two J lies between two numbers, and in the
third H does.

*Part 4: readers with a triangular form.* Suppose that `M_0` and
`M_1` are upper triangular together in some complex coordinates.
Four factors of size 1 are of this kind, and the dimension plays no
part here.

A lemma: if complex upper triangular matrices `M_b` have
`||M(w)|| = o(|w|)`, uniformly over the words, then their products
are bounded. The diagonal entries have a modulus of at most 1. Take
an entry f above the diagonal, with the diagonal entries a of its
row and b of its column, and suppose that the entries nearer to the
diagonal are bounded. Then

    |f(vw) - a(v) f(w) - f(v) b(w)| <= K_1        for all words v and w.        (T)

On words of digits with `|a_b| = |b_b| = 1` put `phi = f/b` and
`tau = a/b`, so that `phi(vw) = phi(v) + tau(v) phi(w)` up to
`K_1`. The closure of the values of `tau` is a compact group of
numbers of modulus 1, so there is a finite set of words such that
every v has an h in it with `|tau(vh) - 1| <= 1/4`. If `phi` were
not bounded there, take z with `(3/4) |phi(z)|` above
`max |phi(h)| + 2 K_1 + 1`. Passing from v to `v h z` then adds
more than 1 to the component of `phi` along `phi(z)`, at a bounded
cost in length, and f grows linearly, against the hypothesis. So f
is bounded on those words. On words of digits with `|a_b| = 1`, cut
after each digit that lowers `|b|`: by (T), adding one such piece
to a word changes a value `f'` to one of modulus at most
`rho |f'| + O(1)`, so f is bounded there. Likewise, from the other
end, on words of digits with `|b_b| = 1`. Take k with
`2 rho^k < 1`. If a word has a cut with k digits that lower `|a|`
before it and k digits that lower `|b|` after it, (T) gives
`|f| <= 2 rho^k m + K_1`, with m a bound for the shorter words. If
it has none, cut it after its k-th digit that lowers `|a|`, when
there is one: the first piece has k such digits and the second has
fewer than k digits that lower `|b|`, so each is made of a bounded
number of single digits and of words of the two kinds above, and
(T) bounds f on it. By induction on the length f is bounded, and by
induction on the distance from the diagonal so is every entry.

The use of the lemma: let W be the set of the rows x with `x M(w)`
bounded over all words. The `M_b` keep it, and the products are
bounded on it. If `M(w_n)/|w_n|` tends to D along words of
unbounded length, then `||x D M(v)|| <= L ||x||` for every word v,
by (G), so `x D` lies in W. Hence the products are `o(|w|)` on the
rows modulo W. That quotient has a triangular form too, so by the
lemma its products are bounded. In coordinates adapted to W the
reader has two bounded blocks, and part 2 applies.

*Part 5: three factors of the sizes (1, 2, 1).* Now A and C are
numbers, and B is a pair of real matrices of size 2 with bounded
products and no common invariant line. Every product `B(w)` has a
spectral radius of at most 1.

Suppose first that every product has the spectral radius 1. Let S
be the closure of the set of the products `B(w)`: it is compact, it
is closed under products, and each of its elements has the spectral
radius 1. If every element of S is invertible, S is a compact
group: the inverses are bounded, powers of an element s come
arbitrarily near to each other, so powers of s tend to the identity
and to the inverse of s. If S has a singular element, the square E
of that element is a projection of rank one, `E = p q` with a
column p and a row q and `q p = 1`. For s in S the element `E s E`
has the spectral radius `|q s p|`, so `q s p` is 1 or -1. Take
`s_1, s_2` in S with the rows `q s_i` independent and `t_1, t_2` in
S with the columns `t_j p` independent; there are such, because no
line is invariant. The four signs `q s_i s t_j p` fix s, so S has
at most 16 elements.

In both cases H is bounded or grows linearly. On words of digits
with `|a_b| = 1`: in the case of a group, `eta(v) = H(v) B(v)^(-1)`
has `eta(vw) = eta(v) + a(v) eta(w) B(v)^(-1)`, and the maps that
send a row X to `a(v) X B(v)^(-1)` lie in a compact group; the
argument of the lemma of part 4, with these maps in the place of
`tau` and with `K_1 = 0`, shows that `eta` is bounded or grows
linearly, and then so does H. In the finite case, `H(w)/a(w)` is a
sum whose term at the place i is `h_(w_i)/a_(w_i)` times
`B(w_(>i))/a(w_(>i))`: a walk on a finite graph, read from the last
digit, and the argument for two numbers applies. If H is bounded on
those words, it is bounded on all words: cut after each digit that
lowers `|a|`; the m-th piece has a number of modulus at most
`rho^(m-1)` before it and a bounded product of B after it. Part 3
then finishes this case.

Suppose now that some product has a spectral radius below 1. This
half is the report's and was not derived here. A power of that
product gives a word D that does not overlap itself, with
`||B(D)||` as small as wanted. Cutting a word before each copy of D
gives pieces whose products in B contract, and by (P) the terms of
the corner `F(w)` that join two pieces at a distance j are at most
a multiple of `rho^j` times the lengths of the two. Keeping the
terms that join pieces at a distance of at most k, none of them
longer than a fixed length, gives for every `eps > 0` a reader
`G_eps` of the kind of part 2, with a window of a fixed width, such
that `|G(y) - G_eps(y)|` is at most `eps |w|` in the limit, along
every sequence of words in which each fixed pattern of digits has
in the limit the frequency that fair digits give it. The proof of
the statement of part 2 compares the reader at the two ends of
segments of orbits that it builds, whose words have about `5 m` and
`(4 + log2 3) m` digits with those frequencies, and it has the
margin `m/2`. With `eps = 1/1000` the approximation costs less than
`m/50` there, and that proof goes through for G.

**What it says.**

- **Three classes of readers of a fixed size are now excluded.**
  Readers whose values lie in a lattice, of every dimension, by
  L13542;
  [[theory/g2_divergence/L13554_top_reader_maximum_rank_obstruction/_index|a maximum of finitely many signed edge sums of one automaton that reads from the top, by L13554 (tier 0)]];
  and, by this report, readers with real values of dimension at
  most four.
- **A triangular form in every dimension.** Parts 1, 2 and 4 give
  the same conclusion for a real reader of any dimension whose
  matrices are upper triangular together in complex coordinates;
  its least reader has such a form too. The second reader found
  that part correct.

**What it does not give.**

- **Nothing in dimension five or more** without a triangular form.
  The report makes no claim there, and none that four is the last
  dimension.
- **Part 3 alone does not settle the sizes (1, 2, 1).** The second
  reader gives a reader of dimension four with (G) in which H and J
  are both unbounded and neither grows linearly. The digit 0 turns
  the middle plane by the angle whose cosine is `3/5`; the digit 1
  sends the column `(a, x, y, c)` to `(a + y, x, c, c)`. On the
  word `(1 0^61)^8192`, of 507,904 digits, the first entries of H
  and J are `81.39...` and `-81.38...`. Its middle factor has
  `||B(01011)|| = 3/5`, so the second half of part 5 is the one
  that applies.
- **The approximation of part 5 is for fair frequencies only.** On
  the word `1^65537` the corner of that example is 65,536, and the
  approximating reader returns 0.
- **Nothing for other readers**: entries that change with the
  length, as in the section before this one; the maximum in the
  place of the sum; or a function that no reader returns.
- **No floor.** The statement closes one kind of rank and says
  nothing of an orbit.

**Standing.** *Report.* From two working texts. One has the
statement of part 2 with its proof, parts 1 and 4 and the argument
for two numbers; the other has (P), part 5 and the statement. A
second reader, who had the two together, judged that the statement
stands, and found each step that it uses correct. With programs of
its own, in exact integers, it checked the segments of orbits of
the proof of part 2, among them 55,800 cases of the congruence
that fixes them and one pair of ends of 712,009 and 795,307 binary
digits; the identities of the readers on examples, among them a
set of 12 matrices of size 2, eight of them singular, that the four
signs of part 5 tell apart; and the controls named above. It did
not check the programs of the writers, and it read three further
corollaries of the first text without judging them. On this page,
parts 1, 3 and 4 and the first half of part 5 were derived; part 2
and the second half of part 5 were not. A program that is not in
the repository computed again: the reader of `v_2(y)` for
`y < 49152`, with (i) and (ii) for `u < 16384` and the largest
`G(u) - G(2u - 1)` there, which is 13; the six terms of the corner
on 200 random triples of integer matrices; the count `2 (k + 1)` on
2,000 random words; the set of 12 matrices; and, in floating
point, the two entries and the corner 65,536 of the second
reader's example.

## The cost of a multiple of 6^r is not superadditive

[[theory/g2_divergence/L13545_path_cost_negative_base_weight/_index|The card of L13545 (tier 0) has the objects]].
A **path** is a sequence of positive integers `x_0 = 1, ..., x_J`
with `2 x_i = 3 x_(i-1) + a_i` and `|a_i| <= 2`; its **cost** is
the number of nonzero `a_i`; and `d(m)` is the least cost of a path
that ends at m. The **weight** `w(m)` is the number of nonzero
digits of m in the base `-3/2` with the digits 0, 1, 2. Put

    p(r) = the least d(m) over the positive multiples m of 6^r,
    p_2(k) = the least d(m) over the positive multiples m of 2^k,
    w_6(r) = the least w(m) over the positive multiples m of 6^r.

The card reports a reduction: if `p(4r) >= 2 p(r)` for every
`r >= 1`, then a path of cost k has at most `k (k + 1)(2k + 1)/3`
edges, and the even steps of every orbit have the floor
`t^(1/3) <= 90 E_t(n)^2 + 3 + 2 log(n + 2)/log(3/2)`.
[[research/g2_divergence/growth_ceiling_l984/one_ratio_numerals|Another page reports that the numeral of a multiple of `6^R` cuts into two integers only when its cofactor is about `2^(2.7095... R)`, which closes one way of splitting such a multiple, and two reports on the empty columns of consecutive squares]].

**Statement.** None of the three is superadditive:

    p(10) = 14 < 16 = p(5) + p(5),
    p_2(21) = 15 < 19 = p_2(7) + p_2(14),
    w_6(4) = 11 < 14 = w_6(2) + w_6(2),        w_6(10) = 22 < 24 = w_6(5) + w_6(5).

**Argument.** *Costs.* An edge into a multiple of 3 has `a_i = 0`,
because 3 divides `2 x_i - 3 x_(i-1)`; so it comes from `2 x_i/3`.
Hence a path to `6^r u` ends with r edges of no cost from `4^r u`,
and `d(6^r u) = d(4^r u)`. So `p(r) = p_2(2r)`. The integers of
cost at most k are finitely many: an integer of cost k is reached
from one of cost `k - 1` by one edge with `a_i` not 0, and then by
edges `x -> 3x/2`, which stop at an odd x. Listing them cost by
cost, the largest power of 2 that divides an integer of cost at
most k has the exponent

    0, 1, 2, 3, 5, 6, 6, 9, 11, 12, 12, 13, 15, 16, 20, 21        for k = 0, ..., 15.

So `p_2(7) = 7`, `p_2(10) = 8`, `p_2(14) = 12`, `p_2(20) = 14` and
`p_2(21) = 15`. A path of cost 14 to `6^10` has 43 edges, with
`a_i = 1` at `i = 1, 3, 4, 8, 9, 11, 16, 31`, `a_i = -1` at
`i = 14, 23, 27, 33`, `a_i = 2` at `i = 15, 19`, and `a_i = 0`
elsewhere; it is at `2^20` after 33 edges.

*Weights.* If `G(v) = z`, in the notation of the card, then
`v = (b - 3z)/2` with a digit b of the parity of z. So the integers
of weight at most k are finitely many too, and they are listed in
the same way from `v = 1`: a digit that is not 0, and then steps
`z -> -3z/2`, which stop at an odd z. The least weights of the
positive multiples of `6^r` are

    5, 7, 11, 11, 12, 16, 19, 21, 22, 22        for r = 1, ..., 10,

taken at the multiples `6`, `2 * 6^2`, `6^3`, `6^4`, `6^5`, `6^6`,
`2 * 6^7`, `6^8`, `4 * 6^9` and `6^10`, among others.

**What it says.**

- **A sum of costs over two stretches is not a cost.** The path to
  `6^10` above passes `2^15 3^5` five edges before its end, and its
  last ten edges cost nothing. The cost `p(5)` is for paths from 1,
  and the last stretch of a path does not start at 1.
- **The inequality of the card is not touched.** Superadditivity
  would give `p(4r) >= 4 p(r)`. Its failure leaves `p(4r) >= 2 p(r)`
  where it was: at `r = 5` that asks for `p(20) >= 16`, and `6^10`
  is no multiple of `6^20`. The second reader verified it for
  `r <= 10`.
- **The values on the card.** The second reader computed
  `p(1), ..., p(14) = 2, 4, 5, 7, 8, 9, 12, 13, 14, 14, 18, 20, 20, 21`,
  as the card reports them, with every multiple that takes the
  least cost, and `p(15), ..., p(18) = 24, 25, 26, 27`. For this
  page the list above gives `p(1), ..., p(10)`.

**Standing.** *Report.* The three failures are stated in working
texts as computed. A second reader judged that the statement
stands. It proved the two finiteness facts above and computed the
values by programs of its own: the integers of each cost up to 15,
a second search for the costs up to 21, and the weights by a search
through weight 22 and by pruned searches beyond. It reports one
more failure that was not computed again here:
`w_6(13) + w_6(14) = 30 + 31` against `w(6^27) = 55`. For this page
the integers of each cost up to 15 and of each weight up to 22 were
listed by another program, which gives every number of the
statement and of the two lists; that program is not in the
repository. Nothing here bears on the hypothesis (T) of L13516 or
on the inequality `p(4r) >= 2 p(r)`, which the corpus does not
prove.

## What this page does not give

- **No floor and no bound on an orbit.**
- **No rank.** The first report limits the readers that fit one
  function. It does not show that the function is a rank. The
  second excludes the real readers of dimension at most four as
  ranks, and those of every dimension that have a triangular form;
  it leaves every other reader.
- **Nothing for or against the inequality `p(4r) >= 2 p(r)`.**
- **No review.** The statements were judged by a second reader and
  worked out again by the author of this page, the second in part.
  No record of a review is filed.
