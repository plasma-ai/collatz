---
name: research/models_computation/guarded_mod8_termination/pade_degenerate_windows
desc: "A degenerate Padé window of the two-block model need not repeat a factor of half its level: an exact level-21 counterexample, a balanced-code family, the levels where the lemma holds, and the open repair."
tags: []
sources: []
created: 2026-11-29T08:02:46Z
updated: 2026-11-29T09:39:36Z
---

# research/models_computation/guarded_mod8_termination/pade_degenerate_windows

[[research/models_computation/guarded_mod8_termination/_index|..]]

[[research/models_computation/guarded_mod8_termination/pade_degenerate_windows/evidence/_index|evidence/]]: Exact checks of the level-21 degenerate window and its controls, the balanced-code family, the census of degenerate windows, the transfer identity, periodic words, the recurrences that leave the model, and the data for the conditional exclusion.

***

A proposed reduction of
[[theory/models_computation/guarded_mod8/L1206_two_block_positive_integrality/_index|L1206, the open claim that no positive integer eventually follows the two expanding blocks]]
needed a lemma about Padé-degenerate windows of the block word: such a window
must contain a repeated factor of at least half its level. The lemma is false.
An exact window of 62 letters is degenerate at level 21 and has no repeated
factor longer than 10. Balanced block codes give a family of such windows, in
which the longest repeat falls to 34 at level 508. The lemma does hold at every
level r <= 13, by an exhaustive search. This page records the refutation, the
narrower results that survive, the statement that would have to replace the
lemma, and what stays open.

L1206 is open, with no tier. This page proves nothing about L1206 beyond what
it states: statements about binary words and the number 8/9, and one
conditional exclusion (Proposition S) whose input is not proved here.

## The blocks and the windows

Write `e = 0` for the block `(110)^5 10` and `e = 1` for `(110)^6 10`. Let
`x_0` be a positive integer whose shortcut parity word is the concatenation of
blocks `e_0 e_1 e_2 ...`, let `x_j` be the value at the start of block `j`, and
put `z_j = x_j + 5`.
[[research/models_computation/guarded_mod8_termination/integer_subcase|The affine block reduction]]
(in its coordinate `y = 2z`) gives

    z_(j+1) = rho_(e_j) z_j + 3/2,   rho_0 = 3^11/2^17,   rho_1 = 3^13/2^20.

Put `t = 8/9` and `X0 = 2^17/3^11`, so `1/rho_e = X0 t^e`. Let
`S_n = e_0 + ... + e_(n-1)` and `c_j = t^(S_(j+1))`, and let
`G_e(X) = sum_(j>=0) c_j X^j`. Each step inverts to
`z_j = X0 t^(e_j) (z_(j+1) - 3/2)`, and induction on `n` gives, for every
`n >= 0` (proved),

    z_0 + (3/2) X0 sum_(j<n) c_j X0^j = X0^n t^(S_n) z_n.          (1)

**Windows.** A window at level `r` is a binary word `w = w_1 ... w_(3r-1)`.
Its terms are `g_1 = 1` and `g_(i+1) = g_i t^(w_i)`, so `g_m` is `t` to the
number of ones among `w_1 ... w_(m-1)`. In the block word the window is
`w_i = e_(i+1)`, and then `c_m = t^(e_0 + e_1) g_m` for `1 <= m <= 3r`.

**Degeneracy.** A polynomial `Q` of degree at most `d` *solves the window from
`d`* when

    sum_(k=0)^(d) Q_k g_(j-k) = 0        for d < j <= 3r.

For `d <= 2r` these are the conditions that `(Q, P)` is a Padé pair of degree
at most `d` and order `3r + 1` for `G_e` (that is, `Q G_e - P` is divisible by
`X^(3r+1)`), with `P` the part of `Q G_e` of degree at most `d`: the
coefficients of `Q G_e` in degrees `d + 1` to `3r` involve only
`c_1, ..., c_3r`. The *least pair degree* `delta(w)` is the least `d` for
which a nonzero `Q` solves the window from `d`. The window is *degenerate at
level `r`* when
`delta(w) <= r`, that is, when the `2r` by `r + 1` matrix `(g_(j-k))`,
`r < j <= 3r`, `0 <= k <= r`, has rank at most `r`.

A *repeated factor* of length `m` is a word of length `m` that occurs in `w`
at two different positions; the occurrences may overlap. The *Morse coding*
of a binary word replaces each 0 by 01 and each 1 by 10.

## The lemma and the reduction it served

