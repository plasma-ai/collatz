---
name: theory/g0_cycles/L13496_collective_cycle_margin/_proof
desc: |
  Proof of the counting bound and the collective margin: the facts about
  cycles used, the parity classes and the affine form, the counting
  induction, the margin of one cycle, the reciprocal mass, the published
  verification and the certificate up to 3 * 2^400, and the flat clause.
tags: []
sources: []
created: 2026-11-29T09:08:06Z
updated: 2026-11-29T11:15:02Z
---

# theory/g0_cycles/L13496_collective_cycle_margin/_proof

***

This is the author-recorded proof of [the claim](_index.md). It uses no
other claim of the corpus. The published verification below `2^68`
enters only through the hypothesis (H68), in sections 6 and 7 and in the
last step of section 8.

Notation: `T(x) = x/2` for even x and `T(x) = (3x+1)/2` for odd x, on
the positive integers; `theta = log2 3`; `ln` is the natural logarithm;
`V_j = 3 * 2^j`. A cycle, the trivial cycle `{1, 2}`, P, `F(V)`, n, K,
`eta_C`, `z_C`, m, R and flatness are as in the statement. Sums over
cycles or over points of P are sums of nonnegative terms over countable
sets, so their order does not matter and their value is the supremum of
the finite partial sums.

## 1. Facts about cycles

**1.1 A cycle is permuted by T.** Let C be the orbit
`x, T(x), ..., T^(n-1)(x)` of a point x with `T^n(x) = x`, n least. Each
point of C is the image of a point of C (`T^i(x) = T(T^(i-1)(x))` for
`i >= 1`, and `x = T(T^(n-1)(x))`), so T maps the finite set C onto
itself, hence bijectively. Two cycles with a common point y are both the
orbit of y, so distinct cycles are disjoint.

**1.2 T is injective on P.** Let x, y be in P with `T(x) = T(y) = w`. By
1.1, w lies in the cycle of x and in the cycle of y, so the two cycles
coincide, and T is injective on that cycle; so `x = y`. Since `T(P)` is
contained in P, induction gives that `T^j` is injective on P for every
`j >= 0` and maps P into P.

**1.3 Small values.** `T(1) = 2` and `T(2) = 1`, so `{1, 2}` is a cycle,
and by 1.1 no nontrivial cycle meets it. Hence 1 and 2 are not in P and
`F(V) = 0` for `V < 3`.

**1.4 Odd and even points; the least point.** Let C be a nontrivial
cycle with n points. C has an odd point, since otherwise
`x = T^n(x) = x / 2^n`. C has an even point, since if all its points
were odd, `T(y) = (3y+1)/2 > y` for every y in C and `T^n(x) > x`. The
least point `z = z_C` is odd, since otherwise `T(z) = z/2 < z` lies in
C. Its predecessor y in C (by 1.1, `T(y) = z` for one y in C) is even,
since for odd y, `z = (3y+1)/2 > y`.

**1.5 No point of P is a multiple of 3.** Let x be in P, in the cycle C.
Follow predecessors back from x: `y_0 = x`, `y_(g+1)` the predecessor of
`y_g` in C. Since C has an odd point, there is a least `h >= 0` with
`y_(h+1)` odd; then `y_1, ..., y_h` are even. Put `u = y_(h+1)`. Then
`y_h = (3u+1)/2` and `y_(g-1) = y_g / 2` for `g = h, ..., 1`, so

    2^(h+1) x = 3u + 1,

which is not divisible by 3. Hence `3` does not divide x.

**1.6 Runs of odd points.** Let x be odd and write `x + 1 = 2^t a` with
a odd and `t >= 1`. For `0 <= s <= t`,

    T^s(x) + 1 = 3^s 2^(t-s) a.

This holds at `s = 0`; if it holds at some `s < t`, then `T^s(x) + 1` is
even, so `T^s(x)` is odd and
`T^(s+1)(x) + 1 = (3 T^s(x) + 1)/2 + 1 = 3 (T^s(x) + 1)/2`. So
`T^s(x)` is odd for `s < t` and even for `s = t`: the run of odd points
that begins at x has exactly `t = v2(x + 1)` points, and

    2^t <= x + 1.