**Lemma D (false).** If a window of `3r - 1` letters is degenerate at level
`r`, it has a repeated factor of length at least `r/2`.

The reduction fixes `B` with `z_0 < 2^B` and a level `r` in proportion to
`B`. The integer pairs of degree at most `2r` and order `n = 3r + 1` form a
lattice of rank `r + 1` when the `r` equations are independent. Multiplying
(1) by `Q(X0)` and writing `Q sum_(j<n) c_j X^j = P + R`, with `R` supported in
degrees at least `n`, gives (proved)

    z_0 Q(X0) + (3/2) X0 P(X0)
        = X0^n [ t^(S_n) z_n Q(X0) - (3/2) X0^(1-n) R(X0) ].         (2)

The right side carries a large power of 2. The reduction turns this into a
budget inequality, an input that this page does not prove:

    (BI)  if log2 |Q|_1 + log2 z_0 < beta(e, r),
          then z_0 Q(X0) + (3/2) X0 P(X0) = 0, where
          beta(e, r) = (51 - 22 log2 3) r + 3 S_(r+2) -
                       2 (log2 3) S_(2r+1) - 1 - log2(2r + 2).

It then splits on the window:

- (A) The window has a repeated factor of length at least `r/2`. The two
  occurrences give a collision of the expanding block maps at the chosen
  level, by an inequality of the kind that
  [[research/models_computation/source_sensitive_nonvanishing/window_selection|the window-selection page records as its repetition lemma for another source model]].
  Not proved on this page.
- Degenerate windows. Lemma D was to send them to case (A).
- (C) The window is nondegenerate. A bound `log2 lambda_(r+1) <= kappa r` on
  the last successive minimum of the pair lattice, with `kappa r + B` below
  the budget, gives `r + 1` independent pairs that vanish at the seed, from
  which the reduction derives a contradiction. Not proved; this page does not
  touch it.

This shape is recorded only to show where Lemma D sat. The assembly of the
reduction and its constants are not checked here.

## The counterexample

**Theorem 1 (proved on this page; its finite checks are computed exactly).**
The window

    W21 = 01011010101010011010100110011010010110011001010110010101010110

has `62 = 3*21 - 1` letters and is degenerate at level 21. The polynomial

    Q21(X) = (9 + 8X^2) (9^3 - 8^3 X^6) (9^5 - 8^5 X^10)

solves it from 20: `sum_k Q21_k g_(j-k) = 0` for `21 <= j <= 63`. The longest
repeated factor of `W21` has length 10, which is less than `21/2`. So Lemma D
is false.

*Proof.* `W21` is the Morse coding of the 31-letter word

    e = e_0 e_1 ... e_30 = 0011111011101011001010001000001.

Let `B21(Y) = (1 + Y)(1 - Y^3)(1 - Y^5)`, that is,
`1 + Y - Y^3 - Y^4 - Y^5 - Y^6 + Y^8 + Y^9`. The 21 sums
`sum_k B21_k e_(i-k)`, `10 <= i <= 30`, are all zero, `B21(1) = 0`, and
`Q21(X) = 9^9 B21(tX^2)`. Lemma M below, with `q = 9`, `m = 31` and
`i_0 = 10`, gives the equations for `21 <= j <= 63`. The length of the longest
repeated factor is a finite check. The evidence checks the 21 sums, all 43
equations directly in integers, and the repeated factors.

Also computed exactly: no nonzero polynomial solves `W21` from 19, and the
solutions from 20 form a one-dimensional space spanned by `Q21`, so
`delta(W21) = 20`. The level-21 matrix has rank 20 of 22. The sum at `i = 9`
is not zero, which is why `delta(W21)` is 20 although `Q21` has degree 18:
the pair degree is 20, and the polynomial's own degree is 18. By S1 below,
the letters `w_1 w_2 w_3` lie outside the stretch on which `Q21` acts, so
they are free. The evidence confirms that changing any one of them keeps
`Q21` a solution, and that changing any other letter destroys it. A seeded
random window of 62 letters has rank 22.

## Balanced codes make the model additive

**Lemma M (proved).** Let `t` be any number, let `e_0, ..., e_(m-1)` be in
`{0, 1}`, and let `w` be the Morse coding of `e`, with terms
`g_1, ..., g_(2m+1)`. Then

    g_(2i+1) = t^i,        g_(2i+2) = t^i (1 + (t - 1) e_i).

Let `B(Y) = sum_(k<=q) B_k Y^k` have `B(1) = 0`, and suppose that
`sum_k B_k e_(i-k) = 0` for `i_0 <= i <= m - 1`, where `i_0 >= q`. Then
`Q(X) = B(tX^2)` satisfies `sum_k Q_k g_(j-k) = 0` for every `j` with
`2q < j <= 2m + 1` that is odd or at least `2 i_0 + 2`.

*Proof.* Each coded pair contains exactly one 1, which gives the two formulas.
Write `g = h + f` with `h_(2i+1) = h_(2i+2) = t^i`, `f_(2i+1) = 0` and
`f_(2i+2) = (t - 1) t^i e_i`. The series `sum h_n X^n` is
`(X + X^2)/(1 - tX^2)`, and `1 - tX^2` divides `Q` because `B(1) = 0`. So `Q`
times this series is a polynomial of degree at most `2q`, and the sums for `h`
vanish for `j > 2q`. The sums for `f` vanish at odd `j`, since `f` is zero at
odd indices. At `j = 2i + 2` the sum is `(t - 1) t^i sum_k B_k e_(i-k)`, which
is zero for `i_0 <= i <= m - 1`.

For an infinite `e` this says
`G(X) = (X + X^2)/(1 - tX^2) + (t - 1) X^2 E(tX^2)`, with
`G(X) = sum_(m>=1) g_m X^m` and `E(Y) = sum e_i Y^i`: `G` is affine in `e`. The
same computation applies to any balanced block code, in which 0 and 1 are
coded by blocks of the same length `l` and the same number `kappa` of ones.
The terms at block boundaries are `t^(kappa i)`, and inside block `i` they
depend only on `e_i`, so `G = H(X)/(1 - t^kappa X^l) + D(X) E(t^kappa X^l)`
for polynomials `H` and `D` (proved). The evidence checks this affine
dependence for the codes `(01, 10)` and `(0011, 0101)`, and checks that the
unbalanced code `(01, 11)` is not affine.

In L1206's terms the letters of a window are block choices, so a Morse-coded
window lies in the sub-language `{B_0 B_1, B_1 B_0}^N`, with
`B_0 = (110)^5 10` and `B_1 = (110)^6 10`. Both composite blocks act by
`z -> rho_0 rho_1 z + const`. They have the same multiplier and the different
constants `(3/2)(1 + rho_1)` and `(3/2)(1 + rho_0)`. On this sub-language the
low-order recurrences of 0/1 sequences pass unchanged into the 8/9 model.

**Proposition F (proved).** Let `n_1, n_2 >= 1` be coprime, let `a` and `b`
be binary words of lengths `n_1` and `n_2`, and let `e` interleave their
periodic repetitions: `e_(2i) = a_(i mod n_1)` and
`e_(2i+1) = b_(i mod n_2)`. Put `q = 2 n_1 + 2 n_2 - 2` and
`r = 2q = 4(n_1 + n_2) - 4`. The first `3r - 1` letters of the Morse coding of
`e` form a window that is degenerate at level `r`. It is solved from `r` by
`9^q B(tX^2)`, where

    B(Y) = (1 - Y^(2 n_1)) (1 - Y^(2 n_2)) / (1 - Y^2).

*Proof.* The generating function of `e` is
`N_1(Y^2)/(1 - Y^(2 n_1)) + Y N_2(Y^2)/(1 - Y^(2 n_2))`, with
`deg N_1 < n_1` and `deg N_2 < n_2`. As `gcd(n_1, n_2) = 1`, the two
denominators have greatest common divisor `1 - Y^2`. So their least common
multiple is `B`, of degree `q`, and `B E` is a polynomial of degree at most
`q - 1`. Hence `sum_k B_k e_(i-k) = 0` for every `i >= q`. Also `B(1) = 0`,
since `1 - Y^(2 n_2)` vanishes at 1 and `(1 - Y^(2 n_1))/(1 - Y^2)` is a
polynomial. Lemma M with `i_0 = q` and `m = 3q` gives the sums for
`2q < j <= 6q`, and the window's terms are `g_1, ..., g_(6q)`.

The coded word repeats after `4 n_1 n_2` letters, while its recurrence has
order at most `4(n_1 + n_2) - 4`. An infinite word of the model whose terms
satisfy one linear recurrence is still eventually periodic (S2 below), but its
period can be far larger than the order of the recurrence.

**Explicit windows (computed exactly).** The windows at levels 29, 44 and 508
are the first `3r - 1` letters of the Morse coding of the interleaving of `a`
and `b`. At levels 44 and 508 the least pair degree is certified by full rank
modulo the prime `2^61 - 1` one degree lower, which bounds the rational rank
from below.