In a nontrivial cycle C, which has an even point by 1.4, the points in
cyclic order split into maximal runs of consecutive odd points, each
preceded by an even point. Let `z_1, ..., z_m` be their first points (the
**run starts**) and `k_1, ..., k_m` their lengths. The runs partition the
K odd points, so `K = k_1 + ... + k_m` and `m <= K`, and by the above
`2^(k_i) <= z_i + 1`. By 1.4 the least point `z_C` is a run start, and
it is the least of them.

## 2. Parity classes and the affine form

For a positive integer x and `j >= 0` let `v_j(x)` be the parity word
`(T^i(x) mod 2)` for `0 <= i < j`, and `o_j(x)` the number of ones in it.

**Lemma 2.1 (parity classes).** `v_j(x)` depends only on x modulo
`2^j`, and the induced map from the residue classes modulo `2^j` to the
words of length j is a bijection. Hence exactly `binom(j, o)` classes
modulo `2^j` have `o_j = o`.

*Proof.* If `x = x'` modulo `2^j` with `j >= 1`, then x and x' have the
same parity, and `T(x) - T(x')` is `(x - x')/2` or `3 (x - x')/2`, so
`T(x) = T(x')` modulo `2^(j-1)`; induction on j gives `v_j(x) = v_j(x')`.
If x and x' are incongruent modulo `2^j`, let `k = v2(x - x') < j`. They
agree modulo `2^k`, so their first k parities agree, and on each of
those k common steps the difference is multiplied by `1/2` or `3/2`. So
`T^k(x) - T^k(x') = 3^(o_k(x)) (x - x') / 2^k`, which is odd: the
parities at position k differ. The map is injective on the `2^j`
classes, hence bijective onto the `2^j` words. ∎

**Lemma 2.2 (affine form).** For a positive integer x, `j >= 0` and
`o = o_j(x)`,

    2^j T^j(x) = 3^o x + c,    0 <= c <= 2^(j-o) (3^o - 2^o).

Consequently `T^j(x) <= 3^o x / 2^j + (3/2)^o - 1`, and:

- (2a) if `x < 2^(j+1)`, then `T^j(x) < 3^(o+1)`;
- (2b) if `x <= V_j`, then `T^j(x) < 3^o (3 + 2^(-o))`.

*Proof.* Put `y_i = 2^i T^i(x)`. An even step gives `y_(i+1) = y_i`; an
odd step gives `y_(i+1) = 2^(i+1) (3 T^i(x) + 1)/2 = 3 y_i + 2^i`. If
`s_1 < ... < s_o` are the odd positions among `0, ..., j-1`, then
`y_j = 3^o x + c` with

    c = sum_{a=1}^{o} 3^(o-a) 2^(s_a).

The `o - a` odd positions after `s_a` are distinct and at most `j - 1`,
so `s_a <= j - 1 - (o - a)`, and

    0 <= c <= sum_{a=1}^{o} 3^(o-a) 2^(j-1-o+a)
           = 2^(j-o) sum_{a=1}^{o} 3^(o-a) 2^(a-1) = 2^(j-o) (3^o - 2^o).

Dividing by `2^j` gives the consequence. For (2a), `x < 2^(j+1)` gives
`3^o x / 2^j < 2 * 3^o`, and `(3/2)^o <= 3^o`, so
`T^j(x) < 2 * 3^o + 3^o = 3^(o+1)`. For (2b), `x <= 3 * 2^j` gives
`T^j(x) <= 3^(o+1) + (3/2)^o - 1 < 3^o (3 + 2^(-o))`. ∎

## 3. Claim (a)

**Lemma 3.1 (binomial tail).** For every `j >= 0`,

    sum of binom(j, o) over 0 <= o <= j with 3^(o+2) > 2^j
        <=  (289/100) 2^(19j/20).

*Proof.* Put `alpha = log_3 2` and `s = 17/10`. The condition
`3^(o+2) > 2^j` is `o + 2 - j alpha > 0`, and then
`s^(o + 2 - j alpha) > 1`. So the sum is at most

    sum_{o=0}^{j} binom(j, o) s^(o + 2 - j alpha)
        = s^2 (1 + s)^j s^(-j alpha) = s^2 ((1 + s) s^(-alpha))^j.

Now `alpha > 6309/10000`, because `3^6309 < 2^10000`, and `s > 1`, so
`s^(-alpha) < s^(-6309/10000)`. And
`(27/10) (17/10)^(-6309/10000) < 2^(19/20)`: raised to the power 10000
this reads `27^10000 * 10^6309 < 2^9500 * 17^6309 * 10^10000`, that is
`27^10000 < 2^9500 * 17^6309 * 10^3691`. Hence the sum is at most
`s^2 2^(19j/20) = (289/100) 2^(19j/20)`. ∎

**Lemma 3.2 (one step).** For every real `V >= 1`,

    F(V) <= F(V/3) + 6 V^(19/20).

*Proof.* Let `j = floor(log2 V)`, so `2^j <= V < 2^(j+1)`, and split
`S = P ∩ [1, V]` into `S_1`, the x in S with `T^j(x) < V/3`, and
`S_2`, the rest. By 1.2, `T^j` maps `S_1` injectively into
`P ∩ [1, V/3]`, so `#S_1 <= F(V/3)`. Let x be in `S_2` with
`o = o_j(x)`. Since `x <= V < 2^(j+1)`, (2a) gives
`V/3 <= T^j(x) < 3^(o+1)`, so `3^(o+2) > V >= 2^j`. A residue class
modulo `2^j` meets `[1, V]` in at most two integers, because
`V < 2^(j+1)`. By Lemma 2.1 the classes with `o_j = o` number
`binom(j, o)`, so by Lemma 3.1

    #S_2 <= 2 * (289/100) 2^(19j/20) <= (289/50) V^(19/20) < 6 V^(19/20). ∎