| Level | Window | Least pair degree | Longest repeated factor | Lemma D needs |
| ---: | --- | ---: | ---: | ---: |
| 21 | `W21` | 20 | 10 | 11 |
| 29 | `a = 1100`, `b = 01111` | 28 | 14 | 15 |
| 44 | `a = 10011`, `b = 0000101` | 44 | 14 | 22 |
| 508 | the words `a` and `b` below | 508 | 34 | 254 |

The words at level 508 are

    a = 0011101001001000000011101011100001001100100011010110001100001
    b = 0010010100100010010011110111010000100001010010101100011101100001011

For `a = 1100` and `b = 01111` the general formula gives level 32. Here the
reduced denominators of the two interleaved parts are `(1 - Y^2)(1 + Y^4)` and
`1 - Y^10`. Their least common multiple `(1 + Y^4)(1 - Y^10)` has degree 14,
and it times `E` is a polynomial of degree 13, so the same proof gives
degeneracy at level 29. The solution `(9^4 + 8^4 X^8)(9^10 - 8^10 X^20)` is
the least pair. The infinite coded words of periods `(5, 7)` and `(61, 67)`
have least periods 140 and 16348 (computed); the period `4 n_1 n_2` is the
least one for these patterns, not for every pair of patterns. At level 508
the longest repeat is 34, against the 254 that Lemma D needs.

The periods 61 and 67 are those of the interleaved fixture on
[[research/models_computation/source_sensitive_nonvanishing/window_selection|the window-selection page, where a direct binary interleaving makes every Hankel level from 256 to 2047 degenerate]].
In the 8/9 model a direct interleaving does not carry the degeneracy over; the
Morse coding does. The `(5, 7)` patterns above, interleaved without the code,
give a window of full rank 45 at level 44 (computed).

**Every ratio.** Lemma M and Proposition F use nothing about `t`. For a ratio
`t = num/den`, the polynomial `den^q B(tX^2)` solves the same windows, and their
repeated factors do not depend on `t`. So the analogue of Lemma D fails for
the model with any ratio `t` in place of 8/9 (proved). The evidence checks
`W21` with `t = 3/4`.

**Not proved.** It is not known whether any threshold `c r` with `c > 0` can
replace `r/2`. Interleaving `k` periodic sequences of pairwise coprime periods
near `n` gives windows of order about `2 k^2 n`. A repeat long enough to show
every component through more than a full period forces, by the Fine-Wilf
theorem, a shift divisible by every period. So when the components are
unrelated the repeats should stay near `2 k n`, and their ratio to the level
near `1/k`. This is a heuristic; the table is the only evidence.

## What survives

**S1. Reformulation (proved).** Write a nonzero `Q` of degree at most `r` as
`X^a c` with `c(0) != 0` and `p = deg c`, so `a + p <= r`. The level-`r` sums
for `Q` are exactly `sum_k c_k g_(j-k) = 0` for `r + 1 - a <= j <= 3r - a`.
Thus a window is degenerate at level `r` exactly when, for some `a` with
`0 <= a <= r - 1`, its first `3r - a` terms have linear complexity at most
`r - a`. Linear complexity is the least `L` such that some `C` with `C(0) = 1`
and `deg C <= L` satisfies the recurrence from index `L + 1` on. The case
`a = r` is impossible, since `c` would be a nonzero constant and no `g_j` is
zero. The recurrence acts on the stretch `g_(r+1-a-p), ..., g_(3r-a)` of
`2r + p` terms. The `r - p` letters outside the stretch are free: changing
one of them rescales every term of the stretch, or touches none. Computed: at
`r = 3, 4, 5` the rank form and the complexity form (exact Berlekamp-Massey)
agree on all 256, 2048 and 16384 windows.

**S2. Determinism (proved).** On the stretch, each letter is a function of
the `p - 1` letters before it, and of the `p - 1` letters after it. Indeed
`g_j/g_(j-1) = -(1/c_0) sum_(k>=1) c_k g_(j-k)/g_(j-1)`. The ratios on the
right are fixed by `w_(j-p), ..., w_(j-2)`, and `w_(j-1)` is read off
`g_j/g_(j-1)`, which is 1 or `t`. Backwards, use `c_p != 0`. So a factor of
length `p - 1` that occurs twice in the stretch, at distance `b`, makes the
letters of the stretch periodic with period `b`.