*Proof of claim (a).* Induction on `k = floor(log_3 V)` for real
`V >= 1`. If `k = 0`, then `V < 3` and `F(V) = 0` by 1.3. If `k >= 1`,
then `V/3 >= 1` with `floor(log_3(V/3)) = k - 1`, and Lemma 3.2 with the
induction hypothesis gives

    F(V) <= 10 (V/3)^(19/20) + 6 V^(19/20) = (10 * 3^(-19/20) + 6) V^(19/20)
         <= 10 V^(19/20),

because `3^(19/20) >= 5/2` (that is, `3^19 * 2^20 >= 5^20`), so
`10 * 3^(-19/20) <= 4`. ∎

## 4. The margin of one cycle

**Lemma 4.1.** Let C be a nontrivial cycle with n points, K of them odd.

- (i) `2^n / 3^K` is the product of `1 + 1/(3x)` over the odd points x
  of C, so `eta_C` is the sum of `log2(1 + 1/(3x))` over them.
- (ii) `eta_C > 0`.
- (iii) The sum of `1/x` over the even points of C equals the sum of
  `(x+1) / (x (3x+1))` over the odd points.
- (iv) `eta_C < (1 / (4 ln 2))` times the sum of `1/x` over all points of
  C.

*Proof.* (i) By 1.1, T permutes C, so the product of `T(x)/x` over the
points x of C is 1. An even point contributes `1/2`, an odd point
`(3x+1)/(2x) = (3/2)(1 + 1/(3x))`. So `1 = 2^(-n) 3^K` times the product
of `1 + 1/(3x)` over the odd points, and `eta_C = log2(2^n / 3^K)` is
the stated sum. (ii) Each term is positive and `K >= 1` by 1.4.
(iii) Since T permutes C, the sum of `1/T(x) - 1/x` over C is 0. An even
point contributes `2/x - 1/x = 1/x`, an odd point
`2/(3x+1) - 1/x = -(x+1)/(x (3x+1))`. (iv) For odd x,

    (x+1) / (x (3x+1)) - 1/(3x) = 2 / (3x (3x+1)) > 0,