Two consequences follow. First, Lemma D holds for a degenerate window as soon
as one of its recurrences has `2^(p-1) <= 3r/2`. The stretch has `2r + p - 1`
letters, and among its first `2^(p-1) + 1` factors of length `p - 1` two
coincide. So the stretch has a period `b <= 3r/2`, and its first
`2r + p - 1 - b >= r/2` letters recur `b` places later. Pigeonhole gives no
more than this, which covers `p` up to about `log2 r`. Second, an infinite
word of the model whose terms satisfy one linear recurrence from some index on
is eventually periodic. From that index its letters are produced by a fixed
rule on the preceding `p - 1` letters, which has finitely many states.

**S3. Transfer identity (proved).** Let `c` in `Z[X]` be primitive with
`c_0 c_p != 0`, and suppose `sum_k c_k g_(j-k) = 0` for `s + p <= j <= N`.
Call `n` a *one* when `g_n = t g_(n-1)`. Number the ones `n_1 < n_2 < ...` and
put `l_v = n_(v+1) - n_v`. For every one with `s + p + 1 <= n_v` and
`n_v + p <= N` there are `A_(v-1)` and `A_v` in `Z[X]` with

    c(X) = 9 A_(v-1)(X) - 8 X^(l_v) A_v(X),                        (3)

`deg A_v = p - l_v`, `A_(v-1)(0) = c_0/9`, and leading coefficient of `A_v`
equal to `-c_p/8`. Hence `9 | c_0`, `8 | c_p`, and `l_v <= p`. Where (3) holds
at consecutive ones, `A_v = (9 A_(v-1) - c)/(8 X^(l_v))`, and `l_v` is the
order of vanishing of `9 A_(v-1) - c` at 0, because `A_v(0) = c_0/9` is not
zero. So the gaps between ones are the itinerary of the map
`A -> (9A - c)/(8 X^ord)` on integer polynomials. Reducing (3) modulo 8 gives
`A_(v-1) = 9^(-1) c mod 8` at every such one. By induction, `A_v mod 8^h` is
fixed by `c` and the next `h - 1` gaps, and `A_v mod 9^h` by `c` and the last
`h` gaps.

*Proof.* Let `f_n = g_n - g_(n-1)`. It satisfies the recurrence for
`s + p + 1 <= j <= N`, vanishes off the ones, and
`f_(n_v) = (t - 1) g_1 t^(v-1)`. So for each such `j` the integer polynomial
`R_j(T) = sum_v c_(j - n_v) T^v` (with `c_i = 0` outside `0 <= i <= p`)
vanishes at `T = 8/9`. By Gauss's lemma, `R_j = (9T - 8) D_j` with
`D_j = sum_v d_(j,v) T^v` in `Z[T]`. Comparing lowest and highest terms shows
that `d_(j,v) = 0` unless `n_(v+1) <= j <= n_v + p`. Put
`A_v(X) = sum_j d_(j,v) X^(j - n_(v+1))`. The coefficient of `T^v` in
`R_j = (9T - 8) D_j` is `c_(j - n_v) = 9 d_(j,v-1) - 8 d_(j,v)`. Multiplying by
`X^(j - n_v)` and summing over `n_v <= j <= n_v + p` gives (3). Its constant
term gives `A_(v-1)(0) = c_0/9`, as `l_v >= 1`. The support of `d` gives
`deg A_v <= p - l_v` and `deg A_(v-1) < p`, so the `X^p` coefficient of (3)
gives the leading coefficient `-c_p/8` of `A_v`, in degree `p - l_v`.

Computed: (3), with integral `A_v` and the stated degree and end coefficients,
holds at every eligible one of the periodic words `0010110`, `00101101`,
`001010110101` and `00101010101101010101` (12 periods each), and of `W21` (the
stretch `g_3, ..., g_63`, with `c = Q21`). At every tested one
`A_v(1) = c(1)`. The identity alone gives only
`A_v(1) - c(1) = (9/8)(A_(v-1)(1) - c(1))`, so that equality is not proved in
general.

**S4. Periodic words (proved).** Let an infinite word of the model have
period `b` with `k` ones per period. Let `c` be its minimal recurrence (the
primitive reduced denominator of `G`), `p = deg c` and `d = gcd(k, b)`. Then
`c` divides `9^k - 8^k X^b`, every root of `c` has modulus `(9/8)^(k/b)`,
`c_0 = +-9^(pk/b)`, `|c|_1 <= 9^(pk/b) 2^p`, and `b/d <= p <= b`. So
`log2 |c|_1 <= (1 + (k/b) log2 9) p <= (1 + log2 9) p`, about `4.17 p`.

*Proof.* `g_(m+b) = t^k g_m` for all `m`, so `9^k - 8^k X^b` annihilates `g`
and the minimal recurrence divides it. Both are primitive, so by Gauss's lemma
the cofactor is integral, and `c_0 | 9^k` and `c_p | 8^k`. The roots of
`9^k - 8^k X^b` all have modulus `(9/8)^(k/b)`, so
`|c_0/c_p| = (9/8)^(pk/b)`. Writing `c_0 = +-3^alpha` and `c_p = +-2^beta`,
unique factorization gives `alpha = 2pk/b` and `beta = 3pk/b`. Expanding
`c = c_0 prod (1 - X/rho)` over its roots, which have modulus at least 1,
gives the bound on `|c|_1`. For the lower bound on `p`, write `b = d b'` and
`k = d k'`. The positive root `(9/8)^(k'/b')` of `9^k - 8^k X^b` is a pole of
`G`, because `G` is a polynomial with positive coefficients divided by
`9^k - 8^k X^b`. So it is a root of `c`. Its minimal polynomial is
`X^(b') - (9/8)^(k')`, which is irreducible by Capelli's theorem:
`(9/8)^(k') = 3^(2k')/2^(3k')` is positive and is not an `l`-th power for any
prime `l` dividing `b'`, since such an `l` would divide `k'`. Computed: the
bounds hold on all 8032 primitive period words of length at most 12, 116 of
which have `p < b`. For example `00101101` has `p = 6` and `b = 8`.

**S5. Lemma D at levels r <= 13 (computed; a proof at these levels).** For
`2 <= r <= 8` the lemma holds trivially: counting forces a repeated factor of
length `ceil(r/2)` in every window. At `r = 1` the degenerate windows are
`00` and `11`, which have one. For `9 <= r <= 13` repeat-free windows exist
(computed), so the search below has content. By S1 a degenerate window has a
degenerate base: a prefix of `3r - a - 1` letters whose `3r - a` terms have
linear complexity at most `r - a`. The integer matrix of S1 has rank at most
`r`, so its rank modulo any prime is at most `r` too, and S1 holds over every
field. Consider a depth-first walk over words that carries the
Berlekamp-Massey state modulo the prime 1073741789 and prunes when the
complexity exceeds the level. Complexity never decreases along prefixes, so
the walk visits every degenerate base. It may also visit some bases that are
not degenerate over the rationals.

- Every level `r <= 12`: each visited (base, shift) pair has a repeated factor
  of length `ceil(r/2)`, so every degenerate window has one. The visited
  pairs number 2, 8, 26, 74, 200, 514, 1268, 3020, 7076, 16258, 36668 and
  81740 for `r = 1, ..., 12`. At `r = 3, 4, 5` these equal the exact counts.
- Level 13: the walk restricted to words without a repeated factor of length
  7 finds no degenerate base.

So Lemma D holds for every `r <= 13`.

**S6. The least counterexample level (computed).** It lies between 14 and 21.
Call a window Morse-coded when it is a factor of a Morse coding; its coded
pairs start either at the first letter or at the second. The repeat-free walk
restricted to Morse-coded windows, with both alignments, finds no degenerate
base for `14 <= r <= 20`. So 21 is the least level among Morse-coded windows.
At level 21 the walk with pairs starting at the first letter finds twelve
degenerate (base, shift) pairs without a repeated factor of length 11. Each is
confirmed degenerate exactly, and `W21` is one of them, with shift 0. The
general search for `14 <= r <= 20` has not been done.

## Recurrences that leave the model

A stronger statement would be that every degenerate window is a factor of an
infinite word of the model that obeys the same recurrence. It is false
(computed exactly). The recurrence of `W21` is unique, since its solutions
from 20 form a one-dimensional space. It predicts `g_64 = (10/9) g_63`, outside
`{1, 8/9} g_63`; in Lemma M's form this is the coded letter `e_31 = -1`. For
the second example, let `e_j` count how many of `j = 1 (mod 5)` and
`j = 2 (mod 7)` hold, for `17 <= j <= 50`. The two classes meet at 16 and at
51, so each of these letters is 0 or 1. The last 65 letters of the 68-letter
Morse coding form a window that is degenerate at level 22, with least pair
degree 22 and a one-dimensional solution space. Its recurrence predicts the
ratio `7/9 = 1 + 2(t - 1)`, the value of the forbidden letter `e_51 = 2`.
Degenerate windows therefore need not extend, and no classification of them
is known.