so with `S_odd` and `S_even` the sums of `1/x` over the odd and the even
points, (iii) gives `S_even > S_odd / 3` (strictly, since `K >= 1`), and
the sum of `1/x` over C exceeds `(4/3) S_odd`. Since
`log2(1 + u) < u / ln 2` for `u > 0`, (i) gives

    eta_C < S_odd / (3 ln 2) < (1 / (4 ln 2)) (sum of 1/x over C). ∎

## 5. Claim (b), first sentence

Fix a real `Z >= 1`. The cycles C with `z_C >= Z` are disjoint (1.1) and
all their points are in `P ∩ [Z, infinity)`. By Lemma 4.1 (iv), every
finite set of them has

    sum of eta_C  <=  (1 / (4 ln 2)) (sum of 1/x over x in P, x >= Z),

so the full sum is at most the right side. For `x >= Z`,
`1/x` is the integral of `V^(-2)` over `[x, infinity)`, so, exchanging
sum and integral (all terms are nonnegative),

    sum of 1/x over x in P, x >= Z
        =  integral over V >= Z of #(P ∩ [Z, V]) V^(-2) dV
        <= integral over V >= Z of 10 V^(19/20) V^(-2) dV  =  200 Z^(-1/20),

by claim (a). Hence the sum of `eta_C` over the cycles with `z_C >= Z`
is at most `(200 / (4 ln 2)) Z^(-1/20) = (50 / ln 2) Z^(-1/20)`. ∎

## 6. The published verification

**What the proof uses.** (H68) is the statement that the T-orbit of
every positive integer below `2^68` contains 1.

**Lemma 6.1.** Under (H68), no point of P is below `2^68`. Hence
`F(V) = 0` for `V < 2^68`, in particular `F(V_j) = 0` for
`0 <= j <= 66`, since `V_66 = 3 * 2^66 < 2^68`.

*Proof.* Let x in P lie in the cycle C. The T-orbit of x is C, which
does not contain 1 by 1.3. So x does not satisfy the conclusion of
(H68), and `x >= 2^68`. ∎