The coded word of `W21` has a further regularity, computed and not used:
`e_(30-i) = 1` exactly when `i` lies in the numerical semigroup generated by
6, 10 and 15, for `0 <= i <= 29`.

## What would replace Lemma D

The repeat in Lemma D was needed only to exclude integers on degenerate
windows by collision. The following exclusion needs no repeat.

**Proposition S (proved; its starting identity follows from (BI), which is
not proved here).** Let `x_0` be a positive integer following the blocks
`e_0 e_1 ...`, let `n = 3r + 1`, and let `(Q, P)` be a pair of degree at most
`2r` and order `n` for `G_e` with `Q(X0) != 0`. Suppose that

    z_0 Q(X0) + (3/2) X0 P(X0) = 0.                                (4)

Then `z_0 = z* := -(3/2) X0 P(X0)/Q(X0)`, and `z* < 0`, which is a
contradiction, under either hypothesis:

- (a) `|Q(X0)| > (9/(8(1 - X0))) X0^n |Q|_1`. The constant `9/(8(1 - X0))` is
  between 4.32 and 4.33.
- (b) `P/Q` has nonnegative bounded Taylor coefficients. For instance, `P/Q`
  is the series of a word of the model.

*Proof.* Write `G_<n = sum_(j<n) c_j X^j` and `Q G_<n = P + R`. Then
`P(X0)/Q(X0) = G_<n(X0) - R(X0)/Q(X0)`, and `G_<n(X0) >= c_0 >= 8/9`. Each
coefficient of `R` is a sum of terms `Q_k c_i` with `0 < c_i <= 1`, so
`|R(X0)| <= |Q|_1 X0^n/(1 - X0)`. Under (a), `|R(X0)/Q(X0)| < 8/9`. Under (b),
write `Q = X^a Q'` with `Q'(0) != 0`. Then `P = X^a P'`, and `P'/Q'` agrees
with `G_e` in its first coefficient `c_0 > 0`. The series converges at
`X0 < 1` to `P(X0)/Q(X0)`, which is therefore at least `c_0`. In both cases
`P(X0)/Q(X0) > 0`, so `z* < 0`.

In a degenerate window every pair of degree at most `2r` gives the same
shadow. If `(Q_a, P_a)` is a least pair, of degree `delta <= r`, and `(Q, P)`
is any pair of degree at most `2r`, then `Q P_a - Q_a P` equals
`Q_a(Q G_e - P) - Q(Q_a G_e - P_a)`. It is divisible by `X^n` and has degree
at most `3r < n`, so it is zero, and `P/Q = P_a/Q_a`. So every pair with
`Q(X0) != 0` has the same shadow, and (4) is a single condition on the window
(proved). In the nondegenerate case, by contrast, the reduction needs `r + 1`
independent vanishing pairs.

**Corrected degenerate lemma D2 (open).** For every window that is degenerate
at level `r` and has no repeated factor of length at least `r/2`, a least pair
`(Q_a, P_a)` satisfies (a), or `Q_a(X0) != 0` and (b), and
`log2 |Q_a|_1 <= beta(e, r) - B`.

What is established for D2:

- If the recurrence of a least pair, continued past the end of its stretch,
  stays in the model, then (b) holds (proved). Write `Q_a = X^a c` and
  `P_a = X^a P'`. The coefficients of `P'/c` are the `c_i` up to index
  `n - a - 1`, and then the continued terms, all in `(0, 1]`. If the
  continuation is a periodic word whose minimal recurrence is `c`, then S4
  gives `Q_a(X0) != 0` (the roots of `c` have modulus at least 1) and
  `log2 |Q_a|_1 <= (1 + log2 9) r` (proved). The level-29 window is a prefix of
  such a word (computed).
- The two counterexample windows satisfy (a) with a wide margin (computed
  exactly). Hypothesis (a) involves only `Q_a`, so it does not depend on `e_0`
  and `e_1`. The budget and the shadow below take the two blocks before the
  window to be 0. For `W21`,
  `|Q21|_1 = 17 * 1241 * 91817` and `log2 |Q21|_1` is about 30.9, against a
  budget of about 298.7. The ratio `|Q21(X0)|/|Q21|_1` is about 0.256, and the
  shadow is about -3.862. For the level-29 window, `log2 |Q_a|_1` is about
  45.5, against a budget of about 414.1. The ratio is about 0.497, and the
  shadow is about -3.799. For both windows the shadow is negative for all
  four choices of the two preceding blocks.