**The source and its hypotheses.** (H68) is supplied by
[[../library/barina_2020_convergence_verification/_index|Barina's report]],
which the library holds at read status claims checked. The proof uses it
only through Lemma 6.1. Its hypotheses against that use:

- *Domain.* The report concerns positive integer starts (Section 1). The
  point x of Lemma 6.1 is a positive integer.
- *Range.* Section 5 reports verification for all numbers below `2^68`;
  the endpoint `2^68` is not included. The proof uses only starts below
  `2^68`: Lemma 6.1 is applied to `x < 2^68`, and section 7 needs `F = 0`
  only on `[1, V_66]`, with `V_66 < 2^68`.
- *Map and meaning of convergence.* Section 1 states the conjecture for
  the map `C(n) = 3n+1` (n odd), `n/2` (n even): the sequence of
  iterates converges to the cycle through 1. Section 3 introduces T as
  the modified formulation, since the odd branch of C has an even
  outcome. For a positive integer y, the C-orbit of y is the T-orbit of
  y with the value `3u + 1` inserted after each odd u; these inserted
  values are at least 4. So the C-orbit of y contains 1, which is what
  converging to the cycle `1, 4, 2` of C means, exactly when the T-orbit
  of y contains 1. The report therefore states (H68).
- *What was computed.* Section 2 describes the per-start test as descent
  below the start, and the reported result is convergence for the whole
  range. The passage from the tests to that result, and the computation
  itself, are the source's and are not audited in the corpus. As a
  consistency remark only: the least point y of a nontrivial cycle has no
  iterate below y, neither under T (its iterates lie in the cycle) nor
  under C (the inserted values `3u + 1` exceed `u >= y`), so it would
  also fail a descent test.

The
[[../library/barina_2025_improved_verification_limit/_index|later
report of convergence below 2^71]] covers a larger range at the same
read status; it is not used.

## 7. Claim (b), second sentence: the certificate

Assume (H68). Write `F_j = F(V_j)`.

**Lemma 7.1 (two points per class).** Each residue class modulo `2^j`
contains at most two points of `P ∩ [1, V_j]`.

*Proof.* For `1 <= r <= 2^j`, the integers of `[1, V_j]` congruent to r
are `r`, `r + 2^j` and `r + 2^(j+1)`. Their differences `2^j`,
`2^(j+1)`, `2^j` are prime to 3, so they are distinct modulo 3 and one
of them is a multiple of 3, which by 1.5 is not in P. ∎

**Lemma 7.2 (recursion).** For `j >= 1` and `1 <= d <= j`, let
`o_*(j, d)` be the least integer `o >= 0` with

    3^o (3 * 2^o + 1) >= V_(j-d) 2^o.

It exists and is at most `j + 1`, since at `o = j + 1` the left side
exceeds `3^(j+2) 2^(j+1)` and the right side is `3 * 2^(2j+1-d)`, which
is smaller because `3^(j+1) > 2^(j-d)`. Then

    F_j <= F_(j-d) + 2 * (sum of binom(j, o) over o_*(j, d) <= o <= j).

*Proof.* Split `P ∩ [1, V_j]` into the points x with
`T^j(x) <= V_(j-d)` and the rest. By 1.2, `T^j` maps the first part
injectively into `P ∩ [1, V_(j-d)]`, which has `F_(j-d)` points. For x
in the second part with `o = o_j(x)`, (2b) gives
`V_(j-d) < T^j(x) < 3^o (3 + 2^(-o))`, that is
`3^o (3 * 2^o + 1) > V_(j-d) 2^o`. Every `o < o_*(j, d)` has the
opposite inequality, by the choice of `o_*`, so `o >= o_*(j, d)`. By
Lemmas 2.1 and 7.1 the second part has at most twice the number of
classes modulo `2^j` with `o_j >= o_*(j, d)`. ∎

**The bounds `b_j`.** Put `b_j = 0` for `0 <= j <= 66` and, for
`j >= 67`,

    b_j = min over d = 1, 2, 3, 4 of
          ( b_(j-d) + 2 * sum of binom(j, o) over o_*(j, d) <= o <= j ).

By Lemma 6.1, `F_j = 0 = b_j` for `j <= 66`, and Lemma 7.2 with
induction on j gives `F_j <= b_j` for all `j >= 0`.

**The reciprocal mass.** As in section 5,

    sum of 1/x over P  =  integral over V >= 1 of F(V) V^(-2) dV.

By Lemma 6.1 the integrand vanishes on `[1, V_66]`. For `j >= 67`, on
`[V_(j-1), V_j]` we have `F(V) <= F_j`, and the integral of `V^(-2)`
over this interval is `1/V_(j-1) - 1/V_j = 1/V_j`. Hence

    sum of 1/x over P  <=  sum over j >= 67 of F_j / V_j
        <=  sum_{j=67}^{400} b_j / V_j  +  sum_{j >= 401} F_j / V_j.

**The finite part.** The evidence computes the `b_j` for
`67 <= j <= 400` and the sum of `b_j / V_j` in exact fractions, by two
constructions (a linear search for `o_*` with cumulative tails, and a
bisection for `o_*` with each tail summed directly) that agree in every
`b_j`. The sum is `0.68352701449828...`, and

    683/1000 < sum_{j=67}^{400} b_j / V_j < 684/1000.

**The tail.** For `j >= 401`, claim (a) gives
`F_j / V_j <= 10 V_j^(-1/20) < 10 * 2^(-j/20)`, so

    sum_{j >= 401} F_j / V_j < 10 * 2^(-401/20) / (1 - 2^(-1/20))
        = 10 * 2^(-20) / (2^(1/20) - 1) < 300 / 2^20,

because `2^(1/20) > 31/30`, that is `31^20 < 2 * 30^20`.

**The total.** `300 / 2^20 < 1/1000`, since `300000 < 2^20`. So

    sum of 1/x over P < 685/1000 < 56/81 < ln 2.

Here `685 * 81 = 55485 < 56000`, and `56/81 = 2/3 + 2/81` is the sum of
the first two terms of `ln 2 = 2 artanh(1/3)`, whose series
`sum_{i >= 0} 2 / ((2i+1) 3^(2i+1))` has positive terms.

**The conclusion.** By section 5, the sum of `eta_C` over all nontrivial
cycles is at most `(1 / (4 ln 2))` times the sum of `1/x` over P, which
is less than `ln 2 / (4 ln 2) = 1/4`.

For one nontrivial cycle C this gives `0 < eta_C < 1/4` (Lemma 4.1
(ii)). Since `K >= 1` and `3^K` is not a power of 2, `K theta` is not an
integer, and n is an integer in `(K theta, K theta + 1/4)`. So
`n = ceil(K theta)` and `ceil(K theta) - K theta = eta_C < 1/4`. ∎

## 8. Claim (c)

Let C be a flat nontrivial cycle with K odd points, m runs, run starts
`z_1, ..., z_m` and least point `z = z_C`, the least run start (1.6).
Put

    z_0(K) = 10^(-20/19) (K / (2 log2(2K)))^(1/19).

**Step 1.** `z >= 10^(-20/19) m^(1/19)`. Flatness gives
`z_i <= R z <= m z` for all i. The run starts are m distinct points of P
in `[1, m z]`, so by claim (a), `m <= F(m z) <= 10 (m z)^(19/20)`, that
is `m^(1/20) <= 10 z^(19/20)`.

**Step 2.** If `z <= K`, then `m >= K / (2 log2(2K))`. Indeed
`z_i <= m z <= K^2` (as `m <= K`), so by 1.6
`2^(k_i) <= z_i + 1 <= K^2 + 1 <= 4 K^2`, that is
`k_i <= 2 log2(2K)`, and `K = k_1 + ... + k_m <= 2 m log2(2K)`.

**Step 3.** `z >= z_0(K)`. If `z <= K`, Steps 1 and 2 give it. If
`z > K`, then, since `10^(-20/19) < 1` and `2 log2(2K) >= 2`,
`z_0(K) < K^(1/19) <= K < z`.

**Step 4.** `eta_C < B(K)`. By Lemma 4.1 (iv) and section 5 with
`Z = z` (all points of C are at least z),

    eta_C < (1 / (4 ln 2)) (sum of 1/x over x in P, x >= z)
          <= (50 / ln 2) z^(-1/20)
          <= (50 / ln 2) z_0(K)^(-1/20)
           = (50 / ln 2) 10^(1/19) (2 log2(2K) / K)^(1/380) = B(K),

using `(20/19) (1/20) = 1/19` and `(1/19) (1/20) = 1/380`.

**Step 5. `B(K)` decreases for `K >= 2` and tends to 0.** The function
`ln(2K) / K` has derivative `(1 - ln(2K)) / K^2`, negative when
`2K > e`, so for `K >= 2`; and `log2(2K) / K` tends to 0.

**Step 6. Density zero.** For a real `epsilon > 0` let `E_epsilon` be the
set of positive integers K with `ceil(K theta) - K theta < epsilon`. If
`K < K'` both lie in `E_epsilon`, the fractional parts of `K theta` and
`K' theta` both lie in `(1 - epsilon, 1)`, so `(K' - K) theta` is within
`epsilon` of an integer. Let `g(epsilon)` be the least `h >= 1` with
`h theta` within `epsilon` of an integer (infinite if there is none).
Elements of `E_epsilon` then differ by at least `g(epsilon)`, so
`E_epsilon` has at most `X / g(epsilon) + 1` elements up to X. Since
theta is irrational, for each H the least distance from `h theta` to an
integer over `1 <= h <= H` is positive, so `g(epsilon) > H` once
`epsilon` is below it: `g(epsilon)` tends to infinity as `epsilon`
tends to 0.

By Step 5 there is `K_1` with `B(K) < 1` for `K >= K_1`. A flat
nontrivial cycle with `K >= K_1` has `0 < eta_C < 1` (Lemma 4.1 (ii) and
Step 4), so, as at the end of section 7, `n = ceil(K theta)` and
`ceil(K theta) - K theta = eta_C < B(K)`. Given `epsilon > 0`, choose
`K_2 >= K_1` with `B(K) < epsilon` for `K >= K_2`; then every odd-step
count `K >= K_2` of a flat nontrivial cycle lies in `E_epsilon`. So the
number of such counts up to X is at most `K_2 + X / g(epsilon) + 1`,
their upper density is at most `1 / g(epsilon)` for every `epsilon`, and
it is 0.

**Step 7. Under (H68).** Section 7 gives `n = ceil(K theta)` and
`ceil(K theta) - K theta = eta_C < 1/4`, and Step 4 gives `eta_C < B(K)`.
∎

## 9. Remarks

**Where claim (c) has force.** `B(K) < 1/4` exactly when

    2 log2(2K) / K < (ln 2 / (200 * 10^(1/19)))^380.

The constant `50 * 10^(1/19) / ln 2` exceeds 81, so the right side is
below `(1/324)^380`, which is below `10^(-950)` because
`324^2 > 10^5`. So `B(K) < 1/4` forces `K > 2 * 10^950 * log2(2K)`. By
Step 5, B decreases for `K >= 2`, so there is a single crossing `K_*`;
the evidence brackets it in ball arithmetic,
`4 * 10^958 < K_* < 5 * 10^958`. For `K <= K_*`,
`min(1/4, B(K)) = 1/4`, and under (H68) the flat clause adds nothing
to claim (b).

**What claim (c) allows.** Let `p_k/q_k` be a convergent of `theta` with
k odd and `k >= 3`. By the classical facts recorded in
[[../library/khinchin_continued_fractions/theorem_8|Khinchin's Theorem 8]]
and [[../library/khinchin_continued_fractions/theorem_9|Theorem 9]], odd
convergents exceed `theta` and `0 < p_k - q_k theta < 1/q_(k+1)`; here
`q_(k+1) >= 12`. So `K = q_k` has `ceil(K theta) - K theta < 1/q_(k+1)`,
which is below `1/4` and below `1/K`, while
`B(K) >= 81 K^(-1/380) > 1/K`. The bound of (c) does not exclude these
K. This remark is not used in the proof.

**The floors of the table.** The table on the claim page reruns section
7 with `b_j = 0` only up to `j = f - 2`, which is what a floor `2^f`
gives, since `V_(f-2) < 2^f <= V_(f-1)`; the tail is the same. A bound
below `ln 2` gives the `1/4` as in section 7; a bound below `4 ln 2`
gives a total margin below 1 and so `n = ceil(K theta)` for every cycle.
The first sentence of (b) at `Z = 2^68` gives only
`(50 / ln 2) 2^(-68/20)`, between 6 and 7.

## 10. What the evidence checks

The [evidence program](evidence/main.py) checks Lemmas 2.1 and 2.2 on
every start `x <= 3 * 2^j` for `j <= 14`; the integer comparisons of
Lemma 3.1 and of the induction, and Lemma 3.1 itself for every
`j <= 400`; the `b_j` and their sum by the two constructions, the
bracket, the first eight decimals, and `b_j <= 10 V_j^(19/20)`; the tail,
the total and the `1/4`; the table and the first and third remarks of
section 9 (the second, on convergents, is not checked); Lemma 4.1 on
three positive rational cycles of `T`; and controls that fail when a
hypothesis is dropped. It does not rerun the published
computation. Its finite checks accompany this proof and do not replace
it.