- In general D2 is open. Hypothesis (a) fails only if `Q_a(X0)` is
  exponentially small against `|Q_a|_1`. When `Q_a(X0) != 0`, the number
  `3^(11 deg Q_a) Q_a(X0)` is a nonzero integer, so
  `|Q_a(X0)| >= 3^(-11 deg Q_a)`. For `deg Q_a = r` this is `3^(-11r)`, which
  is smaller than `X0^(3r)` because `3^22 < 2^51`. The threshold of (a) is at
  least `X0^(3r)`, because `9 X0/(8(1 - X0)) >= 1`, so this bound cannot give
  (a). No description of the degenerate windows is known that would give the
  height bound or (a) for windows that do not extend periodically.

The window-selection page already pays the deficient case in its binary
model, in the paragraph after its fixture. Proposition S is the analogue here;
what is new is that the case arises in the 8/9 model at all.

## What stays open

The reduction would now derive L1206 from three statements about a window at
a level `r` in proportion to `B`: (A); D2 in place of Lemma D; and (C). D2 is
open, (A) is not proved here, and (C) is open and untouched by this page. (C)
asks for a uniform linear-rate bound on the last successive minimum of the
integer kernel of an `8^a 9^b` Toeplitz matrix built from an arbitrary
nondegenerate window without a long repeat.
[[theory/models_computation/burst_compression/L9954_cofinal_two_prime_last_minimum/_index|L9954 (open) asks for a cofinal bound of this kind]]
for a different two-prime matrix. [[theory/models_computation/burst_compression/L9953_logconcave_toeplitz_last_minimum/_index|L9953 (proved, tier 0) shows that positivity, Toeplitz structure and log-concavity alone cannot bound such a last minimum by the largest entry]].
Even with D2 proved, L1206 would stay conditional on (C).

The budget inequality (BI) is stated above as an input. A short proof
from identity (2) may be available, since its right side carries a known
power of 2 and its cleared left side is an integer of bounded size; it
is not attempted here.

An exclusion by a Padé approximant at the same point `8/9` exists for
another pair of blocks.
[[../library/sharpe_2026_collatz_critical_line/_index|An unrefereed paper dated August 28, 2026]]
proves that no positive integer has as its parity itinerary, or as a
tail of it, the fixed point of the substitution `1 -> 110`, `0 -> 011`.
It uses one Padé pair of that word's series and a functional equation of
Mahler type. It treats one automatic word of the blocks `110` and `011`.
It does not treat the two blocks of L1206 or an arbitrary aperiodic
code, and it has no lemma about degenerate windows.

## What would reopen this

Lemma D is refuted, so this line can reopen only in a corrected form. Two
kinds of result would justify more work on the degenerate branch. The first
is a classification of the degenerate windows without a long repeat,
together with a proof of D2 for the classified family. The classification
needs the general search for `14 <= r <= 20` and a test of whether each window
found is a balanced-code image of a low-rank 0/1 window. For Morse-coded
windows, D2 asks that the annihilator `B` of a 0/1 window of length `3q` and
rank `q` have `|B|_1` at most exponential in `q` and `B(tX^2)` no root near
`X0`. The second is an exclusion of degenerate windows that needs neither a
repeat nor (a) or (b). Either one reopens only the degenerate branch: (A)
would still need its proof and (C) would still be open. The corrected split
fails outright if some degenerate window without a long repeat violates both
(a) and (b), or has a least pair above the budget.

## Evidence

[[research/models_computation/guarded_mod8_termination/pade_degenerate_windows/evidence/_index|The exact evidence]]
reruns every witness and number on this page. Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/guarded_mod8_termination/pade_degenerate_windows/evidence/main.py
```

All arithmetic is exact: integers, fractions and exact `flint` ranks. Each
decimal figure is checked as an exact enclosure. The full run takes about three
and a half minutes, almost all of it in the census of S5 and S6. It checks
Theorem 1 and its controls. It checks Lemma M, the balanced codes and the
table, with the direct interleaving as a control. It also checks the census
with its exact brute-force calibration at `r = 3, 4, 5` and the recovery of
`W21`, the computed parts of S1, S3 and S4, the two recurrences that leave
the model, and the data for Proposition S. The `--quick` run takes about ten
seconds. It walks levels up to 9 fully, level 10 repeat-free, and Morse-coded
levels 14 to 16, and it checks periodic words up to length 9. It does not
cover the census at levels 11 to 13, the Morse-coded levels 17 to 21 (so not
the census recovery of `W21`), or periodic words of lengths 10 to 12. All
results here are author-recorded; no independent review has been made.
